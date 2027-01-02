"""Журнал сообщений группы в SQLite.

Сырые сообщения хранятся только на сервере (docker-том), в репозиторий
попадают лишь сводки. Старше `retention_days` удаляются.
"""

from __future__ import annotations

import sqlite3
import threading
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone

SCHEMA = """
CREATE TABLE IF NOT EXISTS messages (
    chat_id     INTEGER NOT NULL,
    message_id  INTEGER NOT NULL,
    user_id     INTEGER,
    author      TEXT NOT NULL,
    text        TEXT NOT NULL,
    ts          TEXT NOT NULL,
    reply_to    INTEGER,
    is_bot      INTEGER NOT NULL DEFAULT 0,
    PRIMARY KEY (chat_id, message_id)
);
CREATE INDEX IF NOT EXISTS messages_chat_ts ON messages (chat_id, ts);
CREATE TABLE IF NOT EXISTS state (
    key   TEXT PRIMARY KEY,
    value TEXT NOT NULL
);
"""


@dataclass(frozen=True)
class LoggedMessage:
    chat_id: int
    message_id: int
    user_id: int | None
    author: str
    text: str
    ts: datetime
    reply_to: int | None = None
    is_bot: bool = False

    def render(self, tz=None) -> str:
        when = self.ts.astimezone(tz) if tz else self.ts
        reply = f" (ответ на #{self.reply_to})" if self.reply_to else ""
        return f"[#{self.message_id} {when:%Y-%m-%d %H:%M}] {self.author}{reply}: {self.text}"


class Journal:
    def __init__(self, path: str):
        self._lock = threading.Lock()
        self._db = sqlite3.connect(path, check_same_thread=False)
        self._db.executescript(SCHEMA)

    def add(self, m: LoggedMessage) -> None:
        with self._lock, self._db:
            self._db.execute(
                "INSERT OR REPLACE INTO messages VALUES (?,?,?,?,?,?,?,?)",
                (
                    m.chat_id,
                    m.message_id,
                    m.user_id,
                    m.author,
                    m.text,
                    m.ts.astimezone(timezone.utc).isoformat(),
                    m.reply_to,
                    int(m.is_bot),
                ),
            )

    def recent(
        self, chat_id: int, since: datetime, limit: int = 300
    ) -> list[LoggedMessage]:
        with self._lock:
            rows = self._db.execute(
                "SELECT * FROM messages WHERE chat_id=? AND ts>=? ORDER BY ts DESC LIMIT ?",
                (chat_id, since.astimezone(timezone.utc).isoformat(), limit),
            ).fetchall()
        return [self._row(r) for r in reversed(rows)]

    def search(self, chat_id: int, query: str, limit: int = 50) -> list[LoggedMessage]:
        with self._lock:
            rows = self._db.execute(
                "SELECT * FROM messages WHERE chat_id=? AND text LIKE ? ORDER BY ts DESC LIMIT ?",
                (chat_id, f"%{query}%", limit),
            ).fetchall()
        return [self._row(r) for r in reversed(rows)]

    def purge(self, older_than_days: int, now: datetime | None = None) -> int:
        now = now or datetime.now(timezone.utc)
        cutoff = (now - timedelta(days=older_than_days)).isoformat()
        with self._lock, self._db:
            cur = self._db.execute("DELETE FROM messages WHERE ts<?", (cutoff,))
        return cur.rowcount

    def get_state(self, key: str) -> str | None:
        with self._lock:
            row = self._db.execute("SELECT value FROM state WHERE key=?", (key,)).fetchone()
        return row[0] if row else None

    def set_state(self, key: str, value: str) -> None:
        with self._lock, self._db:
            self._db.execute("INSERT OR REPLACE INTO state VALUES (?,?)", (key, value))

    @staticmethod
    def _row(r) -> LoggedMessage:
        return LoggedMessage(
            chat_id=r[0],
            message_id=r[1],
            user_id=r[2],
            author=r[3],
            text=r[4],
            ts=datetime.fromisoformat(r[5]),
            reply_to=r[6],
            is_bot=bool(r[7]),
        )
