// Auto-generated from contracts/eigna-public-rest.openapi.json.
// Do not edit by hand. Regenerate with `node scripts/generate-ts-contracts.mjs`.

import type { RequestOptions } from "../index.js";
import type {
  ActOnCloudVmChannelResponse,
  CallMcpResponse,
  ClearCloudVmFilesResponse,
  CloneBotVoiceResponse,
  CreateChatCompletionResponse,
  CreateCloudBillingPortalSessionResponse,
  CreateCloudCheckoutResponse,
  CreateCloudVmResponse,
  CreateEmbeddingResponse,
  CreateImageGenerationResponse,
  CreateResponseResponse,
  CreateTranscriptionResponse,
  CreateVideoGenerationResponse,
  DeleteBotRoutineResponse,
  DeleteCloudVmResponse,
  DeleteDeviceResponse,
  DeleteDocumentResponse,
  DeleteVaultRecordResponse,
  EnqueueDeviceRelayResponse,
  EvaluateAutoLearningResponse,
  ExchangePluginOauthHandoffResponse,
  ExchangePluginOauthProviderHandoffResponse,
  ExecCloudVmResponse,
  GenerateBotAvatarResponse,
  GetAutoLearningStatusResponse,
  GetBrandThemeResponse,
  GetCapabilitiesResponse,
  GetCloudBillingCatalogResponse,
  GetCloudBillingStatusResponse,
  GetCloudCheckoutStatusResponse,
  GetCloudVmScreenResponse,
  GetCostResponse,
  GetDocumentResponse,
  GetPluginResponse,
  GetUsageResponse,
  GetVaultPublicKeyResponse,
  GetVaultRecordResponse,
  GetVideoGenerationResponse,
  HandoverMachineResponse,
  HealthCheckResponse,
  HeartbeatDeviceResponse,
  IndexDocumentResponse,
  IngestBucketItemResponse,
  IngestObservationResponse,
  ListBotRoutineRunsResponse,
  ListBotRoutinesResponse,
  ListBotVoicesResponse,
  ListBucketItemsResponse,
  ListCloudVmChannelsResponse,
  ListCloudVmFilesResponse,
  ListCloudVmsResponse,
  ListDevicesResponse,
  ListMachinesResponse,
  ListModelsResponse,
  ListObservationsResponse,
  ListOnboardingBaseModelsResponse,
  ListPluginOauthProvidersResponse,
  ListPluginsResponse,
  ListVaultRecordsResponse,
  PairCloudVmChannelResponse,
  PauseCloudVmResponse,
  PollDeviceRelayResponse,
  PutBrandThemeResponse,
  PutVaultPublicKeyResponse,
  PutVaultRecordResponse,
  QueryRagResponse,
  RebuildCloudVmResponse,
  RefreshPluginOauthTokenResponse,
  RegisterMachineResponse,
  RerankResponse,
  RunBotDuplexVoiceResponse,
  RunBotRoutineResponse,
  RunCloudVmTerminalResponse,
  SendCloudVmInputResponse,
  StartOnboardingModelCreationResponse,
  StartPluginOauthResponse,
  SubmitFeedbackResponse,
  SyncCloudVmVaultResponse,
  SynthesizeBotSpeechResponse,
  UploadDocumentResponse,
  UpsertBotRoutineResponse,
  WakeCloudVmResponse,
} from "./models.js";

export interface OpenApiOperationSpec {
  readonly method: "GET" | "POST" | "PUT" | "PATCH" | "DELETE";
  readonly path: string;
  readonly pathParams: readonly string[];
  readonly hasBody: boolean;
  readonly operationId: string;
}

export interface OperationCallParams {
  path?: Record<string, string | number>;
  query?: Record<string, string | number | boolean | undefined>;
  body?: unknown;
  headers?: Record<string, string>;
  idempotencyKey?: string;
  signal?: AbortSignal;
}

export interface OperationInvoker {
  request<T = unknown>(path: string, options?: RequestOptions): Promise<T>;
}

export const OPENAPI_OPERATIONS = {
  healthCheck: { operationId: "healthCheck", method: "GET", path: "/health", pathParams: [], hasBody: false },
  callMcp: { operationId: "callMcp", method: "POST", path: "/mcp", pathParams: [], hasBody: true },
  createTranscription: { operationId: "createTranscription", method: "POST", path: "/v1/audio/transcriptions", pathParams: [], hasBody: true },
  evaluateAutoLearning: { operationId: "evaluateAutoLearning", method: "POST", path: "/v1/auto-learning/evaluate", pathParams: [], hasBody: true },
  getAutoLearningStatus: { operationId: "getAutoLearningStatus", method: "GET", path: "/v1/auto-learning/status", pathParams: [], hasBody: false },
  getCloudBillingCatalog: { operationId: "getCloudBillingCatalog", method: "GET", path: "/v1/billing/cloud/catalog", pathParams: [], hasBody: false },
  createCloudCheckout: { operationId: "createCloudCheckout", method: "POST", path: "/v1/billing/cloud/checkout", pathParams: [], hasBody: true },
  getCloudCheckoutStatus: { operationId: "getCloudCheckoutStatus", method: "GET", path: "/v1/billing/cloud/checkout/status", pathParams: [], hasBody: false },
  createCloudBillingPortalSession: { operationId: "createCloudBillingPortalSession", method: "POST", path: "/v1/billing/cloud/portal", pathParams: [], hasBody: true },
  getCloudBillingStatus: { operationId: "getCloudBillingStatus", method: "GET", path: "/v1/billing/cloud/status", pathParams: [], hasBody: false },
  generateBotAvatar: { operationId: "generateBotAvatar", method: "POST", path: "/v1/bots/avatar", pathParams: [], hasBody: true },
  listBotRoutines: { operationId: "listBotRoutines", method: "GET", path: "/v1/bots/routines", pathParams: [], hasBody: false },
  listBotRoutineRuns: { operationId: "listBotRoutineRuns", method: "GET", path: "/v1/bots/routines/runs", pathParams: [], hasBody: false },
  upsertBotRoutine: { operationId: "upsertBotRoutine", method: "PUT", path: "/v1/bots/routines/{routine_id}", pathParams: ["routine_id"], hasBody: true },
  deleteBotRoutine: { operationId: "deleteBotRoutine", method: "DELETE", path: "/v1/bots/routines/{routine_id}", pathParams: ["routine_id"], hasBody: false },
  runBotRoutine: { operationId: "runBotRoutine", method: "POST", path: "/v1/bots/routines/{routine_id}/run", pathParams: ["routine_id"], hasBody: false },
  runBotDuplexVoice: { operationId: "runBotDuplexVoice", method: "POST", path: "/v1/bots/voice/duplex", pathParams: [], hasBody: true },
  synthesizeBotSpeech: { operationId: "synthesizeBotSpeech", method: "POST", path: "/v1/bots/voice/speech", pathParams: [], hasBody: true },
  listBotVoices: { operationId: "listBotVoices", method: "GET", path: "/v1/bots/voices", pathParams: [], hasBody: false },
  cloneBotVoice: { operationId: "cloneBotVoice", method: "POST", path: "/v1/bots/voices/clone", pathParams: [], hasBody: true },
  getCapabilities: { operationId: "getCapabilities", method: "GET", path: "/v1/capabilities", pathParams: [], hasBody: false },
  createChatCompletion: { operationId: "createChatCompletion", method: "POST", path: "/v1/chat/completions", pathParams: [], hasBody: true },
  listCloudVms: { operationId: "listCloudVms", method: "GET", path: "/v1/cloud-vms", pathParams: [], hasBody: false },
  createCloudVm: { operationId: "createCloudVm", method: "POST", path: "/v1/cloud-vms", pathParams: [], hasBody: true },
  deleteCloudVm: { operationId: "deleteCloudVm", method: "DELETE", path: "/v1/cloud-vms/{bot_id}", pathParams: ["bot_id"], hasBody: false },
  listCloudVmChannels: { operationId: "listCloudVmChannels", method: "GET", path: "/v1/cloud-vms/{bot_id}/channels", pathParams: ["bot_id"], hasBody: false },
  actOnCloudVmChannel: { operationId: "actOnCloudVmChannel", method: "POST", path: "/v1/cloud-vms/{bot_id}/channels/{channel}/action", pathParams: ["bot_id", "channel"], hasBody: true },
  pairCloudVmChannel: { operationId: "pairCloudVmChannel", method: "POST", path: "/v1/cloud-vms/{bot_id}/channels/{channel}/pair", pathParams: ["bot_id", "channel"], hasBody: true },
  execCloudVm: { operationId: "execCloudVm", method: "POST", path: "/v1/cloud-vms/{bot_id}/exec", pathParams: ["bot_id"], hasBody: true },
  listCloudVmFiles: { operationId: "listCloudVmFiles", method: "GET", path: "/v1/cloud-vms/{bot_id}/files", pathParams: ["bot_id"], hasBody: false },
  clearCloudVmFiles: { operationId: "clearCloudVmFiles", method: "DELETE", path: "/v1/cloud-vms/{bot_id}/files", pathParams: ["bot_id"], hasBody: false },
  sendCloudVmInput: { operationId: "sendCloudVmInput", method: "POST", path: "/v1/cloud-vms/{bot_id}/input", pathParams: ["bot_id"], hasBody: true },
  pauseCloudVm: { operationId: "pauseCloudVm", method: "POST", path: "/v1/cloud-vms/{bot_id}/pause", pathParams: ["bot_id"], hasBody: false },
  rebuildCloudVm: { operationId: "rebuildCloudVm", method: "POST", path: "/v1/cloud-vms/{bot_id}/rebuild", pathParams: ["bot_id"], hasBody: true },
  getCloudVmScreen: { operationId: "getCloudVmScreen", method: "GET", path: "/v1/cloud-vms/{bot_id}/screen", pathParams: ["bot_id"], hasBody: false },
  runCloudVmTerminal: { operationId: "runCloudVmTerminal", method: "POST", path: "/v1/cloud-vms/{bot_id}/terminal", pathParams: ["bot_id"], hasBody: true },
  syncCloudVmVault: { operationId: "syncCloudVmVault", method: "PUT", path: "/v1/cloud-vms/{bot_id}/vault", pathParams: ["bot_id"], hasBody: true },
  wakeCloudVm: { operationId: "wakeCloudVm", method: "POST", path: "/v1/cloud-vms/{bot_id}/wake", pathParams: ["bot_id"], hasBody: false },
  listBucketItems: { operationId: "listBucketItems", method: "GET", path: "/v1/collector/bucket", pathParams: [], hasBody: false },
  ingestBucketItem: { operationId: "ingestBucketItem", method: "POST", path: "/v1/collector/bucket", pathParams: [], hasBody: true },
  listObservations: { operationId: "listObservations", method: "GET", path: "/v1/collector/observations", pathParams: [], hasBody: false },
  ingestObservation: { operationId: "ingestObservation", method: "POST", path: "/v1/collector/observations", pathParams: [], hasBody: true },
  listComputeMachines: { operationId: "listComputeMachines", method: "GET", path: "/v1/compute/machines", pathParams: [], hasBody: false },
  registerComputeMachine: { operationId: "registerComputeMachine", method: "POST", path: "/v1/compute/machines", pathParams: [], hasBody: true },
  handoverComputeMachine: { operationId: "handoverComputeMachine", method: "POST", path: "/v1/compute/machines/{machine_id}/handover", pathParams: ["machine_id"], hasBody: true },
  getCost: { operationId: "getCost", method: "GET", path: "/v1/cost", pathParams: [], hasBody: false },
  listDevices: { operationId: "listDevices", method: "GET", path: "/v1/devices", pathParams: [], hasBody: false },
  heartbeatDevice: { operationId: "heartbeatDevice", method: "POST", path: "/v1/devices/heartbeat", pathParams: [], hasBody: true },
  deleteDevice: { operationId: "deleteDevice", method: "DELETE", path: "/v1/devices/{device_id}", pathParams: ["device_id"], hasBody: false },
  pollDeviceRelay: { operationId: "pollDeviceRelay", method: "GET", path: "/v1/devices/{device_id}/relay", pathParams: ["device_id"], hasBody: false },
  enqueueDeviceRelay: { operationId: "enqueueDeviceRelay", method: "POST", path: "/v1/devices/{device_id}/relay", pathParams: ["device_id"], hasBody: true },
  uploadDocument: { operationId: "uploadDocument", method: "POST", path: "/v1/documents", pathParams: [], hasBody: true },
  getDocument: { operationId: "getDocument", method: "GET", path: "/v1/documents/{id}", pathParams: ["id"], hasBody: false },
  deleteDocument: { operationId: "deleteDocument", method: "DELETE", path: "/v1/documents/{id}", pathParams: ["id"], hasBody: false },
  indexDocument: { operationId: "indexDocument", method: "POST", path: "/v1/documents/{id}/index", pathParams: ["id"], hasBody: false },
  createEmbedding: { operationId: "createEmbedding", method: "POST", path: "/v1/embeddings", pathParams: [], hasBody: true },
  submitFeedback: { operationId: "submitFeedback", method: "POST", path: "/v1/feedback", pathParams: [], hasBody: true },
  createImageGeneration: { operationId: "createImageGeneration", method: "POST", path: "/v1/images/generations", pathParams: [], hasBody: true },
  listModels: { operationId: "listModels", method: "GET", path: "/v1/models", pathParams: [], hasBody: false },
  listOnboardingBaseModels: { operationId: "listOnboardingBaseModels", method: "GET", path: "/v1/onboarding/base-models", pathParams: [], hasBody: false },
  startOnboardingModelCreation: { operationId: "startOnboardingModelCreation", method: "POST", path: "/v1/onboarding/model-creations", pathParams: [], hasBody: true },
  listPlugins: { operationId: "listPlugins", method: "GET", path: "/v1/plugins", pathParams: [], hasBody: false },
  exchangePluginOauthHandoff: { operationId: "exchangePluginOauthHandoff", method: "POST", path: "/v1/plugins/oauth/exchange", pathParams: [], hasBody: true },
  listPluginOauthProviders: { operationId: "listPluginOauthProviders", method: "GET", path: "/v1/plugins/oauth/providers", pathParams: [], hasBody: false },
  handlePluginOauthCallback: { operationId: "handlePluginOauthCallback", method: "GET", path: "/v1/plugins/oauth/{provider}/callback", pathParams: ["provider"], hasBody: false },
  exchangePluginOauthProviderHandoff: { operationId: "exchangePluginOauthProviderHandoff", method: "POST", path: "/v1/plugins/oauth/{provider}/exchange", pathParams: ["provider"], hasBody: true },
  refreshPluginOauthToken: { operationId: "refreshPluginOauthToken", method: "POST", path: "/v1/plugins/oauth/{provider}/refresh", pathParams: ["provider"], hasBody: true },
  startPluginOauth: { operationId: "startPluginOauth", method: "POST", path: "/v1/plugins/oauth/{provider}/start", pathParams: ["provider"], hasBody: true },
  getPlugin: { operationId: "getPlugin", method: "GET", path: "/v1/plugins/{plugin_id}", pathParams: ["plugin_id"], hasBody: false },
  queryRag: { operationId: "queryRag", method: "POST", path: "/v1/rag/query", pathParams: [], hasBody: true },
  rerankDocuments: { operationId: "rerankDocuments", method: "POST", path: "/v1/rerank", pathParams: [], hasBody: true },
  createResponse: { operationId: "createResponse", method: "POST", path: "/v1/responses", pathParams: [], hasBody: true },
  getBrandTheme: { operationId: "getBrandTheme", method: "GET", path: "/v1/settings/theme", pathParams: [], hasBody: false },
  putBrandTheme: { operationId: "putBrandTheme", method: "PUT", path: "/v1/settings/theme", pathParams: [], hasBody: true },
  getUsage: { operationId: "getUsage", method: "GET", path: "/v1/usage", pathParams: [], hasBody: false },
  getVaultPublicKey: { operationId: "getVaultPublicKey", method: "GET", path: "/v1/vault/public-key", pathParams: [], hasBody: false },
  putVaultPublicKey: { operationId: "putVaultPublicKey", method: "PUT", path: "/v1/vault/public-key", pathParams: [], hasBody: true },
  listVaultRecords: { operationId: "listVaultRecords", method: "GET", path: "/v1/vault/records", pathParams: [], hasBody: false },
  getVaultRecord: { operationId: "getVaultRecord", method: "GET", path: "/v1/vault/records/{record_id}", pathParams: ["record_id"], hasBody: false },
  putVaultRecord: { operationId: "putVaultRecord", method: "PUT", path: "/v1/vault/records/{record_id}", pathParams: ["record_id"], hasBody: true },
  deleteVaultRecord: { operationId: "deleteVaultRecord", method: "DELETE", path: "/v1/vault/records/{record_id}", pathParams: ["record_id"], hasBody: false },
  createVideoGeneration: { operationId: "createVideoGeneration", method: "POST", path: "/v1/videos", pathParams: [], hasBody: true },
  getVideoGeneration: { operationId: "getVideoGeneration", method: "GET", path: "/v1/videos/{id}", pathParams: ["id"], hasBody: false },
} as const satisfies Record<string, OpenApiOperationSpec>;

export type OpenApiOperationId = keyof typeof OPENAPI_OPERATIONS;

export function resolveOperationPath(
  template: string,
  pathParams?: Record<string, string | number>,
): string {
  return template.replace(/\{([^}]+)\}/g, (_match, key: string) => {
    const val = pathParams?.[key];
    if (val === undefined || val === null) {
      throw new Error("Missing required path parameter: " + key);
    }
    const raw = String(val);
    if (raw.length === 0 || raw === "." || raw === "..") {
      throw new Error("Invalid path parameter: " + key);
    }
    return encodeURIComponent(raw);
  });
}

export class EignaOperations {
  private readonly invoker: OperationInvoker;

  constructor(invoker: OperationInvoker) {
    this.invoker = invoker;
  }

  call<T = unknown>(
    operationId: OpenApiOperationId,
    params: OperationCallParams = {},
  ): Promise<T> {
    const spec = OPENAPI_OPERATIONS[operationId];
    const resolvedPath = resolveOperationPath(spec.path, params.path);
    return this.invoker.request<T>(resolvedPath, {
      method: spec.method,
      query: params.query,
      body: params.body,
      headers: params.headers,
      idempotencyKey: params.idempotencyKey,
      signal: params.signal,
    });
  }

  healthCheck<T = HealthCheckResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("healthCheck", params);
  }

  callMcp<T = CallMcpResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("callMcp", params);
  }

  createTranscription<T = CreateTranscriptionResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("createTranscription", params);
  }

  evaluateAutoLearning<T = EvaluateAutoLearningResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("evaluateAutoLearning", params);
  }

  getAutoLearningStatus<T = GetAutoLearningStatusResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("getAutoLearningStatus", params);
  }

  getCloudBillingCatalog<T = GetCloudBillingCatalogResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("getCloudBillingCatalog", params);
  }

  createCloudCheckout<T = CreateCloudCheckoutResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("createCloudCheckout", params);
  }

  getCloudCheckoutStatus<T = GetCloudCheckoutStatusResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("getCloudCheckoutStatus", params);
  }

  createCloudBillingPortalSession<T = CreateCloudBillingPortalSessionResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("createCloudBillingPortalSession", params);
  }

  getCloudBillingStatus<T = GetCloudBillingStatusResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("getCloudBillingStatus", params);
  }

  generateBotAvatar<T = GenerateBotAvatarResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("generateBotAvatar", params);
  }

  listBotRoutines<T = ListBotRoutinesResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("listBotRoutines", params);
  }

  listBotRoutineRuns<T = ListBotRoutineRunsResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("listBotRoutineRuns", params);
  }

  upsertBotRoutine<T = UpsertBotRoutineResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("upsertBotRoutine", params);
  }

  deleteBotRoutine<T = DeleteBotRoutineResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("deleteBotRoutine", params);
  }

  runBotRoutine<T = RunBotRoutineResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("runBotRoutine", params);
  }

  runBotDuplexVoice<T = RunBotDuplexVoiceResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("runBotDuplexVoice", params);
  }

  synthesizeBotSpeech<T = SynthesizeBotSpeechResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("synthesizeBotSpeech", params);
  }

  listBotVoices<T = ListBotVoicesResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("listBotVoices", params);
  }

  cloneBotVoice<T = CloneBotVoiceResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("cloneBotVoice", params);
  }

  getCapabilities<T = GetCapabilitiesResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("getCapabilities", params);
  }

  createChatCompletion<T = CreateChatCompletionResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("createChatCompletion", params);
  }

  listCloudVms<T = ListCloudVmsResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("listCloudVms", params);
  }

  createCloudVm<T = CreateCloudVmResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("createCloudVm", params);
  }

  deleteCloudVm<T = DeleteCloudVmResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("deleteCloudVm", params);
  }

  listCloudVmChannels<T = ListCloudVmChannelsResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("listCloudVmChannels", params);
  }

  actOnCloudVmChannel<T = ActOnCloudVmChannelResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("actOnCloudVmChannel", params);
  }

  pairCloudVmChannel<T = PairCloudVmChannelResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("pairCloudVmChannel", params);
  }

  execCloudVm<T = ExecCloudVmResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("execCloudVm", params);
  }

  listCloudVmFiles<T = ListCloudVmFilesResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("listCloudVmFiles", params);
  }

  clearCloudVmFiles<T = ClearCloudVmFilesResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("clearCloudVmFiles", params);
  }

  sendCloudVmInput<T = SendCloudVmInputResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("sendCloudVmInput", params);
  }

  pauseCloudVm<T = PauseCloudVmResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("pauseCloudVm", params);
  }

  rebuildCloudVm<T = RebuildCloudVmResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("rebuildCloudVm", params);
  }

  getCloudVmScreen<T = GetCloudVmScreenResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("getCloudVmScreen", params);
  }

  runCloudVmTerminal<T = RunCloudVmTerminalResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("runCloudVmTerminal", params);
  }

  syncCloudVmVault<T = SyncCloudVmVaultResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("syncCloudVmVault", params);
  }

  wakeCloudVm<T = WakeCloudVmResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("wakeCloudVm", params);
  }

  listBucketItems<T = ListBucketItemsResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("listBucketItems", params);
  }

  ingestBucketItem<T = IngestBucketItemResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("ingestBucketItem", params);
  }

  listObservations<T = ListObservationsResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("listObservations", params);
  }

  ingestObservation<T = IngestObservationResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("ingestObservation", params);
  }

  listComputeMachines<T = ListMachinesResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("listComputeMachines", params);
  }

  registerComputeMachine<T = RegisterMachineResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("registerComputeMachine", params);
  }

  handoverComputeMachine<T = HandoverMachineResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("handoverComputeMachine", params);
  }

  getCost<T = GetCostResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("getCost", params);
  }

  listDevices<T = ListDevicesResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("listDevices", params);
  }

  heartbeatDevice<T = HeartbeatDeviceResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("heartbeatDevice", params);
  }

  deleteDevice<T = DeleteDeviceResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("deleteDevice", params);
  }

  pollDeviceRelay<T = PollDeviceRelayResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("pollDeviceRelay", params);
  }

  enqueueDeviceRelay<T = EnqueueDeviceRelayResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("enqueueDeviceRelay", params);
  }

  uploadDocument<T = UploadDocumentResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("uploadDocument", params);
  }

  getDocument<T = GetDocumentResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("getDocument", params);
  }

  deleteDocument<T = DeleteDocumentResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("deleteDocument", params);
  }

  indexDocument<T = IndexDocumentResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("indexDocument", params);
  }

  createEmbedding<T = CreateEmbeddingResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("createEmbedding", params);
  }

  submitFeedback<T = SubmitFeedbackResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("submitFeedback", params);
  }

  createImageGeneration<T = CreateImageGenerationResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("createImageGeneration", params);
  }

  listModels<T = ListModelsResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("listModels", params);
  }

  listOnboardingBaseModels<T = ListOnboardingBaseModelsResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("listOnboardingBaseModels", params);
  }

  startOnboardingModelCreation<T = StartOnboardingModelCreationResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("startOnboardingModelCreation", params);
  }

  listPlugins<T = ListPluginsResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("listPlugins", params);
  }

  exchangePluginOauthHandoff<T = ExchangePluginOauthHandoffResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("exchangePluginOauthHandoff", params);
  }

  listPluginOauthProviders<T = ListPluginOauthProvidersResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("listPluginOauthProviders", params);
  }

  handlePluginOauthCallback<T = unknown>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("handlePluginOauthCallback", params);
  }

  exchangePluginOauthProviderHandoff<T = ExchangePluginOauthProviderHandoffResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("exchangePluginOauthProviderHandoff", params);
  }

  refreshPluginOauthToken<T = RefreshPluginOauthTokenResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("refreshPluginOauthToken", params);
  }

  startPluginOauth<T = StartPluginOauthResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("startPluginOauth", params);
  }

  getPlugin<T = GetPluginResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("getPlugin", params);
  }

  queryRag<T = QueryRagResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("queryRag", params);
  }

  rerankDocuments<T = RerankResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("rerankDocuments", params);
  }

  createResponse<T = CreateResponseResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("createResponse", params);
  }

  getBrandTheme<T = GetBrandThemeResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("getBrandTheme", params);
  }

  putBrandTheme<T = PutBrandThemeResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("putBrandTheme", params);
  }

  getUsage<T = GetUsageResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("getUsage", params);
  }

  getVaultPublicKey<T = GetVaultPublicKeyResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("getVaultPublicKey", params);
  }

  putVaultPublicKey<T = PutVaultPublicKeyResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("putVaultPublicKey", params);
  }

  listVaultRecords<T = ListVaultRecordsResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("listVaultRecords", params);
  }

  getVaultRecord<T = GetVaultRecordResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("getVaultRecord", params);
  }

  putVaultRecord<T = PutVaultRecordResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("putVaultRecord", params);
  }

  deleteVaultRecord<T = DeleteVaultRecordResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("deleteVaultRecord", params);
  }

  createVideoGeneration<T = CreateVideoGenerationResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("createVideoGeneration", params);
  }

  getVideoGeneration<T = GetVideoGenerationResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("getVideoGeneration", params);
  }

}

export { EignaOperations as EignaOperationsClient };
