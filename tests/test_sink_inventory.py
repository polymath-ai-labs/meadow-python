"""Every sink goes through its one helper.

This test parses the package's own source, every ``.py`` file under
``src/meadow`` at any depth except ``_generated``, and fails with file and
line when a sink skips its helper:

- (a) error text: every error built anywhere (raised at once or first kept
  in a variable) takes a message that is a constant, a call to
  ``safe_text``/``sanitize``, or an f-string of listed constants; there is no
  ``raise ... from <exception>``; no logging, ``print`` or ``warnings``; and
  the classes that define ``__repr__``/``__str__`` are exactly those listed.
- (b) response bodies: only ``_body_chunks`` reads a response stream, only
  ``_operations`` reads ``.json()``/``.content``/``.text`` of a bounded
  answer, and only ``read_source`` calls ``.read()`` on an upload source.
- (c) printed config: a ``__repr__``/``__str__`` shows ``base_url`` only
  through ``origin()`` and never touches the key or headers, and every
  dataclass either has ``repr=False`` or a listed ``__repr__``.
- (d) ids: only ``_operations._call`` builds a ``Call`` and calls
  ``check_path``; hand-written code never percent-encodes.
"""

from __future__ import annotations

import ast
from collections.abc import Iterator
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent / "src" / "meadow"


def source_files(root: Path) -> list[Path]:
    return sorted(p for p in root.rglob("*.py") if "_generated" not in p.relative_to(root).parts)


FILES = source_files(SRC)

SAFE_BUILDERS = {"safe_text", "sanitize"}
ALLOWED_INTERPOLATIONS = {"limit", "MAX_LINE", "MAX_EVENT", "DEFAULT_BASE_URL", "type(self).__name__"}
ALLOWED_MESSAGE_EXPRESSIONS = {"err.safe_message"}
# Names that hold an already-sanitized message, per file.
SANITIZED_NAMES = {"_exceptions.py": {"message"}}
REPR_INVENTORY = {
    ("_async_api.py", "_Secret", "__repr__"),
    ("_async_api.py", "AsyncMeadow", "__repr__"),
    ("_async_api.py", "AsyncSandbox", "__repr__"),
    ("_async_api.py", "AsyncSandboxFiles", "__repr__"),
    ("_async_api.py", "AsyncSandboxPorts", "__repr__"),
    ("_async_api.py", "_AsyncSandboxGroup", "__repr__"),
    ("_sync_api.py", "_Secret", "__repr__"),
    ("_sync_api.py", "Meadow", "__repr__"),
    ("_sync_api.py", "Sandbox", "__repr__"),
    ("_sync_api.py", "SandboxFiles", "__repr__"),
    ("_sync_api.py", "SandboxPorts", "__repr__"),
    ("_sync_api.py", "_SandboxGroup", "__repr__"),
    ("_exceptions.py", "CommandFailedError", "__repr__"),
    ("_exceptions.py", "APIConnectionError", "__repr__"),
    ("_exceptions.py", "InvalidResponseError", "__repr__"),
    ("_exceptions.py", "APIStatusError", "__repr__"),
    ("_exceptions.py", "APIStatusError", "__str__"),
    ("_streaming.py", "ExecEvent", "__repr__"),
    ("_streaming.py", "FileWatchEvent", "__repr__"),
    ("_streaming.py", "CodeRunEvent", "__repr__"),
    ("_operations.py", "NotGiven", "__repr__"),
}
STREAM_READS = {
    "aiter_bytes",
    "iter_bytes",
    "aiter_raw",
    "iter_raw",
    "aiter_lines",
    "iter_lines",
    "aiter_text",
    "iter_text",
    "aread",
}
BODY_ATTRS = {"json", "content", "text"}
# Receivers of .content/.text/.json that are not responses: the request
# being built, and an event's own text.
REQUEST_RECEIVERS = {"call", "self"}
SECRET_ATTRS = {"api_key", "session_token", "_key", "_headers", "_value"}
LOGGING = {"print", "logging", "logger", "log", "warnings"}


def walk(tree: ast.AST) -> Iterator[tuple[ast.AST, list[ast.AST]]]:
    """Each node with the stack of classes and functions around it."""

    def visit(node: ast.AST, stack: list[ast.AST]) -> Iterator[tuple[ast.AST, list[ast.AST]]]:
        yield node, stack
        inner = [*stack, node] if isinstance(node, ast.ClassDef | ast.FunctionDef | ast.AsyncFunctionDef) else stack
        for child in ast.iter_child_nodes(node):
            yield from visit(child, inner)

    yield from visit(tree, [])


def function_name(stack: list[ast.AST]) -> str | None:
    for node in reversed(stack):
        if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef):
            return node.name
    return None


def class_name(stack: list[ast.AST]) -> str | None:
    for node in reversed(stack):
        if isinstance(node, ast.ClassDef):
            return node.name
    return None


def callee(node: ast.Call) -> str:
    func = node.func
    return func.id if isinstance(func, ast.Name) else func.attr if isinstance(func, ast.Attribute) else ""


def root_name(node: ast.AST) -> str:
    while isinstance(node, ast.Attribute):
        node = node.value
    return node.id if isinstance(node, ast.Name) else ""


def safe_message(node: ast.AST, filename: str) -> bool:
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return True
    if isinstance(node, ast.Call) and callee(node) in SAFE_BUILDERS:
        return True
    if isinstance(node, ast.JoinedStr):
        return all(
            ast.unparse(part.value) in ALLOWED_INTERPOLATIONS
            for part in node.values
            if isinstance(part, ast.FormattedValue)
        )
    if isinstance(node, ast.Name) and node.id in SANITIZED_NAMES.get(filename, set()):
        return True
    return ast.unparse(node) in ALLOWED_MESSAGE_EXPRESSIONS


def is_dataclass(cls: ast.ClassDef) -> tuple[bool, bool]:
    """(is a dataclass, has repr=False)."""
    for deco in cls.decorator_list:
        name = deco.func if isinstance(deco, ast.Call) else deco
        if (isinstance(name, ast.Name) and name.id == "dataclass") or (
            isinstance(name, ast.Attribute) and name.attr == "dataclass"
        ):
            off = isinstance(deco, ast.Call) and any(
                k.arg == "repr" and isinstance(k.value, ast.Constant) and k.value.value is False for k in deco.keywords
            )
            return True, off
    return False, False


def violations(files: list[Path] | None = None) -> list[str]:
    found: list[str] = []
    reprs: set[tuple[str, str, str]] = set()
    for path in files if files is not None else FILES:
        name = path.name
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node, stack in walk(tree):
            where = f"{name}:{getattr(node, 'lineno', 0)}"
            fn = function_name(stack)
            # (a) errors: built anywhere, raised with no chained cause
            if isinstance(node, ast.Raise) and node.cause is not None:
                if not (isinstance(node.cause, ast.Constant) and node.cause.value is None):
                    found.append(f"{where}: raise ... from an exception chains raw text; use from None")
            if isinstance(node, ast.Call) and callee(node).endswith("Error"):
                message = (
                    node.args[0] if node.args else next((k.value for k in node.keywords if k.arg == "message"), None)
                )
                if message is not None and not safe_message(message, name):
                    found.append(f"{where}: error message {ast.unparse(message)!r} skips safe_text")
            if isinstance(node, ast.Call) and (
                (isinstance(node.func, ast.Name) and node.func.id == "print")
                or root_name(node.func) in LOGGING - {"print"}
            ):
                found.append(f"{where}: logging or print writes outside values")
            # (a) and (c) printed forms
            if isinstance(node, ast.FunctionDef) and node.name in ("__repr__", "__str__", "__format__"):
                reprs.add((name, class_name(stack) or "", node.name))
                for inner, _ in walk(node):
                    if isinstance(inner, ast.Attribute) and inner.attr in SECRET_ATTRS:
                        found.append(f"{name}:{inner.lineno}: {node.name} touches {inner.attr}")
                    if isinstance(inner, ast.Attribute) and inner.attr == "base_url":
                        parents = [n for n in ast.walk(node) if isinstance(n, ast.Call) and callee(n) == "origin"]
                        if not any(inner in ast.walk(p) for p in parents):
                            found.append(f"{name}:{inner.lineno}: {node.name} prints base_url without origin()")
            if isinstance(node, ast.ClassDef):
                dataclass, repr_off = is_dataclass(node)
                own_repr = any(isinstance(b, ast.FunctionDef) and b.name == "__repr__" for b in node.body)
                if dataclass and not repr_off and not own_repr:
                    found.append(f"{where}: dataclass {node.name} prints every field; set repr=False")
            # (b) body reads
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
                attr = node.func.attr
                if attr in STREAM_READS and fn != "_body_chunks":
                    found.append(f"{where}: {attr}() outside _body_chunks")
                if attr == "read" and not node.args and fn not in ("_body_chunks", "read_source"):
                    found.append(f"{where}: .read() outside read_source")
            if (
                isinstance(node, ast.Attribute)
                and node.attr in BODY_ATTRS
                and root_name(node.value) not in REQUEST_RECEIVERS
                and name != "_operations.py"
            ):
                found.append(f"{where}: .{node.attr} of a response outside _operations")
            # (d) ids and paths
            if isinstance(node, ast.Call) and callee(node) == "Call" and fn != "_call":
                found.append(f"{where}: Call built outside _operations._call")
            if isinstance(node, ast.Call) and callee(node) == "check_path" and fn != "_call":
                found.append(f"{where}: check_path called outside _operations._call")
            if isinstance(node, ast.Call) and callee(node) in ("quote", "quote_plus"):
                found.append(f"{where}: percent-encoding in hand-written code")
    if files is None:
        for item in sorted(reprs ^ REPR_INVENTORY):
            found.append(f"printed-form inventory differs: {item}")
    else:
        for item in sorted(reprs - REPR_INVENTORY):
            found.append(f"printed-form inventory differs: {item}")
    return found


def test_every_sink_goes_through_its_helper() -> None:
    assert violations() == []


def test_files_are_found_at_any_depth(tmp_path: Path) -> None:
    (tmp_path / "sub" / "deeper").mkdir(parents=True)
    (tmp_path / "_generated").mkdir()
    for rel in ("a.py", "sub/b.py", "sub/deeper/c.py", "_generated/d.py"):
        (tmp_path / rel).write_text("", encoding="utf-8")
    assert [p.relative_to(tmp_path).as_posix() for p in source_files(tmp_path)] == [
        "a.py",
        "sub/b.py",
        "sub/deeper/c.py",
    ]


PLANTED = {
    "stream read": ("def f(response):\n    for c in response.iter_bytes():\n        pass\n", "outside _body_chunks"),
    "read through another name": ("def f(r):\n    return r.read()\n", "outside read_source"),
    "json of a response": ("def f(resp):\n    return resp.json()\n", "of a response outside _operations"),
    "raw message raised": ("def f(sid):\n    raise MeadowError(f'no {sid}')\n", "skips safe_text"),
    "raw message kept then raised": ("def f(x):\n    err = MeadowError(x)\n    raise err\n", "skips safe_text"),
    "concatenated message": ("def f(x):\n    raise MeadowError('bad ' + x)\n", "skips safe_text"),
    "chained cause": ("def f(e):\n    raise MeadowError('x') from e\n", "from None"),
    "logging": ("import logging\ndef f(x):\n    logging.warning(x)\n", "logging or print"),
    "print": ("def f(x):\n    print(x)\n", "logging or print"),
    "implicit dataclass repr": (
        "from dataclasses import dataclass\n@dataclass\nclass D:\n    key: str\n",
        "prints every field",
    ),
    "base url in repr": ("class C:\n    def __repr__(self):\n        return self.base_url\n", "without origin()"),
    "new printed form": ("class C:\n    def __repr__(self):\n        return 'C'\n", "inventory differs"),
    "call built elsewhere": ("def f():\n    return Call(method='GET', path='/v1/x', parse=None)\n", "Call built"),
    "percent-encoding": ("from urllib.parse import quote\ndef f(x):\n    return quote(x)\n", "percent-encoding"),
}


def test_each_planted_sink_is_caught(tmp_path: Path) -> None:
    sub = tmp_path / "newpkg"
    sub.mkdir()
    for label, (code, expected) in PLANTED.items():
        bad = sub / f"{label.replace(' ', '_')}.py"
        bad.write_text(code, encoding="utf-8")
        found = "\n".join(violations(source_files(tmp_path)))
        assert expected in found, f"{label}: {found}"
        bad.unlink()
