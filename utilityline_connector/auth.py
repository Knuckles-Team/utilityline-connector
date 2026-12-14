"""The place each Utilityline upstream client is declared, from SDK components."""

from scion_sdk.auth.declare import ApiKey, NoAuth, client_factory

from .api_client import EiaApi, FacilitiesEchoApi, GridMisoApi, UsgsGwApi, WellsNyApi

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
