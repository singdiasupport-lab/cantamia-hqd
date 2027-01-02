import base64
import json

import httpx
import pytest

from cantamia_bot.repo import GitHubRepo, RepoError, check_writable


@pytest.mark.parametrize("path", ["plan/x.md", "README.md", "tasks/items/../team.md", "../x.md",
                                  ".git/config", "tasks/items/a.txt", "reports/chat"])
def test_write_guard_rejects(path):
    with pytest.raises(RepoError):
        check_writable(path)


def test_write_guard_allows():
    assert check_writable("/tasks/items/T-0001-a.md") == "tasks/items/T-0001-a.md"
    assert check_writable("reports/chat/2026-12-08.md") == "reports/chat/2026-12-08.md"


async def test_read_and_write_via_contents_api():
    calls = []

    def handler(req: httpx.Request):
        calls.append(req)
        if req.method == "GET" and req.url.path.endswith("/README.md"):
            return httpx.Response(200, json={"content": base64.b64encode("привет".encode()).decode(), "sha": "abc"})
        if req.method == "GET":
            return httpx.Response(404, json={})
        body = json.loads(req.content)
        assert body["branch"] == "main" and "sha" not in body
        assert base64.b64decode(body["content"]).decode() == "текст"
        return httpx.Response(201, json={})

    client = httpx.AsyncClient(base_url="https://api.github.com", transport=httpx.MockTransport(handler))
    repo = GitHubRepo("t", "org/hq", client=client)
    assert await repo.read("README.md") == ("привет", "abc")
    assert await repo.read("nope.md") is None
    url = await repo.write("reports/chat/2026-12-08.md", "текст", "bot: test")
    assert url == "https://github.com/org/hq/blob/main/reports/chat/2026-12-08.md"
    assert calls[-1].method == "PUT"
