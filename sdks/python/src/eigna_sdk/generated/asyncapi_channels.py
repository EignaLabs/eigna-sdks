"""Auto-generated AsyncAPI channel bindings from contracts/eigna-realtime.asyncapi.json.

Do not edit by hand. Regenerate with `python3 scripts/generate-python-contracts.py`.
"""

from __future__ import annotations

from typing import Any

ASYNCAPI_CHANNELS: tuple[str, ...] = (
    "organization.events",
    "organization.events.device_relay_ready",
    "organization.events.gpu_machine_refused",
    "organization.events.gpu_machine_start",
    "organization.events.gpu_machine_stop",
    "organization.events.gpu_machine_switch",
    "organization.events.inference_progress",
    "organization.events.model_load",
    "organization.events.queue",
    "organization.events.token",
    "organization.events.training_run",
    "session.control.error",
    "session.control.heartbeat",
    "session.control.subscribe",
    "session.control.subscribe_ack",
)

ASYNCAPI_CHANNEL_SPECS: dict[str, dict[str, Any]] = {
    "organization.events": {"address": "/v1/ws", "direction": "subscribe", "event_type": "event.envelope", "proto_message": "eigna.v1.EventEnvelope", "messages": ['EventEnvelope']},
    "organization.events.device_relay_ready": {"address": "/v1/ws", "direction": "subscribe", "event_type": "device.relay.ready", "proto_message": "eigna.v1.DeviceRelayReadyEvent", "messages": ['DeviceRelayReadyEvent']},
    "organization.events.gpu_machine_refused": {"address": "/v1/ws", "direction": "subscribe", "event_type": "gpu.machine.refused", "proto_message": "eigna.v1.GpuMachineRefusedEvent", "messages": ['GpuMachineRefusedEvent']},
    "organization.events.gpu_machine_start": {"address": "/v1/ws", "direction": "subscribe", "event_type": "gpu.machine.start", "proto_message": "eigna.v1.GpuMachineStartEvent", "messages": ['GpuMachineStartEvent']},
    "organization.events.gpu_machine_stop": {"address": "/v1/ws", "direction": "subscribe", "event_type": "gpu.machine.stop", "proto_message": "eigna.v1.GpuMachineStopEvent", "messages": ['GpuMachineStopEvent']},
    "organization.events.gpu_machine_switch": {"address": "/v1/ws", "direction": "subscribe", "event_type": "gpu.machine.switch", "proto_message": "eigna.v1.GpuMachineSwitchEvent", "messages": ['GpuMachineSwitchEvent']},
    "organization.events.inference_progress": {"address": "/v1/ws", "direction": "subscribe", "event_type": "inference.progress", "proto_message": "eigna.v1.InferenceProgressEvent", "messages": ['InferenceProgressEvent']},
    "organization.events.model_load": {"address": "/v1/ws", "direction": "subscribe", "event_type": "model.load", "proto_message": "eigna.v1.ModelLoadEvent", "messages": ['ModelLoadEvent']},
    "organization.events.queue": {"address": "/v1/ws", "direction": "subscribe", "event_type": "queue", "proto_message": "eigna.v1.QueueEvent", "messages": ['QueueEvent']},
    "organization.events.token": {"address": "/v1/ws", "direction": "subscribe", "event_type": "token", "proto_message": "eigna.v1.TokenEvent", "messages": ['TokenEvent']},
    "organization.events.training_run": {"address": "/v1/ws", "direction": "subscribe", "event_type": "training.run", "proto_message": "eigna.v1.TrainingRunEvent", "messages": ['TrainingRunEvent']},
    "session.control.error": {"address": "/v1/ws", "direction": "subscribe", "event_type": "session.error", "proto_message": "eigna.v1.RealtimeError", "messages": ['RealtimeError']},
    "session.control.heartbeat": {"address": "/v1/ws", "direction": "subscribe", "event_type": "session.heartbeat", "proto_message": "eigna.v1.RealtimeHeartbeat", "messages": ['RealtimeHeartbeat']},
    "session.control.subscribe": {"address": "/v1/ws", "direction": "publish", "event_type": "session.subscribe", "proto_message": "eigna.v1.RealtimeSubscribeRequest", "messages": ['RealtimeSubscribeRequest']},
    "session.control.subscribe_ack": {"address": "/v1/ws", "direction": "subscribe", "event_type": "session.subscribed", "proto_message": "eigna.v1.RealtimeSubscribeAck", "messages": ['RealtimeSubscribeAck']},
}


class RealtimeChannelsApi:
    """Auto-generated subscribe helpers for every AsyncAPI channel."""

    def __init__(self, realtime: Any) -> None:
        self._realtime = realtime

    async def subscribe_organization_events(
        self,
        *,
        last_sequence: int | None = None,
    ) -> None:
        await self._realtime.subscribe_channel("organization.events", last_sequence=last_sequence)

    async def subscribe_organization_events_device_relay_ready(
        self,
        *,
        last_sequence: int | None = None,
    ) -> None:
        await self._realtime.subscribe_channel("organization.events.device_relay_ready", last_sequence=last_sequence)

    async def subscribe_organization_events_gpu_machine_refused(
        self,
        *,
        last_sequence: int | None = None,
    ) -> None:
        await self._realtime.subscribe_channel("organization.events.gpu_machine_refused", last_sequence=last_sequence)

    async def subscribe_organization_events_gpu_machine_start(
        self,
        *,
        last_sequence: int | None = None,
    ) -> None:
        await self._realtime.subscribe_channel("organization.events.gpu_machine_start", last_sequence=last_sequence)

    async def subscribe_organization_events_gpu_machine_stop(
        self,
        *,
        last_sequence: int | None = None,
    ) -> None:
        await self._realtime.subscribe_channel("organization.events.gpu_machine_stop", last_sequence=last_sequence)

    async def subscribe_organization_events_gpu_machine_switch(
        self,
        *,
        last_sequence: int | None = None,
    ) -> None:
        await self._realtime.subscribe_channel("organization.events.gpu_machine_switch", last_sequence=last_sequence)

    async def subscribe_organization_events_inference_progress(
        self,
        *,
        last_sequence: int | None = None,
    ) -> None:
        await self._realtime.subscribe_channel("organization.events.inference_progress", last_sequence=last_sequence)

    async def subscribe_organization_events_model_load(
        self,
        *,
        last_sequence: int | None = None,
    ) -> None:
        await self._realtime.subscribe_channel("organization.events.model_load", last_sequence=last_sequence)

    async def subscribe_organization_events_queue(
        self,
        *,
        last_sequence: int | None = None,
    ) -> None:
        await self._realtime.subscribe_channel("organization.events.queue", last_sequence=last_sequence)

    async def subscribe_organization_events_token(
        self,
        *,
        last_sequence: int | None = None,
    ) -> None:
        await self._realtime.subscribe_channel("organization.events.token", last_sequence=last_sequence)

    async def subscribe_organization_events_training_run(
        self,
        *,
        last_sequence: int | None = None,
    ) -> None:
        await self._realtime.subscribe_channel("organization.events.training_run", last_sequence=last_sequence)

    async def subscribe_session_control_error(
        self,
        *,
        last_sequence: int | None = None,
    ) -> None:
        await self._realtime.subscribe_channel("session.control.error", last_sequence=last_sequence)

    async def subscribe_session_control_heartbeat(
        self,
        *,
        last_sequence: int | None = None,
    ) -> None:
        await self._realtime.subscribe_channel("session.control.heartbeat", last_sequence=last_sequence)

    async def subscribe_session_control_subscribe(
        self,
        *,
        last_sequence: int | None = None,
    ) -> None:
        await self._realtime.subscribe_channel("session.control.subscribe", last_sequence=last_sequence)

    async def subscribe_session_control_subscribe_ack(
        self,
        *,
        last_sequence: int | None = None,
    ) -> None:
        await self._realtime.subscribe_channel("session.control.subscribe_ack", last_sequence=last_sequence)
