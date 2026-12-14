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

### CQ-5 Which utilityline interconnection requests fall in the regions that townsquare and deedline catalog?

- Join keys: queue county and state to community and parcel geography
- OWL: InterconnectionRequest queueRegion core:Region
- SHACL: every queue request names its state
- UQL: SELECT ?q ?r WHERE { ?q a ul:InterconnectionRequest ; ul:queueRegion ?r }

The join properties the ontology declares for this question:

- `:queueRegion` joins `:InterconnectionRequest` onto the declared core class `core:Region`.

### CQ-6 Which utilityline regulated wells sit on the ground that stratigraph maps?

- Join keys: well county and field to unit and wetland geography
- OWL: RegulatedWell wellGround core:Region
- SHACL: every regulated well names its county
- UQL: SELECT ?w ?r WHERE { ?w a ul:RegulatedWell ; ul:wellGround ?r }

The join properties the ontology declares for this question:

- `:wellGround` joins `:RegulatedWell` onto the declared core class `core:Region`.

### CQ-7 Which utilityline permitted facilities sit in the communities that townsquare catalogs?

- Join keys: facility county and zip to community geography
- OWL: EnvironmentalSite siteRegion core:Region
- SHACL: every permitted facility names its state and county
- UQL: SELECT ?s ?r WHERE { ?s a ul:EnvironmentalSite ; ul:siteRegion ?r }

The join properties the ontology declares for this question:

- `:siteRegion` joins `:EnvironmentalSite` onto the declared core class `core:Region`.

### CQ-8 Which utilityline utility service areas cover the communities and parcels that townsquare and deedline catalog?

- Join keys: service territory polygon and state to community and parcel geography
- OWL: UtilityServiceArea serviceAreaRegion core:Region
- SHACL: every service area names its utility and state
- UQL: SELECT ?a ?r WHERE { ?a a ul:UtilityServiceArea ; ul:serviceAreaRegion ?r }

The join properties the ontology declares for this question:

- `:serviceAreaRegion` joins `:UtilityServiceArea` onto the declared core class `core:Region`.

### CQ-9 Which utilityline water districts overlay the wetlands and soils that stratigraph maps?

- Join keys: district boundary to unit and wetland geography
- OWL: WaterDistrict districtGround core:Region
- SHACL: every water district names its boundary
- UQL: SELECT ?d ?r WHERE { ?d a ul:WaterDistrict ; ul:districtGround ?r }

The join properties the ontology declares for this question:

- `:districtGround` joins `:WaterDistrict` onto the declared core class `core:Region`.

### CQ-10 Which utilityline pipelines cross the flood zones that breakwater maps?

- Join keys: pipeline line geometry to flood zone polygons
- OWL: RegulatedPipeline pipelineGround core:Region
- SHACL: every pipeline names its operator
- UQL: SELECT ?p ?r WHERE { ?p a ul:RegulatedPipeline ; ul:pipelineGround ?r }

The join properties the ontology declares for this question:

- `:pipelineGround` joins `:RegulatedPipeline` onto the declared core class `core:Region`.
