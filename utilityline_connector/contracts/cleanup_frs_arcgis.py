"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

CLEANUP_FRS_ARCGIS_CONTRACTS = (
    ToolUseContract(
        "cleanup_frs-arcgis",
        (
            ToolStep(
                "cleanup_frs_cleanup_sites",
                params=(),
                result=("id",),
                refusals=(
                    Refusal("INVALID_ARGUMENT", "the upstream refused the arguments"),
                    Refusal("UPSTREAM_UNAVAILABLE", "the upstream is unreachable"),
                    Refusal("RATE_LIMITED", "the upstream rate limited the call"),
                    Refusal("TIMEOUT", "the call exceeded its bound"),
                ),
            ),
            ToolStep(
                "cleanup_frs_superfund_sites",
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
CLEANUP_FRS_ARCGIS_LINKS = (
    SurfaceLink(
        "cleanup_frs-arcgis",
        tools=("cleanup_frs_cleanup_sites", "cleanup_frs_superfund_sites"),
        prompts=("utilityline-operator", "utilityline-steward"),
        skills=("utilityline-operations",),
    ),
)
