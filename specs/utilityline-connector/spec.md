# CONN-UTILITYLINE-CONNECTOR — Utilityline connector

Owner: utilityline-connector.

## Outcome

The Utilityline connector serves one MCP tool per brief operation and states the fleet joins.

## Scope

In scope: the operations, source mappings, prompts, skills, ontology and fleet joins of Utilityline.
Out of scope: server start, tests of SDK behavior, version files, container files and gates (the SDK and pipelines own them).

## Why a new spec

No spec in this repository owns the Utilityline operations.

## User Scenarios & Testing

### User Story 1 - Call a tool (Priority: P1)

An operator calls a served Utilityline tool.

**Acceptance Scenarios**:

1. **Given** a valid call, **When** the tool runs, **Then** the tool sends its one request through the sdk client and returns the decoded body.

### User Story 2 - Every refusal is declared and produced (Priority: P1)

A caller makes the call the row refuses: when a caller invokes a tool and the call fails: an empty id, a refused argument, a refused credential, a rate limit, a timeout or an unreachable upstream.

**Acceptance Scenarios**:

1. **Given** that call, **When** the tool runs, **Then** The call refuses with the typed code the contracts declare, never as a swallowed result or a raw exception.

### Edge Cases

- An empty id refuses before any request is sent.
- A provider error reaches the caller as the SDK error, never as a swallowed result.

## Assumptions

- The Utilityline upstreams stay reachable at the configured base URLs.
- The SDK keeps owning transport, authentication, TLS and retries.
- The operations are the brief's real ones; extending them extends the rows in the same change.

## Cross-connector use cases

The Utilityline record classes join with the classes other fleet connectors serve
through the identities below. Each competency question joins this connector's classes
with the classes served by at least two other fleet connectors.

### CQ-1 Which utilityline groundwater observations and monitoring wells sit on the parcels and communities that deedline and townsquare catalog?

- Join keys: well coordinates and bbox to parcel geography and census geography
- OWL: GroundwaterObservation wellRegion core:Region; EiaSeries supplySeries core:Series
- SHACL: every groundwater observation names the region of its well
- UQL: SELECT ?g ?r WHERE { ?g a ul:GroundwaterObservation ; ul:wellRegion ?r }

The join properties the ontology declares for this question:

- `:wellRegion` joins `:GroundwaterObservation` onto the declared core class `core:Region`.
- `:supplySeries` joins `:EiaSeries` onto the declared core class `core:Series`.

### CQ-2 Which utilityline energy and water series overlap the flood hazard zones and storm tracks that breakwater monitors for the same communities?

- Join keys: RTO and state geography to flood zones; well geography to gauge geography
- OWL: EiaSeries servedRegion core:Region
- SHACL: every series names the region it serves
- UQL: SELECT ?e ?r WHERE { ?e a ul:EiaSeries ; ul:servedRegion ?r }

The join properties the ontology declares for this question:

- `:servedRegion` joins `:EiaSeries` onto the declared core class `core:Region`.

### CQ-3 Which utilityline series and observations resolve to the identities and places that concordance catalogs for the same utilities and wells?

- Join keys: utility names, well identifiers and state codes to QIDs
- OWL: EiaSeries facilityIdentity core:InfrastructureEntity
- SHACL: every utility series names its infrastructure identity
- UQL: SELECT ?e ?i WHERE { ?e a ul:EiaSeries ; ul:facilityIdentity ?i }

The join properties the ontology declares for this question:

- `:facilityIdentity` joins `:EiaSeries` onto the declared core class `core:InfrastructureEntity`.

### CQ-4 Where do utilityline groundwater levels and peaks overlap the wetlands, soils and stratigraph units that stratigraph maps on the same ground?

- Join keys: well aquifer codes and geography to unit and wetland geography
- OWL: GroundwaterObservation aquiferRegion core:Region
- SHACL: every groundwater series names its aquifer region
- UQL: SELECT ?g ?r WHERE { ?g a ul:GroundwaterObservation ; ul:aquiferRegion ?r }

The join properties the ontology declares for this question:

- `:aquiferRegion` joins `:GroundwaterObservation` onto the declared core class `core:Region`.
