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
    "createMachine": "machines.create",
    "listMachines": "machines.list",
    "routeMachine": "machines.preview_route",
    "getMachine": "machines.get",
    "getMachineStatus": "machines.status",
    "updateMachine": "machines.update",
    "deleteMachine": "machines.delete",
    "execInMachine": "machines.exec",
    "getExec": "machines.get_exec",
    "killExec": "machines.kill_exec",
    "writeExecStdin": "machines.write_stdin",
    "getPort": "machines.get_port_access",
    "createSshAccess": "machines.create_ssh_access",
    "uploadFile": "machines.upload_file",
    "downloadFile": "machines.download_file",
    "pauseMachine": "machines.pause",
    "resumeMachine": "machines.resume",
    "createSnapshot": "machines.snapshot",
    "getDesktopScreen": "machines.get_desktop_screen",
    "sendDesktopInput": "machines.send_desktop_input",
    "getDesktopStream": "machines.get_desktop_stream",
    "revokeSshAccess": "machines.revoke_ssh_access",
    "publishPort": "machines.publish_port",
    "unpublishPort": "machines.unpublish_port",
    "forkMachine": "machines.fork",
    "recoverMachine": "machines.recover",
    "attachMachineAgentSignIn": "machines.attach_agent_sign_in",
    "attachMachineSecret": "machines.attach_machine_secret",
    "getMachineLogs": "machines.logs",
    "getMachineMetrics": "machines.metrics",
    "reloadMachineVolumes": "machines.reload_volumes",
    "runMachineCode": "machines.run_code",
    "runDesktopActions": "machines.desktop_actions",
    "deleteFile": "machines.delete_file",
    "listFiles": "machines.list_files",
    "statFile": "machines.stat_file",
    "moveFile": "machines.move_file",
    "makeDirectory": "machines.make_directory",
    "chmodFile": "machines.chmod_file",
    "setFilePermissions": "machines.set_file_permissions",
    "createSymlink": "machines.create_symlink",
    "copyFile": "machines.copy_file",
    "searchFileContents": "machines.search_file_contents",
    "searchFiles": "machines.search_files",
    "findInFiles": "machines.find_in_files",
    "replaceInFiles": "machines.replace_in_files",
    "bulkWriteFiles": "machines.write_files",
    "bulkReadFiles": "machines.read_files",
    "signFileLink": "machines.sign_file_link",
    "revokeFileLinks": "machines.revoke_file_links",
    "createMachineNetwork": "networks.create",
    "listMachineNetworks": "networks.list",
    "getMachineNetwork": "networks.get",
    "deleteMachineNetwork": "networks.delete",
    "listEgressSecrets": "egress_secrets.list",
    "putEgressSecret": "egress_secrets.set",
    "deleteEgressSecret": "egress_secrets.delete",
    "listMachineSecrets": "machine_secrets.list",
    "putMachineSecret": "machine_secrets.set",
    "deleteMachineSecret": "machine_secrets.delete",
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
    "getProjectAlertPreferences": "projects.get_alert_preferences",
    "putProjectAlertPreferences": "projects.set_alert_preferences",
    "getProjectBudget": "budgets.get_project",
    "putProjectBudget": "budgets.set_project",
    "deleteProjectBudget": "budgets.delete_project",
    "patchProjectBudgetNotificationChannel": "budgets.update_project_notification_channel",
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


# Operations in the spec that this version has no method for, with why. A
# new operation still fails the check below until it is wrapped or listed here.
NOT_WRAPPED = {
    **dict.fromkeys(
        [
            "attachExec",
            "listExecPorts",
            "watchFiles",
            "listMachineCodeContexts",
            "deleteMachineCodeContext",
            "restartMachineCodeContext",
            "getDesktopInfo",
            "listDesktopWindows",
            "getDesktopA11yTree",
            "findDesktopA11yNodes",
            "runDesktopA11yAction",
            "createMCPToken",
            "listDesktopRecordings",
            "startDesktopRecording",
            "deleteDesktopRecording",
            "stopDesktopRecording",
            "downloadDesktopRecording",
            "mountMachineSnapshot",
            "unmountMachineSnapshot",
            "listMachineSidecars",
            "startMachineSidecar",
            "getMachineSidecar",
            "terminateMachineSidecar",
            "execInMachineSidecar",
            "downloadMachineSidecarFile",
            "uploadMachineSidecarFile",
            "forkVolume",
            "getProviderAccountFacts",
            "listProviderTemplates",
            "cleanupProviderTemplates",
            "listProviderTemplateTags",
            "assignProviderTemplateTags",
            "deleteProviderTemplateTags",
            "getImageBuildLogs",
            "putProviderKeyZDR",
            "deleteProviderKeyZDR",
            "listMCPSecrets",
            "putMCPSecret",
            "deleteMCPSecret",
            "listE2BWebhooks",
            "createE2BWebhook",
            "deleteE2BWebhook",
            "createPlaygroundKey",
            "createMachineConnection",
            "deleteMachineConnection",
            "promptMachineAgent",
            "listMachineConversations",
            "steerMachineAgent",
            "interruptMachineAgent",
            "streamMachineEvents",
            "startMachineAgentLogin",
            "getMachineAgentLogin",
            "submitMachineAgentLoginCode",
            "cancelMachineAgentLogin",
            "createMachineEnvironment",
            "listMachineEnvironments",
            "getMachineEnvironment",
            "updateMachineEnvironment",
            "deleteMachineEnvironment",
            "addMachineEnvironmentRepo",
            "deleteMachineEnvironmentRepo",
            "listCIInstallations",
            "createCIInstallation",
            "updateCIInstallation",
            "deleteCIInstallation",
            "listCIJobs",
            "runCIConformance",
            "purgeCICaches",
            "createBYOCPairing",
            "approveBYOCPairing",
            "cancelBYOCPairing",
            "pollBYOCPairing",
            "listBYOCNodes",
            "revokeBYOCNode",
        ],
        "not yet wrapped",
    ),
    **dict.fromkeys(
        [
            "createMyWorkspace",
            "dashboardRouteMachine",
            "dashboardRunMachine",
            "dashboardPauseMachine",
            "dashboardResumeMachine",
            "dashboardExtendMachine",
            "consumeCIOAuthNonce",
        ],
        "dashboard-only session route",
    ),
    **dict.fromkeys(
        [
            "byocAgentHeartbeat",
            "byocAgentPoll",
            "byocAgentPrepareAck",
            "byocAgentStartAck",
            "byocAgentComplete",
        ],
        "BYOC node agent protocol",
    ),
    "receiveGitHubCIWebhook": "called by GitHub, not by a client",
    # StarSling's own account, run and billing views, passed through Meadow.
    **dict.fromkeys(
        [
            "getStarSlingInfo",
            "requestStarSlingDeviceCode",
            "exchangeStarSlingDeviceCode",
            "getStarSlingMe",
            "getStarSlingWhoami",
            "listStarSlingOrgs",
            "listStarSlingUnclaimedInstallations",
            "listStarSlingLabels",
            "listStarSlingRuns",
            "getStarSlingRun",
            "listStarSlingJobs",
            "getStarSlingJob",
            "getStarSlingLogs",
            "getStarSlingSkillPin",
            "diagnoseStarSlingFailure",
            "getStarSlingTime",
            "getStarSlingTop",
            "getStarSlingUsage",
            "getStarSlingBill",
            "listStarSlingBillHistory",
            "resolveStarSlingTarget",
            "listStarSlingDiskPresets",
            "listStarSlingDisks",
            "deleteStarSlingDisk",
        ],
        "provider-specific pass-through",
    ),
    "startBoatOAuth": "a browser redirect, not an API call",
    "finishBoatOAuth": "a browser redirect, not an API call",
    "receiveBoatWebhook": "called by Boat, not by a client",
    "receiveE2BWebhook": "called by E2B, not by a client",
    "signOut": "ends a browser session",
    "getHealth": "a service probe",
    "getReady": "a service probe",
    "getOpenAPISpec": "the spec itself",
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
    unwrapped = [op for op in spec_operations() if op not in WRAPPED and op not in NOT_WRAPPED]
    assert unwrapped == []


def test_the_table_names_only_operations_in_the_spec() -> None:
    assert sorted(set(WRAPPED) - set(spec_operations())) == []
    assert sorted(set(NOT_WRAPPED) - set(spec_operations())) == []
    assert sorted(set(WRAPPED) & set(NOT_WRAPPED)) == []


@pytest.mark.parametrize("owner", [meadow.Meadow, meadow.AsyncMeadow])
def test_every_named_method_exists(owner: type) -> None:
    client = owner(api_key=API_KEY, base_url=BASE_URL)
    missing = []
    for path in WRAPPED.values():
        group, name = path.split(".")
        if not callable(getattr(getattr(client, group, None), name, None)):
            missing.append(path)
    assert missing == []
