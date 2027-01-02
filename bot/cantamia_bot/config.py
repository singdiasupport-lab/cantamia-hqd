"""Настройки бота из переменных окружения.

Секреты (токены и ключи) задаются только через окружение или файл `.env`
рядом с docker-compose и никогда не коммитятся.
"""

from __future__ import annotations

import os
from dataclasses import dataclass, field
from datetime import time
from zoneinfo import ZoneInfo


def _ints(raw: str) -> frozenset[int]:
    return frozenset(int(x) for x in raw.replace(" ", "").split(",") if x)


def _time(raw: str) -> time | None:
    raw = raw.strip()
    if not raw or raw.lower() == "off":
        return None
    hh, mm = raw.split(":")
    return time(int(hh), int(mm))


@dataclass(frozen=True)
class Settings:
    telegram_token: str
    anthropic_api_key: str
    github_token: str
    github_repo: str = "singdiasupport-lab/cantamia-hqd"
    github_branch: str = "main"
    allowed_chat_ids: frozenset[int] = field(default_factory=frozenset)
    admin_user_ids: frozenset[int] = field(default_factory=frozenset)
    model: str = "claude-opus-5-5"
    effort: str = "medium"
    tz: ZoneInfo = field(default_factory=lambda: ZoneInfo("America/Mexico_City"))
    digest_time: time | None = time(19, 0)
    weekly_plan_time: time | None = time(9, 0)
    digest_languages: str = "ru,es"
    db_path: str = "/data/journal.sqlite3"
    retention_days: int = 90
    context_hours: int = 72
    context_max_messages: int = 300

    @classmethod
    def from_env(cls, env: dict[str, str] | None = None) -> "Settings":
        e = os.environ if env is None else env

        def need(name: str) -> str:
            value = e.get(name, "").strip()
            if not value:
                raise RuntimeError(f"Не задана переменная окружения {name}")
            return value

        return cls(
            telegram_token=need("TELEGRAM_BOT_TOKEN"),
            anthropic_api_key=need("ANTHROPIC_API_KEY"),
            github_token=need("GITHUB_TOKEN"),
            github_repo=e.get("GITHUB_REPO", cls.github_repo),
            github_branch=e.get("GITHUB_BRANCH", cls.github_branch),
            allowed_chat_ids=_ints(e.get("ALLOWED_CHAT_IDS", "")),
            admin_user_ids=_ints(e.get("ADMIN_USER_IDS", "")),
            model=e.get("CLAUDE_MODEL", cls.model),
            effort=e.get("CLAUDE_EFFORT", cls.effort),
            tz=ZoneInfo(e.get("BOT_TIMEZONE", "America/Mexico_City")),
            digest_time=_time(e.get("DIGEST_TIME", "19:00")),
            weekly_plan_time=_time(e.get("WEEKLY_PLAN_TIME", "09:00")),
            digest_languages=e.get("DIGEST_LANGUAGES", cls.digest_languages),
            db_path=e.get("DB_PATH", cls.db_path),
            retention_days=int(e.get("JOURNAL_RETENTION_DAYS", cls.retention_days)),
            context_hours=int(e.get("CONTEXT_HOURS", cls.context_hours)),
            context_max_messages=int(e.get("CONTEXT_MAX_MESSAGES", cls.context_max_messages)),
        )
