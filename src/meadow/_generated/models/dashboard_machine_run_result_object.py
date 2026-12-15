from ..open_enum import OpenStrEnum


class DashboardMachineRunResultObject(OpenStrEnum):
    DASHBOARD_MACHINE_RUN = "dashboard_machine_run"

    def __str__(self) -> str:
        return str(self.value)
