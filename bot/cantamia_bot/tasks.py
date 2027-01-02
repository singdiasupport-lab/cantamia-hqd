"""Задачи команды: один markdown-файл на задачу в `tasks/items/`.

Формат файла:

    ---
    id: T-0007
    title: Шорт-лист креаторов
    owner: Кристофер
    status: doing
    due: 2026-12-12
    created: 2026-12-07
    ---
    Описание.

    ## История
    - 2026-12-07 создано: ...
"""

from __future__ import annotations

import asyncio
import re
from dataclasses import dataclass, field
from datetime import date

from .repo import GitHubRepo, RepoError

TASKS_DIR = "tasks/items"
STATUSES = ("todo", "doing", "blocked", "done", "dropped")
STATUS_LABELS = {
    "todo": "не начато",
    "doing": "в работе",
    "blocked": "заблокировано",
    "done": "готово",
    "dropped": "отменено",
}
_ID_RE = re.compile(r"^T-(\d{4,})")
_META_KEYS = ("id", "title", "owner", "status", "due", "created")
_TRANSLIT = str.maketrans({
    "а": "a", "б": "b", "в": "v", "г": "g", "д": "d", "е": "e", "ё": "e", "ж": "zh",
    "з": "z", "и": "i", "й": "i", "к": "k", "л": "l", "м": "m", "н": "n", "о": "o",
    "п": "p", "р": "r", "с": "s", "т": "t", "у": "u", "ф": "f", "х": "h", "ц": "c",
    "ч": "ch", "ш": "sh", "щ": "sch", "ъ": "", "ы": "y", "ь": "", "э": "e", "ю": "yu",
    "я": "ya", "ñ": "n", "á": "a", "é": "e", "í": "i", "ó": "o", "ú": "u", "ü": "u",
})


@dataclass
class Task:
    id: str
    title: str
    owner: str = ""
    status: str = "todo"
    due: str = ""
    created: str = ""
    body: str = ""
    history: list[str] = field(default_factory=list)
    path: str = ""

    def render(self) -> str:
        meta = "\n".join(f"{k}: {getattr(self, k)}" for k in _META_KEYS)
        history = "\n".join(f"- {h}" for h in self.history)
        return f"---\n{meta}\n---\n{self.body.strip()}\n\n## История\n{history}\n"

    def summary_line(self) -> str:
        due = f", срок {self.due}" if self.due else ""
        owner = self.owner or "без владельца"
        return f"{self.id} [{self.status}] {self.title} ({owner}{due})"


def slugify(text: str, max_len: int = 40) -> str:
    s = text.lower().translate(_TRANSLIT)
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return (s[:max_len].rstrip("-")) or "task"


def parse_task(text: str, path: str = "") -> Task:
    m = re.match(r"^---\n(.*?)\n---\n?(.*)$", text, re.S)
    if not m:
        raise ValueError(f"Нет заголовка задачи в {path or 'файле'}")
    meta: dict[str, str] = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    rest = m.group(2)
    body, _, hist = rest.partition("## История")
    history = [h[2:].strip() for h in hist.splitlines() if h.startswith("- ")]
    return Task(
        id=meta.get("id", ""),
        title=meta.get("title", ""),
        owner=meta.get("owner", ""),
        status=meta.get("status", "todo"),
        due=meta.get("due", ""),
        created=meta.get("created", ""),
        body=body.strip(),
        history=history,
        path=path,
    )


def next_id(names: list[str]) -> str:
    nums = [int(m.group(1)) for n in names if (m := _ID_RE.match(n))]
    return f"T-{(max(nums) + 1) if nums else 1:04d}"


def _one_line(value: str) -> str:
    return " ".join(value.split())


class TaskStore:
    def __init__(self, repo: GitHubRepo, today=date.today):
        self.repo = repo
        self.today = today

    async def _entries(self) -> list[dict]:
        return [e for e in await self.repo.list_dir(TASKS_DIR) if e["name"].endswith(".md")]

    async def list(self, status: str | None = None, owner: str | None = None) -> list[Task]:
        entries = await self._entries()
        texts = await asyncio.gather(*(self.repo.read(e["path"]) for e in entries))
        tasks = []
        for e, res in zip(entries, texts):
            if res is None:
                continue
            try:
                tasks.append(parse_task(res[0], e["path"]))
            except ValueError:
                continue
        if status:
            tasks = [t for t in tasks if t.status == status]
        if owner:
            tasks = [t for t in tasks if owner.lower() in t.owner.lower()]
        return sorted(tasks, key=lambda t: t.id)

    async def get(self, task_id: str) -> tuple[Task, str]:
        task_id = task_id.strip().upper()
        for e in await self._entries():
            if e["name"].startswith(task_id + "-") or e["name"] == f"{task_id}.md":
                res = await self.repo.read(e["path"])
                if res:
                    return parse_task(res[0], e["path"]), res[1]
        raise RepoError(f"Задача {task_id} не найдена")

    async def create(
        self, title: str, owner: str = "", due: str = "", body: str = "", source: str = ""
    ) -> tuple[Task, str]:
        title = _one_line(title)
        if not title:
            raise RepoError("Пустой заголовок задачи")
        names = [e["name"] for e in await self._entries()]
        today = self.today().isoformat()
        task = Task(
            id=next_id(names),
            title=title,
            owner=_one_line(owner),
            due=_one_line(due),
            created=today,
            body=body,
            history=[f"{today} создано" + (f": {_one_line(source)}" if source else "")],
        )
        task.path = f"{TASKS_DIR}/{task.id}-{slugify(title)}.md"
        url = await self.repo.write(task.path, task.render(), f"bot: {task.id} {title}")
        return task, url

    async def update(
        self,
        task_id: str,
        status: str | None = None,
        owner: str | None = None,
        due: str | None = None,
        title: str | None = None,
        note: str | None = None,
    ) -> tuple[Task, str]:
        task, sha = await self.get(task_id)
        changes = []
        if status is not None:
            if status not in STATUSES:
                raise RepoError(f"Статус должен быть одним из: {', '.join(STATUSES)}")
            if status != task.status:
                changes.append(f"статус {task.status} → {status}")
                task.status = status
        for name, value in (("owner", owner), ("due", due), ("title", title)):
            if value is not None and _one_line(value) != getattr(task, name):
                changes.append(f"{name}: {_one_line(value)}")
                setattr(task, name, _one_line(value))
        if note:
            changes.append(_one_line(note))
        if not changes:
            return task, self.repo.web_url(task.path)
        task.history.append(f"{self.today().isoformat()} " + "; ".join(changes))
        url = await self.repo.write(task.path, task.render(), f"bot: {task.id} обновлено", sha=sha)
        return task, url
