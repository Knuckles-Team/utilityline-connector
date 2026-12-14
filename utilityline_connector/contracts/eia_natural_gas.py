"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

EIA_NATURAL_GAS_CONTRACTS = (
    ToolUseContract(
        "eia-natural-gas",
        (
            ToolStep(
                "eia_natural_gas_storage",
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
EIA_NATURAL_GAS_LINKS = (
    SurfaceLink(
        "eia-natural-gas",
        tools=("eia_natural_gas_storage",),
        prompts=("utilityline-operator", "utilityline-steward"),
        skills=("utilityline-operations",),
    ),
)
