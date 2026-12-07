from datetime import datetime, time, timedelta, timezone
from zoneinfo import ZoneInfo

from cantamia_bot.bot import is_allowed, split_message
from cantamia_bot.config import Settings
from cantamia_bot.schedule import next_run
from cantamia_bot.storage import Journal, LoggedMessage

TZ = ZoneInfo("America/Mexico_City")


def test_next_run_daily_and_weekly():
    now = datetime(2026, 12, 7, 20, 0, tzinfo=TZ)  # понедельник
    assert next_run(now, time(19, 0)) == datetime(2026, 12, 8, 19, 0, tzinfo=TZ)
    assert next_run(now, time(21, 0)) == datetime(2026, 12, 7, 21, 0, tzinfo=TZ)
    assert next_run(now, time(9, 0), weekday=0) == datetime(2026, 12, 14, 9, 0, tzinfo=TZ)
    early = datetime(2026, 12, 7, 8, 0, tzinfo=TZ)
    assert next_run(early, time(9, 0), weekday=0) == datetime(2026, 12, 7, 9, 0, tzinfo=TZ)


def test_access_control():
    s = Settings.from_env({"TELEGRAM_BOT_TOKEN": "x", "ANTHROPIC_API_KEY": "x", "GITHUB_TOKEN": "x",
                           "ALLOWED_CHAT_IDS": "-1001, -1002", "ADMIN_USER_IDS": "42"})
    assert is_allowed(s, "supergroup", -1001, 7)
    assert not is_allowed(s, "supergroup", -1003, 42)
    assert is_allowed(s, "private", 42, 42)
    assert not is_allowed(s, "private", 7, 7)
    assert not is_allowed(s, "channel", -1001, None)


def test_settings_switches():
    s = Settings.from_env({"TELEGRAM_BOT_TOKEN": "x", "ANTHROPIC_API_KEY": "x", "GITHUB_TOKEN": "x",
                           "DIGEST_TIME": "off", "WEEKLY_PLAN_TIME": "10:30"})
    assert s.digest_time is None and s.weekly_plan_time == time(10, 30)


def test_split_message():
    text = "\n".join(f"строка {i}" for i in range(2000))
    parts = split_message(text, limit=1000)
    assert all(len(p) <= 1000 for p in parts)
    assert "\n".join(parts) == text
    assert split_message("x" * 2500, limit=1000) == ["x" * 1000, "x" * 1000, "x" * 500]


def test_journal_recent_search_purge(tmp_path):
    j = Journal(str(tmp_path / "j.db"))
    now = datetime.now(timezone.utc)
    j.add(LoggedMessage(1, 1, 5, "A", "старое про бюджет", now - timedelta(days=100)))
    j.add(LoggedMessage(1, 2, 5, "A", "новое про бюджет", now))
    j.add(LoggedMessage(2, 1, 5, "B", "другой чат", now))
    assert [m.message_id for m in j.recent(1, now - timedelta(days=1))] == [2]
    assert len(j.search(1, "бюджет")) == 2
    assert j.purge(90) == 1
    assert [m.text for m in j.search(1, "бюджет")] == ["новое про бюджет"]
