from ..open_enum import OpenStrEnum


class CICachePurgeResultObject(OpenStrEnum):
    CI_CACHE_PURGE = "ci_cache_purge"

    def __str__(self) -> str:
        return str(self.value)
