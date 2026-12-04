# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [Sense6Client](sense6/client.py)

## CompanyApi

> Source: [CompanyApi](sense6/apis/company_api.py)

<details>
<summary><code>def get_accounts_list(segment_id: int, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SegmentAccountsResponse, GetAccountsListErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.company_api.with_raw_response.get_accounts_list(1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SegmentAccountsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccountsListErrorBody
```

**Async**

```python
result = await async_client.company_api.with_raw_response.get_accounts_list(1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SegmentAccountsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccountsListErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>segment_id</code> | <code>int</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](sense6/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](sense6/core/results.py)&#91;[SegmentAccountsResponse](sense6/models/segment_accounts_response.py), [GetAccountsListErrorBody](sense6/errors/get_accounts_list_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SegmentAccountsResponse](sense6/models/segment_accounts_response.py)</code>

**On `Failure`**: `error` is <code>[GetAccountsListErrorBody](sense6/errors/get_accounts_list_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403 | <code>[ErrorResponse](sense6/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](sense6/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_accounts_list_1(segment_id: int, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SegmentAccountsResponse, GetAccountsList1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.company_api.with_raw_response.get_accounts_list_1(1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SegmentAccountsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccountsList1ErrorBody
```

**Async**

```python
result = await async_client.company_api.with_raw_response.get_accounts_list_1(1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SegmentAccountsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccountsList1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>segment_id</code> | <code>int</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](sense6/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](sense6/core/results.py)&#91;[SegmentAccountsResponse](sense6/models/segment_accounts_response.py), [GetAccountsList1ErrorBody](sense6/errors/get_accounts_list1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SegmentAccountsResponse](sense6/models/segment_accounts_response.py)</code>

**On `Failure`**: `error` is <code>[GetAccountsList1ErrorBody](sense6/errors/get_accounts_list1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403 | <code>[ErrorResponse](sense6/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](sense6/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_company_details(ip: str, *, epsilon_cookie: str | None = None, x_6s_custom_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CompanyDetailsResponse, GetCompanyDetailsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Identify a company from an IP address. Returns firmographics, scoring, buying stage, profile fit, and segment membership.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.company_api.with_raw_response.get_company_details("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CompanyDetailsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCompanyDetailsErrorBody
```

**Async**

```python
result = await async_client.company_api.with_raw_response.get_company_details("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CompanyDetailsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCompanyDetailsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>ip</code> | <code>str</code> | Visitor IP address (IPv4 or IPv6). |
| <code>epsilon_cookie</code> | <code>str \| None</code> | 6sense visitor tracking cookie.<br>**Default**: <code>None</code> |
| <code>x_6s_custom_id</code> | <code>str \| None</code> | Custom client-supplied identifier for tracking.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](sense6/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](sense6/core/results.py)&#91;[CompanyDetailsResponse](sense6/models/company_details_response.py), [GetCompanyDetailsErrorBody](sense6/errors/get_company_details_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CompanyDetailsResponse](sense6/models/company_details_response.py)</code> -- Company identified.

**On `Failure`**: `error` is <code>[GetCompanyDetailsErrorBody](sense6/errors/get_company_details_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404, 429 | <code>[RawError](sense6/core/results.py)</code> |
| anything unmapped | <code>[RawError](sense6/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_products_list(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ProductResponse, GetProductsListErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.company_api.with_raw_response.get_products_list()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ProductResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetProductsListErrorBody
```

**Async**

```python
result = await async_client.company_api.with_raw_response.get_products_list()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ProductResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetProductsListErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](sense6/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](sense6/core/results.py)&#91;[ProductResponse](sense6/models/product_response.py), [GetProductsListErrorBody](sense6/errors/get_products_list_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ProductResponse](sense6/models/product_response.py)</code>

**On `Failure`**: `error` is <code>[GetProductsListErrorBody](sense6/errors/get_products_list_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403 | <code>[ErrorResponse](sense6/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](sense6/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_segments(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[OrgToSegmentsResponse, GetSegmentsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.company_api.with_raw_response.get_segments()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type OrgToSegmentsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSegmentsErrorBody
```

**Async**

```python
result = await async_client.company_api.with_raw_response.get_segments()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type OrgToSegmentsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSegmentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](sense6/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](sense6/core/results.py)&#91;[OrgToSegmentsResponse](sense6/models/org_to_segments_response.py), [GetSegmentsErrorBody](sense6/errors/get_segments_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[OrgToSegmentsResponse](sense6/models/org_to_segments_response.py)</code>

**On `Failure`**: `error` is <code>[GetSegmentsErrorBody](sense6/errors/get_segments_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403 | <code>[ErrorResponse](sense6/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](sense6/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_segments_1(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[OrgToSegmentsResponse, GetSegments1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.company_api.with_raw_response.get_segments_1()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type OrgToSegmentsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSegments1ErrorBody
```

**Async**

```python
result = await async_client.company_api.with_raw_response.get_segments_1()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type OrgToSegmentsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSegments1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](sense6/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](sense6/core/results.py)&#91;[OrgToSegmentsResponse](sense6/models/org_to_segments_response.py), [GetSegments1ErrorBody](sense6/errors/get_segments1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[OrgToSegmentsResponse](sense6/models/org_to_segments_response.py)</code>

**On `Failure`**: `error` is <code>[GetSegments1ErrorBody](sense6/errors/get_segments1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403 | <code>[ErrorResponse](sense6/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](sense6/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def validate_segment(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ValidateSegmentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.company_api.with_raw_response.validate_segment()
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ValidateSegmentErrorBody
```

**Async**

```python
result = await async_client.company_api.with_raw_response.validate_segment()
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ValidateSegmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](sense6/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](sense6/core/results.py)&#91;None, [ValidateSegmentErrorBody](sense6/errors/validate_segment_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ValidateSegmentErrorBody](sense6/errors/validate_segment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403 | <code>[ErrorResponse](sense6/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](sense6/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Enrichment

> Source: [Enrichment](sense6/apis/enrichment.py)

<details>
<summary><code>def company_firmographics(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ScribeEnrichmentResponse, CompanyFirmographicsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.enrichment.with_raw_response.company_firmographics()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ScribeEnrichmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CompanyFirmographicsErrorBody
```

**Async**

```python
result = await async_client.enrichment.with_raw_response.company_firmographics()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ScribeEnrichmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CompanyFirmographicsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](sense6/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](sense6/core/results.py)&#91;[ScribeEnrichmentResponse](sense6/models/scribe_enrichment_response.py), [CompanyFirmographicsErrorBody](sense6/errors/company_firmographics_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ScribeEnrichmentResponse](sense6/models/scribe_enrichment_response.py)</code>

**On `Failure`**: `error` is <code>[CompanyFirmographicsErrorBody](sense6/errors/company_firmographics_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403 | <code>[ErrorResponse](sense6/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](sense6/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def enrich_people(body: list[EnrichmentRequest | EnrichmentRequestDict], *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[EnrichmentResponse, EnrichPeopleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Batch enrich up to 25 contacts per request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.enrichment.with_raw_response.enrich_people([EnrichmentRequest()])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EnrichmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnrichPeopleErrorBody
```

**Async**

```python
result = await async_client.enrichment.with_raw_response.enrich_people([EnrichmentRequest()])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EnrichmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnrichPeopleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>list&#91;[EnrichmentRequest](sense6/models/enrichment_request.py) \| [EnrichmentRequestDict](sense6/models/enrichment_request.py)&#93;</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](sense6/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](sense6/core/results.py)&#91;[EnrichmentResponse](sense6/models/enrichment_response.py), [EnrichPeopleErrorBody](sense6/errors/enrich_people_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[EnrichmentResponse](sense6/models/enrichment_response.py)</code> -- Enriched contacts returned.

**On `Failure`**: `error` is <code>[EnrichPeopleErrorBody](sense6/errors/enrich_people_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 422, 429 | <code>[RawError](sense6/core/results.py)</code> |
| anything unmapped | <code>[RawError](sense6/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## People

> Source: [People](sense6/apis/people.py)

<details>
<summary><code>def get_enrichment(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ScribeEnrichmentResponse, GetEnrichmentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.people.with_raw_response.get_enrichment()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ScribeEnrichmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEnrichmentErrorBody
```

**Async**

```python
result = await async_client.people.with_raw_response.get_enrichment()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ScribeEnrichmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEnrichmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](sense6/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](sense6/core/results.py)&#91;[ScribeEnrichmentResponse](sense6/models/scribe_enrichment_response.py), [GetEnrichmentErrorBody](sense6/errors/get_enrichment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ScribeEnrichmentResponse](sense6/models/scribe_enrichment_response.py)</code>

**On `Failure`**: `error` is <code>[GetEnrichmentErrorBody](sense6/errors/get_enrichment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403 | <code>[ErrorResponse](sense6/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](sense6/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_score(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ScribeScoreResponse, GetScoreErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.people.with_raw_response.get_score()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ScribeScoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetScoreErrorBody
```

**Async**

```python
result = await async_client.people.with_raw_response.get_score()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ScribeScoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetScoreErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](sense6/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](sense6/core/results.py)&#91;[ScribeScoreResponse](sense6/models/scribe_score_response.py), [GetScoreErrorBody](sense6/errors/get_score_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ScribeScoreResponse](sense6/models/scribe_score_response.py)</code>

**On `Failure`**: `error` is <code>[GetScoreErrorBody](sense6/errors/get_score_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403 | <code>[ErrorResponse](sense6/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](sense6/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_score_and_enrichment(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ScribeResponse, GetScoreAndEnrichmentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.people.with_raw_response.get_score_and_enrichment()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ScribeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetScoreAndEnrichmentErrorBody
```

**Async**

```python
result = await async_client.people.with_raw_response.get_score_and_enrichment()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ScribeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetScoreAndEnrichmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](sense6/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](sense6/core/results.py)&#91;[ScribeResponse](sense6/models/scribe_response.py), [GetScoreAndEnrichmentErrorBody](sense6/errors/get_score_and_enrichment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ScribeResponse](sense6/models/scribe_response.py)</code>

**On `Failure`**: `error` is <code>[GetScoreAndEnrichmentErrorBody](sense6/errors/get_score_and_enrichment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403 | <code>[ErrorResponse](sense6/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](sense6/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_search_dictionary(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns valid filter values for job title, function, level, industry, and other facets.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.people.with_raw_response.get_search_dictionary()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.people.with_raw_response.get_search_dictionary()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](sense6/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](sense6/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](sense6/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Dictionary returned.

**On `Failure`**: `error` is <code>[RawError](sense6/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def score_v2(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ScribeResponse, ScoreV2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.people.with_raw_response.score_v2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ScribeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ScoreV2ErrorBody
```

**Async**

```python
result = await async_client.people.with_raw_response.score_v2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ScribeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ScoreV2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](sense6/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](sense6/core/results.py)&#91;[ScribeResponse](sense6/models/scribe_response.py), [ScoreV2ErrorBody](sense6/errors/score_v2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ScribeResponse](sense6/models/scribe_response.py)</code>

**On `Failure`**: `error` is <code>[ScoreV2ErrorBody](sense6/errors/score_v2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403 | <code>[ErrorResponse](sense6/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](sense6/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def search_people(body: PeopleSearchRequest | PeopleSearchRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PeopleSearchResponse, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns contact profiles matching the supplied domain and filters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.people.with_raw_response.search_people(PeopleSearchRequest(domain="some example string"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PeopleSearchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.people.with_raw_response.search_people(PeopleSearchRequest(domain="some example string"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PeopleSearchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[PeopleSearchRequest](sense6/models/people_search_request.py) \| [PeopleSearchRequestDict](sense6/models/people_search_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](sense6/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](sense6/core/results.py)&#91;[PeopleSearchResponse](sense6/models/people_search_response.py), [RawError](sense6/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[PeopleSearchResponse](sense6/models/people_search_response.py)</code> -- Search results returned.

**On `Failure`**: `error` is <code>[RawError](sense6/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## Scoring

> Source: [Scoring](sense6/apis/scoring.py)

<details>
<summary><code>def score(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ScribeResponse, ScoreErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.scoring.with_raw_response.score()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ScribeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ScoreErrorBody
```

**Async**

```python
result = await async_client.scoring.with_raw_response.score()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ScribeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ScoreErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](sense6/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](sense6/core/results.py)&#91;[ScribeResponse](sense6/models/scribe_response.py), [ScoreErrorBody](sense6/errors/score_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ScribeResponse](sense6/models/scribe_response.py)</code>

**On `Failure`**: `error` is <code>[ScoreErrorBody](sense6/errors/score_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403 | <code>[ErrorResponse](sense6/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](sense6/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

