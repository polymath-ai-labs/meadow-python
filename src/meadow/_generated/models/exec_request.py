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
        cwd (str | Unset): Working directory, at most 4096 bytes. Default is the image's working directory. An empty or
            blank value, or one that holds a null byte, returns 400 `parameter_invalid`.
        env (ExecRequestEnv | Unset): Extra environment variables for this command, added to the sandbox's own. Names
            are shell variable names and must not start with `MEADOW_EXEC_ENV_`. Meadow passes the values in the provider's
            own exec call, never in a command line or a file in the sandbox.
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
        restart_on_failure (bool | Unset): Background only, behind `blaxel-process-options`. Automatically restarts the
            command when it exits non-zero (Blaxel only).
             Default: False.
        max_restarts (int | Unset): Background only, requires `restart_on_failure: true`, behind
            `blaxel-process-options`. Maximum restart attempts; `-1` means unlimited
            (Blaxel only).
        wait_for_ports (list[int] | Unset): Background only, behind `blaxel-process-options`. Waits for the command to
            bind these listening ports before returning 202 (Blaxel only).
        tty (bool | Unset): Background only. Runs the command under an interactive terminal (a PTY) that a
            client attaches to with `GET /v1/sandboxes/{sandbox_id}/execs/{exec_id}/attach`.
            Cannot be combined with `stdin` or `timeout_seconds`. Output is never kept:
            reading the exec returns its status and exit code with empty `stdout` and
            `stderr`. At most 4 tty commands run at once in a sandbox (409 past that).
            Supported on E2B and Daytona Linux. Behind the `sandbox-pty` feature flag.
             Default: False.
        cols (int | Unset): With `tty: true`, the terminal width in columns. Default: 80.
        rows (int | Unset): With `tty: true`, the terminal height in rows. Default: 24.
        provider_secrets (list[str] | Unset): Modal only, in the foreground and stream modes. Names of Modal Secrets in
            the
            environment of the provider key the sandbox runs on. Modal adds each Secret's
            keys to this command's environment, so the command can read the values.
            Meadow never reads, stores or logs them. Each name must be on that key's
            `allowed_provider_secrets`, or the call returns 403
            `provider_secret_not_allowed` before Modal is called. A key minted into a
            sandbox gets the same 403 for any name, so code in a sandbox cannot attach
            a Secret to its own command. A key with `sandbox_scope: "own"` gets 404
            `sandbox_not_found` for a sandbox outside its own, before any name is
            read; on its own sandboxes the key's list decides, as it does at create.
            A name Modal does not have fails the call
            with 502. On another provider, or with `background: true`,
            the call returns 400. While the `modal-exec-secrets` feature flag is off the
            call returns 403 `feature_disabled`.
    """

    command: list[str] | str
    cwd: str | Unset = UNSET
    env: ExecRequestEnv | Unset = _attrs_field(default=UNSET, repr=False)
    user: str | Unset = UNSET
    timeout_seconds: int | Unset = UNSET
    stream: bool | Unset = False
    background: bool | Unset = False
    stdin: bool | Unset = False
    restart_on_failure: bool | Unset = False
    max_restarts: int | Unset = UNSET
    wait_for_ports: list[int] | Unset = UNSET
    tty: bool | Unset = False
    cols: int | Unset = 80
    rows: int | Unset = 24
    provider_secrets: list[str] | Unset = UNSET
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

        restart_on_failure = self.restart_on_failure

        max_restarts = self.max_restarts

        wait_for_ports: list[int] | Unset = UNSET
        if not isinstance(self.wait_for_ports, Unset):
            wait_for_ports = self.wait_for_ports

        tty = self.tty

        cols = self.cols

        rows = self.rows

        provider_secrets: list[str] | Unset = UNSET
        if not isinstance(self.provider_secrets, Unset):
            provider_secrets = self.provider_secrets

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
        if restart_on_failure is not UNSET:
            field_dict["restart_on_failure"] = restart_on_failure
        if max_restarts is not UNSET:
            field_dict["max_restarts"] = max_restarts
        if wait_for_ports is not UNSET:
            field_dict["wait_for_ports"] = wait_for_ports
        if tty is not UNSET:
            field_dict["tty"] = tty
        if cols is not UNSET:
            field_dict["cols"] = cols
        if rows is not UNSET:
            field_dict["rows"] = rows
        if provider_secrets is not UNSET:
            field_dict["provider_secrets"] = provider_secrets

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

        restart_on_failure = d.pop("restart_on_failure", UNSET)

        max_restarts = d.pop("max_restarts", UNSET)

        wait_for_ports = cast(list[int], d.pop("wait_for_ports", UNSET))

        tty = d.pop("tty", UNSET)

        cols = d.pop("cols", UNSET)

        rows = d.pop("rows", UNSET)

        provider_secrets = cast(list[str], d.pop("provider_secrets", UNSET))

        exec_request = cls(
            command=command,
            cwd=cwd,
            env=env,
            user=user,
            timeout_seconds=timeout_seconds,
            stream=stream,
            background=background,
            stdin=stdin,
            restart_on_failure=restart_on_failure,
            max_restarts=max_restarts,
            wait_for_ports=wait_for_ports,
            tty=tty,
            cols=cols,
            rows=rows,
            provider_secrets=provider_secrets,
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
