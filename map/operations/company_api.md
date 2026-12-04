<!-- Generated file — do not edit; regenerated with the SDK. -->

# CompanyApi — operations

Accessor: `client.company_api` · Source: `sense6/apis/company_api.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.company_api.get_accounts_list

- **Route**: `GET /company/v1/segment/{segment_id}`
- **Auth**: `api_key`
- **Server**: `default`
- **Signature**: `def get_accounts_list(segment_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `segment_id`
- **Params**: `segment_id` — path
- **Returns (parsed)**: `SegmentAccountsResponse`
- **Returns (raw)**: `ApiResult[SegmentAccountsResponse, GetAccountsListErrorBody]`
- **Error**: `GetAccountsListErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 402, 403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SegmentAccountsResponse` | `sense6/models/segment_accounts_response.py` |
| `GetAccountsListErrorBody` | `sense6/errors/get_accounts_list_error.py` |
| `ErrorResponse` | `sense6/models/error_response.py` |

### client.company_api.get_accounts_list_1

- **Route**: `GET /v1/company/segment/{segment_id}`
- **Auth**: `api_key`
- **Server**: `default`
- **Signature**: `def get_accounts_list_1(segment_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `segment_id`
- **Params**: `segment_id` — path
- **Returns (parsed)**: `SegmentAccountsResponse`
- **Returns (raw)**: `ApiResult[SegmentAccountsResponse, GetAccountsList1ErrorBody]`
- **Error**: `GetAccountsList1ErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 402, 403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SegmentAccountsResponse` | `sense6/models/segment_accounts_response.py` |
| `GetAccountsList1ErrorBody` | `sense6/errors/get_accounts_list1_error.py` |
| `ErrorResponse` | `sense6/models/error_response.py` |

### client.company_api.get_company_details

- **Route**: `GET /v3/company/details`
- **Auth**: `token_auth`
- **Server**: `default`
- **Signature**: `def get_company_details(ip: str, *, epsilon_cookie: str | None = None, x_6s_custom_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `ip`
- **Params**: `ip` — query · `epsilon_cookie` — header `EpsilonCookie` · `x_6s_custom_id` — header `X-6s-CustomID`
- **Returns (parsed)**: `CompanyDetailsResponse`
- **Returns (raw)**: `ApiResult[CompanyDetailsResponse, GetCompanyDetailsErrorBody]`
- **Error**: `GetCompanyDetailsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 404, 429, anything unmapped]

| Type | Source |
| --- | --- |
| `CompanyDetailsResponse` | `sense6/models/company_details_response.py` |
| `GetCompanyDetailsErrorBody` | `sense6/errors/get_company_details_error.py` |

### client.company_api.get_products_list

- **Route**: `GET /v1/company/products`
- **Auth**: `api_key`
- **Server**: `default`
- **Signature**: `def get_products_list(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `ProductResponse`
- **Returns (raw)**: `ApiResult[ProductResponse, GetProductsListErrorBody]`
- **Error**: `GetProductsListErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 402, 403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ProductResponse` | `sense6/models/product_response.py` |
| `GetProductsListErrorBody` | `sense6/errors/get_products_list_error.py` |
| `ErrorResponse` | `sense6/models/error_response.py` |

### client.company_api.get_segments

- **Route**: `GET /company/v1/segments`
- **Auth**: `api_key`
- **Server**: `default`
- **Signature**: `def get_segments(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `OrgToSegmentsResponse`
- **Returns (raw)**: `ApiResult[OrgToSegmentsResponse, GetSegmentsErrorBody]`
- **Error**: `GetSegmentsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 402, 403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OrgToSegmentsResponse` | `sense6/models/org_to_segments_response.py` |
| `GetSegmentsErrorBody` | `sense6/errors/get_segments_error.py` |
| `ErrorResponse` | `sense6/models/error_response.py` |

### client.company_api.get_segments_1

- **Route**: `GET /v1/company/segments`
- **Auth**: `api_key`
- **Server**: `default`
- **Signature**: `def get_segments_1(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `OrgToSegmentsResponse`
- **Returns (raw)**: `ApiResult[OrgToSegmentsResponse, GetSegments1ErrorBody]`
- **Error**: `GetSegments1ErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 402, 403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OrgToSegmentsResponse` | `sense6/models/org_to_segments_response.py` |
| `GetSegments1ErrorBody` | `sense6/errors/get_segments1_error.py` |
| `ErrorResponse` | `sense6/models/error_response.py` |

### client.company_api.validate_segment

- **Route**: `GET /v1/company/validate_access/segments`
- **Auth**: `api_key`
- **Server**: `default`
- **Signature**: `def validate_segment(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ValidateSegmentErrorBody]`
- **Error**: `ValidateSegmentErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 402, 403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ValidateSegmentErrorBody` | `sense6/errors/validate_segment_error.py` |
| `ErrorResponse` | `sense6/models/error_response.py` |

