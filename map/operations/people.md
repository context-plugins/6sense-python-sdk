<!-- Generated file — do not edit; regenerated with the SDK. -->

# People — operations

Accessor: `client.people` · Source: `sense6/apis/people.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded, and an operation with no table mentions nothing but builtins and those.

### client.people.get_enrichment

- **Route**: `POST /v2/people/enrichment`
- **Auth**: `api_key`
- **Server**: `default_6sense_enrichment_api`
- **Signature**: `def get_enrichment(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `ScribeEnrichmentResponse`
- **Returns (raw)**: `ApiResult[ScribeEnrichmentResponse, GetEnrichmentErrorBody]`
- **Error**: `GetEnrichmentErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 402, 403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ScribeEnrichmentResponse` | `sense6/models/scribe_enrichment_response.py` |
| `GetEnrichmentErrorBody` | `sense6/errors/get_enrichment_error.py` |
| `ErrorResponse` | `sense6/models/error_response.py` |

### client.people.get_score

- **Route**: `POST /v2/people/score`
- **Auth**: `api_key`
- **Server**: `default_6sense_enrichment_api`
- **Signature**: `def get_score(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `ScribeScoreResponse`
- **Returns (raw)**: `ApiResult[ScribeScoreResponse, GetScoreErrorBody]`
- **Error**: `GetScoreErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 402, 403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ScribeScoreResponse` | `sense6/models/scribe_score_response.py` |
| `GetScoreErrorBody` | `sense6/errors/get_score_error.py` |
| `ErrorResponse` | `sense6/models/error_response.py` |

### client.people.get_score_and_enrichment

- **Route**: `POST /v2/people/full`
- **Auth**: `api_key`
- **Server**: `default_6sense_enrichment_api`
- **Signature**: `def get_score_and_enrichment(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `ScribeResponse`
- **Returns (raw)**: `ApiResult[ScribeResponse, GetScoreAndEnrichmentErrorBody]`
- **Error**: `GetScoreAndEnrichmentErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 402, 403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ScribeResponse` | `sense6/models/scribe_response.py` |
| `GetScoreAndEnrichmentErrorBody` | `sense6/errors/get_score_and_enrichment_error.py` |
| `ErrorResponse` | `sense6/models/error_response.py` |

### client.people.get_search_dictionary

- **Route**: `GET /v2/people/search/dictionary`
- **Auth**: `token_auth`
- **Server**: `default_6sense_enrichment_api`
- **Signature**: `def get_search_dictionary(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RawError]`
- **Error**: `RawError` — **Case B**

### client.people.score_v2

- **Route**: `POST /v2/people`
- **Auth**: `api_key`
- **Server**: `default_6sense_enrichment_api`
- **Signature**: `def score_v2(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `ScribeResponse`
- **Returns (raw)**: `ApiResult[ScribeResponse, ScoreV2ErrorBody]`
- **Error**: `ScoreV2ErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 402, 403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ScribeResponse` | `sense6/models/scribe_response.py` |
| `ScoreV2ErrorBody` | `sense6/errors/score_v2_error.py` |
| `ErrorResponse` | `sense6/models/error_response.py` |

### client.people.search_people

- **Route**: `POST /v2/people/search`
- **Auth**: `token_auth`
- **Server**: `default_6sense_enrichment_api`
- **Signature**: `def search_people(body: PeopleSearchRequest | PeopleSearchRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `PeopleSearchResponse`
- **Returns (raw)**: `ApiResult[PeopleSearchResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `PeopleSearchRequest` | `sense6/models/people_search_request.py` |
| `PeopleSearchRequestDict` | `sense6/models/people_search_request.py` |
| `PeopleSearchResponse` | `sense6/models/people_search_response.py` |

