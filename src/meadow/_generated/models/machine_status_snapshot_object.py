from ..open_enum import OpenStrEnum


class MachineStatusSnapshotObject(OpenStrEnum):
    MACHINE_STATUS_SNAPSHOT_OBJECT_MACHINE_STATUS = "machine_status"

    def __str__(self) -> str:
        return str(self.value)
