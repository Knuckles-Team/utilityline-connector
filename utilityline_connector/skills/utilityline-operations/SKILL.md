---
name: utilityline-operations
skill_type: skill
domain: connector
description: Operate Utilityline through its MCP tools. Use when reading or changing Utilityline records.
---

# Utilityline operations

Read before you change. Ask for approval before any write; delete only after the user confirms.

## Eia
- `eia_electricity_retail_sales`: read. Electricity retail sales by sector and state. Key required: the SDK carries the free EIA key from UTILITYLINE_EIA_TOKEN as the api_key parameter; the live route.
- `eia_rto_fuel_fossil_generation`: read. Hourly fuel-based electricity generation by RTO (grid side of supply). Key required, same typed refusal; the SDK carries the key as api_key.
- `eia_natural_gas_storage`: read. Working gas stored in underground reservoirs. Key required, same typed refusal; the SDK carries the key as api_key.
- `eia_sector_facets`: read. Sector identifier facet values. Key required; the SDK carries the key as api_key.

## Usgs Gw
- `usgs_gw_ogc_landing`: read. OGC API landing page with collection links.
- `usgs_gw_ogc_collections`: read. All published water data collections.
- `usgs_gw_groundwater_continuous`: read. Continuous (real-time) observations; filter groundwater levels with parameter_code 72177 and monitoring_location_id. Keyless; a free api_key raises rate limits.
- `usgs_gw_latest_groundwater`: read. Latest value of every continuous time series.
- `usgs_gw_groundwater_peaks`: read. Peak (high and low) observations per time series.
- `usgs_gw_monitoring_wells`: read. Monitoring locations including wells; filter by site_type and free-text q. Keyless; free api_key raises rate limits.
- `usgs_gw_parameter_codes`: read. Parameter code reference (groundwater level is 72177).

## Grid Miso
- `grid_miso_interconnection_queue`: read. Generator interconnection queue of one grid operator (project, queue date, owner, state, fuel, megawatts, status).

## Wells Ny
- `wells_ny_regulated_wells`: read. Oil, gas and other regulated wells of one state regulator (well number, name, type, status, operator, county, field).

## Facilities Echo
- `facilities_echo_facility_search`: read. Start a regulated facility query by state, county or bounding box; the reply names the query id the facility pages are read with.
- `facilities_echo_permitted_facilities`: read. One page of the permitted facilities of a query id (registry id, name, address, permit types, compliance status).

## Service Areas Hifld
- `service_areas_hifld_utility_service_areas`: read. Electric retail service territory polygons (utility, state, type) for a bounding box, attributes and optional geometry.

## Districts Tceq
- `districts_tceq_water_districts`: read. Groundwater conservation district boundaries (name, status) for a bounding box, attributes and optional geometry.

## Pipelines Dot
- `pipelines_dot_regulated_pipelines`: read. Natural gas pipeline lines (operator, status, type) for a bounding box, attributes and optional geometry.

## Cleanup Frs
- `cleanup_frs_cleanup_sites`: read. Brownfield cleanup sites (registry id, name, address, county, coordinates) for a bounding box.
- `cleanup_frs_superfund_sites`: read. Superfund cleanup sites (registry id, name, address, county, coordinates) for a bounding box.
