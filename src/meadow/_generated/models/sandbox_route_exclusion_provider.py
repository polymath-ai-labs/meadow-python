from ..open_enum import OpenStrEnum


class SandboxRouteExclusionProvider(OpenStrEnum):
    BLAXEL = "blaxel"
    BOAT = "boat"
    DAYTONA = "daytona"
    E2B = "e2b"
    INSTABOX = "instabox"
    MODAL = "modal"
    PRIMEINTELLECT = "primeintellect"
    VERCEL = "vercel"

    def __str__(self) -> str:
        return str(self.value)
