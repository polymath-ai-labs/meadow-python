from ..open_enum import OpenStrEnum


class DesktopStreamKind(OpenStrEnum):
    NOVNC_PAGE = "novnc_page"
    VNC_WEBSOCKET = "vnc_websocket"

    def __str__(self) -> str:
        return str(self.value)
