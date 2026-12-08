from ..open_enum import OpenStrEnum


class OpenRouterRoutingQuantizationsItem(OpenStrEnum):
    BF16 = "bf16"
    FP16 = "fp16"
    FP32 = "fp32"
    FP4 = "fp4"
    FP6 = "fp6"
    FP8 = "fp8"
    INT4 = "int4"
    INT8 = "int8"
    UNKNOWN = "unknown"

    def __str__(self) -> str:
        return str(self.value)
