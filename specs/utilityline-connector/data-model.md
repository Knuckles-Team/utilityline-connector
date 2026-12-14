# CONN-UTILITYLINE-CONNECTOR data model

The ontology pack `utilityline_connector/ontology/utilityline.ttl` declares each record class under a core class. The declared sources in `utilityline_connector/connector_sources.py` map each response field onto the record.

## InterconnectionRequest

Under `core:Event`. One record per queue project: `projectNumber` (the id), `queueDate`, `inService`, `transmissionOwner`, `county`, `state`, `svcType`, `summerNetMW`, `fuelType`, `applicationStatus`.

## RegulatedWell

Under `core:Place`. One record per regulated well: `api_well_number` (the id), `well_name`, `well_type`, `well_status`, `status_date`, `operator_number`, `county`, `producing_field`.

## EnvironmentalSite

Under `core:Place`. One record per permitted facility: `RegistryID` (the id), `FacName`, `FacStreet`, `FacCity`, `FacState`, `FacZip`, `FacCounty`, `CWAPermitTypes`, `RCRAPermitTypes`, `FacComplianceStatus`.
