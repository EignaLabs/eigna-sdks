"""Synchronous and asynchronous HTTP clients for the Eigna REST API."""

from __future__ import annotations

import asyncio
import inspect
import json
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
from collections.abc import Awaitable, Callable
from dataclasses import dataclass
from typing import Any

from eigna_sdk.generated.rest_operations import (
    AsyncOperationsApi,
    SyncOperationsApi,
)
from eigna_sdk.realtime import DEFAULT_WS_URL, EignaRealtimeClient

DEFAULT_BASE_URL = "https://api.eigna.ai"

_MUTATING_METHODS = frozenset({"POST", "PUT", "PATCH", "DELETE"})
_RETRYABLE_STATUSES = frozenset({408, 429, 500, 502, 503, 504})


@dataclass(frozen=True)
class HttpResponse:
    status_code: int
    text: str
    reason: str = ""

    @property
    def is_success(self) -> bool:
        return 200 <= self.status_code < 300


SyncTransport = Callable[
    [str, str, dict[str, str], bytes | None],
    HttpResponse,
]
AsyncTransport = Callable[
    [str, str, dict[str, str], bytes | None],
    Awaitable[HttpResponse] | HttpResponse,
]


class EignaApiError(Exception):
    """Structured error returned by the Eigna HTTP API."""

    def __init__(
        self, status: int, code: str, message: str, details: Any = None
    ) -> None:
        super().__init__(f"[{status}] {code}: {message}")
        self.status = status
        self.code = code
        self.message = message
        self.details = details


def _safe_json(raw: str) -> Any:
    if not raw:
        return None
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        return raw


def _build_headers(
    token: str | None,
    pq_auth_header: str | None,
    upper_method: str,
    headers: dict[str, str] | None,
    idempotency_key: str | None,
    has_body: bool,
) -> dict[str, str]:
    req_headers: dict[str, str] = {"Accept": "application/json"}
    if headers:
        req_headers.update(headers)
    if token:
        req_headers["Authorization"] = f"Bearer {token}"
    if pq_auth_header:
        req_headers["X-Eigna-PQ-Auth"] = pq_auth_header
    if has_body and "Content-Type" not in req_headers:
        req_headers["Content-Type"] = "application/json"
    if upper_method in _MUTATING_METHODS:
        req_headers["Idempotency-Key"] = idempotency_key or str(uuid.uuid4())
    return req_headers


def _build_url(base_url: str, path: str, params: dict[str, Any] | None) -> str:
    normalized = path if path.startswith("/") else f"/{path}"
    url = f"{base_url}{normalized}"
    clean_params = {k: v for k, v in (params or {}).items() if v is not None}
    if clean_params:
        query = urllib.parse.urlencode(clean_params)
        sep = "&" if "?" in url else "?"
        url = f"{url}{sep}{query}"
    return url


def _extract_api_error(response: HttpResponse, payload: Any) -> EignaApiError:
    err_code = f"http_{response.status_code}"
    err_msg = response.reason or f"HTTP {response.status_code}"
    if isinstance(payload, dict):
        nested = payload.get("error") if isinstance(payload.get("error"), dict) else {}
        if "code" in payload:
            err_code = str(payload["code"])
        elif "code" in nested:
            err_code = str(nested["code"])
        if "message" in payload:
            err_msg = str(payload["message"])
        elif "message" in nested:
            err_msg = str(nested["message"])
    return EignaApiError(response.status_code, err_code, err_msg, payload)


def _stdlib_transport(timeout: float) -> SyncTransport:
    def _send(
        method: str, url: str, headers: dict[str, str], body: bytes | None
    ) -> HttpResponse:
        req = urllib.request.Request(url, data=body, headers=headers, method=method)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                raw = resp.read().decode("utf-8", errors="replace")
                return HttpResponse(
                    status_code=resp.status,
                    text=raw,
                    reason=getattr(resp, "reason", ""),
                )
        except urllib.error.HTTPError as err:
            raw = err.read().decode("utf-8", errors="replace") if err.fp else ""
            return HttpResponse(
                status_code=err.code,
                text=raw,
                reason=str(err.reason or ""),
            )

    return _send


class EignaClient:
    """Synchronous stdlib HTTP client for the Eigna REST API."""

    def __init__(
        self,
        *,
        base_url: str = DEFAULT_BASE_URL,
        ws_url: str = DEFAULT_WS_URL,
        api_key: str | None = None,
        bearer_token: str | None = None,
        pq_auth_header: str | None = None,
        max_retries: int = 3,
        retry_base_delay: float = 0.25,
        timeout: float = 15.0,
        transport: SyncTransport | None = None,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.ws_url = ws_url
        self._token = bearer_token or api_key
        self._pq_auth_header = pq_auth_header
        self._max_retries = max_retries
        self._retry_base_delay = retry_base_delay
        self._transport = transport or _stdlib_transport(timeout)
        self.operations = SyncOperationsApi(self)

    def __enter__(self) -> EignaClient:
        return self

    def __exit__(self, *args: Any) -> None:
        return None

    def call_operation(
        self,
        operation_id: str,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.operations.call(
            operation_id,
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def request(
        self,
        method: str,
        path: str,
        *,
        json_body: Any = None,
        params: dict[str, Any] | None = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        upper_method = method.upper()
        body_bytes = (
            json.dumps(json_body).encode("utf-8") if json_body is not None else None
        )
        req_headers = _build_headers(
            self._token,
            self._pq_auth_header,
            upper_method,
            headers,
            idempotency_key,
            has_body=body_bytes is not None,
        )
        url = _build_url(self.base_url, path, params)

        last_exc: Exception | None = None
        for attempt in range(self._max_retries + 1):
            try:
                response = self._transport(upper_method, url, dict(req_headers), body_bytes)
                payload = _safe_json(response.text)
                if response.is_success:
                    return payload

                api_err = _extract_api_error(response, payload)
                if (
                    response.status_code not in _RETRYABLE_STATUSES
                    or attempt == self._max_retries
                ):
                    raise api_err
                last_exc = api_err
            except EignaApiError:
                raise
            except OSError as exc:
                if attempt == self._max_retries:
                    raise
                last_exc = exc

            time.sleep(self._retry_base_delay * (2**attempt))

        assert last_exc is not None
        raise last_exc

    def realtime(
        self, *, connect_fn: Callable[..., Any] | None = None
    ) -> EignaRealtimeClient:
        return EignaRealtimeClient(
            url=self.ws_url,
            bearer_token=self._token,
            pq_auth_header=self._pq_auth_header,
            connect_fn=connect_fn,
        )


class AsyncEignaClient:
    """Asynchronous HTTP client for the Eigna REST API."""

    def __init__(
        self,
        *,
        base_url: str = DEFAULT_BASE_URL,
        ws_url: str = DEFAULT_WS_URL,
        api_key: str | None = None,
        bearer_token: str | None = None,
        pq_auth_header: str | None = None,
        max_retries: int = 3,
        retry_base_delay: float = 0.25,
        timeout: float = 15.0,
        transport: AsyncTransport | None = None,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.ws_url = ws_url
        self._token = bearer_token or api_key
        self._pq_auth_header = pq_auth_header
        self._max_retries = max_retries
        self._retry_base_delay = retry_base_delay
        self._transport = transport
        self._sync_fallback = _stdlib_transport(timeout)
        self.operations = AsyncOperationsApi(self)

    async def __aenter__(self) -> AsyncEignaClient:
        return self

    async def __aexit__(self, *args: Any) -> None:
        return None

    async def call_operation(
        self,
        operation_id: str,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.operations.call(
            operation_id,
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def request(
        self,
        method: str,
        path: str,
        *,
        json_body: Any = None,
        params: dict[str, Any] | None = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        upper_method = method.upper()
        body_bytes = (
            json.dumps(json_body).encode("utf-8") if json_body is not None else None
        )
        req_headers = _build_headers(
            self._token,
            self._pq_auth_header,
            upper_method,
            headers,
            idempotency_key,
            has_body=body_bytes is not None,
        )
        url = _build_url(self.base_url, path, params)

        last_exc: Exception | None = None
        for attempt in range(self._max_retries + 1):
            try:
                if self._transport is not None:
                    result = self._transport(
                        upper_method, url, dict(req_headers), body_bytes
                    )
                    response = (
                        await result if inspect.isawaitable(result) else result
                    )
                else:
                    response = await asyncio.to_thread(
                        self._sync_fallback,
                        upper_method,
                        url,
                        dict(req_headers),
                        body_bytes,
                    )

                payload = _safe_json(response.text)
                if response.is_success:
                    return payload

                api_err = _extract_api_error(response, payload)
                if (
                    response.status_code not in _RETRYABLE_STATUSES
                    or attempt == self._max_retries
                ):
                    raise api_err
                last_exc = api_err
            except EignaApiError:
                raise
            except OSError as exc:
                if attempt == self._max_retries:
                    raise
                last_exc = exc

            await asyncio.sleep(self._retry_base_delay * (2**attempt))

        assert last_exc is not None
        raise last_exc

    def realtime(
        self, *, connect_fn: Callable[..., Any] | None = None
    ) -> EignaRealtimeClient:
        return EignaRealtimeClient(
            url=self.ws_url,
            bearer_token=self._token,
            pq_auth_header=self._pq_auth_header,
            connect_fn=connect_fn,
        )
