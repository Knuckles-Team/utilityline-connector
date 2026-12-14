"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

SERVICE_AREAS_HIFLD_BAJ_NI3_EG_CDT_Q1_BCG_CONTRACTS = (
    ToolUseContract(
        "service_areas_hifld-baj-ni3-eg-cdt-q1-bcg",
        (
            ToolStep(
                "service_areas_hifld_utility_service_areas",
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
SERVICE_AREAS_HIFLD_BAJ_NI3_EG_CDT_Q1_BCG_LINKS = (
    SurfaceLink(
        "service_areas_hifld-baj-ni3-eg-cdt-q1-bcg",
        tools=("service_areas_hifld_utility_service_areas",),
        prompts=("utilityline-operator", "utilityline-steward"),
        skills=("utilityline-operations",),
    ),
)
