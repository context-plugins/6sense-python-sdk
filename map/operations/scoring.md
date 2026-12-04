<!-- Generated file — do not edit; regenerated with the SDK. -->

# Scoring — operations

Accessor: `client.scoring` · Source: `sense6/apis/scoring.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.scoring.score

- **Route**: `POST /v1/scoring/people`
- **Auth**: `token_auth`
- **Server**: `default_scribe_scoring_api`
- **Signature**: `def score(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `ScribeResponse`
- **Returns (raw)**: `ApiResult[ScribeResponse, ScoreErrorBody]`
- **Error**: `ScoreErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 402, 403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ScribeResponse` | `sense6/models/scribe_response.py` |
| `ScoreErrorBody` | `sense6/errors/score_error.py` |
| `ErrorResponse` | `sense6/models/error_response.py` |

