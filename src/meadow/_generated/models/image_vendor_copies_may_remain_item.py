from ..open_enum import OpenStrEnum


class ImageVendorCopiesMayRemainItem(OpenStrEnum):
    AGENT37 = "agent37"
    AWS = "aws"
    BEAM = "beam"
    BLACKSMITH = "blacksmith"
    BLAXEL = "blaxel"
    BOAT = "boat"
    BOXD = "boxd"
    BOXESDEV = "boxesdev"
    BYOC = "byoc"
    DAYTONA = "daytona"
    DIGITALOCEAN = "digitalocean"
    E2B = "e2b"
    GCP = "gcp"
    HYPERBROWSER = "hyperbrowser"
    INSTABOX = "instabox"
    KERNEL = "kernel"
    LAMBDA = "lambda"
    MODAL = "modal"
    MUNITO = "munito"
    OFFSTAGE = "offstage"
    OPENRELAY = "openrelay"
    PRIMEINTELLECT = "primeintellect"
    RUNPOD = "runpod"
    SAIL = "sail"
    STARSLING = "starsling"
    VERCEL = "vercel"

    def __str__(self) -> str:
        return str(self.value)
