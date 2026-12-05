#!/usr/bin/env node

/**
 * Orchestrates contract integrity verification and 100% local multi-language
 * SDK code generation for EignaLabs/eigna-sdks.
 *
 * Local generators (zero external SaaS / zero remote plugins):
 *   - Protobuf lint:    buf lint (local contracts/proto)
 *   - TypeScript SDK:   scripts/generate-ts-contracts.mjs
 *   - Python SDK:       scripts/generate-python-contracts.py
 *   - Rust SDK:         buffa-build + protoc-bin-vendored in sdks/rust/build.rs
 *
 * Usage:
 *   node scripts/generate-sdks.mjs --verify-only
 *   node scripts/generate-sdks.mjs [--skip-missing-tools] [--require-buf-plugins]
 */

import { spawnSync } from "node:child_process";
import { createHash } from "node:crypto";
import { existsSync, mkdirSync, readdirSync, readFileSync, statSync } from "node:fs";
import { dirname, extname, join, relative, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = dirname(fileURLToPath(import.meta.url));
const ROOT = resolve(__dirname, "..");
const CONTRACTS_DIR = join(ROOT, "contracts");
const MANIFEST_PATH = join(CONTRACTS_DIR, "manifest.json");

const EXPECTED_REPOSITORY = "EignaLabs/eigna-backend";
const EXPECTED_BASE_PATH = "api/generated";
const EXPECTED_REST_SERVER = "https://api.eigna.ai";
const EXPECTED_WS_HOST = "api.eigna.ai";
const EXPECTED_WS_PATH = "/v1/ws";

const DISALLOWED_PATH_PREFIXES = [`/${"admin"}`, `/${"internal"}`];
const TEXT_EXTENSIONS = new Set([".json", ".proto"]);
const DOUBLE_DASH = "-" + "-";

function sha256File(filePath) {
  const hash = createHash("sha256");
  hash.update(readFileSync(filePath));
  return hash.digest("hex");
}

function collectContractFiles(dir, out = []) {
  for (const name of readdirSync(dir)) {
    const full = join(dir, name);
    const st = statSync(full);
    if (st.isDirectory()) {
      collectContractFiles(full, out);
    } else {
      const rel = relative(CONTRACTS_DIR, full).split("\\").join("/");
      if (rel !== "manifest.json") {
        out.push(rel);
      }
    }
  }
  return out.sort();
}

function verifyContracts() {
  if (!existsSync(MANIFEST_PATH)) {
    throw new Error(`Missing contract manifest at ${MANIFEST_PATH}`);
  }

  const manifest = JSON.parse(readFileSync(MANIFEST_PATH, "utf8"));
  const source = manifest.source ?? {};
  if (source.repository !== EXPECTED_REPOSITORY) {
    throw new Error(
      `Unexpected manifest source.repository: expected ${EXPECTED_REPOSITORY}, got ${source.repository}`,
    );
  }
  if (source.basePath !== EXPECTED_BASE_PATH) {
    throw new Error(
      `Unexpected manifest source.basePath: expected ${EXPECTED_BASE_PATH}, got ${source.basePath}`,
    );
  }
  if (!source.releaseTag || typeof source.releaseTag !== "string") {
    throw new Error("Contract manifest must specify source.releaseTag");
  }
  if (!source.commitSha || !/^[0-9a-f]{40}$/.test(source.commitSha)) {
    throw new Error("Contract manifest must specify a 40-character lowercase hex source.commitSha");
  }

  const files = manifest.files ?? {};
  const entries = Object.entries(files);
  if (entries.length === 0) {
    throw new Error("Contract manifest lists no contract files");
  }

  const onDisk = collectContractFiles(CONTRACTS_DIR);
  const manifestKeys = Object.keys(files).sort();
  if (JSON.stringify(onDisk) !== JSON.stringify(manifestKeys)) {
    const extra = onDisk.filter((f) => !(f in files));
    const missing = manifestKeys.filter((f) => !onDisk.includes(f));
    throw new Error(
      `Contract directory mismatch: extra=[${extra.join(", ")}] missing=[${missing.join(", ")}]`,
    );
  }

  for (const [filename, fileEntry] of entries) {
    const filePath = join(CONTRACTS_DIR, filename);
    if (!existsSync(filePath)) {
      throw new Error(`Contract file missing: contracts/${filename}`);
    }

    const actualSha = sha256File(filePath);
    if (actualSha !== fileEntry.sha256) {
      throw new Error(
        `SHA-256 mismatch for contracts/${filename}: expected ${fileEntry.sha256}, got ${actualSha}`,
      );
    }

    if (TEXT_EXTENSIONS.has(extname(filename))) {
      const content = readFileSync(filePath, "utf8");
      if (content.includes(DOUBLE_DASH)) {
        throw new Error(`Public prose hygiene violation in contracts/${filename}: double dash found`);
      }
    }
  }

  // Validate OpenAPI 3.1 public surface boundary
  const openapi = JSON.parse(
    readFileSync(join(CONTRACTS_DIR, "eigna-public-rest.openapi.json"), "utf8"),
  );
  if (openapi.openapi !== "3.1.0") {
    throw new Error(`Expected OpenAPI 3.1.0, got ${openapi.openapi}`);
  }
  const serverUrl = openapi.servers?.[0]?.url;
  if (serverUrl !== EXPECTED_REST_SERVER) {
    throw new Error(`Expected OpenAPI server ${EXPECTED_REST_SERVER}, got ${serverUrl}`);
  }

  const seenOpIds = new Set();
  let opCount = 0;
  for (const [routePath, pathItem] of Object.entries(openapi.paths ?? {})) {
    for (const prefix of DISALLOWED_PATH_PREFIXES) {
      if (routePath === prefix || routePath.startsWith(`${prefix}/`)) {
        throw new Error(`Public OpenAPI boundary violation: disallowed path ${routePath}`);
      }
    }
    for (const method of ["get", "post", "put", "patch", "delete"]) {
      const op = pathItem?.[method];
      if (!op) continue;
      if (!op.operationId) {
        throw new Error(`Missing operationId on ${method.toUpperCase()} ${routePath}`);
      }
      if (seenOpIds.has(op.operationId)) {
        throw new Error(`Duplicate operationId ${op.operationId}`);
      }
      seenOpIds.add(op.operationId);
      opCount += 1;
    }
  }

  // Validate AsyncAPI 3.0 and realtime contract parity
  const asyncapi = JSON.parse(
    readFileSync(join(CONTRACTS_DIR, "eigna-realtime.asyncapi.json"), "utf8"),
  );
  const realtimeContract = JSON.parse(
    readFileSync(join(CONTRACTS_DIR, "eigna-realtime-contract.json"), "utf8"),
  );
  if (asyncapi.asyncapi !== "3.0.0") {
    throw new Error(`Expected AsyncAPI 3.0.0, got ${asyncapi.asyncapi}`);
  }
  const prodServer = asyncapi.servers?.production;
  if (
    prodServer?.protocol !== "wss" ||
    prodServer?.host !== EXPECTED_WS_HOST ||
    prodServer?.pathname !== EXPECTED_WS_PATH
  ) {
    throw new Error("AsyncAPI production server must target wss://api.eigna.ai/v1/ws");
  }

  const asyncChannels = Object.keys(asyncapi.channels ?? {}).sort();
  const contractChannels = (realtimeContract.channels ?? []).map((c) => c.channel).sort();
  if (JSON.stringify(asyncChannels) !== JSON.stringify(contractChannels)) {
    throw new Error("AsyncAPI channels diverge from eigna-realtime-contract.json");
  }

  const schemaCount = Object.keys(openapi.components?.schemas ?? {}).length;
  console.log(
    `[contracts] Verified ${entries.length} contract files (${opCount} REST ops, ${schemaCount} schemas, ${asyncChannels.length} WS channels) from ${source.repository}@${source.releaseTag} (${source.commitSha.slice(0, 12)})`,
  );
  return manifest;
}

function commandExists(cmd) {
  const res = spawnSync("which", [cmd], { stdio: "ignore" });
  return res.status === 0;
}

function runStep(label, cmd, args, { skipMissingTools }) {
  if (!commandExists(cmd)) {
    const msg = `[generate] Tool "${cmd}" not found on PATH for step "${label}"`;
    if (skipMissingTools) {
      console.warn(`${msg} (skipping because --skip-missing-tools is set)`);
      return false;
    }
    throw new Error(msg);
  }

  console.log(`[generate] Running ${label}: ${cmd} ${args.join(" ")}`);
  const res = spawnSync(cmd, args, { cwd: ROOT, stdio: "inherit" });
  if (res.status !== 0) {
    throw new Error(`Step "${label}" failed with exit code ${res.status}`);
  }
  return true;
}

function main() {
  const args = new Set(process.argv.slice(2));
  const verifyOnly = args.has("--verify-only");
  const skipMissingTools = args.has("--skip-missing-tools");
  const requireBufPlugins = args.has("--require-buf-plugins");

  verifyContracts();

  if (verifyOnly) {
    console.log("[contracts] Verification complete (--verify-only).");
    return;
  }

  mkdirSync(join(ROOT, "sdks/typescript/src/generated"), { recursive: true });
  mkdirSync(join(ROOT, "sdks/python/src/eigna_sdk/generated"), { recursive: true });

  // 1. Canonical Protobuf v3 lint via local Buf CLI
  runStep("Protobuf lint (buf local)", "buf", ["lint"], { skipMissingTools });

  // 2. Deterministic TypeScript operations, AsyncAPI channels, and OpenAPI models
  runStep(
    "TypeScript contract bindings (generate-ts-contracts.mjs)",
    "node",
    ["scripts/generate-ts-contracts.mjs"],
    { skipMissingTools: false },
  );

  // 3. Deterministic Python REST models, operations, AsyncAPI channels, and Proto models
  runStep(
    "Python contract bindings (generate-python-contracts.py)",
    "python3",
    ["scripts/generate-python-contracts.py"],
    { skipMissingTools: false },
  );

  // 4. Optional local buf generate when optional protoc plugins are installed on PATH.
  // Rust natively compiles contracts/proto/eigna/v1/*.proto via buffa-build + protoc-bin-vendored.
  const hasOptionalPlugins = commandExists("buf") && commandExists("protoc-gen-es");
  if (hasOptionalPlugins) {
    runStep("Optional Protobuf ES bindings (buf generate)", "buf", ["generate"], {
      skipMissingTools,
    });
  } else if (requireBufPlugins) {
    throw new Error("Optional local plugin protoc-gen-es not found on PATH (--require-buf-plugins)");
  } else {
    console.log(
      "[generate] Skipping optional buf generate plugins (protoc-gen-es not installed); Rust compiles .proto natively via buffa-build + protoc-bin-vendored.",
    );
  }

  console.log("[generate] All SDK generation steps completed.");
}

main();
