from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.exec_request_env import ExecRequestEnv


T = TypeVar("T", bound="ExecRequest")


@_attrs_define
class ExecRequest:
    """
    Attributes:
        command (list[str] | str): The command to run. A string runs through `sh -c`. An array is run as given, with no
            shell, and its first entry must not be empty.
        cwd (str | Unset): Working directory, at most 4096 bytes. Default is the image's working directory.
        env (ExecRequestEnv | Unset): Extra environment variables for this command, added to the sandbox's own. Keys
            must not be empty or contain `=`.
        user (str | Unset): User name or uid to run as. Default is the image's user. Letters, digits, `_`, `.`
            and `-`, not starting with `-`. A user that does not exist in the sandbox, or an
            image with no tool to switch users, returns 400. When the image does not run
            as root, `env` may not reach the command.
        timeout_seconds (int | Unset): The command is killed when this many seconds pass. At least 1, with no
            maximum. Default is 600 (10 minutes) for the foreground and stream
            modes. A background command has no default: it runs until it exits, is
            killed, or the sandbox ends.
        stream (bool | Unset): Return the output live as server-sent events. Cannot be combined with `background`.
            Default: False.
        background (bool | Unset): Return at once and keep the command running. Cannot be combined with `stream`.
            Default: False.
        stdin (bool | Unset): Background only. Keeps the command's stdin open so input can be sent later with
            `POST /v1/sandboxes/{sandbox_id}/execs/{exec_id}/stdin`. It cannot be turned
            on after the command starts.
             Default: False.
    """

    command: list[str] | str
    cwd: str | Unset = UNSET
    env: ExecRequestEnv | Unset = _attrs_field(default=UNSET, repr=False)
    user: str | Unset = UNSET
    timeout_seconds: int | Unset = UNSET
    stream: bool | Unset = False
    background: bool | Unset = False
    stdin: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        command: list[str] | str
        if isinstance(self.command, list):
            command = self.command

        else:
            command = self.command

        cwd = self.cwd

        env: dict[str, Any] | Unset = UNSET
        if not isinstance(self.env, Unset):
            env = self.env.to_dict()

        user = self.user

        timeout_seconds = self.timeout_seconds

        stream = self.stream

        background = self.background

        stdin = self.stdin

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "command": command,
            }
        )
        if cwd is not UNSET:
            field_dict["cwd"] = cwd
        if env is not UNSET:
            field_dict["env"] = env
        if user is not UNSET:
            field_dict["user"] = user
        if timeout_seconds is not UNSET:
            field_dict["timeout_seconds"] = timeout_seconds
        if stream is not UNSET:
            field_dict["stream"] = stream
        if background is not UNSET:
            field_dict["background"] = background
        if stdin is not UNSET:
            field_dict["stdin"] = stdin

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.exec_request_env import ExecRequestEnv  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_command(data: object) -> list[str] | str:
            try:
                if not isinstance(data, list):
                    raise TypeError()
                command_type_1 = cast(list[str], data)

                return command_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | str, data)

        command = _parse_command(d.pop("command"))

        cwd = d.pop("cwd", UNSET)

        _env = d.pop("env", UNSET)
        env: ExecRequestEnv | Unset
        if isinstance(_env, Unset):
            env = UNSET
        else:
            env = ExecRequestEnv.from_dict(_env)

        user = d.pop("user", UNSET)

        timeout_seconds = d.pop("timeout_seconds", UNSET)

        stream = d.pop("stream", UNSET)

        background = d.pop("background", UNSET)

        stdin = d.pop("stdin", UNSET)

        exec_request = cls(
            command=command,
            cwd=cwd,
            env=env,
            user=user,
            timeout_seconds=timeout_seconds,
            stream=stream,
            background=background,
            stdin=stdin,
        )

        exec_request.additional_properties = d
        return exec_request

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
