"""The place each Utilityline upstream client is declared, from SDK components."""

from scion_sdk.auth.declare import ApiKey, NoAuth, client_factory

from .api_client import (
    CleanupFrsApi,
    DistrictsTceqApi,
    EiaApi,
    FacilitiesEchoApi,
    GridMisoApi,
    PipelinesDotApi,
    ServiceAreasHifldApi,
    UsgsGwApi,
    WellsNyApi,
)

# Auth scheme, TLS profile, delegation, retries and credential rotation are SDK
# components. Swap a scheme — `Bearer`, `NoAuth`, `ApiKey`, `Basic`,
# `ClientCredentials`, `RefreshToken` or `SessionLogin` — to match the API.

_eia_http = client_factory(
    url_env="UTILITYLINE_EIA_BASE_URL",
    auth=ApiKey(env="UTILITYLINE_EIA_TOKEN", query="api_key"),
    tls="eia",
    delegation=True,
)

_usgs_gw_http = client_factory(
    url_env="UTILITYLINE_USGS_API_BASE_URL",
    auth=NoAuth(),
    tls="usgs_gw",
    delegation=True,
)

_grid_miso_http = client_factory(
    url_env="UTILITYLINE_MISO_BASE_URL",
    auth=NoAuth(),
    tls="grid_miso",
    delegation=True,
)

_wells_ny_http = client_factory(
    url_env="UTILITYLINE_NYDEC_BASE_URL",
    auth=NoAuth(),
    tls="wells_ny",
    delegation=True,
)

_facilities_echo_http = client_factory(
    url_env="UTILITYLINE_ECHO_BASE_URL",
    auth=NoAuth(),
    tls="facilities_echo",
    delegation=True,
)

_service_areas_hifld_http = client_factory(
    url_env="UTILITYLINE_SERVICE_AREAS_BASE_URL",
    auth=NoAuth(),
    tls="service_areas_hifld",
    delegation=True,
)

_districts_tceq_http = client_factory(
    url_env="UTILITYLINE_DISTRICTS_BASE_URL",
    auth=NoAuth(),
    tls="districts_tceq",
    delegation=True,
)

_pipelines_dot_http = client_factory(
    url_env="UTILITYLINE_PIPELINES_BASE_URL",
    auth=NoAuth(),
    tls="pipelines_dot",
    delegation=True,
)

_cleanup_frs_http = client_factory(
    url_env="UTILITYLINE_FRS_BASE_URL",
    auth=NoAuth(),
    tls="cleanup_frs",
    delegation=True,
)


def get_eia_client() -> EiaApi:
    """Return the eia client over the SDK-governed HTTP client."""
    return EiaApi(_eia_http())


def get_usgs_gw_client() -> UsgsGwApi:
    """Return the usgs_gw client over the SDK-governed HTTP client."""
    return UsgsGwApi(_usgs_gw_http())


def get_grid_miso_client() -> GridMisoApi:
    """Return the grid_miso client over the SDK-governed HTTP client."""
    return GridMisoApi(_grid_miso_http())


def get_wells_ny_client() -> WellsNyApi:
    """Return the wells_ny client over the SDK-governed HTTP client."""
    return WellsNyApi(_wells_ny_http())


def get_facilities_echo_client() -> FacilitiesEchoApi:
    """Return the facilities_echo client over the SDK-governed HTTP client."""
    return FacilitiesEchoApi(_facilities_echo_http())


def get_service_areas_hifld_client() -> ServiceAreasHifldApi:
    """Return the service_areas_hifld client over the SDK-governed HTTP client."""
    return ServiceAreasHifldApi(_service_areas_hifld_http())


def get_districts_tceq_client() -> DistrictsTceqApi:
    """Return the districts_tceq client over the SDK-governed HTTP client."""
    return DistrictsTceqApi(_districts_tceq_http())


def get_pipelines_dot_client() -> PipelinesDotApi:
    """Return the pipelines_dot client over the SDK-governed HTTP client."""
    return PipelinesDotApi(_pipelines_dot_http())


def get_cleanup_frs_client() -> CleanupFrsApi:
    """Return the cleanup_frs client over the SDK-governed HTTP client."""
    return CleanupFrsApi(_cleanup_frs_http())
