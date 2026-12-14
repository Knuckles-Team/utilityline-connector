"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

EIA_ELECTRICITY_CONTRACTS = (
    ToolUseContract(
        "eia-electricity",
        (
            ToolStep(
                "eia_electricity_retail_sales",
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
            ToolStep(
                "eia_rto_fuel_fossil_generation",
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
EIA_ELECTRICITY_LINKS = (
    SurfaceLink(
        "eia-electricity",
        tools=("eia_electricity_retail_sales", "eia_rto_fuel_fossil_generation"),
        prompts=("utilityline-operator", "utilityline-steward"),
        skills=("utilityline-operations",),
    ),
)
