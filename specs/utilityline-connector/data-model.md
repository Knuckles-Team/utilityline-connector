# CONN-UTILITYLINE-CONNECTOR — Data model

The records below are the types this connector adds. The row that defines each type is `CONN-UTILITYLINE-CONNECTOR-R001`; the classes and join properties are declared in the ontology block of `utilityline_connector/ontology/utilityline.ttl`.

## Record classes

- `EiaSeries` (Eia Series) rolls up onto `core:Series`, `core:Concept`.
  - Source `eia_eia_series` read by `eia_electricity_retail_sales`; the id is `id`; fields: `id` from `id`.
- `GroundwaterObservation` (Groundwater Observation) rolls up onto `core:Observation`, `core:Concept`.
  - Source `usgs_gw_groundwater_observation` read by `usgs_gw_ogc_landing`; the id is `id`; fields: `id` from `id`.
- `InterconnectionRequest` (Interconnection Request) rolls up onto `core:Event`, `core:Concept`.
  - Source `grid_miso_interconnection_request` read by `grid_miso_interconnection_queue`; the id is `projectNumber`; fields: `projectNumber` from `projectNumber`, `queueDate` from `queueDate`, `inService` from `inService`, `transmissionOwner` from `transmissionOwner`, `county` from `county`, `state` from `state`, `svcType` from `svcType`, `summerNetMW` from `summerNetMW`, `fuelType` from `fuelType`, `applicationStatus` from `applicationStatus`.
- `RegulatedWell` (Regulated Well) rolls up onto `core:Place`, `core:Concept`.
  - Source `wells_ny_regulated_well` read by `wells_ny_regulated_wells`; the id is `api_well_number`; fields: `api_well_number` from `api_well_number`, `well_name` from `well_name`, `well_type` from `well_type`, `well_status` from `well_status`, `status_date` from `status_date`, `operator_number` from `operator_number`, `county` from `county`, `producing_field` from `producing_field`.
- `EnvironmentalSite` (Environmental Site) rolls up onto `core:Place`, `core:Concept`.
  - Source `facilities_echo_environmental_site` read by `facilities_echo_permitted_facilities`; the id is `RegistryID`; fields: `RegistryID` from `RegistryID`, `FacName` from `FacName`, `FacStreet` from `FacStreet`, `FacCity` from `FacCity`, `FacState` from `FacState`, `FacZip` from `FacZip`, `FacCounty` from `FacCounty`, `CWAPermitTypes` from `CWAPermitTypes`, `RCRAPermitTypes` from `RCRAPermitTypes`, `FacComplianceStatus` from `FacComplianceStatus`.
  - Source `cleanup_frs_environmental_site_brownfields` read by `cleanup_frs_cleanup_sites`; the id is `attributes.REGISTRY_ID`; fields: `object_id` from `attributes.OBJECTID`, `registry_id` from `attributes.REGISTRY_ID`, `name` from `attributes.PRIMARY_NAME`, `address` from `attributes.LOCATION_ADDRESS`, `city` from `attributes.CITY_NAME`, `county` from `attributes.COUNTY_NAME`, `state` from `attributes.STATE_CODE`, `latitude` from `attributes.LATITUDE83`, `longitude` from `attributes.LONGITUDE83`.
  - Source `cleanup_frs_environmental_site_superfund` read by `cleanup_frs_superfund_sites`; the id is `attributes.REGISTRY_ID`; fields: `object_id` from `attributes.OBJECTID`, `registry_id` from `attributes.REGISTRY_ID`, `name` from `attributes.PRIMARY_NAME`, `address` from `attributes.LOCATION_ADDRESS`, `city` from `attributes.CITY_NAME`, `county` from `attributes.COUNTY_NAME`, `state` from `attributes.STATE_CODE`, `latitude` from `attributes.LATITUDE83`, `longitude` from `attributes.LONGITUDE83`.
- `UtilityServiceArea` (Utility Service Area) rolls up onto `core:Region`, `core:Concept`.
  - Source `service_areas_hifld_utility_service_area` read by `service_areas_hifld_utility_service_areas`; the id is `attributes.OBJECTID`; fields: `object_id` from `attributes.OBJECTID`, `utility_id` from `attributes.ID`, `name` from `attributes.NAME`, `state` from `attributes.STATE`, `utility_type` from `attributes.TYPE`.
- `WaterDistrict` (Water District) rolls up onto `core:Region`, `core:Concept`.
  - Source `districts_tceq_water_district` read by `districts_tceq_water_districts`; the id is `attributes.OBJECTID`; fields: `object_id` from `attributes.OBJECTID`, `name` from `attributes.DISTNAME`, `short_name` from `attributes.SHORTNAM`, `status` from `attributes.CSTATUS`.
- `RegulatedPipeline` (Regulated Pipeline) rolls up onto `core:Place`, `core:Concept`.
  - Source `pipelines_dot_regulated_pipeline` read by `pipelines_dot_regulated_pipelines`; the id is `attributes.objectid`; fields: `object_id` from `attributes.objectid`, `operator` from `attributes.operator`, `status` from `attributes.status`, `pipeline_type` from `attributes.typepipe`.

## Ontology

Join properties the ontology declares:

- `wellRegion` joins `GroundwaterObservation` onto the core class `Region`.
- `supplySeries` joins `EiaSeries` onto the core class `Series`.
- `servedRegion` joins `EiaSeries` onto the core class `Region`.
- `facilityIdentity` joins `EiaSeries` onto the core class `InfrastructureEntity`.
- `aquiferRegion` joins `GroundwaterObservation` onto the core class `Region`.
- `queueRegion` joins `InterconnectionRequest` onto the core class `Region`.
- `wellGround` joins `RegulatedWell` onto the core class `Region`.
- `siteRegion` joins `EnvironmentalSite` onto the core class `Region`.
- `serviceAreaRegion` joins `UtilityServiceArea` onto the core class `Region`.
- `districtGround` joins `WaterDistrict` onto the core class `Region`.
- `pipelineGround` joins `RegulatedPipeline` onto the core class `Region`.

## Identity and key fields

### InterconnectionRequest

Under `core:Event`. One record per queue project: `projectNumber` (the id), `queueDate`, `inService`, `transmissionOwner`, `county`, `state`, `svcType`, `summerNetMW`, `fuelType`, `applicationStatus`.

### RegulatedWell

Under `core:Place`. One record per regulated well: `api_well_number` (the id), `well_name`, `well_type`, `well_status`, `status_date`, `operator_number`, `county`, `producing_field`.

### EnvironmentalSite

Under `core:Place`. One record per permitted facility: `RegistryID` (the id), `FacName`, `FacStreet`, `FacCity`, `FacState`, `FacZip`, `FacCounty`, `CWAPermitTypes`, `RCRAPermitTypes`, `FacComplianceStatus`.
