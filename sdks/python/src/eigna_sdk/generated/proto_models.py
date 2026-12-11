"""Auto-generated stdlib dataclasses and IntEnums from contracts/proto/eigna/v1/*.proto.

Do not edit by hand. Regenerate with `python3 scripts/generate-python-contracts.py`.
"""

from __future__ import annotations

from dataclasses import dataclass, field, fields
from enum import IntEnum
from typing import Any


def _proto_to_dict(instance: Any, wire_map: dict[str, str]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for f in fields(instance):
        val = getattr(instance, f.name)
        if val is None:
            continue
        key = wire_map.get(f.name, f.name)
        if isinstance(val, IntEnum):
            out[key] = int(val)
        elif hasattr(val, 'to_dict'):
            out[key] = val.to_dict()
        elif isinstance(val, list):
            out[key] = [
                item.to_dict() if hasattr(item, 'to_dict') else (int(item) if isinstance(item, IntEnum) else item)
                for item in val
            ]
        else:
            out[key] = val
    return out

class BillingTier(IntEnum):
    BILLING_TIER_UNSPECIFIED = 0
    BILLING_TIER_FREE = 1
    BILLING_TIER_PAID_CREDITS = 2
    BILLING_TIER_PAID_SUBSCRIPTION = 3

class CloudVmPowerState(IntEnum):
    CLOUD_VM_POWER_STATE_UNSPECIFIED = 0
    CLOUD_VM_POWER_STATE_PROVISIONING = 1
    CLOUD_VM_POWER_STATE_AWAKE = 2
    CLOUD_VM_POWER_STATE_SLEEPING = 3
    CLOUD_VM_POWER_STATE_STOPPED = 4
    CLOUD_VM_POWER_STATE_ERROR = 5

class AutoLearningCycleStatus(IntEnum):
    AUTO_LEARNING_CYCLE_STATUS_UNSPECIFIED = 0
    AUTO_LEARNING_CYCLE_STATUS_PENDING = 1
    AUTO_LEARNING_CYCLE_STATUS_PROMOTED = 2
    AUTO_LEARNING_CYCLE_STATUS_HELD = 3

class SharingDisposition(IntEnum):
    SHARING_DISPOSITION_UNSPECIFIED = 0
    SHARING_DISPOSITION_SHAREABLE = 1
    SHARING_DISPOSITION_NOT_SHAREABLE = 2

class ComputeTenancy(IntEnum):
    COMPUTE_TENANCY_UNSPECIFIED = 0
    COMPUTE_TENANCY_DEDICATED_EXCLUSIVE = 1
    COMPUTE_TENANCY_SERVERLESS_OPT_IN = 2

class HandoverState(IntEnum):
    HANDOVER_STATE_UNSPECIFIED = 0
    HANDOVER_STATE_CREDIT_DEMO = 1
    HANDOVER_STATE_HANDED_OVER = 2
    HANDOVER_STATE_CLIENT_OWNED = 3
    HANDOVER_STATE_SERVERLESS_SHARED = 4

class DeviceKind(IntEnum):
    DEVICE_KIND_UNSPECIFIED = 0
    DEVICE_KIND_MAC = 1
    DEVICE_KIND_LINUX = 2
    DEVICE_KIND_WINDOWS = 3
    DEVICE_KIND_IOS = 4
    DEVICE_KIND_ANDROID = 5
    DEVICE_KIND_CLOUD_VM = 6

class DeviceTransport(IntEnum):
    DEVICE_TRANSPORT_UNSPECIFIED = 0
    DEVICE_TRANSPORT_TAILSCALE_DIRECT = 1
    DEVICE_TRANSPORT_LAN_DIRECT = 2
    DEVICE_TRANSPORT_IROH_P2P = 3
    DEVICE_TRANSPORT_PQ_RELAY = 4

class FeedbackRating(IntEnum):
    FEEDBACK_RATING_UNSPECIFIED = 0
    FEEDBACK_RATING_LIKE = 1
    FEEDBACK_RATING_DISLIKE = 2

class PluginTab(IntEnum):
    PLUGIN_TAB_UNSPECIFIED = 0
    PLUGIN_TAB_EXTERNAL = 1
    PLUGIN_TAB_COMPANY = 2
    PLUGIN_TAB_MINE = 3

class PluginOauthProvider(IntEnum):
    PLUGIN_OAUTH_PROVIDER_UNSPECIFIED = 0
    PLUGIN_OAUTH_PROVIDER_GMAIL = 1
    PLUGIN_OAUTH_PROVIDER_GITHUB = 2
    PLUGIN_OAUTH_PROVIDER_SLACK = 3
    PLUGIN_OAUTH_PROVIDER_LINEAR = 4
    PLUGIN_OAUTH_PROVIDER_STRIPE = 5
    PLUGIN_OAUTH_PROVIDER_GOOGLE_CALENDAR = 6
    PLUGIN_OAUTH_PROVIDER_GOOGLE_DRIVE = 7
    PLUGIN_OAUTH_PROVIDER_GOOGLE_SHEETS = 8
    PLUGIN_OAUTH_PROVIDER_GOOGLE_WORKSPACE = 9

class InferenceProgressStatus(IntEnum):
    INFERENCE_PROGRESS_STATUS_UNSPECIFIED = 0
    INFERENCE_PROGRESS_STATUS_QUEUED = 1
    INFERENCE_PROGRESS_STATUS_RUNNING = 2
    INFERENCE_PROGRESS_STATUS_COMPLETED = 3
    INFERENCE_PROGRESS_STATUS_FAILED = 4

class ModelLoadStatus(IntEnum):
    MODEL_LOAD_STATUS_UNSPECIFIED = 0
    MODEL_LOAD_STATUS_LOADING = 1
    MODEL_LOAD_STATUS_READY = 2
    MODEL_LOAD_STATUS_FAILED = 3

class TrainingRunStatus(IntEnum):
    TRAINING_RUN_STATUS_UNSPECIFIED = 0
    TRAINING_RUN_STATUS_QUEUED = 1
    TRAINING_RUN_STATUS_RUNNING = 2
    TRAINING_RUN_STATUS_COMPLETED = 3
    TRAINING_RUN_STATUS_FAILED = 4

class GpuMachineStartStatus(IntEnum):
    GPU_MACHINE_START_STATUS_UNSPECIFIED = 0
    GPU_MACHINE_START_STATUS_REQUESTED = 1
    GPU_MACHINE_START_STATUS_STARTING = 2
    GPU_MACHINE_START_STATUS_READY = 3
    GPU_MACHINE_START_STATUS_FAILED = 4

class GpuMachineStopStatus(IntEnum):
    GPU_MACHINE_STOP_STATUS_UNSPECIFIED = 0
    GPU_MACHINE_STOP_STATUS_REQUESTED = 1
    GPU_MACHINE_STOP_STATUS_STOPPING = 2
    GPU_MACHINE_STOP_STATUS_STOPPED = 3
    GPU_MACHINE_STOP_STATUS_FAILED = 4

class GpuMachineSwitchStatus(IntEnum):
    GPU_MACHINE_SWITCH_STATUS_UNSPECIFIED = 0
    GPU_MACHINE_SWITCH_STATUS_REQUESTED = 1
    GPU_MACHINE_SWITCH_STATUS_SWITCHING = 2
    GPU_MACHINE_SWITCH_STATUS_READY = 3
    GPU_MACHINE_SWITCH_STATUS_FAILED = 4

class GpuMachineRefusedStatus(IntEnum):
    GPU_MACHINE_REFUSED_STATUS_UNSPECIFIED = 0
    GPU_MACHINE_REFUSED_STATUS_REFUSED = 1

@dataclass
class HttpRule:
    method: str = ""
    path: str = ""
    operation_id: str = ""
    summary: str = ""
    description: str = ""
    tag: str = ""
    auth: str = ""
    content_type: str = ""
    streaming: bool = False
    success_status: int = 0

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> HttpRule:
        kwargs: dict[str, Any] = {}
        if 'method' in data:
            kwargs['method'] = data['method']
        if 'path' in data:
            kwargs['path'] = data['path']
        if 'operation_id' in data:
            kwargs['operation_id'] = data['operation_id']
        if 'summary' in data:
            kwargs['summary'] = data['summary']
        if 'description' in data:
            kwargs['description'] = data['description']
        if 'tag' in data:
            kwargs['tag'] = data['tag']
        if 'auth' in data:
            kwargs['auth'] = data['auth']
        if 'content_type' in data:
            kwargs['content_type'] = data['content_type']
        if 'streaming' in data:
            kwargs['streaming'] = data['streaming']
        if 'success_status' in data:
            kwargs['success_status'] = data['success_status']
        return cls(**kwargs)

@dataclass
class WsChannelRule:
    channel: str = ""
    direction: str = ""
    summary: str = ""
    event_type: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> WsChannelRule:
        kwargs: dict[str, Any] = {}
        if 'channel' in data:
            kwargs['channel'] = data['channel']
        if 'direction' in data:
            kwargs['direction'] = data['direction']
        if 'summary' in data:
            kwargs['summary'] = data['summary']
        if 'event_type' in data:
            kwargs['event_type'] = data['event_type']
        return cls(**kwargs)

@dataclass
class CreateTranscriptionRequest:
    file: bytes = b""
    filename: str | None = None
    model: str | None = None
    language: str | None = None
    audio_base64: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CreateTranscriptionRequest:
        kwargs: dict[str, Any] = {}
        if 'file' in data:
            kwargs['file'] = data['file']
        if 'filename' in data:
            kwargs['filename'] = data['filename']
        if 'model' in data:
            kwargs['model'] = data['model']
        if 'language' in data:
            kwargs['language'] = data['language']
        if 'audio_base64' in data:
            kwargs['audio_base64'] = data['audio_base64']
        return cls(**kwargs)

@dataclass
class CreateTranscriptionResponse:
    text: str = ""
    duration_seconds: float = 0.0
    model: str = ""
    seconds_billed: int = 0
    tier: BillingTier = BillingTier(0)
    usage_month: str = ""
    remaining_free_seconds: int | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CreateTranscriptionResponse:
        kwargs: dict[str, Any] = {}
        if 'text' in data:
            kwargs['text'] = data['text']
        if 'duration_seconds' in data:
            kwargs['duration_seconds'] = data['duration_seconds']
        if 'model' in data:
            kwargs['model'] = data['model']
        if 'seconds_billed' in data:
            kwargs['seconds_billed'] = data['seconds_billed']
        if 'tier' in data:
            kwargs['tier'] = data['tier']
        if 'usage_month' in data:
            kwargs['usage_month'] = data['usage_month']
        if 'remaining_free_seconds' in data:
            kwargs['remaining_free_seconds'] = data['remaining_free_seconds']
        return cls(**kwargs)

@dataclass
class GeneratedImage:
    b64_json: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GeneratedImage:
        kwargs: dict[str, Any] = {}
        if 'b64_json' in data:
            kwargs['b64_json'] = data['b64_json']
        return cls(**kwargs)

@dataclass
class CreateImageGenerationRequest:
    model: str | None = None
    prompt: str = ""
    size: str | None = None
    n: int | None = None
    response_format: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CreateImageGenerationRequest:
        kwargs: dict[str, Any] = {}
        if 'model' in data:
            kwargs['model'] = data['model']
        if 'prompt' in data:
            kwargs['prompt'] = data['prompt']
        if 'size' in data:
            kwargs['size'] = data['size']
        if 'n' in data:
            kwargs['n'] = data['n']
        if 'response_format' in data:
            kwargs['response_format'] = data['response_format']
        return cls(**kwargs)

@dataclass
class CreateImageGenerationResponse:
    created: int = 0
    data: list[GeneratedImage] = field(default_factory=list)

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CreateImageGenerationResponse:
        kwargs: dict[str, Any] = {}
        if 'created' in data:
            kwargs['created'] = data['created']
        if 'data' in data:
            kwargs['data'] = data['data']
        return cls(**kwargs)

@dataclass
class CreateVideoGenerationRequest:
    model: str | None = None
    prompt: str | None = None
    size: str | None = None
    seconds: int | None = None
    response_format: str | None = None
    reference_image_b64: str | None = None
    reference_video_b64: str | None = None
    mode: str | None = None
    consent_confirmed: bool | None = None
    keep_audio: bool | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CreateVideoGenerationRequest:
        kwargs: dict[str, Any] = {}
        if 'model' in data:
            kwargs['model'] = data['model']
        if 'prompt' in data:
            kwargs['prompt'] = data['prompt']
        if 'size' in data:
            kwargs['size'] = data['size']
        if 'seconds' in data:
            kwargs['seconds'] = data['seconds']
        if 'response_format' in data:
            kwargs['response_format'] = data['response_format']
        if 'reference_image_b64' in data:
            kwargs['reference_image_b64'] = data['reference_image_b64']
        if 'reference_video_b64' in data:
            kwargs['reference_video_b64'] = data['reference_video_b64']
        if 'mode' in data:
            kwargs['mode'] = data['mode']
        if 'consent_confirmed' in data:
            kwargs['consent_confirmed'] = data['consent_confirmed']
        if 'keep_audio' in data:
            kwargs['keep_audio'] = data['keep_audio']
        return cls(**kwargs)

@dataclass
class CreateVideoGenerationResponse:
    id: str = ""
    object: str = ""
    status: str = ""
    seconds: int = 0
    size: str = ""
    b64_json: str | None = None
    progress: int | None = None
    model: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CreateVideoGenerationResponse:
        kwargs: dict[str, Any] = {}
        if 'id' in data:
            kwargs['id'] = data['id']
        if 'object' in data:
            kwargs['object'] = data['object']
        if 'status' in data:
            kwargs['status'] = data['status']
        if 'seconds' in data:
            kwargs['seconds'] = data['seconds']
        if 'size' in data:
            kwargs['size'] = data['size']
        if 'b64_json' in data:
            kwargs['b64_json'] = data['b64_json']
        if 'progress' in data:
            kwargs['progress'] = data['progress']
        if 'model' in data:
            kwargs['model'] = data['model']
        return cls(**kwargs)

@dataclass
class GetVideoGenerationRequest:
    id: str = ""
    model: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GetVideoGenerationRequest:
        kwargs: dict[str, Any] = {}
        if 'id' in data:
            kwargs['id'] = data['id']
        if 'model' in data:
            kwargs['model'] = data['model']
        return cls(**kwargs)

@dataclass
class GetVideoGenerationResponse:
    id: str = ""
    object: str = ""
    status: str = ""
    progress: int | None = None
    seconds: int | None = None
    size: str | None = None
    model: str | None = None
    b64_json: str | None = None
    error: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GetVideoGenerationResponse:
        kwargs: dict[str, Any] = {}
        if 'id' in data:
            kwargs['id'] = data['id']
        if 'object' in data:
            kwargs['object'] = data['object']
        if 'status' in data:
            kwargs['status'] = data['status']
        if 'progress' in data:
            kwargs['progress'] = data['progress']
        if 'seconds' in data:
            kwargs['seconds'] = data['seconds']
        if 'size' in data:
            kwargs['size'] = data['size']
        if 'model' in data:
            kwargs['model'] = data['model']
        if 'b64_json' in data:
            kwargs['b64_json'] = data['b64_json']
        if 'error' in data:
            kwargs['error'] = data['error']
        return cls(**kwargs)

@dataclass
class GenerateBotAvatarRequest:
    prompt: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GenerateBotAvatarRequest:
        kwargs: dict[str, Any] = {}
        if 'prompt' in data:
            kwargs['prompt'] = data['prompt']
        return cls(**kwargs)

@dataclass
class GenerateBotAvatarResponse:
    image_b64: str = ""
    mime_type: str = ""
    model: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GenerateBotAvatarResponse:
        kwargs: dict[str, Any] = {}
        if 'image_b64' in data:
            kwargs['image_b64'] = data['image_b64']
        if 'mime_type' in data:
            kwargs['mime_type'] = data['mime_type']
        if 'model' in data:
            kwargs['model'] = data['model']
        return cls(**kwargs)

@dataclass
class BotVoiceSummary:
    id: str = ""
    name: str = ""
    origin: str = ""
    language: str = ""
    description: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> BotVoiceSummary:
        kwargs: dict[str, Any] = {}
        if 'id' in data:
            kwargs['id'] = data['id']
        if 'name' in data:
            kwargs['name'] = data['name']
        if 'origin' in data:
            kwargs['origin'] = data['origin']
        if 'language' in data:
            kwargs['language'] = data['language']
        if 'description' in data:
            kwargs['description'] = data['description']
        return cls(**kwargs)

@dataclass
class ListBotVoicesRequest:
    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ListBotVoicesRequest:
        kwargs: dict[str, Any] = {}
        return cls(**kwargs)

@dataclass
class ListBotVoicesResponse:
    object: str = ""
    model: str = ""
    voice_engine: str = ""
    voices: list[BotVoiceSummary] = field(default_factory=list)

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ListBotVoicesResponse:
        kwargs: dict[str, Any] = {}
        if 'object' in data:
            kwargs['object'] = data['object']
        if 'model' in data:
            kwargs['model'] = data['model']
        if 'voice_engine' in data:
            kwargs['voice_engine'] = data['voice_engine']
        if 'voices' in data:
            kwargs['voices'] = data['voices']
        return cls(**kwargs)

@dataclass
class CloneBotVoiceRequest:
    name: str = ""
    audio_b64: str = ""
    ref_text: str | None = None
    language: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CloneBotVoiceRequest:
        kwargs: dict[str, Any] = {}
        if 'name' in data:
            kwargs['name'] = data['name']
        if 'audio_b64' in data:
            kwargs['audio_b64'] = data['audio_b64']
        if 'ref_text' in data:
            kwargs['ref_text'] = data['ref_text']
        if 'language' in data:
            kwargs['language'] = data['language']
        return cls(**kwargs)

@dataclass
class CloneBotVoiceResponse:
    id: str = ""
    name: str = ""
    origin: str = ""
    language: str = ""
    voice_engine: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CloneBotVoiceResponse:
        kwargs: dict[str, Any] = {}
        if 'id' in data:
            kwargs['id'] = data['id']
        if 'name' in data:
            kwargs['name'] = data['name']
        if 'origin' in data:
            kwargs['origin'] = data['origin']
        if 'language' in data:
            kwargs['language'] = data['language']
        if 'voice_engine' in data:
            kwargs['voice_engine'] = data['voice_engine']
        return cls(**kwargs)

@dataclass
class SynthesizeBotSpeechRequest:
    text: str = ""
    voice_id: str | None = None
    language: str | None = None
    speed: float | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> SynthesizeBotSpeechRequest:
        kwargs: dict[str, Any] = {}
        if 'text' in data:
            kwargs['text'] = data['text']
        if 'voice_id' in data:
            kwargs['voice_id'] = data['voice_id']
        if 'language' in data:
            kwargs['language'] = data['language']
        if 'speed' in data:
            kwargs['speed'] = data['speed']
        return cls(**kwargs)

@dataclass
class SynthesizeBotSpeechResponse:
    audio_b64: str = ""
    mime_type: str = ""
    voice_id: str = ""
    voice_engine: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> SynthesizeBotSpeechResponse:
        kwargs: dict[str, Any] = {}
        if 'audio_b64' in data:
            kwargs['audio_b64'] = data['audio_b64']
        if 'mime_type' in data:
            kwargs['mime_type'] = data['mime_type']
        if 'voice_id' in data:
            kwargs['voice_id'] = data['voice_id']
        if 'voice_engine' in data:
            kwargs['voice_engine'] = data['voice_engine']
        return cls(**kwargs)

@dataclass
class DuplexVoiceMessage:
    role: str = ""
    content: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> DuplexVoiceMessage:
        kwargs: dict[str, Any] = {}
        if 'role' in data:
            kwargs['role'] = data['role']
        if 'content' in data:
            kwargs['content'] = data['content']
        return cls(**kwargs)

@dataclass
class RunBotDuplexVoiceRequest:
    bot_name: str | None = None
    instructions: str | None = None
    voice_id: str | None = None
    language: str | None = None
    messages: list[DuplexVoiceMessage] = field(default_factory=list)

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RunBotDuplexVoiceRequest:
        kwargs: dict[str, Any] = {}
        if 'bot_name' in data:
            kwargs['bot_name'] = data['bot_name']
        if 'instructions' in data:
            kwargs['instructions'] = data['instructions']
        if 'voice_id' in data:
            kwargs['voice_id'] = data['voice_id']
        if 'language' in data:
            kwargs['language'] = data['language']
        if 'messages' in data:
            kwargs['messages'] = data['messages']
        return cls(**kwargs)

@dataclass
class RunBotDuplexVoiceResponse:
    text: str = ""
    audio_b64: str = ""
    mime_type: str = ""
    voice_id: str = ""
    model: str = ""
    voice_engine: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RunBotDuplexVoiceResponse:
        kwargs: dict[str, Any] = {}
        if 'text' in data:
            kwargs['text'] = data['text']
        if 'audio_b64' in data:
            kwargs['audio_b64'] = data['audio_b64']
        if 'mime_type' in data:
            kwargs['mime_type'] = data['mime_type']
        if 'voice_id' in data:
            kwargs['voice_id'] = data['voice_id']
        if 'model' in data:
            kwargs['model'] = data['model']
        if 'voice_engine' in data:
            kwargs['voice_engine'] = data['voice_engine']
        return cls(**kwargs)

@dataclass
class CloudPlanLimits:
    max_cloud_vms: int = 0
    monthly_vm_hours_cap: int = 0
    sustained_concurrency: int = 0
    burst_concurrency: int = 0
    rpm_cap: int = 0
    monthly_training_gpu_hours_cap: int = 0
    price_eur_cents: int | None = None
    excl_vat: bool = False
    allow_included_dedicated_48gb: bool = False

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CloudPlanLimits:
        kwargs: dict[str, Any] = {}
        if 'max_cloud_vms' in data:
            kwargs['max_cloud_vms'] = data['max_cloud_vms']
        if 'monthly_vm_hours_cap' in data:
            kwargs['monthly_vm_hours_cap'] = data['monthly_vm_hours_cap']
        if 'sustained_concurrency' in data:
            kwargs['sustained_concurrency'] = data['sustained_concurrency']
        if 'burst_concurrency' in data:
            kwargs['burst_concurrency'] = data['burst_concurrency']
        if 'rpm_cap' in data:
            kwargs['rpm_cap'] = data['rpm_cap']
        if 'monthly_training_gpu_hours_cap' in data:
            kwargs['monthly_training_gpu_hours_cap'] = data['monthly_training_gpu_hours_cap']
        if 'price_eur_cents' in data:
            kwargs['price_eur_cents'] = data['price_eur_cents']
        if 'excl_vat' in data:
            kwargs['excl_vat'] = data['excl_vat']
        if 'allow_included_dedicated_48gb' in data:
            kwargs['allow_included_dedicated_48gb'] = data['allow_included_dedicated_48gb']
        return cls(**kwargs)

@dataclass
class CloudBillingPlan:
    plan: str = ""
    display_name: str = ""
    price_eur_cents: int | None = None
    excl_vat: bool = False
    custom_pricing: bool = False
    checkout_available: bool = False
    limits: CloudPlanLimits | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CloudBillingPlan:
        kwargs: dict[str, Any] = {}
        if 'plan' in data:
            kwargs['plan'] = data['plan']
        if 'display_name' in data:
            kwargs['display_name'] = data['display_name']
        if 'price_eur_cents' in data:
            kwargs['price_eur_cents'] = data['price_eur_cents']
        if 'excl_vat' in data:
            kwargs['excl_vat'] = data['excl_vat']
        if 'custom_pricing' in data:
            kwargs['custom_pricing'] = data['custom_pricing']
        if 'checkout_available' in data:
            kwargs['checkout_available'] = data['checkout_available']
        if 'limits' in data:
            kwargs['limits'] = data['limits']
        return cls(**kwargs)

@dataclass
class CloudBillingAddon:
    addon: str = ""
    display_name: str = ""
    price_eur_cents: int = 0
    excl_vat: bool = False
    billing_interval: str = ""
    checkout_available: bool = False

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CloudBillingAddon:
        kwargs: dict[str, Any] = {}
        if 'addon' in data:
            kwargs['addon'] = data['addon']
        if 'display_name' in data:
            kwargs['display_name'] = data['display_name']
        if 'price_eur_cents' in data:
            kwargs['price_eur_cents'] = data['price_eur_cents']
        if 'excl_vat' in data:
            kwargs['excl_vat'] = data['excl_vat']
        if 'billing_interval' in data:
            kwargs['billing_interval'] = data['billing_interval']
        if 'checkout_available' in data:
            kwargs['checkout_available'] = data['checkout_available']
        return cls(**kwargs)

@dataclass
class GetCloudBillingCatalogRequest:
    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GetCloudBillingCatalogRequest:
        kwargs: dict[str, Any] = {}
        return cls(**kwargs)

@dataclass
class GetCloudBillingCatalogResponse:
    object: str = ""
    currency: str = ""
    excl_vat: bool = False
    billing_interval: str = ""
    plans: list[CloudBillingPlan] = field(default_factory=list)
    addons: list[CloudBillingAddon] = field(default_factory=list)

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GetCloudBillingCatalogResponse:
        kwargs: dict[str, Any] = {}
        if 'object' in data:
            kwargs['object'] = data['object']
        if 'currency' in data:
            kwargs['currency'] = data['currency']
        if 'excl_vat' in data:
            kwargs['excl_vat'] = data['excl_vat']
        if 'billing_interval' in data:
            kwargs['billing_interval'] = data['billing_interval']
        if 'plans' in data:
            kwargs['plans'] = data['plans']
        if 'addons' in data:
            kwargs['addons'] = data['addons']
        return cls(**kwargs)

@dataclass
class CreateCloudCheckoutRequest:
    plan: str = ""
    email: str | None = None
    company_name: str | None = None
    success_url: str | None = None
    cancel_url: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CreateCloudCheckoutRequest:
        kwargs: dict[str, Any] = {}
        if 'plan' in data:
            kwargs['plan'] = data['plan']
        if 'email' in data:
            kwargs['email'] = data['email']
        if 'company_name' in data:
            kwargs['company_name'] = data['company_name']
        if 'success_url' in data:
            kwargs['success_url'] = data['success_url']
        if 'cancel_url' in data:
            kwargs['cancel_url'] = data['cancel_url']
        return cls(**kwargs)

@dataclass
class CreateCloudCheckoutResponse:
    checkout_url: str = ""
    session_id: str = ""
    plan: str = ""
    amount_eur_cents: int = 0
    currency: str = ""
    excl_vat: bool = False

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CreateCloudCheckoutResponse:
        kwargs: dict[str, Any] = {}
        if 'checkout_url' in data:
            kwargs['checkout_url'] = data['checkout_url']
        if 'session_id' in data:
            kwargs['session_id'] = data['session_id']
        if 'plan' in data:
            kwargs['plan'] = data['plan']
        if 'amount_eur_cents' in data:
            kwargs['amount_eur_cents'] = data['amount_eur_cents']
        if 'currency' in data:
            kwargs['currency'] = data['currency']
        if 'excl_vat' in data:
            kwargs['excl_vat'] = data['excl_vat']
        return cls(**kwargs)

@dataclass
class GetCloudCheckoutStatusRequest:
    session_id: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GetCloudCheckoutStatusRequest:
        kwargs: dict[str, Any] = {}
        if 'session_id' in data:
            kwargs['session_id'] = data['session_id']
        return cls(**kwargs)

@dataclass
class GetCloudCheckoutStatusResponse:
    status: str = ""
    plan: str = ""
    display_name: str = ""
    amount_eur_cents: int = 0
    currency: str = ""
    email: str | None = None
    org_id: str | None = None
    waitlist_approved: bool = False
    subscription_active: bool = False

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GetCloudCheckoutStatusResponse:
        kwargs: dict[str, Any] = {}
        if 'status' in data:
            kwargs['status'] = data['status']
        if 'plan' in data:
            kwargs['plan'] = data['plan']
        if 'display_name' in data:
            kwargs['display_name'] = data['display_name']
        if 'amount_eur_cents' in data:
            kwargs['amount_eur_cents'] = data['amount_eur_cents']
        if 'currency' in data:
            kwargs['currency'] = data['currency']
        if 'email' in data:
            kwargs['email'] = data['email']
        if 'org_id' in data:
            kwargs['org_id'] = data['org_id']
        if 'waitlist_approved' in data:
            kwargs['waitlist_approved'] = data['waitlist_approved']
        if 'subscription_active' in data:
            kwargs['subscription_active'] = data['subscription_active']
        return cls(**kwargs)

@dataclass
class GetCloudBillingStatusRequest:
    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GetCloudBillingStatusRequest:
        kwargs: dict[str, Any] = {}
        return cls(**kwargs)

@dataclass
class GetCloudBillingStatusResponse:
    org_id: str = ""
    plan: str = ""
    display_name: str = ""
    is_unlimited: bool = False
    is_trial: bool = False
    grant_source: str | None = None
    trial_ends_at: str | None = None
    trial_days_remaining: int | None = None
    has_stripe_billing: bool = False
    limits: CloudPlanLimits | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GetCloudBillingStatusResponse:
        kwargs: dict[str, Any] = {}
        if 'org_id' in data:
            kwargs['org_id'] = data['org_id']
        if 'plan' in data:
            kwargs['plan'] = data['plan']
        if 'display_name' in data:
            kwargs['display_name'] = data['display_name']
        if 'is_unlimited' in data:
            kwargs['is_unlimited'] = data['is_unlimited']
        if 'is_trial' in data:
            kwargs['is_trial'] = data['is_trial']
        if 'grant_source' in data:
            kwargs['grant_source'] = data['grant_source']
        if 'trial_ends_at' in data:
            kwargs['trial_ends_at'] = data['trial_ends_at']
        if 'trial_days_remaining' in data:
            kwargs['trial_days_remaining'] = data['trial_days_remaining']
        if 'has_stripe_billing' in data:
            kwargs['has_stripe_billing'] = data['has_stripe_billing']
        if 'limits' in data:
            kwargs['limits'] = data['limits']
        return cls(**kwargs)

@dataclass
class CreateCloudBillingPortalSessionRequest:
    return_url: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CreateCloudBillingPortalSessionRequest:
        kwargs: dict[str, Any] = {}
        if 'return_url' in data:
            kwargs['return_url'] = data['return_url']
        return cls(**kwargs)

@dataclass
class CreateCloudBillingPortalSessionResponse:
    portal_url: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CreateCloudBillingPortalSessionResponse:
        kwargs: dict[str, Any] = {}
        if 'portal_url' in data:
            kwargs['portal_url'] = data['portal_url']
        return cls(**kwargs)

@dataclass
class BotRoutine:
    id: str = ""
    bot_id: str = ""
    bot_name: str = ""
    group_id: str | None = None
    title: str = ""
    instruction: str = ""
    cron: str | None = None
    interval_minutes: int | None = None
    timezone: str = ""
    enabled: bool = False
    run_when_offline: bool = False
    model: str = ""
    target_vm_id: str | None = None
    last_run_at: str | None = None
    last_run_status: str | None = None
    last_output_preview: str | None = None
    next_run_at: str | None = None
    updated_at: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> BotRoutine:
        kwargs: dict[str, Any] = {}
        if 'id' in data:
            kwargs['id'] = data['id']
        if 'bot_id' in data:
            kwargs['bot_id'] = data['bot_id']
        if 'bot_name' in data:
            kwargs['bot_name'] = data['bot_name']
        if 'group_id' in data:
            kwargs['group_id'] = data['group_id']
        if 'title' in data:
            kwargs['title'] = data['title']
        if 'instruction' in data:
            kwargs['instruction'] = data['instruction']
        if 'cron' in data:
            kwargs['cron'] = data['cron']
        if 'interval_minutes' in data:
            kwargs['interval_minutes'] = data['interval_minutes']
        if 'timezone' in data:
            kwargs['timezone'] = data['timezone']
        if 'enabled' in data:
            kwargs['enabled'] = data['enabled']
        if 'run_when_offline' in data:
            kwargs['run_when_offline'] = data['run_when_offline']
        if 'model' in data:
            kwargs['model'] = data['model']
        if 'target_vm_id' in data:
            kwargs['target_vm_id'] = data['target_vm_id']
        if 'last_run_at' in data:
            kwargs['last_run_at'] = data['last_run_at']
        if 'last_run_status' in data:
            kwargs['last_run_status'] = data['last_run_status']
        if 'last_output_preview' in data:
            kwargs['last_output_preview'] = data['last_output_preview']
        if 'next_run_at' in data:
            kwargs['next_run_at'] = data['next_run_at']
        if 'updated_at' in data:
            kwargs['updated_at'] = data['updated_at']
        return cls(**kwargs)

@dataclass
class BotRoutineRun:
    run_id: str = ""
    routine_id: str = ""
    bot_id: str = ""
    bot_name: str = ""
    group_id: str | None = None
    title: str = ""
    trigger: str = ""
    status: str = ""
    model: str = ""
    output: str = ""
    output_preview: str = ""
    error_code: str | None = None
    duration_ms: int = 0
    ran_at: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> BotRoutineRun:
        kwargs: dict[str, Any] = {}
        if 'run_id' in data:
            kwargs['run_id'] = data['run_id']
        if 'routine_id' in data:
            kwargs['routine_id'] = data['routine_id']
        if 'bot_id' in data:
            kwargs['bot_id'] = data['bot_id']
        if 'bot_name' in data:
            kwargs['bot_name'] = data['bot_name']
        if 'group_id' in data:
            kwargs['group_id'] = data['group_id']
        if 'title' in data:
            kwargs['title'] = data['title']
        if 'trigger' in data:
            kwargs['trigger'] = data['trigger']
        if 'status' in data:
            kwargs['status'] = data['status']
        if 'model' in data:
            kwargs['model'] = data['model']
        if 'output' in data:
            kwargs['output'] = data['output']
        if 'output_preview' in data:
            kwargs['output_preview'] = data['output_preview']
        if 'error_code' in data:
            kwargs['error_code'] = data['error_code']
        if 'duration_ms' in data:
            kwargs['duration_ms'] = data['duration_ms']
        if 'ran_at' in data:
            kwargs['ran_at'] = data['ran_at']
        return cls(**kwargs)

@dataclass
class ListBotRoutinesRequest:
    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ListBotRoutinesRequest:
        kwargs: dict[str, Any] = {}
        return cls(**kwargs)

@dataclass
class ListBotRoutinesResponse:
    object: str = ""
    data: list[BotRoutine] = field(default_factory=list)

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ListBotRoutinesResponse:
        kwargs: dict[str, Any] = {}
        if 'object' in data:
            kwargs['object'] = data['object']
        if 'data' in data:
            kwargs['data'] = data['data']
        return cls(**kwargs)

@dataclass
class UpsertBotRoutineRequest:
    routine_id: str = ""
    bot_id: str = ""
    bot_name: str | None = None
    group_id: str | None = None
    title: str = ""
    instruction: str = ""
    cron: str | None = None
    interval_minutes: int | None = None
    timezone: str | None = None
    enabled: bool | None = None
    run_when_offline: bool | None = None
    model: str | None = None
    target_vm_id: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> UpsertBotRoutineRequest:
        kwargs: dict[str, Any] = {}
        if 'routine_id' in data:
            kwargs['routine_id'] = data['routine_id']
        if 'bot_id' in data:
            kwargs['bot_id'] = data['bot_id']
        if 'bot_name' in data:
            kwargs['bot_name'] = data['bot_name']
        if 'group_id' in data:
            kwargs['group_id'] = data['group_id']
        if 'title' in data:
            kwargs['title'] = data['title']
        if 'instruction' in data:
            kwargs['instruction'] = data['instruction']
        if 'cron' in data:
            kwargs['cron'] = data['cron']
        if 'interval_minutes' in data:
            kwargs['interval_minutes'] = data['interval_minutes']
        if 'timezone' in data:
            kwargs['timezone'] = data['timezone']
        if 'enabled' in data:
            kwargs['enabled'] = data['enabled']
        if 'run_when_offline' in data:
            kwargs['run_when_offline'] = data['run_when_offline']
        if 'model' in data:
            kwargs['model'] = data['model']
        if 'target_vm_id' in data:
            kwargs['target_vm_id'] = data['target_vm_id']
        return cls(**kwargs)

@dataclass
class UpsertBotRoutineResponse:
    id: str = ""
    bot_id: str = ""
    bot_name: str = ""
    group_id: str | None = None
    title: str = ""
    instruction: str = ""
    cron: str | None = None
    interval_minutes: int | None = None
    timezone: str = ""
    enabled: bool = False
    run_when_offline: bool = False
    model: str = ""
    target_vm_id: str | None = None
    last_run_at: str | None = None
    last_run_status: str | None = None
    last_output_preview: str | None = None
    next_run_at: str | None = None
    updated_at: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> UpsertBotRoutineResponse:
        kwargs: dict[str, Any] = {}
        if 'id' in data:
            kwargs['id'] = data['id']
        if 'bot_id' in data:
            kwargs['bot_id'] = data['bot_id']
        if 'bot_name' in data:
            kwargs['bot_name'] = data['bot_name']
        if 'group_id' in data:
            kwargs['group_id'] = data['group_id']
        if 'title' in data:
            kwargs['title'] = data['title']
        if 'instruction' in data:
            kwargs['instruction'] = data['instruction']
        if 'cron' in data:
            kwargs['cron'] = data['cron']
        if 'interval_minutes' in data:
            kwargs['interval_minutes'] = data['interval_minutes']
        if 'timezone' in data:
            kwargs['timezone'] = data['timezone']
        if 'enabled' in data:
            kwargs['enabled'] = data['enabled']
        if 'run_when_offline' in data:
            kwargs['run_when_offline'] = data['run_when_offline']
        if 'model' in data:
            kwargs['model'] = data['model']
        if 'target_vm_id' in data:
            kwargs['target_vm_id'] = data['target_vm_id']
        if 'last_run_at' in data:
            kwargs['last_run_at'] = data['last_run_at']
        if 'last_run_status' in data:
            kwargs['last_run_status'] = data['last_run_status']
        if 'last_output_preview' in data:
            kwargs['last_output_preview'] = data['last_output_preview']
        if 'next_run_at' in data:
            kwargs['next_run_at'] = data['next_run_at']
        if 'updated_at' in data:
            kwargs['updated_at'] = data['updated_at']
        return cls(**kwargs)

@dataclass
class DeleteBotRoutineRequest:
    routine_id: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> DeleteBotRoutineRequest:
        kwargs: dict[str, Any] = {}
        if 'routine_id' in data:
            kwargs['routine_id'] = data['routine_id']
        return cls(**kwargs)

@dataclass
class DeleteBotRoutineResponse:
    deleted: bool = False
    id: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> DeleteBotRoutineResponse:
        kwargs: dict[str, Any] = {}
        if 'deleted' in data:
            kwargs['deleted'] = data['deleted']
        if 'id' in data:
            kwargs['id'] = data['id']
        return cls(**kwargs)

@dataclass
class RunBotRoutineRequest:
    routine_id: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RunBotRoutineRequest:
        kwargs: dict[str, Any] = {}
        if 'routine_id' in data:
            kwargs['routine_id'] = data['routine_id']
        return cls(**kwargs)

@dataclass
class RunBotRoutineResponse:
    run_id: str = ""
    routine_id: str = ""
    bot_id: str = ""
    bot_name: str = ""
    group_id: str | None = None
    title: str = ""
    trigger: str = ""
    status: str = ""
    model: str = ""
    output: str = ""
    output_preview: str = ""
    error_code: str | None = None
    duration_ms: int = 0
    ran_at: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RunBotRoutineResponse:
        kwargs: dict[str, Any] = {}
        if 'run_id' in data:
            kwargs['run_id'] = data['run_id']
        if 'routine_id' in data:
            kwargs['routine_id'] = data['routine_id']
        if 'bot_id' in data:
            kwargs['bot_id'] = data['bot_id']
        if 'bot_name' in data:
            kwargs['bot_name'] = data['bot_name']
        if 'group_id' in data:
            kwargs['group_id'] = data['group_id']
        if 'title' in data:
            kwargs['title'] = data['title']
        if 'trigger' in data:
            kwargs['trigger'] = data['trigger']
        if 'status' in data:
            kwargs['status'] = data['status']
        if 'model' in data:
            kwargs['model'] = data['model']
        if 'output' in data:
            kwargs['output'] = data['output']
        if 'output_preview' in data:
            kwargs['output_preview'] = data['output_preview']
        if 'error_code' in data:
            kwargs['error_code'] = data['error_code']
        if 'duration_ms' in data:
            kwargs['duration_ms'] = data['duration_ms']
        if 'ran_at' in data:
            kwargs['ran_at'] = data['ran_at']
        return cls(**kwargs)

@dataclass
class ListBotRoutineRunsRequest:
    routine_id: str | None = None
    limit: int | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ListBotRoutineRunsRequest:
        kwargs: dict[str, Any] = {}
        if 'routine_id' in data:
            kwargs['routine_id'] = data['routine_id']
        if 'limit' in data:
            kwargs['limit'] = data['limit']
        return cls(**kwargs)

@dataclass
class ListBotRoutineRunsResponse:
    object: str = ""
    data: list[BotRoutineRun] = field(default_factory=list)

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ListBotRoutineRunsResponse:
        kwargs: dict[str, Any] = {}
        if 'object' in data:
            kwargs['object'] = data['object']
        if 'data' in data:
            kwargs['data'] = data['data']
        return cls(**kwargs)

@dataclass
class CloudVm:
    vm_id: str = ""
    bot_id: str = ""
    region: str = ""
    runtime: str = ""
    power_state: CloudVmPowerState = CloudVmPowerState(0)
    idle_auto_pause_secs: int = 0
    last_activity_at: str = ""
    created_at: str = ""
    updated_at: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CloudVm:
        kwargs: dict[str, Any] = {}
        if 'vm_id' in data:
            kwargs['vm_id'] = data['vm_id']
        if 'bot_id' in data:
            kwargs['bot_id'] = data['bot_id']
        if 'region' in data:
            kwargs['region'] = data['region']
        if 'runtime' in data:
            kwargs['runtime'] = data['runtime']
        if 'power_state' in data:
            kwargs['power_state'] = data['power_state']
        if 'idle_auto_pause_secs' in data:
            kwargs['idle_auto_pause_secs'] = data['idle_auto_pause_secs']
        if 'last_activity_at' in data:
            kwargs['last_activity_at'] = data['last_activity_at']
        if 'created_at' in data:
            kwargs['created_at'] = data['created_at']
        if 'updated_at' in data:
            kwargs['updated_at'] = data['updated_at']
        return cls(**kwargs)

@dataclass
class WorkspaceFileEntry:
    name: str = ""
    is_dir: bool = False
    size: int = 0

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> WorkspaceFileEntry:
        kwargs: dict[str, Any] = {}
        if 'name' in data:
            kwargs['name'] = data['name']
        if 'is_dir' in data:
            kwargs['is_dir'] = data['is_dir']
        if 'size' in data:
            kwargs['size'] = data['size']
        return cls(**kwargs)

@dataclass
class CloudVmQuota:
    plan: str = ""
    display_name: str = ""
    current_vms: int = 0
    max_cloud_vms: int = 0
    monthly_vm_hours_cap: int = 0
    used_vm_seconds: int = 0
    is_trial: bool = False
    grant_source: str | None = None
    trial_ends_at: str | None = None
    trial_days_remaining: int | None = None
    has_stripe_billing: bool = False

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CloudVmQuota:
        kwargs: dict[str, Any] = {}
        if 'plan' in data:
            kwargs['plan'] = data['plan']
        if 'display_name' in data:
            kwargs['display_name'] = data['display_name']
        if 'current_vms' in data:
            kwargs['current_vms'] = data['current_vms']
        if 'max_cloud_vms' in data:
            kwargs['max_cloud_vms'] = data['max_cloud_vms']
        if 'monthly_vm_hours_cap' in data:
            kwargs['monthly_vm_hours_cap'] = data['monthly_vm_hours_cap']
        if 'used_vm_seconds' in data:
            kwargs['used_vm_seconds'] = data['used_vm_seconds']
        if 'is_trial' in data:
            kwargs['is_trial'] = data['is_trial']
        if 'grant_source' in data:
            kwargs['grant_source'] = data['grant_source']
        if 'trial_ends_at' in data:
            kwargs['trial_ends_at'] = data['trial_ends_at']
        if 'trial_days_remaining' in data:
            kwargs['trial_days_remaining'] = data['trial_days_remaining']
        if 'has_stripe_billing' in data:
            kwargs['has_stripe_billing'] = data['has_stripe_billing']
        return cls(**kwargs)

@dataclass
class ListCloudVmsRequest:
    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ListCloudVmsRequest:
        kwargs: dict[str, Any] = {}
        return cls(**kwargs)

@dataclass
class ListCloudVmsResponse:
    object: str = ""
    data: list[CloudVm] = field(default_factory=list)
    quota: CloudVmQuota | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ListCloudVmsResponse:
        kwargs: dict[str, Any] = {}
        if 'object' in data:
            kwargs['object'] = data['object']
        if 'data' in data:
            kwargs['data'] = data['data']
        if 'quota' in data:
            kwargs['quota'] = data['quota']
        return cls(**kwargs)

@dataclass
class CreateCloudVmRequest:
    bot_id: str = ""
    bot_name: str | None = None
    idle_auto_pause_secs: int | None = None
    model_kind: str | None = None
    model_id: str | None = None
    parent_bot_id: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CreateCloudVmRequest:
        kwargs: dict[str, Any] = {}
        if 'bot_id' in data:
            kwargs['bot_id'] = data['bot_id']
        if 'bot_name' in data:
            kwargs['bot_name'] = data['bot_name']
        if 'idle_auto_pause_secs' in data:
            kwargs['idle_auto_pause_secs'] = data['idle_auto_pause_secs']
        if 'model_kind' in data:
            kwargs['model_kind'] = data['model_kind']
        if 'model_id' in data:
            kwargs['model_id'] = data['model_id']
        if 'parent_bot_id' in data:
            kwargs['parent_bot_id'] = data['parent_bot_id']
        return cls(**kwargs)

@dataclass
class CreateCloudVmResponse:
    vm_id: str = ""
    bot_id: str = ""
    region: str = ""
    runtime: str = ""
    power_state: CloudVmPowerState = CloudVmPowerState(0)
    idle_auto_pause_secs: int = 0
    last_activity_at: str = ""
    created_at: str = ""
    updated_at: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CreateCloudVmResponse:
        kwargs: dict[str, Any] = {}
        if 'vm_id' in data:
            kwargs['vm_id'] = data['vm_id']
        if 'bot_id' in data:
            kwargs['bot_id'] = data['bot_id']
        if 'region' in data:
            kwargs['region'] = data['region']
        if 'runtime' in data:
            kwargs['runtime'] = data['runtime']
        if 'power_state' in data:
            kwargs['power_state'] = data['power_state']
        if 'idle_auto_pause_secs' in data:
            kwargs['idle_auto_pause_secs'] = data['idle_auto_pause_secs']
        if 'last_activity_at' in data:
            kwargs['last_activity_at'] = data['last_activity_at']
        if 'created_at' in data:
            kwargs['created_at'] = data['created_at']
        if 'updated_at' in data:
            kwargs['updated_at'] = data['updated_at']
        return cls(**kwargs)

@dataclass
class WakeCloudVmRequest:
    bot_id: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> WakeCloudVmRequest:
        kwargs: dict[str, Any] = {}
        if 'bot_id' in data:
            kwargs['bot_id'] = data['bot_id']
        return cls(**kwargs)

@dataclass
class WakeCloudVmResponse:
    vm_id: str = ""
    bot_id: str = ""
    region: str = ""
    runtime: str = ""
    power_state: CloudVmPowerState = CloudVmPowerState(0)
    idle_auto_pause_secs: int = 0
    last_activity_at: str = ""
    created_at: str = ""
    updated_at: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> WakeCloudVmResponse:
        kwargs: dict[str, Any] = {}
        if 'vm_id' in data:
            kwargs['vm_id'] = data['vm_id']
        if 'bot_id' in data:
            kwargs['bot_id'] = data['bot_id']
        if 'region' in data:
            kwargs['region'] = data['region']
        if 'runtime' in data:
            kwargs['runtime'] = data['runtime']
        if 'power_state' in data:
            kwargs['power_state'] = data['power_state']
        if 'idle_auto_pause_secs' in data:
            kwargs['idle_auto_pause_secs'] = data['idle_auto_pause_secs']
        if 'last_activity_at' in data:
            kwargs['last_activity_at'] = data['last_activity_at']
        if 'created_at' in data:
            kwargs['created_at'] = data['created_at']
        if 'updated_at' in data:
            kwargs['updated_at'] = data['updated_at']
        return cls(**kwargs)

@dataclass
class PauseCloudVmRequest:
    bot_id: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> PauseCloudVmRequest:
        kwargs: dict[str, Any] = {}
        if 'bot_id' in data:
            kwargs['bot_id'] = data['bot_id']
        return cls(**kwargs)

@dataclass
class PauseCloudVmResponse:
    vm_id: str = ""
    bot_id: str = ""
    region: str = ""
    runtime: str = ""
    power_state: CloudVmPowerState = CloudVmPowerState(0)
    idle_auto_pause_secs: int = 0
    last_activity_at: str = ""
    created_at: str = ""
    updated_at: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> PauseCloudVmResponse:
        kwargs: dict[str, Any] = {}
        if 'vm_id' in data:
            kwargs['vm_id'] = data['vm_id']
        if 'bot_id' in data:
            kwargs['bot_id'] = data['bot_id']
        if 'region' in data:
            kwargs['region'] = data['region']
        if 'runtime' in data:
            kwargs['runtime'] = data['runtime']
        if 'power_state' in data:
            kwargs['power_state'] = data['power_state']
        if 'idle_auto_pause_secs' in data:
            kwargs['idle_auto_pause_secs'] = data['idle_auto_pause_secs']
        if 'last_activity_at' in data:
            kwargs['last_activity_at'] = data['last_activity_at']
        if 'created_at' in data:
            kwargs['created_at'] = data['created_at']
        if 'updated_at' in data:
            kwargs['updated_at'] = data['updated_at']
        return cls(**kwargs)

@dataclass
class ExecCloudVmRequest:
    bot_id: str = ""
    command: list[str] = field(default_factory=list)
    timeout_secs: int | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ExecCloudVmRequest:
        kwargs: dict[str, Any] = {}
        if 'bot_id' in data:
            kwargs['bot_id'] = data['bot_id']
        if 'command' in data:
            kwargs['command'] = data['command']
        if 'timeout_secs' in data:
            kwargs['timeout_secs'] = data['timeout_secs']
        return cls(**kwargs)

@dataclass
class ExecCloudVmResponse:
    exit_code: int = 0
    stdout: str = ""
    stderr: str = ""
    duration_ms: int = 0

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ExecCloudVmResponse:
        kwargs: dict[str, Any] = {}
        if 'exit_code' in data:
            kwargs['exit_code'] = data['exit_code']
        if 'stdout' in data:
            kwargs['stdout'] = data['stdout']
        if 'stderr' in data:
            kwargs['stderr'] = data['stderr']
        if 'duration_ms' in data:
            kwargs['duration_ms'] = data['duration_ms']
        return cls(**kwargs)

@dataclass
class GetCloudVmScreenRequest:
    bot_id: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GetCloudVmScreenRequest:
        kwargs: dict[str, Any] = {}
        if 'bot_id' in data:
            kwargs['bot_id'] = data['bot_id']
        return cls(**kwargs)

@dataclass
class GetCloudVmScreenResponse:
    image_b64: str = ""
    width: int = 0
    height: int = 0
    url: str = ""
    title: str = ""
    has_browser: bool = False
    has_terminal: bool = False
    cwd: str = ""
    vm: CloudVm | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GetCloudVmScreenResponse:
        kwargs: dict[str, Any] = {}
        if 'image_b64' in data:
            kwargs['image_b64'] = data['image_b64']
        if 'width' in data:
            kwargs['width'] = data['width']
        if 'height' in data:
            kwargs['height'] = data['height']
        if 'url' in data:
            kwargs['url'] = data['url']
        if 'title' in data:
            kwargs['title'] = data['title']
        if 'has_browser' in data:
            kwargs['has_browser'] = data['has_browser']
        if 'has_terminal' in data:
            kwargs['has_terminal'] = data['has_terminal']
        if 'cwd' in data:
            kwargs['cwd'] = data['cwd']
        if 'vm' in data:
            kwargs['vm'] = data['vm']
        return cls(**kwargs)

@dataclass
class SendCloudVmInputRequest:
    bot_id: str = ""
    action: str = ""
    url: str | None = None
    x: int | None = None
    y: int | None = None
    button: int | None = None
    text: str | None = None
    key: str | None = None
    delta_y: int | None = None
    model_kind: str | None = None
    model_id: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> SendCloudVmInputRequest:
        kwargs: dict[str, Any] = {}
        if 'bot_id' in data:
            kwargs['bot_id'] = data['bot_id']
        if 'action' in data:
            kwargs['action'] = data['action']
        if 'url' in data:
            kwargs['url'] = data['url']
        if 'x' in data:
            kwargs['x'] = data['x']
        if 'y' in data:
            kwargs['y'] = data['y']
        if 'button' in data:
            kwargs['button'] = data['button']
        if 'text' in data:
            kwargs['text'] = data['text']
        if 'key' in data:
            kwargs['key'] = data['key']
        if 'delta_y' in data:
            kwargs['delta_y'] = data['delta_y']
        if 'model_kind' in data:
            kwargs['model_kind'] = data['model_kind']
        if 'model_id' in data:
            kwargs['model_id'] = data['model_id']
        return cls(**kwargs)

@dataclass
class SendCloudVmInputResponse:
    image_b64: str = ""
    width: int = 0
    height: int = 0
    url: str = ""
    title: str = ""
    has_browser: bool = False
    has_terminal: bool = False
    cwd: str = ""
    vm: CloudVm | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> SendCloudVmInputResponse:
        kwargs: dict[str, Any] = {}
        if 'image_b64' in data:
            kwargs['image_b64'] = data['image_b64']
        if 'width' in data:
            kwargs['width'] = data['width']
        if 'height' in data:
            kwargs['height'] = data['height']
        if 'url' in data:
            kwargs['url'] = data['url']
        if 'title' in data:
            kwargs['title'] = data['title']
        if 'has_browser' in data:
            kwargs['has_browser'] = data['has_browser']
        if 'has_terminal' in data:
            kwargs['has_terminal'] = data['has_terminal']
        if 'cwd' in data:
            kwargs['cwd'] = data['cwd']
        if 'vm' in data:
            kwargs['vm'] = data['vm']
        return cls(**kwargs)

@dataclass
class RunCloudVmTerminalRequest:
    bot_id: str = ""
    command: str = ""
    timeout_secs: int | None = None
    model_kind: str | None = None
    model_id: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RunCloudVmTerminalRequest:
        kwargs: dict[str, Any] = {}
        if 'bot_id' in data:
            kwargs['bot_id'] = data['bot_id']
        if 'command' in data:
            kwargs['command'] = data['command']
        if 'timeout_secs' in data:
            kwargs['timeout_secs'] = data['timeout_secs']
        if 'model_kind' in data:
            kwargs['model_kind'] = data['model_kind']
        if 'model_id' in data:
            kwargs['model_id'] = data['model_id']
        return cls(**kwargs)

@dataclass
class RunCloudVmTerminalResponse:
    stdout: str = ""
    stderr: str = ""
    exit_code: int = 0
    cwd: str = ""
    duration_ms: int = 0
    vm: CloudVm | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RunCloudVmTerminalResponse:
        kwargs: dict[str, Any] = {}
        if 'stdout' in data:
            kwargs['stdout'] = data['stdout']
        if 'stderr' in data:
            kwargs['stderr'] = data['stderr']
        if 'exit_code' in data:
            kwargs['exit_code'] = data['exit_code']
        if 'cwd' in data:
            kwargs['cwd'] = data['cwd']
        if 'duration_ms' in data:
            kwargs['duration_ms'] = data['duration_ms']
        if 'vm' in data:
            kwargs['vm'] = data['vm']
        return cls(**kwargs)

@dataclass
class ListCloudVmFilesRequest:
    bot_id: str = ""
    path: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ListCloudVmFilesRequest:
        kwargs: dict[str, Any] = {}
        if 'bot_id' in data:
            kwargs['bot_id'] = data['bot_id']
        if 'path' in data:
            kwargs['path'] = data['path']
        return cls(**kwargs)

@dataclass
class ListCloudVmFilesResponse:
    path: str = ""
    entries: list[WorkspaceFileEntry] = field(default_factory=list)
    vm: CloudVm | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ListCloudVmFilesResponse:
        kwargs: dict[str, Any] = {}
        if 'path' in data:
            kwargs['path'] = data['path']
        if 'entries' in data:
            kwargs['entries'] = data['entries']
        if 'vm' in data:
            kwargs['vm'] = data['vm']
        return cls(**kwargs)

@dataclass
class ClearCloudVmFilesRequest:
    bot_id: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ClearCloudVmFilesRequest:
        kwargs: dict[str, Any] = {}
        if 'bot_id' in data:
            kwargs['bot_id'] = data['bot_id']
        return cls(**kwargs)

@dataclass
class ClearCloudVmFilesResponse:
    ok: bool = False
    bot_id: str = ""
    cleared: bool = False

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ClearCloudVmFilesResponse:
        kwargs: dict[str, Any] = {}
        if 'ok' in data:
            kwargs['ok'] = data['ok']
        if 'bot_id' in data:
            kwargs['bot_id'] = data['bot_id']
        if 'cleared' in data:
            kwargs['cleared'] = data['cleared']
        return cls(**kwargs)

@dataclass
class SyncCloudVmVaultRequest:
    bot_id: str = ""
    secrets: dict[str, str] = field(default_factory=dict)

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> SyncCloudVmVaultRequest:
        kwargs: dict[str, Any] = {}
        if 'bot_id' in data:
            kwargs['bot_id'] = data['bot_id']
        if 'secrets' in data:
            kwargs['secrets'] = data['secrets']
        return cls(**kwargs)

@dataclass
class SyncCloudVmVaultResponse:
    ok: bool = False
    bot_id: str = ""
    count: int = 0

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> SyncCloudVmVaultResponse:
        kwargs: dict[str, Any] = {}
        if 'ok' in data:
            kwargs['ok'] = data['ok']
        if 'bot_id' in data:
            kwargs['bot_id'] = data['bot_id']
        if 'count' in data:
            kwargs['count'] = data['count']
        return cls(**kwargs)

@dataclass
class RebuildCloudVmRequest:
    bot_id: str = ""
    bot_name: str | None = None
    model_kind: str | None = None
    model_id: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RebuildCloudVmRequest:
        kwargs: dict[str, Any] = {}
        if 'bot_id' in data:
            kwargs['bot_id'] = data['bot_id']
        if 'bot_name' in data:
            kwargs['bot_name'] = data['bot_name']
        if 'model_kind' in data:
            kwargs['model_kind'] = data['model_kind']
        if 'model_id' in data:
            kwargs['model_id'] = data['model_id']
        return cls(**kwargs)

@dataclass
class RebuildCloudVmResponse:
    vm_id: str = ""
    bot_id: str = ""
    region: str = ""
    runtime: str = ""
    power_state: CloudVmPowerState = CloudVmPowerState(0)
    idle_auto_pause_secs: int = 0
    last_activity_at: str = ""
    created_at: str = ""
    updated_at: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RebuildCloudVmResponse:
        kwargs: dict[str, Any] = {}
        if 'vm_id' in data:
            kwargs['vm_id'] = data['vm_id']
        if 'bot_id' in data:
            kwargs['bot_id'] = data['bot_id']
        if 'region' in data:
            kwargs['region'] = data['region']
        if 'runtime' in data:
            kwargs['runtime'] = data['runtime']
        if 'power_state' in data:
            kwargs['power_state'] = data['power_state']
        if 'idle_auto_pause_secs' in data:
            kwargs['idle_auto_pause_secs'] = data['idle_auto_pause_secs']
        if 'last_activity_at' in data:
            kwargs['last_activity_at'] = data['last_activity_at']
        if 'created_at' in data:
            kwargs['created_at'] = data['created_at']
        if 'updated_at' in data:
            kwargs['updated_at'] = data['updated_at']
        return cls(**kwargs)

@dataclass
class DeleteCloudVmRequest:
    bot_id: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> DeleteCloudVmRequest:
        kwargs: dict[str, Any] = {}
        if 'bot_id' in data:
            kwargs['bot_id'] = data['bot_id']
        return cls(**kwargs)

@dataclass
class DeleteCloudVmResponse:
    deleted: bool = False
    bot_id: str = ""
    vm_id: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> DeleteCloudVmResponse:
        kwargs: dict[str, Any] = {}
        if 'deleted' in data:
            kwargs['deleted'] = data['deleted']
        if 'bot_id' in data:
            kwargs['bot_id'] = data['bot_id']
        if 'vm_id' in data:
            kwargs['vm_id'] = data['vm_id']
        return cls(**kwargs)

@dataclass
class CloudVmChannelPairingRequest:
    code: str = ""
    sender_id: str = ""
    sender_label: str = ""
    requested_at: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CloudVmChannelPairingRequest:
        kwargs: dict[str, Any] = {}
        if 'code' in data:
            kwargs['code'] = data['code']
        if 'sender_id' in data:
            kwargs['sender_id'] = data['sender_id']
        if 'sender_label' in data:
            kwargs['sender_label'] = data['sender_label']
        if 'requested_at' in data:
            kwargs['requested_at'] = data['requested_at']
        return cls(**kwargs)

@dataclass
class CloudVmChannelState:
    channel: str = ""
    status: str = ""
    qr: str | None = None
    qr_version: int = 0
    linked_identity: str | None = None
    dm_policy: str = ""
    allow_from: list[str] = field(default_factory=list)
    pairing_requests: list[CloudVmChannelPairingRequest] = field(default_factory=list)
    last_error: str | None = None
    updated_at: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CloudVmChannelState:
        kwargs: dict[str, Any] = {}
        if 'channel' in data:
            kwargs['channel'] = data['channel']
        if 'status' in data:
            kwargs['status'] = data['status']
        if 'qr' in data:
            kwargs['qr'] = data['qr']
        if 'qr_version' in data:
            kwargs['qr_version'] = data['qr_version']
        if 'linked_identity' in data:
            kwargs['linked_identity'] = data['linked_identity']
        if 'dm_policy' in data:
            kwargs['dm_policy'] = data['dm_policy']
        if 'allow_from' in data:
            kwargs['allow_from'] = data['allow_from']
        if 'pairing_requests' in data:
            kwargs['pairing_requests'] = data['pairing_requests']
        if 'last_error' in data:
            kwargs['last_error'] = data['last_error']
        if 'updated_at' in data:
            kwargs['updated_at'] = data['updated_at']
        return cls(**kwargs)

@dataclass
class ListCloudVmChannelsRequest:
    bot_id: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ListCloudVmChannelsRequest:
        kwargs: dict[str, Any] = {}
        if 'bot_id' in data:
            kwargs['bot_id'] = data['bot_id']
        return cls(**kwargs)

@dataclass
class ListCloudVmChannelsResponse:
    bot_id: str = ""
    channels: list[CloudVmChannelState] = field(default_factory=list)

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ListCloudVmChannelsResponse:
        kwargs: dict[str, Any] = {}
        if 'bot_id' in data:
            kwargs['bot_id'] = data['bot_id']
        if 'channels' in data:
            kwargs['channels'] = data['channels']
        return cls(**kwargs)

@dataclass
class PairCloudVmChannelRequest:
    bot_id: str = ""
    channel: str = ""
    force_refresh: bool | None = None
    device_name: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> PairCloudVmChannelRequest:
        kwargs: dict[str, Any] = {}
        if 'bot_id' in data:
            kwargs['bot_id'] = data['bot_id']
        if 'channel' in data:
            kwargs['channel'] = data['channel']
        if 'force_refresh' in data:
            kwargs['force_refresh'] = data['force_refresh']
        if 'device_name' in data:
            kwargs['device_name'] = data['device_name']
        return cls(**kwargs)

@dataclass
class PairCloudVmChannelResponse:
    channel: str = ""
    status: str = ""
    qr: str | None = None
    qr_version: int = 0
    linked_identity: str | None = None
    dm_policy: str = ""
    allow_from: list[str] = field(default_factory=list)
    pairing_requests: list[CloudVmChannelPairingRequest] = field(default_factory=list)
    last_error: str | None = None
    updated_at: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> PairCloudVmChannelResponse:
        kwargs: dict[str, Any] = {}
        if 'channel' in data:
            kwargs['channel'] = data['channel']
        if 'status' in data:
            kwargs['status'] = data['status']
        if 'qr' in data:
            kwargs['qr'] = data['qr']
        if 'qr_version' in data:
            kwargs['qr_version'] = data['qr_version']
        if 'linked_identity' in data:
            kwargs['linked_identity'] = data['linked_identity']
        if 'dm_policy' in data:
            kwargs['dm_policy'] = data['dm_policy']
        if 'allow_from' in data:
            kwargs['allow_from'] = data['allow_from']
        if 'pairing_requests' in data:
            kwargs['pairing_requests'] = data['pairing_requests']
        if 'last_error' in data:
            kwargs['last_error'] = data['last_error']
        if 'updated_at' in data:
            kwargs['updated_at'] = data['updated_at']
        return cls(**kwargs)

@dataclass
class ActOnCloudVmChannelRequest:
    bot_id: str = ""
    channel: str = ""
    action: str = ""
    code: str | None = None
    dm_policy: str | None = None
    allow_from: list[str] = field(default_factory=list)

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ActOnCloudVmChannelRequest:
        kwargs: dict[str, Any] = {}
        if 'bot_id' in data:
            kwargs['bot_id'] = data['bot_id']
        if 'channel' in data:
            kwargs['channel'] = data['channel']
        if 'action' in data:
            kwargs['action'] = data['action']
        if 'code' in data:
            kwargs['code'] = data['code']
        if 'dm_policy' in data:
            kwargs['dm_policy'] = data['dm_policy']
        if 'allow_from' in data:
            kwargs['allow_from'] = data['allow_from']
        return cls(**kwargs)

@dataclass
class ActOnCloudVmChannelResponse:
    channel: str = ""
    status: str = ""
    qr: str | None = None
    qr_version: int = 0
    linked_identity: str | None = None
    dm_policy: str = ""
    allow_from: list[str] = field(default_factory=list)
    pairing_requests: list[CloudVmChannelPairingRequest] = field(default_factory=list)
    last_error: str | None = None
    updated_at: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ActOnCloudVmChannelResponse:
        kwargs: dict[str, Any] = {}
        if 'channel' in data:
            kwargs['channel'] = data['channel']
        if 'status' in data:
            kwargs['status'] = data['status']
        if 'qr' in data:
            kwargs['qr'] = data['qr']
        if 'qr_version' in data:
            kwargs['qr_version'] = data['qr_version']
        if 'linked_identity' in data:
            kwargs['linked_identity'] = data['linked_identity']
        if 'dm_policy' in data:
            kwargs['dm_policy'] = data['dm_policy']
        if 'allow_from' in data:
            kwargs['allow_from'] = data['allow_from']
        if 'pairing_requests' in data:
            kwargs['pairing_requests'] = data['pairing_requests']
        if 'last_error' in data:
            kwargs['last_error'] = data['last_error']
        if 'updated_at' in data:
            kwargs['updated_at'] = data['updated_at']
        return cls(**kwargs)

@dataclass
class GrantSelector:
    grant_ref: str = ""
    grant_revision: int = 0

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GrantSelector:
        kwargs: dict[str, Any] = {}
        if 'grant_ref' in data:
            kwargs['grant_ref'] = data['grant_ref']
        if 'grant_revision' in data:
            kwargs['grant_revision'] = data['grant_revision']
        return cls(**kwargs)

@dataclass
class CollectionJobRef:
    job_id: str = ""
    revision: int = 0

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CollectionJobRef:
        kwargs: dict[str, Any] = {}
        if 'job_id' in data:
            kwargs['job_id'] = data['job_id']
        if 'revision' in data:
            kwargs['revision'] = data['revision']
        return cls(**kwargs)

@dataclass
class CollectionJobStatus:
    job: CollectionJobRef | None = None
    source_id: str = ""
    status: str = ""
    tool: str | None = None
    collected_at: str | None = None
    item_count: int = 0
    progress: float | None = None
    failure_reason: str | None = None
    updated_at: str = ""
    actor_name: str | None = None
    source_url: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CollectionJobStatus:
        kwargs: dict[str, Any] = {}
        if 'job' in data:
            kwargs['job'] = data['job']
        if 'source_id' in data:
            kwargs['source_id'] = data['source_id']
        if 'status' in data:
            kwargs['status'] = data['status']
        if 'tool' in data:
            kwargs['tool'] = data['tool']
        if 'collected_at' in data:
            kwargs['collected_at'] = data['collected_at']
        if 'item_count' in data:
            kwargs['item_count'] = data['item_count']
        if 'progress' in data:
            kwargs['progress'] = data['progress']
        if 'failure_reason' in data:
            kwargs['failure_reason'] = data['failure_reason']
        if 'updated_at' in data:
            kwargs['updated_at'] = data['updated_at']
        if 'actor_name' in data:
            kwargs['actor_name'] = data['actor_name']
        if 'source_url' in data:
            kwargs['source_url'] = data['source_url']
        return cls(**kwargs)

@dataclass
class CollectedUnit:
    unit: UnitVersionRef | None = None
    source_id: str = ""
    source_url: str = ""
    collected_at: str = ""
    tool: str = ""
    surface: str = ""
    content_hash: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CollectedUnit:
        kwargs: dict[str, Any] = {}
        if 'unit' in data:
            kwargs['unit'] = data['unit']
        if 'source_id' in data:
            kwargs['source_id'] = data['source_id']
        if 'source_url' in data:
            kwargs['source_url'] = data['source_url']
        if 'collected_at' in data:
            kwargs['collected_at'] = data['collected_at']
        if 'tool' in data:
            kwargs['tool'] = data['tool']
        if 'surface' in data:
            kwargs['surface'] = data['surface']
        if 'content_hash' in data:
            kwargs['content_hash'] = data['content_hash']
        return cls(**kwargs)

@dataclass
class BucketItem:
    item: CollectedUnit | None = None
    job: CollectionJobRef | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> BucketItem:
        kwargs: dict[str, Any] = {}
        if 'item' in data:
            kwargs['item'] = data['item']
        if 'job' in data:
            kwargs['job'] = data['job']
        return cls(**kwargs)

@dataclass
class IncomingObservation:
    id: str | None = None
    org_id: str | None = None
    target_eigna_model_id: str = ""
    source_harness: str = ""
    routing_lane: str | None = None
    training_pipeline: str | None = None
    scrubbed_prompt: str = ""
    scrubbed_response: str = ""
    shareable: bool = False
    sharing_reason: str = ""
    accepted: bool | None = None
    skipped: bool | None = None
    synced: bool | None = None
    redaction_count: int | None = None
    message_id: str | None = None
    created_at: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> IncomingObservation:
        kwargs: dict[str, Any] = {}
        if 'id' in data:
            kwargs['id'] = data['id']
        if 'org_id' in data:
            kwargs['org_id'] = data['org_id']
        if 'target_eigna_model_id' in data:
            kwargs['target_eigna_model_id'] = data['target_eigna_model_id']
        if 'source_harness' in data:
            kwargs['source_harness'] = data['source_harness']
        if 'routing_lane' in data:
            kwargs['routing_lane'] = data['routing_lane']
        if 'training_pipeline' in data:
            kwargs['training_pipeline'] = data['training_pipeline']
        if 'scrubbed_prompt' in data:
            kwargs['scrubbed_prompt'] = data['scrubbed_prompt']
        if 'scrubbed_response' in data:
            kwargs['scrubbed_response'] = data['scrubbed_response']
        if 'shareable' in data:
            kwargs['shareable'] = data['shareable']
        if 'sharing_reason' in data:
            kwargs['sharing_reason'] = data['sharing_reason']
        if 'accepted' in data:
            kwargs['accepted'] = data['accepted']
        if 'skipped' in data:
            kwargs['skipped'] = data['skipped']
        if 'synced' in data:
            kwargs['synced'] = data['synced']
        if 'redaction_count' in data:
            kwargs['redaction_count'] = data['redaction_count']
        if 'message_id' in data:
            kwargs['message_id'] = data['message_id']
        if 'created_at' in data:
            kwargs['created_at'] = data['created_at']
        return cls(**kwargs)

@dataclass
class StoredObservation:
    id: str = ""
    org_id: str = ""
    target_eigna_model_id: str = ""
    source_harness: str = ""
    routing_lane: str = ""
    scrubbed_prompt: str = ""
    scrubbed_response: str = ""
    shareable: bool = False
    sharing_reason: str = ""
    accepted: bool = False
    training_cycle_id: str | None = None
    server_redactions: int = 0
    created_at: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> StoredObservation:
        kwargs: dict[str, Any] = {}
        if 'id' in data:
            kwargs['id'] = data['id']
        if 'org_id' in data:
            kwargs['org_id'] = data['org_id']
        if 'target_eigna_model_id' in data:
            kwargs['target_eigna_model_id'] = data['target_eigna_model_id']
        if 'source_harness' in data:
            kwargs['source_harness'] = data['source_harness']
        if 'routing_lane' in data:
            kwargs['routing_lane'] = data['routing_lane']
        if 'scrubbed_prompt' in data:
            kwargs['scrubbed_prompt'] = data['scrubbed_prompt']
        if 'scrubbed_response' in data:
            kwargs['scrubbed_response'] = data['scrubbed_response']
        if 'shareable' in data:
            kwargs['shareable'] = data['shareable']
        if 'sharing_reason' in data:
            kwargs['sharing_reason'] = data['sharing_reason']
        if 'accepted' in data:
            kwargs['accepted'] = data['accepted']
        if 'training_cycle_id' in data:
            kwargs['training_cycle_id'] = data['training_cycle_id']
        if 'server_redactions' in data:
            kwargs['server_redactions'] = data['server_redactions']
        if 'created_at' in data:
            kwargs['created_at'] = data['created_at']
        return cls(**kwargs)

@dataclass
class IngestBucketItemRequest:
    source_url: str | None = None
    idempotency_key: str | None = None
    grant: GrantSelector | None = None
    observation: IncomingObservation | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> IngestBucketItemRequest:
        kwargs: dict[str, Any] = {}
        if 'source_url' in data:
            kwargs['source_url'] = data['source_url']
        if 'idempotency_key' in data:
            kwargs['idempotency_key'] = data['idempotency_key']
        if 'grant' in data:
            kwargs['grant'] = data['grant']
        if 'observation' in data:
            kwargs['observation'] = data['observation']
        return cls(**kwargs)

@dataclass
class IngestBucketItemResponse:
    object: str = ""
    status: str = ""
    job: CollectionJobRef | None = None
    source_id: str | None = None
    observation: StoredObservation | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> IngestBucketItemResponse:
        kwargs: dict[str, Any] = {}
        if 'object' in data:
            kwargs['object'] = data['object']
        if 'status' in data:
            kwargs['status'] = data['status']
        if 'job' in data:
            kwargs['job'] = data['job']
        if 'source_id' in data:
            kwargs['source_id'] = data['source_id']
        if 'observation' in data:
            kwargs['observation'] = data['observation']
        return cls(**kwargs)

@dataclass
class ListBucketItemsRequest:
    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ListBucketItemsRequest:
        kwargs: dict[str, Any] = {}
        return cls(**kwargs)

@dataclass
class ListBucketItemsResponse:
    object: str = ""
    items: list[BucketItem] = field(default_factory=list)
    revision: int = 0
    jobs: list[CollectionJobStatus] = field(default_factory=list)

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ListBucketItemsResponse:
        kwargs: dict[str, Any] = {}
        if 'object' in data:
            kwargs['object'] = data['object']
        if 'items' in data:
            kwargs['items'] = data['items']
        if 'revision' in data:
            kwargs['revision'] = data['revision']
        if 'jobs' in data:
            kwargs['jobs'] = data['jobs']
        return cls(**kwargs)

@dataclass
class IngestObservationRequest:
    id: str | None = None
    target_eigna_model_id: str = ""
    source_harness: str = ""
    routing_lane: str | None = None
    training_pipeline: str | None = None
    scrubbed_prompt: str = ""
    scrubbed_response: str = ""
    shareable: bool = False
    sharing_reason: str = ""
    accepted: bool | None = None
    message_id: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> IngestObservationRequest:
        kwargs: dict[str, Any] = {}
        if 'id' in data:
            kwargs['id'] = data['id']
        if 'target_eigna_model_id' in data:
            kwargs['target_eigna_model_id'] = data['target_eigna_model_id']
        if 'source_harness' in data:
            kwargs['source_harness'] = data['source_harness']
        if 'routing_lane' in data:
            kwargs['routing_lane'] = data['routing_lane']
        if 'training_pipeline' in data:
            kwargs['training_pipeline'] = data['training_pipeline']
        if 'scrubbed_prompt' in data:
            kwargs['scrubbed_prompt'] = data['scrubbed_prompt']
        if 'scrubbed_response' in data:
            kwargs['scrubbed_response'] = data['scrubbed_response']
        if 'shareable' in data:
            kwargs['shareable'] = data['shareable']
        if 'sharing_reason' in data:
            kwargs['sharing_reason'] = data['sharing_reason']
        if 'accepted' in data:
            kwargs['accepted'] = data['accepted']
        if 'message_id' in data:
            kwargs['message_id'] = data['message_id']
        return cls(**kwargs)

@dataclass
class IngestObservationResponse:
    object: str = ""
    status: str = ""
    observation: StoredObservation | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> IngestObservationResponse:
        kwargs: dict[str, Any] = {}
        if 'object' in data:
            kwargs['object'] = data['object']
        if 'status' in data:
            kwargs['status'] = data['status']
        if 'observation' in data:
            kwargs['observation'] = data['observation']
        return cls(**kwargs)

@dataclass
class ListObservationsRequest:
    model_id: str | None = None
    limit: int | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ListObservationsRequest:
        kwargs: dict[str, Any] = {}
        if 'model_id' in data:
            kwargs['model_id'] = data['model_id']
        if 'limit' in data:
            kwargs['limit'] = data['limit']
        return cls(**kwargs)

@dataclass
class ListObservationsResponse:
    object: str = ""
    org_id: str = ""
    data: list[StoredObservation] = field(default_factory=list)

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ListObservationsResponse:
        kwargs: dict[str, Any] = {}
        if 'object' in data:
            kwargs['object'] = data['object']
        if 'org_id' in data:
            kwargs['org_id'] = data['org_id']
        if 'data' in data:
            kwargs['data'] = data['data']
        return cls(**kwargs)

@dataclass
class SealedBenchmarkReport:
    sealed_gate_passed: bool = False
    baseline_score: float = 0.0
    candidate_score: float = 0.0
    secret_refusal_rate: float = 0.0

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> SealedBenchmarkReport:
        kwargs: dict[str, Any] = {}
        if 'sealed_gate_passed' in data:
            kwargs['sealed_gate_passed'] = data['sealed_gate_passed']
        if 'baseline_score' in data:
            kwargs['baseline_score'] = data['baseline_score']
        if 'candidate_score' in data:
            kwargs['candidate_score'] = data['candidate_score']
        if 'secret_refusal_rate' in data:
            kwargs['secret_refusal_rate'] = data['secret_refusal_rate']
        return cls(**kwargs)

@dataclass
class AutoLearningCycle:
    cycle_id: str = ""
    org_id: str = ""
    model_id: str = ""
    base_version: str = ""
    candidate_version: str = ""
    training_mode: str = ""
    full_weights_only: bool = False
    evaluation_lineage_id: str = ""
    observation_count: int = 0
    status: AutoLearningCycleStatus = AutoLearningCycleStatus(0)
    sealed_gate_passed: bool = False
    baseline_score: float = 0.0
    candidate_score: float = 0.0
    secret_refusal_rate: float = 0.0
    decision_reason: str = ""
    created_at: str = ""
    evaluated_at: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> AutoLearningCycle:
        kwargs: dict[str, Any] = {}
        if 'cycle_id' in data:
            kwargs['cycle_id'] = data['cycle_id']
        if 'org_id' in data:
            kwargs['org_id'] = data['org_id']
        if 'model_id' in data:
            kwargs['model_id'] = data['model_id']
        if 'base_version' in data:
            kwargs['base_version'] = data['base_version']
        if 'candidate_version' in data:
            kwargs['candidate_version'] = data['candidate_version']
        if 'training_mode' in data:
            kwargs['training_mode'] = data['training_mode']
        if 'full_weights_only' in data:
            kwargs['full_weights_only'] = data['full_weights_only']
        if 'evaluation_lineage_id' in data:
            kwargs['evaluation_lineage_id'] = data['evaluation_lineage_id']
        if 'observation_count' in data:
            kwargs['observation_count'] = data['observation_count']
        if 'status' in data:
            kwargs['status'] = data['status']
        if 'sealed_gate_passed' in data:
            kwargs['sealed_gate_passed'] = data['sealed_gate_passed']
        if 'baseline_score' in data:
            kwargs['baseline_score'] = data['baseline_score']
        if 'candidate_score' in data:
            kwargs['candidate_score'] = data['candidate_score']
        if 'secret_refusal_rate' in data:
            kwargs['secret_refusal_rate'] = data['secret_refusal_rate']
        if 'decision_reason' in data:
            kwargs['decision_reason'] = data['decision_reason']
        if 'created_at' in data:
            kwargs['created_at'] = data['created_at']
        if 'evaluated_at' in data:
            kwargs['evaluated_at'] = data['evaluated_at']
        return cls(**kwargs)

@dataclass
class GetAutoLearningStatusRequest:
    model_id: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GetAutoLearningStatusRequest:
        kwargs: dict[str, Any] = {}
        if 'model_id' in data:
            kwargs['model_id'] = data['model_id']
        return cls(**kwargs)

@dataclass
class GetAutoLearningStatusResponse:
    org_id: str = ""
    model_id: str = ""
    active_version: str = ""
    unconsumed_accepted_observations: int = 0
    min_observations_required: int = 0
    ready_for_training: bool = False
    training_mode: str = ""
    full_weights_only: bool = False
    latest_cycle: AutoLearningCycle | None = None
    current_version: str = ""
    observations_since_last_version: int = 0
    next_version_threshold: int = 0
    latest_batch_at: str | None = None
    auto_learning_enabled: bool = False
    shareable_count: int = 0
    private_only_count: int = 0

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GetAutoLearningStatusResponse:
        kwargs: dict[str, Any] = {}
        if 'org_id' in data:
            kwargs['org_id'] = data['org_id']
        if 'model_id' in data:
            kwargs['model_id'] = data['model_id']
        if 'active_version' in data:
            kwargs['active_version'] = data['active_version']
        if 'unconsumed_accepted_observations' in data:
            kwargs['unconsumed_accepted_observations'] = data['unconsumed_accepted_observations']
        if 'min_observations_required' in data:
            kwargs['min_observations_required'] = data['min_observations_required']
        if 'ready_for_training' in data:
            kwargs['ready_for_training'] = data['ready_for_training']
        if 'training_mode' in data:
            kwargs['training_mode'] = data['training_mode']
        if 'full_weights_only' in data:
            kwargs['full_weights_only'] = data['full_weights_only']
        if 'latest_cycle' in data:
            kwargs['latest_cycle'] = data['latest_cycle']
        if 'current_version' in data:
            kwargs['current_version'] = data['current_version']
        if 'observations_since_last_version' in data:
            kwargs['observations_since_last_version'] = data['observations_since_last_version']
        if 'next_version_threshold' in data:
            kwargs['next_version_threshold'] = data['next_version_threshold']
        if 'latest_batch_at' in data:
            kwargs['latest_batch_at'] = data['latest_batch_at']
        if 'auto_learning_enabled' in data:
            kwargs['auto_learning_enabled'] = data['auto_learning_enabled']
        if 'shareable_count' in data:
            kwargs['shareable_count'] = data['shareable_count']
        if 'private_only_count' in data:
            kwargs['private_only_count'] = data['private_only_count']
        return cls(**kwargs)

@dataclass
class EvaluateAutoLearningRequest:
    model_id: str = ""
    base_version: str = ""
    candidate_version: str | None = None
    training_mode: str | None = None
    full_weights_only: bool | None = None
    evaluation_lineage_id: str = ""
    min_observations: int | None = None
    sealed_benchmark: SealedBenchmarkReport | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> EvaluateAutoLearningRequest:
        kwargs: dict[str, Any] = {}
        if 'model_id' in data:
            kwargs['model_id'] = data['model_id']
        if 'base_version' in data:
            kwargs['base_version'] = data['base_version']
        if 'candidate_version' in data:
            kwargs['candidate_version'] = data['candidate_version']
        if 'training_mode' in data:
            kwargs['training_mode'] = data['training_mode']
        if 'full_weights_only' in data:
            kwargs['full_weights_only'] = data['full_weights_only']
        if 'evaluation_lineage_id' in data:
            kwargs['evaluation_lineage_id'] = data['evaluation_lineage_id']
        if 'min_observations' in data:
            kwargs['min_observations'] = data['min_observations']
        if 'sealed_benchmark' in data:
            kwargs['sealed_benchmark'] = data['sealed_benchmark']
        return cls(**kwargs)

@dataclass
class EvaluateAutoLearningResponse:
    promoted: bool = False
    active_version: str = ""
    decision_reason: str = ""
    cycle: AutoLearningCycle | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> EvaluateAutoLearningResponse:
        kwargs: dict[str, Any] = {}
        if 'promoted' in data:
            kwargs['promoted'] = data['promoted']
        if 'active_version' in data:
            kwargs['active_version'] = data['active_version']
        if 'decision_reason' in data:
            kwargs['decision_reason'] = data['decision_reason']
        if 'cycle' in data:
            kwargs['cycle'] = data['cycle']
        return cls(**kwargs)

@dataclass
class ErrorDetail:
    code: str = ""
    message: str = ""
    type: str = ""
    used_seconds: int | None = None
    free_tier_limit_seconds: int | None = None
    usage_month: str | None = None
    missing: list[str] = field(default_factory=list)

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ErrorDetail:
        kwargs: dict[str, Any] = {}
        if 'code' in data:
            kwargs['code'] = data['code']
        if 'message' in data:
            kwargs['message'] = data['message']
        if 'type' in data:
            kwargs['type'] = data['type']
        if 'used_seconds' in data:
            kwargs['used_seconds'] = data['used_seconds']
        if 'free_tier_limit_seconds' in data:
            kwargs['free_tier_limit_seconds'] = data['free_tier_limit_seconds']
        if 'usage_month' in data:
            kwargs['usage_month'] = data['usage_month']
        if 'missing' in data:
            kwargs['missing'] = data['missing']
        return cls(**kwargs)

@dataclass
class ErrorResponse:
    error: ErrorDetail | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ErrorResponse:
        kwargs: dict[str, Any] = {}
        if 'error' in data:
            kwargs['error'] = data['error']
        return cls(**kwargs)

@dataclass
class SharingLabel:
    shareable: bool = False
    sharing: SharingDisposition = SharingDisposition(0)
    sharing_reason: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> SharingLabel:
        kwargs: dict[str, Any] = {}
        if 'shareable' in data:
            kwargs['shareable'] = data['shareable']
        if 'sharing' in data:
            kwargs['sharing'] = data['sharing']
        if 'sharing_reason' in data:
            kwargs['sharing_reason'] = data['sharing_reason']
        return cls(**kwargs)

@dataclass
class Empty:
    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Empty:
        kwargs: dict[str, Any] = {}
        return cls(**kwargs)

@dataclass
class HealthCheckRequest:
    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> HealthCheckRequest:
        kwargs: dict[str, Any] = {}
        return cls(**kwargs)

@dataclass
class HealthCheckResponse:
    status: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> HealthCheckResponse:
        kwargs: dict[str, Any] = {}
        if 'status' in data:
            kwargs['status'] = data['status']
        return cls(**kwargs)

@dataclass
class CapabilityEntry:
    capability: str = ""
    model: str = ""
    kind: str = ""
    input: str = ""
    output: str = ""
    suite_id: str = ""
    metric: str = ""
    score: float | None = None
    baseline: float = 0.0
    date: str = ""
    cost_per_unit: float = 0.0
    run_cost: float | None = None
    model_revision: str | None = None
    weights_sha256: str | None = None
    suite_sha256: str | None = None
    n: int | None = None
    source: str | None = None
    status: str | None = None
    caveats: list[str] = field(default_factory=list)
    not_tested: bool | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CapabilityEntry:
        kwargs: dict[str, Any] = {}
        if 'capability' in data:
            kwargs['capability'] = data['capability']
        if 'model' in data:
            kwargs['model'] = data['model']
        if 'kind' in data:
            kwargs['kind'] = data['kind']
        if 'input' in data:
            kwargs['input'] = data['input']
        if 'output' in data:
            kwargs['output'] = data['output']
        if 'suite_id' in data:
            kwargs['suite_id'] = data['suite_id']
        if 'metric' in data:
            kwargs['metric'] = data['metric']
        if 'score' in data:
            kwargs['score'] = data['score']
        if 'baseline' in data:
            kwargs['baseline'] = data['baseline']
        if 'date' in data:
            kwargs['date'] = data['date']
        if 'cost_per_unit' in data:
            kwargs['cost_per_unit'] = data['cost_per_unit']
        if 'run_cost' in data:
            kwargs['run_cost'] = data['run_cost']
        if 'model_revision' in data:
            kwargs['model_revision'] = data['model_revision']
        if 'weights_sha256' in data:
            kwargs['weights_sha256'] = data['weights_sha256']
        if 'suite_sha256' in data:
            kwargs['suite_sha256'] = data['suite_sha256']
        if 'n' in data:
            kwargs['n'] = data['n']
        if 'source' in data:
            kwargs['source'] = data['source']
        if 'status' in data:
            kwargs['status'] = data['status']
        if 'caveats' in data:
            kwargs['caveats'] = data['caveats']
        if 'not_tested' in data:
            kwargs['not_tested'] = data['not_tested']
        return cls(**kwargs)

@dataclass
class ExpertSummary:
    id: str = ""
    name: str = ""
    role: str | None = None
    models: list[str] = field(default_factory=list)
    tools: list[str] = field(default_factory=list)

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ExpertSummary:
        kwargs: dict[str, Any] = {}
        if 'id' in data:
            kwargs['id'] = data['id']
        if 'name' in data:
            kwargs['name'] = data['name']
        if 'role' in data:
            kwargs['role'] = data['role']
        if 'models' in data:
            kwargs['models'] = data['models']
        if 'tools' in data:
            kwargs['tools'] = data['tools']
        return cls(**kwargs)

@dataclass
class ModelCapabilities:
    chat: bool = False
    image: bool = False
    video: bool = False
    embedding: bool = False
    rerank: bool = False
    audio_transcription: bool = False
    text_input: bool = False
    text_output: bool = False
    image_input: bool = False
    video_input: bool = False
    video_via_tools: bool = False
    audio_input: bool = False
    audio_duplex: bool = False
    image_generation: bool = False
    video_generation: bool = False
    tool_calling: bool = False
    video_in: bool = False
    video_edit: bool = False
    motion_transfer: bool = False
    character_swap: bool = False

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ModelCapabilities:
        kwargs: dict[str, Any] = {}
        if 'chat' in data:
            kwargs['chat'] = data['chat']
        if 'image' in data:
            kwargs['image'] = data['image']
        if 'video' in data:
            kwargs['video'] = data['video']
        if 'embedding' in data:
            kwargs['embedding'] = data['embedding']
        if 'rerank' in data:
            kwargs['rerank'] = data['rerank']
        if 'audio_transcription' in data:
            kwargs['audio_transcription'] = data['audio_transcription']
        if 'text_input' in data:
            kwargs['text_input'] = data['text_input']
        if 'text_output' in data:
            kwargs['text_output'] = data['text_output']
        if 'image_input' in data:
            kwargs['image_input'] = data['image_input']
        if 'video_input' in data:
            kwargs['video_input'] = data['video_input']
        if 'video_via_tools' in data:
            kwargs['video_via_tools'] = data['video_via_tools']
        if 'audio_input' in data:
            kwargs['audio_input'] = data['audio_input']
        if 'audio_duplex' in data:
            kwargs['audio_duplex'] = data['audio_duplex']
        if 'image_generation' in data:
            kwargs['image_generation'] = data['image_generation']
        if 'video_generation' in data:
            kwargs['video_generation'] = data['video_generation']
        if 'tool_calling' in data:
            kwargs['tool_calling'] = data['tool_calling']
        if 'video_in' in data:
            kwargs['video_in'] = data['video_in']
        if 'video_edit' in data:
            kwargs['video_edit'] = data['video_edit']
        if 'motion_transfer' in data:
            kwargs['motion_transfer'] = data['motion_transfer']
        if 'character_swap' in data:
            kwargs['character_swap'] = data['character_swap']
        return cls(**kwargs)

@dataclass
class ModelHardwareTelemetry:
    gpu_name: str = ""
    machine_id: str = ""
    vram_used_gb: float | None = None
    vram_total_gb: float | None = None
    precision: str = ""
    bits_per_weight: float = 0.0
    quantization: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ModelHardwareTelemetry:
        kwargs: dict[str, Any] = {}
        if 'gpu_name' in data:
            kwargs['gpu_name'] = data['gpu_name']
        if 'machine_id' in data:
            kwargs['machine_id'] = data['machine_id']
        if 'vram_used_gb' in data:
            kwargs['vram_used_gb'] = data['vram_used_gb']
        if 'vram_total_gb' in data:
            kwargs['vram_total_gb'] = data['vram_total_gb']
        if 'precision' in data:
            kwargs['precision'] = data['precision']
        if 'bits_per_weight' in data:
            kwargs['bits_per_weight'] = data['bits_per_weight']
        if 'quantization' in data:
            kwargs['quantization'] = data['quantization']
        return cls(**kwargs)

@dataclass
class CapabilityModelSummary:
    id: str = ""
    name: str = ""
    business: str = ""
    variant: str = ""
    status: str = ""
    readiness: str = ""
    kind: str | None = None
    version: str | None = None
    can_share: bool | None = None
    capabilities: ModelCapabilities | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CapabilityModelSummary:
        kwargs: dict[str, Any] = {}
        if 'id' in data:
            kwargs['id'] = data['id']
        if 'name' in data:
            kwargs['name'] = data['name']
        if 'business' in data:
            kwargs['business'] = data['business']
        if 'variant' in data:
            kwargs['variant'] = data['variant']
        if 'status' in data:
            kwargs['status'] = data['status']
        if 'readiness' in data:
            kwargs['readiness'] = data['readiness']
        if 'kind' in data:
            kwargs['kind'] = data['kind']
        if 'version' in data:
            kwargs['version'] = data['version']
        if 'can_share' in data:
            kwargs['can_share'] = data['can_share']
        if 'capabilities' in data:
            kwargs['capabilities'] = data['capabilities']
        return cls(**kwargs)

@dataclass
class GetCapabilitiesRequest:
    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GetCapabilitiesRequest:
        kwargs: dict[str, Any] = {}
        return cls(**kwargs)

@dataclass
class GetCapabilitiesResponse:
    version: str = ""
    entries: list[CapabilityEntry] = field(default_factory=list)
    experts: list[ExpertSummary] = field(default_factory=list)
    models: list[CapabilityModelSummary] = field(default_factory=list)

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GetCapabilitiesResponse:
        kwargs: dict[str, Any] = {}
        if 'version' in data:
            kwargs['version'] = data['version']
        if 'entries' in data:
            kwargs['entries'] = data['entries']
        if 'experts' in data:
            kwargs['experts'] = data['experts']
        if 'models' in data:
            kwargs['models'] = data['models']
        return cls(**kwargs)

@dataclass
class GetUsageRequest:
    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GetUsageRequest:
        kwargs: dict[str, Any] = {}
        return cls(**kwargs)

@dataclass
class GetUsageResponse:
    object: str = ""
    requests: int = 0
    unknown_requests: int = 0
    prompt_tokens: int = 0
    completion_tokens: int = 0
    total_tokens: int = 0
    media_requests: int | None = None
    images: int | None = None
    video_seconds: int | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GetUsageResponse:
        kwargs: dict[str, Any] = {}
        if 'object' in data:
            kwargs['object'] = data['object']
        if 'requests' in data:
            kwargs['requests'] = data['requests']
        if 'unknown_requests' in data:
            kwargs['unknown_requests'] = data['unknown_requests']
        if 'prompt_tokens' in data:
            kwargs['prompt_tokens'] = data['prompt_tokens']
        if 'completion_tokens' in data:
            kwargs['completion_tokens'] = data['completion_tokens']
        if 'total_tokens' in data:
            kwargs['total_tokens'] = data['total_tokens']
        if 'media_requests' in data:
            kwargs['media_requests'] = data['media_requests']
        if 'images' in data:
            kwargs['images'] = data['images']
        if 'video_seconds' in data:
            kwargs['video_seconds'] = data['video_seconds']
        return cls(**kwargs)

@dataclass
class GetCostRequest:
    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GetCostRequest:
        kwargs: dict[str, Any] = {}
        return cls(**kwargs)

@dataclass
class GetCostResponse:
    object: str = ""
    currency: str = ""
    cost_usd: float | None = None
    charge_usd: float | None = None
    status: str = ""
    reason: str = ""
    requests: int = 0
    unknown_cost_requests: int = 0
    known_total_tokens: int = 0
    unknown_token_requests: int = 0
    price_basis: str = ""
    allocation_basis: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GetCostResponse:
        kwargs: dict[str, Any] = {}
        if 'object' in data:
            kwargs['object'] = data['object']
        if 'currency' in data:
            kwargs['currency'] = data['currency']
        if 'cost_usd' in data:
            kwargs['cost_usd'] = data['cost_usd']
        if 'charge_usd' in data:
            kwargs['charge_usd'] = data['charge_usd']
        if 'status' in data:
            kwargs['status'] = data['status']
        if 'reason' in data:
            kwargs['reason'] = data['reason']
        if 'requests' in data:
            kwargs['requests'] = data['requests']
        if 'unknown_cost_requests' in data:
            kwargs['unknown_cost_requests'] = data['unknown_cost_requests']
        if 'known_total_tokens' in data:
            kwargs['known_total_tokens'] = data['known_total_tokens']
        if 'unknown_token_requests' in data:
            kwargs['unknown_token_requests'] = data['unknown_token_requests']
        if 'price_basis' in data:
            kwargs['price_basis'] = data['price_basis']
        if 'allocation_basis' in data:
            kwargs['allocation_basis'] = data['allocation_basis']
        return cls(**kwargs)

@dataclass
class ComputeMachine:
    machine_id: str = ""
    org_id: str = ""
    compute_tenancy: ComputeTenancy = ComputeTenancy(0)
    max_orgs_per_machine: int = 0
    handover_state: HandoverState = HandoverState(0)
    gpu_product: str = ""
    funding_source: str = ""
    handed_over_at: str | None = None
    created_at: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ComputeMachine:
        kwargs: dict[str, Any] = {}
        if 'machine_id' in data:
            kwargs['machine_id'] = data['machine_id']
        if 'org_id' in data:
            kwargs['org_id'] = data['org_id']
        if 'compute_tenancy' in data:
            kwargs['compute_tenancy'] = data['compute_tenancy']
        if 'max_orgs_per_machine' in data:
            kwargs['max_orgs_per_machine'] = data['max_orgs_per_machine']
        if 'handover_state' in data:
            kwargs['handover_state'] = data['handover_state']
        if 'gpu_product' in data:
            kwargs['gpu_product'] = data['gpu_product']
        if 'funding_source' in data:
            kwargs['funding_source'] = data['funding_source']
        if 'handed_over_at' in data:
            kwargs['handed_over_at'] = data['handed_over_at']
        if 'created_at' in data:
            kwargs['created_at'] = data['created_at']
        return cls(**kwargs)

@dataclass
class ListMachinesRequest:
    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ListMachinesRequest:
        kwargs: dict[str, Any] = {}
        return cls(**kwargs)

@dataclass
class ListMachinesResponse:
    object: str = ""
    org_id: str = ""
    data: list[ComputeMachine] = field(default_factory=list)

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ListMachinesResponse:
        kwargs: dict[str, Any] = {}
        if 'object' in data:
            kwargs['object'] = data['object']
        if 'org_id' in data:
            kwargs['org_id'] = data['org_id']
        if 'data' in data:
            kwargs['data'] = data['data']
        return cls(**kwargs)

@dataclass
class RegisterMachineRequest:
    machine_id: str = ""
    compute_tenancy: ComputeTenancy = ComputeTenancy(0)
    max_orgs_per_machine: int | None = None
    serverless_opt_in: bool | None = None
    handover_state: HandoverState = HandoverState(0)
    gpu_product: str = ""
    funding_source: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RegisterMachineRequest:
        kwargs: dict[str, Any] = {}
        if 'machine_id' in data:
            kwargs['machine_id'] = data['machine_id']
        if 'compute_tenancy' in data:
            kwargs['compute_tenancy'] = data['compute_tenancy']
        if 'max_orgs_per_machine' in data:
            kwargs['max_orgs_per_machine'] = data['max_orgs_per_machine']
        if 'serverless_opt_in' in data:
            kwargs['serverless_opt_in'] = data['serverless_opt_in']
        if 'handover_state' in data:
            kwargs['handover_state'] = data['handover_state']
        if 'gpu_product' in data:
            kwargs['gpu_product'] = data['gpu_product']
        if 'funding_source' in data:
            kwargs['funding_source'] = data['funding_source']
        return cls(**kwargs)

@dataclass
class RegisterMachineResponse:
    object: str = ""
    machine: ComputeMachine | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RegisterMachineResponse:
        kwargs: dict[str, Any] = {}
        if 'object' in data:
            kwargs['object'] = data['object']
        if 'machine' in data:
            kwargs['machine'] = data['machine']
        return cls(**kwargs)

@dataclass
class HandoverMachineRequest:
    machine_id: str = ""
    target_state: HandoverState = HandoverState(0)
    funding_source: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> HandoverMachineRequest:
        kwargs: dict[str, Any] = {}
        if 'machine_id' in data:
            kwargs['machine_id'] = data['machine_id']
        if 'target_state' in data:
            kwargs['target_state'] = data['target_state']
        if 'funding_source' in data:
            kwargs['funding_source'] = data['funding_source']
        return cls(**kwargs)

@dataclass
class HandoverMachineResponse:
    object: str = ""
    machine: ComputeMachine | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> HandoverMachineResponse:
        kwargs: dict[str, Any] = {}
        if 'object' in data:
            kwargs['object'] = data['object']
        if 'machine' in data:
            kwargs['machine'] = data['machine']
        return cls(**kwargs)

@dataclass
class DeviceRecord:
    device_id: str = ""
    org_id: str = ""
    user_id: str = ""
    hostname: str = ""
    display_name: str = ""
    os: str = ""
    arch: str = ""
    device_kind: DeviceKind = DeviceKind(0)
    iroh_node_id: str | None = None
    tailscale_ip: str | None = None
    lan_ip: str | None = None
    pq_pubkey_fingerprint: str = ""
    hosted_bot_ids: list[str] = field(default_factory=list)
    online: bool = False
    available_transports: list[DeviceTransport] = field(default_factory=list)
    preferred_transport: DeviceTransport = DeviceTransport(0)
    last_seen_at: str = ""
    created_at: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> DeviceRecord:
        kwargs: dict[str, Any] = {}
        if 'device_id' in data:
            kwargs['device_id'] = data['device_id']
        if 'org_id' in data:
            kwargs['org_id'] = data['org_id']
        if 'user_id' in data:
            kwargs['user_id'] = data['user_id']
        if 'hostname' in data:
            kwargs['hostname'] = data['hostname']
        if 'display_name' in data:
            kwargs['display_name'] = data['display_name']
        if 'os' in data:
            kwargs['os'] = data['os']
        if 'arch' in data:
            kwargs['arch'] = data['arch']
        if 'device_kind' in data:
            kwargs['device_kind'] = data['device_kind']
        if 'iroh_node_id' in data:
            kwargs['iroh_node_id'] = data['iroh_node_id']
        if 'tailscale_ip' in data:
            kwargs['tailscale_ip'] = data['tailscale_ip']
        if 'lan_ip' in data:
            kwargs['lan_ip'] = data['lan_ip']
        if 'pq_pubkey_fingerprint' in data:
            kwargs['pq_pubkey_fingerprint'] = data['pq_pubkey_fingerprint']
        if 'hosted_bot_ids' in data:
            kwargs['hosted_bot_ids'] = data['hosted_bot_ids']
        if 'online' in data:
            kwargs['online'] = data['online']
        if 'available_transports' in data:
            kwargs['available_transports'] = data['available_transports']
        if 'preferred_transport' in data:
            kwargs['preferred_transport'] = data['preferred_transport']
        if 'last_seen_at' in data:
            kwargs['last_seen_at'] = data['last_seen_at']
        if 'created_at' in data:
            kwargs['created_at'] = data['created_at']
        return cls(**kwargs)

@dataclass
class DeviceRelayEnvelope:
    envelope_id: str = ""
    org_id: str = ""
    from_device_id: str = ""
    to_device_id: str = ""
    bot_id: str = ""
    pq_ciphertext_b64: str = ""
    pq_nonce_b64: str = ""
    pq_signature_b64: str = ""
    delivered: bool = False
    created_at: str = ""
    expires_at: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> DeviceRelayEnvelope:
        kwargs: dict[str, Any] = {}
        if 'envelope_id' in data:
            kwargs['envelope_id'] = data['envelope_id']
        if 'org_id' in data:
            kwargs['org_id'] = data['org_id']
        if 'from_device_id' in data:
            kwargs['from_device_id'] = data['from_device_id']
        if 'to_device_id' in data:
            kwargs['to_device_id'] = data['to_device_id']
        if 'bot_id' in data:
            kwargs['bot_id'] = data['bot_id']
        if 'pq_ciphertext_b64' in data:
            kwargs['pq_ciphertext_b64'] = data['pq_ciphertext_b64']
        if 'pq_nonce_b64' in data:
            kwargs['pq_nonce_b64'] = data['pq_nonce_b64']
        if 'pq_signature_b64' in data:
            kwargs['pq_signature_b64'] = data['pq_signature_b64']
        if 'delivered' in data:
            kwargs['delivered'] = data['delivered']
        if 'created_at' in data:
            kwargs['created_at'] = data['created_at']
        if 'expires_at' in data:
            kwargs['expires_at'] = data['expires_at']
        return cls(**kwargs)

@dataclass
class HeartbeatDeviceRequest:
    device_id: str = ""
    user_id: str | None = None
    hostname: str = ""
    display_name: str | None = None
    os: str = ""
    arch: str = ""
    device_kind: DeviceKind = DeviceKind(0)
    iroh_node_id: str | None = None
    tailscale_ip: str | None = None
    lan_ip: str | None = None
    pq_pubkey_fingerprint: str = ""
    hosted_bot_ids: list[str] = field(default_factory=list)

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> HeartbeatDeviceRequest:
        kwargs: dict[str, Any] = {}
        if 'device_id' in data:
            kwargs['device_id'] = data['device_id']
        if 'user_id' in data:
            kwargs['user_id'] = data['user_id']
        if 'hostname' in data:
            kwargs['hostname'] = data['hostname']
        if 'display_name' in data:
            kwargs['display_name'] = data['display_name']
        if 'os' in data:
            kwargs['os'] = data['os']
        if 'arch' in data:
            kwargs['arch'] = data['arch']
        if 'device_kind' in data:
            kwargs['device_kind'] = data['device_kind']
        if 'iroh_node_id' in data:
            kwargs['iroh_node_id'] = data['iroh_node_id']
        if 'tailscale_ip' in data:
            kwargs['tailscale_ip'] = data['tailscale_ip']
        if 'lan_ip' in data:
            kwargs['lan_ip'] = data['lan_ip']
        if 'pq_pubkey_fingerprint' in data:
            kwargs['pq_pubkey_fingerprint'] = data['pq_pubkey_fingerprint']
        if 'hosted_bot_ids' in data:
            kwargs['hosted_bot_ids'] = data['hosted_bot_ids']
        return cls(**kwargs)

@dataclass
class HeartbeatDeviceResponse:
    device_id: str = ""
    org_id: str = ""
    user_id: str = ""
    hostname: str = ""
    display_name: str = ""
    os: str = ""
    arch: str = ""
    device_kind: DeviceKind = DeviceKind(0)
    iroh_node_id: str | None = None
    tailscale_ip: str | None = None
    lan_ip: str | None = None
    pq_pubkey_fingerprint: str = ""
    hosted_bot_ids: list[str] = field(default_factory=list)
    online: bool = False
    available_transports: list[DeviceTransport] = field(default_factory=list)
    preferred_transport: DeviceTransport = DeviceTransport(0)
    last_seen_at: str = ""
    created_at: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> HeartbeatDeviceResponse:
        kwargs: dict[str, Any] = {}
        if 'device_id' in data:
            kwargs['device_id'] = data['device_id']
        if 'org_id' in data:
            kwargs['org_id'] = data['org_id']
        if 'user_id' in data:
            kwargs['user_id'] = data['user_id']
        if 'hostname' in data:
            kwargs['hostname'] = data['hostname']
        if 'display_name' in data:
            kwargs['display_name'] = data['display_name']
        if 'os' in data:
            kwargs['os'] = data['os']
        if 'arch' in data:
            kwargs['arch'] = data['arch']
        if 'device_kind' in data:
            kwargs['device_kind'] = data['device_kind']
        if 'iroh_node_id' in data:
            kwargs['iroh_node_id'] = data['iroh_node_id']
        if 'tailscale_ip' in data:
            kwargs['tailscale_ip'] = data['tailscale_ip']
        if 'lan_ip' in data:
            kwargs['lan_ip'] = data['lan_ip']
        if 'pq_pubkey_fingerprint' in data:
            kwargs['pq_pubkey_fingerprint'] = data['pq_pubkey_fingerprint']
        if 'hosted_bot_ids' in data:
            kwargs['hosted_bot_ids'] = data['hosted_bot_ids']
        if 'online' in data:
            kwargs['online'] = data['online']
        if 'available_transports' in data:
            kwargs['available_transports'] = data['available_transports']
        if 'preferred_transport' in data:
            kwargs['preferred_transport'] = data['preferred_transport']
        if 'last_seen_at' in data:
            kwargs['last_seen_at'] = data['last_seen_at']
        if 'created_at' in data:
            kwargs['created_at'] = data['created_at']
        return cls(**kwargs)

@dataclass
class ListDevicesRequest:
    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ListDevicesRequest:
        kwargs: dict[str, Any] = {}
        return cls(**kwargs)

@dataclass
class ListDevicesResponse:
    object: str = ""
    org_id: str = ""
    data: list[DeviceRecord] = field(default_factory=list)

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ListDevicesResponse:
        kwargs: dict[str, Any] = {}
        if 'object' in data:
            kwargs['object'] = data['object']
        if 'org_id' in data:
            kwargs['org_id'] = data['org_id']
        if 'data' in data:
            kwargs['data'] = data['data']
        return cls(**kwargs)

@dataclass
class DeleteDeviceRequest:
    device_id: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> DeleteDeviceRequest:
        kwargs: dict[str, Any] = {}
        if 'device_id' in data:
            kwargs['device_id'] = data['device_id']
        return cls(**kwargs)

@dataclass
class DeleteDeviceResponse:
    deleted: bool = False
    device_id: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> DeleteDeviceResponse:
        kwargs: dict[str, Any] = {}
        if 'deleted' in data:
            kwargs['deleted'] = data['deleted']
        if 'device_id' in data:
            kwargs['device_id'] = data['device_id']
        return cls(**kwargs)

@dataclass
class EnqueueDeviceRelayRequest:
    device_id: str = ""
    envelope_id: str | None = None
    from_device_id: str = ""
    bot_id: str = ""
    pq_ciphertext_b64: str = ""
    pq_nonce_b64: str = ""
    pq_signature_b64: str = ""
    ttl_seconds: int | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> EnqueueDeviceRelayRequest:
        kwargs: dict[str, Any] = {}
        if 'device_id' in data:
            kwargs['device_id'] = data['device_id']
        if 'envelope_id' in data:
            kwargs['envelope_id'] = data['envelope_id']
        if 'from_device_id' in data:
            kwargs['from_device_id'] = data['from_device_id']
        if 'bot_id' in data:
            kwargs['bot_id'] = data['bot_id']
        if 'pq_ciphertext_b64' in data:
            kwargs['pq_ciphertext_b64'] = data['pq_ciphertext_b64']
        if 'pq_nonce_b64' in data:
            kwargs['pq_nonce_b64'] = data['pq_nonce_b64']
        if 'pq_signature_b64' in data:
            kwargs['pq_signature_b64'] = data['pq_signature_b64']
        if 'ttl_seconds' in data:
            kwargs['ttl_seconds'] = data['ttl_seconds']
        return cls(**kwargs)

@dataclass
class EnqueueDeviceRelayResponse:
    envelope_id: str = ""
    org_id: str = ""
    from_device_id: str = ""
    to_device_id: str = ""
    bot_id: str = ""
    delivered: bool = False
    created_at: str = ""
    expires_at: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> EnqueueDeviceRelayResponse:
        kwargs: dict[str, Any] = {}
        if 'envelope_id' in data:
            kwargs['envelope_id'] = data['envelope_id']
        if 'org_id' in data:
            kwargs['org_id'] = data['org_id']
        if 'from_device_id' in data:
            kwargs['from_device_id'] = data['from_device_id']
        if 'to_device_id' in data:
            kwargs['to_device_id'] = data['to_device_id']
        if 'bot_id' in data:
            kwargs['bot_id'] = data['bot_id']
        if 'delivered' in data:
            kwargs['delivered'] = data['delivered']
        if 'created_at' in data:
            kwargs['created_at'] = data['created_at']
        if 'expires_at' in data:
            kwargs['expires_at'] = data['expires_at']
        return cls(**kwargs)

@dataclass
class PollDeviceRelayRequest:
    device_id: str = ""
    limit: int | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> PollDeviceRelayRequest:
        kwargs: dict[str, Any] = {}
        if 'device_id' in data:
            kwargs['device_id'] = data['device_id']
        if 'limit' in data:
            kwargs['limit'] = data['limit']
        return cls(**kwargs)

@dataclass
class PollDeviceRelayResponse:
    object: str = ""
    org_id: str = ""
    device_id: str = ""
    data: list[DeviceRelayEnvelope] = field(default_factory=list)

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> PollDeviceRelayResponse:
        kwargs: dict[str, Any] = {}
        if 'object' in data:
            kwargs['object'] = data['object']
        if 'org_id' in data:
            kwargs['org_id'] = data['org_id']
        if 'device_id' in data:
            kwargs['device_id'] = data['device_id']
        if 'data' in data:
            kwargs['data'] = data['data']
        return cls(**kwargs)

@dataclass
class ChatToolCallFunction:
    name: str = ""
    arguments: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ChatToolCallFunction:
        kwargs: dict[str, Any] = {}
        if 'name' in data:
            kwargs['name'] = data['name']
        if 'arguments' in data:
            kwargs['arguments'] = data['arguments']
        return cls(**kwargs)

@dataclass
class ChatToolCall:
    id: str = ""
    type: str = ""
    function: ChatToolCallFunction | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ChatToolCall:
        kwargs: dict[str, Any] = {}
        if 'id' in data:
            kwargs['id'] = data['id']
        if 'type' in data:
            kwargs['type'] = data['type']
        if 'function' in data:
            kwargs['function'] = data['function']
        return cls(**kwargs)

@dataclass
class ChatMessage:
    role: str = ""
    content: str = ""
    tool_call_id: str | None = None
    tool_calls: list[ChatToolCall] = field(default_factory=list)
    reasoning_content: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ChatMessage:
        kwargs: dict[str, Any] = {}
        if 'role' in data:
            kwargs['role'] = data['role']
        if 'content' in data:
            kwargs['content'] = data['content']
        if 'tool_call_id' in data:
            kwargs['tool_call_id'] = data['tool_call_id']
        if 'tool_calls' in data:
            kwargs['tool_calls'] = data['tool_calls']
        if 'reasoning_content' in data:
            kwargs['reasoning_content'] = data['reasoning_content']
        return cls(**kwargs)

@dataclass
class StreamOptions:
    include_usage: bool = False

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> StreamOptions:
        kwargs: dict[str, Any] = {}
        if 'include_usage' in data:
            kwargs['include_usage'] = data['include_usage']
        return cls(**kwargs)

@dataclass
class ResponseFormat:
    type: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ResponseFormat:
        kwargs: dict[str, Any] = {}
        if 'type' in data:
            kwargs['type'] = data['type']
        return cls(**kwargs)

@dataclass
class ChatFunctionDefinition:
    name: str = ""
    description: str | None = None
    parameters_json: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ChatFunctionDefinition:
        kwargs: dict[str, Any] = {}
        if 'name' in data:
            kwargs['name'] = data['name']
        if 'description' in data:
            kwargs['description'] = data['description']
        if 'parameters_json' in data:
            kwargs['parameters_json'] = data['parameters_json']
        return cls(**kwargs)

@dataclass
class ChatTool:
    type: str = ""
    function: ChatFunctionDefinition | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ChatTool:
        kwargs: dict[str, Any] = {}
        if 'type' in data:
            kwargs['type'] = data['type']
        if 'function' in data:
            kwargs['function'] = data['function']
        return cls(**kwargs)

@dataclass
class TokenUsage:
    prompt_tokens: int = 0
    completion_tokens: int = 0
    total_tokens: int = 0

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> TokenUsage:
        kwargs: dict[str, Any] = {}
        if 'prompt_tokens' in data:
            kwargs['prompt_tokens'] = data['prompt_tokens']
        if 'completion_tokens' in data:
            kwargs['completion_tokens'] = data['completion_tokens']
        if 'total_tokens' in data:
            kwargs['total_tokens'] = data['total_tokens']
        return cls(**kwargs)

@dataclass
class ChatCompletionChoice:
    index: int = 0
    message: ChatMessage | None = None
    finish_reason: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ChatCompletionChoice:
        kwargs: dict[str, Any] = {}
        if 'index' in data:
            kwargs['index'] = data['index']
        if 'message' in data:
            kwargs['message'] = data['message']
        if 'finish_reason' in data:
            kwargs['finish_reason'] = data['finish_reason']
        return cls(**kwargs)

@dataclass
class CreateChatCompletionRequest:
    model: str = ""
    messages: list[ChatMessage] = field(default_factory=list)
    stream: bool | None = None
    stream_options: StreamOptions | None = None
    temperature: float | None = None
    top_p: float | None = None
    max_tokens: int | None = None
    min_tokens: int | None = None
    max_completion_tokens: int | None = None
    stop: list[str] = field(default_factory=list)
    seed: int | None = None
    n: int | None = None
    presence_penalty: float | None = None
    frequency_penalty: float | None = None
    reasoning_effort: str | None = None
    response_format: ResponseFormat | None = None
    tools: list[ChatTool] = field(default_factory=list)
    tool_choice: str | None = None
    parallel_tool_calls: bool | None = None
    logprobs: bool | None = None
    top_logprobs: int | None = None
    rag_enabled: bool | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CreateChatCompletionRequest:
        kwargs: dict[str, Any] = {}
        if 'model' in data:
            kwargs['model'] = data['model']
        if 'messages' in data:
            kwargs['messages'] = data['messages']
        if 'stream' in data:
            kwargs['stream'] = data['stream']
        if 'stream_options' in data:
            kwargs['stream_options'] = data['stream_options']
        if 'temperature' in data:
            kwargs['temperature'] = data['temperature']
        if 'top_p' in data:
            kwargs['top_p'] = data['top_p']
        if 'max_tokens' in data:
            kwargs['max_tokens'] = data['max_tokens']
        if 'min_tokens' in data:
            kwargs['min_tokens'] = data['min_tokens']
        if 'max_completion_tokens' in data:
            kwargs['max_completion_tokens'] = data['max_completion_tokens']
        if 'stop' in data:
            kwargs['stop'] = data['stop']
        if 'seed' in data:
            kwargs['seed'] = data['seed']
        if 'n' in data:
            kwargs['n'] = data['n']
        if 'presence_penalty' in data:
            kwargs['presence_penalty'] = data['presence_penalty']
        if 'frequency_penalty' in data:
            kwargs['frequency_penalty'] = data['frequency_penalty']
        if 'reasoning_effort' in data:
            kwargs['reasoning_effort'] = data['reasoning_effort']
        if 'response_format' in data:
            kwargs['response_format'] = data['response_format']
        if 'tools' in data:
            kwargs['tools'] = data['tools']
        if 'tool_choice' in data:
            kwargs['tool_choice'] = data['tool_choice']
        if 'parallel_tool_calls' in data:
            kwargs['parallel_tool_calls'] = data['parallel_tool_calls']
        if 'logprobs' in data:
            kwargs['logprobs'] = data['logprobs']
        if 'top_logprobs' in data:
            kwargs['top_logprobs'] = data['top_logprobs']
        if 'rag_enabled' in data:
            kwargs['rag_enabled'] = data['rag_enabled']
        return cls(**kwargs)

@dataclass
class CreateChatCompletionResponse:
    id: str = ""
    object: str = ""
    created: int = 0
    model: str = ""
    choices: list[ChatCompletionChoice] = field(default_factory=list)
    usage: TokenUsage | None = None
    completion_id: str | None = None
    model_version: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CreateChatCompletionResponse:
        kwargs: dict[str, Any] = {}
        if 'id' in data:
            kwargs['id'] = data['id']
        if 'object' in data:
            kwargs['object'] = data['object']
        if 'created' in data:
            kwargs['created'] = data['created']
        if 'model' in data:
            kwargs['model'] = data['model']
        if 'choices' in data:
            kwargs['choices'] = data['choices']
        if 'usage' in data:
            kwargs['usage'] = data['usage']
        if 'completion_id' in data:
            kwargs['completion_id'] = data['completion_id']
        if 'model_version' in data:
            kwargs['model_version'] = data['model_version']
        return cls(**kwargs)

@dataclass
class ResponseContentPart:
    type: str = ""
    text: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ResponseContentPart:
        kwargs: dict[str, Any] = {}
        if 'type' in data:
            kwargs['type'] = data['type']
        if 'text' in data:
            kwargs['text'] = data['text']
        return cls(**kwargs)

@dataclass
class ResponseOutputItem:
    id: str = ""
    type: str = ""
    status: str = ""
    role: str = ""
    content: list[ResponseContentPart] = field(default_factory=list)

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ResponseOutputItem:
        kwargs: dict[str, Any] = {}
        if 'id' in data:
            kwargs['id'] = data['id']
        if 'type' in data:
            kwargs['type'] = data['type']
        if 'status' in data:
            kwargs['status'] = data['status']
        if 'role' in data:
            kwargs['role'] = data['role']
        if 'content' in data:
            kwargs['content'] = data['content']
        return cls(**kwargs)

@dataclass
class ResponseUsage:
    input_tokens: int = 0
    output_tokens: int = 0
    total_tokens: int = 0

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ResponseUsage:
        kwargs: dict[str, Any] = {}
        if 'input_tokens' in data:
            kwargs['input_tokens'] = data['input_tokens']
        if 'output_tokens' in data:
            kwargs['output_tokens'] = data['output_tokens']
        if 'total_tokens' in data:
            kwargs['total_tokens'] = data['total_tokens']
        return cls(**kwargs)

@dataclass
class CreateResponseRequest:
    model: str = ""
    input: str = ""
    stream: bool | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CreateResponseRequest:
        kwargs: dict[str, Any] = {}
        if 'model' in data:
            kwargs['model'] = data['model']
        if 'input' in data:
            kwargs['input'] = data['input']
        if 'stream' in data:
            kwargs['stream'] = data['stream']
        return cls(**kwargs)

@dataclass
class CreateResponseResponse:
    id: str = ""
    object: str = ""
    created_at: int = 0
    status: str = ""
    model: str = ""
    output: list[ResponseOutputItem] = field(default_factory=list)
    usage: ResponseUsage | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CreateResponseResponse:
        kwargs: dict[str, Any] = {}
        if 'id' in data:
            kwargs['id'] = data['id']
        if 'object' in data:
            kwargs['object'] = data['object']
        if 'created_at' in data:
            kwargs['created_at'] = data['created_at']
        if 'status' in data:
            kwargs['status'] = data['status']
        if 'model' in data:
            kwargs['model'] = data['model']
        if 'output' in data:
            kwargs['output'] = data['output']
        if 'usage' in data:
            kwargs['usage'] = data['usage']
        return cls(**kwargs)

@dataclass
class ModelSummary:
    id: str = ""
    object: str = ""
    created: int = 0
    owned_by: str = ""
    readiness: str | None = None
    missing: list[str] = field(default_factory=list)
    name: str | None = None
    business: str | None = None
    variant: str | None = None
    kind: str | None = None
    version: str | None = None
    can_share: bool | None = None
    capabilities: ModelCapabilities | None = None
    hardware: ModelHardwareTelemetry | None = None
    base_models: list[str] = field(default_factory=list)

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ModelSummary:
        kwargs: dict[str, Any] = {}
        if 'id' in data:
            kwargs['id'] = data['id']
        if 'object' in data:
            kwargs['object'] = data['object']
        if 'created' in data:
            kwargs['created'] = data['created']
        if 'owned_by' in data:
            kwargs['owned_by'] = data['owned_by']
        if 'readiness' in data:
            kwargs['readiness'] = data['readiness']
        if 'missing' in data:
            kwargs['missing'] = data['missing']
        if 'name' in data:
            kwargs['name'] = data['name']
        if 'business' in data:
            kwargs['business'] = data['business']
        if 'variant' in data:
            kwargs['variant'] = data['variant']
        if 'kind' in data:
            kwargs['kind'] = data['kind']
        if 'version' in data:
            kwargs['version'] = data['version']
        if 'can_share' in data:
            kwargs['can_share'] = data['can_share']
        if 'capabilities' in data:
            kwargs['capabilities'] = data['capabilities']
        if 'hardware' in data:
            kwargs['hardware'] = data['hardware']
        if 'base_models' in data:
            kwargs['base_models'] = data['base_models']
        return cls(**kwargs)

@dataclass
class ListModelsRequest:
    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ListModelsRequest:
        kwargs: dict[str, Any] = {}
        return cls(**kwargs)

@dataclass
class ListModelsResponse:
    object: str = ""
    data: list[ModelSummary] = field(default_factory=list)

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ListModelsResponse:
        kwargs: dict[str, Any] = {}
        if 'object' in data:
            kwargs['object'] = data['object']
        if 'data' in data:
            kwargs['data'] = data['data']
        return cls(**kwargs)

@dataclass
class EmbeddingItem:
    object: str = ""
    index: int = 0
    embedding: list[float] = field(default_factory=list)

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> EmbeddingItem:
        kwargs: dict[str, Any] = {}
        if 'object' in data:
            kwargs['object'] = data['object']
        if 'index' in data:
            kwargs['index'] = data['index']
        if 'embedding' in data:
            kwargs['embedding'] = data['embedding']
        return cls(**kwargs)

@dataclass
class EmbeddingUsage:
    prompt_tokens: int = 0
    total_tokens: int = 0

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> EmbeddingUsage:
        kwargs: dict[str, Any] = {}
        if 'prompt_tokens' in data:
            kwargs['prompt_tokens'] = data['prompt_tokens']
        if 'total_tokens' in data:
            kwargs['total_tokens'] = data['total_tokens']
        return cls(**kwargs)

@dataclass
class CreateEmbeddingRequest:
    model: str = ""
    input: list[str] = field(default_factory=list)
    encoding_format: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CreateEmbeddingRequest:
        kwargs: dict[str, Any] = {}
        if 'model' in data:
            kwargs['model'] = data['model']
        if 'input' in data:
            kwargs['input'] = data['input']
        if 'encoding_format' in data:
            kwargs['encoding_format'] = data['encoding_format']
        return cls(**kwargs)

@dataclass
class CreateEmbeddingResponse:
    object: str = ""
    data: list[EmbeddingItem] = field(default_factory=list)
    model: str = ""
    usage: EmbeddingUsage | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CreateEmbeddingResponse:
        kwargs: dict[str, Any] = {}
        if 'object' in data:
            kwargs['object'] = data['object']
        if 'data' in data:
            kwargs['data'] = data['data']
        if 'model' in data:
            kwargs['model'] = data['model']
        if 'usage' in data:
            kwargs['usage'] = data['usage']
        return cls(**kwargs)

@dataclass
class RerankResult:
    index: int = 0
    relevance_score: float = 0.0

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RerankResult:
        kwargs: dict[str, Any] = {}
        if 'index' in data:
            kwargs['index'] = data['index']
        if 'relevance_score' in data:
            kwargs['relevance_score'] = data['relevance_score']
        return cls(**kwargs)

@dataclass
class RerankRequest:
    model: str = ""
    query: str = ""
    documents: list[str] = field(default_factory=list)
    top_n: int | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RerankRequest:
        kwargs: dict[str, Any] = {}
        if 'model' in data:
            kwargs['model'] = data['model']
        if 'query' in data:
            kwargs['query'] = data['query']
        if 'documents' in data:
            kwargs['documents'] = data['documents']
        if 'top_n' in data:
            kwargs['top_n'] = data['top_n']
        return cls(**kwargs)

@dataclass
class RerankResponse:
    model: str = ""
    results: list[RerankResult] = field(default_factory=list)

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RerankResponse:
        kwargs: dict[str, Any] = {}
        if 'model' in data:
            kwargs['model'] = data['model']
        if 'results' in data:
            kwargs['results'] = data['results']
        return cls(**kwargs)

@dataclass
class SubmitFeedbackRequest:
    completion_id: str = ""
    model_version: str = ""
    rating: FeedbackRating = FeedbackRating(0)
    training_consent: bool = False
    reason: str | None = None
    corrected_answer: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> SubmitFeedbackRequest:
        kwargs: dict[str, Any] = {}
        if 'completion_id' in data:
            kwargs['completion_id'] = data['completion_id']
        if 'model_version' in data:
            kwargs['model_version'] = data['model_version']
        if 'rating' in data:
            kwargs['rating'] = data['rating']
        if 'training_consent' in data:
            kwargs['training_consent'] = data['training_consent']
        if 'reason' in data:
            kwargs['reason'] = data['reason']
        if 'corrected_answer' in data:
            kwargs['corrected_answer'] = data['corrected_answer']
        return cls(**kwargs)

@dataclass
class SubmitFeedbackResponse:
    completion_id: str = ""
    rating: FeedbackRating = FeedbackRating(0)
    training_consent: bool = False

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> SubmitFeedbackResponse:
        kwargs: dict[str, Any] = {}
        if 'completion_id' in data:
            kwargs['completion_id'] = data['completion_id']
        if 'rating' in data:
            kwargs['rating'] = data['rating']
        if 'training_consent' in data:
            kwargs['training_consent'] = data['training_consent']
        return cls(**kwargs)

@dataclass
class McpJsonRpcError:
    code: int = 0
    message: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> McpJsonRpcError:
        kwargs: dict[str, Any] = {}
        if 'code' in data:
            kwargs['code'] = data['code']
        if 'message' in data:
            kwargs['message'] = data['message']
        return cls(**kwargs)

@dataclass
class CallMcpRequest:
    jsonrpc: str = ""
    id: str | None = None
    method: str = ""
    params_json: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CallMcpRequest:
        kwargs: dict[str, Any] = {}
        if 'jsonrpc' in data:
            kwargs['jsonrpc'] = data['jsonrpc']
        if 'id' in data:
            kwargs['id'] = data['id']
        if 'method' in data:
            kwargs['method'] = data['method']
        if 'params_json' in data:
            kwargs['params_json'] = data['params_json']
        return cls(**kwargs)

@dataclass
class CallMcpResponse:
    jsonrpc: str = ""
    id: str | None = None
    result_json: str | None = None
    error: McpJsonRpcError | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CallMcpResponse:
        kwargs: dict[str, Any] = {}
        if 'jsonrpc' in data:
            kwargs['jsonrpc'] = data['jsonrpc']
        if 'id' in data:
            kwargs['id'] = data['id']
        if 'result_json' in data:
            kwargs['result_json'] = data['result_json']
        if 'error' in data:
            kwargs['error'] = data['error']
        return cls(**kwargs)

@dataclass
class PluginPartCount:
    kind: str = ""
    count: int = 0

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> PluginPartCount:
        kwargs: dict[str, Any] = {}
        if 'kind' in data:
            kwargs['kind'] = data['kind']
        if 'count' in data:
            kwargs['count'] = data['count']
        return cls(**kwargs)

@dataclass
class PluginUsageQuota:
    state: str = ""
    used: int | None = None
    limit: int | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> PluginUsageQuota:
        kwargs: dict[str, Any] = {}
        if 'state' in data:
            kwargs['state'] = data['state']
        if 'used' in data:
            kwargs['used'] = data['used']
        if 'limit' in data:
            kwargs['limit'] = data['limit']
        return cls(**kwargs)

@dataclass
class PluginSummary:
    id: str = ""
    org_id: str = ""
    owner_id: str | None = None
    name: str = ""
    kind: str = ""
    visibility: str = ""
    state: str = ""
    approval_state: str = ""
    picture_ref: str | None = None
    part_counts: list[PluginPartCount] = field(default_factory=list)
    created_at: str = ""
    updated_at: str = ""
    source_listing_id: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> PluginSummary:
        kwargs: dict[str, Any] = {}
        if 'id' in data:
            kwargs['id'] = data['id']
        if 'org_id' in data:
            kwargs['org_id'] = data['org_id']
        if 'owner_id' in data:
            kwargs['owner_id'] = data['owner_id']
        if 'name' in data:
            kwargs['name'] = data['name']
        if 'kind' in data:
            kwargs['kind'] = data['kind']
        if 'visibility' in data:
            kwargs['visibility'] = data['visibility']
        if 'state' in data:
            kwargs['state'] = data['state']
        if 'approval_state' in data:
            kwargs['approval_state'] = data['approval_state']
        if 'picture_ref' in data:
            kwargs['picture_ref'] = data['picture_ref']
        if 'part_counts' in data:
            kwargs['part_counts'] = data['part_counts']
        if 'created_at' in data:
            kwargs['created_at'] = data['created_at']
        if 'updated_at' in data:
            kwargs['updated_at'] = data['updated_at']
        if 'source_listing_id' in data:
            kwargs['source_listing_id'] = data['source_listing_id']
        return cls(**kwargs)

@dataclass
class ListPluginsRequest:
    tab: PluginTab = PluginTab(0)
    limit: int | None = None
    cursor: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ListPluginsRequest:
        kwargs: dict[str, Any] = {}
        if 'tab' in data:
            kwargs['tab'] = data['tab']
        if 'limit' in data:
            kwargs['limit'] = data['limit']
        if 'cursor' in data:
            kwargs['cursor'] = data['cursor']
        return cls(**kwargs)

@dataclass
class ListPluginsResponse:
    items: list[PluginSummary] = field(default_factory=list)
    next_cursor: str | None = None
    company_corpo_usage: PluginUsageQuota | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ListPluginsResponse:
        kwargs: dict[str, Any] = {}
        if 'items' in data:
            kwargs['items'] = data['items']
        if 'next_cursor' in data:
            kwargs['next_cursor'] = data['next_cursor']
        if 'company_corpo_usage' in data:
            kwargs['company_corpo_usage'] = data['company_corpo_usage']
        return cls(**kwargs)

@dataclass
class GetPluginRequest:
    plugin_id: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GetPluginRequest:
        kwargs: dict[str, Any] = {}
        if 'plugin_id' in data:
            kwargs['plugin_id'] = data['plugin_id']
        return cls(**kwargs)

@dataclass
class GetPluginResponse:
    id: str = ""
    org_id: str = ""
    owner_id: str | None = None
    name: str = ""
    kind: str = ""
    visibility: str = ""
    state: str = ""
    approval_state: str = ""
    picture_ref: str | None = None
    part_counts: list[PluginPartCount] = field(default_factory=list)
    created_at: str = ""
    updated_at: str = ""
    tree_json: str = ""
    source_listing_id: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GetPluginResponse:
        kwargs: dict[str, Any] = {}
        if 'id' in data:
            kwargs['id'] = data['id']
        if 'org_id' in data:
            kwargs['org_id'] = data['org_id']
        if 'owner_id' in data:
            kwargs['owner_id'] = data['owner_id']
        if 'name' in data:
            kwargs['name'] = data['name']
        if 'kind' in data:
            kwargs['kind'] = data['kind']
        if 'visibility' in data:
            kwargs['visibility'] = data['visibility']
        if 'state' in data:
            kwargs['state'] = data['state']
        if 'approval_state' in data:
            kwargs['approval_state'] = data['approval_state']
        if 'picture_ref' in data:
            kwargs['picture_ref'] = data['picture_ref']
        if 'part_counts' in data:
            kwargs['part_counts'] = data['part_counts']
        if 'created_at' in data:
            kwargs['created_at'] = data['created_at']
        if 'updated_at' in data:
            kwargs['updated_at'] = data['updated_at']
        if 'tree_json' in data:
            kwargs['tree_json'] = data['tree_json']
        if 'source_listing_id' in data:
            kwargs['source_listing_id'] = data['source_listing_id']
        return cls(**kwargs)

@dataclass
class OnboardingBaseModel:
    id: str = ""
    name: str = ""
    family: str = ""
    icon_key: str = ""
    param_billions: float = 0.0
    context_tokens: int = 0
    license: str = ""
    modality: str = ""
    supported_kinds: list[str] = field(default_factory=list)
    min_run_vram_gb: int = 0
    min_train_vram_gb: int = 0
    recommended: bool = False
    recommendation_reason: str | None = None
    cost_tier: str = ""
    summary: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> OnboardingBaseModel:
        kwargs: dict[str, Any] = {}
        if 'id' in data:
            kwargs['id'] = data['id']
        if 'name' in data:
            kwargs['name'] = data['name']
        if 'family' in data:
            kwargs['family'] = data['family']
        if 'icon_key' in data:
            kwargs['icon_key'] = data['icon_key']
        if 'param_billions' in data:
            kwargs['param_billions'] = data['param_billions']
        if 'context_tokens' in data:
            kwargs['context_tokens'] = data['context_tokens']
        if 'license' in data:
            kwargs['license'] = data['license']
        if 'modality' in data:
            kwargs['modality'] = data['modality']
        if 'supported_kinds' in data:
            kwargs['supported_kinds'] = data['supported_kinds']
        if 'min_run_vram_gb' in data:
            kwargs['min_run_vram_gb'] = data['min_run_vram_gb']
        if 'min_train_vram_gb' in data:
            kwargs['min_train_vram_gb'] = data['min_train_vram_gb']
        if 'recommended' in data:
            kwargs['recommended'] = data['recommended']
        if 'recommendation_reason' in data:
            kwargs['recommendation_reason'] = data['recommendation_reason']
        if 'cost_tier' in data:
            kwargs['cost_tier'] = data['cost_tier']
        if 'summary' in data:
            kwargs['summary'] = data['summary']
        return cls(**kwargs)

@dataclass
class ListOnboardingBaseModelsRequest:
    kinds: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ListOnboardingBaseModelsRequest:
        kwargs: dict[str, Any] = {}
        if 'kinds' in data:
            kwargs['kinds'] = data['kinds']
        return cls(**kwargs)

@dataclass
class ListOnboardingBaseModelsResponse:
    object: str = ""
    selected_kinds: list[str] = field(default_factory=list)
    recommended_model_id: str = ""
    recommendation_summary: str = ""
    models: list[OnboardingBaseModel] = field(default_factory=list)

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ListOnboardingBaseModelsResponse:
        kwargs: dict[str, Any] = {}
        if 'object' in data:
            kwargs['object'] = data['object']
        if 'selected_kinds' in data:
            kwargs['selected_kinds'] = data['selected_kinds']
        if 'recommended_model_id' in data:
            kwargs['recommended_model_id'] = data['recommended_model_id']
        if 'recommendation_summary' in data:
            kwargs['recommendation_summary'] = data['recommendation_summary']
        if 'models' in data:
            kwargs['models'] = data['models']
        return cls(**kwargs)

@dataclass
class StartOnboardingModelCreationRequest:
    request_id: str = ""
    expected_first_visit_revision: int = 0
    expected_quote_id: str = ""
    model_name: str | None = None
    base_model_id: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> StartOnboardingModelCreationRequest:
        kwargs: dict[str, Any] = {}
        if 'request_id' in data:
            kwargs['request_id'] = data['request_id']
        if 'expected_first_visit_revision' in data:
            kwargs['expected_first_visit_revision'] = data['expected_first_visit_revision']
        if 'expected_quote_id' in data:
            kwargs['expected_quote_id'] = data['expected_quote_id']
        if 'model_name' in data:
            kwargs['model_name'] = data['model_name']
        if 'base_model_id' in data:
            kwargs['base_model_id'] = data['base_model_id']
        return cls(**kwargs)

@dataclass
class StartOnboardingModelCreationResponse:
    object: str = ""
    creation_id: str = ""
    org_id: str = ""
    request_id: str = ""
    operation: str = ""
    prior_revision: int | None = None
    first_visit_revision: int = 0
    quote_id: str = ""
    revision: int = 0
    attempt: int = 0
    recorded_at: int = 0
    base_model_id: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> StartOnboardingModelCreationResponse:
        kwargs: dict[str, Any] = {}
        if 'object' in data:
            kwargs['object'] = data['object']
        if 'creation_id' in data:
            kwargs['creation_id'] = data['creation_id']
        if 'org_id' in data:
            kwargs['org_id'] = data['org_id']
        if 'request_id' in data:
            kwargs['request_id'] = data['request_id']
        if 'operation' in data:
            kwargs['operation'] = data['operation']
        if 'prior_revision' in data:
            kwargs['prior_revision'] = data['prior_revision']
        if 'first_visit_revision' in data:
            kwargs['first_visit_revision'] = data['first_visit_revision']
        if 'quote_id' in data:
            kwargs['quote_id'] = data['quote_id']
        if 'revision' in data:
            kwargs['revision'] = data['revision']
        if 'attempt' in data:
            kwargs['attempt'] = data['attempt']
        if 'recorded_at' in data:
            kwargs['recorded_at'] = data['recorded_at']
        if 'base_model_id' in data:
            kwargs['base_model_id'] = data['base_model_id']
        return cls(**kwargs)

@dataclass
class PluginOauthProviderInfo:
    slug: PluginOauthProvider = PluginOauthProvider(0)
    name: str = ""
    configured: bool = False
    callback_url: str = ""
    scopes: list[str] = field(default_factory=list)

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> PluginOauthProviderInfo:
        kwargs: dict[str, Any] = {}
        if 'slug' in data:
            kwargs['slug'] = data['slug']
        if 'name' in data:
            kwargs['name'] = data['name']
        if 'configured' in data:
            kwargs['configured'] = data['configured']
        if 'callback_url' in data:
            kwargs['callback_url'] = data['callback_url']
        if 'scopes' in data:
            kwargs['scopes'] = data['scopes']
        return cls(**kwargs)

@dataclass
class ListPluginOauthProvidersRequest:
    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ListPluginOauthProvidersRequest:
        kwargs: dict[str, Any] = {}
        return cls(**kwargs)

@dataclass
class ListPluginOauthProvidersResponse:
    providers: list[PluginOauthProviderInfo] = field(default_factory=list)

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ListPluginOauthProvidersResponse:
        kwargs: dict[str, Any] = {}
        if 'providers' in data:
            kwargs['providers'] = data['providers']
        return cls(**kwargs)

@dataclass
class StartPluginOauthRequest:
    provider: PluginOauthProvider = PluginOauthProvider(0)
    redirect_uri: str = ""
    account_label: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> StartPluginOauthRequest:
        kwargs: dict[str, Any] = {}
        if 'provider' in data:
            kwargs['provider'] = data['provider']
        if 'redirect_uri' in data:
            kwargs['redirect_uri'] = data['redirect_uri']
        if 'account_label' in data:
            kwargs['account_label'] = data['account_label']
        return cls(**kwargs)

@dataclass
class StartPluginOauthResponse:
    authorize_url: str = ""
    state: str = ""
    expires_in_secs: int = 0

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> StartPluginOauthResponse:
        kwargs: dict[str, Any] = {}
        if 'authorize_url' in data:
            kwargs['authorize_url'] = data['authorize_url']
        if 'state' in data:
            kwargs['state'] = data['state']
        if 'expires_in_secs' in data:
            kwargs['expires_in_secs'] = data['expires_in_secs']
        return cls(**kwargs)

@dataclass
class HandlePluginOauthCallbackRequest:
    provider: PluginOauthProvider = PluginOauthProvider(0)
    state: str = ""
    code: str | None = None
    error: str | None = None
    error_description: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> HandlePluginOauthCallbackRequest:
        kwargs: dict[str, Any] = {}
        if 'provider' in data:
            kwargs['provider'] = data['provider']
        if 'state' in data:
            kwargs['state'] = data['state']
        if 'code' in data:
            kwargs['code'] = data['code']
        if 'error' in data:
            kwargs['error'] = data['error']
        if 'error_description' in data:
            kwargs['error_description'] = data['error_description']
        return cls(**kwargs)

@dataclass
class HandlePluginOauthCallbackResponse:
    location: str = ""
    provider: PluginOauthProvider = PluginOauthProvider(0)
    handoff_code: str | None = None
    account: str | None = None
    error: str | None = None
    account_email: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> HandlePluginOauthCallbackResponse:
        kwargs: dict[str, Any] = {}
        if 'location' in data:
            kwargs['location'] = data['location']
        if 'provider' in data:
            kwargs['provider'] = data['provider']
        if 'handoff_code' in data:
            kwargs['handoff_code'] = data['handoff_code']
        if 'account' in data:
            kwargs['account'] = data['account']
        if 'error' in data:
            kwargs['error'] = data['error']
        if 'account_email' in data:
            kwargs['account_email'] = data['account_email']
        return cls(**kwargs)

@dataclass
class ExchangePluginOauthHandoffRequest:
    handoff_code: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ExchangePluginOauthHandoffRequest:
        kwargs: dict[str, Any] = {}
        if 'handoff_code' in data:
            kwargs['handoff_code'] = data['handoff_code']
        return cls(**kwargs)

@dataclass
class ExchangePluginOauthHandoffResponse:
    provider: PluginOauthProvider = PluginOauthProvider(0)
    access_token: str = ""
    refresh_token: str | None = None
    expires_in_secs: int | None = None
    scope: str | None = None
    account_label: str = ""
    account_email: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ExchangePluginOauthHandoffResponse:
        kwargs: dict[str, Any] = {}
        if 'provider' in data:
            kwargs['provider'] = data['provider']
        if 'access_token' in data:
            kwargs['access_token'] = data['access_token']
        if 'refresh_token' in data:
            kwargs['refresh_token'] = data['refresh_token']
        if 'expires_in_secs' in data:
            kwargs['expires_in_secs'] = data['expires_in_secs']
        if 'scope' in data:
            kwargs['scope'] = data['scope']
        if 'account_label' in data:
            kwargs['account_label'] = data['account_label']
        if 'account_email' in data:
            kwargs['account_email'] = data['account_email']
        return cls(**kwargs)

@dataclass
class ExchangePluginOauthProviderHandoffRequest:
    provider: PluginOauthProvider = PluginOauthProvider(0)
    handoff_code: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ExchangePluginOauthProviderHandoffRequest:
        kwargs: dict[str, Any] = {}
        if 'provider' in data:
            kwargs['provider'] = data['provider']
        if 'handoff_code' in data:
            kwargs['handoff_code'] = data['handoff_code']
        return cls(**kwargs)

@dataclass
class ExchangePluginOauthProviderHandoffResponse:
    provider: PluginOauthProvider = PluginOauthProvider(0)
    access_token: str = ""
    refresh_token: str | None = None
    expires_in_secs: int | None = None
    scope: str | None = None
    account_label: str = ""
    account_email: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ExchangePluginOauthProviderHandoffResponse:
        kwargs: dict[str, Any] = {}
        if 'provider' in data:
            kwargs['provider'] = data['provider']
        if 'access_token' in data:
            kwargs['access_token'] = data['access_token']
        if 'refresh_token' in data:
            kwargs['refresh_token'] = data['refresh_token']
        if 'expires_in_secs' in data:
            kwargs['expires_in_secs'] = data['expires_in_secs']
        if 'scope' in data:
            kwargs['scope'] = data['scope']
        if 'account_label' in data:
            kwargs['account_label'] = data['account_label']
        if 'account_email' in data:
            kwargs['account_email'] = data['account_email']
        return cls(**kwargs)

@dataclass
class RefreshPluginOauthTokenRequest:
    provider: PluginOauthProvider = PluginOauthProvider(0)
    refresh_token: str = ""
    account_email: str | None = None
    account_label: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RefreshPluginOauthTokenRequest:
        kwargs: dict[str, Any] = {}
        if 'provider' in data:
            kwargs['provider'] = data['provider']
        if 'refresh_token' in data:
            kwargs['refresh_token'] = data['refresh_token']
        if 'account_email' in data:
            kwargs['account_email'] = data['account_email']
        if 'account_label' in data:
            kwargs['account_label'] = data['account_label']
        return cls(**kwargs)

@dataclass
class RefreshPluginOauthTokenResponse:
    access_token: str = ""
    refresh_token: str | None = None
    expires_in_secs: int | None = None
    scope: str | None = None
    account_email: str | None = None
    account_label: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RefreshPluginOauthTokenResponse:
        kwargs: dict[str, Any] = {}
        if 'access_token' in data:
            kwargs['access_token'] = data['access_token']
        if 'refresh_token' in data:
            kwargs['refresh_token'] = data['refresh_token']
        if 'expires_in_secs' in data:
            kwargs['expires_in_secs'] = data['expires_in_secs']
        if 'scope' in data:
            kwargs['scope'] = data['scope']
        if 'account_email' in data:
            kwargs['account_email'] = data['account_email']
        if 'account_label' in data:
            kwargs['account_label'] = data['account_label']
        return cls(**kwargs)

@dataclass
class UploadDocumentRequest:
    text: str = ""
    source: str = ""
    consent_ref: str = ""
    lineage_ref: str = ""
    sharing: SharingDisposition = SharingDisposition(0)
    sharing_reason: str = ""
    source_url: str | None = None
    collected_at: str | None = None
    tool: str | None = None
    surface: str | None = None
    content_hash: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> UploadDocumentRequest:
        kwargs: dict[str, Any] = {}
        if 'text' in data:
            kwargs['text'] = data['text']
        if 'source' in data:
            kwargs['source'] = data['source']
        if 'consent_ref' in data:
            kwargs['consent_ref'] = data['consent_ref']
        if 'lineage_ref' in data:
            kwargs['lineage_ref'] = data['lineage_ref']
        if 'sharing' in data:
            kwargs['sharing'] = data['sharing']
        if 'sharing_reason' in data:
            kwargs['sharing_reason'] = data['sharing_reason']
        if 'source_url' in data:
            kwargs['source_url'] = data['source_url']
        if 'collected_at' in data:
            kwargs['collected_at'] = data['collected_at']
        if 'tool' in data:
            kwargs['tool'] = data['tool']
        if 'surface' in data:
            kwargs['surface'] = data['surface']
        if 'content_hash' in data:
            kwargs['content_hash'] = data['content_hash']
        return cls(**kwargs)

@dataclass
class UploadDocumentResponse:
    id: str = ""
    org: str = ""
    state: str = ""
    consent_ref: str = ""
    lineage_ref: str = ""
    source_url: str | None = None
    collected_at: str | None = None
    tool: str | None = None
    surface: str | None = None
    content_hash: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> UploadDocumentResponse:
        kwargs: dict[str, Any] = {}
        if 'id' in data:
            kwargs['id'] = data['id']
        if 'org' in data:
            kwargs['org'] = data['org']
        if 'state' in data:
            kwargs['state'] = data['state']
        if 'consent_ref' in data:
            kwargs['consent_ref'] = data['consent_ref']
        if 'lineage_ref' in data:
            kwargs['lineage_ref'] = data['lineage_ref']
        if 'source_url' in data:
            kwargs['source_url'] = data['source_url']
        if 'collected_at' in data:
            kwargs['collected_at'] = data['collected_at']
        if 'tool' in data:
            kwargs['tool'] = data['tool']
        if 'surface' in data:
            kwargs['surface'] = data['surface']
        if 'content_hash' in data:
            kwargs['content_hash'] = data['content_hash']
        return cls(**kwargs)

@dataclass
class GetDocumentRequest:
    id: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GetDocumentRequest:
        kwargs: dict[str, Any] = {}
        if 'id' in data:
            kwargs['id'] = data['id']
        return cls(**kwargs)

@dataclass
class GetDocumentResponse:
    text: str = ""
    source: str = ""
    consent_ref: str = ""
    lineage_ref: str = ""
    source_url: str | None = None
    collected_at: str | None = None
    tool: str | None = None
    surface: str | None = None
    content_hash: str | None = None
    sharing: SharingDisposition = SharingDisposition(0)
    sharing_reason: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GetDocumentResponse:
        kwargs: dict[str, Any] = {}
        if 'text' in data:
            kwargs['text'] = data['text']
        if 'source' in data:
            kwargs['source'] = data['source']
        if 'consent_ref' in data:
            kwargs['consent_ref'] = data['consent_ref']
        if 'lineage_ref' in data:
            kwargs['lineage_ref'] = data['lineage_ref']
        if 'source_url' in data:
            kwargs['source_url'] = data['source_url']
        if 'collected_at' in data:
            kwargs['collected_at'] = data['collected_at']
        if 'tool' in data:
            kwargs['tool'] = data['tool']
        if 'surface' in data:
            kwargs['surface'] = data['surface']
        if 'content_hash' in data:
            kwargs['content_hash'] = data['content_hash']
        if 'sharing' in data:
            kwargs['sharing'] = data['sharing']
        if 'sharing_reason' in data:
            kwargs['sharing_reason'] = data['sharing_reason']
        return cls(**kwargs)

@dataclass
class DeleteDocumentRequest:
    id: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> DeleteDocumentRequest:
        kwargs: dict[str, Any] = {}
        if 'id' in data:
            kwargs['id'] = data['id']
        return cls(**kwargs)

@dataclass
class DeleteDocumentResponse:
    id: str = ""
    state: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> DeleteDocumentResponse:
        kwargs: dict[str, Any] = {}
        if 'id' in data:
            kwargs['id'] = data['id']
        if 'state' in data:
            kwargs['state'] = data['state']
        return cls(**kwargs)

@dataclass
class IndexDocumentRequest:
    id: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> IndexDocumentRequest:
        kwargs: dict[str, Any] = {}
        if 'id' in data:
            kwargs['id'] = data['id']
        return cls(**kwargs)

@dataclass
class IndexDocumentResponse:
    id: str = ""
    state: str = ""
    version: int = 0
    memory_id: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> IndexDocumentResponse:
        kwargs: dict[str, Any] = {}
        if 'id' in data:
            kwargs['id'] = data['id']
        if 'state' in data:
            kwargs['state'] = data['state']
        if 'version' in data:
            kwargs['version'] = data['version']
        if 'memory_id' in data:
            kwargs['memory_id'] = data['memory_id']
        return cls(**kwargs)

@dataclass
class UnitVersionRef:
    unit_id: str = ""
    version: int = 0
    content_sha256: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> UnitVersionRef:
        kwargs: dict[str, Any] = {}
        if 'unit_id' in data:
            kwargs['unit_id'] = data['unit_id']
        if 'version' in data:
            kwargs['version'] = data['version']
        if 'content_sha256' in data:
            kwargs['content_sha256'] = data['content_sha256']
        return cls(**kwargs)

@dataclass
class GroundingCitation:
    unit: UnitVersionRef | None = None
    source_id: str = ""
    source_url: str = ""
    collected_at: str = ""
    tool: str = ""
    surface: str = ""
    content_hash: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GroundingCitation:
        kwargs: dict[str, Any] = {}
        if 'unit' in data:
            kwargs['unit'] = data['unit']
        if 'source_id' in data:
            kwargs['source_id'] = data['source_id']
        if 'source_url' in data:
            kwargs['source_url'] = data['source_url']
        if 'collected_at' in data:
            kwargs['collected_at'] = data['collected_at']
        if 'tool' in data:
            kwargs['tool'] = data['tool']
        if 'surface' in data:
            kwargs['surface'] = data['surface']
        if 'content_hash' in data:
            kwargs['content_hash'] = data['content_hash']
        return cls(**kwargs)

@dataclass
class GroundingPassage:
    citation: GroundingCitation | None = None
    text: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GroundingPassage:
        kwargs: dict[str, Any] = {}
        if 'citation' in data:
            kwargs['citation'] = data['citation']
        if 'text' in data:
            kwargs['text'] = data['text']
        return cls(**kwargs)

@dataclass
class QuerySnapshot:
    snapshot_id: str = ""
    grant_revision: int = 0
    resource_revision: int = 0
    units: list[UnitVersionRef] = field(default_factory=list)
    created_at: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> QuerySnapshot:
        kwargs: dict[str, Any] = {}
        if 'snapshot_id' in data:
            kwargs['snapshot_id'] = data['snapshot_id']
        if 'grant_revision' in data:
            kwargs['grant_revision'] = data['grant_revision']
        if 'resource_revision' in data:
            kwargs['resource_revision'] = data['resource_revision']
        if 'units' in data:
            kwargs['units'] = data['units']
        if 'created_at' in data:
            kwargs['created_at'] = data['created_at']
        return cls(**kwargs)

@dataclass
class QueryRagRequest:
    question: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> QueryRagRequest:
        kwargs: dict[str, Any] = {}
        if 'question' in data:
            kwargs['question'] = data['question']
        return cls(**kwargs)

@dataclass
class QueryRagResponse:
    answer_kind: str = ""
    answer: str = ""
    passages: list[GroundingPassage] = field(default_factory=list)
    citations: list[GroundingCitation] = field(default_factory=list)
    snapshot: QuerySnapshot | None = None
    insufficient_evidence: bool = False
    limitations: list[str] = field(default_factory=list)

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> QueryRagResponse:
        kwargs: dict[str, Any] = {}
        if 'answer_kind' in data:
            kwargs['answer_kind'] = data['answer_kind']
        if 'answer' in data:
            kwargs['answer'] = data['answer']
        if 'passages' in data:
            kwargs['passages'] = data['passages']
        if 'citations' in data:
            kwargs['citations'] = data['citations']
        if 'snapshot' in data:
            kwargs['snapshot'] = data['snapshot']
        if 'insufficient_evidence' in data:
            kwargs['insufficient_evidence'] = data['insufficient_evidence']
        if 'limitations' in data:
            kwargs['limitations'] = data['limitations']
        return cls(**kwargs)

@dataclass
class TokenEvent:
    type: str = ""
    request_id: str = ""
    model: str = ""
    delta: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> TokenEvent:
        kwargs: dict[str, Any] = {}
        if 'type' in data:
            kwargs['type'] = data['type']
        if 'request_id' in data:
            kwargs['request_id'] = data['request_id']
        if 'model' in data:
            kwargs['model'] = data['model']
        if 'delta' in data:
            kwargs['delta'] = data['delta']
        return cls(**kwargs)

@dataclass
class InferenceProgressEvent:
    type: str = ""
    request_id: str = ""
    completed_tokens: int = 0
    status: InferenceProgressStatus = InferenceProgressStatus(0)

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> InferenceProgressEvent:
        kwargs: dict[str, Any] = {}
        if 'type' in data:
            kwargs['type'] = data['type']
        if 'request_id' in data:
            kwargs['request_id'] = data['request_id']
        if 'completed_tokens' in data:
            kwargs['completed_tokens'] = data['completed_tokens']
        if 'status' in data:
            kwargs['status'] = data['status']
        return cls(**kwargs)

@dataclass
class QueueEvent:
    type: str = ""
    pending: int = 0
    running: int = 0

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> QueueEvent:
        kwargs: dict[str, Any] = {}
        if 'type' in data:
            kwargs['type'] = data['type']
        if 'pending' in data:
            kwargs['pending'] = data['pending']
        if 'running' in data:
            kwargs['running'] = data['running']
        return cls(**kwargs)

@dataclass
class ModelLoadEvent:
    type: str = ""
    model: str = ""
    status: ModelLoadStatus = ModelLoadStatus(0)

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ModelLoadEvent:
        kwargs: dict[str, Any] = {}
        if 'type' in data:
            kwargs['type'] = data['type']
        if 'model' in data:
            kwargs['model'] = data['model']
        if 'status' in data:
            kwargs['status'] = data['status']
        return cls(**kwargs)

@dataclass
class TrainingRunEvent:
    type: str = ""
    run_id: str = ""
    status: TrainingRunStatus = TrainingRunStatus(0)
    progress: float = 0.0

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> TrainingRunEvent:
        kwargs: dict[str, Any] = {}
        if 'type' in data:
            kwargs['type'] = data['type']
        if 'run_id' in data:
            kwargs['run_id'] = data['run_id']
        if 'status' in data:
            kwargs['status'] = data['status']
        if 'progress' in data:
            kwargs['progress'] = data['progress']
        return cls(**kwargs)

@dataclass
class GpuMachineStartEvent:
    type: str = ""
    status: GpuMachineStartStatus = GpuMachineStartStatus(0)
    actor_id: str = ""
    occurred_epoch: int = 0
    machine_id: str | None = None
    action_id: int | None = None
    reason: str = ""
    cost_estimate_microusd: int | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GpuMachineStartEvent:
        kwargs: dict[str, Any] = {}
        if 'type' in data:
            kwargs['type'] = data['type']
        if 'status' in data:
            kwargs['status'] = data['status']
        if 'actor_id' in data:
            kwargs['actor_id'] = data['actor_id']
        if 'occurred_epoch' in data:
            kwargs['occurred_epoch'] = data['occurred_epoch']
        if 'machine_id' in data:
            kwargs['machine_id'] = data['machine_id']
        if 'action_id' in data:
            kwargs['action_id'] = data['action_id']
        if 'reason' in data:
            kwargs['reason'] = data['reason']
        if 'cost_estimate_microusd' in data:
            kwargs['cost_estimate_microusd'] = data['cost_estimate_microusd']
        return cls(**kwargs)

@dataclass
class GpuMachineStopEvent:
    type: str = ""
    status: GpuMachineStopStatus = GpuMachineStopStatus(0)
    actor_id: str = ""
    occurred_epoch: int = 0
    machine_id: str | None = None
    action_id: int | None = None
    reason: str = ""
    cost_estimate_microusd: int | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GpuMachineStopEvent:
        kwargs: dict[str, Any] = {}
        if 'type' in data:
            kwargs['type'] = data['type']
        if 'status' in data:
            kwargs['status'] = data['status']
        if 'actor_id' in data:
            kwargs['actor_id'] = data['actor_id']
        if 'occurred_epoch' in data:
            kwargs['occurred_epoch'] = data['occurred_epoch']
        if 'machine_id' in data:
            kwargs['machine_id'] = data['machine_id']
        if 'action_id' in data:
            kwargs['action_id'] = data['action_id']
        if 'reason' in data:
            kwargs['reason'] = data['reason']
        if 'cost_estimate_microusd' in data:
            kwargs['cost_estimate_microusd'] = data['cost_estimate_microusd']
        return cls(**kwargs)

@dataclass
class GpuMachineSwitchEvent:
    type: str = ""
    status: GpuMachineSwitchStatus = GpuMachineSwitchStatus(0)
    actor_id: str = ""
    occurred_epoch: int = 0
    machine_id: str | None = None
    action_id: int | None = None
    reason: str = ""
    cost_estimate_microusd: int | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GpuMachineSwitchEvent:
        kwargs: dict[str, Any] = {}
        if 'type' in data:
            kwargs['type'] = data['type']
        if 'status' in data:
            kwargs['status'] = data['status']
        if 'actor_id' in data:
            kwargs['actor_id'] = data['actor_id']
        if 'occurred_epoch' in data:
            kwargs['occurred_epoch'] = data['occurred_epoch']
        if 'machine_id' in data:
            kwargs['machine_id'] = data['machine_id']
        if 'action_id' in data:
            kwargs['action_id'] = data['action_id']
        if 'reason' in data:
            kwargs['reason'] = data['reason']
        if 'cost_estimate_microusd' in data:
            kwargs['cost_estimate_microusd'] = data['cost_estimate_microusd']
        return cls(**kwargs)

@dataclass
class GpuMachineRefusedEvent:
    type: str = ""
    status: GpuMachineRefusedStatus = GpuMachineRefusedStatus(0)
    actor_id: str = ""
    occurred_epoch: int = 0
    machine_id: str | None = None
    action_id: int | None = None
    reason: str = ""
    cost_estimate_microusd: int | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GpuMachineRefusedEvent:
        kwargs: dict[str, Any] = {}
        if 'type' in data:
            kwargs['type'] = data['type']
        if 'status' in data:
            kwargs['status'] = data['status']
        if 'actor_id' in data:
            kwargs['actor_id'] = data['actor_id']
        if 'occurred_epoch' in data:
            kwargs['occurred_epoch'] = data['occurred_epoch']
        if 'machine_id' in data:
            kwargs['machine_id'] = data['machine_id']
        if 'action_id' in data:
            kwargs['action_id'] = data['action_id']
        if 'reason' in data:
            kwargs['reason'] = data['reason']
        if 'cost_estimate_microusd' in data:
            kwargs['cost_estimate_microusd'] = data['cost_estimate_microusd']
        return cls(**kwargs)

@dataclass
class DeviceRelayReadyEvent:
    type: str = ""
    device_id: str = ""
    envelope_id: str = ""
    from_device_id: str = ""
    bot_id: str = ""
    pending_count: int = 0
    occurred_epoch: int = 0

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> DeviceRelayReadyEvent:
        kwargs: dict[str, Any] = {}
        if 'type' in data:
            kwargs['type'] = data['type']
        if 'device_id' in data:
            kwargs['device_id'] = data['device_id']
        if 'envelope_id' in data:
            kwargs['envelope_id'] = data['envelope_id']
        if 'from_device_id' in data:
            kwargs['from_device_id'] = data['from_device_id']
        if 'bot_id' in data:
            kwargs['bot_id'] = data['bot_id']
        if 'pending_count' in data:
            kwargs['pending_count'] = data['pending_count']
        if 'occurred_epoch' in data:
            kwargs['occurred_epoch'] = data['occurred_epoch']
        return cls(**kwargs)

@dataclass
class EventEnvelope:
    org_id: str = ""
    sequence: int = 0
    token: TokenEvent | None = None
    inference_progress: InferenceProgressEvent | None = None
    queue: QueueEvent | None = None
    model_load: ModelLoadEvent | None = None
    training_run: TrainingRunEvent | None = None
    gpu_machine_start: GpuMachineStartEvent | None = None
    gpu_machine_stop: GpuMachineStopEvent | None = None
    gpu_machine_switch: GpuMachineSwitchEvent | None = None
    gpu_machine_refused: GpuMachineRefusedEvent | None = None
    device_relay_ready: DeviceRelayReadyEvent | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> EventEnvelope:
        kwargs: dict[str, Any] = {}
        if 'org_id' in data:
            kwargs['org_id'] = data['org_id']
        if 'sequence' in data:
            kwargs['sequence'] = data['sequence']
        if 'token' in data:
            kwargs['token'] = data['token']
        if 'inference_progress' in data:
            kwargs['inference_progress'] = data['inference_progress']
        if 'queue' in data:
            kwargs['queue'] = data['queue']
        if 'model_load' in data:
            kwargs['model_load'] = data['model_load']
        if 'training_run' in data:
            kwargs['training_run'] = data['training_run']
        if 'gpu_machine_start' in data:
            kwargs['gpu_machine_start'] = data['gpu_machine_start']
        if 'gpu_machine_stop' in data:
            kwargs['gpu_machine_stop'] = data['gpu_machine_stop']
        if 'gpu_machine_switch' in data:
            kwargs['gpu_machine_switch'] = data['gpu_machine_switch']
        if 'gpu_machine_refused' in data:
            kwargs['gpu_machine_refused'] = data['gpu_machine_refused']
        if 'device_relay_ready' in data:
            kwargs['device_relay_ready'] = data['device_relay_ready']
        return cls(**kwargs)

@dataclass
class RealtimeSubscribeRequest:
    type: str = ""
    channels: list[str] = field(default_factory=list)
    last_sequence: int | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RealtimeSubscribeRequest:
        kwargs: dict[str, Any] = {}
        if 'type' in data:
            kwargs['type'] = data['type']
        if 'channels' in data:
            kwargs['channels'] = data['channels']
        if 'last_sequence' in data:
            kwargs['last_sequence'] = data['last_sequence']
        return cls(**kwargs)

@dataclass
class RealtimeSubscribeAck:
    type: str = ""
    org_id: str = ""
    channels: list[str] = field(default_factory=list)
    current_sequence: int = 0

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RealtimeSubscribeAck:
        kwargs: dict[str, Any] = {}
        if 'type' in data:
            kwargs['type'] = data['type']
        if 'org_id' in data:
            kwargs['org_id'] = data['org_id']
        if 'channels' in data:
            kwargs['channels'] = data['channels']
        if 'current_sequence' in data:
            kwargs['current_sequence'] = data['current_sequence']
        return cls(**kwargs)

@dataclass
class RealtimeHeartbeat:
    type: str = ""
    server_epoch: int = 0
    interval_seconds: int = 0

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RealtimeHeartbeat:
        kwargs: dict[str, Any] = {}
        if 'type' in data:
            kwargs['type'] = data['type']
        if 'server_epoch' in data:
            kwargs['server_epoch'] = data['server_epoch']
        if 'interval_seconds' in data:
            kwargs['interval_seconds'] = data['interval_seconds']
        return cls(**kwargs)

@dataclass
class RealtimeError:
    type: str = ""
    code: str = ""
    message: str = ""
    fatal: bool = False

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RealtimeError:
        kwargs: dict[str, Any] = {}
        if 'type' in data:
            kwargs['type'] = data['type']
        if 'code' in data:
            kwargs['code'] = data['code']
        if 'message' in data:
            kwargs['message'] = data['message']
        if 'fatal' in data:
            kwargs['fatal'] = data['fatal']
        return cls(**kwargs)

@dataclass
class BrandThemePalette:
    primary: str = ""
    accent: str = ""
    bg: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> BrandThemePalette:
        kwargs: dict[str, Any] = {}
        if 'primary' in data:
            kwargs['primary'] = data['primary']
        if 'accent' in data:
            kwargs['accent'] = data['accent']
        if 'bg' in data:
            kwargs['bg'] = data['bg']
        return cls(**kwargs)

@dataclass
class GetBrandThemeRequest:
    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GetBrandThemeRequest:
        kwargs: dict[str, Any] = {}
        return cls(**kwargs)

@dataclass
class GetBrandThemeResponse:
    org_id: str = ""
    theme: BrandThemePalette | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GetBrandThemeResponse:
        kwargs: dict[str, Any] = {}
        if 'org_id' in data:
            kwargs['org_id'] = data['org_id']
        if 'theme' in data:
            kwargs['theme'] = data['theme']
        return cls(**kwargs)

@dataclass
class PutBrandThemeRequest:
    theme: BrandThemePalette | None = None
    expected: BrandThemePalette | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> PutBrandThemeRequest:
        kwargs: dict[str, Any] = {}
        if 'theme' in data:
            kwargs['theme'] = data['theme']
        if 'expected' in data:
            kwargs['expected'] = data['expected']
        return cls(**kwargs)

@dataclass
class PutBrandThemeResponse:
    org_id: str = ""
    theme: BrandThemePalette | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> PutBrandThemeResponse:
        kwargs: dict[str, Any] = {}
        if 'org_id' in data:
            kwargs['org_id'] = data['org_id']
        if 'theme' in data:
            kwargs['theme'] = data['theme']
        return cls(**kwargs)

@dataclass
class VaultPublicIdentity:
    suite: str = ""
    x25519_pk: str = ""
    mlkem1024_pk: str = ""
    ed25519_pk: str = ""
    mldsa87_pk: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> VaultPublicIdentity:
        kwargs: dict[str, Any] = {}
        if 'suite' in data:
            kwargs['suite'] = data['suite']
        if 'x25519_pk' in data:
            kwargs['x25519_pk'] = data['x25519_pk']
        if 'mlkem1024_pk' in data:
            kwargs['mlkem1024_pk'] = data['mlkem1024_pk']
        if 'ed25519_pk' in data:
            kwargs['ed25519_pk'] = data['ed25519_pk']
        if 'mldsa87_pk' in data:
            kwargs['mldsa87_pk'] = data['mldsa87_pk']
        return cls(**kwargs)

@dataclass
class VaultEnvelope:
    schema: str = ""
    suite: str = ""
    kem: str = ""
    aead: str = ""
    sig: str = ""
    uri: str = ""
    aad: str = ""
    ephemeral_x25519_pk: str = ""
    mlkem_ct: str = ""
    nonce: str = ""
    ciphertext: str = ""
    ed25519_sig: str = ""
    mldsa_sig: str = ""
    sender_fingerprint: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> VaultEnvelope:
        kwargs: dict[str, Any] = {}
        if 'schema' in data:
            kwargs['schema'] = data['schema']
        if 'suite' in data:
            kwargs['suite'] = data['suite']
        if 'kem' in data:
            kwargs['kem'] = data['kem']
        if 'aead' in data:
            kwargs['aead'] = data['aead']
        if 'sig' in data:
            kwargs['sig'] = data['sig']
        if 'uri' in data:
            kwargs['uri'] = data['uri']
        if 'aad' in data:
            kwargs['aad'] = data['aad']
        if 'ephemeral_x25519_pk' in data:
            kwargs['ephemeral_x25519_pk'] = data['ephemeral_x25519_pk']
        if 'mlkem_ct' in data:
            kwargs['mlkem_ct'] = data['mlkem_ct']
        if 'nonce' in data:
            kwargs['nonce'] = data['nonce']
        if 'ciphertext' in data:
            kwargs['ciphertext'] = data['ciphertext']
        if 'ed25519_sig' in data:
            kwargs['ed25519_sig'] = data['ed25519_sig']
        if 'mldsa_sig' in data:
            kwargs['mldsa_sig'] = data['mldsa_sig']
        if 'sender_fingerprint' in data:
            kwargs['sender_fingerprint'] = data['sender_fingerprint']
        return cls(**kwargs)

@dataclass
class VaultRecordSummary:
    record_id: str = ""
    kind: str = ""
    uri: str = ""
    owner_fingerprint: str = ""
    ciphertext_sha256: str = ""
    created_at: str = ""
    updated_at: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> VaultRecordSummary:
        kwargs: dict[str, Any] = {}
        if 'record_id' in data:
            kwargs['record_id'] = data['record_id']
        if 'kind' in data:
            kwargs['kind'] = data['kind']
        if 'uri' in data:
            kwargs['uri'] = data['uri']
        if 'owner_fingerprint' in data:
            kwargs['owner_fingerprint'] = data['owner_fingerprint']
        if 'ciphertext_sha256' in data:
            kwargs['ciphertext_sha256'] = data['ciphertext_sha256']
        if 'created_at' in data:
            kwargs['created_at'] = data['created_at']
        if 'updated_at' in data:
            kwargs['updated_at'] = data['updated_at']
        return cls(**kwargs)

@dataclass
class VaultRecord:
    record_id: str = ""
    kind: str = ""
    uri: str = ""
    owner_fingerprint: str = ""
    ciphertext_sha256: str = ""
    envelope: VaultEnvelope | None = None
    created_at: str = ""
    updated_at: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> VaultRecord:
        kwargs: dict[str, Any] = {}
        if 'record_id' in data:
            kwargs['record_id'] = data['record_id']
        if 'kind' in data:
            kwargs['kind'] = data['kind']
        if 'uri' in data:
            kwargs['uri'] = data['uri']
        if 'owner_fingerprint' in data:
            kwargs['owner_fingerprint'] = data['owner_fingerprint']
        if 'ciphertext_sha256' in data:
            kwargs['ciphertext_sha256'] = data['ciphertext_sha256']
        if 'envelope' in data:
            kwargs['envelope'] = data['envelope']
        if 'created_at' in data:
            kwargs['created_at'] = data['created_at']
        if 'updated_at' in data:
            kwargs['updated_at'] = data['updated_at']
        return cls(**kwargs)

@dataclass
class GetVaultPublicKeyRequest:
    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GetVaultPublicKeyRequest:
        kwargs: dict[str, Any] = {}
        return cls(**kwargs)

@dataclass
class GetVaultPublicKeyResponse:
    suite: str = ""
    fingerprint: str = ""
    public_identity: VaultPublicIdentity | None = None
    updated_at: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GetVaultPublicKeyResponse:
        kwargs: dict[str, Any] = {}
        if 'suite' in data:
            kwargs['suite'] = data['suite']
        if 'fingerprint' in data:
            kwargs['fingerprint'] = data['fingerprint']
        if 'public_identity' in data:
            kwargs['public_identity'] = data['public_identity']
        if 'updated_at' in data:
            kwargs['updated_at'] = data['updated_at']
        return cls(**kwargs)

@dataclass
class PutVaultPublicKeyRequest:
    public_identity: VaultPublicIdentity | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> PutVaultPublicKeyRequest:
        kwargs: dict[str, Any] = {}
        if 'public_identity' in data:
            kwargs['public_identity'] = data['public_identity']
        return cls(**kwargs)

@dataclass
class PutVaultPublicKeyResponse:
    suite: str = ""
    fingerprint: str = ""
    public_identity: VaultPublicIdentity | None = None
    updated_at: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> PutVaultPublicKeyResponse:
        kwargs: dict[str, Any] = {}
        if 'suite' in data:
            kwargs['suite'] = data['suite']
        if 'fingerprint' in data:
            kwargs['fingerprint'] = data['fingerprint']
        if 'public_identity' in data:
            kwargs['public_identity'] = data['public_identity']
        if 'updated_at' in data:
            kwargs['updated_at'] = data['updated_at']
        return cls(**kwargs)

@dataclass
class ListVaultRecordsRequest:
    kind: str | None = None
    limit: int | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ListVaultRecordsRequest:
        kwargs: dict[str, Any] = {}
        if 'kind' in data:
            kwargs['kind'] = data['kind']
        if 'limit' in data:
            kwargs['limit'] = data['limit']
        return cls(**kwargs)

@dataclass
class ListVaultRecordsResponse:
    object: str = ""
    data: list[VaultRecordSummary] = field(default_factory=list)

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ListVaultRecordsResponse:
        kwargs: dict[str, Any] = {}
        if 'object' in data:
            kwargs['object'] = data['object']
        if 'data' in data:
            kwargs['data'] = data['data']
        return cls(**kwargs)

@dataclass
class GetVaultRecordRequest:
    record_id: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GetVaultRecordRequest:
        kwargs: dict[str, Any] = {}
        if 'record_id' in data:
            kwargs['record_id'] = data['record_id']
        return cls(**kwargs)

@dataclass
class GetVaultRecordResponse:
    record_id: str = ""
    kind: str = ""
    uri: str = ""
    owner_fingerprint: str = ""
    ciphertext_sha256: str = ""
    envelope: VaultEnvelope | None = None
    created_at: str = ""
    updated_at: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GetVaultRecordResponse:
        kwargs: dict[str, Any] = {}
        if 'record_id' in data:
            kwargs['record_id'] = data['record_id']
        if 'kind' in data:
            kwargs['kind'] = data['kind']
        if 'uri' in data:
            kwargs['uri'] = data['uri']
        if 'owner_fingerprint' in data:
            kwargs['owner_fingerprint'] = data['owner_fingerprint']
        if 'ciphertext_sha256' in data:
            kwargs['ciphertext_sha256'] = data['ciphertext_sha256']
        if 'envelope' in data:
            kwargs['envelope'] = data['envelope']
        if 'created_at' in data:
            kwargs['created_at'] = data['created_at']
        if 'updated_at' in data:
            kwargs['updated_at'] = data['updated_at']
        return cls(**kwargs)

@dataclass
class PutVaultRecordRequest:
    record_id: str = ""
    kind: str = ""
    envelope: VaultEnvelope | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> PutVaultRecordRequest:
        kwargs: dict[str, Any] = {}
        if 'record_id' in data:
            kwargs['record_id'] = data['record_id']
        if 'kind' in data:
            kwargs['kind'] = data['kind']
        if 'envelope' in data:
            kwargs['envelope'] = data['envelope']
        return cls(**kwargs)

@dataclass
class PutVaultRecordResponse:
    record_id: str = ""
    kind: str = ""
    uri: str = ""
    owner_fingerprint: str = ""
    ciphertext_sha256: str = ""
    created_at: str = ""
    updated_at: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> PutVaultRecordResponse:
        kwargs: dict[str, Any] = {}
        if 'record_id' in data:
            kwargs['record_id'] = data['record_id']
        if 'kind' in data:
            kwargs['kind'] = data['kind']
        if 'uri' in data:
            kwargs['uri'] = data['uri']
        if 'owner_fingerprint' in data:
            kwargs['owner_fingerprint'] = data['owner_fingerprint']
        if 'ciphertext_sha256' in data:
            kwargs['ciphertext_sha256'] = data['ciphertext_sha256']
        if 'created_at' in data:
            kwargs['created_at'] = data['created_at']
        if 'updated_at' in data:
            kwargs['updated_at'] = data['updated_at']
        return cls(**kwargs)

@dataclass
class DeleteVaultRecordRequest:
    record_id: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> DeleteVaultRecordRequest:
        kwargs: dict[str, Any] = {}
        if 'record_id' in data:
            kwargs['record_id'] = data['record_id']
        return cls(**kwargs)

@dataclass
class DeleteVaultRecordResponse:
    deleted: bool = False
    record_id: str = ""

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _proto_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> DeleteVaultRecordResponse:
        kwargs: dict[str, Any] = {}
        if 'deleted' in data:
            kwargs['deleted'] = data['deleted']
        if 'record_id' in data:
            kwargs['record_id'] = data['record_id']
        return cls(**kwargs)

PROTO_FILES: tuple[str, ...] = (
    "eigna/v1/annotations.proto",
    "eigna/v1/audio_media.proto",
    "eigna/v1/billing.proto",
    "eigna/v1/bot_routines.proto",
    "eigna/v1/cloud_vms.proto",
    "eigna/v1/collector.proto",
    "eigna/v1/common.proto",
    "eigna/v1/compute.proto",
    "eigna/v1/devices.proto",
    "eigna/v1/inference.proto",
    "eigna/v1/mcp.proto",
    "eigna/v1/onboarding.proto",
    "eigna/v1/plugin_oauth.proto",
    "eigna/v1/rag.proto",
    "eigna/v1/realtime.proto",
    "eigna/v1/settings.proto",
    "eigna/v1/vault.proto",
)

PROTO_ENUM_NAMES: tuple[str, ...] = (
    'BillingTier',
    'CloudVmPowerState',
    'AutoLearningCycleStatus',
    'SharingDisposition',
    'ComputeTenancy',
    'HandoverState',
    'DeviceKind',
    'DeviceTransport',
    'FeedbackRating',
    'PluginTab',
    'PluginOauthProvider',
    'InferenceProgressStatus',
    'ModelLoadStatus',
    'TrainingRunStatus',
    'GpuMachineStartStatus',
    'GpuMachineStopStatus',
    'GpuMachineSwitchStatus',
    'GpuMachineRefusedStatus',
)

PROTO_MESSAGE_NAMES: tuple[str, ...] = (
    'HttpRule',
    'WsChannelRule',
    'CreateTranscriptionRequest',
    'CreateTranscriptionResponse',
    'GeneratedImage',
    'CreateImageGenerationRequest',
    'CreateImageGenerationResponse',
    'CreateVideoGenerationRequest',
    'CreateVideoGenerationResponse',
    'GetVideoGenerationRequest',
    'GetVideoGenerationResponse',
    'GenerateBotAvatarRequest',
    'GenerateBotAvatarResponse',
    'BotVoiceSummary',
    'ListBotVoicesRequest',
    'ListBotVoicesResponse',
    'CloneBotVoiceRequest',
    'CloneBotVoiceResponse',
    'SynthesizeBotSpeechRequest',
    'SynthesizeBotSpeechResponse',
    'DuplexVoiceMessage',
    'RunBotDuplexVoiceRequest',
    'RunBotDuplexVoiceResponse',
    'CloudPlanLimits',
    'CloudBillingPlan',
    'CloudBillingAddon',
    'GetCloudBillingCatalogRequest',
    'GetCloudBillingCatalogResponse',
    'CreateCloudCheckoutRequest',
    'CreateCloudCheckoutResponse',
    'GetCloudCheckoutStatusRequest',
    'GetCloudCheckoutStatusResponse',
    'GetCloudBillingStatusRequest',
    'GetCloudBillingStatusResponse',
    'CreateCloudBillingPortalSessionRequest',
    'CreateCloudBillingPortalSessionResponse',
    'BotRoutine',
    'BotRoutineRun',
    'ListBotRoutinesRequest',
    'ListBotRoutinesResponse',
    'UpsertBotRoutineRequest',
    'UpsertBotRoutineResponse',
    'DeleteBotRoutineRequest',
    'DeleteBotRoutineResponse',
    'RunBotRoutineRequest',
    'RunBotRoutineResponse',
    'ListBotRoutineRunsRequest',
    'ListBotRoutineRunsResponse',
    'CloudVm',
    'WorkspaceFileEntry',
    'CloudVmQuota',
    'ListCloudVmsRequest',
    'ListCloudVmsResponse',
    'CreateCloudVmRequest',
    'CreateCloudVmResponse',
    'WakeCloudVmRequest',
    'WakeCloudVmResponse',
    'PauseCloudVmRequest',
    'PauseCloudVmResponse',
    'ExecCloudVmRequest',
    'ExecCloudVmResponse',
    'GetCloudVmScreenRequest',
    'GetCloudVmScreenResponse',
    'SendCloudVmInputRequest',
    'SendCloudVmInputResponse',
    'RunCloudVmTerminalRequest',
    'RunCloudVmTerminalResponse',
    'ListCloudVmFilesRequest',
    'ListCloudVmFilesResponse',
    'ClearCloudVmFilesRequest',
    'ClearCloudVmFilesResponse',
    'SyncCloudVmVaultRequest',
    'SyncCloudVmVaultResponse',
    'RebuildCloudVmRequest',
    'RebuildCloudVmResponse',
    'DeleteCloudVmRequest',
    'DeleteCloudVmResponse',
    'CloudVmChannelPairingRequest',
    'CloudVmChannelState',
    'ListCloudVmChannelsRequest',
    'ListCloudVmChannelsResponse',
    'PairCloudVmChannelRequest',
    'PairCloudVmChannelResponse',
    'ActOnCloudVmChannelRequest',
    'ActOnCloudVmChannelResponse',
    'GrantSelector',
    'CollectionJobRef',
    'CollectionJobStatus',
    'CollectedUnit',
    'BucketItem',
    'IncomingObservation',
    'StoredObservation',
    'IngestBucketItemRequest',
    'IngestBucketItemResponse',
    'ListBucketItemsRequest',
    'ListBucketItemsResponse',
    'IngestObservationRequest',
    'IngestObservationResponse',
    'ListObservationsRequest',
    'ListObservationsResponse',
    'SealedBenchmarkReport',
    'AutoLearningCycle',
    'GetAutoLearningStatusRequest',
    'GetAutoLearningStatusResponse',
    'EvaluateAutoLearningRequest',
    'EvaluateAutoLearningResponse',
    'ErrorDetail',
    'ErrorResponse',
    'SharingLabel',
    'Empty',
    'HealthCheckRequest',
    'HealthCheckResponse',
    'CapabilityEntry',
    'ExpertSummary',
    'ModelCapabilities',
    'ModelHardwareTelemetry',
    'CapabilityModelSummary',
    'GetCapabilitiesRequest',
    'GetCapabilitiesResponse',
    'GetUsageRequest',
    'GetUsageResponse',
    'GetCostRequest',
    'GetCostResponse',
    'ComputeMachine',
    'ListMachinesRequest',
    'ListMachinesResponse',
    'RegisterMachineRequest',
    'RegisterMachineResponse',
    'HandoverMachineRequest',
    'HandoverMachineResponse',
    'DeviceRecord',
    'DeviceRelayEnvelope',
    'HeartbeatDeviceRequest',
    'HeartbeatDeviceResponse',
    'ListDevicesRequest',
    'ListDevicesResponse',
    'DeleteDeviceRequest',
    'DeleteDeviceResponse',
    'EnqueueDeviceRelayRequest',
    'EnqueueDeviceRelayResponse',
    'PollDeviceRelayRequest',
    'PollDeviceRelayResponse',
    'ChatToolCallFunction',
    'ChatToolCall',
    'ChatMessage',
    'StreamOptions',
    'ResponseFormat',
    'ChatFunctionDefinition',
    'ChatTool',
    'TokenUsage',
    'ChatCompletionChoice',
    'CreateChatCompletionRequest',
    'CreateChatCompletionResponse',
    'ResponseContentPart',
    'ResponseOutputItem',
    'ResponseUsage',
    'CreateResponseRequest',
    'CreateResponseResponse',
    'ModelSummary',
    'ListModelsRequest',
    'ListModelsResponse',
    'EmbeddingItem',
    'EmbeddingUsage',
    'CreateEmbeddingRequest',
    'CreateEmbeddingResponse',
    'RerankResult',
    'RerankRequest',
    'RerankResponse',
    'SubmitFeedbackRequest',
    'SubmitFeedbackResponse',
    'McpJsonRpcError',
    'CallMcpRequest',
    'CallMcpResponse',
    'PluginPartCount',
    'PluginUsageQuota',
    'PluginSummary',
    'ListPluginsRequest',
    'ListPluginsResponse',
    'GetPluginRequest',
    'GetPluginResponse',
    'OnboardingBaseModel',
    'ListOnboardingBaseModelsRequest',
    'ListOnboardingBaseModelsResponse',
    'StartOnboardingModelCreationRequest',
    'StartOnboardingModelCreationResponse',
    'PluginOauthProviderInfo',
    'ListPluginOauthProvidersRequest',
    'ListPluginOauthProvidersResponse',
    'StartPluginOauthRequest',
    'StartPluginOauthResponse',
    'HandlePluginOauthCallbackRequest',
    'HandlePluginOauthCallbackResponse',
    'ExchangePluginOauthHandoffRequest',
    'ExchangePluginOauthHandoffResponse',
    'ExchangePluginOauthProviderHandoffRequest',
    'ExchangePluginOauthProviderHandoffResponse',
    'RefreshPluginOauthTokenRequest',
    'RefreshPluginOauthTokenResponse',
    'UploadDocumentRequest',
    'UploadDocumentResponse',
    'GetDocumentRequest',
    'GetDocumentResponse',
    'DeleteDocumentRequest',
    'DeleteDocumentResponse',
    'IndexDocumentRequest',
    'IndexDocumentResponse',
    'UnitVersionRef',
    'GroundingCitation',
    'GroundingPassage',
    'QuerySnapshot',
    'QueryRagRequest',
    'QueryRagResponse',
    'TokenEvent',
    'InferenceProgressEvent',
    'QueueEvent',
    'ModelLoadEvent',
    'TrainingRunEvent',
    'GpuMachineStartEvent',
    'GpuMachineStopEvent',
    'GpuMachineSwitchEvent',
    'GpuMachineRefusedEvent',
    'DeviceRelayReadyEvent',
    'EventEnvelope',
    'RealtimeSubscribeRequest',
    'RealtimeSubscribeAck',
    'RealtimeHeartbeat',
    'RealtimeError',
    'BrandThemePalette',
    'GetBrandThemeRequest',
    'GetBrandThemeResponse',
    'PutBrandThemeRequest',
    'PutBrandThemeResponse',
    'VaultPublicIdentity',
    'VaultEnvelope',
    'VaultRecordSummary',
    'VaultRecord',
    'GetVaultPublicKeyRequest',
    'GetVaultPublicKeyResponse',
    'PutVaultPublicKeyRequest',
    'PutVaultPublicKeyResponse',
    'ListVaultRecordsRequest',
    'ListVaultRecordsResponse',
    'GetVaultRecordRequest',
    'GetVaultRecordResponse',
    'PutVaultRecordRequest',
    'PutVaultRecordResponse',
    'DeleteVaultRecordRequest',
    'DeleteVaultRecordResponse',
)
