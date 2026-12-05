"""Auto-generated stdlib dataclasses and enums from contracts/eigna-public-rest.openapi.json.

Do not edit by hand. Regenerate with `python3 scripts/generate-python-contracts.py`.
"""

from __future__ import annotations

from dataclasses import dataclass, fields
from enum import Enum
from typing import Any, Literal


def _model_to_dict(instance: Any, wire_map: dict[str, str]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for f in fields(instance):
        val = getattr(instance, f.name)
        if val is None:
            continue
        key = wire_map.get(f.name, f.name)
        if isinstance(val, Enum):
            out[key] = val.value
        elif hasattr(val, 'to_dict'):
            out[key] = val.to_dict()
        elif isinstance(val, list):
            out[key] = [
                item.to_dict() if hasattr(item, 'to_dict') else (item.value if isinstance(item, Enum) else item)
                for item in val
            ]
        else:
            out[key] = val
    return out

@dataclass
class AutoLearningCycle:
    cycle_id: str
    org_id: str
    model_id: str
    base_version: str
    candidate_version: str
    training_mode: str
    full_weights_only: bool
    evaluation_lineage_id: str
    observation_count: int
    status: Any
    sealed_gate_passed: bool
    baseline_score: float
    candidate_score: float
    secret_refusal_rate: float
    decision_reason: str
    created_at: str
    evaluated_at: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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

class AutoLearningCycleStatus(str, Enum):
    PENDING = 'pending'
    PROMOTED = 'promoted'
    HELD = 'held'

class BillingTier(str, Enum):
    FREE = 'free'
    PAID_CREDITS = 'paid_credits'
    PAID_SUBSCRIPTION = 'paid_subscription'

@dataclass
class BucketItem:
    item: Any
    job: Any

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> BucketItem:
        kwargs: dict[str, Any] = {}
        if 'item' in data:
            kwargs['item'] = data['item']
        if 'job' in data:
            kwargs['job'] = data['job']
        return cls(**kwargs)

@dataclass
class CallMcpRequest:
    jsonrpc: str
    method: str
    id: str | None = None
    params: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CallMcpRequest:
        kwargs: dict[str, Any] = {}
        if 'jsonrpc' in data:
            kwargs['jsonrpc'] = data['jsonrpc']
        if 'method' in data:
            kwargs['method'] = data['method']
        if 'id' in data:
            kwargs['id'] = data['id']
        if 'params' in data:
            kwargs['params'] = data['params']
        return cls(**kwargs)

@dataclass
class CallMcpResponse:
    jsonrpc: str
    id: str | None = None
    result: str | None = None
    error: Any | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CallMcpResponse:
        kwargs: dict[str, Any] = {}
        if 'jsonrpc' in data:
            kwargs['jsonrpc'] = data['jsonrpc']
        if 'id' in data:
            kwargs['id'] = data['id']
        if 'result' in data:
            kwargs['result'] = data['result']
        if 'error' in data:
            kwargs['error'] = data['error']
        return cls(**kwargs)

@dataclass
class CapabilityEntry:
    capability: str
    model: str
    kind: str
    input: str
    output: str
    suiteId: str
    metric: str
    baseline: float
    date: str
    costPerUnit: float
    score: float | None = None
    runCost: float | None = None
    modelRevision: str | None = None
    weightsSha256: str | None = None
    suiteSha256: str | None = None
    n: int | None = None
    source: str | None = None
    status: str | None = None
    caveats: list[str] | None = None
    notTested: bool | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
        if 'suiteId' in data:
            kwargs['suiteId'] = data['suiteId']
        if 'metric' in data:
            kwargs['metric'] = data['metric']
        if 'baseline' in data:
            kwargs['baseline'] = data['baseline']
        if 'date' in data:
            kwargs['date'] = data['date']
        if 'costPerUnit' in data:
            kwargs['costPerUnit'] = data['costPerUnit']
        if 'score' in data:
            kwargs['score'] = data['score']
        if 'runCost' in data:
            kwargs['runCost'] = data['runCost']
        if 'modelRevision' in data:
            kwargs['modelRevision'] = data['modelRevision']
        if 'weightsSha256' in data:
            kwargs['weightsSha256'] = data['weightsSha256']
        if 'suiteSha256' in data:
            kwargs['suiteSha256'] = data['suiteSha256']
        if 'n' in data:
            kwargs['n'] = data['n']
        if 'source' in data:
            kwargs['source'] = data['source']
        if 'status' in data:
            kwargs['status'] = data['status']
        if 'caveats' in data:
            kwargs['caveats'] = data['caveats']
        if 'notTested' in data:
            kwargs['notTested'] = data['notTested']
        return cls(**kwargs)

@dataclass
class CapabilityModelSummary:
    id: str
    name: str
    business: str
    variant: str
    status: str
    readiness: str
    kind: str | None = None
    version: str | None = None
    can_share: bool | None = None
    capabilities: Any | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
class ChatCompletionChoice:
    index: int
    message: Any
    finish_reason: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
class ChatFunctionDefinition:
    name: str
    description: str | None = None
    parameters_json: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
class ChatMessage:
    role: str
    content: str
    tool_call_id: str | None = None
    tool_calls: list[ChatToolCall] | None = None
    reasoning_content: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
class ChatTool:
    type: str
    function: Any

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ChatTool:
        kwargs: dict[str, Any] = {}
        if 'type' in data:
            kwargs['type'] = data['type']
        if 'function' in data:
            kwargs['function'] = data['function']
        return cls(**kwargs)

@dataclass
class ChatToolCall:
    id: str
    type: str
    function: Any

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
class ChatToolCallFunction:
    name: str
    arguments: str

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ChatToolCallFunction:
        kwargs: dict[str, Any] = {}
        if 'name' in data:
            kwargs['name'] = data['name']
        if 'arguments' in data:
            kwargs['arguments'] = data['arguments']
        return cls(**kwargs)

@dataclass
class CollectedUnit:
    unit: Any
    source_id: str
    source_url: str
    collected_at: str
    tool: str
    surface: str
    content_hash: str

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
class CollectionJobRef:
    job_id: str
    revision: int

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
    job: Any
    source_id: str
    status: str
    item_count: int
    updated_at: str
    tool: str | None = None
    collected_at: str | None = None
    progress: float | None = None
    failure_reason: str | None = None
    actor_name: str | None = None
    source_url: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CollectionJobStatus:
        kwargs: dict[str, Any] = {}
        if 'job' in data:
            kwargs['job'] = data['job']
        if 'source_id' in data:
            kwargs['source_id'] = data['source_id']
        if 'status' in data:
            kwargs['status'] = data['status']
        if 'item_count' in data:
            kwargs['item_count'] = data['item_count']
        if 'updated_at' in data:
            kwargs['updated_at'] = data['updated_at']
        if 'tool' in data:
            kwargs['tool'] = data['tool']
        if 'collected_at' in data:
            kwargs['collected_at'] = data['collected_at']
        if 'progress' in data:
            kwargs['progress'] = data['progress']
        if 'failure_reason' in data:
            kwargs['failure_reason'] = data['failure_reason']
        if 'actor_name' in data:
            kwargs['actor_name'] = data['actor_name']
        if 'source_url' in data:
            kwargs['source_url'] = data['source_url']
        return cls(**kwargs)

@dataclass
class ComputeMachine:
    machine_id: str
    org_id: str
    compute_tenancy: Any
    max_orgs_per_machine: int
    handover_state: Any
    gpu_product: str
    funding_source: str
    created_at: str
    handed_over_at: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
        if 'created_at' in data:
            kwargs['created_at'] = data['created_at']
        if 'handed_over_at' in data:
            kwargs['handed_over_at'] = data['handed_over_at']
        return cls(**kwargs)

class ComputeTenancy(str, Enum):
    DEDICATED_EXCLUSIVE = 'dedicated_exclusive'
    SERVERLESS_OPT_IN = 'serverless_opt_in'

@dataclass
class CreateChatCompletionRequest:
    model: str
    messages: list[ChatMessage] | None = None
    stream: bool | None = None
    stream_options: Any | None = None
    temperature: float | None = None
    top_p: float | None = None
    max_tokens: int | None = None
    min_tokens: int | None = None
    max_completion_tokens: int | None = None
    stop: list[str] | None = None
    seed: int | None = None
    n: int | None = None
    presence_penalty: float | None = None
    frequency_penalty: float | None = None
    reasoning_effort: str | None = None
    response_format: Any | None = None
    tools: list[ChatTool] | None = None
    tool_choice: str | None = None
    parallel_tool_calls: bool | None = None
    logprobs: bool | None = None
    top_logprobs: int | None = None
    rag_enabled: bool | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
    id: str
    object: str
    created: int
    model: str
    choices: list[ChatCompletionChoice] | None = None
    usage: Any | None = None
    completion_id: str | None = None
    model_version: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
class CreateEmbeddingRequest:
    model: str
    input: list[str] | None = None
    encoding_format: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
    object: str
    model: str
    usage: Any
    data: list[EmbeddingItem] | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CreateEmbeddingResponse:
        kwargs: dict[str, Any] = {}
        if 'object' in data:
            kwargs['object'] = data['object']
        if 'model' in data:
            kwargs['model'] = data['model']
        if 'usage' in data:
            kwargs['usage'] = data['usage']
        if 'data' in data:
            kwargs['data'] = data['data']
        return cls(**kwargs)

@dataclass
class CreateImageGenerationRequest:
    model: str
    prompt: str
    size: str | None = None
    n: int | None = None
    response_format: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
    created: int
    data: list[GeneratedImage] | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CreateImageGenerationResponse:
        kwargs: dict[str, Any] = {}
        if 'created' in data:
            kwargs['created'] = data['created']
        if 'data' in data:
            kwargs['data'] = data['data']
        return cls(**kwargs)

@dataclass
class CreateResponseRequest:
    model: str
    input: str
    stream: bool | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
    id: str
    object: str
    created_at: int
    status: str
    model: str
    output: list[ResponseOutputItem] | None = None
    usage: Any | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
class CreateTranscriptionRequest:
    file: str
    filename: str | None = None
    model: str | None = None
    language: str | None = None
    audio_base64: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
    text: str
    duration_seconds: float
    model: str
    seconds_billed: int
    tier: Any
    usage_month: str
    remaining_free_seconds: int | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
class CreateVideoGenerationRequest:
    model: str
    prompt: str
    size: str | None = None
    seconds: int | None = None
    response_format: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
        return cls(**kwargs)

@dataclass
class CreateVideoGenerationResponse:
    id: str
    object: str
    status: str
    seconds: int
    size: str
    b64_json: str

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
        return cls(**kwargs)

@dataclass
class DeleteDeviceRequest:
    device_id: str

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> DeleteDeviceRequest:
        kwargs: dict[str, Any] = {}
        if 'device_id' in data:
            kwargs['device_id'] = data['device_id']
        return cls(**kwargs)

@dataclass
class DeleteDeviceResponse:
    deleted: bool
    device_id: str

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> DeleteDeviceResponse:
        kwargs: dict[str, Any] = {}
        if 'deleted' in data:
            kwargs['deleted'] = data['deleted']
        if 'device_id' in data:
            kwargs['device_id'] = data['device_id']
        return cls(**kwargs)

@dataclass
class DeleteDocumentRequest:
    id: str

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> DeleteDocumentRequest:
        kwargs: dict[str, Any] = {}
        if 'id' in data:
            kwargs['id'] = data['id']
        return cls(**kwargs)

@dataclass
class DeleteDocumentResponse:
    id: str
    state: str

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> DeleteDocumentResponse:
        kwargs: dict[str, Any] = {}
        if 'id' in data:
            kwargs['id'] = data['id']
        if 'state' in data:
            kwargs['state'] = data['state']
        return cls(**kwargs)

@dataclass
class DeleteVaultRecordRequest:
    record_id: str

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> DeleteVaultRecordRequest:
        kwargs: dict[str, Any] = {}
        if 'record_id' in data:
            kwargs['record_id'] = data['record_id']
        return cls(**kwargs)

@dataclass
class DeleteVaultRecordResponse:
    deleted: bool
    record_id: str

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> DeleteVaultRecordResponse:
        kwargs: dict[str, Any] = {}
        if 'deleted' in data:
            kwargs['deleted'] = data['deleted']
        if 'record_id' in data:
            kwargs['record_id'] = data['record_id']
        return cls(**kwargs)

class DeviceKind(str, Enum):
    MAC = 'mac'
    LINUX = 'linux'
    WINDOWS = 'windows'
    IOS = 'ios'
    ANDROID = 'android'
    CLOUD_VM = 'cloud_vm'

@dataclass
class DeviceRecord:
    device_id: str
    org_id: str
    user_id: str
    hostname: str
    display_name: str
    os: str
    arch: str
    device_kind: Any
    pq_pubkey_fingerprint: str
    online: bool
    preferred_transport: Any
    last_seen_at: str
    created_at: str
    iroh_node_id: str | None = None
    tailscale_ip: str | None = None
    lan_ip: str | None = None
    hosted_bot_ids: list[str] | None = None
    available_transports: list[DeviceTransport] | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
        if 'pq_pubkey_fingerprint' in data:
            kwargs['pq_pubkey_fingerprint'] = data['pq_pubkey_fingerprint']
        if 'online' in data:
            kwargs['online'] = data['online']
        if 'preferred_transport' in data:
            kwargs['preferred_transport'] = data['preferred_transport']
        if 'last_seen_at' in data:
            kwargs['last_seen_at'] = data['last_seen_at']
        if 'created_at' in data:
            kwargs['created_at'] = data['created_at']
        if 'iroh_node_id' in data:
            kwargs['iroh_node_id'] = data['iroh_node_id']
        if 'tailscale_ip' in data:
            kwargs['tailscale_ip'] = data['tailscale_ip']
        if 'lan_ip' in data:
            kwargs['lan_ip'] = data['lan_ip']
        if 'hosted_bot_ids' in data:
            kwargs['hosted_bot_ids'] = data['hosted_bot_ids']
        if 'available_transports' in data:
            kwargs['available_transports'] = data['available_transports']
        return cls(**kwargs)

@dataclass
class DeviceRelayEnvelope:
    envelope_id: str
    org_id: str
    from_device_id: str
    to_device_id: str
    bot_id: str
    pq_ciphertext_b64: str
    pq_nonce_b64: str
    pq_signature_b64: str
    delivered: bool
    created_at: str
    expires_at: str

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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

class DeviceTransport(str, Enum):
    TAILSCALE_DIRECT = 'tailscale_direct'
    LAN_DIRECT = 'lan_direct'
    IROH_P2P = 'iroh_p2p'
    PQ_RELAY = 'pq_relay'

@dataclass
class EmbeddingItem:
    object: str
    index: int
    embedding: list[float] | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
    prompt_tokens: int
    total_tokens: int

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> EmbeddingUsage:
        kwargs: dict[str, Any] = {}
        if 'prompt_tokens' in data:
            kwargs['prompt_tokens'] = data['prompt_tokens']
        if 'total_tokens' in data:
            kwargs['total_tokens'] = data['total_tokens']
        return cls(**kwargs)

@dataclass
class Empty:
    def to_dict(self) -> dict[str, Any]:
        return {}

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Empty:
        return cls()

@dataclass
class EnqueueDeviceRelayRequest:
    device_id: str
    from_device_id: str
    bot_id: str
    pq_ciphertext_b64: str
    pq_nonce_b64: str
    pq_signature_b64: str
    envelope_id: str | None = None
    ttl_seconds: int | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> EnqueueDeviceRelayRequest:
        kwargs: dict[str, Any] = {}
        if 'device_id' in data:
            kwargs['device_id'] = data['device_id']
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
        if 'envelope_id' in data:
            kwargs['envelope_id'] = data['envelope_id']
        if 'ttl_seconds' in data:
            kwargs['ttl_seconds'] = data['ttl_seconds']
        return cls(**kwargs)

@dataclass
class EnqueueDeviceRelayRequestBody:
    from_device_id: str
    bot_id: str
    pq_ciphertext_b64: str
    pq_nonce_b64: str
    pq_signature_b64: str
    envelope_id: str | None = None
    ttl_seconds: int | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> EnqueueDeviceRelayRequestBody:
        kwargs: dict[str, Any] = {}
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
        if 'envelope_id' in data:
            kwargs['envelope_id'] = data['envelope_id']
        if 'ttl_seconds' in data:
            kwargs['ttl_seconds'] = data['ttl_seconds']
        return cls(**kwargs)

@dataclass
class EnqueueDeviceRelayResponse:
    envelope_id: str
    org_id: str
    from_device_id: str
    to_device_id: str
    bot_id: str
    delivered: bool
    created_at: str
    expires_at: str

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
class ErrorDetail:
    code: str
    message: str
    type: str
    used_seconds: int | None = None
    free_tier_limit_seconds: int | None = None
    usage_month: str | None = None
    missing: list[str] | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
    error: Any

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ErrorResponse:
        kwargs: dict[str, Any] = {}
        if 'error' in data:
            kwargs['error'] = data['error']
        return cls(**kwargs)

@dataclass
class EvaluateAutoLearningRequest:
    model_id: str
    base_version: str
    evaluation_lineage_id: str
    sealed_benchmark: Any
    candidate_version: str | None = None
    training_mode: str | None = None
    full_weights_only: bool | None = None
    min_observations: int | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> EvaluateAutoLearningRequest:
        kwargs: dict[str, Any] = {}
        if 'model_id' in data:
            kwargs['model_id'] = data['model_id']
        if 'base_version' in data:
            kwargs['base_version'] = data['base_version']
        if 'evaluation_lineage_id' in data:
            kwargs['evaluation_lineage_id'] = data['evaluation_lineage_id']
        if 'sealed_benchmark' in data:
            kwargs['sealed_benchmark'] = data['sealed_benchmark']
        if 'candidate_version' in data:
            kwargs['candidate_version'] = data['candidate_version']
        if 'training_mode' in data:
            kwargs['training_mode'] = data['training_mode']
        if 'full_weights_only' in data:
            kwargs['full_weights_only'] = data['full_weights_only']
        if 'min_observations' in data:
            kwargs['min_observations'] = data['min_observations']
        return cls(**kwargs)

@dataclass
class EvaluateAutoLearningResponse:
    promoted: bool
    active_version: str
    decision_reason: str
    cycle: Any

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
class ExpertSummary:
    id: str
    name: str
    role: str | None = None
    models: list[str] | None = None
    tools: list[str] | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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

class FeedbackRating(str, Enum):
    LIKE = 'like'
    DISLIKE = 'dislike'

@dataclass
class GeneratedImage:
    b64_json: str

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GeneratedImage:
        kwargs: dict[str, Any] = {}
        if 'b64_json' in data:
            kwargs['b64_json'] = data['b64_json']
        return cls(**kwargs)

@dataclass
class GetAutoLearningStatusRequest:
    model_id: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GetAutoLearningStatusRequest:
        kwargs: dict[str, Any] = {}
        if 'model_id' in data:
            kwargs['model_id'] = data['model_id']
        return cls(**kwargs)

@dataclass
class GetAutoLearningStatusResponse:
    org_id: str
    model_id: str
    active_version: str
    unconsumed_accepted_observations: int
    min_observations_required: int
    ready_for_training: bool
    training_mode: str
    full_weights_only: bool
    latest_cycle: Any | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
        return cls(**kwargs)

@dataclass
class GetCapabilitiesRequest:
    def to_dict(self) -> dict[str, Any]:
        return {}

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GetCapabilitiesRequest:
        return cls()

@dataclass
class GetCapabilitiesResponse:
    version: str
    entries: list[CapabilityEntry] | None = None
    experts: list[ExpertSummary] | None = None
    models: list[CapabilityModelSummary] | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
class GetCostRequest:
    def to_dict(self) -> dict[str, Any]:
        return {}

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GetCostRequest:
        return cls()

@dataclass
class GetCostResponse:
    object: str
    currency: str
    status: str
    reason: str
    requests: int
    unknown_cost_requests: int
    known_total_tokens: int
    unknown_token_requests: int
    price_basis: str
    cost_usd: float | None = None
    charge_usd: float | None = None
    allocation_basis: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GetCostResponse:
        kwargs: dict[str, Any] = {}
        if 'object' in data:
            kwargs['object'] = data['object']
        if 'currency' in data:
            kwargs['currency'] = data['currency']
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
        if 'cost_usd' in data:
            kwargs['cost_usd'] = data['cost_usd']
        if 'charge_usd' in data:
            kwargs['charge_usd'] = data['charge_usd']
        if 'allocation_basis' in data:
            kwargs['allocation_basis'] = data['allocation_basis']
        return cls(**kwargs)

@dataclass
class GetDocumentRequest:
    id: str

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GetDocumentRequest:
        kwargs: dict[str, Any] = {}
        if 'id' in data:
            kwargs['id'] = data['id']
        return cls(**kwargs)

@dataclass
class GetDocumentResponse:
    text: str
    source: str
    consent_ref: str
    lineage_ref: str
    source_url: str | None = None
    collected_at: str | None = None
    tool: str | None = None
    surface: str | None = None
    content_hash: str | None = None
    sharing: Any | None = None
    sharing_reason: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
class GetPluginRequest:
    plugin_id: str

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GetPluginRequest:
        kwargs: dict[str, Any] = {}
        if 'plugin_id' in data:
            kwargs['plugin_id'] = data['plugin_id']
        return cls(**kwargs)

@dataclass
class GetPluginResponse:
    id: str
    org_id: str
    name: str
    kind: str
    visibility: str
    state: str
    approval_state: str
    created_at: str
    updated_at: str
    tree: str
    owner_id: str | None = None
    picture_ref: str | None = None
    part_counts: list[PluginPartCount] | None = None
    source_listing_id: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GetPluginResponse:
        kwargs: dict[str, Any] = {}
        if 'id' in data:
            kwargs['id'] = data['id']
        if 'org_id' in data:
            kwargs['org_id'] = data['org_id']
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
        if 'created_at' in data:
            kwargs['created_at'] = data['created_at']
        if 'updated_at' in data:
            kwargs['updated_at'] = data['updated_at']
        if 'tree' in data:
            kwargs['tree'] = data['tree']
        if 'owner_id' in data:
            kwargs['owner_id'] = data['owner_id']
        if 'picture_ref' in data:
            kwargs['picture_ref'] = data['picture_ref']
        if 'part_counts' in data:
            kwargs['part_counts'] = data['part_counts']
        if 'source_listing_id' in data:
            kwargs['source_listing_id'] = data['source_listing_id']
        return cls(**kwargs)

@dataclass
class GetUsageRequest:
    def to_dict(self) -> dict[str, Any]:
        return {}

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GetUsageRequest:
        return cls()

@dataclass
class GetUsageResponse:
    object: str
    requests: int
    unknown_requests: int
    prompt_tokens: int
    completion_tokens: int
    total_tokens: int
    media_requests: int | None = None
    images: int | None = None
    video_seconds: int | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
class GetVaultPublicKeyRequest:
    def to_dict(self) -> dict[str, Any]:
        return {}

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GetVaultPublicKeyRequest:
        return cls()

@dataclass
class GetVaultPublicKeyResponse:
    suite: str
    fingerprint: str
    public_identity: Any
    updated_at: str

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
class GetVaultRecordRequest:
    record_id: str

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GetVaultRecordRequest:
        kwargs: dict[str, Any] = {}
        if 'record_id' in data:
            kwargs['record_id'] = data['record_id']
        return cls(**kwargs)

@dataclass
class GetVaultRecordResponse:
    record_id: str
    kind: str
    uri: str
    owner_fingerprint: str
    ciphertext_sha256: str
    envelope: Any
    created_at: str
    updated_at: str

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
class GrantSelector:
    grant_ref: str
    grant_revision: int

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GrantSelector:
        kwargs: dict[str, Any] = {}
        if 'grant_ref' in data:
            kwargs['grant_ref'] = data['grant_ref']
        if 'grant_revision' in data:
            kwargs['grant_revision'] = data['grant_revision']
        return cls(**kwargs)

@dataclass
class GroundingCitation:
    unit: Any
    source_id: str
    source_url: str
    collected_at: str
    tool: str
    surface: str
    content_hash: str

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
    citation: Any
    text: str

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GroundingPassage:
        kwargs: dict[str, Any] = {}
        if 'citation' in data:
            kwargs['citation'] = data['citation']
        if 'text' in data:
            kwargs['text'] = data['text']
        return cls(**kwargs)

@dataclass
class HandoverMachineRequest:
    machine_id: str
    target_state: Any | None = None
    funding_source: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
class HandoverMachineRequestBody:
    target_state: Any | None = None
    funding_source: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> HandoverMachineRequestBody:
        kwargs: dict[str, Any] = {}
        if 'target_state' in data:
            kwargs['target_state'] = data['target_state']
        if 'funding_source' in data:
            kwargs['funding_source'] = data['funding_source']
        return cls(**kwargs)

@dataclass
class HandoverMachineResponse:
    object: str
    machine: Any

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> HandoverMachineResponse:
        kwargs: dict[str, Any] = {}
        if 'object' in data:
            kwargs['object'] = data['object']
        if 'machine' in data:
            kwargs['machine'] = data['machine']
        return cls(**kwargs)

class HandoverState(str, Enum):
    CREDIT_DEMO = 'credit_demo'
    HANDED_OVER = 'handed_over'
    CLIENT_OWNED = 'client_owned'
    SERVERLESS_SHARED = 'serverless_shared'

@dataclass
class HealthCheckRequest:
    def to_dict(self) -> dict[str, Any]:
        return {}

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> HealthCheckRequest:
        return cls()

@dataclass
class HealthCheckResponse:
    status: str

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> HealthCheckResponse:
        kwargs: dict[str, Any] = {}
        if 'status' in data:
            kwargs['status'] = data['status']
        return cls(**kwargs)

@dataclass
class HeartbeatDeviceRequest:
    device_id: str
    hostname: str
    os: str
    arch: str
    device_kind: Any
    pq_pubkey_fingerprint: str
    user_id: str | None = None
    display_name: str | None = None
    iroh_node_id: str | None = None
    tailscale_ip: str | None = None
    lan_ip: str | None = None
    hosted_bot_ids: list[str] | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> HeartbeatDeviceRequest:
        kwargs: dict[str, Any] = {}
        if 'device_id' in data:
            kwargs['device_id'] = data['device_id']
        if 'hostname' in data:
            kwargs['hostname'] = data['hostname']
        if 'os' in data:
            kwargs['os'] = data['os']
        if 'arch' in data:
            kwargs['arch'] = data['arch']
        if 'device_kind' in data:
            kwargs['device_kind'] = data['device_kind']
        if 'pq_pubkey_fingerprint' in data:
            kwargs['pq_pubkey_fingerprint'] = data['pq_pubkey_fingerprint']
        if 'user_id' in data:
            kwargs['user_id'] = data['user_id']
        if 'display_name' in data:
            kwargs['display_name'] = data['display_name']
        if 'iroh_node_id' in data:
            kwargs['iroh_node_id'] = data['iroh_node_id']
        if 'tailscale_ip' in data:
            kwargs['tailscale_ip'] = data['tailscale_ip']
        if 'lan_ip' in data:
            kwargs['lan_ip'] = data['lan_ip']
        if 'hosted_bot_ids' in data:
            kwargs['hosted_bot_ids'] = data['hosted_bot_ids']
        return cls(**kwargs)

@dataclass
class HeartbeatDeviceResponse:
    device_id: str
    org_id: str
    user_id: str
    hostname: str
    display_name: str
    os: str
    arch: str
    device_kind: Any
    pq_pubkey_fingerprint: str
    online: bool
    preferred_transport: Any
    last_seen_at: str
    created_at: str
    iroh_node_id: str | None = None
    tailscale_ip: str | None = None
    lan_ip: str | None = None
    hosted_bot_ids: list[str] | None = None
    available_transports: list[DeviceTransport] | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
        if 'pq_pubkey_fingerprint' in data:
            kwargs['pq_pubkey_fingerprint'] = data['pq_pubkey_fingerprint']
        if 'online' in data:
            kwargs['online'] = data['online']
        if 'preferred_transport' in data:
            kwargs['preferred_transport'] = data['preferred_transport']
        if 'last_seen_at' in data:
            kwargs['last_seen_at'] = data['last_seen_at']
        if 'created_at' in data:
            kwargs['created_at'] = data['created_at']
        if 'iroh_node_id' in data:
            kwargs['iroh_node_id'] = data['iroh_node_id']
        if 'tailscale_ip' in data:
            kwargs['tailscale_ip'] = data['tailscale_ip']
        if 'lan_ip' in data:
            kwargs['lan_ip'] = data['lan_ip']
        if 'hosted_bot_ids' in data:
            kwargs['hosted_bot_ids'] = data['hosted_bot_ids']
        if 'available_transports' in data:
            kwargs['available_transports'] = data['available_transports']
        return cls(**kwargs)

@dataclass
class IncomingObservation:
    target_eigna_model_id: str
    source_harness: str
    scrubbed_prompt: str
    scrubbed_response: str
    shareable: bool
    sharing_reason: str
    id: str | None = None
    org_id: str | None = None
    routing_lane: str | None = None
    training_pipeline: str | None = None
    accepted: bool | None = None
    skipped: bool | None = None
    synced: bool | None = None
    redaction_count: int | None = None
    message_id: str | None = None
    created_at: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> IncomingObservation:
        kwargs: dict[str, Any] = {}
        if 'target_eigna_model_id' in data:
            kwargs['target_eigna_model_id'] = data['target_eigna_model_id']
        if 'source_harness' in data:
            kwargs['source_harness'] = data['source_harness']
        if 'scrubbed_prompt' in data:
            kwargs['scrubbed_prompt'] = data['scrubbed_prompt']
        if 'scrubbed_response' in data:
            kwargs['scrubbed_response'] = data['scrubbed_response']
        if 'shareable' in data:
            kwargs['shareable'] = data['shareable']
        if 'sharing_reason' in data:
            kwargs['sharing_reason'] = data['sharing_reason']
        if 'id' in data:
            kwargs['id'] = data['id']
        if 'org_id' in data:
            kwargs['org_id'] = data['org_id']
        if 'routing_lane' in data:
            kwargs['routing_lane'] = data['routing_lane']
        if 'training_pipeline' in data:
            kwargs['training_pipeline'] = data['training_pipeline']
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
class IndexDocumentRequest:
    id: str

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> IndexDocumentRequest:
        kwargs: dict[str, Any] = {}
        if 'id' in data:
            kwargs['id'] = data['id']
        return cls(**kwargs)

@dataclass
class IndexDocumentResponse:
    id: str
    state: str
    version: int
    memory_id: str

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
class IngestBucketItemRequest:
    source_url: str | None = None
    idempotency_key: str | None = None
    grant: Any | None = None
    observation: Any | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
    object: str
    status: str
    job: Any | None = None
    source_id: str | None = None
    observation: Any | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
class IngestObservationRequest:
    target_eigna_model_id: str
    source_harness: str
    scrubbed_prompt: str
    scrubbed_response: str
    shareable: bool
    sharing_reason: str
    id: str | None = None
    routing_lane: str | None = None
    training_pipeline: str | None = None
    accepted: bool | None = None
    message_id: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> IngestObservationRequest:
        kwargs: dict[str, Any] = {}
        if 'target_eigna_model_id' in data:
            kwargs['target_eigna_model_id'] = data['target_eigna_model_id']
        if 'source_harness' in data:
            kwargs['source_harness'] = data['source_harness']
        if 'scrubbed_prompt' in data:
            kwargs['scrubbed_prompt'] = data['scrubbed_prompt']
        if 'scrubbed_response' in data:
            kwargs['scrubbed_response'] = data['scrubbed_response']
        if 'shareable' in data:
            kwargs['shareable'] = data['shareable']
        if 'sharing_reason' in data:
            kwargs['sharing_reason'] = data['sharing_reason']
        if 'id' in data:
            kwargs['id'] = data['id']
        if 'routing_lane' in data:
            kwargs['routing_lane'] = data['routing_lane']
        if 'training_pipeline' in data:
            kwargs['training_pipeline'] = data['training_pipeline']
        if 'accepted' in data:
            kwargs['accepted'] = data['accepted']
        if 'message_id' in data:
            kwargs['message_id'] = data['message_id']
        return cls(**kwargs)

@dataclass
class IngestObservationResponse:
    object: str
    status: str
    observation: Any

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
class ListBucketItemsRequest:
    def to_dict(self) -> dict[str, Any]:
        return {}

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ListBucketItemsRequest:
        return cls()

@dataclass
class ListBucketItemsResponse:
    object: str
    revision: int
    items: list[BucketItem] | None = None
    jobs: list[CollectionJobStatus] | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ListBucketItemsResponse:
        kwargs: dict[str, Any] = {}
        if 'object' in data:
            kwargs['object'] = data['object']
        if 'revision' in data:
            kwargs['revision'] = data['revision']
        if 'items' in data:
            kwargs['items'] = data['items']
        if 'jobs' in data:
            kwargs['jobs'] = data['jobs']
        return cls(**kwargs)

@dataclass
class ListDevicesRequest:
    def to_dict(self) -> dict[str, Any]:
        return {}

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ListDevicesRequest:
        return cls()

@dataclass
class ListDevicesResponse:
    object: str
    org_id: str
    data: list[DeviceRecord] | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
class ListMachinesRequest:
    def to_dict(self) -> dict[str, Any]:
        return {}

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ListMachinesRequest:
        return cls()

@dataclass
class ListMachinesResponse:
    object: str
    org_id: str
    data: list[ComputeMachine] | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
class ListModelsRequest:
    def to_dict(self) -> dict[str, Any]:
        return {}

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ListModelsRequest:
        return cls()

@dataclass
class ListModelsResponse:
    object: str
    data: list[ModelSummary] | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ListModelsResponse:
        kwargs: dict[str, Any] = {}
        if 'object' in data:
            kwargs['object'] = data['object']
        if 'data' in data:
            kwargs['data'] = data['data']
        return cls(**kwargs)

@dataclass
class ListObservationsRequest:
    model_id: str | None = None
    limit: int | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
    object: str
    org_id: str
    data: list[StoredObservation] | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
class ListPluginsRequest:
    tab: Any
    limit: int | None = None
    cursor: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
    company_corpo_usage: Any
    items: list[PluginSummary] | None = None
    next_cursor: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ListPluginsResponse:
        kwargs: dict[str, Any] = {}
        if 'company_corpo_usage' in data:
            kwargs['company_corpo_usage'] = data['company_corpo_usage']
        if 'items' in data:
            kwargs['items'] = data['items']
        if 'next_cursor' in data:
            kwargs['next_cursor'] = data['next_cursor']
        return cls(**kwargs)

@dataclass
class ListVaultRecordsRequest:
    kind: str | None = None
    limit: int | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
    object: str
    data: list[VaultRecordSummary] | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ListVaultRecordsResponse:
        kwargs: dict[str, Any] = {}
        if 'object' in data:
            kwargs['object'] = data['object']
        if 'data' in data:
            kwargs['data'] = data['data']
        return cls(**kwargs)

@dataclass
class McpJsonRpcError:
    code: int
    message: str

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> McpJsonRpcError:
        kwargs: dict[str, Any] = {}
        if 'code' in data:
            kwargs['code'] = data['code']
        if 'message' in data:
            kwargs['message'] = data['message']
        return cls(**kwargs)

@dataclass
class ModelCapabilities:
    chat: bool
    image: bool
    video: bool
    embedding: bool
    rerank: bool
    audio_transcription: bool

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
        return cls(**kwargs)

@dataclass
class ModelSummary:
    id: str
    object: str
    created: int
    owned_by: str
    readiness: str | None = None
    missing: list[str] | None = None
    name: str | None = None
    business: str | None = None
    variant: str | None = None
    kind: str | None = None
    version: str | None = None
    can_share: bool | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
        return cls(**kwargs)

@dataclass
class PluginPartCount:
    kind: str
    count: int

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> PluginPartCount:
        kwargs: dict[str, Any] = {}
        if 'kind' in data:
            kwargs['kind'] = data['kind']
        if 'count' in data:
            kwargs['count'] = data['count']
        return cls(**kwargs)

@dataclass
class PluginSummary:
    id: str
    org_id: str
    name: str
    kind: str
    visibility: str
    state: str
    approval_state: str
    created_at: str
    updated_at: str
    owner_id: str | None = None
    picture_ref: str | None = None
    part_counts: list[PluginPartCount] | None = None
    source_listing_id: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> PluginSummary:
        kwargs: dict[str, Any] = {}
        if 'id' in data:
            kwargs['id'] = data['id']
        if 'org_id' in data:
            kwargs['org_id'] = data['org_id']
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
        if 'created_at' in data:
            kwargs['created_at'] = data['created_at']
        if 'updated_at' in data:
            kwargs['updated_at'] = data['updated_at']
        if 'owner_id' in data:
            kwargs['owner_id'] = data['owner_id']
        if 'picture_ref' in data:
            kwargs['picture_ref'] = data['picture_ref']
        if 'part_counts' in data:
            kwargs['part_counts'] = data['part_counts']
        if 'source_listing_id' in data:
            kwargs['source_listing_id'] = data['source_listing_id']
        return cls(**kwargs)

class PluginTab(str, Enum):
    EXTERNAL = 'external'
    COMPANY = 'company'
    MINE = 'mine'

@dataclass
class PluginUsageQuota:
    state: str
    used: int | None = None
    limit: int | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
class PollDeviceRelayRequest:
    device_id: str
    limit: int | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
    object: str
    org_id: str
    device_id: str
    data: list[DeviceRelayEnvelope] | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
class PutVaultPublicKeyRequest:
    public_identity: Any

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> PutVaultPublicKeyRequest:
        kwargs: dict[str, Any] = {}
        if 'public_identity' in data:
            kwargs['public_identity'] = data['public_identity']
        return cls(**kwargs)

@dataclass
class PutVaultPublicKeyResponse:
    suite: str
    fingerprint: str
    public_identity: Any
    updated_at: str

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
class PutVaultRecordRequest:
    record_id: str
    kind: str
    envelope: Any

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
class PutVaultRecordRequestBody:
    kind: str
    envelope: Any

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> PutVaultRecordRequestBody:
        kwargs: dict[str, Any] = {}
        if 'kind' in data:
            kwargs['kind'] = data['kind']
        if 'envelope' in data:
            kwargs['envelope'] = data['envelope']
        return cls(**kwargs)

@dataclass
class PutVaultRecordResponse:
    record_id: str
    kind: str
    uri: str
    owner_fingerprint: str
    ciphertext_sha256: str
    created_at: str
    updated_at: str

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
class QueryRagRequest:
    question: str

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> QueryRagRequest:
        kwargs: dict[str, Any] = {}
        if 'question' in data:
            kwargs['question'] = data['question']
        return cls(**kwargs)

@dataclass
class QueryRagResponse:
    answer_kind: str
    answer: str
    snapshot: Any
    insufficient_evidence: bool
    passages: list[GroundingPassage] | None = None
    citations: list[GroundingCitation] | None = None
    limitations: list[str] | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> QueryRagResponse:
        kwargs: dict[str, Any] = {}
        if 'answer_kind' in data:
            kwargs['answer_kind'] = data['answer_kind']
        if 'answer' in data:
            kwargs['answer'] = data['answer']
        if 'snapshot' in data:
            kwargs['snapshot'] = data['snapshot']
        if 'insufficient_evidence' in data:
            kwargs['insufficient_evidence'] = data['insufficient_evidence']
        if 'passages' in data:
            kwargs['passages'] = data['passages']
        if 'citations' in data:
            kwargs['citations'] = data['citations']
        if 'limitations' in data:
            kwargs['limitations'] = data['limitations']
        return cls(**kwargs)

@dataclass
class QuerySnapshot:
    snapshot_id: str
    grant_revision: int
    resource_revision: int
    created_at: str
    units: list[UnitVersionRef] | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> QuerySnapshot:
        kwargs: dict[str, Any] = {}
        if 'snapshot_id' in data:
            kwargs['snapshot_id'] = data['snapshot_id']
        if 'grant_revision' in data:
            kwargs['grant_revision'] = data['grant_revision']
        if 'resource_revision' in data:
            kwargs['resource_revision'] = data['resource_revision']
        if 'created_at' in data:
            kwargs['created_at'] = data['created_at']
        if 'units' in data:
            kwargs['units'] = data['units']
        return cls(**kwargs)

@dataclass
class RegisterMachineRequest:
    machine_id: str
    compute_tenancy: Any
    gpu_product: str
    funding_source: str
    max_orgs_per_machine: int | None = None
    serverless_opt_in: bool | None = None
    handover_state: Any | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RegisterMachineRequest:
        kwargs: dict[str, Any] = {}
        if 'machine_id' in data:
            kwargs['machine_id'] = data['machine_id']
        if 'compute_tenancy' in data:
            kwargs['compute_tenancy'] = data['compute_tenancy']
        if 'gpu_product' in data:
            kwargs['gpu_product'] = data['gpu_product']
        if 'funding_source' in data:
            kwargs['funding_source'] = data['funding_source']
        if 'max_orgs_per_machine' in data:
            kwargs['max_orgs_per_machine'] = data['max_orgs_per_machine']
        if 'serverless_opt_in' in data:
            kwargs['serverless_opt_in'] = data['serverless_opt_in']
        if 'handover_state' in data:
            kwargs['handover_state'] = data['handover_state']
        return cls(**kwargs)

@dataclass
class RegisterMachineResponse:
    object: str
    machine: Any

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RegisterMachineResponse:
        kwargs: dict[str, Any] = {}
        if 'object' in data:
            kwargs['object'] = data['object']
        if 'machine' in data:
            kwargs['machine'] = data['machine']
        return cls(**kwargs)

@dataclass
class RerankRequest:
    model: str
    query: str
    documents: list[str] | None = None
    top_n: int | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
    model: str
    results: list[RerankResult] | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RerankResponse:
        kwargs: dict[str, Any] = {}
        if 'model' in data:
            kwargs['model'] = data['model']
        if 'results' in data:
            kwargs['results'] = data['results']
        return cls(**kwargs)

@dataclass
class RerankResult:
    index: int
    relevance_score: float

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RerankResult:
        kwargs: dict[str, Any] = {}
        if 'index' in data:
            kwargs['index'] = data['index']
        if 'relevance_score' in data:
            kwargs['relevance_score'] = data['relevance_score']
        return cls(**kwargs)

@dataclass
class ResponseContentPart:
    type: str
    text: str

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ResponseContentPart:
        kwargs: dict[str, Any] = {}
        if 'type' in data:
            kwargs['type'] = data['type']
        if 'text' in data:
            kwargs['text'] = data['text']
        return cls(**kwargs)

@dataclass
class ResponseFormat:
    type: str

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ResponseFormat:
        kwargs: dict[str, Any] = {}
        if 'type' in data:
            kwargs['type'] = data['type']
        return cls(**kwargs)

@dataclass
class ResponseOutputItem:
    id: str
    type: str
    status: str
    role: str
    content: list[ResponseContentPart] | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
    input_tokens: int
    output_tokens: int
    total_tokens: int

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
class SealedBenchmarkReport:
    sealed_gate_passed: bool
    baseline_score: float
    candidate_score: float
    secret_refusal_rate: float

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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

class SharingDisposition(str, Enum):
    SHAREABLE = 'shareable'
    NOT_SHAREABLE = 'not_shareable'

@dataclass
class SharingLabel:
    shareable: bool
    sharing: Any
    sharing_reason: str

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
class StoredObservation:
    id: str
    org_id: str
    target_eigna_model_id: str
    source_harness: str
    routing_lane: str
    scrubbed_prompt: str
    scrubbed_response: str
    shareable: bool
    sharing_reason: str
    accepted: bool
    server_redactions: int
    created_at: str
    training_cycle_id: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
        if 'server_redactions' in data:
            kwargs['server_redactions'] = data['server_redactions']
        if 'created_at' in data:
            kwargs['created_at'] = data['created_at']
        if 'training_cycle_id' in data:
            kwargs['training_cycle_id'] = data['training_cycle_id']
        return cls(**kwargs)

@dataclass
class StreamOptions:
    include_usage: bool

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> StreamOptions:
        kwargs: dict[str, Any] = {}
        if 'include_usage' in data:
            kwargs['include_usage'] = data['include_usage']
        return cls(**kwargs)

@dataclass
class SubmitFeedbackRequest:
    completion_id: str
    model_version: str
    rating: Any
    training_consent: bool
    reason: str | None = None
    corrected_answer: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
    completion_id: str
    rating: Any
    training_consent: bool

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
class TokenUsage:
    prompt_tokens: int
    completion_tokens: int
    total_tokens: int

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
class UnitVersionRef:
    unit_id: str
    version: int
    content_sha256: str

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
class UploadDocumentRequest:
    text: str
    source: str
    consent_ref: str
    lineage_ref: str
    sharing: Any
    sharing_reason: str
    source_url: str | None = None
    collected_at: str | None = None
    tool: str | None = None
    surface: str | None = None
    content_hash: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
    id: str
    org: str
    state: str
    consent_ref: str
    lineage_ref: str
    source_url: str | None = None
    collected_at: str | None = None
    tool: str | None = None
    surface: str | None = None
    content_hash: str | None = None

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
class VaultEnvelope:
    schema: str
    suite: str
    kem: str
    aead: str
    sig: str
    uri: str
    aad: str
    ephemeral_x25519_pk: str
    mlkem_ct: str
    nonce: str
    ciphertext: str
    ed25519_sig: str
    mldsa_sig: str
    sender_fingerprint: str

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
class VaultPublicIdentity:
    suite: str
    x25519_pk: str
    mlkem1024_pk: str
    ed25519_pk: str
    mldsa87_pk: str

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
class VaultRecord:
    record_id: str
    kind: str
    uri: str
    owner_fingerprint: str
    ciphertext_sha256: str
    envelope: Any
    created_at: str
    updated_at: str

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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
class VaultRecordSummary:
    record_id: str
    kind: str
    uri: str
    owner_fingerprint: str
    ciphertext_sha256: str
    created_at: str
    updated_at: str

    _WIRE_MAP = {}

    def to_dict(self) -> dict[str, Any]:
        return _model_to_dict(self, self._WIRE_MAP)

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

OPENAPI_SCHEMA_NAMES: tuple[str, ...] = (
    'AutoLearningCycle',
    'AutoLearningCycleStatus',
    'BillingTier',
    'BucketItem',
    'CallMcpRequest',
    'CallMcpResponse',
    'CapabilityEntry',
    'CapabilityModelSummary',
    'ChatCompletionChoice',
    'ChatFunctionDefinition',
    'ChatMessage',
    'ChatTool',
    'ChatToolCall',
    'ChatToolCallFunction',
    'CollectedUnit',
    'CollectionJobRef',
    'CollectionJobStatus',
    'ComputeMachine',
    'ComputeTenancy',
    'CreateChatCompletionRequest',
    'CreateChatCompletionResponse',
    'CreateEmbeddingRequest',
    'CreateEmbeddingResponse',
    'CreateImageGenerationRequest',
    'CreateImageGenerationResponse',
    'CreateResponseRequest',
    'CreateResponseResponse',
    'CreateTranscriptionRequest',
    'CreateTranscriptionResponse',
    'CreateVideoGenerationRequest',
    'CreateVideoGenerationResponse',
    'DeleteDeviceRequest',
    'DeleteDeviceResponse',
    'DeleteDocumentRequest',
    'DeleteDocumentResponse',
    'DeleteVaultRecordRequest',
    'DeleteVaultRecordResponse',
    'DeviceKind',
    'DeviceRecord',
    'DeviceRelayEnvelope',
    'DeviceTransport',
    'EmbeddingItem',
    'EmbeddingUsage',
    'Empty',
    'EnqueueDeviceRelayRequest',
    'EnqueueDeviceRelayRequestBody',
    'EnqueueDeviceRelayResponse',
    'ErrorDetail',
    'ErrorResponse',
    'EvaluateAutoLearningRequest',
    'EvaluateAutoLearningResponse',
    'ExpertSummary',
    'FeedbackRating',
    'GeneratedImage',
    'GetAutoLearningStatusRequest',
    'GetAutoLearningStatusResponse',
    'GetCapabilitiesRequest',
    'GetCapabilitiesResponse',
    'GetCostRequest',
    'GetCostResponse',
    'GetDocumentRequest',
    'GetDocumentResponse',
    'GetPluginRequest',
    'GetPluginResponse',
    'GetUsageRequest',
    'GetUsageResponse',
    'GetVaultPublicKeyRequest',
    'GetVaultPublicKeyResponse',
    'GetVaultRecordRequest',
    'GetVaultRecordResponse',
    'GrantSelector',
    'GroundingCitation',
    'GroundingPassage',
    'HandoverMachineRequest',
    'HandoverMachineRequestBody',
    'HandoverMachineResponse',
    'HandoverState',
    'HealthCheckRequest',
    'HealthCheckResponse',
    'HeartbeatDeviceRequest',
    'HeartbeatDeviceResponse',
    'IncomingObservation',
    'IndexDocumentRequest',
    'IndexDocumentResponse',
    'IngestBucketItemRequest',
    'IngestBucketItemResponse',
    'IngestObservationRequest',
    'IngestObservationResponse',
    'ListBucketItemsRequest',
    'ListBucketItemsResponse',
    'ListDevicesRequest',
    'ListDevicesResponse',
    'ListMachinesRequest',
    'ListMachinesResponse',
    'ListModelsRequest',
    'ListModelsResponse',
    'ListObservationsRequest',
    'ListObservationsResponse',
    'ListPluginsRequest',
    'ListPluginsResponse',
    'ListVaultRecordsRequest',
    'ListVaultRecordsResponse',
    'McpJsonRpcError',
    'ModelCapabilities',
    'ModelSummary',
    'PluginPartCount',
    'PluginSummary',
    'PluginTab',
    'PluginUsageQuota',
    'PollDeviceRelayRequest',
    'PollDeviceRelayResponse',
    'PutVaultPublicKeyRequest',
    'PutVaultPublicKeyResponse',
    'PutVaultRecordRequest',
    'PutVaultRecordRequestBody',
    'PutVaultRecordResponse',
    'QueryRagRequest',
    'QueryRagResponse',
    'QuerySnapshot',
    'RegisterMachineRequest',
    'RegisterMachineResponse',
    'RerankRequest',
    'RerankResponse',
    'RerankResult',
    'ResponseContentPart',
    'ResponseFormat',
    'ResponseOutputItem',
    'ResponseUsage',
    'SealedBenchmarkReport',
    'SharingDisposition',
    'SharingLabel',
    'StoredObservation',
    'StreamOptions',
    'SubmitFeedbackRequest',
    'SubmitFeedbackResponse',
    'TokenUsage',
    'UnitVersionRef',
    'UploadDocumentRequest',
    'UploadDocumentResponse',
    'VaultEnvelope',
    'VaultPublicIdentity',
    'VaultRecord',
    'VaultRecordSummary',
)

OPENAPI_OPERATIONS: dict[str, tuple[str, str]] = {
    "healthCheck": ("GET", "/health"),
    "callMcp": ("POST", "/mcp"),
    "createTranscription": ("POST", "/v1/audio/transcriptions"),
    "evaluateAutoLearning": ("POST", "/v1/auto-learning/evaluate"),
    "getAutoLearningStatus": ("GET", "/v1/auto-learning/status"),
    "getCapabilities": ("GET", "/v1/capabilities"),
    "createChatCompletion": ("POST", "/v1/chat/completions"),
    "listBucketItems": ("GET", "/v1/collector/bucket"),
    "ingestBucketItem": ("POST", "/v1/collector/bucket"),
    "listObservations": ("GET", "/v1/collector/observations"),
    "ingestObservation": ("POST", "/v1/collector/observations"),
    "listComputeMachines": ("GET", "/v1/compute/machines"),
    "registerComputeMachine": ("POST", "/v1/compute/machines"),
    "handoverComputeMachine": ("POST", "/v1/compute/machines/{machine_id}/handover"),
    "getCost": ("GET", "/v1/cost"),
    "listDevices": ("GET", "/v1/devices"),
    "heartbeatDevice": ("POST", "/v1/devices/heartbeat"),
    "deleteDevice": ("DELETE", "/v1/devices/{device_id}"),
    "pollDeviceRelay": ("GET", "/v1/devices/{device_id}/relay"),
    "enqueueDeviceRelay": ("POST", "/v1/devices/{device_id}/relay"),
    "uploadDocument": ("POST", "/v1/documents"),
    "getDocument": ("GET", "/v1/documents/{id}"),
    "deleteDocument": ("DELETE", "/v1/documents/{id}"),
    "indexDocument": ("POST", "/v1/documents/{id}/index"),
    "createEmbedding": ("POST", "/v1/embeddings"),
    "submitFeedback": ("POST", "/v1/feedback"),
    "createImageGeneration": ("POST", "/v1/images/generations"),
    "listModels": ("GET", "/v1/models"),
    "listPlugins": ("GET", "/v1/plugins"),
    "getPlugin": ("GET", "/v1/plugins/{plugin_id}"),
    "queryRag": ("POST", "/v1/rag/query"),
    "rerankDocuments": ("POST", "/v1/rerank"),
    "createResponse": ("POST", "/v1/responses"),
    "getUsage": ("GET", "/v1/usage"),
    "getVaultPublicKey": ("GET", "/v1/vault/public-key"),
    "putVaultPublicKey": ("PUT", "/v1/vault/public-key"),
    "listVaultRecords": ("GET", "/v1/vault/records"),
    "getVaultRecord": ("GET", "/v1/vault/records/{record_id}"),
    "putVaultRecord": ("PUT", "/v1/vault/records/{record_id}"),
    "deleteVaultRecord": ("DELETE", "/v1/vault/records/{record_id}"),
    "createVideoGeneration": ("POST", "/v1/videos"),
}
