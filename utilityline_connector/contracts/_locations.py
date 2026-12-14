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
    DataLocation(
        "grid_miso_interconnection_request",
        ("InterconnectionRequest",),
        "UTILITYLINE_MISO_BASE_URL",
        "grid_miso_interconnection_queue",
        federation_key="id",
    ),
    DataLocation(
        "wells_ny_regulated_well",
        ("RegulatedWell",),
        "UTILITYLINE_NYDEC_BASE_URL",
        "wells_ny_regulated_wells",
        federation_key="id",
    ),
    DataLocation(
        "facilities_echo_environmental_site",
        ("EnvironmentalSite",),
        "UTILITYLINE_ECHO_BASE_URL",
        "facilities_echo_permitted_facilities",
        federation_key="id",
    ),
)
