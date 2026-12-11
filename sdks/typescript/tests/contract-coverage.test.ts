import assert from "node:assert/strict";
import { existsSync, readFileSync } from "node:fs";
import { dirname, resolve } from "node:path";
import { describe, test } from "node:test";
import {
  ASYNCAPI_CHANNELS,
  type AsyncApiChannel,
  EignaClient,
  OPENAPI_OPERATIONS,
  OPENAPI_SCHEMA_NAMES,
  type OpenApiOperationId,
  type OperationCallParams,
} from "../src/index.js";

function findContractsDir(): string {
  let current = process.cwd();
  for (let i = 0; i < 6; i++) {
    const candidate = resolve(current, "contracts");
    if (existsSync(resolve(candidate, "eigna-public-rest.openapi.json"))) {
      return candidate;
    }
    const parent = dirname(current);
    if (parent === current) break;
    current = parent;
  }
  throw new Error(`Could not locate contracts/ directory from ${process.cwd()}`);
}

const CONTRACTS_DIR = findContractsDir();
const OPENAPI_SPEC = JSON.parse(
  readFileSync(resolve(CONTRACTS_DIR, "eigna-public-rest.openapi.json"), "utf8"),
) as {
  paths: Record<string, Record<string, { operationId?: string; requestBody?: unknown }>>;
  components: { schemas: Record<string, unknown> };
};
const ASYNCAPI_SPEC = JSON.parse(
  readFileSync(resolve(CONTRACTS_DIR, "eigna-realtime.asyncapi.json"), "utf8"),
) as {
  channels: Record<string, { address?: string; messages?: Record<string, unknown> }>;
};

const HTTP_METHODS = ["get", "post", "put", "patch", "delete"] as const;
const MUTATING_METHODS = new Set(["POST", "PUT", "PATCH", "DELETE"]);

function channelToCamel(channel: string): string {
  const parts = channel.split(/[^a-zA-Z0-9]+/).filter(Boolean);
  return parts
    .map((part, idx) =>
      idx === 0 ? part.toLowerCase() : part.charAt(0).toUpperCase() + part.slice(1).toLowerCase(),
    )
    .join("");
}

describe("100% OpenAPI and AsyncAPI contract coverage (TypeScript SDK)", () => {
  test("covers all 256 schemas and mock-invokes all 83 REST operations", async () => {
    const specSchemas = Object.keys(OPENAPI_SPEC.components.schemas).sort();
    assert.equal(specSchemas.length, 256);
    assert.deepEqual([...OPENAPI_SCHEMA_NAMES], specSchemas);

    const specOps: Array<{
      operationId: string;
      method: string;
      path: string;
      hasBody: boolean;
    }> = [];

    for (const [pathTemplate, pathItem] of Object.entries(OPENAPI_SPEC.paths)) {
      for (const method of HTTP_METHODS) {
        const op = pathItem[method];
        if (op?.operationId) {
          specOps.push({
            operationId: op.operationId,
            method: method.toUpperCase(),
            path: pathTemplate,
            hasBody: Boolean(op.requestBody),
          });
        }
      }
    }

    assert.equal(specOps.length, 83);

    const sdkOpIds = new Set(Object.keys(OPENAPI_OPERATIONS));
    for (const requiredOp of [
      "generateBotAvatar",
      "listBotVoices",
      "cloneBotVoice",
      "synthesizeBotSpeech",
      "runBotDuplexVoice",
      "listCloudVms",
      "createCloudVm",
      "wakeCloudVm",
      "pauseCloudVm",
      "execCloudVm",
      "getCloudVmScreen",
      "sendCloudVmInput",
      "runCloudVmTerminal",
      "listCloudVmFiles",
      "clearCloudVmFiles",
      "syncCloudVmVault",
      "rebuildCloudVm",
      "deleteCloudVm",
      "listCloudVmChannels",
      "pairCloudVmChannel",
      "actOnCloudVmChannel",
      "getBrandTheme",
      "putBrandTheme",
      "getCloudBillingCatalog",
      "getCloudBillingStatus",
      "createCloudCheckout",
      "getCloudCheckoutStatus",
      "createCloudBillingPortalSession",
      "listPluginOauthProviders",
      "startPluginOauth",
      "handlePluginOauthCallback",
      "exchangePluginOauthHandoff",
      "exchangePluginOauthProviderHandoff",
      "refreshPluginOauthToken",
      "listBotRoutines",
      "upsertBotRoutine",
      "deleteBotRoutine",
      "runBotRoutine",
      "listBotRoutineRuns",
      "listOnboardingBaseModels",
      "startOnboardingModelCreation",
    ]) {
      assert.equal(sdkOpIds.has(requiredOp), true, `missing operation ${requiredOp}`);
    }
    const missingFromIndex = specOps.filter((op) => !sdkOpIds.has(op.operationId));
    assert.deepEqual(missingFromIndex, []);

    const recorded: Array<{
      method: string;
      url: string;
      headers: Record<string, string>;
      body?: string;
    }> = [];

    const mockFetch = (async (input: string | URL | Request, init?: RequestInit) => {
      const url =
        typeof input === "string" ? input : input instanceof URL ? input.toString() : input.url;
      const method = (init?.method ?? "GET").toUpperCase();
      const headers = (init?.headers ?? {}) as Record<string, string>;
      const body = typeof init?.body === "string" ? init.body : undefined;
      recorded.push({ method, url, headers, body });
      return new Response(JSON.stringify({ ok: true, method, path: new URL(url).pathname }), {
        status: 200,
        headers: { "Content-Type": "application/json" },
      });
    }) as typeof fetch;

    const client = new EignaClient({
      bearerToken: "ts_contract_token",
      pqAuthHeader: "eigna-pq-pop-v1 proof=ts",
      fetchImpl: mockFetch,
    });

    const opsClient = client.operations as unknown as Record<
      string,
      (params?: OperationCallParams) => Promise<{ ok: boolean; method: string; path: string }>
    >;

    for (const op of specOps) {
      assert.equal(typeof opsClient[op.operationId], "function");

      const pathParams: Record<string, string> = {};
      const expectedPath = op.path.replace(/\{([^}]+)\}/g, (_m, key: string) => {
        const value = `test_${key}`;
        pathParams[key] = value;
        return encodeURIComponent(value);
      });

      const callParams: OperationCallParams = {
        path: pathParams,
        query: { contractTest: "1" },
        ...(op.hasBody ? { body: { sample: op.operationId } } : {}),
      };

      const prevLen = recorded.length;
      const response = await opsClient[op.operationId](callParams);
      assert.equal(recorded.length, prevLen + 1);

      const req = recorded[recorded.length - 1];
      assert.equal(req.method, op.method);
      assert.equal(new URL(req.url).pathname, expectedPath);
      assert.equal(new URL(req.url).searchParams.get("contractTest"), "1");
      assert.equal(req.headers.Authorization, "Bearer ts_contract_token");
      assert.equal(req.headers["X-Eigna-PQ-Auth"], "eigna-pq-pop-v1 proof=ts");

      if (MUTATING_METHODS.has(op.method)) {
        assert.ok(req.headers["Idempotency-Key"]);
      }
      if (op.hasBody) {
        assert.equal(req.body, JSON.stringify({ sample: op.operationId }));
      }

      assert.equal(response.ok, true);
      assert.equal(response.method, op.method);
      assert.equal(response.path, expectedPath);
    }

    const directRes = await client.callOperation<{ ok: boolean }>(
      specOps[0].operationId as OpenApiOperationId,
    );
    assert.equal(directRes.ok, true);
    assert.equal(recorded.length, specOps.length + 1);
  });

  test("covers and mock-subscribes all 15 AsyncAPI WebSocket channels", () => {
    const specChannels = Object.keys(ASYNCAPI_SPEC.channels).sort();
    assert.equal(specChannels.length, 15);
    assert.deepEqual([...ASYNCAPI_CHANNELS], specChannels);

    const sentFrames: Array<Record<string, unknown>> = [];
    const listeners: Record<string, Array<(ev: unknown) => void>> = {};

    class MockContractWebSocket {
      static readonly OPEN = 1;
      readyState = MockContractWebSocket.OPEN;
      constructor(readonly url: string) {}
      addEventListener(type: string, cb: (ev: unknown) => void) {
        listeners[type] ??= [];
        listeners[type].push(cb);
      }
      send(raw: string) {
        sentFrames.push(JSON.parse(raw) as Record<string, unknown>);
      }
      close() {
        this.readyState = 3;
      }
    }

    const client = new EignaClient({
      webSocketImpl: MockContractWebSocket as unknown as typeof WebSocket,
    });
    const rt = client.realtime({ heartbeatIntervalMs: 60_000 });
    rt.connect();

    const channelsApi = rt.channels as unknown as Record<
      string,
      (opts?: { lastSequence?: number; onMessage?: (frame: unknown) => void }) => () => void
    >;

    const receivedByChannel = new Map<string, unknown[]>();
    const unsubs: Array<() => void> = [];

    for (const channel of specChannels) {
      const methodName = channelToCamel(channel);
      assert.equal(typeof channelsApi[methodName], "function");

      const unsub = channelsApi[methodName]({
        lastSequence: 5,
        onMessage: (frame) => {
          const list = receivedByChannel.get(channel) ?? [];
          list.push(frame);
          receivedByChannel.set(channel, list);
        },
      });
      unsubs.push(unsub);
    }

    for (const cb of listeners.open ?? []) {
      cb({});
    }

    const subscribedChannels = new Set(
      sentFrames
        .filter((f) => f.type === "session.subscribe" && Array.isArray(f.channels))
        .flatMap((f) => f.channels as string[]),
    );

    for (const channel of specChannels) {
      assert.equal(subscribedChannels.has(channel), true);
      const mockServerMsg = JSON.stringify({
        channel,
        sequence: 6,
        payload: { ok: true, channel },
      });
      for (const cb of listeners.message ?? []) {
        cb({ data: mockServerMsg });
      }
      assert.equal(receivedByChannel.get(channel)?.length, 1);
    }

    const directUnsub = rt.subscribeChannel(specChannels[0] as AsyncApiChannel, {
      lastSequence: 12,
    });
    directUnsub();

    for (const unsub of unsubs) {
      unsub();
    }
    rt.close();
  });
});

test("recorded learning status", () => {
  const status: import("../src/index.js").GetAutoLearningStatusResponse = JSON.parse(
    readFileSync(resolve(findContractsDir(), "../sdks/fixtures/auto_learning_status.json"), "utf8"),
  );
  assert.equal(status.private_only_count, 5);
  assert.equal(status.current_version, "v1");
});
