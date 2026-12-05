/**
 * Thin handwritten core for @eigna/sdk.
 *
 * Routes REST requests to https://api.eigna.ai and realtime WebSockets to
 * wss://api.eigna.ai/v1/ws with Bearer and optional X-Eigna-PQ-Auth headers,
 * automatic Idempotency-Key generation on mutating calls, bounded exponential
 * backoff retries, and typed operations/channels generated from Eigna contracts.
 */

import {
  type AsyncApiChannel,
  EignaRealtimeChannels,
  type RealtimeChannelSubscribeOptions,
} from "./generated/asyncapi.js";
import {
  EignaOperations,
  type OpenApiOperationId,
  type OperationCallParams,
} from "./generated/operations.js";

export * from "./generated/asyncapi.js";
export * from "./generated/models.js";
export * from "./generated/operations.js";

export const DEFAULT_BASE_URL = "https://api.eigna.ai";
export const DEFAULT_WS_URL = "wss://api.eigna.ai/v1/ws";

export interface EignaClientOptions {
  baseUrl?: string;
  wsUrl?: string;
  apiKey?: string;
  bearerToken?: string;
  pqAuthHeader?: string;
  maxRetries?: number;
  retryBaseDelayMs?: number;
  fetchImpl?: typeof fetch;
  webSocketImpl?: typeof WebSocket;
}

export interface RequestOptions {
  method?: "GET" | "POST" | "PUT" | "PATCH" | "DELETE";
  query?: Record<string, string | number | boolean | undefined>;
  body?: unknown;
  headers?: Record<string, string>;
  idempotencyKey?: string;
  signal?: AbortSignal;
}

export class EignaApiError extends Error {
  readonly status: number;
  readonly code: string;
  readonly details: unknown;

  constructor(status: number, code: string, message: string, details?: unknown) {
    super(message);
    this.name = "EignaApiError";
    this.status = status;
    this.code = code;
    this.details = details;
  }
}

const MUTATING_METHODS = new Set(["POST", "PUT", "PATCH", "DELETE"]);
const RETRYABLE_STATUSES = new Set([408, 429, 500, 502, 503, 504]);

export class EignaClient {
  readonly baseUrl: string;
  readonly wsUrl: string;
  private readonly token?: string;
  private readonly pqAuthHeader?: string;
  private readonly maxRetries: number;
  private readonly retryBaseDelayMs: number;
  private readonly fetchImpl: typeof fetch;
  private readonly webSocketImpl?: typeof WebSocket;
  readonly operations: EignaOperations;

  constructor(options: EignaClientOptions = {}) {
    this.baseUrl = (options.baseUrl ?? DEFAULT_BASE_URL).replace(/\/$/, "");
    this.wsUrl = options.wsUrl ?? DEFAULT_WS_URL;
    this.token = options.bearerToken ?? options.apiKey;
    this.pqAuthHeader = options.pqAuthHeader;
    this.maxRetries = options.maxRetries ?? 3;
    this.retryBaseDelayMs = options.retryBaseDelayMs ?? 250;
    this.fetchImpl = options.fetchImpl ?? globalThis.fetch;
    this.webSocketImpl = options.webSocketImpl;
    this.operations = new EignaOperations(this);
  }

  callOperation<T = unknown>(
    operationId: OpenApiOperationId,
    params: OperationCallParams = {},
  ): Promise<T> {
    return this.operations.call<T>(operationId, params);
  }

  async request<T = unknown>(path: string, options: RequestOptions = {}): Promise<T> {
    const method = options.method ?? "GET";
    const normalizedPath = path.startsWith("/") ? path : `/${path}`;
    const queryString = buildQueryString(options.query);
    const url = `${this.baseUrl}${normalizedPath}${queryString}`;

    const headers: Record<string, string> = {
      Accept: "application/json",
      ...options.headers,
    };

    if (this.token) {
      headers.Authorization = `Bearer ${this.token}`;
    }

    if (this.pqAuthHeader) {
      headers["X-Eigna-PQ-Auth"] = this.pqAuthHeader;
    }

    let serializedBody: string | undefined;
    if (options.body !== undefined) {
      headers["Content-Type"] = "application/json";
      serializedBody = JSON.stringify(options.body);
    }

    if (MUTATING_METHODS.has(method)) {
      headers["Idempotency-Key"] = options.idempotencyKey ?? generateUuidV4();
    }

    let lastError: unknown;
    for (let attempt = 0; attempt <= this.maxRetries; attempt++) {
      try {
        const response = await this.fetchImpl(url, {
          method,
          headers,
          body: serializedBody,
          signal: options.signal,
        });

        const text = await response.text();
        const parsed = text ? safeJsonParse(text) : undefined;

        if (response.ok) {
          return parsed as T;
        }

        const errInfo = extractErrorDetails(parsed, response.status, response.statusText);
        const apiError = new EignaApiError(response.status, errInfo.code, errInfo.message, parsed);
        if (!RETRYABLE_STATUSES.has(response.status) || attempt === this.maxRetries) {
          throw apiError;
        }
        lastError = apiError;
      } catch (err) {
        if (err instanceof EignaApiError && !RETRYABLE_STATUSES.has(err.status)) {
          throw err;
        }
        if (attempt === this.maxRetries) {
          throw err;
        }
        lastError = err;
      }

      const delay = this.retryBaseDelayMs * 2 ** attempt;
      await new Promise((resolve) => setTimeout(resolve, delay));
    }

    throw lastError;
  }

  realtime(options: Omit<EignaRealtimeOptions, "url"> = {}): EignaRealtimeClient {
    return new EignaRealtimeClient({
      webSocketImpl: this.webSocketImpl,
      ...options,
      url: this.wsUrl,
    });
  }
}

export interface EignaRealtimeOptions {
  url?: string;
  heartbeatIntervalMs?: number;
  reconnectDelayMs?: number;
  maxReconnectDelayMs?: number;
  webSocketImpl?: typeof WebSocket;
}

export interface RealtimeSubscription {
  channel: AsyncApiChannel;
  lastSequence?: number;
}

export class EignaRealtimeClient {
  private readonly url: string;
  private readonly heartbeatIntervalMs: number;
  private readonly reconnectDelayMs: number;
  private readonly maxReconnectDelayMs: number;
  private readonly webSocketImpl: typeof WebSocket;
  private ws?: WebSocket;
  private heartbeatTimer?: ReturnType<typeof setInterval>;
  private reconnectTimer?: ReturnType<typeof setTimeout>;
  private reconnectAttempts = 0;
  private closed = false;
  private readonly activeSubscriptions = new Map<AsyncApiChannel, RealtimeSubscription>();
  private readonly listeners = new Set<(frame: unknown) => void>();
  private readonly openListeners = new Set<() => void>();
  private readonly closeListeners = new Set<() => void>();
  readonly channels: EignaRealtimeChannels;

  constructor(options: EignaRealtimeOptions = {}) {
    this.url = options.url ?? DEFAULT_WS_URL;
    this.heartbeatIntervalMs = options.heartbeatIntervalMs ?? 15_000;
    this.reconnectDelayMs = options.reconnectDelayMs ?? 1_500;
    this.maxReconnectDelayMs = options.maxReconnectDelayMs ?? 30_000;
    this.webSocketImpl = options.webSocketImpl ?? globalThis.WebSocket;
    this.channels = new EignaRealtimeChannels(this);
  }

  get isConnected(): boolean {
    return this.ws !== undefined && this.ws.readyState === this.webSocketImpl.OPEN;
  }

  connect(): void {
    this.closed = false;
    if (this.reconnectTimer) {
      clearTimeout(this.reconnectTimer);
      this.reconnectTimer = undefined;
    }

    const ws = new this.webSocketImpl(this.url);
    this.ws = ws;

    ws.addEventListener("open", () => {
      this.reconnectAttempts = 0;
      this.startHeartbeat();
      for (const sub of this.activeSubscriptions.values()) {
        this.sendSubscribeFrame(sub);
      }
      for (const listener of this.openListeners) {
        listener();
      }
    });

    ws.addEventListener("message", (event) => {
      const data = (event as MessageEvent).data;
      const payload = typeof data === "string" ? safeJsonParse(data) : data;
      for (const listener of this.listeners) {
        listener(payload);
      }
    });

    ws.addEventListener("close", () => {
      this.stopHeartbeat();
      for (const listener of this.closeListeners) {
        listener();
      }
      if (!this.closed) {
        const delay = Math.min(
          this.reconnectDelayMs * 2 ** this.reconnectAttempts,
          this.maxReconnectDelayMs,
        );
        this.reconnectAttempts += 1;
        this.reconnectTimer = setTimeout(() => this.connect(), delay);
      }
    });
  }

  subscribe(sub: RealtimeSubscription): () => void {
    this.activeSubscriptions.set(sub.channel, sub);
    if (this.isConnected) {
      this.sendSubscribeFrame(sub);
    }
    return () => {
      this.unsubscribe(sub.channel);
    };
  }

  unsubscribe(channel: AsyncApiChannel): void {
    this.activeSubscriptions.delete(channel);
    if (this.isConnected && this.ws) {
      this.ws.send(
        JSON.stringify({
          type: "session.subscribe",
          channels: [...this.activeSubscriptions.keys()],
        }),
      );
    }
  }

  subscribeChannel(
    channel: AsyncApiChannel,
    options: RealtimeChannelSubscribeOptions = {},
  ): () => void {
    const unsubChannel = this.subscribe({
      channel,
      lastSequence: options.lastSequence,
    });
    if (!options.onMessage) {
      return unsubChannel;
    }
    const onMessage = options.onMessage;
    const unsubListener = this.onMessage((frame) => {
      if (typeof frame === "object" && frame !== null) {
        const record = frame as Record<string, unknown>;
        if (record.channel === undefined || record.channel === channel) {
          onMessage(frame);
        }
      }
    });
    return () => {
      unsubListener();
      unsubChannel();
    };
  }

  onMessage(listener: (frame: unknown) => void): () => void {
    this.listeners.add(listener);
    return () => this.listeners.delete(listener);
  }

  onOpen(listener: () => void): () => void {
    this.openListeners.add(listener);
    return () => this.openListeners.delete(listener);
  }

  onClose(listener: () => void): () => void {
    this.closeListeners.add(listener);
    return () => this.closeListeners.delete(listener);
  }

  close(): void {
    this.closed = true;
    this.stopHeartbeat();
    if (this.reconnectTimer) {
      clearTimeout(this.reconnectTimer);
      this.reconnectTimer = undefined;
    }
    this.ws?.close();
  }

  private sendSubscribeFrame(sub: RealtimeSubscription): void {
    if (!this.ws || this.ws.readyState !== this.webSocketImpl.OPEN) return;
    const frame: Record<string, unknown> = {
      type: "session.subscribe",
      channels: [sub.channel],
    };
    if (sub.lastSequence !== undefined) {
      frame.last_sequence = sub.lastSequence;
    }
    this.ws.send(JSON.stringify(frame));
  }

  private startHeartbeat(): void {
    this.stopHeartbeat();
    this.heartbeatTimer = setInterval(() => {
      if (this.ws?.readyState === this.webSocketImpl.OPEN) {
        this.ws.send(
          JSON.stringify({
            type: "session.heartbeat",
            server_epoch: Math.floor(Date.now() / 1000),
            interval_seconds: Math.round(this.heartbeatIntervalMs / 1000),
          }),
        );
      }
    }, this.heartbeatIntervalMs);
  }

  private stopHeartbeat(): void {
    if (this.heartbeatTimer) {
      clearInterval(this.heartbeatTimer);
      this.heartbeatTimer = undefined;
    }
  }
}

function extractErrorDetails(
  parsed: unknown,
  status: number,
  statusText: string,
): { code: string; message: string } {
  if (typeof parsed === "object" && parsed !== null) {
    const obj = parsed as Record<string, unknown>;
    const nested =
      typeof obj.error === "object" && obj.error !== null
        ? (obj.error as Record<string, unknown>)
        : undefined;
    const code =
      typeof obj.code === "string"
        ? obj.code
        : typeof nested?.code === "string"
          ? nested.code
          : `http_${status}`;
    const message =
      typeof obj.message === "string"
        ? obj.message
        : typeof nested?.message === "string"
          ? nested.message
          : statusText || `Request failed with status ${status}`;
    return { code, message };
  }
  return {
    code: `http_${status}`,
    message: statusText || `Request failed with status ${status}`,
  };
}

function buildQueryString(query?: Record<string, string | number | boolean | undefined>): string {
  if (!query) return "";
  const params = new URLSearchParams();
  for (const [k, v] of Object.entries(query)) {
    if (v !== undefined) {
      params.set(k, String(v));
    }
  }
  const encoded = params.toString();
  return encoded ? `?${encoded}` : "";
}

function safeJsonParse(raw: string): unknown {
  try {
    return JSON.parse(raw);
  } catch {
    return raw;
  }
}

export function generateUuidV4(): string {
  const cryptoObj = globalThis.crypto;
  if (typeof cryptoObj?.randomUUID === "function") {
    return cryptoObj.randomUUID();
  }
  if (typeof cryptoObj?.getRandomValues === "function") {
    const bytes = new Uint8Array(16);
    cryptoObj.getRandomValues(bytes);
    bytes[6] = ((bytes[6] ?? 0) & 0x0f) | 0x40;
    bytes[8] = ((bytes[8] ?? 0) & 0x3f) | 0x80;
    const hex = Array.from(bytes, (b) => b.toString(16).padStart(2, "0")).join("");
    return `${hex.slice(0, 8)}-${hex.slice(8, 12)}-${hex.slice(12, 16)}-${hex.slice(16, 20)}-${hex.slice(20, 32)}`;
  }
  const ts = Date.now().toString(16).padStart(12, "0");
  const randHex = () =>
    Math.floor(Math.random() * 0x10000)
      .toString(16)
      .padStart(4, "0");
  return `${ts.slice(0, 8)}-${ts.slice(8, 12)}-4${randHex().slice(1)}-${(8 + Math.floor(Math.random() * 4)).toString(16)}${randHex().slice(1)}-${randHex()}${randHex()}${randHex()}`;
}
