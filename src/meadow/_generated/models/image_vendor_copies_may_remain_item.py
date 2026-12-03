from ..open_enum import OpenStrEnum


class ImageVendorCopiesMayRemainItem(OpenStrEnum):
    BLAXEL = "blaxel"
    DAYTONA = "daytona"
    E2B = "e2b"
    MODAL = "modal"
    VERCEL = "vercel"

    def __str__(self) -> str:
        return str(self.value)
