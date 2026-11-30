"""Every public name has a docstring, and every argument of a public
method is described in its ``Args:`` section."""

from __future__ import annotations

import inspect
from typing import Any

import pytest

import meadow
from tests.conftest import API_KEY, BASE_URL


def public_members(owner: Any) -> list[tuple[str, Any]]:
    return [
        (name, member)
        for name, member in inspect.getmembers(owner)
        if not name.startswith("_") and (inspect.isfunction(member) or isinstance(member, property))
    ]


def documented_objects() -> list[tuple[str, Any]]:
    """The exported classes and functions, the resource groups of both
    clients, and the public methods and properties of each."""
    found: list[tuple[str, Any]] = []
    classes: list[type] = []
    for name in meadow.__all__:
        value = getattr(meadow, name)
        if inspect.isclass(value):
            classes.append(value)
        elif inspect.isfunction(value):
            found.append((name, value))
    for client_class in (meadow.Meadow, meadow.AsyncMeadow):
        client = client_class(api_key=API_KEY, base_url=BASE_URL)
        classes += [type(group) for name, group in vars(client).items() if hasattr(group, "_client")]
    for cls in dict.fromkeys(classes):
        found.append((cls.__name__, cls))
        if issubclass(cls, BaseException):
            continue
        for name, member in public_members(cls):
            found.append((f"{cls.__name__}.{name}", member))
    return found


OBJECTS = documented_objects()


@pytest.mark.parametrize(("name", "obj"), OBJECTS, ids=[name for name, _ in OBJECTS])
def test_every_public_name_has_a_docstring(name: str, obj: Any) -> None:
    doc = obj.__doc__ if not isinstance(obj, property) else obj.fget.__doc__  # type: ignore[union-attr]
    assert doc and doc.strip(), f"{name} has no docstring"


METHODS = [(name, obj) for name, obj in OBJECTS if inspect.isfunction(obj) and "." in name]


@pytest.mark.parametrize(("name", "fn"), METHODS, ids=[name for name, _ in METHODS])
def test_every_argument_is_described(name: str, fn: Any) -> None:
    params = [p for p in inspect.signature(fn).parameters if p != "self"]
    doc = inspect.getdoc(fn) or ""
    missing = [p for p in params if f"\n    {p}:" not in doc]
    assert missing == [], f"{name} does not describe {missing}"


def test_the_check_finds_the_groups_and_their_methods() -> None:
    names = {name for name, _ in OBJECTS}
    assert {"Sandboxes.create", "AsyncSandboxes.exec_stream", "Sandbox.wait_running", "SyncCursorPage"} <= names
    assert len(METHODS) > 100
