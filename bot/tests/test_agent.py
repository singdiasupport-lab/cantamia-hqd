from datetime import datetime, timedelta, timezone

from cantamia_bot.agent import Agent
from cantamia_bot.config import Settings
from cantamia_bot.storage import Journal, LoggedMessage

from .fakes import FakeAnthropic, FakeRepo, response, text_block, tool_block

CHAT = -100123


def settings(tmp_path):
    return Settings.from_env({
        "TELEGRAM_BOT_TOKEN": "x", "ANTHROPIC_API_KEY": "x", "GITHUB_TOKEN": "x",
        "ALLOWED_CHAT_IDS": str(CHAT), "DB_PATH": str(tmp_path / "j.sqlite3"),
    })


def journal_with_messages(s):
    j = Journal(s.db_path)
    now = datetime.now(timezone.utc)
    j.add(LoggedMessage(CHAT, 1, 11, "Christopher", "Necesito 5 creadores para el viernes", now - timedelta(hours=2)))
    j.add(LoggedMessage(CHAT, 2, 12, "Артур", "Беру базу рассылок", now - timedelta(hours=1), reply_to=1))
    j.add(LoggedMessage(CHAT, 3, 12, "Артур", "очень старое", now - timedelta(days=30)))
    return j


async def test_tool_loop_creates_task_and_answers(tmp_path):
    s = settings(tmp_path)
    repo = FakeRepo({"README.md": "# Cantamía HQ", "plan/2026-12-plan-4-weeks.md": "план"})
    client = FakeAnthropic([
        response([tool_block("tu1", "list_tasks", {})], "tool_use"),
        response([tool_block("tu2", "create_task", {"title": "Шорт-лист креаторов", "owner": "Кристофер",
                                                    "due": "2026-12-12"})], "tool_use"),
        response([text_block("Создал T-0001 для Кристофера.")], "end_turn"),
    ])
    agent = Agent(s, repo, journal_with_messages(s), client=client)

    answer = await agent.run(CHAT, "Максим", "заведи задачу Кристоферу на креаторов")

    assert answer == "Создал T-0001 для Кристофера."
    assert any(p.startswith("tasks/items/T-0001-") for p in repo.files)
    first = client.requests[0]
    assert first["model"] == "claude-opus-5-5"
    assert first["thinking"] == {"type": "adaptive"}
    assert first["fallbacks"] == "default"
    assert "# Cantamía HQ" in first["system"][1]["text"]
    prompt = first["messages"][0]["content"]
    assert "Necesito 5 creadores" in prompt and "(ответ на #1)" in prompt
    assert "очень старое" not in prompt
    # результат инструмента вернулся в том же порядке
    tool_result = client.requests[2]["messages"][-1]["content"][0]
    assert tool_result["tool_use_id"] == "tu2" and not tool_result["is_error"]
    assert "Создано T-0001" in tool_result["content"]


async def test_tool_error_is_reported_not_raised(tmp_path):
    s = settings(tmp_path)
    client = FakeAnthropic([
        response([tool_block("tu1", "read_repo_file", {"path": "../secrets"})], "tool_use"),
        response([text_block("Такого файла нет.")], "end_turn"),
    ])
    agent = Agent(s, FakeRepo(), journal_with_messages(s), client=client)
    assert await agent.run(CHAT, "Артур", "прочитай секреты") == "Такого файла нет."
    result = client.requests[1]["messages"][-1]["content"][0]
    assert result["is_error"] and "Недопустимый путь" in result["content"]


async def test_refusal(tmp_path):
    s = settings(tmp_path)
    client = FakeAnthropic([response([], "refusal")])
    agent = Agent(s, FakeRepo(), journal_with_messages(s), client=client)
    assert "Не могу помочь" in await agent.run(CHAT, "x", "y")
