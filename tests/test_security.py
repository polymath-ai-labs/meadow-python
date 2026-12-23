"""The rules that keep the key and other secrets where they belong."""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

import httpx2 as httpx
import pytest

import meadow
from meadow._sync_api import check_base_url
from meadow.types import (
    CreatedKey,
    DesktopStream,
    ExecAttach,
    MachineSecretPut,
    MCPSecretPut,
    NamedProviderKeyWrite,
    Project,
    ProviderKeyWrite,
    RegistryAuth,
    SshAccess,
    UserAPIKeyPut,
)
from tests.conftest import API_KEY, Recorder, client_for, reply

MACHINE = "mch_0000000000000000000000a1"


@pytest.mark.parametrize("status", [301, 302, 307, 308])
def test_a_redirect_is_never_followed(status: int) -> None:
    recorder = Recorder(reply(status, b"", {"location": "https://elsewhere.example/v1/provider-keys/modal"}))
    client = client_for(recorder, default_headers={"X-Custom-Auth": "custom-secret"})
    with pytest.raises(meadow.APIStatusError) as caught:
        client.provider_keys.set("modal", credentials={"token_id": "ak-0000", "token_secret": "as-0000"})
    assert len(recorder.requests) == 1
    assert recorder.requests[0].url.host == "meadow.test"
    assert caught.value.status_code == status
    assert "redirects are not followed" in caught.value.message
    assert "https://elsewhere.example" in caught.value.message


def test_a_redirect_is_not_followed_even_by_a_client_that_would() -> None:
    hits: list[str] = []

    def handler(request: httpx.Request) -> httpx.Response:
        hits.append(str(request.url))
        if request.url.host == "meadow.test":
            return reply(307, b"", {"location": "https://elsewhere.example/v1/key"})
        return reply(200, {})

    http = httpx.Client(transport=httpx.MockTransport(handler), follow_redirects=True)
    client = meadow.Meadow(api_key=API_KEY, base_url="https://meadow.test", http_client=http)
    with pytest.raises(meadow.APIStatusError):
        client.keys.get_current()
    assert hits == ["https://meadow.test/v1/key"]


@pytest.mark.parametrize(
    ("url", "ok"),
    [
        ("https://api.usemeadow.ai", True),
        ("https://proxy.example/meadow/", True),
        ("http://localhost:8080", True),
        ("http://127.0.0.1:8080", True),
        ("http://[::1]:8080", True),
        ("http://meadow.example", False),
        ("ftp://meadow.example", False),
        ("https://user:pass@meadow.example", False),
        ("https://meadow.example?x=1", False),
        ("https://meadow.example#frag", False),
        ("meadow.example", False),
    ],
)
def test_base_url_rules(url: str, ok: bool) -> None:
    if ok:
        assert check_base_url(url) == url.rstrip("/")
    else:
        with pytest.raises(meadow.MeadowError):
            meadow.Meadow(api_key=API_KEY, base_url=url)


def test_http_needs_the_explicit_option(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("MEADOW_BASE_URL", "http://meadow-dev.example")
    with pytest.raises(meadow.MeadowError, match="allow_insecure_http"):
        meadow.Meadow(api_key=API_KEY)
    client = meadow.Meadow(api_key=API_KEY, allow_insecure_http=True)
    assert client.base_url == "http://meadow-dev.example"


def test_the_client_repr_hides_the_key() -> None:
    for client in (meadow.Meadow(api_key=API_KEY), meadow.AsyncMeadow(api_key=API_KEY)):
        assert API_KEY not in repr(client)
        assert API_KEY not in str(client)


def test_models_keep_secrets_out_of_repr_and_in_to_dict() -> None:
    key = CreatedKey.from_dict(
        {
            "id": "key_0000000000000000000000k1",
            "project_id": "prj_0000000000000000000000p1",
            "name": "ci",
            "scopes": ["machines"],
            "created_at": "2026-01-01T00:00:00Z",
            "secret": "mdw_test_0000000000000000",
        }
    )
    assert "mdw_test_0000000000000000" not in repr(key)
    assert key.secret == "mdw_test_0000000000000000"
    assert key.to_dict()["secret"] == "mdw_test_0000000000000000"

    project = Project.from_dict(
        {
            "id": "prj_0000000000000000000000p1",
            "name": "p",
            "created_at": "2026-01-01T00:00:00Z",
            "restricted": False,
            "webhook_secret": "whsec_0000",
        }
    )
    assert "whsec_0000" not in repr(project)

    ssh = SshAccess.from_dict(
        {"host": "ssh.example", "port": 22, "username": "root", "private_key": "-----BEGIN OPENSSH PRIVATE KEY-----"}
    )
    assert "PRIVATE KEY" not in repr(ssh)

    write = ProviderKeyWrite.from_dict({"credentials": {"api_key": "dtn_0000secret"}})
    assert "dtn_0000secret" not in repr(write)
    assert write.to_dict()["credentials"] == {"api_key": "dtn_0000secret"}


def test_desktop_stream_redacts_ticket_and_urls_in_repr_and_str() -> None:
    fake_secret = "mdw_test_00000000000000000000000000000000"
    viewer_url = f"https://desktop.example/view#{fake_secret}"
    ws_url = f"wss://desktop.example/ws/{fake_secret}"
    stream = DesktopStream.from_dict(
        {
            "object": "desktop_stream",
            "machine_id": MACHINE,
            "provider": "daytona",
            "kind": "meadow_proxy",
            "bearer": True,
            "url": viewer_url,
            "websocket_url": ws_url,
            "ticket": fake_secret,
            "expires_at": "2026-01-01T00:15:00Z",
            "view_only": False,
        }
    )
    assert fake_secret not in repr(stream)
    assert fake_secret not in str(stream)
    assert viewer_url not in repr(stream) and viewer_url not in str(stream)
    assert ws_url not in repr(stream) and ws_url not in str(stream)
    assert stream.ticket == fake_secret
    assert stream.to_dict()["ticket"] == fake_secret


def test_machine_secret_put_redacts_value_in_repr_and_str() -> None:
    fake_secret = "mdw_test_00000000000000000000000000000000"
    put = MachineSecretPut.from_dict({"value": fake_secret, "kind": "env", "target": "GH_TOKEN"})
    assert fake_secret not in repr(put)
    assert fake_secret not in str(put)
    assert put.value == fake_secret
    assert put.to_dict()["value"] == fake_secret


def test_other_credential_models_redact_secrets_in_repr_and_str() -> None:
    fake_secret = "mdw_test_00000000000000000000000000000000"
    ws_url = f"wss://exec.example/ws/{fake_secret}"
    exec_attach = ExecAttach.from_dict(
        {
            "object": "exec_attach",
            "exec_id": "exec_0000000000000000000000e1",
            "machine_id": MACHINE,
            "mode": "write",
            "websocket_url": ws_url,
            "ticket": fake_secret,
            "ticket_expires_at": "2026-01-01T00:01:00Z",
            "expires_at": "2026-01-01T00:55:00Z",
        }
    )
    assert fake_secret not in repr(exec_attach) and fake_secret not in str(exec_attach)
    assert ws_url not in repr(exec_attach) and ws_url not in str(exec_attach)
    assert exec_attach.ticket == fake_secret

    mcp_put = MCPSecretPut.from_dict(
        {"value": fake_secret, "provider_key": "default", "server": "exa", "field": "apiKey"}
    )
    assert fake_secret not in repr(mcp_put) and fake_secret not in str(mcp_put)
    assert mcp_put.value == fake_secret

    reg = RegistryAuth.from_dict(
        {
            "aws_secret_access_key": fake_secret,
            "gcp_service_account_json": f'{{"private_key":"{fake_secret}"}}',
        }
    )
    assert fake_secret not in repr(reg) and fake_secret not in str(reg)
    assert reg.aws_secret_access_key == fake_secret
    assert reg.gcp_service_account_json == f'{{"private_key":"{fake_secret}"}}'

    named = NamedProviderKeyWrite.from_dict({"credentials": {"api_key": fake_secret}})
    assert fake_secret not in repr(named) and fake_secret not in str(named)
    assert fake_secret not in repr(named.credentials) and fake_secret not in str(named.credentials)
    assert named.to_dict()["credentials"] == {"api_key": fake_secret}

    user_str = UserAPIKeyPut.from_dict({"credentials": fake_secret})
    assert fake_secret not in repr(user_str) and fake_secret not in str(user_str)
    assert user_str.to_dict()["credentials"] == fake_secret

    user_obj = UserAPIKeyPut.from_dict({"credentials": {"api_key": fake_secret}})
    assert fake_secret not in repr(user_obj) and fake_secret not in str(user_obj)
    assert fake_secret not in repr(user_obj.credentials) and fake_secret not in str(user_obj.credentials)
    assert user_obj.to_dict()["credentials"] == {"api_key": fake_secret}


def test_error_text_is_bounded_and_redacted() -> None:
    long = "x" * 2000
    body = {
        "error": {"type": "invalid_request", "code": "bad", "message": f"echo {API_KEY} sk-ant-abcdefghijkl {long}"}
    }
    recorder = Recorder(reply(400, body))
    with pytest.raises(meadow.BadRequestError) as caught:
        client_for(recorder).machines.get(MACHINE)
    err = caught.value
    assert API_KEY not in err.message and API_KEY not in str(err)
    assert "sk-ant-abcdefghijkl" not in err.message
    assert len(err.message) <= 503
    assert err.body["error"]["message"].startswith(f"echo {API_KEY}")


def test_unit_tests_never_reach_a_live_meadow() -> None:
    root = Path(__file__).resolve().parent.parent
    env = {**os.environ, "MEADOW_API_KEY": "mdw_test_0000000000000000"}
    env.pop("MEADOW_CONTRACT_TEST", None)
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-m", "contract", "-o", "addopts=", "tests/test_contract.py"],
        cwd=root,
        env=env,
        capture_output=True,
        text=True,
    )
    assert "3 skipped" in result.stdout, result.stdout
