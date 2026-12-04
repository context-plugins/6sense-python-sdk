# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [Sense6Client](sense6/client.py)

## CompanyApi

> Source: [CompanyApi](sense6/apis/company_api.py)

<details>
<summary><code>def get_accounts_list(segment_id: int, *, request_options: RequestOptionsOrDict | None = None) -> SegmentAccountsResponse</code></summary>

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
try:
    response = client.company_api.get_accounts_list(1)
    # TODO: Handle 'response' of type SegmentAccountsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccountsListErrorBody
```

**Async**

```python
try:
    response = await async_client.company_api.get_accounts_list(1)
    # TODO: Handle 'response' of type SegmentAccountsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccountsListErrorBody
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

**OnSuccess**: <code>[SegmentAccountsResponse](sense6/models/segment_accounts_response.py)</code>

**OnError**: <code>[ApiError](sense6/core/exceptions.py)&#91;[GetAccountsListErrorBody](sense6/errors/get_accounts_list_error.py)&#93;</code>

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
<summary><code>def get_accounts_list_1(segment_id: int, *, request_options: RequestOptionsOrDict | None = None) -> SegmentAccountsResponse</code></summary>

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
try:
    response = client.company_api.get_accounts_list_1(1)
    # TODO: Handle 'response' of type SegmentAccountsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccountsList1ErrorBody
```

**Async**

```python
try:
    response = await async_client.company_api.get_accounts_list_1(1)
    # TODO: Handle 'response' of type SegmentAccountsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccountsList1ErrorBody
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

**OnSuccess**: <code>[SegmentAccountsResponse](sense6/models/segment_accounts_response.py)</code>

**OnError**: <code>[ApiError](sense6/core/exceptions.py)&#91;[GetAccountsList1ErrorBody](sense6/errors/get_accounts_list1_error.py)&#93;</code>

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
<summary><code>def get_company_details(ip: str, *, epsilon_cookie: str | None = None, x_6s_custom_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> CompanyDetailsResponse</code></summary>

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
try:
    response = client.company_api.get_company_details("some example string")
    # TODO: Handle 'response' of type CompanyDetailsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCompanyDetailsErrorBody
```

**Async**

```python
try:
    response = await async_client.company_api.get_company_details("some example string")
    # TODO: Handle 'response' of type CompanyDetailsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCompanyDetailsErrorBody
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

**OnSuccess**: <code>[CompanyDetailsResponse](sense6/models/company_details_response.py)</code> -- Company identified.

**OnError**: <code>[ApiError](sense6/core/exceptions.py)&#91;[GetCompanyDetailsErrorBody](sense6/errors/get_company_details_error.py)&#93;</code>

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
<summary><code>def get_products_list(*, request_options: RequestOptionsOrDict | None = None) -> ProductResponse</code></summary>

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
try:
    response = client.company_api.get_products_list()
    # TODO: Handle 'response' of type ProductResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetProductsListErrorBody
```

**Async**

```python
try:
    response = await async_client.company_api.get_products_list()
    # TODO: Handle 'response' of type ProductResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetProductsListErrorBody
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

**OnSuccess**: <code>[ProductResponse](sense6/models/product_response.py)</code>

**OnError**: <code>[ApiError](sense6/core/exceptions.py)&#91;[GetProductsListErrorBody](sense6/errors/get_products_list_error.py)&#93;</code>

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
<summary><code>def get_segments(*, request_options: RequestOptionsOrDict | None = None) -> OrgToSegmentsResponse</code></summary>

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
try:
    response = client.company_api.get_segments()
    # TODO: Handle 'response' of type OrgToSegmentsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSegmentsErrorBody
```

**Async**

```python
try:
    response = await async_client.company_api.get_segments()
    # TODO: Handle 'response' of type OrgToSegmentsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSegmentsErrorBody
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

**OnSuccess**: <code>[OrgToSegmentsResponse](sense6/models/org_to_segments_response.py)</code>

**OnError**: <code>[ApiError](sense6/core/exceptions.py)&#91;[GetSegmentsErrorBody](sense6/errors/get_segments_error.py)&#93;</code>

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
<summary><code>def get_segments_1(*, request_options: RequestOptionsOrDict | None = None) -> OrgToSegmentsResponse</code></summary>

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
try:
    response = client.company_api.get_segments_1()
    # TODO: Handle 'response' of type OrgToSegmentsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSegments1ErrorBody
```

**Async**

```python
try:
    response = await async_client.company_api.get_segments_1()
    # TODO: Handle 'response' of type OrgToSegmentsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSegments1ErrorBody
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

**OnSuccess**: <code>[OrgToSegmentsResponse](sense6/models/org_to_segments_response.py)</code>

**OnError**: <code>[ApiError](sense6/core/exceptions.py)&#91;[GetSegments1ErrorBody](sense6/errors/get_segments1_error.py)&#93;</code>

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
<summary><code>def validate_segment(*, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.company_api.validate_segment()
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ValidateSegmentErrorBody
```

**Async**

```python
try:
    await async_client.company_api.validate_segment()
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ValidateSegmentErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](sense6/core/exceptions.py)&#91;[ValidateSegmentErrorBody](sense6/errors/validate_segment_error.py)&#93;</code>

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
<summary><code>def company_firmographics(*, request_options: RequestOptionsOrDict | None = None) -> ScribeEnrichmentResponse</code></summary>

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
try:
    response = client.enrichment.company_firmographics()
    # TODO: Handle 'response' of type ScribeEnrichmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CompanyFirmographicsErrorBody
```

**Async**

```python
try:
    response = await async_client.enrichment.company_firmographics()
    # TODO: Handle 'response' of type ScribeEnrichmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CompanyFirmographicsErrorBody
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

**OnSuccess**: <code>[ScribeEnrichmentResponse](sense6/models/scribe_enrichment_response.py)</code>

**OnError**: <code>[ApiError](sense6/core/exceptions.py)&#91;[CompanyFirmographicsErrorBody](sense6/errors/company_firmographics_error.py)&#93;</code>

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
<summary><code>def enrich_people(body: list[EnrichmentRequest | EnrichmentRequestDict], *, request_options: RequestOptionsOrDict | None = None) -> EnrichmentResponse</code></summary>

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
try:
    response = client.enrichment.enrich_people([EnrichmentRequest()])
    # TODO: Handle 'response' of type EnrichmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type EnrichPeopleErrorBody
```

**Async**

```python
try:
    response = await async_client.enrichment.enrich_people([EnrichmentRequest()])
    # TODO: Handle 'response' of type EnrichmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type EnrichPeopleErrorBody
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

**OnSuccess**: <code>[EnrichmentResponse](sense6/models/enrichment_response.py)</code> -- Enriched contacts returned.

**OnError**: <code>[ApiError](sense6/core/exceptions.py)&#91;[EnrichPeopleErrorBody](sense6/errors/enrich_people_error.py)&#93;</code>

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
<summary><code>def get_enrichment(*, request_options: RequestOptionsOrDict | None = None) -> ScribeEnrichmentResponse</code></summary>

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
try:
    response = client.people.get_enrichment()
    # TODO: Handle 'response' of type ScribeEnrichmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetEnrichmentErrorBody
```

**Async**

```python
try:
    response = await async_client.people.get_enrichment()
    # TODO: Handle 'response' of type ScribeEnrichmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetEnrichmentErrorBody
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

**OnSuccess**: <code>[ScribeEnrichmentResponse](sense6/models/scribe_enrichment_response.py)</code>

**OnError**: <code>[ApiError](sense6/core/exceptions.py)&#91;[GetEnrichmentErrorBody](sense6/errors/get_enrichment_error.py)&#93;</code>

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
<summary><code>def get_score(*, request_options: RequestOptionsOrDict | None = None) -> ScribeScoreResponse</code></summary>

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
try:
    response = client.people.get_score()
    # TODO: Handle 'response' of type ScribeScoreResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetScoreErrorBody
```

**Async**

```python
try:
    response = await async_client.people.get_score()
    # TODO: Handle 'response' of type ScribeScoreResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetScoreErrorBody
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

**OnSuccess**: <code>[ScribeScoreResponse](sense6/models/scribe_score_response.py)</code>

**OnError**: <code>[ApiError](sense6/core/exceptions.py)&#91;[GetScoreErrorBody](sense6/errors/get_score_error.py)&#93;</code>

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
<summary><code>def get_score_and_enrichment(*, request_options: RequestOptionsOrDict | None = None) -> ScribeResponse</code></summary>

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
try:
    response = client.people.get_score_and_enrichment()
    # TODO: Handle 'response' of type ScribeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetScoreAndEnrichmentErrorBody
```

**Async**

```python
try:
    response = await async_client.people.get_score_and_enrichment()
    # TODO: Handle 'response' of type ScribeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetScoreAndEnrichmentErrorBody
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

**OnSuccess**: <code>[ScribeResponse](sense6/models/scribe_response.py)</code>

**OnError**: <code>[ApiError](sense6/core/exceptions.py)&#91;[GetScoreAndEnrichmentErrorBody](sense6/errors/get_score_and_enrichment_error.py)&#93;</code>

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
<summary><code>def get_search_dictionary(*, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.people.get_search_dictionary()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.people.get_search_dictionary()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Dictionary returned.

**OnError**: <code>[ApiError](sense6/core/exceptions.py)&#91;[RawError](sense6/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def score_v2(*, request_options: RequestOptionsOrDict | None = None) -> ScribeResponse</code></summary>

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
try:
    response = client.people.score_v2()
    # TODO: Handle 'response' of type ScribeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ScoreV2ErrorBody
```

**Async**

```python
try:
    response = await async_client.people.score_v2()
    # TODO: Handle 'response' of type ScribeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ScoreV2ErrorBody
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

**OnSuccess**: <code>[ScribeResponse](sense6/models/scribe_response.py)</code>

**OnError**: <code>[ApiError](sense6/core/exceptions.py)&#91;[ScoreV2ErrorBody](sense6/errors/score_v2_error.py)&#93;</code>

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
<summary><code>def search_people(body: PeopleSearchRequest | PeopleSearchRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> PeopleSearchResponse</code></summary>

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
try:
    response = client.people.search_people(PeopleSearchRequest(domain="some example string"))
    # TODO: Handle 'response' of type PeopleSearchResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.people.search_people(PeopleSearchRequest(domain="some example string"))
    # TODO: Handle 'response' of type PeopleSearchResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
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

**OnSuccess**: <code>[PeopleSearchResponse](sense6/models/people_search_response.py)</code> -- Search results returned.

**OnError**: <code>[ApiError](sense6/core/exceptions.py)&#91;[RawError](sense6/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

## Scoring

> Source: [Scoring](sense6/apis/scoring.py)

<details>
<summary><code>def score(*, request_options: RequestOptionsOrDict | None = None) -> ScribeResponse</code></summary>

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
try:
    response = client.scoring.score()
    # TODO: Handle 'response' of type ScribeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ScoreErrorBody
```

**Async**

```python
try:
    response = await async_client.scoring.score()
    # TODO: Handle 'response' of type ScribeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ScoreErrorBody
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

**OnSuccess**: <code>[ScribeResponse](sense6/models/scribe_response.py)</code>

**OnError**: <code>[ApiError](sense6/core/exceptions.py)&#91;[ScoreErrorBody](sense6/errors/score_error.py)&#93;</code>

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

