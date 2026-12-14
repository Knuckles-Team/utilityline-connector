"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

EIA_FACET_CONTRACTS = (
    ToolUseContract(
        "eia-facet",
        (
            ToolStep(
                "eia_sector_facets",
                params=(),
                result=("id",),
                refusals=(
                    Refusal("AUTH_FAILED", "the upstream refused the credential"),
                    Refusal("INVALID_ARGUMENT", "the upstream refused the arguments"),
                    Refusal("UPSTREAM_UNAVAILABLE", "the upstream is unreachable"),
                    Refusal("RATE_LIMITED", "the upstream rate limited the call"),
                    Refusal("TIMEOUT", "the call exceeded its bound"),
                ),
            ),
        ),
    ),
)
EIA_FACET_LINKS = (
    SurfaceLink(
        "eia-facet",
        tools=("eia_sector_facets",),
        prompts=("utilityline-operator", "utilityline-steward"),
        skills=("utilityline-operations",),
    ),
)
