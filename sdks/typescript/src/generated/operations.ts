// Auto-generated from contracts/eigna-public-rest.openapi.json.
// Do not edit by hand. Regenerate with `node scripts/generate-ts-contracts.mjs`.

import type { RequestOptions } from "../index.js";
import type {
  CallMcpResponse,
  CreateChatCompletionResponse,
  CreateEmbeddingResponse,
  CreateImageGenerationResponse,
  CreateResponseResponse,
  CreateTranscriptionResponse,
  CreateVideoGenerationResponse,
  DeleteDeviceResponse,
  DeleteDocumentResponse,
  DeleteVaultRecordResponse,
  EnqueueDeviceRelayResponse,
  EvaluateAutoLearningResponse,
  GetAutoLearningStatusResponse,
  GetCapabilitiesResponse,
  GetCostResponse,
  GetDocumentResponse,
  GetPluginResponse,
  GetUsageResponse,
  GetVaultPublicKeyResponse,
  GetVaultRecordResponse,
  HandoverMachineResponse,
  HealthCheckResponse,
  HeartbeatDeviceResponse,
  IndexDocumentResponse,
  IngestBucketItemResponse,
  IngestObservationResponse,
  ListBucketItemsResponse,
  ListDevicesResponse,
  ListMachinesResponse,
  ListModelsResponse,
  ListObservationsResponse,
  ListPluginsResponse,
  ListVaultRecordsResponse,
  PollDeviceRelayResponse,
  PutVaultPublicKeyResponse,
  PutVaultRecordResponse,
  QueryRagResponse,
  RegisterMachineResponse,
  RerankResponse,
  SubmitFeedbackResponse,
  UploadDocumentResponse,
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
  getCapabilities: { operationId: "getCapabilities", method: "GET", path: "/v1/capabilities", pathParams: [], hasBody: false },
  createChatCompletion: { operationId: "createChatCompletion", method: "POST", path: "/v1/chat/completions", pathParams: [], hasBody: true },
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
  listPlugins: { operationId: "listPlugins", method: "GET", path: "/v1/plugins", pathParams: [], hasBody: false },
  getPlugin: { operationId: "getPlugin", method: "GET", path: "/v1/plugins/{plugin_id}", pathParams: ["plugin_id"], hasBody: false },
  queryRag: { operationId: "queryRag", method: "POST", path: "/v1/rag/query", pathParams: [], hasBody: true },
  rerankDocuments: { operationId: "rerankDocuments", method: "POST", path: "/v1/rerank", pathParams: [], hasBody: true },
  createResponse: { operationId: "createResponse", method: "POST", path: "/v1/responses", pathParams: [], hasBody: true },
  getUsage: { operationId: "getUsage", method: "GET", path: "/v1/usage", pathParams: [], hasBody: false },
  getVaultPublicKey: { operationId: "getVaultPublicKey", method: "GET", path: "/v1/vault/public-key", pathParams: [], hasBody: false },
  putVaultPublicKey: { operationId: "putVaultPublicKey", method: "PUT", path: "/v1/vault/public-key", pathParams: [], hasBody: true },
  listVaultRecords: { operationId: "listVaultRecords", method: "GET", path: "/v1/vault/records", pathParams: [], hasBody: false },
  getVaultRecord: { operationId: "getVaultRecord", method: "GET", path: "/v1/vault/records/{record_id}", pathParams: ["record_id"], hasBody: false },
  putVaultRecord: { operationId: "putVaultRecord", method: "PUT", path: "/v1/vault/records/{record_id}", pathParams: ["record_id"], hasBody: true },
  deleteVaultRecord: { operationId: "deleteVaultRecord", method: "DELETE", path: "/v1/vault/records/{record_id}", pathParams: ["record_id"], hasBody: false },
  createVideoGeneration: { operationId: "createVideoGeneration", method: "POST", path: "/v1/videos", pathParams: [], hasBody: true },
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

  getCapabilities<T = GetCapabilitiesResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("getCapabilities", params);
  }

  createChatCompletion<T = CreateChatCompletionResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("createChatCompletion", params);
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

  listPlugins<T = ListPluginsResponse>(params: OperationCallParams = {}): Promise<T> {
    return this.call<T>("listPlugins", params);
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

}

export { EignaOperations as EignaOperationsClient };
