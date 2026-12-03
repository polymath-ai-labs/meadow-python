"""The base of every generated enum. Written by scripts/open_enums.py."""

from enum import StrEnum
from typing import Any


class OpenStrEnum(StrEnum):
    """A ``StrEnum`` that also takes a string it does not list.

    ``SandboxStatus("hibernating")`` gives a member whose ``value`` is
    ``"hibernating"`` and that equals that string, so an answer from a newer
    Meadow still parses. It is not one of the listed members: compare
    ``status == "hibernating"`` or ``status.value``. A value that is not a
    string raises ValueError, as it does for any enum.
    """

    @classmethod
    def _missing_(cls, value: object) -> Any:
        if not isinstance(value, str):
            return None
        member = str.__new__(cls, value)
        member._name_ = "UNKNOWN"
        member._value_ = value
        return member
