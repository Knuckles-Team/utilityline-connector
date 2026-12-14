"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

WELLS_NY_RESOURCE_CONTRACTS = (
    ToolUseContract(
        "wells_ny-resource",
        (
            ToolStep(
                "wells_ny_regulated_wells",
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
WELLS_NY_RESOURCE_LINKS = (
    SurfaceLink(
        "wells_ny-resource",
        tools=("wells_ny_regulated_wells",),
        prompts=("utilityline-operator", "utilityline-steward"),
        skills=("utilityline-operations",),
    ),
)
