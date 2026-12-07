"""Telegram-часть: журнал сообщений, команды, ответы по упоминанию и расписание."""

from __future__ import annotations

import asyncio
import logging
from collections import defaultdict
from datetime import datetime, timedelta, timezone

from aiogram import Bot, Dispatcher, F, Router
from aiogram.enums import ChatAction, ChatType
from aiogram.filters import Command, CommandObject
from aiogram.types import ChatMemberUpdated, LinkPreviewOptions, Message, ReplyParameters

from .agent import Agent
from .config import Settings
from .repo import GitHubRepo
from .schedule import run_at
from .storage import Journal, LoggedMessage

log = logging.getLogger(__name__)

TG_LIMIT = 4000
GROUP_TYPES = {ChatType.GROUP, ChatType.SUPERGROUP}

HELP = """\
Я Claude, координатор Cantamía. Читаю этот чат, веду задачи в cantamia-hqd и делаю сводки.

Как ко мне обратиться: упомяните меня или ответьте на моё сообщение.
/summary [часы] — сводка чата (по умолчанию 24 ч)
/plan — план команды на неделю
/tasks [имя] — открытые задачи
/task текст — создать задачу (владельца и срок пойму из текста)
/ask вопрос — вопрос по проекту
/chatid — id этого чата (для настройки)

Escríbeme en español o inglés: respondo en tu idioma."""


def is_allowed(s: Settings, chat_type: str, chat_id: int, user_id: int | None) -> bool:
    if chat_type in GROUP_TYPES:
        return chat_id in s.allowed_chat_ids
    if chat_type == ChatType.PRIVATE:
        return user_id is not None and user_id in s.admin_user_ids
    return False


def split_message(text: str, limit: int = TG_LIMIT) -> list[str]:
    chunks, rest = [], text.strip()
    while len(rest) > limit:
        cut = rest.rfind("\n", 0, limit)
        if cut < limit // 2:
            cut = limit
        chunks.append(rest[:cut].rstrip())
        rest = rest[cut:].lstrip()
    if rest:
        chunks.append(rest)
    return chunks or ["…"]


def author_name(m: Message) -> str:
    u = m.from_user
    if u is None:
        return m.sender_chat.title if m.sender_chat else "?"
    name = u.full_name
    return f"{name} (@{u.username})" if u.username else name


def message_text(m: Message) -> str:
    text = m.text or m.caption or ""
    kind = next(
        (k for k in ("photo", "video", "voice", "audio", "document", "sticker", "animation", "video_note")
         if getattr(m, k, None)),
        None,
    )
    if kind:
        name = m.document.file_name if m.document else ""
        text = f"[{kind}{' ' + name if name else ''}] {text}".strip()
    return text


class TeamBot:
    def __init__(self, settings: Settings):
        self.s = settings
        self.bot = Bot(settings.telegram_token)
        self.dp = Dispatcher()
        self.journal = Journal(settings.db_path)
        self.repo = GitHubRepo(settings.github_token, settings.github_repo, settings.github_branch)
        self.agent = Agent(settings, self.repo, self.journal)
        self.locks: dict[int, asyncio.Lock] = defaultdict(asyncio.Lock)
        self.me_id: int = 0
        self.me_username: str = ""
        self.dp.include_router(self._router())

    # Журнал и отправка

    def log_message(self, m: Message) -> None:
        text = message_text(m)
        if not text:
            return
        self.journal.add(LoggedMessage(
            chat_id=m.chat.id,
            message_id=m.message_id,
            user_id=m.from_user.id if m.from_user else None,
            author=author_name(m),
            text=text,
            ts=m.date if m.date.tzinfo else m.date.replace(tzinfo=timezone.utc),
            reply_to=m.reply_to_message.message_id if m.reply_to_message else None,
            is_bot=bool(m.from_user and m.from_user.id == self.me_id),
        ))

    async def send(self, chat_id: int, text: str, reply_to: int | None = None) -> None:
        for i, chunk in enumerate(split_message(text)):
            reply = ReplyParameters(message_id=reply_to, allow_sending_without_reply=True) if reply_to and i == 0 else None
            sent = await self.bot.send_message(
                chat_id, chunk, reply_parameters=reply,
                link_preview_options=LinkPreviewOptions(is_disabled=True),
            )
            self.log_message(sent)

    def target_chat(self, m: Message) -> int:
        """В личке с админом работаем с первым разрешённым групповым чатом."""
        if m.chat.type in GROUP_TYPES:
            return m.chat.id
        return next(iter(sorted(self.s.allowed_chat_ids)), m.chat.id)

    async def ask_agent(self, m: Message, request: str, hours: int | None = None) -> None:
        chat_id = self.target_chat(m)
        async with self.locks[chat_id]:
            await self.bot.send_chat_action(m.chat.id, ChatAction.TYPING)
            try:
                answer = await self.agent.run(chat_id, author_name(m), request, hours=hours)
            except Exception:
                log.exception("agent failed")
                answer = "Не получилось ответить: ошибка на стороне бота. Посмотрите логи контейнера."
        await self.send(m.chat.id, answer, reply_to=m.message_id)

    def addressed_to_me(self, m: Message) -> bool:
        if m.reply_to_message and m.reply_to_message.from_user and m.reply_to_message.from_user.id == self.me_id:
            return True
        text = m.text or m.caption or ""
        for e in (m.entities or []) + (m.caption_entities or []):
            if e.type == "mention" and text[e.offset:e.offset + e.length].lower() == f"@{self.me_username.lower()}":
                return True
            if e.type == "text_mention" and e.user and e.user.id == self.me_id:
                return True
        return False

    # Обработчики

    def _router(self) -> Router:
        r = Router()

        @r.my_chat_member()
        async def on_membership(event: ChatMemberUpdated) -> None:
            chat = event.chat
            if chat.type in GROUP_TYPES and event.new_chat_member.status in ("member", "administrator"):
                if chat.id not in self.s.allowed_chat_ids:
                    log.warning("Добавили в неразрешённый чат %s (%s)", chat.id, chat.title)
                    if self.s.allowed_chat_ids:
                        await self.bot.send_message(chat.id, "Этот чат не настроен для бота. Выхожу.")
                        await self.bot.leave_chat(chat.id)
                    else:
                        await self.bot.send_message(
                            chat.id,
                            f"id этого чата: {chat.id}\nДобавьте его в ALLOWED_CHAT_IDS и перезапустите бота.",
                        )

        @r.message(Command("chatid"))
        async def cmd_chatid(m: Message) -> None:
            user = m.from_user.id if m.from_user else "?"
            await m.reply(f"chat id: {m.chat.id}\nваш user id: {user}")

        @r.message(F.migrate_to_chat_id)
        async def on_migrate(m: Message) -> None:
            log.warning("Группа %s стала супергруппой %s: обновите ALLOWED_CHAT_IDS", m.chat.id, m.migrate_to_chat_id)

        # Все остальные обработчики — только для разрешённых чатов
        allowed = F.func(lambda m: is_allowed(self.s, m.chat.type, m.chat.id, m.from_user.id if m.from_user else None))

        @r.message(allowed, Command("help", "start"))
        async def cmd_help(m: Message) -> None:
            self.log_message(m)
            await m.reply(HELP)

        @r.message(allowed, Command("summary"))
        async def cmd_summary(m: Message, command: CommandObject) -> None:
            self.log_message(m)
            hours = 24
            if command.args and command.args.strip().isdigit():
                hours = max(1, min(int(command.args.strip()), 24 * 14))
            chat_id = self.target_chat(m)
            async with self.locks[chat_id]:
                await self.bot.send_chat_action(m.chat.id, ChatAction.TYPING)
                text = await self.agent.digest(chat_id, hours=hours)
            await self.send(m.chat.id, text, reply_to=m.message_id)

        @r.message(allowed, Command("plan"))
        async def cmd_plan(m: Message) -> None:
            self.log_message(m)
            chat_id = self.target_chat(m)
            async with self.locks[chat_id]:
                await self.bot.send_chat_action(m.chat.id, ChatAction.TYPING)
                text = await self.agent.weekly_plan(chat_id)
            await self.send(m.chat.id, text, reply_to=m.message_id)

        @r.message(allowed, Command("tasks"))
        async def cmd_tasks(m: Message, command: CommandObject) -> None:
            self.log_message(m)
            owner = (command.args or "").strip() or None
            tasks = await self.agent.tasks.list(owner=owner)
            open_tasks = [t for t in tasks if t.status not in ("done", "dropped")]
            if not open_tasks:
                await m.reply("Открытых задач нет.")
                return
            lines = [t.summary_line() for t in open_tasks]
            lines.append(f"\nВсе задачи: https://github.com/{self.s.github_repo}/tree/{self.s.github_branch}/tasks/items")
            await self.send(m.chat.id, "\n".join(lines), reply_to=m.message_id)

        @r.message(allowed, Command("task"))
        async def cmd_task(m: Message, command: CommandObject) -> None:
            self.log_message(m)
            if not (command.args or "").strip():
                await m.reply("Напишите задачу после команды: /task Кристофер, шорт-лист креаторов до пятницы")
                return
            await self.ask_agent(m, f"Создай задачу (проверь, что такой ещё нет): {command.args}")

        @r.message(allowed, Command("ask"))
        async def cmd_ask(m: Message, command: CommandObject) -> None:
            self.log_message(m)
            if (command.args or "").strip():
                await self.ask_agent(m, command.args)

        @r.message(allowed)
        async def on_message(m: Message) -> None:
            self.log_message(m)
            if m.chat.type == ChatType.PRIVATE or self.addressed_to_me(m):
                await self.ask_agent(m, message_text(m))

        @r.edited_message(allowed)
        async def on_edit(m: Message) -> None:
            self.log_message(m)

        return r

    # Расписание

    async def daily_digest(self) -> None:
        self.journal.purge(self.s.retention_days)
        day = datetime.now(self.s.tz).date().isoformat()
        for chat_id in sorted(self.s.allowed_chat_ids):
            since = datetime.now(timezone.utc) - timedelta(hours=24)
            humans = [x for x in self.journal.recent(chat_id, since) if not x.is_bot]
            if not humans:
                continue
            async with self.locks[chat_id]:
                text = await self.agent.digest(chat_id, hours=24)
            await self.send(chat_id, text)
            await self.save_report(chat_id, f"{day}", f"Сводка чата за {day}", text)

    async def monday_plan(self) -> None:
        day = datetime.now(self.s.tz).date().isoformat()
        for chat_id in sorted(self.s.allowed_chat_ids):
            async with self.locks[chat_id]:
                text = await self.agent.weekly_plan(chat_id)
            await self.send(chat_id, text)
            await self.save_report(chat_id, f"{day}-plan", f"План недели от {day}", text)

    async def save_report(self, chat_id: int, name: str, title: str, text: str) -> None:
        suffix = f"-{abs(chat_id)}" if len(self.s.allowed_chat_ids) > 1 else ""
        path = f"reports/chat/{name}{suffix}.md"
        try:
            await self.repo.write(path, f"# {title}\n\n{text}\n", f"bot: {title}")
        except Exception:
            log.exception("Не удалось сохранить %s", path)

    async def run(self) -> None:
        me = await self.bot.get_me()
        self.me_id, self.me_username = me.id, me.username or ""
        log.info("Бот @%s запущен, чаты: %s", self.me_username, sorted(self.s.allowed_chat_ids) or "не заданы")
        jobs = []
        if self.s.digest_time:
            jobs.append(asyncio.create_task(run_at("digest", self.s.tz, self.s.digest_time, self.daily_digest)))
        if self.s.weekly_plan_time:
            jobs.append(asyncio.create_task(run_at("weekly", self.s.tz, self.s.weekly_plan_time, self.monday_plan, weekday=0)))
        try:
            await self.dp.start_polling(
                self.bot, allowed_updates=["message", "edited_message", "my_chat_member"]
            )
        finally:
            for j in jobs:
                j.cancel()
            await self.repo.close()
            await self.bot.session.close()
