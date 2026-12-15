from ..open_enum import OpenStrEnum


class MachineAgentLoginMode(OpenStrEnum):
    BROWSER_CODE = "browser_code"
    DEVICE_CODE = "device_code"
    NATIVE_LOGIN = "native_login"

    def __str__(self) -> str:
        return str(self.value)
