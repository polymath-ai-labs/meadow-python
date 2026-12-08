from ..open_enum import OpenStrEnum


class DesktopStreamKind(OpenStrEnum):
    MEADOW_PROXY = "meadow_proxy"
    NOVNC_PAGE = "novnc_page"
    VNC_WEBSOCKET = "vnc_websocket"

    def __str__(self) -> str:
        return str(self.value)
