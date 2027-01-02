"""Доступ к репозиторию cantamia-hqd через GitHub REST API.

Чтение — любой файл репозитория. Запись — только в разрешённые папки
(`WRITABLE_PREFIXES`), чтобы бот не мог переписать план, финмодель или README.
"""

from __future__ import annotations

import base64
import posixpath

import httpx

WRITABLE_PREFIXES = ("tasks/items/", "reports/chat/")
MAX_READ_CHARS = 60_000


class RepoError(RuntimeError):
    pass


def normalize_path(path: str) -> str:
    path = posixpath.normpath(path.strip().lstrip("/"))
    if path in ("", ".") or path.startswith("..") or path.startswith(".git"):
        raise RepoError(f"Недопустимый путь: {path!r}")
    return path


def check_writable(path: str) -> str:
    path = normalize_path(path)
    if not path.startswith(WRITABLE_PREFIXES) or not path.endswith(".md"):
        raise RepoError(
            f"Запись разрешена только в .md внутри {', '.join(WRITABLE_PREFIXES)}: {path}"
        )
    return path


class GitHubRepo:
    def __init__(self, token: str, repo: str, branch: str = "main", client: httpx.AsyncClient | None = None):
        self.repo = repo
        self.branch = branch
        self._client = client or httpx.AsyncClient(
            base_url="https://api.github.com",
            headers={
                "Authorization": f"Bearer {token}",
                "Accept": "application/vnd.github+json",
                "X-GitHub-Api-Version": "2022-11-28",
                "User-Agent": "cantamia-team-bot",
            },
            timeout=30,
        )

    async def close(self) -> None:
        await self._client.aclose()

    def web_url(self, path: str) -> str:
        return f"https://github.com/{self.repo}/blob/{self.branch}/{path}"

    async def _get(self, path: str) -> httpx.Response:
        return await self._client.get(
            f"/repos/{self.repo}/contents/{path}", params={"ref": self.branch}
        )

    async def read(self, path: str) -> tuple[str, str] | None:
        """Возвращает (текст, sha) или None, если файла нет."""
        path = normalize_path(path)
        r = await self._get(path)
        if r.status_code == 404:
            return None
        r.raise_for_status()
        data = r.json()
        if isinstance(data, list):
            raise RepoError(f"{path} — это папка, используйте list_dir")
        text = base64.b64decode(data["content"]).decode("utf-8", errors="replace")
        return text, data["sha"]

    async def list_dir(self, path: str = "") -> list[dict]:
        path = normalize_path(path) if path.strip("/ ") else ""
        r = await self._get(path)
        if r.status_code == 404:
            return []
        r.raise_for_status()
        data = r.json()
        if not isinstance(data, list):
            raise RepoError(f"{path} — это файл, используйте read")
        return [{"name": d["name"], "path": d["path"], "type": d["type"]} for d in data]

    async def write(self, path: str, text: str, message: str, sha: str | None = None) -> str:
        path = check_writable(path)
        body = {
            "message": message,
            "content": base64.b64encode(text.encode("utf-8")).decode("ascii"),
            "branch": self.branch,
        }
        if sha is None:
            existing = await self.read(path)
            if existing:
                sha = existing[1]
        if sha:
            body["sha"] = sha
        r = await self._client.put(f"/repos/{self.repo}/contents/{path}", json=body)
        if r.status_code == 409:
            raise RepoError("Файл изменился параллельно, повторите запрос")
        r.raise_for_status()
        return self.web_url(path)
