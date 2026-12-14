"""The contracts package: the served tuples, assembled one resource at a time."""

from scion_sdk.surface_contracts import BusinessRole

from ._locations import LOCATIONS as LOCATIONS
from .eia_electricity import EIA_ELECTRICITY_CONTRACTS, EIA_ELECTRICITY_LINKS
from .eia_facet import EIA_FACET_CONTRACTS, EIA_FACET_LINKS
from .eia_natural_gas import EIA_NATURAL_GAS_CONTRACTS, EIA_NATURAL_GAS_LINKS
from .usgs_gw_ogcapi import USGS_GW_OGCAPI_CONTRACTS, USGS_GW_OGCAPI_LINKS

CONTRACTS = (
    *EIA_ELECTRICITY_CONTRACTS,
    *EIA_NATURAL_GAS_CONTRACTS,
    *EIA_FACET_CONTRACTS,
    *USGS_GW_OGCAPI_CONTRACTS,
)
LINKS = (
    *EIA_ELECTRICITY_LINKS,
    *EIA_NATURAL_GAS_LINKS,
    *EIA_FACET_LINKS,
    *USGS_GW_OGCAPI_LINKS,
)
ROLES = (
    BusinessRole(
        "steward",
        tasks=("eia-electricity", "eia-natural-gas", "eia-facet", "usgs_gw-ogcapi"),
    ),
)
