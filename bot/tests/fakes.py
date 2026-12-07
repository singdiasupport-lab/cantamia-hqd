from types import SimpleNamespace

from cantamia_bot.repo import check_writable, normalize_path


class FakeRepo:
    repo = "org/hq"
    branch = "main"

    def __init__(self, files=None):
        self.files = dict(files or {})
        self.commits = []

    def web_url(self, path):
        return f"https://github.com/{self.repo}/blob/{self.branch}/{path}"

    async def read(self, path):
        path = normalize_path(path)
        if path not in self.files:
            return None
        return self.files[path], f"sha-{len(self.files[path])}"

    async def list_dir(self, path=""):
        prefix = (normalize_path(path) + "/") if path else ""
        seen = {}
        for p in self.files:
            if p.startswith(prefix):
                rest = p[len(prefix):]
                name = rest.split("/")[0]
                seen[name] = {"name": name, "path": prefix + name, "type": "dir" if "/" in rest else "file"}
        return sorted(seen.values(), key=lambda d: d["name"])

    async def write(self, path, text, message, sha=None):
        path = check_writable(path)
        self.files[path] = text
        self.commits.append((path, message))
        return self.web_url(path)


def text_block(text):
    return SimpleNamespace(type="text", text=text)


def tool_block(id, name, input):
    return SimpleNamespace(type="tool_use", id=id, name=name, input=input)


def response(content, stop_reason):
    return SimpleNamespace(content=content, stop_reason=stop_reason)


class FakeAnthropic:
    def __init__(self, responses):
        self.responses = list(responses)
        self.requests = []
        self.beta = SimpleNamespace(messages=SimpleNamespace(create=self._create))

    async def _create(self, **kwargs):
        self.requests.append({**kwargs, "messages": list(kwargs["messages"])})
        return self.responses.pop(0)
