from datetime import date

import pytest

from cantamia_bot.repo import RepoError
from cantamia_bot.tasks import Task, TaskStore, next_id, parse_task, slugify

from .fakes import FakeRepo


def store(repo):
    return TaskStore(repo, today=lambda: date(2026, 12, 8))


def test_render_parse_roundtrip():
    t = Task(id="T-0003", title="Шорт-лист креаторов", owner="Кристофер", due="2026-12-12",
             created="2026-12-07", body="5–8 креаторов с ценами", history=["2026-12-07 создано"])
    back = parse_task(t.render(), "tasks/items/x.md")
    assert (back.id, back.title, back.owner, back.due, back.body, back.history) == (
        t.id, t.title, t.owner, t.due, t.body, t.history)


def test_next_id_and_slug():
    assert next_id([]) == "T-0001"
    assert next_id(["T-0002-a.md", "T-0010-b.md", "README.md"]) == "T-0011"
    assert slugify("Шорт-лист креаторов: México!") == "short-list-kreatorov-mexico"
    assert slugify("!!!") == "task"


async def test_create_list_update():
    repo = FakeRepo()
    s = store(repo)
    t1, url = await s.create("Карта локального вайба", owner="Кристофер", due="2026-12-12", source="договорились в чате")
    t2, _ = await s.create("База рассылок конкурентов", owner="Артур")
    assert t1.id == "T-0001" and t2.id == "T-0002"
    assert url.endswith(t1.path) and t1.path.startswith("tasks/items/T-0001-")
    assert [t.id for t in await s.list(owner="артур")] == ["T-0002"]

    t, _ = await s.update("t-0001", status="doing", note="нашёл 12 аккаунтов")
    assert t.status == "doing"
    assert t.history[-1] == "2026-12-08 статус todo → doing; нашёл 12 аккаунтов"
    assert [x.id for x in await s.list(status="doing")] == ["T-0001"]
    assert len(repo.commits) == 3


async def test_update_rejects_bad_status_and_unknown_id():
    s = store(FakeRepo())
    await s.create("X")
    with pytest.raises(RepoError):
        await s.update("T-0001", status="finished")
    with pytest.raises(RepoError):
        await s.update("T-0099", status="done")


async def test_noop_update_does_not_commit():
    repo = FakeRepo()
    s = store(repo)
    await s.create("X", owner="Артур")
    await s.update("T-0001", owner="Артур")
    assert len(repo.commits) == 1
