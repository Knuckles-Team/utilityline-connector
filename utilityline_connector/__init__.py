"""MCP connector for Utilityline."""

from scion_sdk.connector import Connector

from .api_client import EiaApi, UsgsGwApi
from .auth import get_eia_client, get_usgs_gw_client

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
    ),
    instructions="Operate Utilityline. Read before you change; confirm before you delete.",
)
