"""Every operation in openapi.yaml has a method on the client, or is named
here as one that has none. The same check runs in the Node and Go SDKs.

- ``WRAPPED``: the operation and the method that sends it. A path that starts
  with ``sandbox.`` is on the ``Sandbox`` handle (``sandbox.files.read``).
- ``NOT_WRAPPED``: operations a client never calls, and why.
- ``GAPS``: operations that still need a method. The failure message of
  ``test_no_operation_is_left_unwrapped`` names every operation in neither
  table, and ``test_the_gaps_are_current`` fails once a gap has a method,
  so the list stays true.
"""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

import meadow
from meadow import types
from tests.conftest import API_KEY, BASE_URL, fixture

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
    "revokeSshAccess": "sandboxes.revoke_ssh_access",
    "uploadFile": "sandbox.files.upload",
    "downloadFile": "sandbox.files.download",
    "deleteFile": "sandbox.files.delete",
    "listFiles": "sandbox.files.list",
    "statFile": "sandbox.files.stat",
    "moveFile": "sandbox.files.move",
    "makeDirectory": "sandbox.files.mkdir",
    "chmodFile": "sandbox.files.chmod",
    "setFilePermissions": "sandbox.files.set_permissions",
    "createSymlink": "sandbox.files.symlink",
    "copyFile": "sandbox.files.copy",
    "searchFileContents": "sandbox.files.search_contents",
    "searchFiles": "sandbox.files.search",
    "findInFiles": "sandbox.files.find",
    "replaceInFiles": "sandbox.files.replace",
    "bulkWriteFiles": "sandbox.files.write_many",
    "bulkReadFiles": "sandbox.files.read_many",
    "signFileLink": "sandbox.files.sign_link",
    "revokeFileLinks": "sandbox.files.revoke_links",
    "watchFiles": "sandbox.files.watch",
    "publishPort": "sandbox.ports.publish",
    "unpublishPort": "sandbox.ports.unpublish",
    "listExecPorts": "sandbox.ports.list_for_exec",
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
    "listModels": "models.list",
    "getModel": "models.get",
    "listGeminiModels": "models.list_gemini",
    "getGeminiModel": "models.get_gemini",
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
    "attachExec": "sandboxes.attach_exec",
    "recoverSandbox": "sandboxes.recover",
    "forkSandbox": "sandboxes.fork",
    "runSandboxCode": "sandbox.code.run",
    "listSandboxCodeContexts": "sandbox.code.list_contexts",
    "deleteSandboxCodeContext": "sandbox.code.delete_context",
    "restartSandboxCodeContext": "sandbox.code.restart_context",
    "getDesktopInfo": "sandbox.desktop.get_info",
    "listDesktopWindows": "sandbox.desktop.list_windows",
    "getDesktopA11yTree": "sandbox.desktop.accessibility.get_tree",
    "findDesktopA11yNodes": "sandbox.desktop.accessibility.find",
    "runDesktopA11yAction": "sandbox.desktop.accessibility.run_action",
    "createMCPToken": "sandboxes.create_mcp_token",
    "listDesktopRecordings": "sandbox.desktop.recordings.list",
    "startDesktopRecording": "sandbox.desktop.recordings.start",
    "deleteDesktopRecording": "sandbox.desktop.recordings.delete",
    "stopDesktopRecording": "sandbox.desktop.recordings.stop",
    "downloadDesktopRecording": "sandbox.desktop.recordings.download",
    "getSandboxMetrics": "sandbox.metrics.get",
    "getSandboxLogs": "sandbox.logs.list",
    "reloadSandboxVolumes": "sandboxes.reload_volumes",
    "mountSandboxSnapshot": "sandbox.mounts.add",
    "unmountSandboxSnapshot": "sandbox.mounts.remove",
    "listSandboxSidecars": "sandbox.sidecars.list",
    "startSandboxSidecar": "sandbox.sidecars.start",
    "getSandboxSidecar": "sandbox.sidecars.get",
    "terminateSandboxSidecar": "sandbox.sidecars.terminate",
    "execInSandboxSidecar": "sandbox.sidecars.exec",
    "downloadSandboxSidecarFile": "sandbox.sidecars.read_file",
    "uploadSandboxSidecarFile": "sandbox.sidecars.write_file",
    "forkVolume": "volumes.fork",
    "getProviderAccountFacts": "providers.get_account",
    "listProviderTemplates": "provider_templates.list",
    "cleanupProviderTemplates": "provider_templates.cleanup",
    "listProviderTemplateTags": "provider_templates.list_tags",
    "assignProviderTemplateTags": "provider_templates.assign_tags",
    "deleteProviderTemplateTags": "provider_templates.delete_tags",
    "getImageBuildLogs": "images.get_build_logs",
    "createSandboxNetwork": "networks.create",
    "listSandboxNetworks": "networks.list",
    "getSandboxNetwork": "networks.get",
    "deleteSandboxNetwork": "networks.delete",
    "listEgressSecrets": "egress_secrets.list",
    "putEgressSecret": "egress_secrets.set",
    "deleteEgressSecret": "egress_secrets.delete",
    "listMCPSecrets": "mcp_secrets.list",
    "putMCPSecret": "mcp_secrets.set",
    "deleteMCPSecret": "mcp_secrets.delete",
    "listE2BWebhooks": "e2b_webhooks.list",
    "createE2BWebhook": "e2b_webhooks.create",
    "deleteE2BWebhook": "e2b_webhooks.delete",
    "putProviderKeyZDR": "provider_keys.set_zdr",
    "deleteProviderKeyZDR": "provider_keys.delete_zdr",
}


# Operations a client of this SDK never calls.
NOT_WRAPPED = {
    "getHealth": "a load balancer's liveness check, with no account",
    "getReady": "a load balancer's readiness check, with no account",
    "getOpenAPISpec": "the spec itself; this SDK is generated from it",
    "receiveE2BWebhook": "E2B calls it, with E2B's signature, not a Meadow key",
    "startBoatOAuth": "opens Boat's sign-in page in a browser, for a signed-in person in the dashboard",
    "finishBoatOAuth": "the browser redirect at the end of Boat's sign-in, not an API call",
    "createPlaygroundKey": "mints a one-call web playground key; dashboard session only, an API key gets 403",
}

# Operations that still need a method. Remove a line when its method lands.
GAPS: set[str] = set()


def spec_operations() -> list[str]:
    spec = yaml.safe_load(SPEC.read_text(encoding="utf-8"))
    return [
        operation["operationId"]
        for item in spec["paths"].values()
        for method, operation in item.items()
        if method in METHODS
    ]


def test_no_operation_is_left_unwrapped() -> None:
    unwrapped = [op for op in spec_operations() if op not in WRAPPED and op not in NOT_WRAPPED and op not in GAPS]
    if unwrapped:
        pytest.fail("operations with no SDK method: " + ", ".join(unwrapped))


def test_the_gaps_are_current() -> None:
    """A gap that now has a method, or that left the spec, is removed from ``GAPS``."""
    assert sorted(GAPS & set(WRAPPED)) == []
    assert sorted(GAPS - set(spec_operations())) == []


def test_the_tables_name_only_operations_in_the_spec() -> None:
    operations = set(spec_operations())
    assert sorted(set(WRAPPED) - operations) == []
    assert sorted(set(NOT_WRAPPED) - operations) == []
    assert sorted(set(WRAPPED) & set(NOT_WRAPPED)) == []


def resolve(root: object, path: str) -> object:
    target: object = root
    for part in path.split("."):
        target = getattr(target, part, None)
    return target


@pytest.mark.parametrize("owner", [meadow.Meadow, meadow.AsyncMeadow])
def test_every_named_method_exists(owner: type) -> None:
    client = owner(api_key=API_KEY, base_url=BASE_URL)
    handle_class = meadow.Sandbox if owner is meadow.Meadow else meadow.AsyncSandbox
    sandbox = handle_class(client, types.Sandbox.from_dict(fixture("sandbox_running.json")))
    missing = []
    for path in WRAPPED.values():
        if path.startswith("sandbox."):
            found = resolve(sandbox, path.removeprefix("sandbox."))
        else:
            found = resolve(client, path)
        if not callable(found):
            missing.append(path)
    assert missing == []
