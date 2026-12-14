"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

DISTRICTS_TCEQ_LY_MG_R_MW_HFR_WW_EG3S_CONTRACTS = (
    ToolUseContract(
        "districts_tceq-ly-mg-r-mw-hfr-ww-eg3s",
        (
            ToolStep(
                "districts_tceq_water_districts",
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
DISTRICTS_TCEQ_LY_MG_R_MW_HFR_WW_EG3S_LINKS = (
    SurfaceLink(
        "districts_tceq-ly-mg-r-mw-hfr-ww-eg3s",
        tools=("districts_tceq_water_districts",),
        prompts=("utilityline-operator", "utilityline-steward"),
        skills=("utilityline-operations",),
    ),
)
