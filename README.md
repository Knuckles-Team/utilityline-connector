# utilityline-connector

![GitHub last commit](https://img.shields.io/github/last-commit/Knuckles-Team/utilityline-connector)

> MCP connector for Utilityline.

## Overview

The connector serves the Utilityline API over MCP, one tool per operation, one prefix per upstream. The SDK serves everything over MCP: tools, prompts, skills, ontology resources and the data-source declaration (`connector://resources`).

## Tools

The SDK serves one tool per operation, named `<prefix>_<method>`, one prefix per upstream. The HTTP verb sets the risk class: GET reads, PUT and POST write, DELETE asks for confirmation.

| Tool | What it does |
|---|---|
| `eia_electricity_retail_sales` | Electricity retail sales by sector and state. Key required: the SDK carries the free EIA key from UTILITYLINE_EIA_TOKEN as the api_key parameter; the live route |
| `eia_rto_fuel_fossil_generation` | Hourly fuel-based electricity generation by RTO (grid side of supply). Key required, same typed refusal; the SDK carries the key as api_key |
| `eia_natural_gas_storage` | Working gas stored in underground reservoirs. Key required, same typed refusal; the SDK carries the key as api_key |
| `eia_sector_facets` | Sector identifier facet values. Key required; the SDK carries the key as api_key |
| `usgs_gw_ogc_landing` | OGC API landing page with collection links |
| `usgs_gw_ogc_collections` | All published water data collections |
| `usgs_gw_groundwater_continuous` | Continuous (real-time) observations; filter groundwater levels with parameter_code 72177 and monitoring_location_id. Keyless; a free api_key raises rate limits |
| `usgs_gw_latest_groundwater` | Latest value of every continuous time series |
| `usgs_gw_groundwater_peaks` | Peak (high and low) observations per time series |
| `usgs_gw_monitoring_wells` | Monitoring locations including wells; filter by site_type and free-text q. Keyless; free api_key raises rate limits |
| `usgs_gw_parameter_codes` | Parameter code reference (groundwater level is 72177) |
| `grid_miso_interconnection_queue` | Generator interconnection queue of one grid operator (project, queue date, owner, state, fuel, megawatts, status) |
| `wells_ny_regulated_wells` | Oil, gas and other regulated wells of one state regulator (well number, name, type, status, operator, county, field) |
| `facilities_echo_facility_search` | Start a regulated facility query by state, county or bounding box; the reply names the query id the facility pages are read with |
| `facilities_echo_permitted_facilities` | One page of the permitted facilities of a query id (registry id, name, address, permit types, compliance status) |
| `service_areas_hifld_utility_service_areas` | Electric retail service territory polygons (utility, state, type) for a bounding box, attributes and optional geometry |
| `districts_tceq_water_districts` | Groundwater conservation district boundaries (name, status) for a bounding box, attributes and optional geometry |
| `pipelines_dot_regulated_pipelines` | Natural gas pipeline lines (operator, status, type) for a bounding box, attributes and optional geometry |
| `cleanup_frs_cleanup_sites` | Brownfield cleanup sites (registry id, name, address, county, coordinates) for a bounding box |
| `cleanup_frs_superfund_sites` | Superfund cleanup sites (registry id, name, address, county, coordinates) for a bounding box |

## Data sources

Declared in `utilityline_connector/connector_sources.py` and served as `connector://resources`.

| Source | Tool | Record type |
|---|---|---|
| `eia_eia_series` | `eia_electricity_retail_sales` | `EiaSeries` |
| `usgs_gw_groundwater_observation` | `usgs_gw_ogc_landing` | `GroundwaterObservation` |
| `grid_miso_interconnection_request` | `grid_miso_interconnection_queue` | `InterconnectionRequest` |
| `wells_ny_regulated_well` | `wells_ny_regulated_wells` | `RegulatedWell` |
| `facilities_echo_environmental_site` | `facilities_echo_permitted_facilities` | `EnvironmentalSite` |
| `service_areas_hifld_utility_service_area` | `service_areas_hifld_utility_service_areas` | `UtilityServiceArea` |
| `districts_tceq_water_district` | `districts_tceq_water_districts` | `WaterDistrict` |
| `pipelines_dot_regulated_pipeline` | `pipelines_dot_regulated_pipelines` | `RegulatedPipeline` |
| `cleanup_frs_environmental_site_brownfields` | `cleanup_frs_cleanup_sites` | `EnvironmentalSite` |
| `cleanup_frs_environmental_site_superfund` | `cleanup_frs_superfund_sites` | `EnvironmentalSite` |

## Installation

The connector is not on a package index yet, so install it from the repository.

```bash
pip install "utilityline-connector @ git+https://github.com/Knuckles-Team/utilityline-connector"
utilityline-connector --transport stdio
```

For HTTP, `utilityline-connector --transport streamable-http --host 0.0.0.0 --port 8000`. The connector is also published as a container image by the shared release pipeline.

## Configuration

| Variable | Kind | Meaning |
|---|---|---|
| `UTILITYLINE_EIA_BASE_URL` | Endpoint | The eia API base URL. |
| `UTILITYLINE_EIA_TOKEN` | Credential (server-side only) | The API key the SDK sends in the `api_key` query parameter. |
| `UTILITYLINE_USGS_API_BASE_URL` | Endpoint | The usgs_gw API base URL. |
| `UTILITYLINE_MISO_BASE_URL` | Endpoint | The grid_miso API base URL. |
| `UTILITYLINE_NYDEC_BASE_URL` | Endpoint | The wells_ny API base URL. |
| `UTILITYLINE_ECHO_BASE_URL` | Endpoint | The facilities_echo API base URL. |
| `UTILITYLINE_SERVICE_AREAS_BASE_URL` | Endpoint | The service_areas_hifld API base URL. |
| `UTILITYLINE_DISTRICTS_BASE_URL` | Endpoint | The districts_tceq API base URL. |
| `UTILITYLINE_PIPELINES_BASE_URL` | Endpoint | The pipelines_dot API base URL. |
| `UTILITYLINE_FRS_BASE_URL` | Endpoint | The cleanup_frs API base URL. |
| `UTILITYLINE_CLEANUP_FRS_BROWNFIELDS_BASE_URL` | Endpoint | The base URL of the `cleanup_frs_environmental_site_brownfields` instance. |
| `UTILITYLINE_CLEANUP_FRS_SUPERFUND_BASE_URL` | Endpoint | The base URL of the `cleanup_frs_environmental_site_superfund` instance. |

Transport, auth, TLS profile, retries and credential rotation are SDK components; see the scion-sdk documentation for the inherited `SCION_*` and `MCP_*` variables.

## Specifications

Every behavior is a row in `specs/utilityline-connector/` with a bound test (`specs/README.md` indexes the specs). Status is computed, never written. `specs/utilityline-connector/research.md` ends with a `Reviewer:` line that reads `pending` until a different agent has run the `spec-red-team` skill.

## Development

```bash
uv sync --all-extras
uv run pytest
uvx pre-commit run --all-files
```

`AGENTS.md` holds the contributor guidance, the spec-driven flow and the release steps (bump first, tag last).

## License

MIT. See `LICENSE`.
