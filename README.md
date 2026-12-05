# Eigna SDKs

Official multi-language SDKs for the Eigna public API (`https://api.eigna.ai`) and realtime WebSocket gateway (`wss://api.eigna.ai/v1/ws`), generated 100% locally from canonical Protobuf v3, OpenAPI 3.1, and AsyncAPI 3.0 contracts.

## Architecture

```text
EignaLabs/eigna-backend
  proto/eigna/v1/*.proto
        |
        v  (backend contract compiler)
  api/generated/
    ├── eigna-public-rest.openapi.json   (41 public REST operations, 143 schemas)
    ├── eigna-realtime.asyncapi.json     (15 WebSocket channels on /v1/ws)
    ├── eigna-realtime-contract.json
    ├── eigna-v1.binpb
    ├── proto/eigna/v1/*.proto           (11 canonical proto3 files)
    └── manifest.json                    (SHA-256 digests)
        |
        v  (automated repository_dispatch -> sync-contracts.yml)
EignaLabs/eigna-sdks
  contracts/                             (SHA-256 verified pinned contracts)
    ├── sdks/rust        -> eigna-sdk    (buffa 0.9.2 owned + zero-copy views + REST/WS)
    ├── sdks/typescript  -> @eigna/sdk   (strict TypeScript, zero runtime dependencies)
    └── sdks/python      -> eigna-sdk    (Python 3.10+ stdlib core, sync + async + WS)
```

> **Security Note:** `https://api.eigna.ai` intentionally does **not** expose public Swagger or OpenAPI discovery routes at runtime. This repository is the canonical, versioned, SHA-256 verified distribution channel for Eigna's public API contracts and multi-language SDKs.

## Authentication & Reliability

Every SDK supports:
- **Bearer authentication** via `Authorization: Bearer <token>`.
- **Post-quantum proof-of-possession** via `X-Eigna-PQ-Auth` (`PqPopAuth`).
- **Automatic `Idempotency-Key`** UUID v4 headers on mutating requests (`POST`, `PUT`, `PATCH`, `DELETE`), preserved across retries.
- **Bounded exponential backoff retries** on transient failures (`408`, `429`, `500`, `502`, `503`, `504`).

## Quickstarts

### Rust (`eigna-sdk`, powered by `buffa`)

`sdks/rust/build.rs` compiles all 11 `.proto` files natively using `buffa-build` and `protoc-bin-vendored` (producing owned structs, zero-copy `View` types, and canonical proto3 JSON) alongside typed wrappers for every REST operation and AsyncAPI WebSocket channel.

```rust
use buffa::{Message, MessageView};
use eigna_sdk::{
    AsyncApiChannel, EignaClient, EignaClientConfig, OperationCallParams, proto,
};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let client = EignaClient::new(EignaClientConfig {
        bearer_token: Some(std::env::var("EIGNA_API_KEY")?),
        pq_auth_header: std::env::var("EIGNA_PQ_AUTH").ok(),
        ..Default::default()
    });

    let health = client
        .operations()
        .health_check(OperationCallParams::default())
        .await?;
    println!("Gateway health: {health}");

    // Zero-copy Protobuf v3 decode with buffa
    let req = proto::CreateChatCompletionRequest {
        model: "eigna://org/org-acme/model/acme-coding".into(),
        messages: vec![proto::ChatMessage {
            role: "user".into(),
            content: "Summarize quarterly security posture.".into(),
            ..Default::default()
        }],
        ..Default::default()
    };
    let wire = req.encode_to_vec();
    let view = proto::__buffa::view::CreateChatCompletionRequestView::decode_view(&wire)?;
    assert_eq!(view.model, "eigna://org/org-acme/model/acme-coding");

    let mut realtime = client.connect_realtime().await?;
    realtime
        .subscribe_channel(AsyncApiChannel::OrganizationEventsToken, None)
        .await?;
    Ok(())
}
```

### TypeScript (`@eigna/sdk`)

```ts
import { EignaClient } from "@eigna/sdk";

const client = new EignaClient({
  apiKey: process.env.EIGNA_API_KEY,
  pqAuthHeader: process.env.EIGNA_PQ_AUTH,
});

const models = await client.operations.listModels();
console.log(models);

const realtime = client.realtime();
realtime.channels.organizationEventsToken({
  onMessage: (frame) => console.log("token frame:", frame),
});
realtime.connect();
```

### Python (`eigna-sdk`)

```python
import os
from eigna_sdk import EignaClient

client = EignaClient(
    api_key=os.environ.get("EIGNA_API_KEY"),
    pq_auth_header=os.environ.get("EIGNA_PQ_AUTH"),
)

models = client.operations.list_models()
print(models)
```

## Local Verification & Code Generation

All code generation runs 100% locally with zero external SaaS services or remote plugins:

```bash
# Verify SHA-256 contract digests and public boundary rules
node scripts/generate-sdks.mjs --verify-only

# Lint Protobuf v3 definitions and regenerate TypeScript + Python bindings
buf lint
node scripts/generate-sdks.mjs

# Run Rust SDK checks (buffa proto parity + 100% contract coverage)
(cd sdks/rust && cargo fmt --all -- --check && cargo clippy --all-targets -- -D warnings && cargo test --all-targets)

# Run TypeScript SDK checks (pnpm only)
pnpm install
pnpm typecheck
pnpm build
pnpm test

# Run Python SDK checks (pure stdlib unittest)
PYTHONPATH=sdks/python/src python3 -m unittest discover -s sdks/python/tests -v
```
