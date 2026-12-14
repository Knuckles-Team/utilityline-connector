"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

PIPELINES_DOT_SERVER_CONTRACTS = (
    ToolUseContract(
        "pipelines_dot-server",
        (
            ToolStep(
                "pipelines_dot_regulated_pipelines",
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
PIPELINES_DOT_SERVER_LINKS = (
    SurfaceLink(
        "pipelines_dot-server",
        tools=("pipelines_dot_regulated_pipelines",),
        prompts=("utilityline-operator", "utilityline-steward"),
        skills=("utilityline-operations",),
    ),
)
