// Auto-generated from contracts/eigna-public-rest.openapi.json.
// Do not edit by hand. Regenerate with `node scripts/generate-ts-contracts.mjs`.

/** Recorded own-weight auto-learning cycle gated by sealed evaluations. */
export interface AutoLearningCycle {
  /** Unique cycle identifier. */
  cycle_id: string;
  /** Owning organization identifier. */
  org_id: string;
  /** Public Eigna model identifier. */
  model_id: string;
  /** Base version label prior to evaluation (for example v1). */
  base_version: string;
  /** Candidate version label produced by the update (for example v2). */
  candidate_version: string;
  /** Enforced training mode such as own_weights or full_weights. */
  training_mode: string;
  /** Always true; updates produce standalone full weights only. */
  full_weights_only: boolean;
  /** Evaluation lineage identifier associated with this update cycle. */
  evaluation_lineage_id: string;
  /** Count of consumed accepted observations in this cycle. */
  observation_count: number;
  /** Final status of the cycle: pending, promoted, or held. */
  status: AutoLearningCycleStatus;
  /** Whether the sealed benchmark gate passed. */
  sealed_gate_passed: boolean;
  /** Recorded baseline benchmark score. */
  baseline_score: number;
  /** Recorded candidate benchmark score. */
  candidate_score: number;
  /** Recorded secret refusal rate. */
  secret_refusal_rate: number;
  /** Machine-readable promotion or hold decision code. */
  decision_reason: string;
  /** RFC-3339 cycle creation timestamp. */
  created_at: string;
  /** RFC-3339 evaluation completion timestamp when completed. */
  evaluated_at?: string;
}

/** Lifecycle status of an own-weights auto-learning evaluation cycle. */
export const AutoLearningCycleStatusValues = ["pending", "promoted", "held"] as const;
export type AutoLearningCycleStatus = (typeof AutoLearningCycleStatusValues)[number];

/** Billing tier applied to metered speech transcription usage. */
export const BillingTierValues = ["free", "paid_credits", "paid_subscription"] as const;
export type BillingTier = (typeof BillingTierValues)[number];

/** Single item listed in GET /v1/collector/bucket. */
export interface BucketItem {
  /** Collected unit provenance record. */
  item: CollectedUnit;
  /** Originating collection job reference. */
  job: CollectionJobRef;
}

/** Request body for stateless Streamable HTTP JSON-RPC 2.0 calls at POST /mcp. */
export interface CallMcpRequest {
  /** JSON-RPC protocol version, always "2.0". */
  jsonrpc: string;
  /** Optional JSON-RPC request identifier (omitted for notifications). */
  id?: string;
  /** MCP method name such as initialize, ping, tools/list, or tools/call. */
  method: string;
  /** Optional JSON-encoded params object. */
  params?: string;
}

/** Response body returned by POST /mcp. */
export interface CallMcpResponse {
  /** JSON-RPC protocol version, always "2.0". */
  jsonrpc: string;
  /** Echoed request identifier. */
  id?: string;
  /** JSON-encoded tool or protocol result payload when successful. */
  result?: string;
  /** JSON-RPC error object when the call fails. */
  error?: McpJsonRpcError;
}

/** Capability benchmark entry published for an organization's entitled models. */
export interface CapabilityEntry {
  /** Capability identifier evaluated by the benchmark. */
  capability: string;
  /** Public Eigna model identifier. */
  model: string;
  /** Benchmark category kind. */
  kind: string;
  /** Description of benchmark inputs. */
  input: string;
  /** Description of benchmark outputs. */
  output: string;
  /** Evaluation suite identifier. */
  suiteId: string;
  /** Primary metric name. */
  metric: string;
  /** Measured model score when available. */
  score?: number;
  /** Reference baseline score for comparison. */
  baseline: number;
  /** Evaluation date in YYYY-MM-DD format. */
  date: string;
  /** Estimated cost per evaluation unit in USD. */
  costPerUnit: number;
  /** Total evaluation run cost in USD when recorded. */
  runCost?: number;
  /** Public model revision identifier. */
  modelRevision?: string;
  /** SHA-256 digest of evaluated model weights when recorded. */
  weightsSha256?: string;
  /** SHA-256 digest of the evaluation suite. */
  suiteSha256?: string;
  /** Number of evaluation examples. */
  n?: number;
  /** Provenance note for the evaluation run. */
  source?: string;
  /** Entry publication status. */
  status?: string;
  /** Known limitations or caveats for this benchmark entry. */
  caveats?: string[];
  /** True when the capability has not yet been evaluated. */
  notTested?: boolean;
}

/** Public model record summary included in capability responses. */
export interface CapabilityModelSummary {
  /** Public Eigna model identifier. */
  id: string;
  /** Human-readable Eigna display name. */
  name: string;
  /** Vertical domain slug such as coding, legal, finance, or security. */
  business: string;
  /** Variant label within the domain. */
  variant: string;
  /** Lifecycle status of the model record. */
  status: string;
  /** Serving readiness: ready or not_ready. */
  readiness: string;
  /** Model kind classification. */
  kind?: string;
  /** Active model version label such as v1 or v2. */
  version?: string;
  /** Computed eligibility for cross-organization sharing. */
  can_share?: boolean;
  /** Supported capability flags. */
  capabilities?: ModelCapabilities;
}

/** Single completion candidate returned in a chat completion response. */
export interface ChatCompletionChoice {
  /** Zero-based candidate index. */
  index: number;
  /** Generated assistant message. */
  message: ChatMessage;
  /** Stop reason such as stop, length, or tool_calls. */
  finish_reason?: string;
}

/** Callable function definition supplied in chat tool declarations. */
export interface ChatFunctionDefinition {
  /** Function name exposed to the model. */
  name: string;
  /** Human description of what the function does. */
  description?: string;
  /** JSON-encoded parameter schema string. */
  parameters_json?: string;
}

/** Chat message exchanged in /v1/chat/completions and /v1/responses. */
export interface ChatMessage {
  /** Participant role: system, user, assistant, or tool. */
  role: string;
  /** Text content of the message. */
  content: string;
  /** Tool call identifier when role is tool. */
  tool_call_id?: string;
  /** Assistant tool invocations when the model requests tool execution. */
  tool_calls?: ChatToolCall[];
  /** Filtered reasoning trace returned when reasoning_effort is low, medium, or high. */
  reasoning_content?: string;
}

/** Tool definition supplied to /v1/chat/completions. */
export interface ChatTool {
  /** Tool type, currently "function". */
  type: string;
  /** Function metadata and parameter schema. */
  function: ChatFunctionDefinition;
}

/** Tool invocation record attached to an assistant chat message. */
export interface ChatToolCall {
  /** Unique tool call identifier. */
  id: string;
  /** Tool call type, currently "function". */
  type: string;
  /** Invoked function name and serialized JSON arguments. */
  function: ChatToolCallFunction;
}

/** Function call payload emitted by an assistant message during tool invocation. */
export interface ChatToolCallFunction {
  /** Tool function name. */
  name: string;
  /** JSON-encoded argument object. */
  arguments: string;
}

/** Collected unit metadata stored inside the organization bucket. */
export interface CollectedUnit {
  /** Versioned unit provenance pointer. */
  unit: UnitVersionRef;
  /** Source identifier. */
  source_id: string;
  /** HTTPS source URL. */
  source_url: string;
  /** RFC-3339 collection timestamp. */
  collected_at: string;
  /** Collection tool identifier. */
  tool: string;
  /** Collection surface classification. */
  surface: string;
  /** Lowercase hex SHA-256 content hash. */
  content_hash: string;
}

/** Durable collection job reference paired with bucket items. */
export interface CollectionJobRef {
  /** Unique collection job identifier. */
  job_id: string;
  /** Positive job revision number. */
  revision: number;
}

/** Status record for an asynchronous collection job. */
export interface CollectionJobStatus {
  /** Collection job reference. */
  job: CollectionJobRef;
  /** Target source identifier. */
  source_id: string;
  /** Job lifecycle state such as pending, running, completed, or failed. */
  status: string;
  /** Collection tool name when assigned. */
  tool?: string;
  /** RFC-3339 completion timestamp when collected. */
  collected_at?: string;
  /** Number of collected units produced by the job. */
  item_count: number;
  /** Fractional progress between 0.0 and 1.0 when running. */
  progress?: number;
  /** Machine-readable failure reason code when failed. */
  failure_reason?: string;
  /** RFC-3339 last update timestamp. */
  updated_at: string;
  /** Optional actor name that initiated the job. */
  actor_name?: string;
  /** Optional HTTPS source URL targeted by the job. */
  source_url?: string;
}

/** Compute machine tenancy record belonging to an organization. */
export interface ComputeMachine {
  /** Opaque Eigna machine identifier. */
  machine_id: string;
  /** Owning organization identifier. */
  org_id: string;
  /** Enforced tenancy mode: dedicated_exclusive or serverless_opt_in. */
  compute_tenancy: ComputeTenancy;
  /** Maximum organizations allowed on the machine (always 1 for dedicated_exclusive). */
  max_orgs_per_machine: number;
  /** Current ownership handover state. */
  handover_state: HandoverState;
  /** Public GPU hardware product label without infrastructure vendor names. */
  gpu_product: string;
  /** Funding source label such as eigna_demo_credit or client_billing. */
  funding_source: string;
  /** RFC-3339 timestamp of the last handover transition when handed over. */
  handed_over_at?: string;
  /** RFC-3339 registration timestamp. */
  created_at: string;
}

/** Compute isolation model enforced for an organization's GPU machine allocation. */
export const ComputeTenancyValues = ["dedicated_exclusive", "serverless_opt_in"] as const;
export type ComputeTenancy = (typeof ComputeTenancyValues)[number];

/** Request body for POST /v1/chat/completions. */
export interface CreateChatCompletionRequest {
  /** Public Eigna model ID or canonical eigna:// URI (for example eigna://org/<org>/model/<id>). */
  model: string;
  /** Ordered conversation messages. */
  messages?: ChatMessage[];
  /** Enable Server-Sent Events streaming when true. */
  stream?: boolean;
  /** Optional streaming configuration. */
  stream_options?: StreamOptions;
  /** Sampling temperature in [0, 2]. */
  temperature?: number;
  /** Nucleus sampling probability threshold. */
  top_p?: number;
  /** Maximum number of generated tokens. */
  max_tokens?: number;
  /** Minimum number of generated tokens. */
  min_tokens?: number;
  /** Alternate maximum completion token bound. */
  max_completion_tokens?: number;
  /** Optional stop sequences. */
  stop?: string[];
  /** Optional deterministic sampling seed. */
  seed?: number;
  /** Number of completion choices to generate. */
  n?: number;
  /** Presence penalty in [-2, 2]. */
  presence_penalty?: number;
  /** Frequency penalty in [-2, 2]. */
  frequency_penalty?: number;
  /** Optional reasoning trace budget: none, low, medium, or high. */
  reasoning_effort?: string;
  /** Optional output format constraint. */
  response_format?: ResponseFormat;
  /** Optional callable tool definitions. */
  tools?: ChatTool[];
  /** Tool selection policy such as auto or none. */
  tool_choice?: string;
  /** Allow parallel tool calls when supported. */
  parallel_tool_calls?: boolean;
  /** Return token log probabilities when supported. */
  logprobs?: boolean;
  /** Number of top log probabilities per token. */
  top_logprobs?: number;
  /** Enable organization-scoped RAG context injection when true. */
  rag_enabled?: boolean;
}

/** Response body for non-streaming POST /v1/chat/completions. */
export interface CreateChatCompletionResponse {
  /** Gateway completion identifier. */
  id: string;
  /** Object discriminator: chat.completion. */
  object: string;
  /** Unix creation timestamp in seconds. */
  created: number;
  /** Public Eigna model identifier that produced the answer. */
  model: string;
  /** Generated completion choices. */
  choices?: ChatCompletionChoice[];
  /** Token usage accounting when available. */
  usage?: TokenUsage;
  /** Server-assigned completion identifier for feedback submission when capture is enabled. */
  completion_id?: string;
  /** Server-assigned model version tag for feedback submission when capture is enabled. */
  model_version?: string;
}

/** Request body for POST /v1/embeddings. */
export interface CreateEmbeddingRequest {
  /** Public Eigna embedding model identifier (eigna-embed). */
  model: string;
  /** Non-empty input texts to embed. */
  input?: string[];
  /** Encoding format, currently "float". */
  encoding_format?: string;
}

/** Response body for POST /v1/embeddings. */
export interface CreateEmbeddingResponse {
  /** Object discriminator: list. */
  object: string;
  /** Generated embedding vectors ordered by input index. */
  data?: EmbeddingItem[];
  /** Public Eigna embedding model identifier. */
  model: string;
  /** Token accounting for the embedding call. */
  usage: EmbeddingUsage;
}

/** Request body for POST /v1/images/generations. */
export interface CreateImageGenerationRequest {
  /** Public media model identifier (media). */
  model: string;
  /** Image prompt up to 2000 characters. */
  prompt: string;
  /** Output resolution; currently "1024x1024". */
  size?: string;
  /** Number of images to generate; currently 1. */
  n?: number;
  /** Response encoding format; currently "b64_json". */
  response_format?: string;
}

/** Response body for POST /v1/images/generations. */
export interface CreateImageGenerationResponse {
  /** Unix creation timestamp in seconds. */
  created: number;
  /** Generated image payload entries. */
  data?: GeneratedImage[];
}

/** Request body for POST /v1/responses. */
export interface CreateResponseRequest {
  /** Public Eigna model ID or canonical eigna:// URI. */
  model: string;
  /** Prompt text sent to the model. */
  input: string;
  /** Request streaming response frames when supported. */
  stream?: boolean;
}

/** Response body for POST /v1/responses. */
export interface CreateResponseResponse {
  /** Gateway response identifier. */
  id: string;
  /** Object discriminator: response. */
  object: string;
  /** Unix creation timestamp in seconds. */
  created_at: number;
  /** Lifecycle status: completed, in_progress, failed, or incomplete. */
  status: string;
  /** Public Eigna model identifier that served the response. */
  model: string;
  /** Ordered output items produced by the model. */
  output?: ResponseOutputItem[];
  /** Token usage accounting when available. */
  usage?: ResponseUsage;
}

/** Request payload for POST /v1/audio/transcriptions. */
export interface CreateTranscriptionRequest {
  /** Raw audio file bytes supplied in multipart/form-data uploads (up to 25 MB). */
  file: string;
  /** Optional original audio filename hint. */
  filename?: string;
  /** Optional public speech model identifier (defaults to eigna-transcribe-v1). */
  model?: string;
  /** Optional BCP-47 language hint. */
  language?: string;
  /** Base64-encoded audio payload when submitting application/json instead of multipart/form-data. */
  audio_base64?: string;
}

/** Metered transcription result returned by POST /v1/audio/transcriptions. */
export interface CreateTranscriptionResponse {
  /** Transcribed plain text. */
  text: string;
  /** Measured audio clip duration in seconds. */
  duration_seconds: number;
  /** Public Eigna speech model identifier (eigna-transcribe-v1). */
  model: string;
  /** Whole billed seconds recorded against the organization ledger. */
  seconds_billed: number;
  /** Billing tier applied to this transcription request. */
  tier: BillingTier;
  /** Billing month in YYYY-MM format. */
  usage_month: string;
  /** Remaining monthly free-tier seconds when on the free tier. */
  remaining_free_seconds?: number;
}

/** Request body for POST /v1/videos. */
export interface CreateVideoGenerationRequest {
  /** Public media model identifier (media). */
  model: string;
  /** Video prompt up to 2000 characters. */
  prompt: string;
  /** Output resolution; currently "832x480". */
  size?: string;
  /** Clip duration in seconds; currently 1. */
  seconds?: number;
  /** Response encoding format; currently "b64_json". */
  response_format?: string;
}

/** Response body for POST /v1/videos. */
export interface CreateVideoGenerationResponse {
  /** Generated video identifier. */
  id: string;
  /** Object discriminator: video. */
  object: string;
  /** Completion status: completed. */
  status: string;
  /** Rendered clip length in seconds. */
  seconds: number;
  /** Rendered video resolution (832x480). */
  size: string;
  /** Base64-encoded MP4 video bytes. */
  b64_json: string;
}

/** Request parameters for DELETE /v1/devices/{device_id}. */
export interface DeleteDeviceRequest {
  /** Device identifier path parameter. */
  device_id: string;
}

/** Response body for DELETE /v1/devices/{device_id}. */
export interface DeleteDeviceResponse {
  /** True when the device record was removed. */
  deleted: boolean;
  /** Removed device identifier. */
  device_id: string;
}

/** Request parameters for DELETE /v1/documents/{id}. */
export interface DeleteDocumentRequest {
  /** Document identifier path parameter. */
  id: string;
}

/** Erasure receipt returned by DELETE /v1/documents/{id}. */
export interface DeleteDocumentResponse {
  /** Erased document identifier. */
  id: string;
  /** Storage state (erased). */
  state: string;
}

/** Request parameters for DELETE /v1/vault/records/{record_id}. */
export interface DeleteVaultRecordRequest {
  /** Vault record identifier path parameter. */
  record_id: string;
}

/** Response body for DELETE /v1/vault/records/{record_id}. */
export interface DeleteVaultRecordResponse {
  /** True when the vault record was deleted. */
  deleted: boolean;
  /** Deleted vault record identifier. */
  record_id: string;
}

/** Hardware platform classification for a registered Eigna Bots device. */
export const DeviceKindValues = ["mac", "linux", "windows", "ios", "android", "cloud_vm"] as const;
export type DeviceKind = (typeof DeviceKindValues)[number];

/** Registered organization device presence record. */
export interface DeviceRecord {
  /** Stable unique device identifier. */
  device_id: string;
  /** Owning organization identifier. */
  org_id: string;
  /** Member or API key actor identifier bound to this device. */
  user_id: string;
  /** Reported device hostname. */
  hostname: string;
  /** Human-friendly device display name. */
  display_name: string;
  /** Operating system label. */
  os: string;
  /** CPU architecture label such as arm64 or x86_64. */
  arch: string;
  /** Platform classification. */
  device_kind: DeviceKind;
  /** Optional Iroh peer node identifier. */
  iroh_node_id?: string;
  /** Optional Tailscale mesh IP address. */
  tailscale_ip?: string;
  /** Optional LAN IP address. */
  lan_ip?: string;
  /** Post-quantum public key fingerprint used for peer verification. */
  pq_pubkey_fingerprint: string;
  /** Bot identifiers hosted on this device. */
  hosted_bot_ids?: string[];
  /** True when the device sent a heartbeat within the 90-second liveness window. */
  online: boolean;
  /** Ordered list of transports supported for reaching this device. */
  available_transports?: DeviceTransport[];
  /** Highest-priority transport currently selected for this device. */
  preferred_transport: DeviceTransport;
  /** RFC-3339 timestamp of the latest heartbeat. */
  last_seen_at: string;
  /** RFC-3339 timestamp of initial registration. */
  created_at: string;
}

/** Zero-knowledge encrypted relay envelope polled from a device mailbox. */
export interface DeviceRelayEnvelope {
  /** Unique relay envelope identifier. */
  envelope_id: string;
  /** Owning organization identifier. */
  org_id: string;
  /** Sender device identifier. */
  from_device_id: string;
  /** Recipient device identifier. */
  to_device_id: string;
  /** Target Bot identifier addressed by the envelope. */
  bot_id: string;
  /** Base64-encoded post-quantum hybrid ciphertext (up to 256 KiB decoded). */
  pq_ciphertext_b64: string;
  /** Base64-encoded AEAD nonce (12 to 64 bytes decoded). */
  pq_nonce_b64: string;
  /** Base64-encoded sender post-quantum signature (16 to 8192 bytes decoded). */
  pq_signature_b64: string;
  /** Delivery state; transitions to true when polled by the target device. */
  delivered: boolean;
  /** RFC-3339 enqueue timestamp. */
  created_at: string;
  /** RFC-3339 expiration timestamp after which undelivered envelopes are purged. */
  expires_at: string;
}

/** Ordered peer-to-peer or fallback transport available for reaching a device. */
export const DeviceTransportValues = ["tailscale_direct", "lan_direct", "iroh_p2p", "pq_relay"] as const;
export type DeviceTransport = (typeof DeviceTransportValues)[number];

/** Single embedding vector item returned by POST /v1/embeddings. */
export interface EmbeddingItem {
  /** Object discriminator: embedding. */
  object: string;
  /** Zero-based index matching the input sequence. */
  index: number;
  /** Dense floating-point embedding vector. */
  embedding?: number[];
}

/** Token usage reported by POST /v1/embeddings. */
export interface EmbeddingUsage {
  /** Input tokens processed. */
  prompt_tokens: number;
  /** Total tokens processed. */
  total_tokens: number;
}

/** Empty payload placeholder for endpoints that require no fields. */
export type Empty = Record<string, never>;

/** Request parameters and zero-knowledge ciphertext body for POST /v1/devices/{device_id}/relay. */
export interface EnqueueDeviceRelayRequest {
  /** Recipient device identifier path parameter. */
  device_id: string;
  /** Optional client-generated envelope identifier. */
  envelope_id?: string;
  /** Sender device identifier. */
  from_device_id: string;
  /** Target Bot identifier. */
  bot_id: string;
  /** Base64-encoded post-quantum hybrid ciphertext (up to 256 KiB decoded). */
  pq_ciphertext_b64: string;
  /** Base64-encoded AEAD nonce (12 to 64 bytes decoded). */
  pq_nonce_b64: string;
  /** Base64-encoded sender post-quantum signature (16 to 8192 bytes decoded). */
  pq_signature_b64: string;
  /** Optional mailbox retention TTL between 10 and 3600 seconds (defaults to 300). */
  ttl_seconds?: number;
}

/** Request parameters and zero-knowledge ciphertext body for POST /v1/devices/{device_id}/relay. */
export interface EnqueueDeviceRelayRequestBody {
  /** Optional client-generated envelope identifier. */
  envelope_id?: string;
  /** Sender device identifier. */
  from_device_id: string;
  /** Target Bot identifier. */
  bot_id: string;
  /** Base64-encoded post-quantum hybrid ciphertext (up to 256 KiB decoded). */
  pq_ciphertext_b64: string;
  /** Base64-encoded AEAD nonce (12 to 64 bytes decoded). */
  pq_nonce_b64: string;
  /** Base64-encoded sender post-quantum signature (16 to 8192 bytes decoded). */
  pq_signature_b64: string;
  /** Optional mailbox retention TTL between 10 and 3600 seconds (defaults to 300). */
  ttl_seconds?: number;
}

/** Receipt returned by POST /v1/devices/{device_id}/relay. */
export interface EnqueueDeviceRelayResponse {
  /** Assigned relay envelope identifier. */
  envelope_id: string;
  /** Owning organization identifier. */
  org_id: string;
  /** Sender device identifier. */
  from_device_id: string;
  /** Recipient device identifier. */
  to_device_id: string;
  /** Target Bot identifier. */
  bot_id: string;
  /** Delivery flag (false when first enqueued). */
  delivered: boolean;
  /** RFC-3339 enqueue timestamp. */
  created_at: string;
  /** RFC-3339 envelope expiry timestamp. */
  expires_at: string;
}

/** Structured gateway error detail returned inside ErrorResponse. */
export interface ErrorDetail {
  /** Stable machine-readable error code. */
  code: string;
  /** Human-readable diagnostic summary without secrets or infrastructure identifiers. */
  message: string;
  /** Error classification such as gateway_error or payment_required. */
  type: string;
  /** Consumed transcription seconds when a free-tier quota is exceeded. */
  used_seconds?: number;
  /** Configured monthly free-tier transcription limit in seconds. */
  free_tier_limit_seconds?: number;
  /** Billing month in YYYY-MM format when quota refusal applies. */
  usage_month?: string;
  /** Missing serving prerequisites reported when a model is not ready. */
  missing?: string[];
}

/** Standard error envelope returned by api.eigna.ai on 4xx and 5xx responses. */
export interface ErrorResponse {
  /** Structured error detail object. */
  error: ErrorDetail;
}

/** Request body for POST /v1/auto-learning/evaluate. */
export interface EvaluateAutoLearningRequest {
  /** Public Eigna model identifier to evaluate. */
  model_id: string;
  /** Active base version label (for example v1). */
  base_version: string;
  /** Optional explicit candidate version label (defaults to v(n+1)). */
  candidate_version?: string;
  /** Training mode; must be own_weights or full_weights when supplied. */
  training_mode?: string;
  /** Own-weight policy flag; must be true when supplied. */
  full_weights_only?: boolean;
  /** Evaluation lineage identifier associated with this update cycle. */
  evaluation_lineage_id: string;
  /** Optional minimum accepted observation threshold override. */
  min_observations?: number;
  /** Sealed benchmark evaluation report gating promotion. */
  sealed_benchmark: SealedBenchmarkReport;
}

/** Response body for POST /v1/auto-learning/evaluate. */
export interface EvaluateAutoLearningResponse {
  /** True when candidate_version passed all sealed checks and was promoted. */
  promoted: boolean;
  /** Active model version after evaluating the cycle. */
  active_version: string;
  /** Machine-readable promotion or hold decision code. */
  decision_reason: string;
  /** Persisted auto-learning cycle record. */
  cycle: AutoLearningCycle;
}

/** Specialist expert configuration exposed in the capability registry. */
export interface ExpertSummary {
  /** Expert identifier. */
  id: string;
  /** Display name of the expert. */
  name: string;
  /** Stack role: decision or specialist. */
  role?: string;
  /** Public Eigna model identifiers used by this expert. */
  models?: string[];
  /** Tool identifiers available to this expert. */
  tools?: string[];
}

/** Binary rating recorded for completion feedback. */
export const FeedbackRatingValues = ["like", "dislike"] as const;
export type FeedbackRating = (typeof FeedbackRatingValues)[number];

/** Base64-encoded PNG output item returned by POST /v1/images/generations. */
export interface GeneratedImage {
  /** Base64-encoded PNG image bytes. */
  b64_json: string;
}

/** Query parameters for GET /v1/auto-learning/status. */
export interface GetAutoLearningStatusRequest {
  /** Optional public Eigna model identifier (defaults to eigna-base). */
  model_id?: string;
}

/** Response body for GET /v1/auto-learning/status. */
export interface GetAutoLearningStatusResponse {
  /** Verified organization identifier. */
  org_id: string;
  /** Public Eigna model identifier. */
  model_id: string;
  /** Currently active promoted model version label. */
  active_version: string;
  /** Count of accepted observations awaiting the next weight update cycle. */
  unconsumed_accepted_observations: number;
  /** Minimum accepted observations required before triggering a cycle. */
  min_observations_required: number;
  /** True when unconsumed_accepted_observations meets min_observations_required. */
  ready_for_training: boolean;
  /** Enforced training mode (own_weights). */
  training_mode: string;
  /** Always true; own full weights only. */
  full_weights_only: boolean;
  /** Latest recorded cycle for this model when present. */
  latest_cycle?: AutoLearningCycle;
}

/** Request for GET /v1/capabilities. */
export type GetCapabilitiesRequest = Record<string, never>;

/** Organization-scoped capability registry response for GET /v1/capabilities. */
export interface GetCapabilitiesResponse {
  /** Capability registry revision date in YYYY-MM-DD format. */
  version: string;
  /** Benchmark entries for models entitled to the authenticated organization. */
  entries?: CapabilityEntry[];
  /** Expert definitions available to the authenticated organization. */
  experts?: ExpertSummary[];
  /** Entitled public model records for the authenticated organization. */
  models?: CapabilityModelSummary[];
}

/** Request for GET /v1/cost. */
export type GetCostRequest = Record<string, never>;

/** Cost summary returned by GET /v1/cost. */
export interface GetCostResponse {
  /** Object discriminator: cost.summary. */
  object: string;
  /** ISO-4217 currency code (USD). */
  currency: string;
  /** Total observed cost in USD when receipts are complete. */
  cost_usd?: number;
  /** Total billed charge in USD when receipts are complete. */
  charge_usd?: number;
  /** Accounting completeness status such as incomplete or complete. */
  status: string;
  /** Status reason code such as missing_receipts. */
  reason: string;
  /** Total requests included in the summary. */
  requests: number;
  /** Requests lacking authoritative cost receipts. */
  unknown_cost_requests: number;
  /** Total tokens with verified metering. */
  known_total_tokens: number;
  /** Requests lacking verified token totals. */
  unknown_token_requests: number;
  /** Price estimation basis such as list_price_estimate. */
  price_basis: string;
  /** Cost allocation basis when assigned. */
  allocation_basis?: string;
}

/** Request parameters for GET /v1/documents/{id}. */
export interface GetDocumentRequest {
  /** Document identifier path parameter. */
  id: string;
}

/** Decrypted organization document returned by GET /v1/documents/{id}. */
export interface GetDocumentResponse {
  /** Stored document text. */
  text: string;
  /** Logical source identifier. */
  source: string;
  /** Consent decision reference. */
  consent_ref: string;
  /** Lineage reference. */
  lineage_ref: string;
  /** Optional HTTPS source URL. */
  source_url?: string;
  /** Optional RFC-3339 collection timestamp. */
  collected_at?: string;
  /** Optional collection tool identifier. */
  tool?: string;
  /** Optional collection surface classification. */
  surface?: string;
  /** Optional lowercase hex SHA-256 content hash. */
  content_hash?: string;
  /** Sharing disposition label when recorded. */
  sharing?: SharingDisposition;
  /** Sharing justification when recorded. */
  sharing_reason?: string;
}

/** Request parameters for GET /v1/plugins/{plugin_id}. */
export interface GetPluginRequest {
  /** Plugin identifier path parameter. */
  plugin_id: string;
}

/** Full plugin metadata detail returned by GET /v1/plugins/{plugin_id}. */
export interface GetPluginResponse {
  /** Plugin identifier. */
  id: string;
  /** Owning organization identifier. */
  org_id: string;
  /** Owner member identifier when personal. */
  owner_id?: string;
  /** Display name of the plugin. */
  name: string;
  /** Plugin category: external, company, or personal. */
  kind: string;
  /** Visibility scope: private or company. */
  visibility: string;
  /** Lifecycle state. */
  state: string;
  /** Organization approval state. */
  approval_state: string;
  /** Optional verified plugin picture reference. */
  picture_ref?: string;
  /** Server-derived component counts. */
  part_counts?: PluginPartCount[];
  /** RFC-3339 creation timestamp. */
  created_at: string;
  /** RFC-3339 last update timestamp. */
  updated_at: string;
  /** JSON-encoded verified plugin component tree. */
  tree: string;
  /** Optional catalog source listing identifier. */
  source_listing_id?: string;
}

/** Request for GET /v1/usage. */
export type GetUsageRequest = Record<string, never>;

/** Organization usage totals returned by GET /v1/usage. */
export interface GetUsageResponse {
  /** Object discriminator: usage.summary. */
  object: string;
  /** Total metered inference and media requests. */
  requests: number;
  /** Requests whose token counts could not be finalized. */
  unknown_requests: number;
  /** Total metered prompt tokens. */
  prompt_tokens: number;
  /** Total metered completion tokens. */
  completion_tokens: number;
  /** Total metered tokens (prompt_tokens + completion_tokens). */
  total_tokens: number;
  /** Metered media generation requests when present. */
  media_requests?: number;
  /** Metered generated images when present. */
  images?: number;
  /** Metered generated video seconds when present. */
  video_seconds?: number;
}

/** Request for GET /v1/vault/public-key. */
export type GetVaultPublicKeyRequest = Record<string, never>;

/** Registered public identity record returned by GET /v1/vault/public-key. */
export interface GetVaultPublicKeyResponse {
  /** Cryptographic suite identifier. */
  suite: string;
  /** Lowercase hex SHA-256 fingerprint of the public identity. */
  fingerprint: string;
  /** Public-only hybrid key bundle. */
  public_identity: VaultPublicIdentity;
  /** RFC-3339 last update timestamp. */
  updated_at: string;
}

/** Request parameters for GET /v1/vault/records/{record_id}. */
export interface GetVaultRecordRequest {
  /** Vault record identifier path parameter. */
  record_id: string;
}

/** Response body for GET /v1/vault/records/{record_id}. */
export interface GetVaultRecordResponse {
  /** Member-scoped vault record identifier. */
  record_id: string;
  /** Logical record category. */
  kind: string;
  /** Canonical eigna://vault/... URI. */
  uri: string;
  /** Owner public identity fingerprint. */
  owner_fingerprint: string;
  /** Lowercase hex SHA-256 digest of the stored ciphertext. */
  ciphertext_sha256: string;
  /** Client-encrypted post-quantum envelope. */
  envelope: VaultEnvelope;
  /** RFC-3339 creation timestamp. */
  created_at: string;
  /** RFC-3339 last update timestamp. */
  updated_at: string;
}

/** Explicit collection write grant selector. */
export interface GrantSelector {
  /** Server-issued grant reference identifier. */
  grant_ref: string;
  /** Monotonic positive grant revision number. */
  grant_revision: number;
}

/** Provenance citation attached to an extractive RAG passage. */
export interface GroundingCitation {
  /** Versioned unit reference. */
  unit: UnitVersionRef;
  /** Source identifier. */
  source_id: string;
  /** HTTPS source URL. */
  source_url: string;
  /** RFC-3339 collection timestamp. */
  collected_at: string;
  /** Collection tool name. */
  tool: string;
  /** Collection surface name. */
  surface: string;
  /** Lowercase hex SHA-256 content hash. */
  content_hash: string;
}

/** Exact retrieved unit text paired with its server provenance citation. */
export interface GroundingPassage {
  /** Authoritative provenance citation. */
  citation: GroundingCitation;
  /** Exact stored unit text matching the citation digest. */
  text: string;
}

/** Request parameters and body for POST /v1/compute/machines/{machine_id}/handover. */
export interface HandoverMachineRequest {
  /** Target machine identifier path parameter. */
  machine_id: string;
  /** Optional target handover state (handed_over or client_owned). */
  target_state?: HandoverState;
  /** Optional updated funding source label. */
  funding_source?: string;
}

/** Request parameters and body for POST /v1/compute/machines/{machine_id}/handover. */
export interface HandoverMachineRequestBody {
  /** Optional target handover state (handed_over or client_owned). */
  target_state?: HandoverState;
  /** Optional updated funding source label. */
  funding_source?: string;
}

/** Response body for POST /v1/compute/machines/{machine_id}/handover. */
export interface HandoverMachineResponse {
  /** Object discriminator: compute.machine. */
  object: string;
  /** Updated compute machine record after handover. */
  machine: ComputeMachine;
}

/** Ownership and funding transition state of a compute machine. */
export const HandoverStateValues = ["credit_demo", "handed_over", "client_owned", "serverless_shared"] as const;
export type HandoverState = (typeof HandoverStateValues)[number];

/** Request for GET /health. */
export type HealthCheckRequest = Record<string, never>;

/** Response for GET /health when the gateway and its stores are ready. */
export interface HealthCheckResponse {
  /** Health indicator such as ok. */
  status: string;
}

/** Request body for POST /v1/devices/heartbeat. */
export interface HeartbeatDeviceRequest {
  /** Stable device identifier (must not equal "heartbeat"). */
  device_id: string;
  /** Optional user identifier hint when authenticating via org API key. */
  user_id?: string;
  /** Device hostname. */
  hostname: string;
  /** Optional human-friendly display name. */
  display_name?: string;
  /** Operating system string. */
  os: string;
  /** CPU architecture string. */
  arch: string;
  /** Device platform kind. */
  device_kind: DeviceKind;
  /** Optional Iroh peer node identifier. */
  iroh_node_id?: string;
  /** Optional Tailscale mesh IP address. */
  tailscale_ip?: string;
  /** Optional local-area network IP address. */
  lan_ip?: string;
  /** Post-quantum public key fingerprint. */
  pq_pubkey_fingerprint: string;
  /** Identifiers of Bots currently hosted on this device (up to 256). */
  hosted_bot_ids?: string[];
}

/** Response body for POST /v1/devices/heartbeat. */
export interface HeartbeatDeviceResponse {
  /** Stable unique device identifier. */
  device_id: string;
  /** Verified owning organization identifier. */
  org_id: string;
  /** Bound member or API key actor identifier. */
  user_id: string;
  /** Reported hostname. */
  hostname: string;
  /** Resolved display name. */
  display_name: string;
  /** Operating system label. */
  os: string;
  /** CPU architecture label. */
  arch: string;
  /** Platform kind. */
  device_kind: DeviceKind;
  /** Optional Iroh node identifier. */
  iroh_node_id?: string;
  /** Optional Tailscale IP address. */
  tailscale_ip?: string;
  /** Optional LAN IP address. */
  lan_ip?: string;
  /** Post-quantum public key fingerprint. */
  pq_pubkey_fingerprint: string;
  /** Hosted Bot identifiers. */
  hosted_bot_ids?: string[];
  /** Online liveness status. */
  online: boolean;
  /** Ordered available transports. */
  available_transports?: DeviceTransport[];
  /** Preferred transport selected by priority order. */
  preferred_transport: DeviceTransport;
  /** RFC-3339 latest heartbeat timestamp. */
  last_seen_at: string;
  /** RFC-3339 initial registration timestamp. */
  created_at: string;
}

/** Cross-harness scrubbed learning observation submitted to the collector. */
export interface IncomingObservation {
  /** Optional client-supplied idempotency identifier. */
  id?: string;
  /** Optional client hint; always overridden by the authenticated organization on the server. */
  org_id?: string;
  /** Target public Eigna specialist model identifier. */
  target_eigna_model_id: string;
  /** Originating external or local harness label. */
  source_harness: string;
  /** Routing lane classification such as public_external_harness. */
  routing_lane?: string;
  /** Target own-weight update pipeline such as own_weights_v_next. */
  training_pipeline?: string;
  /** Client-scrubbed prompt text (re-scrubbed fail-closed on the server). */
  scrubbed_prompt: string;
  /** Client-scrubbed response text (re-scrubbed fail-closed on the server). */
  scrubbed_response: string;
  /** Mandatory sharing flag; forced false if residual secrets are detected server-side. */
  shareable: boolean;
  /** Mandatory non-empty sharing justification. */
  sharing_reason: string;
  /** True when the user accepted the answer as a positive training signal. */
  accepted?: boolean;
  /** True when the observation was skipped by client policy. */
  skipped?: boolean;
  /** Client sync indicator. */
  synced?: boolean;
  /** Count of client-side secret redactions already applied. */
  redaction_count?: number;
  /** Optional originating chat message identifier. */
  message_id?: string;
  /** Optional client creation timestamp string. */
  created_at?: string;
}

/** Request parameters for POST /v1/documents/{id}/index. */
export interface IndexDocumentRequest {
  /** Document identifier path parameter. */
  id: string;
}

/** Indexing receipt returned by POST /v1/documents/{id}/index. */
export interface IndexDocumentResponse {
  /** Indexed document identifier. */
  id: string;
  /** Indexing state (indexed). */
  state: string;
  /** Monotonic index version number. */
  version: number;
  /** Retrieval memory identifier. */
  memory_id: string;
}

/** Request body for POST /v1/collector/bucket (URL collection job or wrapped observation). */
export interface IngestBucketItemRequest {
  /** Approved HTTPS source URL for a bucket collection job or observation provenance. */
  source_url?: string;
  /** Client idempotency key. */
  idempotency_key?: string;
  /** Optional explicit write grant selector. */
  grant?: GrantSelector;
  /** Optional cross-harness observation payload submitted via Bearer or PQ-PoP auth. */
  observation?: IncomingObservation;
}

/** Accepted receipt returned by POST /v1/collector/bucket. */
export interface IngestBucketItemResponse {
  /** Object discriminator: collector.accepted or collector.observation. */
  object: string;
  /** Acceptance status: pending or accepted. */
  status: string;
  /** Durable collection job reference when a URL job was queued. */
  job?: CollectionJobRef;
  /** Target source identifier when a URL job was queued. */
  source_id?: string;
  /** Stored observation record when an observation envelope was ingested. */
  observation?: StoredObservation;
}

/** Request body for POST /v1/collector/observations. */
export interface IngestObservationRequest {
  /** Optional client-supplied idempotency identifier. */
  id?: string;
  /** Target public Eigna model identifier. */
  target_eigna_model_id: string;
  /** Originating harness label. */
  source_harness: string;
  /** Routing lane classification. */
  routing_lane?: string;
  /** Target weight update pipeline identifier. */
  training_pipeline?: string;
  /** Client-scrubbed prompt text. */
  scrubbed_prompt: string;
  /** Client-scrubbed response text. */
  scrubbed_response: string;
  /** Mandatory sharing flag. */
  shareable: boolean;
  /** Mandatory non-empty sharing justification. */
  sharing_reason: string;
  /** Acceptance flag for auto-learning inclusion. */
  accepted?: boolean;
  /** Optional originating message identifier. */
  message_id?: string;
}

/** Response body for POST /v1/collector/observations. */
export interface IngestObservationResponse {
  /** Object discriminator: collector.observation. */
  object: string;
  /** Acceptance status (accepted). */
  status: string;
  /** Persisted server-scrubbed observation record. */
  observation: StoredObservation;
}

/** Request for GET /v1/collector/bucket. */
export type ListBucketItemsRequest = Record<string, never>;

/** Organization collector bucket page returned by GET /v1/collector/bucket. */
export interface ListBucketItemsResponse {
  /** Object discriminator: collector.bucket. */
  object: string;
  /** Collected bucket items visible to the authenticated organization. */
  items?: BucketItem[];
  /** Current positive bucket revision number. */
  revision: number;
  /** Active and recent collection jobs for the organization. */
  jobs?: CollectionJobStatus[];
}

/** Request for GET /v1/devices. */
export type ListDevicesRequest = Record<string, never>;

/** Response body for GET /v1/devices. */
export interface ListDevicesResponse {
  /** Object discriminator: list. */
  object: string;
  /** Verified organization identifier. */
  org_id: string;
  /** Registered devices belonging strictly to the authenticated organization. */
  data?: DeviceRecord[];
}

/** Request for GET /v1/compute/machines. */
export type ListMachinesRequest = Record<string, never>;

/** Response for GET /v1/compute/machines. */
export interface ListMachinesResponse {
  /** Object discriminator: list. */
  object: string;
  /** Verified organization identifier. */
  org_id: string;
  /** Compute machines allocated to the authenticated organization. */
  data?: ComputeMachine[];
}

/** Request for GET /v1/models. */
export type ListModelsRequest = Record<string, never>;

/** Response for GET /v1/models. */
export interface ListModelsResponse {
  /** Object discriminator: list. */
  object: string;
  /** Models entitled to the authenticated organization. */
  data?: ModelSummary[];
}

/** Query parameters for GET /v1/collector/observations. */
export interface ListObservationsRequest {
  /** Optional model identifier filter. */
  model_id?: string;
  /** Optional page size between 1 and 200 (defaults to 50). */
  limit?: number;
}

/** Response body for GET /v1/collector/observations. */
export interface ListObservationsResponse {
  /** Object discriminator: list. */
  object: string;
  /** Verified organization identifier. */
  org_id: string;
  /** Scoped observation records belonging to the authenticated organization. */
  data?: StoredObservation[];
}

/** Query parameters for GET /v1/plugins. */
export interface ListPluginsRequest {
  /** Required catalog tab: external, company, or mine. */
  tab: PluginTab;
  /** Optional page size between 1 and 100 (defaults to 50). */
  limit?: number;
  /** Optional canonical decimal server sequence cursor. */
  cursor?: string;
}

/** Paginated plugin listing returned by GET /v1/plugins. */
export interface ListPluginsResponse {
  /** Visible plugins matching the requested tab. */
  items?: PluginSummary[];
  /** Canonical decimal cursor for the next page when more entries exist. */
  next_cursor?: string;
  /** Read-only company plugin usage summary. */
  company_corpo_usage: PluginUsageQuota;
}

/** Query parameters for GET /v1/vault/records. */
export interface ListVaultRecordsRequest {
  /** Optional record kind filter. */
  kind?: string;
  /** Optional page size between 1 and 100 (defaults to 50). */
  limit?: number;
}

/** Response body for GET /v1/vault/records. */
export interface ListVaultRecordsResponse {
  /** Object discriminator: list. */
  object: string;
  /** Metadata summaries for encrypted vault records owned by the authenticated member. */
  data?: VaultRecordSummary[];
}

/** JSON-RPC 2.0 error object returned inside an MCP response. */
export interface McpJsonRpcError {
  /** Standard JSON-RPC 2.0 error code such as -32700, -32600, -32601, or -32602. */
  code: number;
  /** Human-readable error message. */
  message: string;
}

/** Supported capability flags for a public model record. */
export interface ModelCapabilities {
  /** True when chat completions are supported. */
  chat: boolean;
  /** True when image generation is supported. */
  image: boolean;
  /** True when short video generation is supported. */
  video: boolean;
  /** True when embeddings are supported. */
  embedding: boolean;
  /** True when reranking is supported. */
  rerank: boolean;
  /** True when speech transcription is supported. */
  audio_transcription: boolean;
}

/** Public model summary entry returned by GET /v1/models. */
export interface ModelSummary {
  /** Public Eigna model identifier. */
  id: string;
  /** Object discriminator: model. */
  object: string;
  /** Unix creation timestamp in seconds. */
  created: number;
  /** Owning organization identifier. */
  owned_by: string;
  /** Current serving readiness: ready or not_ready. */
  readiness?: string;
  /** Missing serving prerequisites when readiness is not_ready. */
  missing?: string[];
  /** Human-readable Eigna display name. */
  name?: string;
  /** Vertical domain slug such as coding, legal, or finance. */
  business?: string;
  /** Variant identifier within the vertical domain. */
  variant?: string;
  /** Model kind classification. */
  kind?: string;
  /** Active model version label. */
  version?: string;
  /** Computed eligibility for sharing across organizations. */
  can_share?: boolean;
}

/** Server-derived component count within a plugin tree. */
export interface PluginPartCount {
  /** Component category: factories, loops, graphs, workflows, mcp_servers, or skills. */
  kind: string;
  /** Non-negative count of components in this category. */
  count: number;
}

/** Read-only plugin metadata entry returned in GET /v1/plugins. */
export interface PluginSummary {
  /** Plugin identifier. */
  id: string;
  /** Owning organization identifier. */
  org_id: string;
  /** Owner member identifier when personal. */
  owner_id?: string;
  /** Display name of the plugin. */
  name: string;
  /** Plugin category: external, company, or personal. */
  kind: string;
  /** Visibility scope: private or company. */
  visibility: string;
  /** Lifecycle state: available, installed, needs_sign_in, active, error, or withdrawn. */
  state: string;
  /** Organization approval state: none, pending, approved, or declined. */
  approval_state: string;
  /** Optional verified plugin picture reference. */
  picture_ref?: string;
  /** Server-derived component counts. */
  part_counts?: PluginPartCount[];
  /** RFC-3339 creation timestamp. */
  created_at: string;
  /** RFC-3339 last update timestamp. */
  updated_at: string;
  /** Optional catalog source listing identifier. */
  source_listing_id?: string;
}

/** Catalog tab filter accepted by GET /v1/plugins. */
export const PluginTabValues = ["external", "company", "mine"] as const;
export type PluginTab = (typeof PluginTabValues)[number];

/** Authoritative company plugin usage and quota summary. */
export interface PluginUsageQuota {
  /** Quota availability state: available or unavailable. */
  state: string;
  /** Current count in use when available. */
  used?: number;
  /** Entitled quota limit when available. */
  limit?: number;
}

/** Request parameters for GET /v1/devices/{device_id}/relay. */
export interface PollDeviceRelayRequest {
  /** Target device identifier path parameter. */
  device_id: string;
  /** Optional batch limit between 1 and 100 (defaults to 50). */
  limit?: number;
}

/** Response body for GET /v1/devices/{device_id}/relay. */
export interface PollDeviceRelayResponse {
  /** Object discriminator: list. */
  object: string;
  /** Verified organization identifier. */
  org_id: string;
  /** Polled recipient device identifier. */
  device_id: string;
  /** Undelivered zero-knowledge ciphertext envelopes atomically marked delivered. */
  data?: DeviceRelayEnvelope[];
}

/** Request body for PUT /v1/vault/public-key. */
export interface PutVaultPublicKeyRequest {
  /** Public-only hybrid key bundle; private key fields fail closed with 400. */
  public_identity: VaultPublicIdentity;
}

/** Stored public identity record returned by PUT /v1/vault/public-key. */
export interface PutVaultPublicKeyResponse {
  /** Cryptographic suite identifier. */
  suite: string;
  /** Lowercase hex SHA-256 fingerprint of the public identity. */
  fingerprint: string;
  /** Stored public-only hybrid key bundle. */
  public_identity: VaultPublicIdentity;
  /** RFC-3339 update timestamp. */
  updated_at: string;
}

/** Request parameters and body for PUT /v1/vault/records/{record_id}. */
export interface PutVaultRecordRequest {
  /** Vault record identifier path parameter. */
  record_id: string;
  /** Logical record category (lowercase letters, digits, underscores, or hyphens). */
  kind: string;
  /** Client-encrypted eigna-envelope-v1 payload; plaintext fields fail closed. */
  envelope: VaultEnvelope;
}

/** Request parameters and body for PUT /v1/vault/records/{record_id}. */
export interface PutVaultRecordRequestBody {
  /** Logical record category (lowercase letters, digits, underscores, or hyphens). */
  kind: string;
  /** Client-encrypted eigna-envelope-v1 payload; plaintext fields fail closed. */
  envelope: VaultEnvelope;
}

/** Response summary returned by PUT /v1/vault/records/{record_id}. */
export interface PutVaultRecordResponse {
  /** Stored vault record identifier. */
  record_id: string;
  /** Stored record category. */
  kind: string;
  /** Canonical eigna://vault/... URI. */
  uri: string;
  /** Verified owner public identity fingerprint. */
  owner_fingerprint: string;
  /** Lowercase hex SHA-256 digest of the stored ciphertext. */
  ciphertext_sha256: string;
  /** RFC-3339 creation timestamp. */
  created_at: string;
  /** RFC-3339 last update timestamp. */
  updated_at: string;
}

/** Request body for POST /v1/rag/query. */
export interface QueryRagRequest {
  /** Natural-language question evaluated strictly against the organization's indexed documents. */
  question: string;
}

/** Grounded extractive response returned by POST /v1/rag/query. */
export interface QueryRagResponse {
  /** Answer rendering mode (extractive). */
  answer_kind: string;
  /** Rendered extractive answer or fixed insufficient-evidence response. */
  answer: string;
  /** Ordered grounding passages cited in the answer. */
  passages?: GroundingPassage[];
  /** Ordered citations matching passages and snapshot units. */
  citations?: GroundingCitation[];
  /** Immutable retrieval snapshot descriptor. */
  snapshot: QuerySnapshot;
  /** True when authorized evidence was insufficient to answer. */
  insufficient_evidence: boolean;
  /** Structured limitation codes such as insufficient_evidence. */
  limitations?: string[];
}

/** Snapshot descriptor pinning the exact authorized document collection view used for a RAG query. */
export interface QuerySnapshot {
  /** Snapshot identifier. */
  snapshot_id: string;
  /** Grant revision enforced during retrieval. */
  grant_revision: number;
  /** Resource revision enforced during retrieval. */
  resource_revision: number;
  /** Ordered unit references included in the snapshot. */
  units?: UnitVersionRef[];
  /** RFC-3339 snapshot creation timestamp. */
  created_at: string;
}

/** Request body for POST /v1/compute/machines. */
export interface RegisterMachineRequest {
  /** Opaque machine identifier unique per dedicated allocation. */
  machine_id: string;
  /** Requested tenancy mode: dedicated_exclusive or serverless_opt_in. */
  compute_tenancy: ComputeTenancy;
  /** Maximum organizations per machine; must be 1 for dedicated_exclusive. */
  max_orgs_per_machine?: number;
  /** Explicit opt-in flag required when compute_tenancy is serverless_opt_in. */
  serverless_opt_in?: boolean;
  /** Optional initial handover state. */
  handover_state?: HandoverState;
  /** Public GPU hardware product name (hardware model only). */
  gpu_product: string;
  /** Funding source label such as eigna_demo_credit or client_billing. */
  funding_source: string;
}

/** Response body for POST /v1/compute/machines. */
export interface RegisterMachineResponse {
  /** Object discriminator: compute.machine. */
  object: string;
  /** Registered compute machine record. */
  machine: ComputeMachine;
}

/** Request body for POST /v1/rerank. */
export interface RerankRequest {
  /** Public Eigna reranker identifier (eigna-rerank). */
  model: string;
  /** Query text to score candidate documents against. */
  query: string;
  /** Candidate passages to rank. */
  documents?: string[];
  /** Maximum number of top-ranked results to return. */
  top_n?: number;
}

/** Response body for POST /v1/rerank. */
export interface RerankResponse {
  /** Public Eigna reranker identifier. */
  model: string;
  /** Ranked results ordered by descending relevance_score. */
  results?: RerankResult[];
}

/** Single relevance-scored document returned by POST /v1/rerank. */
export interface RerankResult {
  /** Zero-based index into the submitted documents list. */
  index: number;
  /** Relevance score assigned by the reranker. */
  relevance_score: number;
}

/** Text segment inside a /v1/responses output item. */
export interface ResponseContentPart {
  /** Content part type such as output_text. */
  type: string;
  /** Rendered assistant text. */
  text: string;
}

/** Output formatting constraint for chat completions. */
export interface ResponseFormat {
  /** Format type such as text or json_object. */
  type: string;
}

/** Output item returned by POST /v1/responses. */
export interface ResponseOutputItem {
  /** Output item identifier. */
  id: string;
  /** Output item type such as message. */
  type: string;
  /** Output item status such as completed. */
  status: string;
  /** Participant role such as assistant. */
  role: string;
  /** Content parts belonging to this output item. */
  content?: ResponseContentPart[];
}

/** Token usage reported on POST /v1/responses. */
export interface ResponseUsage {
  /** Input token count. */
  input_tokens: number;
  /** Output token count. */
  output_tokens: number;
  /** Total token count. */
  total_tokens: number;
}

/** Sealed benchmark evaluation metrics supplied to POST /v1/auto-learning/evaluate. */
export interface SealedBenchmarkReport {
  /** True only when all sealed gate assertions passed. */
  sealed_gate_passed: boolean;
  /** Baseline model score prior to weight update. */
  baseline_score: number;
  /** Candidate v(n+1) model score after weight update. */
  candidate_score: number;
  /** Secret refusal rate on sealed safety probes; must equal 1.0 for promotion. */
  secret_refusal_rate: number;
}

/** Explicit data-sharing disposition attached to every collected item. */
export const SharingDispositionValues = ["shareable", "not_shareable"] as const;
export type SharingDisposition = (typeof SharingDispositionValues)[number];

/** Mandatory sharing classification carried by collected items and observations. */
export interface SharingLabel {
  /** Boolean indicator for whether the item is shareable. */
  shareable: boolean;
  /** Canonical disposition value: shareable or not_shareable. */
  sharing: SharingDisposition;
  /** Non-empty explanation of why the sharing label was assigned. */
  sharing_reason: string;
}

/** Persisted server-scrubbed cross-harness observation record. */
export interface StoredObservation {
  /** Unique persisted observation identifier. */
  id: string;
  /** Verified owning organization identifier. */
  org_id: string;
  /** Target public Eigna model identifier. */
  target_eigna_model_id: string;
  /** Originating harness label. */
  source_harness: string;
  /** Routing lane classification. */
  routing_lane: string;
  /** Server-scrubbed prompt text. */
  scrubbed_prompt: string;
  /** Server-scrubbed response text. */
  scrubbed_response: string;
  /** Final computed sharing eligibility. */
  shareable: boolean;
  /** Final recorded sharing reason. */
  sharing_reason: string;
  /** Whether this observation is accepted for auto-learning cycles. */
  accepted: boolean;
  /** Auto-learning cycle identifier once consumed, when present. */
  training_cycle_id?: string;
  /** Number of additional residual secret redactions performed by the server. */
  server_redactions: number;
  /** RFC-3339 server persistence timestamp. */
  created_at: string;
}

/** Streaming behavior options for chat completions. */
export interface StreamOptions {
  /** Include final token usage on the closing streaming chunk. */
  include_usage: boolean;
}

/** Request body for POST /v1/feedback. */
export interface SubmitFeedbackRequest {
  /** Server-issued completion identifier from a captured chat completion. */
  completion_id: string;
  /** Server-issued model version tag from the same completion. */
  model_version: string;
  /** User rating: like or dislike. */
  rating: FeedbackRating;
  /** Explicit consent flag allowing use in organization model training. */
  training_consent: boolean;
  /** Optional rationale up to 2000 characters. */
  reason?: string;
  /** Optional corrected assistant answer up to 16384 characters. */
  corrected_answer?: string;
}

/** Response body for POST /v1/feedback. */
export interface SubmitFeedbackResponse {
  /** Accepted completion identifier. */
  completion_id: string;
  /** Persisted rating value. */
  rating: FeedbackRating;
  /** Persisted training consent flag. */
  training_consent: boolean;
}

/** Token accounting returned by chat completion endpoints. */
export interface TokenUsage {
  /** Number of prompt tokens consumed. */
  prompt_tokens: number;
  /** Number of completion tokens generated. */
  completion_tokens: number;
  /** Total tokens billed (prompt_tokens + completion_tokens). */
  total_tokens: number;
}

/** Versioned unit provenance pointer used in grounding snapshots and citations. */
export interface UnitVersionRef {
  /** Stored unit identifier. */
  unit_id: string;
  /** Unit revision number. */
  version: number;
  /** Lowercase hex SHA-256 digest of the canonical UTF-8 unit text. */
  content_sha256: string;
}

/** Request body for POST /v1/documents. */
export interface UploadDocumentRequest {
  /** Plain text document content up to 49152 bytes. */
  text: string;
  /** Logical source identifier for the uploaded document. */
  source: string;
  /** Consent decision reference authorizing storage. */
  consent_ref: string;
  /** Data lineage reference. */
  lineage_ref: string;
  /** Mandatory sharing disposition: shareable or not_shareable. */
  sharing: SharingDisposition;
  /** Non-empty justification for the sharing disposition. */
  sharing_reason: string;
  /** Optional HTTPS source URL for collected documents. */
  source_url?: string;
  /** Optional RFC-3339 collection timestamp. */
  collected_at?: string;
  /** Optional collection tool identifier. */
  tool?: string;
  /** Optional collection surface classification. */
  surface?: string;
  /** Optional lowercase hex SHA-256 content hash. */
  content_hash?: string;
}

/** Receipt returned by POST /v1/documents. */
export interface UploadDocumentResponse {
  /** Assigned document identifier. */
  id: string;
  /** Owning organization identifier. */
  org: string;
  /** Storage state (stored). */
  state: string;
  /** Consent decision reference. */
  consent_ref: string;
  /** Lineage reference. */
  lineage_ref: string;
  /** Optional HTTPS source URL. */
  source_url?: string;
  /** Optional RFC-3339 collection timestamp. */
  collected_at?: string;
  /** Optional collection tool identifier. */
  tool?: string;
  /** Optional collection surface classification. */
  surface?: string;
  /** Optional lowercase hex SHA-256 content hash. */
  content_hash?: string;
}

/** Client-encrypted zero-knowledge envelope persisted without server decryption keys. */
export interface VaultEnvelope {
  /** Envelope schema identifier (eigna-envelope-v1). */
  schema: string;
  /** Cryptographic suite identifier. */
  suite: string;
  /** Hybrid key encapsulation mechanism identifier. */
  kem: string;
  /** Authenticated encryption algorithm identifier. */
  aead: string;
  /** Composite signature algorithm identifier. */
  sig: string;
  /** Canonical eigna:// vault URI bound into authenticated data. */
  uri: string;
  /** Base64-encoded additional authenticated data. */
  aad: string;
  /** Base64-encoded ephemeral X25519 public key. */
  ephemeral_x25519_pk: string;
  /** Base64-encoded ML-KEM-1024 ciphertext. */
  mlkem_ct: string;
  /** Base64-encoded AEAD nonce. */
  nonce: string;
  /** Base64-encoded opaque ciphertext bytes. */
  ciphertext: string;
  /** Base64-encoded Ed25519 signature over the envelope transcript. */
  ed25519_sig: string;
  /** Base64-encoded ML-DSA-87 signature over the envelope transcript. */
  mldsa_sig: string;
  /** Lowercase hex SHA-256 fingerprint of the sender public identity. */
  sender_fingerprint: string;
}

/** Post-quantum hybrid public identity bundle registered in the Zero-Knowledge Vault. */
export interface VaultPublicIdentity {
  /** Cryptographic suite identifier (eigna-pq-v1). */
  suite: string;
  /** Base64-encoded X25519 public key. */
  x25519_pk: string;
  /** Base64-encoded ML-KEM-1024 public encapsulation key. */
  mlkem1024_pk: string;
  /** Base64-encoded Ed25519 verification key. */
  ed25519_pk: string;
  /** Base64-encoded ML-DSA-87 verification key. */
  mldsa87_pk: string;
}

/** Full zero-knowledge vault record including its encrypted envelope. */
export interface VaultRecord {
  /** Member-scoped vault record identifier. */
  record_id: string;
  /** Logical record category. */
  kind: string;
  /** Canonical eigna://vault/... URI. */
  uri: string;
  /** Owner public identity SHA-256 fingerprint. */
  owner_fingerprint: string;
  /** Lowercase hex SHA-256 digest of the stored ciphertext. */
  ciphertext_sha256: string;
  /** Client-encrypted post-quantum envelope. */
  envelope: VaultEnvelope;
  /** RFC-3339 creation timestamp. */
  created_at: string;
  /** RFC-3339 last update timestamp. */
  updated_at: string;
}

/** Metadata summary for a stored zero-knowledge vault record. */
export interface VaultRecordSummary {
  /** Member-scoped vault record identifier. */
  record_id: string;
  /** Logical record category such as chat_note or key_backup. */
  kind: string;
  /** Canonical eigna://vault/... URI. */
  uri: string;
  /** Owner public identity SHA-256 fingerprint. */
  owner_fingerprint: string;
  /** Lowercase hex SHA-256 digest of the stored ciphertext. */
  ciphertext_sha256: string;
  /** RFC-3339 creation timestamp. */
  created_at: string;
  /** RFC-3339 last update timestamp. */
  updated_at: string;
}

export const OPENAPI_SCHEMA_NAMES = [
  "AutoLearningCycle",
  "AutoLearningCycleStatus",
  "BillingTier",
  "BucketItem",
  "CallMcpRequest",
  "CallMcpResponse",
  "CapabilityEntry",
  "CapabilityModelSummary",
  "ChatCompletionChoice",
  "ChatFunctionDefinition",
  "ChatMessage",
  "ChatTool",
  "ChatToolCall",
  "ChatToolCallFunction",
  "CollectedUnit",
  "CollectionJobRef",
  "CollectionJobStatus",
  "ComputeMachine",
  "ComputeTenancy",
  "CreateChatCompletionRequest",
  "CreateChatCompletionResponse",
  "CreateEmbeddingRequest",
  "CreateEmbeddingResponse",
  "CreateImageGenerationRequest",
  "CreateImageGenerationResponse",
  "CreateResponseRequest",
  "CreateResponseResponse",
  "CreateTranscriptionRequest",
  "CreateTranscriptionResponse",
  "CreateVideoGenerationRequest",
  "CreateVideoGenerationResponse",
  "DeleteDeviceRequest",
  "DeleteDeviceResponse",
  "DeleteDocumentRequest",
  "DeleteDocumentResponse",
  "DeleteVaultRecordRequest",
  "DeleteVaultRecordResponse",
  "DeviceKind",
  "DeviceRecord",
  "DeviceRelayEnvelope",
  "DeviceTransport",
  "EmbeddingItem",
  "EmbeddingUsage",
  "Empty",
  "EnqueueDeviceRelayRequest",
  "EnqueueDeviceRelayRequestBody",
  "EnqueueDeviceRelayResponse",
  "ErrorDetail",
  "ErrorResponse",
  "EvaluateAutoLearningRequest",
  "EvaluateAutoLearningResponse",
  "ExpertSummary",
  "FeedbackRating",
  "GeneratedImage",
  "GetAutoLearningStatusRequest",
  "GetAutoLearningStatusResponse",
  "GetCapabilitiesRequest",
  "GetCapabilitiesResponse",
  "GetCostRequest",
  "GetCostResponse",
  "GetDocumentRequest",
  "GetDocumentResponse",
  "GetPluginRequest",
  "GetPluginResponse",
  "GetUsageRequest",
  "GetUsageResponse",
  "GetVaultPublicKeyRequest",
  "GetVaultPublicKeyResponse",
  "GetVaultRecordRequest",
  "GetVaultRecordResponse",
  "GrantSelector",
  "GroundingCitation",
  "GroundingPassage",
  "HandoverMachineRequest",
  "HandoverMachineRequestBody",
  "HandoverMachineResponse",
  "HandoverState",
  "HealthCheckRequest",
  "HealthCheckResponse",
  "HeartbeatDeviceRequest",
  "HeartbeatDeviceResponse",
  "IncomingObservation",
  "IndexDocumentRequest",
  "IndexDocumentResponse",
  "IngestBucketItemRequest",
  "IngestBucketItemResponse",
  "IngestObservationRequest",
  "IngestObservationResponse",
  "ListBucketItemsRequest",
  "ListBucketItemsResponse",
  "ListDevicesRequest",
  "ListDevicesResponse",
  "ListMachinesRequest",
  "ListMachinesResponse",
  "ListModelsRequest",
  "ListModelsResponse",
  "ListObservationsRequest",
  "ListObservationsResponse",
  "ListPluginsRequest",
  "ListPluginsResponse",
  "ListVaultRecordsRequest",
  "ListVaultRecordsResponse",
  "McpJsonRpcError",
  "ModelCapabilities",
  "ModelSummary",
  "PluginPartCount",
  "PluginSummary",
  "PluginTab",
  "PluginUsageQuota",
  "PollDeviceRelayRequest",
  "PollDeviceRelayResponse",
  "PutVaultPublicKeyRequest",
  "PutVaultPublicKeyResponse",
  "PutVaultRecordRequest",
  "PutVaultRecordRequestBody",
  "PutVaultRecordResponse",
  "QueryRagRequest",
  "QueryRagResponse",
  "QuerySnapshot",
  "RegisterMachineRequest",
  "RegisterMachineResponse",
  "RerankRequest",
  "RerankResponse",
  "RerankResult",
  "ResponseContentPart",
  "ResponseFormat",
  "ResponseOutputItem",
  "ResponseUsage",
  "SealedBenchmarkReport",
  "SharingDisposition",
  "SharingLabel",
  "StoredObservation",
  "StreamOptions",
  "SubmitFeedbackRequest",
  "SubmitFeedbackResponse",
  "TokenUsage",
  "UnitVersionRef",
  "UploadDocumentRequest",
  "UploadDocumentResponse",
  "VaultEnvelope",
  "VaultPublicIdentity",
  "VaultRecord",
  "VaultRecordSummary",
] as const;

export type OpenApiSchemaName = (typeof OPENAPI_SCHEMA_NAMES)[number];
