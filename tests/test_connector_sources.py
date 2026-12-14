"""Tests of the typed record sources: each declared field map reads a recorded page.

The pages are trimmed copies of the documented reply shapes of the public services; no test
opens a socket.
"""

import httpx
import pytest
from scion_sdk.ingest.live_declaration import load_declaration

from utilityline_connector.api_client import UsgsGwApi

QUEUE = [
    {
        "projectNumber": "J4179",
        "queueDate": "2025-10-07T20:34:28+00:00",
        "inService": "2030-01-02T05:00:00+00:00",
        "transmissionOwner": "AMERICAN TRANSMISSION COMPANY",
        "county": "",
        "state": "",
        "svcType": "NRIS",
        "summerNetMW": 735.0,
        "fuelType": "",
        "applicationStatus": "Active",
    }
]
WELLS = [
    {
        "api_well_number": "31003087650000",
        "well_name": "Miller a-22",
        "well_type": "NL",
        "well_status": "PA",
        "status_date": "1971-01-13T00:00:00.000",
        "operator_number": "9998",
        "county": "Statewide",
        "producing_field": "Richburg",
    }
]
FACILITIES_PAGE = {
    "Results": {
        "Message": "Working",
        "QueryID": "175",
        "Facilities": [
            {
                "FacName": "1-95 LIGHTING IMPROVEMENTS",
                "FacStreet": "I-95 HOPKINTON,RICHMOND,EXETER,WG",
                "FacCity": "HOPKINTON",
                "FacState": "RI",
                "FacZip": "02903",
                "RegistryID": "110058931018",
                "FacCounty": "WASHINGTON",
                "CWAPermitTypes": "Non-M",
                "RCRAPermitTypes": None,
                "FacComplianceStatus": "No Violation Identified",
            }
        ],
    }
}


DECLARATION = load_declaration("utilityline_connector")


def _dig(value, path):
    for part in path.split("."):
        value = value[part]
    return value


def _records(source_id, page):
    """The records a source declares for a page: the id by its own id path, the fields by the source's own map."""
    spec = DECLARATION.source(source_id)
    fields = DECLARATION.mapping_for(spec).fields
    rows = _dig(page, spec.records_path) if spec.records_path else page
    out = []
    for row in rows:
        identifier = _dig(row, spec.id_field)
        assert identifier, (
            f"{source_id}: the declared id path {spec.id_field!r} reads nothing"
        )
        out.append(
            (str(identifier), {name: _dig(row, path) for name, path in fields.items()})
        )
    return spec, out


# spec: CONN-UTILITYLINE-CONNECTOR-R004
@pytest.mark.spec("CONN-UTILITYLINE-CONNECTOR-R004")
def test_power_grid_queue_source_maps_its_fields():
    spec, rows = _records("grid_miso_interconnection_request", QUEUE)
    assert spec.record_type == "InterconnectionRequest"
    ((identifier, record),) = rows
    assert identifier == "J4179"
    assert record["summerNetMW"] == 735.0
    assert record["applicationStatus"] == "Active"
    assert record["queueDate"].startswith("2025-10-07")


# spec: CONN-UTILITYLINE-CONNECTOR-R006
@pytest.mark.spec("CONN-UTILITYLINE-CONNECTOR-R006")
def test_well_source_maps_identifier_status_operator_and_county():
    spec, rows = _records("wells_ny_regulated_well", WELLS)
    assert spec.record_type == "RegulatedWell"
    ((identifier, record),) = rows
    assert identifier == "31003087650000"
    assert record["well_status"] == "PA"
    assert record["operator_number"] == "9998"
    assert record["county"] == "Statewide"


# spec: CONN-UTILITYLINE-CONNECTOR-R007
@pytest.mark.spec("CONN-UTILITYLINE-CONNECTOR-R007")
def test_environmental_site_source_maps_registry_id_permits_and_status():
    spec, rows = _records("facilities_echo_environmental_site", FACILITIES_PAGE)
    assert spec.record_type == "EnvironmentalSite"
    assert spec.records_path == "Results.Facilities"
    ((identifier, record),) = rows
    assert identifier == "110058931018"
    assert record["CWAPermitTypes"] == "Non-M"
    assert record["FacComplianceStatus"] == "No Violation Identified"
    assert (record["FacCity"], record["FacState"]) == ("HOPKINTON", "RI")


# spec: CONN-UTILITYLINE-CONNECTOR-R005
@pytest.mark.spec("CONN-UTILITYLINE-CONNECTOR-R005")
def test_the_served_well_read_takes_a_bounding_box():
    """The part of the row served today: wells for a bounding box. Boundaries and `district_wells` are open."""
    seen = {}

    def handler(request):
        seen["query"] = dict(request.url.params)
        return httpx.Response(200, json={"features": []})

    client = httpx.Client(
        base_url="https://provider.invalid", transport=httpx.MockTransport(handler)
    )
    UsgsGwApi(client).monitoring_wells(bbox="-97.9,30.1,-97.6,30.4")
    assert seen["query"]["bbox"] == "-97.9,30.1,-97.6,30.4"


AREAS = {
    "features": [
        {
            "attributes": {
                "OBJECTID": 1,
                "ID": "1000",
                "NAME": "CITY OF AUGUSTA - (AR)",
                "STATE": "AR",
                "TYPE": "NOT AVAILABLE",
            }
        }
    ]
}
DISTRICTS = {
    "features": [
        {
            "attributes": {
                "OBJECTID": 1,
                "DISTNAME": "STERLING COUNTY UNDERGROUND WATER CONSERVATION DISTRICT",
                "SHORTNAM": "Sterling County UWCD",
                "CSTATUS": "C",
            }
        }
    ]
}
PIPELINES = {
    "features": [
        {
            "attributes": {
                "objectid": 1,
                "operator": "Texas Intrastate Pipeline Co",
                "status": "Operating",
                "typepipe": "Intrastate",
            }
        }
    ]
}
CLEANUP = {
    "features": [
        {
            "attributes": {
                "OBJECTID": 1,
                "REGISTRY_ID": "110071983654",
                "PRIMARY_NAME": "ELIZABETH TOWNSHIP AMD SITE",
                "LOCATION_ADDRESS": "SCOTT HAVEN RD., ELIZABETH TOWNSHIP, PA",
                "CITY_NAME": "BUENA VISTA",
                "COUNTY_NAME": "ALLEGHENY",
                "STATE_CODE": "PA",
                "LATITUDE83": 40.24614,
                "LONGITUDE83": -79.80252999999999,
            }
        }
    ]
}


# spec: CONN-UTILITYLINE-CONNECTOR-R004
@pytest.mark.spec("CONN-UTILITYLINE-CONNECTOR-R004")
def test_service_area_source_reads_its_id_from_the_dotted_path():
    spec, rows = _records("service_areas_hifld_utility_service_area", AREAS)
    assert spec.record_type == "UtilityServiceArea"
    assert spec.id_field == "attributes.OBJECTID"
    ((identifier, record),) = rows
    assert identifier == "1"
    assert (record["name"], record["state"]) == ("CITY OF AUGUSTA - (AR)", "AR")


# spec: CONN-UTILITYLINE-CONNECTOR-R005
@pytest.mark.spec("CONN-UTILITYLINE-CONNECTOR-R005")
def test_water_district_source_maps_name_and_status():
    spec, rows = _records("districts_tceq_water_district", DISTRICTS)
    assert spec.record_type == "WaterDistrict"
    ((identifier, record),) = rows
    assert identifier == "1"
    assert record["short_name"] == "Sterling County UWCD"
    assert record["status"] == "C"


# spec: CONN-UTILITYLINE-CONNECTOR-R006
@pytest.mark.spec("CONN-UTILITYLINE-CONNECTOR-R006")
def test_pipeline_source_maps_operator_status_and_type():
    spec, rows = _records("pipelines_dot_regulated_pipeline", PIPELINES)
    assert spec.record_type == "RegulatedPipeline"
    ((identifier, record),) = rows
    assert identifier == "1"
    assert (record["operator"], record["status"], record["pipeline_type"]) == (
        "Texas Intrastate Pipeline Co",
        "Operating",
        "Intrastate",
    )


# spec: CONN-UTILITYLINE-CONNECTOR-R007
@pytest.mark.spec("CONN-UTILITYLINE-CONNECTOR-R007")
def test_cleanup_sources_map_registry_id_name_and_location():
    for source_id in (
        "cleanup_frs_environmental_site_brownfields",
        "cleanup_frs_environmental_site_superfund",
    ):
        spec, rows = _records(source_id, CLEANUP)
        assert spec.record_type == "EnvironmentalSite"
        ((identifier, record),) = rows
        assert identifier == "110071983654"
        assert record["county"] == "ALLEGHENY"
        assert (record["latitude"], record["longitude"]) == (
            40.24614,
            -79.80252999999999,
        )
