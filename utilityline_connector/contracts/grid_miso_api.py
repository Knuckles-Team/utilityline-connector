"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

GRID_MISO_API_CONTRACTS = (
    ToolUseContract(
        "grid_miso-api",
        (
            ToolStep(
                "grid_miso_interconnection_queue",
                params=(),
                result=("id",),
                refusals=(
                    Refusal("INVALID_ARGUMENT", "the upstream refused the arguments"),
                    Refusal("UPSTREAM_UNAVAILABLE", "the upstream is unreachable"),
                    Refusal("RATE_LIMITED", "the upstream rate limited the call"),
                    Refusal("TIMEOUT", "the call exceeded its bound"),
                ),
            ),
        ),
    ),
)
GRID_MISO_API_LINKS = (
    SurfaceLink(
        "grid_miso-api",
        tools=("grid_miso_interconnection_queue",),
        prompts=("utilityline-operator", "utilityline-steward"),
        skills=("utilityline-operations",),
    ),
)
