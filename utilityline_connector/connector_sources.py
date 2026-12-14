"""Declared data sources: typed data the SDK reads with `load_declaration`."""

from scion_sdk.ingest.live_declaration import source_meta

SCHEMA_VERSION = 1

SOURCES = (
    source_meta(
        tool="eia_electricity_retail_sales",
        source_id="eia_eia_series",
        record_type="EiaSeries",
        id_field="id",
        ontology_class="EiaSeries",
        fields={"id": "id"},
    ),
    source_meta(
        tool="usgs_gw_ogc_landing",
        source_id="usgs_gw_groundwater_observation",
        record_type="GroundwaterObservation",
        id_field="id",
        ontology_class="GroundwaterObservation",
        fields={"id": "id"},
    ),
    source_meta(
        tool="grid_miso_interconnection_queue",
        source_id="grid_miso_interconnection_request",
        record_type="InterconnectionRequest",
        id_field="projectNumber",
        ontology_class="InterconnectionRequest",
        fields={
            "projectNumber": "projectNumber",
            "queueDate": "queueDate",
            "inService": "inService",
            "transmissionOwner": "transmissionOwner",
            "county": "county",
            "state": "state",
            "svcType": "svcType",
            "summerNetMW": "summerNetMW",
            "fuelType": "fuelType",
            "applicationStatus": "applicationStatus",
        },
    ),
    source_meta(
        tool="wells_ny_regulated_wells",
        source_id="wells_ny_regulated_well",
        record_type="RegulatedWell",
        id_field="api_well_number",
        ontology_class="RegulatedWell",
        fields={
            "api_well_number": "api_well_number",
            "well_name": "well_name",
            "well_type": "well_type",
            "well_status": "well_status",
            "status_date": "status_date",
            "operator_number": "operator_number",
            "county": "county",
            "producing_field": "producing_field",
        },
    ),
    source_meta(
        tool="facilities_echo_permitted_facilities",
        source_id="facilities_echo_environmental_site",
        record_type="EnvironmentalSite",
        id_field="RegistryID",
        ontology_class="EnvironmentalSite",
        fields={
            "RegistryID": "RegistryID",
            "FacName": "FacName",
            "FacStreet": "FacStreet",
            "FacCity": "FacCity",
            "FacState": "FacState",
            "FacZip": "FacZip",
            "FacCounty": "FacCounty",
            "CWAPermitTypes": "CWAPermitTypes",
            "RCRAPermitTypes": "RCRAPermitTypes",
            "FacComplianceStatus": "FacComplianceStatus",
        },
        records_path="Results.Facilities",
    ),
)
