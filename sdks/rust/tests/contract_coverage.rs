use eigna_sdk::{
    resolve_operation_path, AsyncApiChannel, EignaClient, EignaClientConfig, EignaRealtimeClient,
    OperationCallParams, ASYNCAPI_CHANNELS, OPENAPI_OPERATIONS,
};
use futures_util::{SinkExt, StreamExt};
use serde_json::{json, Value};
use std::collections::{BTreeMap, BTreeSet};
use std::fs;
use std::path::PathBuf;
use std::time::Duration;
use tokio::io::{AsyncReadExt, AsyncWriteExt};
use tokio::net::TcpListener;
use tokio_tungstenite::tungstenite::Message;

fn contracts_dir() -> PathBuf {
    PathBuf::from(env!("CARGO_MANIFEST_DIR")).join("../../contracts")
}

#[tokio::test]
async fn covers_and_mock_invokes_all_83_openapi_operations() {
    let raw = fs::read_to_string(contracts_dir().join("eigna-public-rest.openapi.json"))
        .expect("read eigna-public-rest.openapi.json");
    let spec: Value = serde_json::from_str(&raw).expect("parse OpenAPI spec");

    let mut spec_ops: Vec<(String, String, String, bool)> = Vec::new();
    for (path_template, path_item) in spec["paths"].as_object().expect("paths object") {
        let Some(item_obj) = path_item.as_object() else {
            continue;
        };
        for method in ["get", "post", "put", "patch", "delete"] {
            let Some(op) = item_obj.get(method).and_then(Value::as_object) else {
                continue;
            };
            let op_id = op["operationId"].as_str().expect("operationId string");
            spec_ops.push((
                op_id.to_string(),
                method.to_ascii_uppercase(),
                path_template.to_string(),
                op.contains_key("requestBody"),
            ));
        }
    }

    assert_eq!(
        spec_ops.len(),
        83,
        "expected 83 public REST operations in eigna-public-rest.openapi.json"
    );
    assert_eq!(OPENAPI_OPERATIONS.len(), spec_ops.len());

    let sdk_op_ids: BTreeSet<&str> = OPENAPI_OPERATIONS
        .iter()
        .map(|op| op.operation_id)
        .collect();
    for required_op in [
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
    ] {
        assert!(
            sdk_op_ids.contains(required_op),
            "expected operation {required_op} in Rust SDK"
        );
    }
    let missing: Vec<&str> = spec_ops
        .iter()
        .map(|(id, _, _, _)| id.as_str())
        .filter(|id| !sdk_op_ids.contains(id))
        .collect();
    assert!(
        missing.is_empty(),
        "Missing OpenAPI operations in Rust SDK: {missing:?}"
    );

    let listener = TcpListener::bind("127.0.0.1:0").await.expect("bind");
    let addr = listener.local_addr().expect("local_addr");
    let total_expected = spec_ops.len() + 26;

    let server = tokio::spawn(async move {
        let mut handled = 0usize;
        while handled < total_expected {
            let (mut socket, _) = listener.accept().await.expect("accept");
            let mut buf = vec![0u8; 16384];
            let n = socket.read(&mut buf).await.expect("read");
            if n == 0 {
                continue;
            }
            let req_str = String::from_utf8_lossy(&buf[..n]).to_string();
            let first_line = req_str.lines().next().unwrap_or("");
            let mut parts = first_line.split_whitespace();
            let method = parts.next().unwrap_or("GET").to_string();
            let target = parts.next().unwrap_or("/").to_string();
            let path_only = target.split('?').next().unwrap_or("/").to_string();
            let lower = req_str.to_ascii_lowercase();
            assert!(
                lower.contains("authorization: bearer rust_contract_token"),
                "missing bearer header on {method} {target}"
            );
            assert!(
                lower.contains("x-eigna-pq-auth: eigna-pq-pop-v1 proof=unit"),
                "missing PQ PoP header on {method} {target}"
            );
            if matches!(method.as_str(), "POST" | "PUT" | "PATCH" | "DELETE") {
                assert!(
                    lower.contains("idempotency-key:"),
                    "missing Idempotency-Key header on {method} {target}"
                );
            }

            let body = json!({
                "ok": true,
                "method": method,
                "path": path_only,
            })
            .to_string();
            let resp = format!(
                "HTTP/1.1 200 OK\r\nContent-Type: application/json\r\nContent-Length: {}\r\nConnection: close\r\n\r\n{}",
                body.len(),
                body
            );
            socket.write_all(resp.as_bytes()).await.expect("write");
            handled += 1;
        }
    });

    let client = EignaClient::new(EignaClientConfig {
        base_url: format!("http://{addr}"),
        ws_url: format!("ws://{addr}/v1/ws"),
        bearer_token: Some("rust_contract_token".to_string()),
        pq_auth_header: Some("eigna-pq-pop-v1 proof=unit".to_string()),
        max_retries: 0,
        retry_base_delay: Duration::from_millis(1),
    });

    for (op_id, method, path_template, has_body) in &spec_ops {
        let mut path_params = BTreeMap::new();
        let mut rest = path_template.as_str();
        while let Some(start) = rest.find('{') {
            let after = &rest[start + 1..];
            if let Some(end) = after.find('}') {
                let key = &after[..end];
                path_params.insert(key.to_string(), format!("test_{key}"));
                rest = &after[end + 1..];
            } else {
                break;
            }
        }
        let expected_path = resolve_operation_path(path_template, &path_params).expect("resolve");
        let params = OperationCallParams {
            path_params,
            query: vec![("contractTest".to_string(), "1".to_string())],
            body: if *has_body {
                Some(json!({ "sample": op_id }))
            } else {
                None
            },
            idempotency_key: None,
        };

        let res = client
            .call_operation(op_id, params)
            .await
            .unwrap_or_else(|e| panic!("operation {op_id} failed: {e}"));
        assert_eq!(res["ok"], Value::Bool(true));
        assert_eq!(res["method"], Value::String(method.clone()));
        assert_eq!(res["path"], Value::String(expected_path));
    }

    let health = client
        .operations()
        .health_check(OperationCallParams::default())
        .await
        .expect("health_check");
    assert_eq!(health["ok"], Value::Bool(true));

    let ops = client.operations();
    assert_eq!(
        ops.generate_bot_avatar(OperationCallParams {
            body: Some(json!({ "prompt": "obsidian shield" })),
            ..Default::default()
        })
        .await
        .expect("generate_bot_avatar")["path"],
        "/v1/bots/avatar"
    );
    assert_eq!(
        ops.list_bot_voices(OperationCallParams::default())
            .await
            .expect("list_bot_voices")["path"],
        "/v1/bots/voices"
    );
    assert_eq!(
        ops.clone_bot_voice(OperationCallParams {
            body: Some(json!({ "name": "Studio", "audio_b64": "AAAA" })),
            ..Default::default()
        })
        .await
        .expect("clone_bot_voice")["path"],
        "/v1/bots/voices/clone"
    );
    assert_eq!(
        ops.synthesize_bot_speech(OperationCallParams {
            body: Some(json!({ "text": "Ready." })),
            ..Default::default()
        })
        .await
        .expect("synthesize_bot_speech")["path"],
        "/v1/bots/voice/speech"
    );
    assert_eq!(
        ops.run_bot_duplex_voice(OperationCallParams {
            body: Some(json!({ "messages": [{ "role": "user", "content": "Hi" }] })),
            ..Default::default()
        })
        .await
        .expect("run_bot_duplex_voice")["path"],
        "/v1/bots/voice/duplex"
    );
    assert_eq!(
        ops.clear_cloud_vm_files(OperationCallParams {
            path_params: BTreeMap::from([("bot_id".to_string(), "bot-ops".to_string())]),
            ..Default::default()
        })
        .await
        .expect("clear_cloud_vm_files")["path"],
        "/v1/cloud-vms/bot-ops/files"
    );
    assert_eq!(
        ops.sync_cloud_vm_vault(OperationCallParams {
            path_params: BTreeMap::from([("bot_id".to_string(), "bot-ops".to_string())]),
            body: Some(json!({ "secrets": { "API_KEY": "synthetic" } })),
            ..Default::default()
        })
        .await
        .expect("sync_cloud_vm_vault")["path"],
        "/v1/cloud-vms/bot-ops/vault"
    );
    assert_eq!(
        ops.list_cloud_vm_channels(OperationCallParams {
            path_params: BTreeMap::from([("bot_id".to_string(), "bot-ops".to_string())]),
            ..Default::default()
        })
        .await
        .expect("list_cloud_vm_channels")["path"],
        "/v1/cloud-vms/bot-ops/channels"
    );
    assert_eq!(
        ops.pair_cloud_vm_channel(OperationCallParams {
            path_params: BTreeMap::from([
                ("bot_id".to_string(), "bot-ops".to_string()),
                ("channel".to_string(), "whatsapp".to_string()),
            ]),
            body: Some(json!({ "force_refresh": true })),
            ..Default::default()
        })
        .await
        .expect("pair_cloud_vm_channel")["path"],
        "/v1/cloud-vms/bot-ops/channels/whatsapp/pair"
    );
    assert_eq!(
        ops.act_on_cloud_vm_channel(OperationCallParams {
            path_params: BTreeMap::from([
                ("bot_id".to_string(), "bot-ops".to_string()),
                ("channel".to_string(), "whatsapp".to_string()),
            ]),
            body: Some(json!({ "action": "approve", "code": "ABC123" })),
            ..Default::default()
        })
        .await
        .expect("act_on_cloud_vm_channel")["path"],
        "/v1/cloud-vms/bot-ops/channels/whatsapp/action"
    );
    assert_eq!(
        ops.list_plugin_oauth_providers(OperationCallParams::default())
            .await
            .expect("list_plugin_oauth_providers")["path"],
        "/v1/plugins/oauth/providers"
    );
    assert_eq!(
        ops.start_plugin_oauth(OperationCallParams {
            path_params: BTreeMap::from([("provider".to_string(), "gmail".to_string())]),
            body: Some(json!({ "redirect_uri": "http://127.0.0.1:43123/oauth/callback" })),
            ..Default::default()
        })
        .await
        .expect("start_plugin_oauth")["path"],
        "/v1/plugins/oauth/gmail/start"
    );
    assert_eq!(
        ops.handle_plugin_oauth_callback(OperationCallParams {
            path_params: BTreeMap::from([("provider".to_string(), "gmail".to_string())]),
            query: vec![
                ("code".to_string(), "auth-code-1".to_string()),
                (
                    "state".to_string(),
                    "state-token-0123456789abcdef".to_string()
                ),
            ],
            ..Default::default()
        })
        .await
        .expect("handle_plugin_oauth_callback")["path"],
        "/v1/plugins/oauth/gmail/callback"
    );
    assert_eq!(
        ops.exchange_plugin_oauth_handoff(OperationCallParams {
            body: Some(json!({ "handoff_code": "handoff-token-0123456789abcdef" })),
            ..Default::default()
        })
        .await
        .expect("exchange_plugin_oauth_handoff")["path"],
        "/v1/plugins/oauth/exchange"
    );
    assert_eq!(
        ops.refresh_plugin_oauth_token(OperationCallParams {
            path_params: BTreeMap::from([("provider".to_string(), "gmail".to_string())]),
            body: Some(json!({ "refresh_token": "rt_synthetic_token" })),
            ..Default::default()
        })
        .await
        .expect("refresh_plugin_oauth_token")["path"],
        "/v1/plugins/oauth/gmail/refresh"
    );
    assert_eq!(
        ops.get_cloud_billing_status(OperationCallParams::default())
            .await
            .expect("get_cloud_billing_status")["path"],
        "/v1/billing/cloud/status"
    );
    assert_eq!(
        ops.create_cloud_billing_portal_session(OperationCallParams {
            body: Some(json!({ "return_url": "https://app.eigna.ai/billing/cloud" })),
            ..Default::default()
        })
        .await
        .expect("create_cloud_billing_portal_session")["path"],
        "/v1/billing/cloud/portal"
    );
    assert_eq!(
        ops.exchange_plugin_oauth_provider_handoff(OperationCallParams {
            path_params: BTreeMap::from([("provider".to_string(), "google-workspace".to_string())]),
            body: Some(json!({ "handoff_code": "handoff-token-0123456789abcdef" })),
            ..Default::default()
        })
        .await
        .expect("exchange_plugin_oauth_provider_handoff")["path"],
        "/v1/plugins/oauth/google-workspace/exchange"
    );
    assert_eq!(
        ops.list_bot_routines(OperationCallParams::default())
            .await
            .expect("list_bot_routines")["path"],
        "/v1/bots/routines"
    );
    assert_eq!(
        ops.upsert_bot_routine(OperationCallParams {
            path_params: BTreeMap::from([(
                "routine_id".to_string(),
                "morning-briefing".to_string()
            )]),
            body: Some(json!({
                "bot_id": "bot-exec",
                "title": "Morning briefing",
                "instruction": "Summarize inbox",
                "cron": "0 6 * * *",
                "timezone": "Europe/Madrid"
            })),
            ..Default::default()
        })
        .await
        .expect("upsert_bot_routine")["path"],
        "/v1/bots/routines/morning-briefing"
    );
    assert_eq!(
        ops.run_bot_routine(OperationCallParams {
            path_params: BTreeMap::from([(
                "routine_id".to_string(),
                "morning-briefing".to_string()
            )]),
            ..Default::default()
        })
        .await
        .expect("run_bot_routine")["path"],
        "/v1/bots/routines/morning-briefing/run"
    );
    assert_eq!(
        ops.list_bot_routine_runs(OperationCallParams::default())
            .await
            .expect("list_bot_routine_runs")["path"],
        "/v1/bots/routines/runs"
    );
    assert_eq!(
        ops.delete_bot_routine(OperationCallParams {
            path_params: BTreeMap::from([(
                "routine_id".to_string(),
                "morning-briefing".to_string()
            )]),
            ..Default::default()
        })
        .await
        .expect("delete_bot_routine")["path"],
        "/v1/bots/routines/morning-briefing"
    );
    assert_eq!(
        ops.list_onboarding_base_models(OperationCallParams {
            query: vec![("kinds".to_string(), "coding,finance".to_string())],
            ..Default::default()
        })
        .await
        .expect("list_onboarding_base_models")["path"],
        "/v1/onboarding/base-models"
    );
    assert_eq!(
        ops.start_onboarding_model_creation(OperationCallParams {
            body: Some(json!({
                "request_id": "22222222-2222-4222-8222-222222222222",
                "expected_first_visit_revision": 2,
                "expected_quote_id": "b".repeat(64),
                "model_name": "Blue team",
                "base_model_id": "Qwen/Qwen4-35B-A3B"
            })),
            ..Default::default()
        })
        .await
        .expect("start_onboarding_model_creation")["path"],
        "/v1/onboarding/model-creations"
    );

    server.await.expect("server join");
}

#[tokio::test]
async fn covers_and_mock_subscribes_all_15_asyncapi_channels() {
    let raw = fs::read_to_string(contracts_dir().join("eigna-realtime.asyncapi.json"))
        .expect("read asyncapi");
    let spec: Value = serde_json::from_str(&raw).expect("parse asyncapi");
    let mut spec_channels: Vec<String> = spec["channels"]
        .as_object()
        .expect("channels object")
        .keys()
        .cloned()
        .collect();
    spec_channels.sort();

    assert_eq!(
        spec_channels.len(),
        15,
        "expected 15 WebSocket channels in eigna-realtime.asyncapi.json"
    );

    let sdk_channels: BTreeSet<&str> = ASYNCAPI_CHANNELS.iter().copied().collect();
    let missing: Vec<&str> = spec_channels
        .iter()
        .map(String::as_str)
        .filter(|ch| !sdk_channels.contains(ch))
        .collect();
    assert!(
        missing.is_empty(),
        "Missing AsyncAPI channels in Rust SDK: {missing:?}"
    );
    assert_eq!(AsyncApiChannel::ALL.len(), spec_channels.len());

    let listener = TcpListener::bind("127.0.0.1:0").await.expect("bind ws");
    let addr = listener.local_addr().expect("ws addr");
    let expected_count = spec_channels.len();

    let server = tokio::spawn(async move {
        let (stream, _) = listener.accept().await.expect("accept ws");
        let mut ws = tokio_tungstenite::accept_async(stream)
            .await
            .expect("ws handshake");

        let mut subscribed: Vec<String> = Vec::with_capacity(expected_count);
        while subscribed.len() < expected_count {
            let Some(Ok(Message::Text(txt))) = ws.next().await else {
                panic!("unexpected ws close before all subscriptions received");
            };
            let frame: Value = serde_json::from_str(&txt).expect("parse subscribe frame");
            assert_eq!(frame["type"], "session.subscribe");
            let ch = frame["channels"][0].as_str().expect("channel").to_string();
            let reply = json!({
                "type": "session.subscribed",
                "org_id": "org-acme",
                "channels": [ch],
                "current_sequence": subscribed.len() + 1,
            });
            ws.send(Message::Text(reply.to_string().into()))
                .await
                .expect("send reply");
            subscribed.push(ch);
        }

        let _ = ws.close(None).await;
        subscribed
    });

    let ws_url = format!("ws://{addr}/v1/ws");
    let mut rt = EignaRealtimeClient::connect(
        &ws_url,
        Some("rust_ws_token"),
        Some("eigna-pq-pop-v1 proof=ws"),
    )
    .await
    .expect("connect ws");

    for ch_name in &spec_channels {
        let ch = AsyncApiChannel::from_name(ch_name).expect("valid channel enum");
        rt.subscribe_channel(ch, Some(10)).await.expect("subscribe");
        let frame = rt
            .next_json_frame()
            .await
            .expect("some frame")
            .expect("ok frame");
        assert_eq!(
            frame["type"],
            Value::String("session.subscribed".to_string())
        );
        assert_eq!(frame["channels"][0], Value::String(ch_name.clone()));
    }

    let _ = rt.close().await;
    let received_channels = server.await.expect("ws server join");
    assert_eq!(received_channels, spec_channels);
}
