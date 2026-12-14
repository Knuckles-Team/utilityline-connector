"""The data locations of the surface: one per declared source."""

from scion_sdk.surface_contracts import DataLocation

LOCATIONS = (
    DataLocation(
        "eia_eia_series",
        ("EiaSeries",),
        "UTILITYLINE_EIA_BASE_URL",
        "eia_electricity_retail_sales",
        federation_key="id",
    ),
    DataLocation(
        "usgs_gw_groundwater_observation",
        ("GroundwaterObservation",),
        "UTILITYLINE_USGS_API_BASE_URL",
        "usgs_gw_ogc_landing",
        federation_key="id",
    ),
)
