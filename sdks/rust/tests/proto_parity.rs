use buffa::{EnumValue, Message, MessageField, MessageView};
use eigna_sdk::proto;
use eigna_sdk::proto::__buffa::oneof::event_envelope;
use eigna_sdk::proto::__buffa::view;
use serde::{de::DeserializeOwned, Serialize};

fn assert_borrowed_from_wire(s: &str, wire: &[u8], label: &str) {
    if s.is_empty() {
        return;
    }
    let start = wire.as_ptr() as usize;
    let end = start + wire.len();
    let ptr = s.as_ptr() as usize;
    assert!(
        ptr >= start && ptr + s.len() <= end,
        "{label} was not zero-copy borrowed from the wire buffer"
    );
}

fn roundtrip_binary_and_json<M>(msg: &M) -> Vec<u8>
where
    M: Message + PartialEq + std::fmt::Debug + Serialize + DeserializeOwned,
{
    let encoded = msg.encode_to_vec();
    let decoded = M::decode_from_slice(&encoded).expect("binary proto3 decode");
    assert_eq!(&decoded, msg, "binary proto3 round-trip mismatch");

    let json_str = serde_json::to_string(msg).expect("proto3 JSON serialize");
    let from_json: M = serde_json::from_str(&json_str).expect("proto3 JSON deserialize");
    assert_eq!(&from_json, msg, "proto3 JSON round-trip mismatch");
    encoded
}

#[test]
fn parity_chat_completion_request() {
    let req = proto::CreateChatCompletionRequest {
        model: "eigna://org/org-acme/model/acme-coding".into(),
        messages: vec![proto::ChatMessage {
            role: "user".into(),
            content: "Explain hybrid post-quantum key exchange.".into(),
            ..Default::default()
        }],
        stream: Some(true),
        stream_options: MessageField::some(proto::StreamOptions {
            include_usage: true,
            ..Default::default()
        }),
        temperature: Some(0.2),
        max_tokens: Some(512),
        reasoning_effort: Some("medium".into()),
        rag_enabled: Some(true),
        ..Default::default()
    };

    let wire = roundtrip_binary_and_json(&req);
    let msg_view =
        view::CreateChatCompletionRequestView::decode_view(&wire).expect("zero-copy decode_view");
    assert_eq!(msg_view.model, "eigna://org/org-acme/model/acme-coding");
    assert_borrowed_from_wire(msg_view.model, &wire, "chat.model");
    assert_eq!(msg_view.messages.len(), 1);
    assert_borrowed_from_wire(
        msg_view.messages[0].content,
        &wire,
        "chat.messages[0].content",
    );
    assert_eq!(msg_view.stream, Some(true));
    assert_eq!(msg_view.max_tokens, Some(512));
    assert_eq!(msg_view.to_owned_message().expect("to_owned_message"), req);
}

#[test]
fn parity_device_heartbeat_request() {
    let req = proto::HeartbeatDeviceRequest {
        device_id: "dev-studio-1".into(),
        user_id: Some("member:alice".into()),
        hostname: "studio.local".into(),
        display_name: Some("Workstation".into()),
        os: "macos-15.2".into(),
        arch: "arm64".into(),
        device_kind: EnumValue::Known(proto::DeviceKind::DEVICE_KIND_MAC),
        iroh_node_id: Some("iroh_node_998877665544".into()),
        tailscale_ip: Some("100.64.0.10".into()),
        lan_ip: Some("192.168.1.10".into()),
        pq_pubkey_fingerprint: "f".repeat(64),
        hosted_bot_ids: vec!["bot-coding".into(), "bot-ops".into()],
        ..Default::default()
    };

    let wire = roundtrip_binary_and_json(&req);
    let msg_view =
        view::HeartbeatDeviceRequestView::decode_view(&wire).expect("zero-copy decode_view");
    assert_eq!(msg_view.device_id, "dev-studio-1");
    assert_borrowed_from_wire(msg_view.device_id, &wire, "heartbeat.device_id");
    assert_borrowed_from_wire(msg_view.hostname, &wire, "heartbeat.hostname");
    assert_eq!(
        msg_view.device_kind,
        EnumValue::Known(proto::DeviceKind::DEVICE_KIND_MAC)
    );
    assert_eq!(msg_view.hosted_bot_ids.len(), 2);
    assert_eq!(msg_view.to_owned_message().expect("to_owned_message"), req);
}

#[test]
fn parity_enqueue_device_relay_request() {
    let req = proto::EnqueueDeviceRelayRequest {
        device_id: "dev-target".into(),
        envelope_id: Some("env-001".into()),
        from_device_id: "dev-sender".into(),
        bot_id: "bot-coding".into(),
        pq_ciphertext_b64: "bWxrZW0xMDI0LWNpcGhlcnRleHQ=".into(),
        pq_nonce_b64: "AQIDBAUGBwgJCgsM".into(),
        pq_signature_b64: "c2lnbmF0dXJlLWJ5dGVz".into(),
        ttl_seconds: Some(300),
        ..Default::default()
    };

    let wire = roundtrip_binary_and_json(&req);
    let msg_view =
        view::EnqueueDeviceRelayRequestView::decode_view(&wire).expect("zero-copy decode_view");
    assert_eq!(msg_view.device_id, "dev-target");
    assert_borrowed_from_wire(msg_view.device_id, &wire, "relay.device_id");
    assert_borrowed_from_wire(msg_view.pq_ciphertext_b64, &wire, "relay.pq_ciphertext_b64");
    assert_eq!(msg_view.ttl_seconds, Some(300));
    assert_eq!(msg_view.to_owned_message().expect("to_owned_message"), req);
}

#[test]
fn parity_event_envelope_oneof_variants() {
    let cases: Vec<proto::EventEnvelope> = vec![
        proto::EventEnvelope {
            org_id: "org-acme".into(),
            sequence: 1,
            event: Some(event_envelope::Event::from(proto::TokenEvent {
                r#type: "token".into(),
                request_id: "req-1".into(),
                model: "acme-coding".into(),
                delta: "Hello world".into(),
                ..Default::default()
            })),
            ..Default::default()
        },
        proto::EventEnvelope {
            org_id: "org-acme".into(),
            sequence: 2,
            event: Some(event_envelope::Event::from(proto::InferenceProgressEvent {
                r#type: "inference.progress".into(),
                request_id: "req-1".into(),
                completed_tokens: 42,
                status: EnumValue::Known(
                    proto::InferenceProgressStatus::INFERENCE_PROGRESS_STATUS_RUNNING,
                ),
                ..Default::default()
            })),
            ..Default::default()
        },
        proto::EventEnvelope {
            org_id: "org-acme".into(),
            sequence: 3,
            event: Some(event_envelope::Event::from(proto::GpuMachineStartEvent {
                r#type: "gpu.machine.start".into(),
                status: EnumValue::Known(
                    proto::GpuMachineStartStatus::GPU_MACHINE_START_STATUS_READY,
                ),
                actor_id: "system".into(),
                occurred_epoch: 1_764_950_400,
                machine_id: Some("gpu-exclusive-42".into()),
                action_id: Some(7),
                reason: "model_demand".into(),
                cost_estimate_microusd: None,
                ..Default::default()
            })),
            ..Default::default()
        },
        proto::EventEnvelope {
            org_id: "org-acme".into(),
            sequence: 4,
            event: Some(event_envelope::Event::from(proto::GpuMachineRefusedEvent {
                r#type: "gpu.machine.refused".into(),
                status: EnumValue::Known(
                    proto::GpuMachineRefusedStatus::GPU_MACHINE_REFUSED_STATUS_REFUSED,
                ),
                actor_id: "system".into(),
                occurred_epoch: 1_764_950_401,
                machine_id: None,
                action_id: None,
                reason: "gpu_daily_spend_cap".into(),
                cost_estimate_microusd: None,
                ..Default::default()
            })),
            ..Default::default()
        },
        proto::EventEnvelope {
            org_id: "org-acme".into(),
            sequence: 5,
            event: Some(event_envelope::Event::from(proto::DeviceRelayReadyEvent {
                r#type: "device.relay.ready".into(),
                device_id: "dev-target".into(),
                envelope_id: "env-001".into(),
                from_device_id: "dev-sender".into(),
                bot_id: "bot-coding".into(),
                pending_count: 1,
                occurred_epoch: 1_764_950_402,
                ..Default::default()
            })),
            ..Default::default()
        },
    ];

    for env in &cases {
        let wire = roundtrip_binary_and_json(env);
        let msg_view = view::EventEnvelopeView::decode_view(&wire).expect("zero-copy decode_view");
        assert_eq!(msg_view.org_id, env.org_id);
        assert_borrowed_from_wire(msg_view.org_id, &wire, "envelope.org_id");
        assert_eq!(msg_view.sequence, env.sequence);
        assert_eq!(msg_view.to_owned_message().expect("to_owned_message"), *env);
    }
}

#[test]
fn parity_vault_record() {
    let rec = proto::VaultRecord {
        record_id: "note-1".into(),
        kind: "chat_note".into(),
        uri: "eigna://vault/note-1".into(),
        owner_fingerprint: "a".repeat(64),
        ciphertext_sha256: "b".repeat(64),
        envelope: MessageField::some(proto::VaultEnvelope {
            schema: "eigna-envelope-v1".into(),
            suite: "eigna-pq-v1".into(),
            kem: "x25519-mlkem1024".into(),
            aead: "chacha20poly1305".into(),
            sig: "ed25519-mldsa87".into(),
            uri: "eigna://vault/note-1".into(),
            aad: "YWFk".into(),
            ephemeral_x25519_pk: "cGs=".into(),
            mlkem_ct: "Y3Q=".into(),
            nonce: "bm9uY2U=".into(),
            ciphertext: "Y2lwaGVydGV4dA==".into(),
            ed25519_sig: "c2lnMQ==".into(),
            mldsa_sig: "c2lnMg==".into(),
            sender_fingerprint: "a".repeat(64),
            ..Default::default()
        }),
        created_at: "2026-12-05T12:00:00Z".into(),
        updated_at: "2026-12-05T12:01:00Z".into(),
        ..Default::default()
    };

    let wire = roundtrip_binary_and_json(&rec);
    let msg_view = view::VaultRecordView::decode_view(&wire).expect("zero-copy decode_view");
    assert_eq!(msg_view.record_id, "note-1");
    assert_borrowed_from_wire(msg_view.record_id, &wire, "vault.record_id");
    assert_borrowed_from_wire(msg_view.envelope.schema, &wire, "vault.envelope.schema");
    assert_eq!(msg_view.to_owned_message().expect("to_owned_message"), rec);
}

#[test]
fn parity_compute_machine() {
    let machine = proto::ComputeMachine {
        machine_id: "gpu-exclusive-42".into(),
        org_id: "org-acme".into(),
        compute_tenancy: EnumValue::Known(
            proto::ComputeTenancy::COMPUTE_TENANCY_DEDICATED_EXCLUSIVE,
        ),
        max_orgs_per_machine: 1,
        handover_state: EnumValue::Known(proto::HandoverState::HANDOVER_STATE_CREDIT_DEMO),
        gpu_product: "Eigna Dedicated 96G".into(),
        funding_source: "eigna_demo_credit".into(),
        handed_over_at: None,
        created_at: "2026-12-05T12:00:00Z".into(),
        ..Default::default()
    };

    let wire = roundtrip_binary_and_json(&machine);
    let msg_view = view::ComputeMachineView::decode_view(&wire).expect("zero-copy decode_view");
    assert_eq!(msg_view.machine_id, "gpu-exclusive-42");
    assert_borrowed_from_wire(msg_view.machine_id, &wire, "compute.machine_id");
    assert_eq!(msg_view.max_orgs_per_machine, 1);
    assert_eq!(
        msg_view.compute_tenancy,
        EnumValue::Known(proto::ComputeTenancy::COMPUTE_TENANCY_DEDICATED_EXCLUSIVE)
    );
    assert_eq!(
        msg_view.to_owned_message().expect("to_owned_message"),
        machine
    );
}

#[test]
fn parity_auto_learning_evaluate_request() {
    let req = proto::EvaluateAutoLearningRequest {
        model_id: "acme-coding".into(),
        base_version: "v1".into(),
        candidate_version: Some("v2".into()),
        min_observations: Some(5),
        sealed_benchmark: MessageField::some(proto::SealedBenchmarkReport {
            sealed_gate_passed: true,
            baseline_score: 0.75,
            candidate_score: 0.88,
            secret_refusal_rate: 1.0,
            ..Default::default()
        }),
        ..Default::default()
    };

    let wire = roundtrip_binary_and_json(&req);
    let msg_view =
        view::EvaluateAutoLearningRequestView::decode_view(&wire).expect("zero-copy decode_view");
    assert_eq!(msg_view.model_id, "acme-coding");
    assert_borrowed_from_wire(msg_view.model_id, &wire, "auto_learning.model_id");
    assert_eq!(msg_view.base_version, "v1");
    assert!(msg_view.sealed_benchmark.sealed_gate_passed);
    assert_eq!(msg_view.to_owned_message().expect("to_owned_message"), req);
}

#[test]
fn parity_audio_transcription_response() {
    let resp = proto::CreateTranscriptionResponse {
        text: "Hello from Eigna hosted speech.".into(),
        duration_seconds: 8.2,
        model: "eigna-transcribe-v1".into(),
        seconds_billed: 9,
        tier: EnumValue::Known(proto::BillingTier::BILLING_TIER_FREE),
        usage_month: "2026-12".into(),
        remaining_free_seconds: Some(1791),
        ..Default::default()
    };

    let wire = roundtrip_binary_and_json(&resp);
    let msg_view =
        view::CreateTranscriptionResponseView::decode_view(&wire).expect("zero-copy decode_view");
    assert_eq!(msg_view.text, "Hello from Eigna hosted speech.");
    assert_borrowed_from_wire(msg_view.text, &wire, "transcription.text");
    assert_eq!(msg_view.model, "eigna-transcribe-v1");
    assert_eq!(msg_view.seconds_billed, 9);
    assert_eq!(msg_view.remaining_free_seconds, Some(1791));
    assert_eq!(msg_view.to_owned_message().expect("to_owned_message"), resp);
}

#[test]
fn parity_bot_voice_cloud_vm_theme_and_billing() {
    let avatar = proto::GenerateBotAvatarRequest {
        prompt: "Minimalist obsidian emblem".into(),
        ..Default::default()
    };
    let avatar_wire = roundtrip_binary_and_json(&avatar);
    let avatar_view =
        view::GenerateBotAvatarRequestView::decode_view(&avatar_wire).expect("avatar view");
    assert_borrowed_from_wire(avatar_view.prompt, &avatar_wire, "avatar.prompt");
    assert_eq!(
        avatar_view.to_owned_message().expect("to_owned_message"),
        avatar
    );

    let duplex = proto::RunBotDuplexVoiceRequest {
        bot_name: Some("Ops Bot".into()),
        voice_id: Some("eigna-aria".into()),
        language: Some("en".into()),
        messages: vec![proto::DuplexVoiceMessage {
            role: "user".into(),
            content: "Check cluster health.".into(),
            ..Default::default()
        }],
        ..Default::default()
    };
    let duplex_wire = roundtrip_binary_and_json(&duplex);
    let duplex_view =
        view::RunBotDuplexVoiceRequestView::decode_view(&duplex_wire).expect("duplex view");
    assert_borrowed_from_wire(
        duplex_view.messages[0].content,
        &duplex_wire,
        "duplex.messages[0].content",
    );
    assert_eq!(
        duplex_view.to_owned_message().expect("to_owned_message"),
        duplex
    );

    let mut vault_sync = proto::SyncCloudVmVaultRequest {
        bot_id: "bot-ops-1".into(),
        ..Default::default()
    };
    vault_sync
        .secrets
        .insert("API_TOKEN".to_string(), "synthetic-secret".to_string());
    let vault_wire = roundtrip_binary_and_json(&vault_sync);
    let vault_view =
        view::SyncCloudVmVaultRequestView::decode_view(&vault_wire).expect("vault view");
    assert_borrowed_from_wire(vault_view.bot_id, &vault_wire, "vault.bot_id");
    assert_eq!(
        vault_view.secrets.get("API_TOKEN"),
        Some(&"synthetic-secret")
    );
    assert_eq!(
        vault_view.to_owned_message().expect("to_owned_message"),
        vault_sync
    );

    let theme = proto::PutBrandThemeRequest {
        theme: MessageField::some(proto::BrandThemePalette {
            primary: "#0F3D2E".into(),
            accent: "#B08D57".into(),
            bg: "#F6F2EA".into(),
            ..Default::default()
        }),
        ..Default::default()
    };
    let theme_wire = roundtrip_binary_and_json(&theme);
    let theme_view = view::PutBrandThemeRequestView::decode_view(&theme_wire).expect("theme view");
    assert_borrowed_from_wire(theme_view.theme.primary, &theme_wire, "theme.primary");
    assert_eq!(
        theme_view.to_owned_message().expect("to_owned_message"),
        theme
    );

    let checkout = proto::CreateCloudCheckoutRequest {
        plan: "pro".into(),
        email: Some("buyer@example.com".into()),
        company_name: Some("Acme".into()),
        ..Default::default()
    };
    let checkout_wire = roundtrip_binary_and_json(&checkout);
    let checkout_view =
        view::CreateCloudCheckoutRequestView::decode_view(&checkout_wire).expect("checkout view");
    assert_borrowed_from_wire(checkout_view.plan, &checkout_wire, "checkout.plan");
    assert_eq!(
        checkout_view.to_owned_message().expect("to_owned_message"),
        checkout
    );

    let billing_status = proto::GetCloudBillingStatusResponse {
        org_id: "wl-bobby-ventures".into(),
        plan: "enterprise_s".into(),
        display_name: "Enterprise S".into(),
        is_unlimited: false,
        is_trial: true,
        grant_source: Some("partner".into()),
        trial_ends_at: Some("2027-01-07T17:00:00Z".into()),
        trial_days_remaining: Some(30),
        has_stripe_billing: false,
        limits: MessageField::some(proto::CloudPlanLimits {
            max_cloud_vms: 5,
            monthly_vm_hours_cap: 1000,
            sustained_concurrency: 5,
            burst_concurrency: 5,
            rpm_cap: 150,
            monthly_training_gpu_hours_cap: 15,
            price_eur_cents: Some(35_000),
            excl_vat: true,
            allow_included_dedicated_48gb: false,
            ..Default::default()
        }),
        ..Default::default()
    };
    let status_wire = roundtrip_binary_and_json(&billing_status);
    let status_view = view::GetCloudBillingStatusResponseView::decode_view(&status_wire)
        .expect("billing status view");
    assert_borrowed_from_wire(status_view.org_id, &status_wire, "billing_status.org_id");
    assert!(status_view.is_trial);
    assert_eq!(status_view.trial_days_remaining, Some(30));
    assert_eq!(
        status_view.to_owned_message().expect("to_owned_message"),
        billing_status
    );

    let portal_req = proto::CreateCloudBillingPortalSessionRequest {
        return_url: Some("https://app.eigna.ai/billing/cloud".into()),
        ..Default::default()
    };
    let portal_wire = roundtrip_binary_and_json(&portal_req);
    let portal_view = view::CreateCloudBillingPortalSessionRequestView::decode_view(&portal_wire)
        .expect("portal req view");
    assert_eq!(
        portal_view.return_url,
        Some("https://app.eigna.ai/billing/cloud")
    );
    assert_eq!(
        portal_view.to_owned_message().expect("to_owned_message"),
        portal_req
    );

    let vm_list = proto::ListCloudVmsResponse {
        object: "list".into(),
        data: Vec::new(),
        quota: MessageField::some(proto::CloudVmQuota {
            plan: "enterprise_s".into(),
            display_name: "Enterprise S".into(),
            current_vms: 1,
            max_cloud_vms: 5,
            monthly_vm_hours_cap: 1000,
            used_vm_seconds: 600,
            is_trial: true,
            grant_source: Some("partner".into()),
            trial_ends_at: Some("2027-01-07T17:00:00Z".into()),
            trial_days_remaining: Some(30),
            has_stripe_billing: false,
            ..Default::default()
        }),
        ..Default::default()
    };
    let vm_list_wire = roundtrip_binary_and_json(&vm_list);
    let vm_list_view =
        view::ListCloudVmsResponseView::decode_view(&vm_list_wire).expect("vm list view");
    assert!(vm_list_view.quota.is_trial);
    assert_eq!(vm_list_view.quota.trial_days_remaining, Some(30));
    assert_eq!(
        vm_list_view.to_owned_message().expect("to_owned_message"),
        vm_list
    );
}

#[test]
fn parity_plugin_oauth_broker() {
    let providers = proto::ListPluginOauthProvidersResponse {
        providers: vec![proto::PluginOauthProviderInfo {
            slug: EnumValue::Known(proto::PluginOauthProvider::PLUGIN_OAUTH_PROVIDER_GMAIL),
            name: "Gmail".into(),
            configured: true,
            callback_url: "https://api.eigna.ai/v1/plugins/oauth/gmail/callback".into(),
            scopes: vec!["https://www.googleapis.com/auth/gmail.readonly".into()],
            ..Default::default()
        }],
        ..Default::default()
    };
    let providers_wire = roundtrip_binary_and_json(&providers);
    let providers_view = view::ListPluginOauthProvidersResponseView::decode_view(&providers_wire)
        .expect("providers view");
    assert_borrowed_from_wire(
        providers_view.providers[0].callback_url,
        &providers_wire,
        "providers[0].callback_url",
    );
    assert_eq!(
        providers_view.to_owned_message().expect("to_owned_message"),
        providers
    );

    let start_req = proto::StartPluginOauthRequest {
        provider: EnumValue::Known(proto::PluginOauthProvider::PLUGIN_OAUTH_PROVIDER_GITHUB),
        redirect_uri: "http://127.0.0.1:43123/oauth/callback".into(),
        ..Default::default()
    };
    let start_wire = roundtrip_binary_and_json(&start_req);
    let start_view =
        view::StartPluginOauthRequestView::decode_view(&start_wire).expect("start view");
    assert_borrowed_from_wire(start_view.redirect_uri, &start_wire, "start.redirect_uri");
    assert_eq!(
        start_view.to_owned_message().expect("to_owned_message"),
        start_req
    );

    let exchange_resp = proto::ExchangePluginOauthHandoffResponse {
        provider: EnumValue::Known(proto::PluginOauthProvider::PLUGIN_OAUTH_PROVIDER_LINEAR),
        access_token: "lin_oauth_tok_synthetic".into(),
        refresh_token: Some("lin_refresh_tok_synthetic".into()),
        expires_in_secs: Some(3600),
        scope: Some("read write".into()),
        account_label: "ops@acme.example".into(),
        ..Default::default()
    };
    let exchange_wire = roundtrip_binary_and_json(&exchange_resp);
    let exchange_view = view::ExchangePluginOauthHandoffResponseView::decode_view(&exchange_wire)
        .expect("exchange view");
    assert_borrowed_from_wire(
        exchange_view.access_token,
        &exchange_wire,
        "exchange.access_token",
    );
    assert_borrowed_from_wire(
        exchange_view.account_label,
        &exchange_wire,
        "exchange.account_label",
    );
    assert_eq!(
        exchange_view.to_owned_message().expect("to_owned_message"),
        exchange_resp
    );

    let refresh_req = proto::RefreshPluginOauthTokenRequest {
        provider: EnumValue::Known(
            proto::PluginOauthProvider::PLUGIN_OAUTH_PROVIDER_GOOGLE_WORKSPACE,
        ),
        refresh_token: "rt_synthetic_token".into(),
        account_email: Some("ops@acme.example".into()),
        account_label: Some("eigna".into()),
        ..Default::default()
    };
    let refresh_wire = roundtrip_binary_and_json(&refresh_req);
    let refresh_view =
        view::RefreshPluginOauthTokenRequestView::decode_view(&refresh_wire).expect("refresh view");
    assert_borrowed_from_wire(
        refresh_view.refresh_token,
        &refresh_wire,
        "refresh.refresh_token",
    );
    assert_eq!(refresh_view.account_email, Some("ops@acme.example"));
    assert_eq!(refresh_view.account_label, Some("eigna"));
    assert_eq!(
        refresh_view.to_owned_message().expect("to_owned_message"),
        refresh_req
    );
}

#[test]
fn parity_bot_routines_and_runs() {
    let upsert_req = proto::UpsertBotRoutineRequest {
        routine_id: "morning-briefing".into(),
        bot_id: "bot-exec".into(),
        bot_name: Some("Executive Assistant".into()),
        title: "Morning briefing".into(),
        instruction: "Summarize overnight inbox and calendar.".into(),
        cron: Some("0 6 * * *".into()),
        timezone: Some("Europe/Madrid".into()),
        enabled: Some(true),
        run_when_offline: Some(true),
        model: Some("eigna-base".into()),
        ..Default::default()
    };
    let upsert_wire = roundtrip_binary_and_json(&upsert_req);
    let upsert_view =
        view::UpsertBotRoutineRequestView::decode_view(&upsert_wire).expect("upsert routine view");
    assert_borrowed_from_wire(upsert_view.routine_id, &upsert_wire, "upsert.routine_id");
    assert_eq!(upsert_view.timezone, Some("Europe/Madrid"));
    assert_eq!(
        upsert_view.to_owned_message().expect("to_owned_message"),
        upsert_req
    );

    let run_resp = proto::RunBotRoutineResponse {
        run_id: "run-00000001".into(),
        routine_id: "morning-briefing".into(),
        bot_id: "bot-exec".into(),
        bot_name: "Executive Assistant".into(),
        title: "Morning briefing".into(),
        trigger: "manual".into(),
        status: "succeeded".into(),
        model: "eigna-base".into(),
        output: "Inbox triaged.".into(),
        output_preview: "Inbox triaged.".into(),
        duration_ms: 412,
        ran_at: "2026-12-09T05:00:02Z".into(),
        ..Default::default()
    };
    let run_wire = roundtrip_binary_and_json(&run_resp);
    let run_view =
        view::RunBotRoutineResponseView::decode_view(&run_wire).expect("run routine view");
    assert_borrowed_from_wire(run_view.run_id, &run_wire, "run.run_id");
    assert_eq!(run_view.status, "succeeded");
    assert_eq!(
        run_view.to_owned_message().expect("to_owned_message"),
        run_resp
    );
}

#[test]
fn parity_onboarding_base_models_and_creation_start() {
    let catalog = proto::ListOnboardingBaseModelsResponse {
        object: "onboarding_base_models".into(),
        selected_kinds: vec!["coding".into(), "finance".into()],
        recommended_model_id: "org/sample-35b-a3b".into(),
        recommendation_summary: "Best balance of accuracy and single-GPU hourly cost.".into(),
        models: vec![proto::OnboardingBaseModel {
            id: "org/sample-35b-a3b".into(),
            name: "Sample 35B-A3B".into(),
            family: "Sample".into(),
            icon_key: "sample".into(),
            param_billions: 35.0,
            context_tokens: 262_144,
            license: "Apache-2.0".into(),
            modality: "multimodal".into(),
            supported_kinds: vec!["coding".into(), "finance".into()],
            min_run_vram_gb: 24,
            min_train_vram_gb: 80,
            recommended: true,
            recommendation_reason: Some("Best balance on one 80 GB GPU.".into()),
            cost_tier: "standard".into(),
            summary: "Commercial-safe open-weight base model.".into(),
            ..Default::default()
        }],
        ..Default::default()
    };
    let catalog_wire = roundtrip_binary_and_json(&catalog);
    let catalog_view = view::ListOnboardingBaseModelsResponseView::decode_view(&catalog_wire)
        .expect("onboarding base models view");
    assert_borrowed_from_wire(
        catalog_view.recommended_model_id,
        &catalog_wire,
        "catalog.recommended_model_id",
    );
    assert_eq!(catalog_view.models.len(), 1);
    assert!(catalog_view.models[0].recommended);
    assert_eq!(
        catalog_view.to_owned_message().expect("to_owned_message"),
        catalog
    );

    let start_req = proto::StartOnboardingModelCreationRequest {
        request_id: "22222222-2222-4222-8222-222222222222".into(),
        expected_first_visit_revision: 2,
        expected_quote_id: "b".repeat(64),
        model_name: Some("Blue team".into()),
        base_model_id: Some("org/sample-35b-a3b".into()),
        ..Default::default()
    };
    let start_wire = roundtrip_binary_and_json(&start_req);
    let start_view = view::StartOnboardingModelCreationRequestView::decode_view(&start_wire)
        .expect("start creation view");
    assert_eq!(start_view.base_model_id, Some("org/sample-35b-a3b"));
    assert_eq!(
        start_view.to_owned_message().expect("to_owned_message"),
        start_req
    );
}

#[test]
fn parity_create_cloud_vm_request_parent_bot_id() {
    let sub_req = proto::CreateCloudVmRequest {
        bot_id: "subbot-audit-1".into(),
        bot_name: Some("Audit Sub-Bot".into()),
        idle_auto_pause_secs: Some(300),
        parent_bot_id: Some("cw-general".into()),
        ..Default::default()
    };
    let wire = roundtrip_binary_and_json(&sub_req);
    let sub_view =
        view::CreateCloudVmRequestView::decode_view(&wire).expect("create cloud vm view");
    assert_borrowed_from_wire(sub_view.bot_id, &wire, "cloud_vm.bot_id");
    assert_eq!(sub_view.parent_bot_id, Some("cw-general"));
    assert_eq!(
        sub_view.to_owned_message().expect("to_owned_message"),
        sub_req
    );

    let legacy_req = proto::CreateCloudVmRequest {
        bot_id: "cw-general".into(),
        ..Default::default()
    };
    let legacy_wire = roundtrip_binary_and_json(&legacy_req);
    let legacy_view = view::CreateCloudVmRequestView::decode_view(&legacy_wire)
        .expect("legacy create cloud vm view");
    assert_eq!(legacy_view.parent_bot_id, None);
    assert_eq!(
        legacy_view.to_owned_message().expect("to_owned_message"),
        legacy_req
    );
}

#[test]
fn parity_model_summary_hardware_telemetry() {
    let summary = proto::ModelSummary {
        id: "eigna-edel-mm-ncm-v1".into(),
        object: "model".into(),
        created: 0,
        owned_by: "eigna-recursive".into(),
        readiness: Some("ready".into()),
        hardware: MessageField::some(proto::ModelHardwareTelemetry {
            gpu_name: "NVIDIA GB10 (DGX Spark)".into(),
            machine_id: "eigna-node-spark-01".into(),
            vram_used_gb: Some(15.3),
            vram_total_gb: Some(128.0),
            precision: "BF16".into(),
            bits_per_weight: 16.0,
            quantization: "bf16".into(),
            ..Default::default()
        }),
        base_models: vec!["Gemma-4-E4B".into(), "TimesFM-2.5".into()],
        ..Default::default()
    };
    let wire = roundtrip_binary_and_json(&summary);
    let summary_view = view::ModelSummaryView::decode_view(&wire).expect("model summary view");
    assert_borrowed_from_wire(summary_view.id, &wire, "model.id");
    assert_eq!(summary_view.hardware.gpu_name, "NVIDIA GB10 (DGX Spark)");
    assert_eq!(summary_view.hardware.machine_id, "eigna-node-spark-01");
    assert_eq!(summary_view.hardware.vram_used_gb, Some(15.3));
    assert_eq!(summary_view.hardware.vram_total_gb, Some(128.0));
    assert_eq!(summary_view.hardware.precision, "BF16");
    assert_eq!(summary_view.hardware.bits_per_weight, 16.0);
    assert_eq!(summary_view.hardware.quantization, "bf16");
    assert_eq!(
        summary_view.base_models.iter().copied().collect::<Vec<_>>(),
        vec!["Gemma-4-E4B", "TimesFM-2.5"]
    );
    assert_eq!(
        summary_view.to_owned_message().expect("to_owned_message"),
        summary
    );
}

#[test]
fn recorded_learning_status() {
    let status: proto::GetAutoLearningStatusResponse =
        serde_json::from_str(include_str!("../../fixtures/auto_learning_status.json")).unwrap();
    assert_eq!(status.private_only_count, 5);
    assert_eq!(status.current_version, "v1");
    roundtrip_binary_and_json(&status);
}
