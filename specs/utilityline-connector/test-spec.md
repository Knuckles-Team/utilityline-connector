# CONN-UTILITYLINE-CONNECTOR — Test specification

| Test ID | Requirement | Proving test |
|---|---|---|
| T-001 | `CONN-UTILITYLINE-CONNECTOR-R001` | `tests/test_api_client.py::test_each_operation_calls_its_endpoint` |
| T-002 | `CONN-UTILITYLINE-CONNECTOR-R002` | `tests/test_api_client.py::test_every_contract_step_declares_its_refusals` |
| T-003 | `CONN-UTILITYLINE-CONNECTOR-R002` | `tests/test_api_client.py::test_an_error_reply_refuses_with_its_typed_code` |
| T-004 | `CONN-UTILITYLINE-CONNECTOR-R002` | `tests/test_api_client.py::test_a_transport_failure_refuses_with_its_typed_code` |
| T-005 | `CONN-UTILITYLINE-CONNECTOR-R003` | `tests/test_ontology.py::test_the_join_properties_exist_with_core_ranges` |

SDK-generated behavior tests (fleet name, content, ontology, source, startup,
version) run from the SDK pytest plugin in any environment that installs it;
this repository copies none of them.

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-UTILITYLINE-CONNECTOR-R001` | n/a: the operations validate nothing beyond their typed signature | n/a: the SDK client owns the HTTP dependency | n/a: the tool holds no state | n/a: one request returns one reply | n/a: the SDK client owns retries and each tool call is independent | n/a: the SDK client owns the timeout and the retries | n/a: the SDK client sends the declared credential and the provider enforces access | n/a: the tool holds no stored data |
| `CONN-UTILITYLINE-CONNECTOR-R002` | CONN-UTILITYLINE-CONNECTOR-R002 (the guards and the `_send` mapping refuse the bad arguments) | n/a: the SDK client owns the HTTP dependency | n/a: the tool holds no state | n/a: a refusal returns its code and changes nothing here | n/a: the SDK client owns retries; a refusal is returned, not retried | CONN-UTILITYLINE-CONNECTOR-R002 (the `_send` helper maps the timeout to TIMEOUT) | n/a: the SDK client sends the declared credential and the provider enforces access | n/a: the codes are the connector's own |
| `CONN-UTILITYLINE-CONNECTOR-R003` | n/a: the ontology file takes no input | CONN-UTILITYLINE-CONNECTOR-R001 (the join properties name this connector's record classes) | n/a: the ontology file is static data | n/a: the ontology file loads whole | n/a: no I/O beyond a file read | n/a: the test reads one file | n/a: the ontology holds no credential or data | CONN-UTILITYLINE-CONNECTOR-R003 (a missing join property or a non-core range fails the test) |
| `CONN-UTILITYLINE-CONNECTOR-R004` | CONN-UTILITYLINE-CONNECTOR-R002 (the guards refuse the bad arguments before any request) | n/a: the SDK client owns the HTTP dependency | n/a: the tool holds no state | n/a: one request returns one reply | n/a: the SDK client owns retries and each tool call is independent | CONN-UTILITYLINE-CONNECTOR-R002 (the `_send` helper maps the timeout to TIMEOUT) | n/a: the SDK client sends the declared credential and the provider enforces access | n/a: the tools hold no stored data |
| `CONN-UTILITYLINE-CONNECTOR-R005` | CONN-UTILITYLINE-CONNECTOR-R002 (the guards refuse the bad arguments before any request) | n/a: the SDK client owns the HTTP dependency | n/a: the tool holds no state | n/a: one request returns one reply | n/a: the SDK client owns retries and each tool call is independent | CONN-UTILITYLINE-CONNECTOR-R002 (the `_send` helper maps the timeout to TIMEOUT) | n/a: the SDK client sends the declared credential and the provider enforces access | n/a: the tools hold no stored data |
| `CONN-UTILITYLINE-CONNECTOR-R006` | CONN-UTILITYLINE-CONNECTOR-R002 (the guards refuse the bad arguments before any request) | n/a: the SDK client owns the HTTP dependency | n/a: the tool holds no state | n/a: one request returns one reply | n/a: the SDK client owns retries and each tool call is independent | CONN-UTILITYLINE-CONNECTOR-R002 (the `_send` helper maps the timeout to TIMEOUT) | n/a: the SDK client sends the declared credential and the provider enforces access | n/a: the tools hold no stored data |
| `CONN-UTILITYLINE-CONNECTOR-R007` | CONN-UTILITYLINE-CONNECTOR-R002 (the guards refuse the bad arguments before any request) | n/a: the SDK client owns the HTTP dependency | n/a: the tool holds no state | n/a: one request returns one reply | n/a: the SDK client owns retries and each tool call is independent | CONN-UTILITYLINE-CONNECTOR-R002 (the `_send` helper maps the timeout to TIMEOUT) | n/a: the SDK client sends the declared credential and the provider enforces access | n/a: the tools hold no stored data |

## Row test entries

- `CONN-UTILITYLINE-CONNECTOR-R004`: `tests/test_connector_sources.py::test_power_grid_queue_source_maps_its_fields` passes: a recorded queue page maps to records with project number, queue date, megawatts and status. `utility_service_areas` is open and unbound.
- `CONN-UTILITYLINE-CONNECTOR-R005`: `tests/test_connector_sources.py::test_the_served_well_read_takes_a_bounding_box` passes for the served part (wells by bounding box). The boundaries and `district_wells` are open and unbound.
- `CONN-UTILITYLINE-CONNECTOR-R006`: `tests/test_connector_sources.py::test_well_source_maps_identifier_status_operator_and_county` passes: a recorded well page maps to records with well number, status, operator and county. `regulated_pipelines` is open and unbound.
- `CONN-UTILITYLINE-CONNECTOR-R007`: `tests/test_connector_sources.py::test_environmental_site_source_maps_registry_id_permits_and_status` passes: a recorded facility page maps to records with registry id, permit types and compliance status. `cleanup_sites` is open and unbound.
