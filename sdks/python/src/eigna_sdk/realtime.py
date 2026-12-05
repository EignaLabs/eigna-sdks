"""Async WebSocket client for Eigna realtime event channels on /v1/ws."""

from __future__ import annotations

import json
from collections.abc import AsyncIterator, Callable
from typing import Any

from eigna_sdk.generated.asyncapi_channels import (
    ASYNCAPI_CHANNEL_SPECS,
    RealtimeChannelsApi,
)

DEFAULT_WS_URL = "wss://api.eigna.ai/v1/ws"


def _safe_json(raw: str) -> Any:
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        return raw


def build_subscribe_frame(
    channels: list[str] | tuple[str, ...],
    *,
    last_sequence: int | None = None,
) -> str:
    """Build a canonical Eigna session.subscribe WebSocket frame."""
    frame: dict[str, Any] = {
        "type": "session.subscribe",
        "channels": list(channels),
    }
    if last_sequence is not None:
        frame["last_sequence"] = last_sequence
    return json.dumps(frame)


class EignaRealtimeClient:
    """Async WebSocket client for wss://api.eigna.ai/v1/ws."""

    def __init__(
        self,
        url: str = DEFAULT_WS_URL,
        *,
        bearer_token: str | None = None,
        pq_auth_header: str | None = None,
        connect_fn: Callable[..., Any] | None = None,
    ) -> None:
        self.url = url
        self._bearer_token = bearer_token
        self._pq_auth_header = pq_auth_header
        self._connect_fn = connect_fn
        self._ws: Any = None
        self.channels = RealtimeChannelsApi(self)

    def build_headers(self) -> dict[str, str]:
        headers: dict[str, str] = {}
        if self._bearer_token:
            headers["Authorization"] = f"Bearer {self._bearer_token}"
        if self._pq_auth_header:
            headers["X-Eigna-PQ-Auth"] = self._pq_auth_header
        return headers

    async def connect(self) -> None:
        headers = self.build_headers()
        if self._connect_fn is not None:
            self._ws = await self._connect_fn(self.url, additional_headers=headers)
            return
        import websockets  # type: ignore[import-not-found]

        self._ws = await websockets.connect(self.url, additional_headers=headers)

    async def subscribe(
        self,
        channels: list[str] | tuple[str, ...],
        *,
        last_sequence: int | None = None,
    ) -> None:
        if self._ws is None:
            raise RuntimeError("Realtime WebSocket is not connected")
        await self._ws.send(
            build_subscribe_frame(channels, last_sequence=last_sequence)
        )

    async def subscribe_channel(
        self,
        channel: str,
        *,
        last_sequence: int | None = None,
    ) -> None:
        if channel not in ASYNCAPI_CHANNEL_SPECS:
            raise ValueError(f"Unknown AsyncAPI channel: {channel}")
        await self.subscribe([channel], last_sequence=last_sequence)

    async def receive(self) -> Any:
        if self._ws is None:
            raise RuntimeError("Realtime WebSocket is not connected")
        raw = await self._ws.recv()
        return _safe_json(raw) if isinstance(raw, str) else raw

    async def listen(self) -> AsyncIterator[Any]:
        if self._ws is None:
            raise RuntimeError("Realtime WebSocket is not connected")
        async for raw in self._ws:
            yield _safe_json(raw) if isinstance(raw, str) else raw

    async def close(self) -> None:
        if self._ws is not None:
            await self._ws.close()
            self._ws = None
