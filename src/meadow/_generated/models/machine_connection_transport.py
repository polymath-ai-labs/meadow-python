from ..open_enum import OpenStrEnum


class MachineConnectionTransport(OpenStrEnum):
    NATIVE_SSH = "native_ssh"
    WEBSOCKET_RELAY = "websocket_relay"

    def __str__(self) -> str:
        return str(self.value)
