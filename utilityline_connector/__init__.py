"""MCP connector for Utilityline."""

from scion_sdk.connector import Connector

from .api_client import EiaApi, FacilitiesEchoApi, GridMisoApi, UsgsGwApi, WellsNyApi
from .auth import (
    get_eia_client,
    get_facilities_echo_client,
    get_grid_miso_client,
    get_usgs_gw_client,
    get_wells_ny_client,
)

connector = Connector(
    api=EiaApi,
    get_client=get_eia_client,
    tool_prefix="eia",
    verbose_targets=(
        {
            "client_cls": UsgsGwApi,
            "get_client": get_usgs_gw_client,
            "prefix": "usgs_gw",
        },
        {
            "client_cls": GridMisoApi,
            "get_client": get_grid_miso_client,
            "prefix": "grid_miso",
        },
        {
            "client_cls": WellsNyApi,
            "get_client": get_wells_ny_client,
            "prefix": "wells_ny",
        },
        {
            "client_cls": FacilitiesEchoApi,
            "get_client": get_facilities_echo_client,
            "prefix": "facilities_echo",
        },
    ),
    instructions="Operate Utilityline. Read before you change; confirm before you delete.",
)
