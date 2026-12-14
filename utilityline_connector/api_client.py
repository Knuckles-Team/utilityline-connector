"""The Utilityline API operations, generated from the connector brief.

The SDK serves one MCP tool per public method, one prefix per upstream. The HTTP
verb in each docstring sets the tool's risk class: GET is read-only, PUT and POST
write, DELETE is destructive and asks the caller to confirm.
"""

from typing import Any

import httpx
from scion_sdk.exceptions import RefusalError


def _compact(values: dict[str, Any]) -> dict[str, Any]:
    """The arguments the caller set; an unset optional argument is not sent."""
    return {key: value for key, value in values.items() if value is not None}


def _result(response: Any) -> dict[str, Any]:
    """The decoded body, or an empty object for a reply with no body."""
    return response.json() if getattr(response, "content", b"") else {}


def _send(call: Any, *args: Any, **kwargs: Any) -> dict[str, Any]:
    """One request: transport failures and error replies become the typed refusals."""
    try:
        response = call(*args, **kwargs)
    except httpx.TimeoutException:
        raise RefusalError("TIMEOUT", "the call exceeded its bound") from None
    except httpx.RequestError:
        raise RefusalError(
            "UPSTREAM_UNAVAILABLE", "the upstream is unreachable"
        ) from None
    if response.status_code == 429:
        raise RefusalError("RATE_LIMITED", "the upstream rate limited the call")
    if response.status_code in (401, 403):
        raise RefusalError("AUTH_FAILED", "the upstream refused the credential")
    if response.status_code == 404:
        raise RefusalError("NOT_FOUND", "no record has the id")
    if response.status_code in (400, 422):
        raise RefusalError("INVALID_ARGUMENT", "the upstream refused the arguments")
    return _result(response)


def _require_range(
    value: Any, name: str, minimum: float | None, maximum: float | None
) -> None:
    """Refuse a number outside its declared range before any request."""
    if value is None:
        return
    if minimum is not None and value < minimum:
        raise RefusalError(
            "INVALID_ARGUMENT", f"the argument {name} is below its minimum {minimum}"
        )
    if maximum is not None and value > maximum:
        raise RefusalError(
            "INVALID_ARGUMENT", f"the argument {name} is above its maximum {maximum}"
        )


class EiaApi:
    """One method per Utilityline Eia API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def electricity_retail_sales(
        self,
        offset: int | None = None,
        length: int | None = None,
        sort: str | None = None,
    ) -> dict[str, Any]:
        """GET /electricity/retail-sales/data/: Electricity retail sales by sector and state. Key required: the SDK carries the free EIA key from UTILITYLINE_EIA_TOKEN as the api_key parameter; the live route."""
        return _send(
            self._http.get,
            "/electricity/retail-sales/data/",
            params=_compact({"offset": offset, "length": length, "sort": sort}),
        )

    def rto_fuel_fossil_generation(
        self,
        offset: int | None = None,
        length: int | None = None,
        sort: str | None = None,
    ) -> dict[str, Any]:
        """GET /electricity/rto/fuel-fossil-generation/data/: Hourly fuel-based electricity generation by RTO (grid side of supply). Key required, same typed refusal; the SDK carries the key as api_key."""
        return _send(
            self._http.get,
            "/electricity/rto/fuel-fossil-generation/data/",
            params=_compact({"offset": offset, "length": length, "sort": sort}),
        )

    def natural_gas_storage(
        self,
        offset: int | None = None,
        length: int | None = None,
        sort: str | None = None,
    ) -> dict[str, Any]:
        """GET /natural-gas/storage/stored-gas-working-gas/data/: Working gas stored in underground reservoirs. Key required, same typed refusal; the SDK carries the key as api_key."""
        return _send(
            self._http.get,
            "/natural-gas/storage/stored-gas-working-gas/data/",
            params=_compact({"offset": offset, "length": length, "sort": sort}),
        )

    def sector_facets(
        self,
        offset: int | None = None,
        length: int | None = None,
        sort: str | None = None,
    ) -> dict[str, Any]:
        """GET /facet/sectorid/: Sector identifier facet values. Key required; the SDK carries the key as api_key."""
        return _send(
            self._http.get,
            "/facet/sectorid/",
            params=_compact({"offset": offset, "length": length, "sort": sort}),
        )


class UsgsGwApi:
    """One method per Utilityline Usgs Gw API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def ogc_landing(self) -> dict[str, Any]:
        """GET /ogcapi/v1/: OGC API landing page with collection links."""
        return _send(
            self._http.get,
            "/ogcapi/v1/",
        )

    def ogc_collections(self) -> dict[str, Any]:
        """GET /ogcapi/v1/collections: All published water data collections."""
        return _send(
            self._http.get,
            "/ogcapi/v1/collections",
        )

    def groundwater_continuous(
        self,
        limit: int | None = None,
        offset: int | None = None,
        bbox: str | None = None,
        datetime: str | None = None,
        parameter_code: str | None = None,
        monitoring_location_id: str | None = None,
        api_key: str | None = None,
    ) -> dict[str, Any]:
        """GET /ogcapi/v1/collections/continuous/items: Continuous (real-time) observations; filter groundwater levels with parameter_code 72177 and monitoring_location_id. Keyless; a free api_key raises rate limits."""
        return _send(
            self._http.get,
            "/ogcapi/v1/collections/continuous/items",
            params=_compact(
                {
                    "limit": limit,
                    "offset": offset,
                    "bbox": bbox,
                    "datetime": datetime,
                    "parameter_code": parameter_code,
                    "monitoring_location_id": monitoring_location_id,
                    "api_key": api_key,
                }
            ),
        )

    def latest_groundwater(
        self,
        limit: int | None = None,
        offset: int | None = None,
        bbox: str | None = None,
        parameter_code: str | None = None,
        api_key: str | None = None,
    ) -> dict[str, Any]:
        """GET /ogcapi/v1/collections/latest-continuous/items: Latest value of every continuous time series."""
        return _send(
            self._http.get,
            "/ogcapi/v1/collections/latest-continuous/items",
            params=_compact(
                {
                    "limit": limit,
                    "offset": offset,
                    "bbox": bbox,
                    "parameter_code": parameter_code,
                    "api_key": api_key,
                }
            ),
        )

    def groundwater_peaks(
        self,
        limit: int | None = None,
        offset: int | None = None,
        bbox: str | None = None,
        datetime: str | None = None,
        parameter_code: str | None = None,
        api_key: str | None = None,
    ) -> dict[str, Any]:
        """GET /ogcapi/v1/collections/peaks/items: Peak (high and low) observations per time series."""
        return _send(
            self._http.get,
            "/ogcapi/v1/collections/peaks/items",
            params=_compact(
                {
                    "limit": limit,
                    "offset": offset,
                    "bbox": bbox,
                    "datetime": datetime,
                    "parameter_code": parameter_code,
                    "api_key": api_key,
                }
            ),
        )

    def monitoring_wells(
        self,
        limit: int | None = None,
        offset: int | None = None,
        bbox: str | None = None,
        site_type: str | None = None,
        id: str | None = None,
        q: str | None = None,
        api_key: str | None = None,
    ) -> dict[str, Any]:
        """GET /ogcapi/v1/collections/monitoring-locations/items: Monitoring locations including wells; filter by site_type and free-text q. Keyless; free api_key raises rate limits."""
        return _send(
            self._http.get,
            "/ogcapi/v1/collections/monitoring-locations/items",
            params=_compact(
                {
                    "limit": limit,
                    "offset": offset,
                    "bbox": bbox,
                    "site_type": site_type,
                    "id": id,
                    "q": q,
                    "api_key": api_key,
                }
            ),
        )

    def parameter_codes(
        self,
        limit: int | None = None,
        offset: int | None = None,
        api_key: str | None = None,
    ) -> dict[str, Any]:
        """GET /ogcapi/v1/collections/parameter-codes/items: Parameter code reference (groundwater level is 72177)."""
        return _send(
            self._http.get,
            "/ogcapi/v1/collections/parameter-codes/items",
            params=_compact({"limit": limit, "offset": offset, "api_key": api_key}),
        )


class GridMisoApi:
    """One method per Utilityline Grid Miso API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def interconnection_queue(
        self, page_number: int | None = None, page_size: int | None = None
    ) -> dict[str, Any]:
        """GET /api/giqueue/getprojects: Generator interconnection queue of one grid operator (project, queue date, owner, state, fuel, megawatts, status)."""
        _require_range(page_size, "page_size", 1, 1000)
        return _send(
            self._http.get,
            "/api/giqueue/getprojects",
            params=_compact({"pageNumber": page_number, "pageSize": page_size}),
        )


class WellsNyApi:
    """One method per Utilityline Wells Ny API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def regulated_wells(
        self,
        limit: int | None = None,
        offset: int | None = None,
        where: str | None = None,
        order: str | None = None,
    ) -> dict[str, Any]:
        """GET /resource/szye-wmt3.json: Oil, gas and other regulated wells of one state regulator (well number, name, type, status, operator, county, field)."""
        _require_range(limit, "limit", 1, 50000)
        return _send(
            self._http.get,
            "/resource/szye-wmt3.json",
            params=_compact(
                {"$limit": limit, "$offset": offset, "$where": where, "$order": order}
            ),
        )


class FacilitiesEchoApi:
    """One method per Utilityline Facilities Echo API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def facility_search(
        self,
        p_st: str | None = None,
        p_co: str | None = None,
        p_c1lat: str | None = None,
        p_c1lon: str | None = None,
        p_c2lat: str | None = None,
        p_c2lon: str | None = None,
        p_act: str | None = None,
    ) -> dict[str, Any]:
        """GET /echo/echo_rest_services.get_facilities: Start a regulated facility query by state, county or bounding box; the reply names the query id the facility pages are read with."""
        return _send(
            self._http.get,
            "/echo/echo_rest_services.get_facilities",
            params=_compact(
                {
                    "output": "JSON",
                    "p_st": p_st,
                    "p_co": p_co,
                    "p_c1lat": p_c1lat,
                    "p_c1lon": p_c1lon,
                    "p_c2lat": p_c2lat,
                    "p_c2lon": p_c2lon,
                    "p_act": p_act,
                }
            ),
        )

    def permitted_facilities(
        self,
        qid: str | None = None,
        pageno: int | None = None,
        pagesize: int | None = None,
    ) -> dict[str, Any]:
        """GET /echo/echo_rest_services.get_qid: One page of the permitted facilities of a query id (registry id, name, address, permit types, compliance status)."""
        _require_range(pagesize, "pagesize", 1, 1000)
        return _send(
            self._http.get,
            "/echo/echo_rest_services.get_qid",
            params=_compact(
                {"output": "JSON", "qid": qid, "pageno": pageno, "pagesize": pagesize}
            ),
        )


class ServiceAreasHifldApi:
    """One method per Utilityline Service Areas Hifld API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def utility_service_areas(
        self,
        geometry: str | None = None,
        geometry_type: str | None = None,
        in_sr: int | None = None,
        spatial_rel: str | None = None,
        result_offset: int | None = None,
        result_record_count: int | None = None,
        return_geometry: bool | None = None,
    ) -> dict[str, Any]:
        """GET /BAJNi3EgCdtQ1BCG/arcgis/rest/services/Electric_Retail_Service_Territories/FeatureServer/0/query: Electric retail service territory polygons (utility, state, type) for a bounding box, attributes and optional geometry."""
        _require_range(result_record_count, "result_record_count", 1, 2000)
        return _send(
            self._http.get,
            "/BAJNi3EgCdtQ1BCG/arcgis/rest/services/Electric_Retail_Service_Territories/FeatureServer/0/query",
            params=_compact(
                {
                    "f": "json",
                    "outFields": "*",
                    "where": "1=1",
                    "geometry": geometry,
                    "geometryType": geometry_type,
                    "inSR": in_sr,
                    "spatialRel": spatial_rel,
                    "resultOffset": result_offset,
                    "resultRecordCount": result_record_count,
                    "returnGeometry": return_geometry,
                }
            ),
        )


class DistrictsTceqApi:
    """One method per Utilityline Districts Tceq API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def water_districts(
        self,
        geometry: str | None = None,
        geometry_type: str | None = None,
        in_sr: int | None = None,
        spatial_rel: str | None = None,
        result_offset: int | None = None,
        result_record_count: int | None = None,
        return_geometry: bool | None = None,
    ) -> dict[str, Any]:
        """GET /LYMgRMwHfrWWEg3s/arcgis/rest/services/TCEQ_Groundwater_Conservation_Districts/FeatureServer/0/query: Groundwater conservation district boundaries (name, status) for a bounding box, attributes and optional geometry."""
        _require_range(result_record_count, "result_record_count", 1, 2000)
        return _send(
            self._http.get,
            "/LYMgRMwHfrWWEg3s/arcgis/rest/services/TCEQ_Groundwater_Conservation_Districts/FeatureServer/0/query",
            params=_compact(
                {
                    "f": "json",
                    "outFields": "*",
                    "where": "1=1",
                    "geometry": geometry,
                    "geometryType": geometry_type,
                    "inSR": in_sr,
                    "spatialRel": spatial_rel,
                    "resultOffset": result_offset,
                    "resultRecordCount": result_record_count,
                    "returnGeometry": return_geometry,
                }
            ),
        )


class PipelinesDotApi:
    """One method per Utilityline Pipelines Dot API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def regulated_pipelines(
        self,
        geometry: str | None = None,
        geometry_type: str | None = None,
        in_sr: int | None = None,
        spatial_rel: str | None = None,
        result_offset: int | None = None,
        result_record_count: int | None = None,
        return_geometry: bool | None = None,
    ) -> dict[str, Any]:
        """GET /server/rest/services/Hosted/Natural_Gas_Pipelines_US_EIA/FeatureServer/0/query: Natural gas pipeline lines (operator, status, type) for a bounding box, attributes and optional geometry."""
        _require_range(result_record_count, "result_record_count", 1, 2000)
        return _send(
            self._http.get,
            "/server/rest/services/Hosted/Natural_Gas_Pipelines_US_EIA/FeatureServer/0/query",
            params=_compact(
                {
                    "f": "json",
                    "outFields": "*",
                    "where": "1=1",
                    "geometry": geometry,
                    "geometryType": geometry_type,
                    "inSR": in_sr,
                    "spatialRel": spatial_rel,
                    "resultOffset": result_offset,
                    "resultRecordCount": result_record_count,
                    "returnGeometry": return_geometry,
                }
            ),
        )


class CleanupFrsApi:
    """One method per Utilityline Cleanup Frs API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def cleanup_sites(
        self,
        geometry: str | None = None,
        geometry_type: str | None = None,
        in_sr: int | None = None,
        spatial_rel: str | None = None,
        result_offset: int | None = None,
        result_record_count: int | None = None,
        return_geometry: bool | None = None,
    ) -> dict[str, Any]:
        """GET /arcgis/rest/services/OEI/FRS_INTERESTS/MapServer/0/query: Brownfield cleanup sites (registry id, name, address, county, coordinates) for a bounding box."""
        _require_range(result_record_count, "result_record_count", 1, 2000)
        return _send(
            self._http.get,
            "/arcgis/rest/services/OEI/FRS_INTERESTS/MapServer/0/query",
            params=_compact(
                {
                    "f": "json",
                    "outFields": "*",
                    "where": "1=1",
                    "geometry": geometry,
                    "geometryType": geometry_type,
                    "inSR": in_sr,
                    "spatialRel": spatial_rel,
                    "resultOffset": result_offset,
                    "resultRecordCount": result_record_count,
                    "returnGeometry": return_geometry,
                }
            ),
        )

    def superfund_sites(
        self,
        geometry: str | None = None,
        geometry_type: str | None = None,
        in_sr: int | None = None,
        spatial_rel: str | None = None,
        result_offset: int | None = None,
        result_record_count: int | None = None,
        return_geometry: bool | None = None,
    ) -> dict[str, Any]:
        """GET /arcgis/rest/services/OEI/FRS_INTERESTS/MapServer/21/query: Superfund cleanup sites (registry id, name, address, county, coordinates) for a bounding box."""
        _require_range(result_record_count, "result_record_count", 1, 2000)
        return _send(
            self._http.get,
            "/arcgis/rest/services/OEI/FRS_INTERESTS/MapServer/21/query",
            params=_compact(
                {
                    "f": "json",
                    "outFields": "*",
                    "where": "1=1",
                    "geometry": geometry,
                    "geometryType": geometry_type,
                    "inSR": in_sr,
                    "spatialRel": spatial_rel,
                    "resultOffset": result_offset,
                    "resultRecordCount": result_record_count,
                    "returnGeometry": return_geometry,
                }
            ),
        )
