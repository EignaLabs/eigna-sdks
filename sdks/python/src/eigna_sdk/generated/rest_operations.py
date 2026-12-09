"""Auto-generated OpenAPI operation bindings from contracts/eigna-public-rest.openapi.json.

Do not edit by hand. Regenerate with `python3 scripts/generate-python-contracts.py`.
"""

from __future__ import annotations

import re
import urllib.parse
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class OpenApiOperationSpec:
    operation_id: str
    method_name: str
    method: str
    path: str
    path_params: tuple[str, ...]
    has_body: bool


OPENAPI_OPERATION_SPECS: dict[str, OpenApiOperationSpec] = {
    "healthCheck": OpenApiOperationSpec(operation_id="healthCheck", method_name="health_check", method="GET", path="/health", path_params=(), has_body=False),
    "callMcp": OpenApiOperationSpec(operation_id="callMcp", method_name="call_mcp", method="POST", path="/mcp", path_params=(), has_body=True),
    "createTranscription": OpenApiOperationSpec(operation_id="createTranscription", method_name="create_transcription", method="POST", path="/v1/audio/transcriptions", path_params=(), has_body=True),
    "evaluateAutoLearning": OpenApiOperationSpec(operation_id="evaluateAutoLearning", method_name="evaluate_auto_learning", method="POST", path="/v1/auto-learning/evaluate", path_params=(), has_body=True),
    "getAutoLearningStatus": OpenApiOperationSpec(operation_id="getAutoLearningStatus", method_name="get_auto_learning_status", method="GET", path="/v1/auto-learning/status", path_params=(), has_body=False),
    "getCloudBillingCatalog": OpenApiOperationSpec(operation_id="getCloudBillingCatalog", method_name="get_cloud_billing_catalog", method="GET", path="/v1/billing/cloud/catalog", path_params=(), has_body=False),
    "createCloudCheckout": OpenApiOperationSpec(operation_id="createCloudCheckout", method_name="create_cloud_checkout", method="POST", path="/v1/billing/cloud/checkout", path_params=(), has_body=True),
    "getCloudCheckoutStatus": OpenApiOperationSpec(operation_id="getCloudCheckoutStatus", method_name="get_cloud_checkout_status", method="GET", path="/v1/billing/cloud/checkout/status", path_params=(), has_body=False),
    "createCloudBillingPortalSession": OpenApiOperationSpec(operation_id="createCloudBillingPortalSession", method_name="create_cloud_billing_portal_session", method="POST", path="/v1/billing/cloud/portal", path_params=(), has_body=True),
    "getCloudBillingStatus": OpenApiOperationSpec(operation_id="getCloudBillingStatus", method_name="get_cloud_billing_status", method="GET", path="/v1/billing/cloud/status", path_params=(), has_body=False),
    "generateBotAvatar": OpenApiOperationSpec(operation_id="generateBotAvatar", method_name="generate_bot_avatar", method="POST", path="/v1/bots/avatar", path_params=(), has_body=True),
    "listBotRoutines": OpenApiOperationSpec(operation_id="listBotRoutines", method_name="list_bot_routines", method="GET", path="/v1/bots/routines", path_params=(), has_body=False),
    "listBotRoutineRuns": OpenApiOperationSpec(operation_id="listBotRoutineRuns", method_name="list_bot_routine_runs", method="GET", path="/v1/bots/routines/runs", path_params=(), has_body=False),
    "upsertBotRoutine": OpenApiOperationSpec(operation_id="upsertBotRoutine", method_name="upsert_bot_routine", method="PUT", path="/v1/bots/routines/{routine_id}", path_params=('routine_id',), has_body=True),
    "deleteBotRoutine": OpenApiOperationSpec(operation_id="deleteBotRoutine", method_name="delete_bot_routine", method="DELETE", path="/v1/bots/routines/{routine_id}", path_params=('routine_id',), has_body=False),
    "runBotRoutine": OpenApiOperationSpec(operation_id="runBotRoutine", method_name="run_bot_routine", method="POST", path="/v1/bots/routines/{routine_id}/run", path_params=('routine_id',), has_body=False),
    "runBotDuplexVoice": OpenApiOperationSpec(operation_id="runBotDuplexVoice", method_name="run_bot_duplex_voice", method="POST", path="/v1/bots/voice/duplex", path_params=(), has_body=True),
    "synthesizeBotSpeech": OpenApiOperationSpec(operation_id="synthesizeBotSpeech", method_name="synthesize_bot_speech", method="POST", path="/v1/bots/voice/speech", path_params=(), has_body=True),
    "listBotVoices": OpenApiOperationSpec(operation_id="listBotVoices", method_name="list_bot_voices", method="GET", path="/v1/bots/voices", path_params=(), has_body=False),
    "cloneBotVoice": OpenApiOperationSpec(operation_id="cloneBotVoice", method_name="clone_bot_voice", method="POST", path="/v1/bots/voices/clone", path_params=(), has_body=True),
    "getCapabilities": OpenApiOperationSpec(operation_id="getCapabilities", method_name="get_capabilities", method="GET", path="/v1/capabilities", path_params=(), has_body=False),
    "createChatCompletion": OpenApiOperationSpec(operation_id="createChatCompletion", method_name="create_chat_completion", method="POST", path="/v1/chat/completions", path_params=(), has_body=True),
    "listCloudVms": OpenApiOperationSpec(operation_id="listCloudVms", method_name="list_cloud_vms", method="GET", path="/v1/cloud-vms", path_params=(), has_body=False),
    "createCloudVm": OpenApiOperationSpec(operation_id="createCloudVm", method_name="create_cloud_vm", method="POST", path="/v1/cloud-vms", path_params=(), has_body=True),
    "deleteCloudVm": OpenApiOperationSpec(operation_id="deleteCloudVm", method_name="delete_cloud_vm", method="DELETE", path="/v1/cloud-vms/{bot_id}", path_params=('bot_id',), has_body=False),
    "listCloudVmChannels": OpenApiOperationSpec(operation_id="listCloudVmChannels", method_name="list_cloud_vm_channels", method="GET", path="/v1/cloud-vms/{bot_id}/channels", path_params=('bot_id',), has_body=False),
    "actOnCloudVmChannel": OpenApiOperationSpec(operation_id="actOnCloudVmChannel", method_name="act_on_cloud_vm_channel", method="POST", path="/v1/cloud-vms/{bot_id}/channels/{channel}/action", path_params=('bot_id', 'channel'), has_body=True),
    "pairCloudVmChannel": OpenApiOperationSpec(operation_id="pairCloudVmChannel", method_name="pair_cloud_vm_channel", method="POST", path="/v1/cloud-vms/{bot_id}/channels/{channel}/pair", path_params=('bot_id', 'channel'), has_body=True),
    "execCloudVm": OpenApiOperationSpec(operation_id="execCloudVm", method_name="exec_cloud_vm", method="POST", path="/v1/cloud-vms/{bot_id}/exec", path_params=('bot_id',), has_body=True),
    "listCloudVmFiles": OpenApiOperationSpec(operation_id="listCloudVmFiles", method_name="list_cloud_vm_files", method="GET", path="/v1/cloud-vms/{bot_id}/files", path_params=('bot_id',), has_body=False),
    "clearCloudVmFiles": OpenApiOperationSpec(operation_id="clearCloudVmFiles", method_name="clear_cloud_vm_files", method="DELETE", path="/v1/cloud-vms/{bot_id}/files", path_params=('bot_id',), has_body=False),
    "sendCloudVmInput": OpenApiOperationSpec(operation_id="sendCloudVmInput", method_name="send_cloud_vm_input", method="POST", path="/v1/cloud-vms/{bot_id}/input", path_params=('bot_id',), has_body=True),
    "pauseCloudVm": OpenApiOperationSpec(operation_id="pauseCloudVm", method_name="pause_cloud_vm", method="POST", path="/v1/cloud-vms/{bot_id}/pause", path_params=('bot_id',), has_body=False),
    "rebuildCloudVm": OpenApiOperationSpec(operation_id="rebuildCloudVm", method_name="rebuild_cloud_vm", method="POST", path="/v1/cloud-vms/{bot_id}/rebuild", path_params=('bot_id',), has_body=True),
    "getCloudVmScreen": OpenApiOperationSpec(operation_id="getCloudVmScreen", method_name="get_cloud_vm_screen", method="GET", path="/v1/cloud-vms/{bot_id}/screen", path_params=('bot_id',), has_body=False),
    "runCloudVmTerminal": OpenApiOperationSpec(operation_id="runCloudVmTerminal", method_name="run_cloud_vm_terminal", method="POST", path="/v1/cloud-vms/{bot_id}/terminal", path_params=('bot_id',), has_body=True),
    "syncCloudVmVault": OpenApiOperationSpec(operation_id="syncCloudVmVault", method_name="sync_cloud_vm_vault", method="PUT", path="/v1/cloud-vms/{bot_id}/vault", path_params=('bot_id',), has_body=True),
    "wakeCloudVm": OpenApiOperationSpec(operation_id="wakeCloudVm", method_name="wake_cloud_vm", method="POST", path="/v1/cloud-vms/{bot_id}/wake", path_params=('bot_id',), has_body=False),
    "listBucketItems": OpenApiOperationSpec(operation_id="listBucketItems", method_name="list_bucket_items", method="GET", path="/v1/collector/bucket", path_params=(), has_body=False),
    "ingestBucketItem": OpenApiOperationSpec(operation_id="ingestBucketItem", method_name="ingest_bucket_item", method="POST", path="/v1/collector/bucket", path_params=(), has_body=True),
    "listObservations": OpenApiOperationSpec(operation_id="listObservations", method_name="list_observations", method="GET", path="/v1/collector/observations", path_params=(), has_body=False),
    "ingestObservation": OpenApiOperationSpec(operation_id="ingestObservation", method_name="ingest_observation", method="POST", path="/v1/collector/observations", path_params=(), has_body=True),
    "listComputeMachines": OpenApiOperationSpec(operation_id="listComputeMachines", method_name="list_compute_machines", method="GET", path="/v1/compute/machines", path_params=(), has_body=False),
    "registerComputeMachine": OpenApiOperationSpec(operation_id="registerComputeMachine", method_name="register_compute_machine", method="POST", path="/v1/compute/machines", path_params=(), has_body=True),
    "handoverComputeMachine": OpenApiOperationSpec(operation_id="handoverComputeMachine", method_name="handover_compute_machine", method="POST", path="/v1/compute/machines/{machine_id}/handover", path_params=('machine_id',), has_body=True),
    "getCost": OpenApiOperationSpec(operation_id="getCost", method_name="get_cost", method="GET", path="/v1/cost", path_params=(), has_body=False),
    "listDevices": OpenApiOperationSpec(operation_id="listDevices", method_name="list_devices", method="GET", path="/v1/devices", path_params=(), has_body=False),
    "heartbeatDevice": OpenApiOperationSpec(operation_id="heartbeatDevice", method_name="heartbeat_device", method="POST", path="/v1/devices/heartbeat", path_params=(), has_body=True),
    "deleteDevice": OpenApiOperationSpec(operation_id="deleteDevice", method_name="delete_device", method="DELETE", path="/v1/devices/{device_id}", path_params=('device_id',), has_body=False),
    "pollDeviceRelay": OpenApiOperationSpec(operation_id="pollDeviceRelay", method_name="poll_device_relay", method="GET", path="/v1/devices/{device_id}/relay", path_params=('device_id',), has_body=False),
    "enqueueDeviceRelay": OpenApiOperationSpec(operation_id="enqueueDeviceRelay", method_name="enqueue_device_relay", method="POST", path="/v1/devices/{device_id}/relay", path_params=('device_id',), has_body=True),
    "uploadDocument": OpenApiOperationSpec(operation_id="uploadDocument", method_name="upload_document", method="POST", path="/v1/documents", path_params=(), has_body=True),
    "getDocument": OpenApiOperationSpec(operation_id="getDocument", method_name="get_document", method="GET", path="/v1/documents/{id}", path_params=('id',), has_body=False),
    "deleteDocument": OpenApiOperationSpec(operation_id="deleteDocument", method_name="delete_document", method="DELETE", path="/v1/documents/{id}", path_params=('id',), has_body=False),
    "indexDocument": OpenApiOperationSpec(operation_id="indexDocument", method_name="index_document", method="POST", path="/v1/documents/{id}/index", path_params=('id',), has_body=False),
    "createEmbedding": OpenApiOperationSpec(operation_id="createEmbedding", method_name="create_embedding", method="POST", path="/v1/embeddings", path_params=(), has_body=True),
    "submitFeedback": OpenApiOperationSpec(operation_id="submitFeedback", method_name="submit_feedback", method="POST", path="/v1/feedback", path_params=(), has_body=True),
    "createImageGeneration": OpenApiOperationSpec(operation_id="createImageGeneration", method_name="create_image_generation", method="POST", path="/v1/images/generations", path_params=(), has_body=True),
    "listModels": OpenApiOperationSpec(operation_id="listModels", method_name="list_models", method="GET", path="/v1/models", path_params=(), has_body=False),
    "listOnboardingBaseModels": OpenApiOperationSpec(operation_id="listOnboardingBaseModels", method_name="list_onboarding_base_models", method="GET", path="/v1/onboarding/base-models", path_params=(), has_body=False),
    "startOnboardingModelCreation": OpenApiOperationSpec(operation_id="startOnboardingModelCreation", method_name="start_onboarding_model_creation", method="POST", path="/v1/onboarding/model-creations", path_params=(), has_body=True),
    "listPlugins": OpenApiOperationSpec(operation_id="listPlugins", method_name="list_plugins", method="GET", path="/v1/plugins", path_params=(), has_body=False),
    "exchangePluginOauthHandoff": OpenApiOperationSpec(operation_id="exchangePluginOauthHandoff", method_name="exchange_plugin_oauth_handoff", method="POST", path="/v1/plugins/oauth/exchange", path_params=(), has_body=True),
    "listPluginOauthProviders": OpenApiOperationSpec(operation_id="listPluginOauthProviders", method_name="list_plugin_oauth_providers", method="GET", path="/v1/plugins/oauth/providers", path_params=(), has_body=False),
    "handlePluginOauthCallback": OpenApiOperationSpec(operation_id="handlePluginOauthCallback", method_name="handle_plugin_oauth_callback", method="GET", path="/v1/plugins/oauth/{provider}/callback", path_params=('provider',), has_body=False),
    "exchangePluginOauthProviderHandoff": OpenApiOperationSpec(operation_id="exchangePluginOauthProviderHandoff", method_name="exchange_plugin_oauth_provider_handoff", method="POST", path="/v1/plugins/oauth/{provider}/exchange", path_params=('provider',), has_body=True),
    "refreshPluginOauthToken": OpenApiOperationSpec(operation_id="refreshPluginOauthToken", method_name="refresh_plugin_oauth_token", method="POST", path="/v1/plugins/oauth/{provider}/refresh", path_params=('provider',), has_body=True),
    "startPluginOauth": OpenApiOperationSpec(operation_id="startPluginOauth", method_name="start_plugin_oauth", method="POST", path="/v1/plugins/oauth/{provider}/start", path_params=('provider',), has_body=True),
    "getPlugin": OpenApiOperationSpec(operation_id="getPlugin", method_name="get_plugin", method="GET", path="/v1/plugins/{plugin_id}", path_params=('plugin_id',), has_body=False),
    "queryRag": OpenApiOperationSpec(operation_id="queryRag", method_name="query_rag", method="POST", path="/v1/rag/query", path_params=(), has_body=True),
    "rerankDocuments": OpenApiOperationSpec(operation_id="rerankDocuments", method_name="rerank_documents", method="POST", path="/v1/rerank", path_params=(), has_body=True),
    "createResponse": OpenApiOperationSpec(operation_id="createResponse", method_name="create_response", method="POST", path="/v1/responses", path_params=(), has_body=True),
    "getBrandTheme": OpenApiOperationSpec(operation_id="getBrandTheme", method_name="get_brand_theme", method="GET", path="/v1/settings/theme", path_params=(), has_body=False),
    "putBrandTheme": OpenApiOperationSpec(operation_id="putBrandTheme", method_name="put_brand_theme", method="PUT", path="/v1/settings/theme", path_params=(), has_body=True),
    "getUsage": OpenApiOperationSpec(operation_id="getUsage", method_name="get_usage", method="GET", path="/v1/usage", path_params=(), has_body=False),
    "getVaultPublicKey": OpenApiOperationSpec(operation_id="getVaultPublicKey", method_name="get_vault_public_key", method="GET", path="/v1/vault/public-key", path_params=(), has_body=False),
    "putVaultPublicKey": OpenApiOperationSpec(operation_id="putVaultPublicKey", method_name="put_vault_public_key", method="PUT", path="/v1/vault/public-key", path_params=(), has_body=True),
    "listVaultRecords": OpenApiOperationSpec(operation_id="listVaultRecords", method_name="list_vault_records", method="GET", path="/v1/vault/records", path_params=(), has_body=False),
    "getVaultRecord": OpenApiOperationSpec(operation_id="getVaultRecord", method_name="get_vault_record", method="GET", path="/v1/vault/records/{record_id}", path_params=('record_id',), has_body=False),
    "putVaultRecord": OpenApiOperationSpec(operation_id="putVaultRecord", method_name="put_vault_record", method="PUT", path="/v1/vault/records/{record_id}", path_params=('record_id',), has_body=True),
    "deleteVaultRecord": OpenApiOperationSpec(operation_id="deleteVaultRecord", method_name="delete_vault_record", method="DELETE", path="/v1/vault/records/{record_id}", path_params=('record_id',), has_body=False),
    "createVideoGeneration": OpenApiOperationSpec(operation_id="createVideoGeneration", method_name="create_video_generation", method="POST", path="/v1/videos", path_params=(), has_body=True),
    "getVideoGeneration": OpenApiOperationSpec(operation_id="getVideoGeneration", method_name="get_video_generation", method="GET", path="/v1/videos/{id}", path_params=('id',), has_body=False),
}


def resolve_operation_path(
    template: str, path_params: dict[str, Any] | None = None
) -> str:
    params = path_params or {}

    def _replace(match: re.Match[str]) -> str:
        key = match.group(1)
        if key not in params or params[key] is None:
            raise ValueError(f"Missing required path parameter: {key}")
        raw = str(params[key])
        if not raw or raw in {".", ".."}:
            raise ValueError(f"Invalid path parameter: {key}")
        return urllib.parse.quote(raw, safe="")

    return re.sub(r"\{([^}]+)\}", _replace, template)


class SyncOperationsApi:
    """Auto-generated synchronous methods for every OpenAPI operation."""

    def __init__(self, client: Any) -> None:
        self._client = client

    def call(
        self,
        operation_id: str,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        spec = OPENAPI_OPERATION_SPECS[operation_id]
        resolved = resolve_operation_path(spec.path, path_params)
        return self._client.request(
            spec.method,
            resolved,
            json_body=json_body,
            params=params,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def health_check(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "healthCheck",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def call_mcp(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "callMcp",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def create_transcription(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "createTranscription",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def evaluate_auto_learning(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "evaluateAutoLearning",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def get_auto_learning_status(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "getAutoLearningStatus",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def get_cloud_billing_catalog(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "getCloudBillingCatalog",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def create_cloud_checkout(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "createCloudCheckout",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def get_cloud_checkout_status(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "getCloudCheckoutStatus",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def create_cloud_billing_portal_session(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "createCloudBillingPortalSession",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def get_cloud_billing_status(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "getCloudBillingStatus",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def generate_bot_avatar(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "generateBotAvatar",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def list_bot_routines(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "listBotRoutines",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def list_bot_routine_runs(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "listBotRoutineRuns",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def upsert_bot_routine(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "upsertBotRoutine",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def delete_bot_routine(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "deleteBotRoutine",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def run_bot_routine(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "runBotRoutine",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def run_bot_duplex_voice(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "runBotDuplexVoice",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def synthesize_bot_speech(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "synthesizeBotSpeech",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def list_bot_voices(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "listBotVoices",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def clone_bot_voice(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "cloneBotVoice",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def get_capabilities(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "getCapabilities",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def create_chat_completion(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "createChatCompletion",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def list_cloud_vms(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "listCloudVms",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def create_cloud_vm(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "createCloudVm",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def delete_cloud_vm(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "deleteCloudVm",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def list_cloud_vm_channels(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "listCloudVmChannels",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def act_on_cloud_vm_channel(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "actOnCloudVmChannel",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def pair_cloud_vm_channel(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "pairCloudVmChannel",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def exec_cloud_vm(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "execCloudVm",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def list_cloud_vm_files(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "listCloudVmFiles",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def clear_cloud_vm_files(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "clearCloudVmFiles",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def send_cloud_vm_input(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "sendCloudVmInput",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def pause_cloud_vm(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "pauseCloudVm",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def rebuild_cloud_vm(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "rebuildCloudVm",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def get_cloud_vm_screen(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "getCloudVmScreen",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def run_cloud_vm_terminal(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "runCloudVmTerminal",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def sync_cloud_vm_vault(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "syncCloudVmVault",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def wake_cloud_vm(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "wakeCloudVm",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def list_bucket_items(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "listBucketItems",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def ingest_bucket_item(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "ingestBucketItem",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def list_observations(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "listObservations",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def ingest_observation(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "ingestObservation",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def list_compute_machines(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "listComputeMachines",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def register_compute_machine(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "registerComputeMachine",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def handover_compute_machine(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "handoverComputeMachine",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def get_cost(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "getCost",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def list_devices(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "listDevices",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def heartbeat_device(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "heartbeatDevice",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def delete_device(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "deleteDevice",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def poll_device_relay(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "pollDeviceRelay",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def enqueue_device_relay(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "enqueueDeviceRelay",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def upload_document(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "uploadDocument",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def get_document(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "getDocument",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def delete_document(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "deleteDocument",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def index_document(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "indexDocument",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def create_embedding(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "createEmbedding",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def submit_feedback(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "submitFeedback",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def create_image_generation(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "createImageGeneration",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def list_models(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "listModels",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def list_onboarding_base_models(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "listOnboardingBaseModels",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def start_onboarding_model_creation(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "startOnboardingModelCreation",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def list_plugins(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "listPlugins",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def exchange_plugin_oauth_handoff(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "exchangePluginOauthHandoff",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def list_plugin_oauth_providers(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "listPluginOauthProviders",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def handle_plugin_oauth_callback(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "handlePluginOauthCallback",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def exchange_plugin_oauth_provider_handoff(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "exchangePluginOauthProviderHandoff",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def refresh_plugin_oauth_token(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "refreshPluginOauthToken",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def start_plugin_oauth(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "startPluginOauth",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def get_plugin(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "getPlugin",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def query_rag(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "queryRag",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def rerank_documents(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "rerankDocuments",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def create_response(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "createResponse",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def get_brand_theme(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "getBrandTheme",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def put_brand_theme(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "putBrandTheme",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def get_usage(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "getUsage",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def get_vault_public_key(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "getVaultPublicKey",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def put_vault_public_key(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "putVaultPublicKey",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def list_vault_records(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "listVaultRecords",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def get_vault_record(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "getVaultRecord",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def put_vault_record(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "putVaultRecord",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def delete_vault_record(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "deleteVaultRecord",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def create_video_generation(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "createVideoGeneration",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    def get_video_generation(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return self.call(
            "getVideoGeneration",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

class AsyncOperationsApi:
    """Auto-generated async methods for every OpenAPI operation."""

    def __init__(self, client: Any) -> None:
        self._client = client

    async def call(
        self,
        operation_id: str,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        spec = OPENAPI_OPERATION_SPECS[operation_id]
        resolved = resolve_operation_path(spec.path, path_params)
        return await self._client.request(
            spec.method,
            resolved,
            json_body=json_body,
            params=params,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def health_check(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "healthCheck",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def call_mcp(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "callMcp",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def create_transcription(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "createTranscription",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def evaluate_auto_learning(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "evaluateAutoLearning",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def get_auto_learning_status(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "getAutoLearningStatus",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def get_cloud_billing_catalog(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "getCloudBillingCatalog",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def create_cloud_checkout(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "createCloudCheckout",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def get_cloud_checkout_status(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "getCloudCheckoutStatus",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def create_cloud_billing_portal_session(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "createCloudBillingPortalSession",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def get_cloud_billing_status(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "getCloudBillingStatus",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def generate_bot_avatar(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "generateBotAvatar",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def list_bot_routines(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "listBotRoutines",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def list_bot_routine_runs(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "listBotRoutineRuns",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def upsert_bot_routine(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "upsertBotRoutine",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def delete_bot_routine(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "deleteBotRoutine",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def run_bot_routine(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "runBotRoutine",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def run_bot_duplex_voice(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "runBotDuplexVoice",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def synthesize_bot_speech(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "synthesizeBotSpeech",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def list_bot_voices(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "listBotVoices",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def clone_bot_voice(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "cloneBotVoice",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def get_capabilities(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "getCapabilities",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def create_chat_completion(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "createChatCompletion",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def list_cloud_vms(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "listCloudVms",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def create_cloud_vm(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "createCloudVm",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def delete_cloud_vm(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "deleteCloudVm",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def list_cloud_vm_channels(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "listCloudVmChannels",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def act_on_cloud_vm_channel(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "actOnCloudVmChannel",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def pair_cloud_vm_channel(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "pairCloudVmChannel",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def exec_cloud_vm(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "execCloudVm",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def list_cloud_vm_files(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "listCloudVmFiles",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def clear_cloud_vm_files(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "clearCloudVmFiles",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def send_cloud_vm_input(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "sendCloudVmInput",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def pause_cloud_vm(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "pauseCloudVm",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def rebuild_cloud_vm(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "rebuildCloudVm",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def get_cloud_vm_screen(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "getCloudVmScreen",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def run_cloud_vm_terminal(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "runCloudVmTerminal",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def sync_cloud_vm_vault(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "syncCloudVmVault",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def wake_cloud_vm(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "wakeCloudVm",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def list_bucket_items(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "listBucketItems",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def ingest_bucket_item(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "ingestBucketItem",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def list_observations(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "listObservations",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def ingest_observation(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "ingestObservation",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def list_compute_machines(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "listComputeMachines",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def register_compute_machine(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "registerComputeMachine",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def handover_compute_machine(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "handoverComputeMachine",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def get_cost(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "getCost",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def list_devices(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "listDevices",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def heartbeat_device(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "heartbeatDevice",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def delete_device(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "deleteDevice",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def poll_device_relay(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "pollDeviceRelay",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def enqueue_device_relay(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "enqueueDeviceRelay",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def upload_document(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "uploadDocument",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def get_document(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "getDocument",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def delete_document(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "deleteDocument",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def index_document(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "indexDocument",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def create_embedding(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "createEmbedding",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def submit_feedback(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "submitFeedback",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def create_image_generation(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "createImageGeneration",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def list_models(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "listModels",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def list_onboarding_base_models(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "listOnboardingBaseModels",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def start_onboarding_model_creation(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "startOnboardingModelCreation",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def list_plugins(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "listPlugins",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def exchange_plugin_oauth_handoff(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "exchangePluginOauthHandoff",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def list_plugin_oauth_providers(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "listPluginOauthProviders",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def handle_plugin_oauth_callback(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "handlePluginOauthCallback",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def exchange_plugin_oauth_provider_handoff(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "exchangePluginOauthProviderHandoff",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def refresh_plugin_oauth_token(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "refreshPluginOauthToken",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def start_plugin_oauth(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "startPluginOauth",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def get_plugin(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "getPlugin",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def query_rag(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "queryRag",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def rerank_documents(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "rerankDocuments",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def create_response(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "createResponse",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def get_brand_theme(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "getBrandTheme",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def put_brand_theme(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "putBrandTheme",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def get_usage(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "getUsage",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def get_vault_public_key(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "getVaultPublicKey",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def put_vault_public_key(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "putVaultPublicKey",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def list_vault_records(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "listVaultRecords",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def get_vault_record(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "getVaultRecord",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def put_vault_record(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "putVaultRecord",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def delete_vault_record(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "deleteVaultRecord",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def create_video_generation(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "createVideoGeneration",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )

    async def get_video_generation(
        self,
        *,
        path_params: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        headers: dict[str, str] | None = None,
        idempotency_key: str | None = None,
    ) -> Any:
        return await self.call(
            "getVideoGeneration",
            path_params=path_params,
            params=params,
            json_body=json_body,
            headers=headers,
            idempotency_key=idempotency_key,
        )
