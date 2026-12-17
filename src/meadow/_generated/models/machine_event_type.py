from ..open_enum import OpenStrEnum


class MachineEventType(OpenStrEnum):
    MACHINE_CREATING = "machine.creating"
    MACHINE_EGRESS_CAP_REACHED = "machine.egress_cap_reached"
    MACHINE_EXPIRING = "machine.expiring"
    MACHINE_FAILED = "machine.failed"
    MACHINE_PAUSED = "machine.paused"
    MACHINE_PROVIDER_FAILED = "machine.provider_failed"
    MACHINE_RESUMED = "machine.resumed"
    MACHINE_RUNNING = "machine.running"
    MACHINE_STORAGE_EXPIRED = "machine.storage_expired"
    MACHINE_STORAGE_EXPIRING = "machine.storage_expiring"
    MACHINE_TERMINATED = "machine.terminated"

    def __str__(self) -> str:
        return str(self.value)
