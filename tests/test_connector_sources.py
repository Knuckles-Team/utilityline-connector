"""Tests of the typed record sources: each declared field map reads a recorded page.

The pages are trimmed copies of the documented reply shapes of the public services; no test
opens a socket.
"""

import httpx
import pytest
from scion_sdk.ingest.source_metadata import META_KEY

from utilityline_connector.api_client import UsgsGwApi
from utilityline_connector.connector_sources import SOURCES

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


def _declared(source_id):
    entries = [entry for meta in SOURCES for entry in meta[META_KEY]]
    return next(entry for entry in entries if entry["source_id"] == source_id)


def _records(source_id, page):
    """One declared record per row: the id from the declared id field, every mapped field read."""
    spec = _declared(source_id)
    rows = page
    for step in (spec.get("records_path") or "").split("."):
        rows = rows[step] if step else rows
    out = []
    for row in rows:
        identifier = row.get(spec["id_field"])
        assert identifier, (
            f"{source_id}: the declared id field {spec['id_field']!r} is absent from the row"
        )
        out.append(
            (
                str(identifier),
                {name: row[path] for name, path in spec["mapping"]["fields"].items()},
            )
        )
    return spec, out


# spec: CONN-UTILITYLINE-CONNECTOR-R004
@pytest.mark.spec("CONN-UTILITYLINE-CONNECTOR-R004")
def test_power_grid_queue_source_maps_its_fields():
    spec, rows = _records("grid_miso_interconnection_request", QUEUE)
    assert spec["record_type"] == "InterconnectionRequest"
    ((identifier, record),) = rows
    assert identifier == "J4179"
    assert record["summerNetMW"] == 735.0
    assert record["applicationStatus"] == "Active"
    assert record["queueDate"].startswith("2025-10-07")


# spec: CONN-UTILITYLINE-CONNECTOR-R006
@pytest.mark.spec("CONN-UTILITYLINE-CONNECTOR-R006")
def test_well_source_maps_identifier_status_operator_and_county():
    spec, rows = _records("wells_ny_regulated_well", WELLS)
    assert spec["record_type"] == "RegulatedWell"
    ((identifier, record),) = rows
    assert identifier == "31003087650000"
    assert record["well_status"] == "PA"
    assert record["operator_number"] == "9998"
    assert record["county"] == "Statewide"


# spec: CONN-UTILITYLINE-CONNECTOR-R007
@pytest.mark.spec("CONN-UTILITYLINE-CONNECTOR-R007")
def test_environmental_site_source_maps_registry_id_permits_and_status():
    spec, rows = _records("facilities_echo_environmental_site", FACILITIES_PAGE)
    assert spec["record_type"] == "EnvironmentalSite"
    assert spec["records_path"] == "Results.Facilities"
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
