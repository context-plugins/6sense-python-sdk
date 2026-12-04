<!-- Generated file — do not edit; regenerated with the SDK. -->

# Enrichment — operations

Accessor: `client.enrichment` · Source: `sense6/apis/enrichment.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.enrichment.company_firmographics

- **Route**: `POST /v1/enrichment/company`
- **Auth**: `api_key`
- **Server**: `default_6sense_enrichment_api`
- **Signature**: `def company_firmographics(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `ScribeEnrichmentResponse`
- **Returns (raw)**: `ApiResult[ScribeEnrichmentResponse, CompanyFirmographicsErrorBody]`
- **Error**: `CompanyFirmographicsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 402, 403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ScribeEnrichmentResponse` | `sense6/models/scribe_enrichment_response.py` |
| `CompanyFirmographicsErrorBody` | `sense6/errors/company_firmographics_error.py` |
| `ErrorResponse` | `sense6/models/error_response.py` |

### client.enrichment.enrich_people

- **Route**: `POST /v2/enrichment/people`
- **Auth**: `token_auth`
- **Server**: `default_6sense_enrichment_api`
- **Signature**: `def enrich_people(body: list[EnrichmentRequest | EnrichmentRequestDict], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `EnrichmentResponse`
- **Returns (raw)**: `ApiResult[EnrichmentResponse, EnrichPeopleErrorBody]`
- **Error**: `EnrichPeopleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 422, 429, anything unmapped]

| Type | Source |
| --- | --- |
| `EnrichmentRequest` | `sense6/models/enrichment_request.py` |
| `EnrichmentRequestDict` | `sense6/models/enrichment_request.py` |
| `EnrichmentResponse` | `sense6/models/enrichment_response.py` |
| `EnrichPeopleErrorBody` | `sense6/errors/enrich_people_error.py` |

