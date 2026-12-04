from ..open_enum import OpenStrEnum


class FileLinkMethod(OpenStrEnum):
    GET = "GET"
    POST = "POST"
    PUT = "PUT"

    def __str__(self) -> str:
        return str(self.value)
