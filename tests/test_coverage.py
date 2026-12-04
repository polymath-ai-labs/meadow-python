"""Every operation in openapi.yaml has a method on the client. The same check
runs in the Node and Go SDKs: a new operation in the spec fails it until it is
wrapped and added here."""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

import meadow
from tests.conftest import API_KEY, BASE_URL

SPEC = Path(__file__).resolve().parent.parent / "openapi.yaml"
METHODS = ("get", "put", "post", "delete", "patch")

# Operation id -> the client method that sends it.
WRAPPED = {
    "createSandbox": "sandboxes.create",
    "listSandboxes": "sandboxes.list",
    "routeSandbox": "sandboxes.preview_route",
    "getSandbox": "sandboxes.get",
    "updateSandbox": "sandboxes.update",
    "deleteSandbox": "sandboxes.delete",
    "execInSandbox": "sandboxes.exec",
    "getExec": "sandboxes.get_exec",
    "killExec": "sandboxes.kill_exec",
    "writeExecStdin": "sandboxes.write_stdin",
    "getPort": "sandboxes.get_port_access",
    "createSshAccess": "sandboxes.create_ssh_access",
    "uploadFile": "sandboxes.upload_file",
    "downloadFile": "sandboxes.download_file",
    "pauseSandbox": "sandboxes.pause",
    "resumeSandbox": "sandboxes.resume",
    "createSnapshot": "sandboxes.snapshot",
    "getDesktopScreen": "sandboxes.get_desktop_screen",
    "sendDesktopInput": "sandboxes.send_desktop_input",
    "getDesktopStream": "sandboxes.get_desktop_stream",
    "listSnapshots": "snapshots.list",
    "getSnapshot": "snapshots.get",
    "deleteSnapshot": "snapshots.delete",
    "createVolume": "volumes.create",
    "listVolumes": "volumes.list",
    "getVolume": "volumes.get",
    "deleteVolume": "volumes.delete",
    "listProviders": "providers.list",
    "getProvider": "providers.get",
    "createImage": "images.create",
    "listImages": "images.list",
    "getImage": "images.get",
    "deleteImage": "images.delete",
    "createBuildContext": "images.create_build_context",
    "createProject": "projects.create",
    "listProjects": "projects.list",
    "getProject": "projects.get",
    "updateProject": "projects.update",
    "deleteProject": "projects.delete",
    "listProjectMembers": "projects.list_members",
    "addProjectMember": "projects.add_member",
    "removeProjectMember": "projects.remove_member",
    "getProjectBudget": "budgets.get_project",
    "putProjectBudget": "budgets.set_project",
    "deleteProjectBudget": "budgets.delete_project",
    "getAccountBudget": "budgets.get",
    "putAccountBudget": "budgets.set",
    "deleteAccountBudget": "budgets.delete",
    "createKey": "keys.create",
    "listKeys": "keys.list",
    "getCurrentKey": "keys.get_current",
    "getKey": "keys.get",
    "updateKey": "keys.update",
    "revokeKey": "keys.revoke",
    "rotateKey": "keys.rotate",
    "listProviderKeys": "provider_keys.list",
    "putProviderKey": "provider_keys.set",
    "deleteProviderKey": "provider_keys.delete",
    "verifyProviderKey": "provider_keys.verify",
    "putNamedProviderKey": "provider_keys.set_key",
    "updateNamedProviderKey": "provider_keys.update_key",
    "deleteNamedProviderKey": "provider_keys.delete_key",
    "verifyNamedProviderKey": "provider_keys.verify_key",
    "reorderProviderKeys": "provider_keys.reorder",
    "listModalEnvironments": "provider_keys.list_modal_environments",
    "listAgentCredentials": "agent_credentials.list",
    "putAgentCredential": "agent_credentials.put",
    "putNamedAgentCredential": "agent_credentials.put",
    "deleteAgentCredential": "agent_credentials.delete",
    "deleteNamedAgentCredential": "agent_credentials.delete",
    "listAuditLogs": "audit_logs.list",
    "getUsage": "usage.get",
    "listUsageRequests": "usage.list_requests",
    "getPricing": "usage.get_pricing",
    "getRetention": "usage.get_retention",
    "getGeneration": "usage.get_generation",
    "listMembers": "members.list",
    "updateMember": "members.update",
    "removeMember": "members.remove",
    "listInvites": "invites.list",
    "createInvite": "invites.create",
    "revokeInvite": "invites.revoke",
    "resendInvite": "invites.resend",
    "acceptInvite": "invites.accept",
    "getInviteLink": "invites.get_link",
    "getMe": "me.get",
    "getMyPreferences": "me.get_preferences",
    "putMyPreferences": "me.set_preferences",
    "createAccessRequest": "access_requests.create",
}


def spec_operations() -> list[str]:
    spec = yaml.safe_load(SPEC.read_text(encoding="utf-8"))
    return [
        operation["operationId"]
        for item in spec["paths"].values()
        for method, operation in item.items()
        if method in METHODS
    ]


def test_no_operation_is_left_unwrapped() -> None:
    unwrapped = [op for op in spec_operations() if op not in WRAPPED]
    assert unwrapped == []


def test_the_table_names_only_operations_in_the_spec() -> None:
    assert sorted(set(WRAPPED) - set(spec_operations())) == []


@pytest.mark.parametrize("owner", [meadow.Meadow, meadow.AsyncMeadow])
def test_every_named_method_exists(owner: type) -> None:
    client = owner(api_key=API_KEY, base_url=BASE_URL)
    missing = []
    for path in WRAPPED.values():
        group, name = path.split(".")
        if not callable(getattr(getattr(client, group, None), name, None)):
            missing.append(path)
    assert missing == []
