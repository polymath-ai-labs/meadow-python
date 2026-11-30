"""Response size limits, total deadlines, transport errors, redirect and base
URL messages, exit events, the id matrix shared with the Node and Go SDKs,
and what a client exposes to serializers."""

from __future__ import annotations

import gzip
import io
import json
import pickle
import time
import tomllib
import traceback
import urllib.parse
from collections.abc import Callable, Iterator
from pathlib import Path
from typing import Any

import httpx2 as httpx
import pytest

import meadow
from tests.conftest import API_KEY, Recorder, client_for, fixture, reply

SANDBOX = "sbx_0000000000000000000000a1"
SSE = {"content-type": "text/event-stream"}
ROOT = Path(__file__).resolve().parent.parent

# The same matrix is in the Node and Go SDKs' tests.
VALID_IDS = ["sbx_0000a1", "a:b", "a.b", "a-b", "a_b", "...", "a" * 256]
INVALID_IDS = [
    ".",
    "..",
    "%2e%2e",
    "%2f",
    "a/b",
    "a\\b",
    "a b",
    " a",
    "a?b",
    "a#b",
    "",
    "a\x01b",
    "a\n",
    "․․",
    "．．",
    "a" * 257,
]


class Chunks(httpx.SyncByteStream):
    def __init__(self, chunks: list[bytes], pause: float = 0.0) -> None:
        self.chunks = chunks
        self.pause = pause

    def __iter__(self) -> Iterator[bytes]:
        for chunk in self.chunks:
            if self.pause:
                time.sleep(self.pause)
            yield chunk


def streamed(chunks: list[bytes], pause: float = 0.0, headers: dict[str, str] | None = None) -> Any:
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, headers=headers or {}, stream=Chunks(chunks, pause))

    return handler


# Response size and deadlines


def test_a_chunked_answer_with_no_length_stops_at_the_limit() -> None:
    client = client_for(Recorder(streamed([b"x" * 1000] * 10)), max_response_bytes=4000)
    with pytest.raises(meadow.ResponseTooLargeError, match="larger than 4000 bytes"):
        client.keys.get_current()


def test_a_declared_length_smaller_than_the_body_does_not_lift_the_limit() -> None:
    body = json.dumps({"pad": "x" * 5000}).encode()
    client = client_for(Recorder(streamed([body], headers={"content-length": "10"})), max_response_bytes=1000)
    with pytest.raises(meadow.ResponseTooLargeError):
        client.keys.get_current()


def test_a_declared_length_over_the_limit_fails_before_reading() -> None:
    client = client_for(Recorder(streamed([b"{}"], headers={"content-length": "999999"})), max_response_bytes=1000)
    with pytest.raises(meadow.ResponseTooLargeError):
        client.keys.get_current()


def test_a_compressed_answer_is_counted_after_decompression() -> None:
    bomb = gzip.compress(b"0" * 200_000)
    assert len(bomb) < 1000
    client = client_for(Recorder(streamed([bomb], headers={"content-encoding": "gzip"})), max_response_bytes=10_000)
    with pytest.raises(meadow.ResponseTooLargeError):
        client.keys.get_current()


def test_a_compressed_answer_under_the_limit_parses() -> None:
    body = gzip.compress(json.dumps(fixture("sandbox_running.json")).encode())
    client = client_for(Recorder(streamed([body], headers={"content-encoding": "gzip"})))
    assert client.sandboxes.get(SANDBOX).id == SANDBOX


def test_a_slow_drip_ends_at_the_total_deadline() -> None:
    client = client_for(Recorder(streamed([b" "] * 50, pause=0.02)), timeout=0.2)
    started = time.monotonic()
    with pytest.raises(meadow.APITimeoutError):
        client.keys.get_current()
    assert time.monotonic() - started < 0.6


def test_a_download_has_its_own_limit() -> None:
    client = client_for(Recorder(streamed([b"y" * 5000])), max_response_bytes=1000)
    assert client.sandboxes.download_file(SANDBOX, "/tmp/f") == b"y" * 5000
    client = client_for(Recorder(streamed([b"y" * 5000])), max_download_bytes=1000)
    with pytest.raises(meadow.ResponseTooLargeError):
        client.sandboxes.download_file(SANDBOX, "/tmp/f")


def test_download_file_to_streams_and_stops_at_the_limit() -> None:
    out = io.BytesIO()
    client = client_for(Recorder(streamed([b"a" * 100] * 30)), max_response_bytes=10)
    assert client.sandboxes.download_file_to(SANDBOX, "/tmp/f", out) == 3000
    assert out.getvalue() == b"a" * 3000
    client = client_for(Recorder(streamed([b"a" * 100] * 30)), max_download_bytes=1000)
    with pytest.raises(meadow.ResponseTooLargeError):
        client.sandboxes.download_file_to(SANDBOX, "/tmp/f", io.BytesIO())


# Transport errors


def credential_error() -> httpx.ReadError:
    inner = ValueError(f"upstream said Authorization: Bearer {API_KEY}")
    err = httpx.ReadError(f"Authorization: Bearer {API_KEY}")
    err.__cause__ = inner
    return err


def test_a_transport_error_prints_no_credential(no_sleep: list[float]) -> None:
    raised = [credential_error() for _ in range(3)]
    with pytest.raises(meadow.APIConnectionError) as caught:
        client_for(Recorder(*raised)).keys.get_current()
    err = caught.value
    shown = str(err) + repr(err) + "".join(traceback.format_exception(err))
    assert API_KEY not in shown
    assert "ReadError" in str(err)
    assert err.transport_error is raised[-1]


def test_a_timeout_prints_no_credential(no_sleep: list[float]) -> None:
    raised = [httpx.ReadTimeout(f"Bearer {API_KEY}") for _ in range(3)]
    with pytest.raises(meadow.APITimeoutError) as caught:
        client_for(Recorder(*raised)).keys.get_current()
    assert API_KEY not in "".join(traceback.format_exception(caught.value))
    assert caught.value.transport_error is raised[-1]


SIDE_EFFECTS: list[Callable[[meadow.Meadow], Any]] = [
    lambda c: c.images.create(dockerfile="FROM alpine"),
    lambda c: c.projects.update("prj_0000000000000000000000p1", rotate_webhook_secret=True),
]


@pytest.mark.parametrize("call", SIDE_EFFECTS, ids=["image create", "webhook rotation"])
@pytest.mark.parametrize(
    ("failure", "error"),
    [(httpx.ReadTimeout("slow"), meadow.APITimeoutError), (httpx.ReadError("cut"), meadow.APIConnectionError)],
    ids=["timeout", "connection lost"],
)
def test_side_effects_are_not_resent_after_a_lost_answer(
    call: Callable[[meadow.Meadow], Any], failure: Exception, error: type[Exception], no_sleep: list[float]
) -> None:
    recorder = Recorder(failure)
    with pytest.raises(error):
        call(client_for(recorder))
    assert len(recorder.requests) == 1


@pytest.mark.parametrize("call", SIDE_EFFECTS, ids=["image create", "webhook rotation"])
def test_side_effects_are_still_retried_after_a_429(
    call: Callable[[meadow.Meadow], Any], no_sleep: list[float]
) -> None:
    limited = reply(429, {"error": {"type": "rate_limited", "code": "rate_limited", "message": "slow down"}})
    recorder = Recorder(limited, limited, limited)
    with pytest.raises(meadow.RateLimitError):
        call(client_for(recorder))
    assert len(recorder.requests) == 3


# Redirect and base URL messages


@pytest.mark.parametrize(
    ("location", "leak"),
    [
        ("https://mdw_0000000000000000.example/x", "mdw_0000000000000000"),
        (f"https://{API_KEY}.example/", API_KEY),
        ("javascript:alert(document.cookie)", "cookie"),
        ("http://[::1", "[::1"),
        ("", "None"),
    ],
    ids=["token host", "client key host", "javascript", "malformed ipv6", "empty"],
)
def test_a_redirect_message_is_sanitized_and_never_raises_a_parse_error(location: str, leak: str) -> None:
    with pytest.raises(meadow.APIStatusError) as caught:
        client_for(Recorder(reply(302, b"", {"location": location}))).keys.get_current()
    message = caught.value.message
    assert leak not in message
    assert len(message) <= 503


def test_a_redirect_to_another_scheme_names_only_its_origin() -> None:
    with pytest.raises(meadow.APIStatusError) as caught:
        client_for(Recorder(reply(301, b"", {"location": "ftp://files.example/secret/path"}))).keys.get_current()
    assert "ftp://files.example" in caught.value.message
    assert "secret" not in caught.value.message


@pytest.mark.parametrize(
    "url",
    [
        "https://user:hunter2-secret@api.example",
        "https://api.example/?token=hunter2-secret",
        "https://api.example/#hunter2-secret",
        "https://[hunter2-secret",
        "ftp://hunter2-secret.example",
    ],
)
def test_a_rejected_base_url_is_not_echoed(url: str) -> None:
    with pytest.raises(meadow.MeadowError) as caught:
        meadow.Meadow(api_key=API_KEY, base_url=url)
    assert "hunter2-secret" not in str(caught.value) + repr(caught.value)


# Exit events


@pytest.mark.parametrize(
    "data",
    [
        "{}",
        "null",
        '{"exit_code": null}',
        '{"exit_code": "0"}',
        '{"exit_code": true}',
        '{"exit_code": 1.5}',
        '{"exit_code": 256}',
        '{"exit_code": -1}',
    ],
)
def test_an_exit_event_needs_an_integer_exit_code(data: str) -> None:
    body = f"event: exit\ndata: {data}\n\n".encode()
    with pytest.raises(meadow.ExecStreamError, match="exit_code"):
        list(client_for(Recorder(reply(200, body, SSE))).sandboxes.exec_stream(SANDBOX, "x"))


def test_an_exit_event_with_a_code_ends_the_stream() -> None:
    body = b'event: exit\ndata: {"exit_code": 143, "timed_out": true}\n\n'
    events = list(client_for(Recorder(reply(200, body, SSE))).sandboxes.exec_stream(SANDBOX, "x"))
    assert events[-1].exit_code == 143 and events[-1].timed_out


# The id matrix


def two_ids() -> list[tuple[str, Callable[[meadow.Meadow, str, str], Any]]]:
    return [
        ("sandboxes.get_exec", lambda c, a, b: c.sandboxes.get_exec(a, b)),
        ("sandboxes.kill_exec", lambda c, a, b: c.sandboxes.kill_exec(a, b)),
        ("sandboxes.write_stdin", lambda c, a, b: c.sandboxes.write_stdin(a, b, "x")),
    ]


def one_id() -> list[tuple[str, Callable[[meadow.Meadow, str], Any]]]:
    return [
        ("sandboxes.get", lambda c, a: c.sandboxes.get(a)),
        ("sandboxes.delete", lambda c, a: c.sandboxes.delete(a)),
        ("sandboxes.update", lambda c, a: c.sandboxes.update(a, network={"block_all": True})),
        ("sandboxes.wait_running", lambda c, a: c.sandboxes.wait_running(a)),
        ("budgets.get_project", lambda c, a: c.budgets.get_project(a)),
        ("budgets.delete_project", lambda c, a: c.budgets.delete_project(a)),
        ("sandboxes.exec", lambda c, a: c.sandboxes.exec(a, "true")),
        ("sandboxes.exec_background", lambda c, a: c.sandboxes.exec_background(a, "true")),
        ("sandboxes.exec_stream", lambda c, a: list(c.sandboxes.exec_stream(a, "true"))),
        ("sandboxes.get_port_access", lambda c, a: c.sandboxes.get_port_access(a, 8000)),
        ("sandboxes.create_ssh_access", lambda c, a: c.sandboxes.create_ssh_access(a)),
        ("sandboxes.upload_file", lambda c, a: c.sandboxes.upload_file(a, "/tmp/f", b"x")),
        ("sandboxes.download_file", lambda c, a: c.sandboxes.download_file(a, "/tmp/f")),
        ("sandboxes.download_file_to", lambda c, a: c.sandboxes.download_file_to(a, "/tmp/f", io.BytesIO())),
        ("images.get", lambda c, a: c.images.get(a)),
        ("images.delete", lambda c, a: c.images.delete(a)),
        ("projects.get", lambda c, a: c.projects.get(a)),
        ("projects.update", lambda c, a: c.projects.update(a, name="p")),
        ("projects.delete", lambda c, a: c.projects.delete(a)),
        ("keys.get", lambda c, a: c.keys.get(a)),
        ("keys.update", lambda c, a: c.keys.update(a, name="k")),
        ("keys.revoke", lambda c, a: c.keys.revoke(a)),
        ("keys.rotate", lambda c, a: c.keys.rotate(a)),
    ]


def provider_calls() -> list[tuple[str, Callable[[meadow.Meadow, str], Any]]]:
    return [
        ("provider_keys.set", lambda c, a: c.provider_keys.set(a, credentials={"token": "x"})),
        ("provider_keys.delete", lambda c, a: c.provider_keys.delete(a)),
    ]


NOT_FOUND = {"error": {"type": "not_found", "code": "not_found", "message": "no such thing"}}


@pytest.mark.parametrize("bad", INVALID_IDS, ids=repr)
@pytest.mark.parametrize(("name", "call"), one_id(), ids=[n for n, _ in one_id()])
def test_a_bad_id_never_reaches_the_network(name: str, call: Any, bad: str) -> None:
    recorder = Recorder()
    with pytest.raises(meadow.MeadowError, match="invalid id"):
        call(client_for(recorder), bad)
    assert recorder.requests == []


@pytest.mark.parametrize("bad", INVALID_IDS, ids=repr)
@pytest.mark.parametrize(("name", "call"), two_ids(), ids=[n for n, _ in two_ids()])
def test_each_of_two_ids_is_checked(name: str, call: Any, bad: str) -> None:
    for first, second in ((bad, "exec_0000a1"), (SANDBOX, bad)):
        recorder = Recorder()
        with pytest.raises(meadow.MeadowError, match="invalid id"):
            call(client_for(recorder), first, second)
        assert recorder.requests == []


@pytest.mark.parametrize("bad", [*INVALID_IDS, "openai2", "Modal"], ids=repr)
@pytest.mark.parametrize(("name", "call"), provider_calls(), ids=[n for n, _ in provider_calls()])
def test_a_provider_must_be_a_known_slug(name: str, call: Any, bad: str) -> None:
    recorder = Recorder()
    with pytest.raises(meadow.MeadowError, match="invalid id"):
        call(client_for(recorder), bad)
    assert recorder.requests == []


@pytest.mark.parametrize("good", VALID_IDS, ids=lambda v: v[:20])
@pytest.mark.parametrize(("name", "call"), one_id(), ids=[n for n, _ in one_id()])
def test_a_valid_id_is_encoded_once_and_sent(name: str, call: Any, good: str) -> None:
    recorder = Recorder(reply(404, NOT_FOUND))
    try:
        call(client_for(recorder), good)
    except meadow.NotFoundError:
        pass
    assert len(recorder.requests) == 1
    raw_path = recorder.requests[0].url.raw_path.decode().split("?")[0]
    assert f"/{urllib.parse.quote(good, safe='')}" in raw_path


# What a client exposes


def test_a_client_cannot_be_pickled_and_vars_hide_the_key() -> None:
    client = meadow.Meadow(api_key=API_KEY, base_url="https://meadow.example")
    with pytest.raises(TypeError, match="cannot be pickled"):
        pickle.dumps(client)
    assert API_KEY not in repr(vars(client))
    assert API_KEY not in json.dumps(vars(client), default=repr)
    assert client.api_key == API_KEY


def test_the_key_is_still_sent() -> None:
    recorder = Recorder(reply(404, NOT_FOUND))
    with pytest.raises(meadow.NotFoundError):
        client_for(recorder).keys.get_current()
    assert recorder.requests[0].headers["authorization"] == f"Bearer {API_KEY}"


# Notices


def test_third_party_notices_name_the_generator_and_ship() -> None:
    notices = (ROOT / "THIRD_PARTY_NOTICES.md").read_text(encoding="utf-8")
    assert "openapi-python-client" in notices and "MIT License" in notices
    for dep in ("httpx2", "attrs"):
        assert dep in notices
    project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    assert "THIRD_PARTY_NOTICES.md" in project["project"]["license-files"]
    assert "THIRD_PARTY_NOTICES.md" in project["tool"]["hatch"]["build"]["targets"]["sdist"]["include"]
