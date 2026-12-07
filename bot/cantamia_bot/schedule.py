"""Простое расписание без внешних зависимостей: ежедневная сводка и план по понедельникам."""

from __future__ import annotations

import asyncio
import logging
from datetime import datetime, time, timedelta
from typing import Awaitable, Callable
from zoneinfo import ZoneInfo

log = logging.getLogger(__name__)


def next_run(now: datetime, at: time, weekday: int | None = None) -> datetime:
    """Ближайший момент `at` (в зоне `now`) строго после `now`; weekday 0 = понедельник."""
    candidate = now.replace(hour=at.hour, minute=at.minute, second=0, microsecond=0)
    if candidate <= now:
        candidate += timedelta(days=1)
    if weekday is not None:
        candidate += timedelta(days=(weekday - candidate.weekday()) % 7)
    return candidate


async def run_at(
    name: str,
    tz: ZoneInfo,
    at: time,
    job: Callable[[], Awaitable[None]],
    weekday: int | None = None,
) -> None:
    while True:
        now = datetime.now(tz)
        target = next_run(now, at, weekday)
        log.info("%s: следующий запуск %s", name, target.isoformat())
        await asyncio.sleep((target - now).total_seconds())
        try:
            await job()
        except Exception:
            log.exception("%s: сбой задания", name)
        await asyncio.sleep(1)
