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
)
