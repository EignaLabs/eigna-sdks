import assert from "node:assert/strict";
import { describe, test } from "node:test";
import {
  DEFAULT_BASE_URL,
  DEFAULT_WS_URL,
  EignaApiError,
  EignaClient,
  EignaRealtimeClient,
  generateUuidV4,
  resolveOperationPath,
} from "../src/index.js";

function mockJsonResponse(body: unknown, status = 200): Response {
  return new Response(JSON.stringify(body), {
    status,
    headers: { "Content-Type": "application/json" },
  });
}

class FakeWebSocket {
  static readonly CONNECTING = 0;
  static readonly OPEN = 1;
  static readonly CLOSING = 2;
  static readonly CLOSED = 3;
  static instances: FakeWebSocket[] = [];

  readonly url: string;
  readyState = FakeWebSocket.CONNECTING;
  sent: string[] = [];
  private listeners = new Map<string, Set<(event: unknown) => void>>();

  constructor(url: string) {
    this.url = url;
    FakeWebSocket.instances.push(this);
  }

  addEventListener(type: string, listener: (event: unknown) => void): void {
    let set = this.listeners.get(type);
    if (!set) {
      set = new Set();
      this.listeners.set(type, set);
    }
    set.add(listener);
  }

  send(data: string): void {
    this.sent.push(data);
  }

  close(): void {
    this.readyState = FakeWebSocket.CLOSED;
    this.emit("close", {});
  }

  triggerOpen(): void {
    this.readyState = FakeWebSocket.OPEN;
    this.emit("open", {});
  }

  triggerMessage(data: unknown): void {
    this.emit("message", { data: typeof data === "string" ? data : JSON.stringify(data) });
  }

  private emit(type: string, event: unknown): void {
    for (const listener of this.listeners.get(type) ?? []) {
      listener(event);
    }
  }
}

describe("EignaClient core behavior", () => {
  test("defaults to api.eigna.ai REST and WebSocket endpoints", () => {
    const client = new EignaClient();
    assert.equal(client.baseUrl, DEFAULT_BASE_URL);
    assert.equal(client.baseUrl, "https://api.eigna.ai");
    assert.equal(client.wsUrl, DEFAULT_WS_URL);
    assert.equal(client.wsUrl, "wss://api.eigna.ai/v1/ws");
  });

  test("injects Bearer, X-Eigna-PQ-Auth, and stable Idempotency-Key across 429 retries", async () => {
    const calls: Array<{ url: string; headers: Record<string, string>; method: string }> = [];
    let attempt = 0;

    const fakeFetch: typeof fetch = (async (input, init) => {
      attempt += 1;
      const headers = (init?.headers ?? {}) as Record<string, string>;
      calls.push({ url: String(input), headers: { ...headers }, method: init?.method ?? "GET" });
      if (attempt === 1) {
        return mockJsonResponse({ code: "rate_limited", message: "slow down" }, 429);
      }
      return mockJsonResponse({ id: "chatcmpl_ts_1", object: "chat.completion" }, 200);
    }) as typeof fetch;

    const client = new EignaClient({
      apiKey: "eigna_ts_secret",
      pqAuthHeader: "eigna-pq-pop-v1 proof=abc",
      retryBaseDelayMs: 1,
      maxRetries: 2,
      fetchImpl: fakeFetch,
    });

    const res = await client.operations.createChatCompletion({
      body: {
        model: "eigna://org/org-acme/model/acme-coding",
        messages: [{ role: "user", content: "Hello" }],
      },
    });

    assert.equal(res.id, "chatcmpl_ts_1");
    assert.equal(calls.length, 2);
    assert.equal(calls[0].headers.Authorization, "Bearer eigna_ts_secret");
    assert.equal(calls[0].headers["X-Eigna-PQ-Auth"], "eigna-pq-pop-v1 proof=abc");
    assert.ok(calls[0].headers["Idempotency-Key"]);
    assert.equal(calls[0].headers["Idempotency-Key"], calls[1].headers["Idempotency-Key"]);
  });

  test("does not retry non-retryable 400 errors and throws EignaApiError", async () => {
    let attempts = 0;
    const fakeFetch: typeof fetch = (async () => {
      attempts += 1;
      return mockJsonResponse({ error: { code: "invalid_model", message: "Unknown model" } }, 400);
    }) as typeof fetch;

    const client = new EignaClient({
      retryBaseDelayMs: 1,
      maxRetries: 3,
      fetchImpl: fakeFetch,
    });

    await assert.rejects(
      () => client.operations.createChatCompletion({ body: {} }),
      (err: unknown) => {
        assert.ok(err instanceof EignaApiError);
        assert.equal(err.status, 400);
        assert.equal(err.code, "invalid_model");
        assert.equal(err.message, "Unknown model");
        return true;
      },
    );
    assert.equal(attempts, 1);
  });

  test("rejects dot segments and encodes path parameters", () => {
    assert.throws(() => resolveOperationPath("/v1/devices/{device_id}", { device_id: ".." }));
    assert.throws(() => resolveOperationPath("/v1/devices/{device_id}", { device_id: "." }));
    assert.throws(() => resolveOperationPath("/v1/devices/{device_id}", {}));
    assert.equal(
      resolveOperationPath("/v1/devices/{device_id}/relay", { device_id: "dev/1?x=2" }),
      "/v1/devices/dev%2F1%3Fx%3D2/relay",
    );
  });

  test("generateUuidV4 returns RFC 4122 v4 UUIDs", () => {
    const uuidV4Pattern = /^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/;
    assert.match(generateUuidV4(), uuidV4Pattern);
  });

  test("createCloudVm serializes optional parent_bot_id for Sub-Bots and stays backward-compatible without it", async () => {
    const sentBodies: Array<Record<string, unknown>> = [];
    const fakeFetch: typeof fetch = (async (_input, init) => {
      const parsed = JSON.parse(String(init?.body ?? "{}")) as Record<string, unknown>;
      sentBodies.push(parsed);
      const ownerBotId =
        typeof parsed.parent_bot_id === "string" && parsed.parent_bot_id.length > 0
          ? parsed.parent_bot_id
          : String(parsed.bot_id);
      return mockJsonResponse(
        {
          vm_id: "vm-shared-1",
          bot_id: ownerBotId,
          region: "ch",
          runtime: "isolated_microvm",
          power_state: "awake",
          idle_auto_pause_secs: 300,
          last_activity_at: "2026-12-09T20:00:00Z",
          created_at: "2026-12-09T20:00:00Z",
          updated_at: "2026-12-09T20:00:00Z",
        },
        200,
      );
    }) as typeof fetch;

    const client = new EignaClient({ apiKey: "eigna_ts_secret", fetchImpl: fakeFetch });

    const topLevel = await client.operations.createCloudVm({
      body: { bot_id: "cw-general", bot_name: "General" },
    });
    assert.equal(topLevel.bot_id, "cw-general");
    assert.equal(sentBodies[0].parent_bot_id, undefined);

    const subBot = await client.operations.createCloudVm({
      body: {
        bot_id: "subbot-audit-1",
        parent_bot_id: "cw-general",
        bot_name: "Audit Sub-Bot",
      },
    });
    assert.equal(subBot.bot_id, "cw-general");
    assert.equal(sentBodies[1].bot_id, "subbot-audit-1");
    assert.equal(sentBodies[1].parent_bot_id, "cw-general");
  });

  test("listModels preserves optional ModelHardwareTelemetry on ModelSummary", async () => {
    const mockFetch: typeof fetch = async () =>
      new Response(
        JSON.stringify({
          object: "list",
          data: [
            {
              id: "eigna-edel-mm-ncm-v1",
              object: "model",
              created: 0,
              owned_by: "eigna-recursive",
              readiness: "ready",
              hardware: {
                gpu_name: "NVIDIA GB10 (DGX Spark)",
                machine_id: "eigna-node-spark-01",
                vram_used_gb: 15.3,
                vram_total_gb: 128.0,
                precision: "BF16",
                bits_per_weight: 16.0,
                quantization: "bf16",
              },
              base_models: ["Gemma-4-E4B", "TimesFM-2.5"],
            },
          ],
        }),
        { status: 200, headers: { "content-type": "application/json" } },
      );

    const client = new EignaClient({
      baseUrl: "https://api.eigna.ai",
      apiKey: "eigna_test_key",
      fetchImpl: mockFetch,
    });

    const resp = await client.operations.listModels();
    assert.equal(resp.data?.[0]?.hardware?.gpu_name, "NVIDIA GB10 (DGX Spark)");
    assert.equal(resp.data?.[0]?.hardware?.machine_id, "eigna-node-spark-01");
    assert.equal(resp.data?.[0]?.hardware?.vram_used_gb, 15.3);
    assert.equal(resp.data?.[0]?.hardware?.vram_total_gb, 128.0);
    assert.equal(resp.data?.[0]?.hardware?.precision, "BF16");
    assert.equal(resp.data?.[0]?.hardware?.bits_per_weight, 16.0);
    assert.equal(resp.data?.[0]?.hardware?.quantization, "bf16");
    assert.deepEqual(resp.data?.[0]?.base_models, ["Gemma-4-E4B", "TimesFM-2.5"]);
  });
});

describe("EignaRealtimeClient", () => {
  test("connects, subscribes, receives frames, and auto-reconnects with resubscribe", async () => {
    FakeWebSocket.instances = [];
    const rt = new EignaRealtimeClient({
      url: "wss://api.eigna.ai/v1/ws",
      heartbeatIntervalMs: 60_000,
      reconnectDelayMs: 5,
      maxReconnectDelayMs: 20,
      webSocketImpl: FakeWebSocket as unknown as typeof WebSocket,
    });

    const received: unknown[] = [];
    rt.channels.organizationEventsToken({
      lastSequence: 10,
      onMessage: (frame) => received.push(frame),
    });

    rt.connect();
    assert.equal(FakeWebSocket.instances.length, 1);
    const firstWs = FakeWebSocket.instances[0];
    assert.equal(firstWs.url, "wss://api.eigna.ai/v1/ws");

    firstWs.triggerOpen();
    assert.equal(firstWs.sent.length, 1);
    const subFrame = JSON.parse(firstWs.sent[0]) as {
      type: string;
      channels: string[];
      last_sequence?: number;
    };
    assert.equal(subFrame.type, "session.subscribe");
    assert.deepEqual(subFrame.channels, ["organization.events.token"]);
    assert.equal(subFrame.last_sequence, 10);

    firstWs.triggerMessage({
      channel: "organization.events.token",
      sequence: 11,
      token: { delta: "Hi" },
    });
    assert.equal(received.length, 1);

    // Simulate drop -> auto reconnect -> automatic resubscribe
    firstWs.close();
    await new Promise((resolve) => setTimeout(resolve, 25));
    assert.equal(FakeWebSocket.instances.length, 2);
    const secondWs = FakeWebSocket.instances[1];
    secondWs.triggerOpen();
    assert.equal(secondWs.sent.length, 1);
    const resubFrame = JSON.parse(secondWs.sent[0]) as { type: string; channels: string[] };
    assert.equal(resubFrame.type, "session.subscribe");
    assert.deepEqual(resubFrame.channels, ["organization.events.token"]);

    rt.close();
  });
});
