"""Unit tests for EignaClient, AsyncEignaClient, EignaRealtimeClient, and generated models."""

from __future__ import annotations

import json
import unittest

from eigna_sdk import (
    DEFAULT_BASE_URL,
    DEFAULT_WS_URL,
    EignaApiError,
    EignaClient,
    HttpResponse,
    build_subscribe_frame,
    proto_models,
    resolve_operation_path,
    rest_models,
)


class TestEignaSdk(unittest.TestCase):
    def test_default_endpoints(self) -> None:
        client = EignaClient()
        self.assertEqual(client.base_url, DEFAULT_BASE_URL)
        self.assertEqual(client.base_url, "https://api.eigna.ai")
        self.assertEqual(client.ws_url, DEFAULT_WS_URL)
        self.assertEqual(client.ws_url, "wss://api.eigna.ai/v1/ws")

    def test_retries_503_with_stable_idempotency_key_and_auth_headers(self) -> None:
        attempts: list[dict[str, str]] = []

        def fake_transport(
            method: str, url: str, headers: dict[str, str], body: bytes | None
        ) -> HttpResponse:
            attempts.append(headers)
            if len(attempts) == 1:
                return HttpResponse(
                    status_code=503,
                    text=json.dumps({"code": "unavailable", "message": "try again"}),
                )
            return HttpResponse(
                status_code=200,
                text=json.dumps({"id": "chatcmpl_py_1", "object": "chat.completion"}),
            )

        client = EignaClient(
            api_key="eigna_py_secret",
            pq_auth_header="eigna-pq-pop-v1 proof=retry",
            max_retries=2,
            retry_base_delay=0.001,
            transport=fake_transport,
        )

        res = client.operations.create_chat_completion(
            json_body={
                "model": "eigna://org/org-acme/model/acme-coding",
                "messages": [{"role": "user", "content": "Hello"}],
            }
        )
        self.assertEqual(res["id"], "chatcmpl_py_1")
        self.assertEqual(len(attempts), 2)
        self.assertEqual(attempts[0]["Authorization"], "Bearer eigna_py_secret")
        self.assertEqual(attempts[0]["X-Eigna-PQ-Auth"], "eigna-pq-pop-v1 proof=retry")
        self.assertIn("Idempotency-Key", attempts[0])
        self.assertEqual(attempts[0]["Idempotency-Key"], attempts[1]["Idempotency-Key"])

    def test_does_not_retry_400_and_raises_api_error(self) -> None:
        calls = 0

        def fake_transport(
            method: str, url: str, headers: dict[str, str], body: bytes | None
        ) -> HttpResponse:
            nonlocal calls
            calls += 1
            return HttpResponse(
                status_code=400,
                text=json.dumps({"error": {"code": "invalid_request", "message": "bad payload"}}),
            )

        client = EignaClient(
            max_retries=3,
            retry_base_delay=0.001,
            transport=fake_transport,
        )
        with self.assertRaises(EignaApiError) as ctx:
            client.operations.create_chat_completion(json_body={})

        self.assertEqual(ctx.exception.status, 400)
        self.assertEqual(ctx.exception.code, "invalid_request")
        self.assertEqual(ctx.exception.message, "bad payload")
        self.assertEqual(calls, 1)

    def test_path_parameter_encoding_and_dot_segment_rejection(self) -> None:
        with self.assertRaises(ValueError):
            resolve_operation_path("/v1/devices/{device_id}", {"device_id": ".."})
        with self.assertRaises(ValueError):
            resolve_operation_path("/v1/devices/{device_id}", {"device_id": "."})
        with self.assertRaises(ValueError):
            resolve_operation_path("/v1/devices/{device_id}", {})
        self.assertEqual(
            resolve_operation_path("/v1/devices/{device_id}/relay", {"device_id": "dev/1?x=2"}),
            "/v1/devices/dev%2F1%3Fx%3D2/relay",
        )

    def test_generated_rest_and_proto_models_roundtrip(self) -> None:
        health = rest_models.HealthCheckResponse.from_dict({"status": "ok"})
        self.assertEqual(health.to_dict(), {"status": "ok"})

        req = proto_models.CreateChatCompletionRequest(
            model="eigna://org/org-acme/model/acme-coding",
            messages=[proto_models.ChatMessage(role="user", content="Ping")],
            stream=True,
        )
        as_dict = req.to_dict()
        self.assertEqual(as_dict["model"], "eigna://org/org-acme/model/acme-coding")
        self.assertEqual(as_dict["messages"][0]["content"], "Ping")

        envelope = proto_models.EventEnvelope(
            org_id="org-acme",
            sequence=7,
            token=proto_models.TokenEvent(
                type="token",
                request_id="req-1",
                model="acme-coding",
                delta="Hello",
            ),
        )
        env_dict = envelope.to_dict()
        self.assertEqual(env_dict["org_id"], "org-acme")
        self.assertEqual(env_dict["sequence"], 7)
        self.assertEqual(env_dict["token"]["delta"], "Hello")

        frame = json.loads(
            build_subscribe_frame(["organization.events.token"], last_sequence=7)
        )
        self.assertEqual(frame["type"], "session.subscribe")
        self.assertEqual(frame["channels"], ["organization.events.token"])
        self.assertEqual(frame["last_sequence"], 7)

    def test_create_cloud_vm_request_preserves_optional_parent_bot_id(self) -> None:
        legacy_rest = rest_models.CreateCloudVmRequest.from_dict({"bot_id": "cw-general"})
        self.assertEqual(legacy_rest.bot_id, "cw-general")
        self.assertIsNone(legacy_rest.parent_bot_id)
        self.assertNotIn("parent_bot_id", legacy_rest.to_dict())

        sub_rest = rest_models.CreateCloudVmRequest.from_dict(
            {"bot_id": "subbot-audit-1", "parent_bot_id": "cw-general"}
        )
        self.assertEqual(sub_rest.bot_id, "subbot-audit-1")
        self.assertEqual(sub_rest.parent_bot_id, "cw-general")
        self.assertEqual(
            sub_rest.to_dict(),
            {"bot_id": "subbot-audit-1", "parent_bot_id": "cw-general"},
        )

        sub_proto = proto_models.CreateCloudVmRequest.from_dict(
            {"bot_id": "subbot-audit-1", "parent_bot_id": "cw-general", "bot_name": "Audit"}
        )
        self.assertEqual(sub_proto.parent_bot_id, "cw-general")
        self.assertEqual(sub_proto.to_dict()["parent_bot_id"], "cw-general")

        legacy_proto = proto_models.CreateCloudVmRequest(bot_id="cw-general")
        self.assertIsNone(legacy_proto.parent_bot_id)
        self.assertNotIn("parent_bot_id", legacy_proto.to_dict())

    def test_model_summary_preserves_optional_hardware_telemetry(self) -> None:
        hw_payload = {
            "gpu_name": "NVIDIA GB10 (DGX Spark)",
            "machine_id": "eigna-node-spark-01",
            "vram_used_gb": 15.3,
            "vram_total_gb": 128.0,
            "precision": "BF16",
            "bits_per_weight": 16.0,
            "quantization": "bf16",
        }
        rest_summary = rest_models.ModelSummary.from_dict(
            {
                "id": "eigna-edel-mm-ncm-v1",
                "object": "model",
                "created": 0,
                "owned_by": "eigna-recursive",
                "hardware": hw_payload,
                "base_models": ["Gemma-4-E4B", "TimesFM-2.5"],
            }
        )
        assert rest_summary.hardware is not None
        rest_hw = rest_models.ModelHardwareTelemetry.from_dict(rest_summary.hardware)
        self.assertEqual(rest_hw.gpu_name, "NVIDIA GB10 (DGX Spark)")
        self.assertEqual(rest_hw.machine_id, "eigna-node-spark-01")
        self.assertEqual(rest_hw.vram_used_gb, 15.3)
        self.assertEqual(rest_hw.vram_total_gb, 128.0)
        self.assertEqual(rest_hw.precision, "BF16")
        self.assertEqual(rest_hw.bits_per_weight, 16.0)
        self.assertEqual(rest_hw.quantization, "bf16")
        self.assertEqual(rest_summary.base_models, ["Gemma-4-E4B", "TimesFM-2.5"])

        proto_summary = proto_models.ModelSummary.from_dict(
            {
                "id": "eigna-edel-mm-ncm-v1",
                "object": "model",
                "created": 0,
                "owned_by": "eigna-recursive",
                "hardware": hw_payload,
                "base_models": ["Gemma-4-E4B", "TimesFM-2.5"],
            }
        )
        assert proto_summary.hardware is not None
        proto_hw = proto_models.ModelHardwareTelemetry.from_dict(proto_summary.hardware)
        self.assertEqual(proto_hw.precision, "BF16")
        self.assertEqual(proto_summary.to_dict()["hardware"]["machine_id"], "eigna-node-spark-01")
        self.assertEqual(proto_summary.base_models, ["Gemma-4-E4B", "TimesFM-2.5"])
        self.assertEqual(
            proto_summary.to_dict()["base_models"],
            ["Gemma-4-E4B", "TimesFM-2.5"],
        )


if __name__ == "__main__":
    unittest.main()
