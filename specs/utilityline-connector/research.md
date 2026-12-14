# CONN-UTILITYLINE-CONNECTOR — Research

Governing spec: [spec.md](spec.md). Plan: [plan.md](plan.md).

## Grounding

- Entry point: `utilityline_connector/__init__.py:28` declares the SDK `Connector` over the brief's clients, one prefix per upstream.
- Caller: each served tool calls `utilityline_connector/api_client.py:61` (the brief's operations).
- Guard: `utilityline_connector/api_client.py:1` refuses an empty id before any request.
- Client: `utilityline_connector/auth.py:21` builds the SDK-governed HTTP client of each upstream.
- Contract: `utilityline_connector/connector_contracts.py:9` re-exports the served tuples; the declarations live one module per resource in `utilityline_connector/contracts/`, each step declaring the refusals its call can produce.
- Source declaration: `utilityline_connector/connector_sources.py:7` holds the declared sources.
- Ontology: `utilityline_connector/ontology/utilityline.ttl:10` declares the record classes with their catalog parents and the join properties.
- Tests: `tests/test_api_client.py:382` binds row `CONN-UTILITYLINE-CONNECTOR-R001`.
- Existing rows: `CONN-UTILITYLINE-CONNECTOR-R001`, `CONN-UTILITYLINE-CONNECTOR-R002`, `CONN-UTILITYLINE-CONNECTOR-R003` in [requirements.md](requirements.md).
- Test of the guard: `tests/test_api_client.py:1` binds row `CONN-UTILITYLINE-CONNECTOR-R002`.
- Refusals: `tests/test_api_client.py:433` binds row `CONN-UTILITYLINE-CONNECTOR-R002` over every contract step.
- Join test: `tests/test_ontology.py:31` binds row `CONN-UTILITYLINE-CONNECTOR-R003`.
- Cross-repo row: `SCION-CONNECTOR-CONTROL-R019.1` (the SDK components the connector builds on).

## Assumptions

- A-1: The upstreams, their auth and their operations come from the connector brief. Status: decided D-1. Decision: the SDK client factory owns transport, authentication and TLS of each upstream.
- A-2: The operations are the brief's real ones. Status: decided D-2. Decision: extend the operations and the rows in the same change.
- A-3: An empty id is the one input the connector guards. Status: resolved-by-fact `utilityline_connector/api_client.py:1`. Decision: guard that one input and let the provider refuse the rest.

## Gap sweep

- crud: `CONN-UTILITYLINE-CONNECTOR-R001`
- consumers: `CONN-UTILITYLINE-CONNECTOR-R001`
- config: n/a: each upstream owns its base-URL and credential variables through the SDK client factory
- docs: n/a: README and packaged skills describe the tools; no row owns prose
- observability: n/a: the SDK serve path owns trace events and metrics for every tool
- security-privacy: `CONN-UTILITYLINE-CONNECTOR-R002`
- performance: n/a: one provider request per call, bounded by the SDK client
- deploy: n/a: the SDK and pipelines own images and rendering
- non-goals: `CONN-UTILITYLINE-CONNECTOR-R001`

## Contradictions

- same-repo: none found against the rows of this repository
- cross-repo-index: none found with `pipelines-hook spec-id-index`; re-run it once the index is available
- constitution: none found
- ecosystem-boundaries: none found; the connector owns calls and mappings only

## Decisions

- D-1: The brief names the upstreams and their auth; the SDK client factory owns the wire.
- D-2: The generated operations are the brief's; the connector author extends the rows in the same change.
- D-3: The fleet joins are stated in the spec and the join properties are declared in the ontology.

## Alternatives

- One generic tool with an action argument. Rejected: each operation is its own tool so risk classes and approvals attach to one operation.
- A hand-written HTTP client. Rejected: the SDK client factory owns authentication, TLS, retries and rotation.
- Declare the join classes in another connector's pack. Rejected: the fleet joins classes through the catalog parents and the join properties this pack declares.

## Review

- Author: the scaffold, from the sample operations; the authoring agent replaces this line with its own name
- Reviewer: pending. A different agent must run `spec-red-team`, replace this line with its own name and close every finding it records; the scaffold never claims a review happened

## Surface verification of R004 to R007

- R004 queue: one grid operator's keyless listing; other operators publish workbooks or keyed APIs. Service areas: a hosted public copy of the retail service territory layer, read by the dotted id `attributes.OBJECTID`.
- R005 districts: one state's groundwater conservation district layer from a hosted public feature service. `district_wells` stays open: no open per-district well inventory was found, and the wells for a district's bounding box are read with `monitoring_wells`.
- R006 wells: one state regulator's portal, with no coordinates, so the location is the county. Pipelines: the federal transportation open-data service's natural gas pipeline layer (operator, status, type; a 2020 reporting vintage). The earlier finding that the national pipeline map needs registration still holds for that map; this layer is a different, keyless surface.
- R007 facilities: the national compliance data service, a two-step read (`facility_search` returns the query id, `permitted_facilities` pages it). Cleanup sites: the facility registry map service layers for brownfields and Superfund, read by the dotted id `attributes.REGISTRY_ID`; neither layer publishes a status field.

## Surface verification and open parts of R004 to R007

- R004 queue: delivered over one grid operator's keyless queue listing. Other operators publish workbooks or keyed APIs. `utility_service_areas` stays open: the service-territory polygons are public map-service features whose id sits at `attributes.<field>`, and a typed source reads its id by a flat key. This is a builder gap (`id_field` accepts no dotted path).
- R005 water districts: stays open for the same reason (every surveyed district boundary surface is a map service). `district_wells` depends on the boundaries and stays open with them.
- R006 wells: delivered over one state regulator's open-data portal (well number, name, type, status, operator number, county, field); that dataset publishes no coordinates, so the location is the county. `regulated_pipelines` stays open: the national pipeline map requires registration, so the surface is unavailable and the row's refusal applies.
- R007 permitted facilities: delivered over the national compliance data service (registry id, name, address, permit types, compliance status), a two-step read: `facility_search` returns the query id and `permitted_facilities` pages it. `cleanup_sites` stays open: the brownfield and cleanup layers are map-service features with a nested id (the same builder gap) and the cleanup program tables surveyed answer 404.
