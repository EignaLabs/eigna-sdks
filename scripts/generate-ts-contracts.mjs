#!/usr/bin/env node

/**
 * Deterministic local TypeScript generator from pinned Eigna contracts.
 *
 * Reads:
 *   - contracts/eigna-public-rest.openapi.json -> sdks/typescript/src/generated/models.ts
 *   - contracts/eigna-public-rest.openapi.json -> sdks/typescript/src/generated/operations.ts
 *   - contracts/eigna-realtime.asyncapi.json +
 *     contracts/eigna-realtime-contract.json   -> sdks/typescript/src/generated/asyncapi.ts
 */

import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = dirname(fileURLToPath(import.meta.url));
const ROOT = resolve(__dirname, "..");
const CONTRACTS_DIR = join(ROOT, "contracts");
const TS_GEN_DIR = join(ROOT, "sdks/typescript/src/generated");

const HTTP_METHODS = ["get", "post", "put", "patch", "delete"];
const IDENT_RE = /^[A-Za-z_$][A-Za-z0-9_$]*$/;

function channelToCamel(channel) {
  const parts = channel.split(/[^a-zA-Z0-9]+/).filter(Boolean);
  return parts
    .map((part, idx) =>
      idx === 0 ? part.toLowerCase() : part.charAt(0).toUpperCase() + part.slice(1).toLowerCase(),
    )
    .join("");
}

function formatPropertyKey(name) {
  return IDENT_RE.test(name) ? name : JSON.stringify(name);
}

function sanitizeDoc(text) {
  if (!text || typeof text !== "string") return null;
  return text.replace(/\*\//g, "* /").replace(/\s+/g, " ").trim();
}

function schemaToTsType(schema, knownNames) {
  if (!schema || typeof schema !== "object") {
    return "unknown";
  }

  if (typeof schema.$ref === "string") {
    const refName = schema.$ref.split("/").pop();
    return refName && knownNames.has(refName) ? refName : "unknown";
  }

  if (Array.isArray(schema.anyOf)) {
    const parts = [...new Set(schema.anyOf.map((s) => schemaToTsType(s, knownNames)))];
    return parts.length > 0 ? parts.join(" | ") : "unknown";
  }

  if (Array.isArray(schema.oneOf)) {
    const parts = [...new Set(schema.oneOf.map((s) => schemaToTsType(s, knownNames)))];
    return parts.length > 0 ? parts.join(" | ") : "unknown";
  }

  if (Array.isArray(schema.allOf)) {
    const parts = [...new Set(schema.allOf.map((s) => schemaToTsType(s, knownNames)))];
    return parts.length > 0 ? parts.join(" & ") : "unknown";
  }

  if (Array.isArray(schema.enum) && schema.enum.length > 0) {
    return schema.enum.map((v) => JSON.stringify(v)).join(" | ");
  }

  if (Array.isArray(schema.type)) {
    const parts = schema.type.map((t) =>
      t === "null" ? "null" : schemaToTsType({ ...schema, type: t }, knownNames),
    );
    return [...new Set(parts)].join(" | ");
  }

  switch (schema.type) {
    case "string":
      return "string";
    case "integer":
    case "number":
      return "number";
    case "boolean":
      return "boolean";
    case "null":
      return "null";
    case "array": {
      const itemType = schemaToTsType(schema.items, knownNames);
      const wrapped = itemType.includes(" | ") || itemType.includes(" & ") ? `(${itemType})` : itemType;
      return `${wrapped}[]`;
    }
    case "object": {
      if (schema.additionalProperties && typeof schema.additionalProperties === "object") {
        return `Record<string, ${schemaToTsType(schema.additionalProperties, knownNames)}>`;
      }
      if (schema.properties && typeof schema.properties === "object") {
        const reqSet = new Set(schema.required ?? []);
        const entries = Object.entries(schema.properties).map(([k, v]) => {
          const opt = reqSet.has(k) ? "" : "?";
          return `${formatPropertyKey(k)}${opt}: ${schemaToTsType(v, knownNames)}`;
        });
        return `{ ${entries.join("; ")} }`;
      }
      return "Record<string, unknown>";
    }
    default:
      return "unknown";
  }
}

function generateModels(spec) {
  const schemas = spec.components?.schemas ?? {};
  const names = Object.keys(schemas).sort();
  const knownNames = new Set(names);

  const lines = [
    "// Auto-generated from contracts/eigna-public-rest.openapi.json.",
    "// Do not edit by hand. Regenerate with `node scripts/generate-ts-contracts.mjs`.",
    "",
  ];

  for (const name of names) {
    const schema = schemas[name];
    const doc = sanitizeDoc(schema?.description);
    if (doc) {
      lines.push(`/** ${doc} */`);
    }

    if (Array.isArray(schema?.enum) && schema.enum.length > 0) {
      const values = schema.enum.map((v) => JSON.stringify(v));
      lines.push(`export const ${name}Values = [${values.join(", ")}] as const;`);
      lines.push(`export type ${name} = (typeof ${name}Values)[number];`);
      lines.push("");
      continue;
    }

    if (schema?.type === "object" || schema?.properties) {
      const props = schema.properties ?? {};
      const required = new Set(schema.required ?? []);
      const propNames = Object.keys(props);
      if (propNames.length === 0) {
        lines.push(`export type ${name} = Record<string, never>;`);
        lines.push("");
        continue;
      }

      lines.push(`export interface ${name} {`);
      for (const propName of propNames) {
        const propSchema = props[propName];
        const propDoc = sanitizeDoc(propSchema?.description);
        if (propDoc) {
          lines.push(`  /** ${propDoc} */`);
        }
        const opt = required.has(propName) ? "" : "?";
        const tsType = schemaToTsType(propSchema, knownNames);
        lines.push(`  ${formatPropertyKey(propName)}${opt}: ${tsType};`);
      }
      lines.push("}");
      lines.push("");
      continue;
    }

    lines.push(`export type ${name} = ${schemaToTsType(schema, knownNames)};`);
    lines.push("");
  }

  lines.push("export const OPENAPI_SCHEMA_NAMES = [");
  for (const name of names) {
    lines.push(`  ${JSON.stringify(name)},`);
  }
  lines.push("] as const;");
  lines.push("");
  lines.push("export type OpenApiSchemaName = (typeof OPENAPI_SCHEMA_NAMES)[number];");
  lines.push("");

  mkdirSync(TS_GEN_DIR, { recursive: true });
  writeFileSync(join(TS_GEN_DIR, "models.ts"), lines.join("\n"), "utf8");
  return { count: names.length, knownNames };
}

function extractResponseSchemaName(op, knownNames) {
  const responses = op.responses ?? {};
  for (const status of ["200", "201", "202"]) {
    const ref = responses[status]?.content?.["application/json"]?.schema?.$ref;
    if (typeof ref === "string") {
      const name = ref.split("/").pop();
      if (name && knownNames.has(name)) {
        return name;
      }
    }
  }
  return null;
}

function generateOperations(spec, knownNames) {
  const ops = [];

  for (const [pathTemplate, pathItem] of Object.entries(spec.paths ?? {})) {
    if (!pathItem || typeof pathItem !== "object") continue;
    for (const method of HTTP_METHODS) {
      const op = pathItem[method];
      if (!op || typeof op !== "object" || !op.operationId) continue;
      const pathParams = [...pathTemplate.matchAll(/\{([^}]+)\}/g)].map((m) => m[1]);
      ops.push({
        operationId: op.operationId,
        method: method.toUpperCase(),
        path: pathTemplate,
        pathParams,
        hasBody: Boolean(op.requestBody),
        responseSchema: extractResponseSchemaName(op, knownNames),
      });
    }
  }

  const importedModels = [
    ...new Set(ops.map((o) => o.responseSchema).filter(Boolean)),
  ].sort();

  const lines = [
    "// Auto-generated from contracts/eigna-public-rest.openapi.json.",
    "// Do not edit by hand. Regenerate with `node scripts/generate-ts-contracts.mjs`.",
    "",
    'import type { RequestOptions } from "../index.js";',
  ];

  if (importedModels.length > 0) {
    lines.push("import type {");
    for (const modelName of importedModels) {
      lines.push(`  ${modelName},`);
    }
    lines.push('} from "./models.js";');
  }

  lines.push(
    "",
    "export interface OpenApiOperationSpec {",
    '  readonly method: "GET" | "POST" | "PUT" | "PATCH" | "DELETE";',
    "  readonly path: string;",
    "  readonly pathParams: readonly string[];",
    "  readonly hasBody: boolean;",
    "  readonly operationId: string;",
    "}",
    "",
    "export interface OperationCallParams {",
    "  path?: Record<string, string | number>;",
    "  query?: Record<string, string | number | boolean | undefined>;",
    "  body?: unknown;",
    "  headers?: Record<string, string>;",
    "  idempotencyKey?: string;",
    "  signal?: AbortSignal;",
    "}",
    "",
    "export interface OperationInvoker {",
    "  request<T = unknown>(path: string, options?: RequestOptions): Promise<T>;",
    "}",
    "",
    "export const OPENAPI_OPERATIONS = {",
  );

  for (const op of ops) {
    const paramsLiteral = op.pathParams.map((p) => JSON.stringify(p)).join(", ");
    lines.push(
      `  ${op.operationId}: { operationId: ${JSON.stringify(op.operationId)}, method: ${JSON.stringify(op.method)}, path: ${JSON.stringify(op.path)}, pathParams: [${paramsLiteral}], hasBody: ${op.hasBody} },`,
    );
  }

  lines.push(
    "} as const satisfies Record<string, OpenApiOperationSpec>;",
    "",
    "export type OpenApiOperationId = keyof typeof OPENAPI_OPERATIONS;",
    "",
    "export function resolveOperationPath(",
    "  template: string,",
    "  pathParams?: Record<string, string | number>,",
    "): string {",
    "  return template.replace(/\\{([^}]+)\\}/g, (_match, key: string) => {",
    "    const val = pathParams?.[key];",
    "    if (val === undefined || val === null) {",
    '      throw new Error("Missing required path parameter: " + key);',
    "    }",
    "    const raw = String(val);",
    '    if (raw.length === 0 || raw === "." || raw === "..") {',
    '      throw new Error("Invalid path parameter: " + key);',
    "    }",
    "    return encodeURIComponent(raw);",
    "  });",
    "}",
    "",
    "export class EignaOperations {",
    "  private readonly invoker: OperationInvoker;",
    "",
    "  constructor(invoker: OperationInvoker) {",
    "    this.invoker = invoker;",
    "  }",
    "",
    "  call<T = unknown>(",
    "    operationId: OpenApiOperationId,",
    "    params: OperationCallParams = {},",
    "  ): Promise<T> {",
    "    const spec = OPENAPI_OPERATIONS[operationId];",
    "    const resolvedPath = resolveOperationPath(spec.path, params.path);",
    "    return this.invoker.request<T>(resolvedPath, {",
    "      method: spec.method,",
    "      query: params.query,",
    "      body: params.body,",
    "      headers: params.headers,",
    "      idempotencyKey: params.idempotencyKey,",
    "      signal: params.signal,",
    "    });",
    "  }",
    "",
  );

  for (const op of ops) {
    const defaultType = op.responseSchema ?? "unknown";
    lines.push(
      `  ${op.operationId}<T = ${defaultType}>(params: OperationCallParams = {}): Promise<T> {`,
      `    return this.call<T>(${JSON.stringify(op.operationId)}, params);`,
      "  }",
      "",
    );
  }

  lines.push("}", "");
  lines.push("export { EignaOperations as EignaOperationsClient };", "");

  mkdirSync(TS_GEN_DIR, { recursive: true });
  writeFileSync(join(TS_GEN_DIR, "operations.ts"), lines.join("\n"), "utf8");
  return ops.length;
}

function generateAsyncApi() {
  const spec = JSON.parse(readFileSync(join(CONTRACTS_DIR, "eigna-realtime.asyncapi.json"), "utf8"));
  const contract = JSON.parse(
    readFileSync(join(CONTRACTS_DIR, "eigna-realtime-contract.json"), "utf8"),
  );
  const byChannel = new Map((contract.channels ?? []).map((entry) => [entry.channel, entry]));

  const channels = Object.entries(spec.channels ?? {})
    .sort(([a], [b]) => a.localeCompare(b))
    .map(([name, def]) => {
      const info = byChannel.get(name);
      return {
        name,
        address: def.address ?? "/v1/ws",
        direction: info?.direction ?? "subscribe",
        eventType: info?.event_type ?? name,
        protoMessage: info?.proto_message ?? "",
        methodName: channelToCamel(name),
        messages: Object.keys(def.messages ?? {}),
      };
    });

  const lines = [
    "// Auto-generated from contracts/eigna-realtime.asyncapi.json.",
    "// Do not edit by hand. Regenerate with `node scripts/generate-ts-contracts.mjs`.",
    "",
    "export const ASYNCAPI_CHANNELS = [",
    ...channels.map((ch) => `  ${JSON.stringify(ch.name)},`),
    "] as const;",
    "",
    "export type AsyncApiChannel = (typeof ASYNCAPI_CHANNELS)[number];",
    "",
    "export interface AsyncApiChannelSpec {",
    "  readonly address: string;",
    '  readonly direction: "publish" | "subscribe";',
    "  readonly eventType: string;",
    "  readonly protoMessage: string;",
    "  readonly messages: readonly string[];",
    "}",
    "",
    "export const ASYNCAPI_CHANNEL_SPECS: Record<AsyncApiChannel, AsyncApiChannelSpec> = {",
    ...channels.map(
      (ch) =>
        `  ${JSON.stringify(ch.name)}: { address: ${JSON.stringify(ch.address)}, direction: ${JSON.stringify(ch.direction)}, eventType: ${JSON.stringify(ch.eventType)}, protoMessage: ${JSON.stringify(ch.protoMessage)}, messages: [${ch.messages.map((m) => JSON.stringify(m)).join(", ")}] },`,
    ),
    "};",
    "",
    "export interface RealtimeChannelSubscribeOptions {",
    "  lastSequence?: number;",
    "  onMessage?: (frame: unknown) => void;",
    "}",
    "",
    "export interface ChannelSubscriber {",
    "  subscribeChannel(",
    "    channel: AsyncApiChannel,",
    "    options?: RealtimeChannelSubscribeOptions,",
    "  ): () => void;",
    "}",
    "",
    "export class EignaRealtimeChannels {",
    "  private readonly subscriber: ChannelSubscriber;",
    "",
    "  constructor(subscriber: ChannelSubscriber) {",
    "    this.subscriber = subscriber;",
    "  }",
    "",
  ];

  for (const ch of channels) {
    lines.push(
      `  ${ch.methodName}(options: RealtimeChannelSubscribeOptions = {}): () => void {`,
      `    return this.subscriber.subscribeChannel(${JSON.stringify(ch.name)}, options);`,
      "  }",
      "",
    );
  }

  lines.push("}", "");

  mkdirSync(TS_GEN_DIR, { recursive: true });
  writeFileSync(join(TS_GEN_DIR, "asyncapi.ts"), lines.join("\n"), "utf8");
  return channels.length;
}

const openapiSpec = JSON.parse(
  readFileSync(join(CONTRACTS_DIR, "eigna-public-rest.openapi.json"), "utf8"),
);
const { count: modelCount, knownNames } = generateModels(openapiSpec);
const opCount = generateOperations(openapiSpec, knownNames);
const chCount = generateAsyncApi();
console.log(
  `[ts-codegen] Generated ${modelCount} OpenAPI models, ${opCount} OpenAPI operations, and ${chCount} AsyncAPI channels.`,
);
