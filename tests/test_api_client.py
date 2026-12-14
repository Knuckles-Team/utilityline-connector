"""Tests of the Utilityline client logic. SDK behavior is tested by the SDK plugin."""

import json

import httpx
import pytest
from scion_sdk.exceptions import RefusalError

from utilityline_connector.api_client import (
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
from utilityline_connector.connector_contracts import CONTRACTS

BASE = "https://provider.invalid"


def _client(handler):
    """A client over the mock transport: no test opens a socket."""
    return httpx.Client(base_url=BASE, transport=httpx.MockTransport(handler))


# (client class, method, HTTP verb, path as sent, arguments, query, body)
OPERATIONS = (
    (
        EiaApi,
        "electricity_retail_sales",
        "get",
        "/electricity/retail-sales/data/",
        {"offset": 1, "length": 1, "sort": "x"},
        {"offset": "1", "length": "1", "sort": "x"},
        None,
    ),
    (
        EiaApi,
        "rto_fuel_fossil_generation",
        "get",
        "/electricity/rto/fuel-fossil-generation/data/",
        {"offset": 1, "length": 1, "sort": "x"},
        {"offset": "1", "length": "1", "sort": "x"},
        None,
    ),
    (
        EiaApi,
        "natural_gas_storage",
        "get",
        "/natural-gas/storage/stored-gas-working-gas/data/",
        {"offset": 1, "length": 1, "sort": "x"},
        {"offset": "1", "length": "1", "sort": "x"},
        None,
    ),
    (
        EiaApi,
        "sector_facets",
        "get",
        "/facet/sectorid/",
        {"offset": 1, "length": 1, "sort": "x"},
        {"offset": "1", "length": "1", "sort": "x"},
        None,
    ),
    (UsgsGwApi, "ogc_landing", "get", "/ogcapi/v1/", {}, {}, None),
    (UsgsGwApi, "ogc_collections", "get", "/ogcapi/v1/collections", {}, {}, None),
    (
        UsgsGwApi,
        "groundwater_continuous",
        "get",
        "/ogcapi/v1/collections/continuous/items",
        {
            "limit": 1,
            "offset": 1,
            "bbox": "x",
            "datetime": "x",
            "parameter_code": "x",
            "monitoring_location_id": "x",
            "api_key": "x",
        },
        {
            "limit": "1",
            "offset": "1",
            "bbox": "x",
            "datetime": "x",
            "parameter_code": "x",
            "monitoring_location_id": "x",
            "api_key": "x",
        },
        None,
    ),
    (
        UsgsGwApi,
        "latest_groundwater",
        "get",
        "/ogcapi/v1/collections/latest-continuous/items",
        {"limit": 1, "offset": 1, "bbox": "x", "parameter_code": "x", "api_key": "x"},
        {
            "limit": "1",
            "offset": "1",
            "bbox": "x",
            "parameter_code": "x",
            "api_key": "x",
        },
        None,
    ),
    (
        UsgsGwApi,
        "groundwater_peaks",
        "get",
        "/ogcapi/v1/collections/peaks/items",
        {
            "limit": 1,
            "offset": 1,
            "bbox": "x",
            "datetime": "x",
            "parameter_code": "x",
            "api_key": "x",
        },
        {
            "limit": "1",
            "offset": "1",
            "bbox": "x",
            "datetime": "x",
            "parameter_code": "x",
            "api_key": "x",
        },
        None,
    ),
    (
        UsgsGwApi,
        "monitoring_wells",
        "get",
        "/ogcapi/v1/collections/monitoring-locations/items",
        {
            "limit": 1,
            "offset": 1,
            "bbox": "x",
            "site_type": "x",
            "id": "x",
            "q": "x",
            "api_key": "x",
        },
        {
            "limit": "1",
            "offset": "1",
            "bbox": "x",
            "site_type": "x",
            "id": "x",
            "q": "x",
            "api_key": "x",
        },
        None,
    ),
    (
        UsgsGwApi,
        "parameter_codes",
        "get",
        "/ogcapi/v1/collections/parameter-codes/items",
        {"limit": 1, "offset": 1, "api_key": "x"},
        {"limit": "1", "offset": "1", "api_key": "x"},
        None,
    ),
    (
        GridMisoApi,
        "interconnection_queue",
        "get",
        "/api/giqueue/getprojects",
        {"page_number": 1, "page_size": 1},
        {"pageNumber": "1", "pageSize": "1"},
        None,
    ),
    (
        WellsNyApi,
        "regulated_wells",
        "get",
        "/resource/szye-wmt3.json",
        {"limit": 1, "offset": 1, "where": "x", "order": "x"},
        {"$limit": "1", "$offset": "1", "$where": "x", "$order": "x"},
        None,
    ),
    (
        FacilitiesEchoApi,
        "facility_search",
        "get",
        "/echo/echo_rest_services.get_facilities",
        {
            "p_st": "x",
            "p_co": "x",
            "p_c1lat": "x",
            "p_c1lon": "x",
            "p_c2lat": "x",
            "p_c2lon": "x",
            "p_act": "x",
        },
        {
            "p_st": "x",
            "p_co": "x",
            "p_c1lat": "x",
            "p_c1lon": "x",
            "p_c2lat": "x",
            "p_c2lon": "x",
            "p_act": "x",
            "output": "JSON",
        },
        None,
    ),
    (
        FacilitiesEchoApi,
        "permitted_facilities",
        "get",
        "/echo/echo_rest_services.get_qid",
        {"qid": "x", "pageno": 1, "pagesize": 1},
        {"qid": "x", "pageno": "1", "pagesize": "1", "output": "JSON"},
        None,
    ),
    (
        ServiceAreasHifldApi,
        "utility_service_areas",
        "get",
        "/BAJNi3EgCdtQ1BCG/arcgis/rest/services/Electric_Retail_Service_Territories/FeatureServer/0/query",
        {
            "geometry": "x",
            "geometry_type": "x",
            "in_sr": 1,
            "spatial_rel": "x",
            "result_offset": 1,
            "result_record_count": 1,
            "return_geometry": True,
        },
        {
            "geometry": "x",
            "geometryType": "x",
            "inSR": "1",
            "spatialRel": "x",
            "resultOffset": "1",
            "resultRecordCount": "1",
            "returnGeometry": "true",
            "f": "json",
            "outFields": "*",
            "where": "1=1",
        },
        None,
    ),
    (
        DistrictsTceqApi,
        "water_districts",
        "get",
        "/LYMgRMwHfrWWEg3s/arcgis/rest/services/TCEQ_Groundwater_Conservation_Districts/FeatureServer/0/query",
        {
            "geometry": "x",
            "geometry_type": "x",
            "in_sr": 1,
            "spatial_rel": "x",
            "result_offset": 1,
            "result_record_count": 1,
            "return_geometry": True,
        },
        {
            "geometry": "x",
            "geometryType": "x",
            "inSR": "1",
            "spatialRel": "x",
            "resultOffset": "1",
            "resultRecordCount": "1",
            "returnGeometry": "true",
            "f": "json",
            "outFields": "*",
            "where": "1=1",
        },
        None,
    ),
    (
        PipelinesDotApi,
        "regulated_pipelines",
        "get",
        "/server/rest/services/Hosted/Natural_Gas_Pipelines_US_EIA/FeatureServer/0/query",
        {
            "geometry": "x",
            "geometry_type": "x",
            "in_sr": 1,
            "spatial_rel": "x",
            "result_offset": 1,
            "result_record_count": 1,
            "return_geometry": True,
        },
        {
            "geometry": "x",
            "geometryType": "x",
            "inSR": "1",
            "spatialRel": "x",
            "resultOffset": "1",
            "resultRecordCount": "1",
            "returnGeometry": "true",
            "f": "json",
            "outFields": "*",
            "where": "1=1",
        },
        None,
    ),
    (
        CleanupFrsApi,
        "cleanup_sites",
        "get",
        "/arcgis/rest/services/OEI/FRS_INTERESTS/MapServer/0/query",
        {
            "geometry": "x",
            "geometry_type": "x",
            "in_sr": 1,
            "spatial_rel": "x",
            "result_offset": 1,
            "result_record_count": 1,
            "return_geometry": True,
        },
        {
            "geometry": "x",
            "geometryType": "x",
            "inSR": "1",
            "spatialRel": "x",
            "resultOffset": "1",
            "resultRecordCount": "1",
            "returnGeometry": "true",
            "f": "json",
            "outFields": "*",
            "where": "1=1",
        },
        None,
    ),
    (
        CleanupFrsApi,
        "superfund_sites",
        "get",
        "/arcgis/rest/services/OEI/FRS_INTERESTS/MapServer/21/query",
        {
            "geometry": "x",
            "geometry_type": "x",
            "in_sr": 1,
            "spatial_rel": "x",
            "result_offset": 1,
            "result_record_count": 1,
            "return_geometry": True,
        },
        {
            "geometry": "x",
            "geometryType": "x",
            "inSR": "1",
            "spatialRel": "x",
            "resultOffset": "1",
            "resultRecordCount": "1",
            "returnGeometry": "true",
            "f": "json",
            "outFields": "*",
            "where": "1=1",
        },
        None,
    ),
)

# (status, refusal code) an error reply maps to
MAPPED = (
    (429, "RATE_LIMITED"),
    (401, "AUTH_FAILED"),
    (403, "AUTH_FAILED"),
    (404, "NOT_FOUND"),
    (400, "INVALID_ARGUMENT"),
    (422, "INVALID_ARGUMENT"),
)

# (failure, refusal code) a transport failure maps to
TRANSPORT = (
    (httpx.TimeoutException, "TIMEOUT"),
    (httpx.ConnectError, "UPSTREAM_UNAVAILABLE"),
)


# spec: CONN-UTILITYLINE-CONNECTOR-R001
@pytest.mark.spec("CONN-UTILITYLINE-CONNECTOR-R001")
@pytest.mark.parametrize("case", OPERATIONS)
def test_each_operation_calls_its_endpoint(case):
    client, name, verb, path, args, query, body = case
    calls = []

    def handler(request):
        calls.append(request)
        return httpx.Response(200, json={"id": "1"})

    getattr(client(_client(handler)), name)(**args)
    (request,) = calls
    assert request.method == verb.upper()
    assert request.url.path == path
    assert dict(request.url.params) == query
    if body is None:
        assert request.content == b""
    else:
        assert json.loads(request.content) == body


# spec: CONN-UTILITYLINE-CONNECTOR-R002
@pytest.mark.spec("CONN-UTILITYLINE-CONNECTOR-R002")
@pytest.mark.parametrize("status,code", MAPPED)
def test_an_error_reply_refuses_with_its_typed_code(status, code):
    _, name, _, _, args, _, _ = OPERATIONS[0]

    def handler(request):
        return httpx.Response(status, json={"error": "the provider refused the call"})

    client = EiaApi(_client(handler))
    with pytest.raises(RefusalError) as error:
        getattr(client, name)(**args)
    assert error.value.reason == code


# spec: CONN-UTILITYLINE-CONNECTOR-R002
@pytest.mark.spec("CONN-UTILITYLINE-CONNECTOR-R002")
@pytest.mark.parametrize("failure,code", TRANSPORT)
def test_a_transport_failure_refuses_with_its_typed_code(failure, code):
    _, name, _, _, args, _, _ = OPERATIONS[0]

    def handler(request):
        raise failure("the provider never answered")

    client = EiaApi(_client(handler))
    with pytest.raises(RefusalError) as error:
        getattr(client, name)(**args)
    assert error.value.reason == code


# spec: CONN-UTILITYLINE-CONNECTOR-R002
@pytest.mark.spec("CONN-UTILITYLINE-CONNECTOR-R002")
def test_every_contract_step_declares_its_refusals():
    for contract in CONTRACTS:
        for step in contract.steps:
            assert step.refusals, f"{contract.task}: {step.tool} declares no refusal"


# (client class, method, arguments with one guarded argument out of bounds)
BREACHES = (
    (GridMisoApi, "interconnection_queue", {"page_number": 1, "page_size": 1001}),
    (
        WellsNyApi,
        "regulated_wells",
        {"limit": 50001, "offset": 1, "where": "x", "order": "x"},
    ),
    (
        FacilitiesEchoApi,
        "permitted_facilities",
        {"qid": "x", "pageno": 1, "pagesize": 1001},
    ),
    (
        ServiceAreasHifldApi,
        "utility_service_areas",
        {
            "geometry": "x",
            "geometry_type": "x",
            "in_sr": 1,
            "spatial_rel": "x",
            "result_offset": 1,
            "result_record_count": 2001,
            "return_geometry": True,
        },
    ),
    (
        DistrictsTceqApi,
        "water_districts",
        {
            "geometry": "x",
            "geometry_type": "x",
            "in_sr": 1,
            "spatial_rel": "x",
            "result_offset": 1,
            "result_record_count": 2001,
            "return_geometry": True,
        },
    ),
    (
        PipelinesDotApi,
        "regulated_pipelines",
        {
            "geometry": "x",
            "geometry_type": "x",
            "in_sr": 1,
            "spatial_rel": "x",
            "result_offset": 1,
            "result_record_count": 2001,
            "return_geometry": True,
        },
    ),
    (
        CleanupFrsApi,
        "cleanup_sites",
        {
            "geometry": "x",
            "geometry_type": "x",
            "in_sr": 1,
            "spatial_rel": "x",
            "result_offset": 1,
            "result_record_count": 2001,
            "return_geometry": True,
        },
    ),
    (
        CleanupFrsApi,
        "superfund_sites",
        {
            "geometry": "x",
            "geometry_type": "x",
            "in_sr": 1,
            "spatial_rel": "x",
            "result_offset": 1,
            "result_record_count": 2001,
            "return_geometry": True,
        },
    ),
)


# spec: CONN-UTILITYLINE-CONNECTOR-R002
@pytest.mark.spec("CONN-UTILITYLINE-CONNECTOR-R002")
@pytest.mark.parametrize("case", BREACHES)
def test_a_guarded_argument_out_of_bounds_refuses_before_any_request(case):
    client, name, args = case
    calls = []

    def handler(request):
        calls.append(request)
        return httpx.Response(200, json={"id": "1"})

    with pytest.raises(RefusalError) as error:
        getattr(client(_client(handler)), name)(**args)
    assert error.value.reason == "INVALID_ARGUMENT"
    assert calls == []
