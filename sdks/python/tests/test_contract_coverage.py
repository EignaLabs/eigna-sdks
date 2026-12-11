"""Contract coverage unit tests for eigna-sdk (100% REST, AsyncAPI, and Protobuf)."""

from __future__ import annotations

import json
import re
import unittest
import urllib.parse
from pathlib import Path
from typing import Any

from eigna_sdk import (
    ASYNCAPI_CHANNELS,
    OPENAPI_OPERATION_SPECS,
    AsyncEignaClient,
    EignaClient,
    HttpResponse,
    proto_models,
    resolve_operation_path,
    rest_models,
)

CONTRACTS_DIR = Path(__file__).resolve().parents[3] / "contracts"
HTTP_METHODS = ("get", "post", "put", "patch", "delete")
MUTATING_METHODS = frozenset({"POST", "PUT", "PATCH", "DELETE"})


def _to_snake(name: str) -> str:
    s = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", name)
    s = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1_\2", s)
    return re.sub(r"[^a-zA-Z0-9]+", "_", s).strip("_").lower()


class TestContractCoverage(unittest.IsolatedAsyncioTestCase):
    def test_recorded_learning_status(self):
        record = CONTRACTS_DIR.parent / "sdks/fixtures/auto_learning_status.json"
        status = rest_models.GetAutoLearningStatusResponse.from_dict(json.loads(record.read_text()))
        self.assertEqual(status.private_only_count, 5)
        self.assertEqual(status.current_version, "v1")

    def test_covers_all_255_schemas_and_17_proto_files(self) -> None:
        openapi = json.loads(
            (CONTRACTS_DIR / "eigna-public-rest.openapi.json").read_text(
                encoding="utf-8"
            )
        )
        spec_schemas = tuple(sorted(openapi["components"]["schemas"].keys()))
        self.assertEqual(len(spec_schemas), 256)
        self.assertEqual(rest_models.OPENAPI_SCHEMA_NAMES, spec_schemas)

        proto_files = sorted(
            f"eigna/v1/{p.name}"
            for p in (CONTRACTS_DIR / "proto" / "eigna" / "v1").glob("*.proto")
        )
        self.assertEqual(len(proto_files), 17)
        self.assertEqual(list(proto_models.PROTO_FILES), proto_files)
        self.assertGreater(len(proto_models.PROTO_MESSAGE_NAMES), 220)
        self.assertGreater(len(proto_models.PROTO_ENUM_NAMES), 17)

        vault_sync = proto_models.SyncCloudVmVaultRequest(
            bot_id="bot-ops-1",
            secrets={"API_KEY": "synthetic"},
        )
        self.assertEqual(
            vault_sync.to_dict(),
            {"bot_id": "bot-ops-1", "secrets": {"API_KEY": "synthetic"}},
        )

        oauth_start = proto_models.StartPluginOauthRequest(
            provider=proto_models.PluginOauthProvider.PLUGIN_OAUTH_PROVIDER_GOOGLE_WORKSPACE,
            redirect_uri="http://127.0.0.1:43123/oauth/callback",
            account_label="eigna",
        )
        self.assertEqual(
            oauth_start.to_dict(),
            {
                "provider": int(
                    proto_models.PluginOauthProvider.PLUGIN_OAUTH_PROVIDER_GOOGLE_WORKSPACE
                ),
                "redirect_uri": "http://127.0.0.1:43123/oauth/callback",
                "account_label": "eigna",
            },
        )

        routine_req = proto_models.UpsertBotRoutineRequest(
            routine_id="morning-briefing",
            bot_id="bot-exec",
            title="Morning briefing",
            instruction="Summarize inbox and calendar.",
            cron="0 6 * * *",
            timezone="Europe/Madrid",
        )
        self.assertEqual(routine_req.to_dict()["timezone"], "Europe/Madrid")

        portal_req = proto_models.CreateCloudBillingPortalSessionRequest(
            return_url="https://app.eigna.ai/billing/cloud",
        )
        self.assertEqual(
            portal_req.to_dict(),
            {"return_url": "https://app.eigna.ai/billing/cloud"},
        )

        vm_quota = proto_models.CloudVmQuota(
            plan="enterprise_s",
            display_name="Enterprise S",
            current_vms=1,
            max_cloud_vms=5,
            monthly_vm_hours_cap=1000,
            used_vm_seconds=600,
            is_trial=True,
            grant_source="partner",
            trial_ends_at="2027-01-07T17:00:00Z",
            trial_days_remaining=30,
            has_stripe_billing=False,
        )
        self.assertEqual(vm_quota.to_dict()["is_trial"], True)
        self.assertEqual(vm_quota.to_dict()["trial_days_remaining"], 30)

        onboarding_start = proto_models.StartOnboardingModelCreationRequest(
            request_id="22222222-2222-4222-8222-222222222222",
            expected_first_visit_revision=2,
            expected_quote_id="b" * 64,
            model_name="Blue team",
            base_model_id="Qwen/Qwen4-35B-A3B",
        )
        self.assertEqual(
            onboarding_start.to_dict()["base_model_id"], "Qwen/Qwen4-35B-A3B"
        )

    def test_covers_and_mock_invokes_all_83_rest_operations_sync(self) -> None:
        openapi = json.loads(
            (CONTRACTS_DIR / "eigna-public-rest.openapi.json").read_text(
                encoding="utf-8"
            )
        )
        spec_ops: list[tuple[str, str, str, bool]] = []
        for path_template, path_item in openapi["paths"].items():
            for method in HTTP_METHODS:
                op = path_item.get(method)
                if isinstance(op, dict) and op.get("operationId"):
                    spec_ops.append(
                        (
                            str(op["operationId"]),
                            method.upper(),
                            path_template,
                            "requestBody" in op,
                        )
                    )

        self.assertEqual(len(spec_ops), 83)
        self.assertEqual(len(OPENAPI_OPERATION_SPECS), 83)
        for required_op in (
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
        ):
            self.assertIn(required_op, OPENAPI_OPERATION_SPECS)
        missing = [op_id for op_id, _, _, _ in spec_ops if op_id not in OPENAPI_OPERATION_SPECS]
        self.assertEqual(missing, [])

        recorded: list[tuple[str, str, dict[str, str], bytes | None]] = []

        def fake_transport(
            method: str, url: str, headers: dict[str, str], body: bytes | None
        ) -> HttpResponse:
            recorded.append((method, url, headers, body))
            parsed = urllib.parse.urlsplit(url)
            return HttpResponse(
                status_code=200,
                text=json.dumps({"ok": True, "method": method, "path": parsed.path}),
            )

        client = EignaClient(
            bearer_token="py_contract_token",
            pq_auth_header="eigna-pq-pop-v1 proof=py",
            max_retries=0,
            transport=fake_transport,
        )

        for op_id, method, path_template, has_body in spec_ops:
            method_name = _to_snake(op_id)
            fn = getattr(client.operations, method_name)
            path_params = {
                key: f"test_{key}" for key in re.findall(r"\{([^}]+)\}", path_template)
            }
            expected_path = resolve_operation_path(path_template, path_params)
            res = fn(
                path_params=path_params,
                params={"contractTest": "1"},
                json_body={"sample": op_id} if has_body else None,
            )
            self.assertTrue(res["ok"])
            self.assertEqual(res["method"], method)
            self.assertEqual(res["path"], expected_path)

            req_method, req_url, req_headers, req_body = recorded[-1]
            self.assertEqual(req_method, method)
            self.assertIn("contractTest=1", req_url)
            self.assertEqual(req_headers["Authorization"], "Bearer py_contract_token")
            self.assertEqual(req_headers["X-Eigna-PQ-Auth"], "eigna-pq-pop-v1 proof=py")
            if method in MUTATING_METHODS:
                self.assertIn("Idempotency-Key", req_headers)
            if has_body:
                self.assertEqual(json.loads(req_body.decode("utf-8")), {"sample": op_id})

        self.assertEqual(len(recorded), 83)

    async def test_covers_and_mock_invokes_all_83_rest_operations_async(self) -> None:
        recorded: list[str] = []

        async def fake_async_transport(
            method: str, url: str, headers: dict[str, str], body: bytes | None
        ) -> HttpResponse:
            recorded.append(f"{method} {urllib.parse.urlsplit(url).path}")
            return HttpResponse(status_code=200, text='{"ok": true}')

        async with AsyncEignaClient(
            bearer_token="py_async_token",
            max_retries=0,
            transport=fake_async_transport,
        ) as client:
            for op_id, spec in OPENAPI_OPERATION_SPECS.items():
                path_params = {p: f"test_{p}" for p in spec.path_params}
                res = await client.call_operation(
                    op_id,
                    path_params=path_params,
                    json_body={"sample": op_id} if spec.has_body else None,
                )
                self.assertTrue(res["ok"])

        self.assertEqual(len(recorded), 83)

    async def test_covers_and_mock_subscribes_all_15_asyncapi_channels(self) -> None:
        asyncapi = json.loads(
            (CONTRACTS_DIR / "eigna-realtime.asyncapi.json").read_text(encoding="utf-8")
        )
        spec_channels = sorted(asyncapi["channels"].keys())
        self.assertEqual(len(spec_channels), 15)
        self.assertEqual(list(ASYNCAPI_CHANNELS), spec_channels)

        sent: list[str] = []
        connected_headers: list[dict[str, str]] = []

        class FakeWs:
            async def send(self, payload: str) -> None:
                sent.append(payload)

            async def recv(self) -> str:
                last = json.loads(sent[-1])
                return json.dumps(
                    {
                        "type": "session.subscribed",
                        "org_id": "org-acme",
                        "channels": last["channels"],
                        "current_sequence": len(sent),
                    }
                )

            async def close(self) -> None:
                return None

        async def fake_connect(url: str, **kwargs: Any) -> FakeWs:
            self.assertEqual(url, "wss://api.eigna.ai/v1/ws")
            connected_headers.append(kwargs.get("additional_headers", {}))
            return FakeWs()

        client = EignaClient(
            bearer_token="py_ws_token",
            pq_auth_header="eigna-pq-pop-v1 proof=ws",
        )
        rt = client.realtime(connect_fn=fake_connect)
        await rt.connect()
        self.assertEqual(connected_headers[0]["Authorization"], "Bearer py_ws_token")
        self.assertEqual(
            connected_headers[0]["X-Eigna-PQ-Auth"], "eigna-pq-pop-v1 proof=ws"
        )

        for ch in spec_channels:
            helper = getattr(rt.channels, f"subscribe_{_to_snake(ch)}")
            await helper(last_sequence=3)
            ack = await rt.receive()
            self.assertEqual(ack["type"], "session.subscribed")
            self.assertEqual(ack["channels"], [ch])

        await rt.close()
        self.assertEqual(len(sent), 15)


if __name__ == "__main__":
    unittest.main()
