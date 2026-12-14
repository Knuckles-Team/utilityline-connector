"""MCP connector for Utilityline."""

from scion_sdk.connector import Connector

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
from .auth import (
    get_cleanup_frs_client,
    get_districts_tceq_client,
    get_eia_client,
    get_facilities_echo_client,
    get_grid_miso_client,
    get_pipelines_dot_client,
    get_service_areas_hifld_client,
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
        {
            "client_cls": ServiceAreasHifldApi,
            "get_client": get_service_areas_hifld_client,
            "prefix": "service_areas_hifld",
        },
        {
            "client_cls": DistrictsTceqApi,
            "get_client": get_districts_tceq_client,
            "prefix": "districts_tceq",
        },
        {
            "client_cls": PipelinesDotApi,
            "get_client": get_pipelines_dot_client,
            "prefix": "pipelines_dot",
        },
        {
            "client_cls": CleanupFrsApi,
            "get_client": get_cleanup_frs_client,
            "prefix": "cleanup_frs",
        },
    ),
    instructions="Operate Utilityline. Read before you change; confirm before you delete.",
)
