"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

FACILITIES_ECHO_ECHO_CONTRACTS = (
    ToolUseContract(
        "facilities_echo-echo",
        (
            ToolStep(
                "facilities_echo_facility_search",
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
                "facilities_echo_permitted_facilities",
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
FACILITIES_ECHO_ECHO_LINKS = (
    SurfaceLink(
        "facilities_echo-echo",
        tools=(
            "facilities_echo_facility_search",
            "facilities_echo_permitted_facilities",
        ),
        prompts=("utilityline-operator", "utilityline-steward"),
        skills=("utilityline-operations",),
    ),
)
