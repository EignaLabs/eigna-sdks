#!/usr/bin/env python3
"""Deterministic, zero-dependency local Python generator from pinned Eigna contracts.

Reads:
  - contracts/eigna-public-rest.openapi.json -> sdks/python/src/eigna_sdk/generated/rest_models.py
  - contracts/eigna-public-rest.openapi.json -> sdks/python/src/eigna_sdk/generated/rest_operations.py
  - contracts/eigna-realtime.asyncapi.json +
    contracts/eigna-realtime-contract.json   -> sdks/python/src/eigna_sdk/generated/asyncapi_channels.py
  - contracts/proto/eigna/v1/*.proto         -> sdks/python/src/eigna_sdk/generated/proto_models.py
"""

from __future__ import annotations

import json
import keyword
import re
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
CONTRACTS_DIR = ROOT / "contracts"
PROTO_V1_DIR = CONTRACTS_DIR / "proto" / "eigna" / "v1"
OUT_DIR = ROOT / "sdks" / "python" / "src" / "eigna_sdk" / "generated"

PROTO_SCALAR_MAP: dict[str, tuple[str, str]] = {
    "string": ("str", '""'),
    "bytes": ("bytes", 'b""'),
    "bool": ("bool", "False"),
    "int32": ("int", "0"),
    "int64": ("int", "0"),
    "uint32": ("int", "0"),
    "uint64": ("int", "0"),
    "sint32": ("int", "0"),
    "sint64": ("int", "0"),
    "fixed32": ("int", "0"),
    "fixed64": ("int", "0"),
    "sfixed32": ("int", "0"),
    "sfixed64": ("int", "0"),
    "float": ("float", "0.0"),
    "double": ("float", "0.0"),
}


def _safe_field_name(name: str) -> str:
    clean = re.sub(r"[^a-zA-Z0-9_]", "_", name)
    if not clean or clean[0].isdigit():
        clean = f"f_{clean}"
    if keyword.iskeyword(clean) or clean in {"from_dict", "to_dict"}:
        clean = f"{clean}_"
    return clean


def _to_snake(name: str) -> str:
    s = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", name)
    s = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1_\2", s)
    s = re.sub(r"[^a-zA-Z0-9]+", "_", s).strip("_").lower()
    if keyword.iskeyword(s):
        s = f"{s}_"
    return s


def _safe_enum_member(value: str) -> str:
    member = re.sub(r"[^a-zA-Z0-9]+", "_", value).strip("_").upper()
    if not member or member[0].isdigit():
        member = f"VALUE_{member}"
    if keyword.iskeyword(member):
        member = f"{member}_"
    return member


def _schema_to_py_type(schema: dict[str, Any], known: set[str]) -> str:
    if not isinstance(schema, dict):
        return "Any"
    if "$ref" in schema:
        ref_name = schema["$ref"].split("/")[-1]
        return ref_name if ref_name in known else "Any"
    if "anyOf" in schema:
        parts: list[str] = []
        nullable = False
        for item in schema["anyOf"]:
            if isinstance(item, dict) and item.get("type") == "null":
                nullable = True
            else:
                parts.append(_schema_to_py_type(item, known))
        unique = list(dict.fromkeys(parts)) or ["Any"]
        base = " | ".join(unique)
        return f"{base} | None" if nullable else base
    if "oneOf" in schema:
        parts = [_schema_to_py_type(item, known) for item in schema["oneOf"]]
        return " | ".join(dict.fromkeys(parts)) or "Any"
    if "enum" in schema:
        vals = [v for v in schema["enum"] if isinstance(v, (str, int, bool))]
        if vals:
            return f"Literal[{', '.join(repr(v) for v in vals)}]"
        return "Any"

    t = schema.get("type")
    if isinstance(t, list):
        non_null = [x for x in t if x != "null"]
        nullable = "null" in t
        inner = (
            _schema_to_py_type({**schema, "type": non_null[0]}, known)
            if non_null
            else "Any"
        )
        return f"{inner} | None" if nullable else inner
    if t == "string":
        return "str"
    if t == "integer":
        return "int"
    if t == "number":
        return "float"
    if t == "boolean":
        return "bool"
    if t == "array":
        items = schema.get("items", {})
        return f"list[{_schema_to_py_type(items, known)}]"
    if t == "object":
        addl = schema.get("additionalProperties")
        if isinstance(addl, dict):
            return f"dict[str, {_schema_to_py_type(addl, known)}]"
        return "dict[str, Any]"
    return "Any"


def generate_rest_models() -> int:
    spec = json.loads(
        (CONTRACTS_DIR / "eigna-public-rest.openapi.json").read_text(encoding="utf-8")
    )
    schemas: dict[str, Any] = spec.get("components", {}).get("schemas", {})
    names = sorted(schemas.keys())
    known = set(names)

    lines: list[str] = [
        '"""Auto-generated stdlib dataclasses and enums from contracts/eigna-public-rest.openapi.json.',
        "",
        "Do not edit by hand. Regenerate with `python3 scripts/generate-python-contracts.py`.",
        '"""',
        "",
        "from __future__ import annotations",
        "",
        "from dataclasses import dataclass, fields",
        "from enum import Enum",
        "from typing import Any, Literal",
        "",
        "",
        "def _model_to_dict(instance: Any, wire_map: dict[str, str]) -> dict[str, Any]:",
        "    out: dict[str, Any] = {}",
        "    for f in fields(instance):",
        "        val = getattr(instance, f.name)",
        "        if val is None:",
        "            continue",
        "        key = wire_map.get(f.name, f.name)",
        "        if isinstance(val, Enum):",
        "            out[key] = val.value",
        "        elif hasattr(val, 'to_dict'):",
        "            out[key] = val.to_dict()",
        "        elif isinstance(val, list):",
        "            out[key] = [",
        "                item.to_dict() if hasattr(item, 'to_dict') else (item.value if isinstance(item, Enum) else item)",
        "                for item in val",
        "            ]",
        "        else:",
        "            out[key] = val",
        "    return out",
        "",
    ]

    for name in names:
        schema = schemas[name]
        if not isinstance(schema, dict):
            continue

        if "enum" in schema and isinstance(schema["enum"], list):
            lines.append(f"class {name}(str, Enum):")
            for val in schema["enum"]:
                member = _safe_enum_member(str(val))
                lines.append(f"    {member} = {val!r}")
            lines.append("")
            continue

        if schema.get("type") == "object" or "properties" in schema:
            props: dict[str, Any] = schema.get("properties", {})
            required = set(schema.get("required", []))
            lines.append("@dataclass")
            lines.append(f"class {name}:")
            if not props:
                lines.append("    def to_dict(self) -> dict[str, Any]:")
                lines.append("        return {}")
                lines.append("")
                lines.append("    @classmethod")
                lines.append(f"    def from_dict(cls, data: dict[str, Any]) -> {name}:")
                lines.append("        return cls()")
                lines.append("")
                continue

            req_entries: list[tuple[str, str, str]] = []
            opt_entries: list[tuple[str, str, str]] = []
            wire_map: dict[str, str] = {}

            for prop_name, prop_schema in props.items():
                py_name = _safe_field_name(prop_name)
                py_type = _schema_to_py_type(prop_schema, known)
                if py_name != prop_name:
                    wire_map[py_name] = prop_name
                if prop_name in required:
                    req_entries.append((py_name, prop_name, py_type))
                else:
                    opt_type = py_type if py_type.endswith("| None") else f"{py_type} | None"
                    opt_entries.append((py_name, prop_name, opt_type))

            for py_name, _wire, py_type in req_entries:
                lines.append(f"    {py_name}: {py_type}")
            for py_name, _wire, opt_type in opt_entries:
                lines.append(f"    {py_name}: {opt_type} = None")

            lines.append("")
            lines.append(f"    _WIRE_MAP = {wire_map!r}")
            lines.append("")
            lines.append("    def to_dict(self) -> dict[str, Any]:")
            lines.append("        return _model_to_dict(self, self._WIRE_MAP)")
            lines.append("")
            lines.append("    @classmethod")
            lines.append(f"    def from_dict(cls, data: dict[str, Any]) -> {name}:")
            lines.append("        kwargs: dict[str, Any] = {}")
            for py_name, wire_name, _ in req_entries + opt_entries:
                lines.append(f"        if {wire_name!r} in data:")
                lines.append(f"            kwargs[{py_name!r}] = data[{wire_name!r}]")
            lines.append("        return cls(**kwargs)")
            lines.append("")
            continue

        py_type = _schema_to_py_type(schema, known)
        lines.append(f"{name} = {py_type}")
        lines.append("")

    lines.append("OPENAPI_SCHEMA_NAMES: tuple[str, ...] = (")
    for name in names:
        lines.append(f"    {name!r},")
    lines.append(")")
    lines.append("")

    paths = spec.get("paths", {})
    lines.append("OPENAPI_OPERATIONS: dict[str, tuple[str, str]] = {")
    for path_str, path_item in paths.items():
        if not isinstance(path_item, dict):
            continue
        for method in ("get", "post", "put", "patch", "delete"):
            op = path_item.get(method)
            if isinstance(op, dict) and op.get("operationId"):
                op_id = op["operationId"]
                lines.append(f'    "{op_id}": ("{method.upper()}", "{path_str}"),')
    lines.append("}")
    lines.append("")

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "rest_models.py").write_text("\n".join(lines), encoding="utf-8")
    return len(names)


def generate_rest_operations() -> int:
    spec = json.loads(
        (CONTRACTS_DIR / "eigna-public-rest.openapi.json").read_text(encoding="utf-8")
    )
    ops: list[dict[str, Any]] = []
    for path_str, path_item in spec.get("paths", {}).items():
        if not isinstance(path_item, dict):
            continue
        for method in ("get", "post", "put", "patch", "delete"):
            op = path_item.get(method)
            if not isinstance(op, dict) or not op.get("operationId"):
                continue
            op_id = str(op["operationId"])
            path_params = re.findall(r"\{([^}]+)\}", path_str)
            ops.append(
                {
                    "operation_id": op_id,
                    "method_name": _to_snake(op_id),
                    "method": method.upper(),
                    "path": path_str,
                    "path_params": path_params,
                    "has_body": bool(op.get("requestBody")),
                }
            )

    lines: list[str] = [
        '"""Auto-generated OpenAPI operation bindings from contracts/eigna-public-rest.openapi.json.',
        "",
        "Do not edit by hand. Regenerate with `python3 scripts/generate-python-contracts.py`.",
        '"""',
        "",
        "from __future__ import annotations",
        "",
        "import re",
        "import urllib.parse",
        "from dataclasses import dataclass",
        "from typing import Any",
        "",
        "",
        "@dataclass(frozen=True)",
        "class OpenApiOperationSpec:",
        "    operation_id: str",
        "    method_name: str",
        "    method: str",
        "    path: str",
        "    path_params: tuple[str, ...]",
        "    has_body: bool",
        "",
        "",
        "OPENAPI_OPERATION_SPECS: dict[str, OpenApiOperationSpec] = {",
    ]

    for op in ops:
        params_tuple = ", ".join(repr(p) for p in op["path_params"])
        if len(op["path_params"]) == 1:
            params_tuple += ","
        lines.append(
            f'    "{op["operation_id"]}": OpenApiOperationSpec('
            f'operation_id="{op["operation_id"]}", '
            f'method_name="{op["method_name"]}", '
            f'method="{op["method"]}", '
            f'path="{op["path"]}", '
            f"path_params=({params_tuple}), "
            f'has_body={op["has_body"]}),'
        )

    lines.extend(
        [
            "}",
            "",
            "",
            "def resolve_operation_path(",
            "    template: str, path_params: dict[str, Any] | None = None",
            ") -> str:",
            "    params = path_params or {}",
            "",
            "    def _replace(match: re.Match[str]) -> str:",
            "        key = match.group(1)",
            "        if key not in params or params[key] is None:",
            '            raise ValueError(f"Missing required path parameter: {key}")',
            "        raw = str(params[key])",
            '        if not raw or raw in {".", ".."}:',
            '            raise ValueError(f"Invalid path parameter: {key}")',
            '        return urllib.parse.quote(raw, safe="")',
            "",
            '    return re.sub(r"\\{([^}]+)\\}", _replace, template)',
            "",
            "",
            "class SyncOperationsApi:",
            '    """Auto-generated synchronous methods for every OpenAPI operation."""',
            "",
            "    def __init__(self, client: Any) -> None:",
            "        self._client = client",
            "",
            "    def call(",
            "        self,",
            "        operation_id: str,",
            "        *,",
            "        path_params: dict[str, Any] | None = None,",
            "        params: dict[str, Any] | None = None,",
            "        json_body: Any = None,",
            "        headers: dict[str, str] | None = None,",
            "        idempotency_key: str | None = None,",
            "    ) -> Any:",
            "        spec = OPENAPI_OPERATION_SPECS[operation_id]",
            "        resolved = resolve_operation_path(spec.path, path_params)",
            "        return self._client.request(",
            "            spec.method,",
            "            resolved,",
            "            json_body=json_body,",
            "            params=params,",
            "            headers=headers,",
            "            idempotency_key=idempotency_key,",
            "        )",
            "",
        ]
    )

    for op in ops:
        lines.extend(
            [
                f"    def {op['method_name']}(",
                "        self,",
                "        *,",
                "        path_params: dict[str, Any] | None = None,",
                "        params: dict[str, Any] | None = None,",
                "        json_body: Any = None,",
                "        headers: dict[str, str] | None = None,",
                "        idempotency_key: str | None = None,",
                "    ) -> Any:",
                "        return self.call(",
                f'            "{op["operation_id"]}",',
                "            path_params=path_params,",
                "            params=params,",
                "            json_body=json_body,",
                "            headers=headers,",
                "            idempotency_key=idempotency_key,",
                "        )",
                "",
            ]
        )

    lines.extend(
        [
            "class AsyncOperationsApi:",
            '    """Auto-generated async methods for every OpenAPI operation."""',
            "",
            "    def __init__(self, client: Any) -> None:",
            "        self._client = client",
            "",
            "    async def call(",
            "        self,",
            "        operation_id: str,",
            "        *,",
            "        path_params: dict[str, Any] | None = None,",
            "        params: dict[str, Any] | None = None,",
            "        json_body: Any = None,",
            "        headers: dict[str, str] | None = None,",
            "        idempotency_key: str | None = None,",
            "    ) -> Any:",
            "        spec = OPENAPI_OPERATION_SPECS[operation_id]",
            "        resolved = resolve_operation_path(spec.path, path_params)",
            "        return await self._client.request(",
            "            spec.method,",
            "            resolved,",
            "            json_body=json_body,",
            "            params=params,",
            "            headers=headers,",
            "            idempotency_key=idempotency_key,",
            "        )",
            "",
        ]
    )

    for op in ops:
        lines.extend(
            [
                f"    async def {op['method_name']}(",
                "        self,",
                "        *,",
                "        path_params: dict[str, Any] | None = None,",
                "        params: dict[str, Any] | None = None,",
                "        json_body: Any = None,",
                "        headers: dict[str, str] | None = None,",
                "        idempotency_key: str | None = None,",
                "    ) -> Any:",
                "        return await self.call(",
                f'            "{op["operation_id"]}",',
                "            path_params=path_params,",
                "            params=params,",
                "            json_body=json_body,",
                "            headers=headers,",
                "            idempotency_key=idempotency_key,",
                "        )",
                "",
            ]
        )

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "rest_operations.py").write_text("\n".join(lines), encoding="utf-8")
    return len(ops)


def generate_asyncapi_channels() -> int:
    spec = json.loads(
        (CONTRACTS_DIR / "eigna-realtime.asyncapi.json").read_text(encoding="utf-8")
    )
    contract = json.loads(
        (CONTRACTS_DIR / "eigna-realtime-contract.json").read_text(encoding="utf-8")
    )
    by_channel = {entry["channel"]: entry for entry in contract.get("channels", [])}
    channels = sorted(spec.get("channels", {}).keys())

    lines: list[str] = [
        '"""Auto-generated AsyncAPI channel bindings from contracts/eigna-realtime.asyncapi.json.',
        "",
        "Do not edit by hand. Regenerate with `python3 scripts/generate-python-contracts.py`.",
        '"""',
        "",
        "from __future__ import annotations",
        "",
        "from typing import Any",
        "",
        "ASYNCAPI_CHANNELS: tuple[str, ...] = (",
    ]

    for ch in channels:
        lines.append(f'    "{ch}",')
    lines.append(")")
    lines.append("")
    lines.append("ASYNCAPI_CHANNEL_SPECS: dict[str, dict[str, Any]] = {")
    for ch in channels:
        ch_def = spec["channels"][ch]
        info = by_channel.get(ch, {})
        addr = ch_def.get("address", "/v1/ws")
        direction = info.get("direction", "subscribe")
        event_type = info.get("event_type", ch)
        proto_message = info.get("proto_message", "")
        msgs = list((ch_def.get("messages") or {}).keys())
        lines.append(
            f'    "{ch}": {{"address": "{addr}", "direction": "{direction}", '
            f'"event_type": "{event_type}", "proto_message": "{proto_message}", '
            f'"messages": {msgs!r}}},'
        )
    lines.append("}")
    lines.append("")
    lines.append("")
    lines.append("class RealtimeChannelsApi:")
    lines.append(
        '    """Auto-generated subscribe helpers for every AsyncAPI channel."""'
    )
    lines.append("")
    lines.append("    def __init__(self, realtime: Any) -> None:")
    lines.append("        self._realtime = realtime")
    lines.append("")

    for ch in channels:
        method_name = f"subscribe_{_to_snake(ch)}"
        lines.extend(
            [
                f"    async def {method_name}(",
                "        self,",
                "        *,",
                "        last_sequence: int | None = None,",
                "    ) -> None:",
                f'        await self._realtime.subscribe_channel("{ch}", last_sequence=last_sequence)',
                "",
            ]
        )

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "asyncapi_channels.py").write_text("\n".join(lines), encoding="utf-8")
    return len(channels)


def _parse_proto_file(
    proto_path: Path,
    enums: list[tuple[str, list[tuple[str, int]]]],
    messages: list[tuple[str, list[tuple[str, str, bool, bool]]]],
) -> None:
    src = proto_path.read_text(encoding="utf-8")
    stack: list[tuple[str, str]] = []
    current_enum: tuple[str, list[tuple[str, int]]] | None = None
    msg_fields: dict[str, list[tuple[str, str, bool, bool]]] = {}

    for raw in src.splitlines():
        line = raw.split("//", 1)[0].strip()
        if not line or line.startswith(("syntax", "package", "import", "reserved")):
            continue

        # Handle single-line empty message declarations: `message Foo {}`
        m_empty = re.match(r"^message\s+(\w+)\s*\{\s*\}$", line)
        if m_empty:
            messages.append((m_empty.group(1), []))
            continue

        # Skip block declarations for service, rpc, extend, or option blocks
        if re.match(r"^(service|rpc|extend|option)\b.*\{\s*$", line):
            stack.append(("skip", line.split()[0]))
            continue

        # Skip if currently inside a service/rpc/extend/option block
        if any(k == "skip" for k, _ in stack):
            opens = line.count("{")
            closes = line.count("}")
            for _ in range(opens):
                stack.append(("skip", "nested"))
            for _ in range(closes):
                if stack:
                    stack.pop()
            continue

        m_enum = re.match(r"^enum\s+(\w+)\s*\{$", line)
        if m_enum:
            name = m_enum.group(1)
            stack.append(("enum", name))
            current_enum = (name, [])
            continue

        m_msg = re.match(r"^message\s+(\w+)\s*\{$", line)
        if m_msg:
            name = m_msg.group(1)
            stack.append(("message", name))
            msg_fields.setdefault(name, [])
            continue

        m_oneof = re.match(r"^oneof\s+(\w+)\s*\{$", line)
        if m_oneof:
            stack.append(("oneof", m_oneof.group(1)))
            continue

        if line in ("}", "};"):
            if stack:
                kind, name = stack.pop()
                if kind == "enum" and current_enum is not None:
                    enums.append(current_enum)
                    current_enum = None
                elif kind == "message":
                    messages.append((name, msg_fields.get(name, [])))
            continue

        if stack and stack[-1][0] == "enum" and current_enum is not None:
            m_val = re.match(r"^(\w+)\s*=\s*(-?\d+)\s*(?:\[[^\]]*\])?\s*;$", line)
            if m_val:
                current_enum[1].append((m_val.group(1), int(m_val.group(2))))
            continue

        enclosing_msg = next((n for k, n in reversed(stack) if k == "message"), None)
        if enclosing_msg is None:
            continue

        in_oneof = bool(stack and stack[-1][0] == "oneof")
        m_map = re.match(
            r"^map<\s*([A-Za-z0-9_]+)\s*,\s*([A-Za-z0-9_.]+)\s*>\s+(\w+)\s*=\s*\d+\s*(?:\[[^\]]*\])?\s*;$",
            line,
        )
        if m_map:
            ktype = PROTO_SCALAR_MAP.get(m_map.group(1), ("str", '""'))[0]
            vraw = m_map.group(2).split(".")[-1]
            vtype = PROTO_SCALAR_MAP.get(vraw, (vraw, "None"))[0]
            msg_fields[enclosing_msg].append(
                (m_map.group(3), f"dict[{ktype}, {vtype}]", False, False)
            )
            continue

        m_field = re.match(
            r"^(optional\s+|repeated\s+)?([A-Za-z0-9_.]+)\s+(\w+)\s*=\s*\d+\s*(?:\[[^\]]*\])?\s*;$",
            line,
        )
        if m_field:
            mod = (m_field.group(1) or "").strip()
            ftype = m_field.group(2).split(".")[-1]
            fname = m_field.group(3)
            is_repeated = mod == "repeated"
            is_optional = mod == "optional" or in_oneof or ftype not in PROTO_SCALAR_MAP
            msg_fields[enclosing_msg].append((fname, ftype, is_optional, is_repeated))


def generate_proto_models() -> tuple[int, int, int]:
    proto_files = sorted(PROTO_V1_DIR.glob("*.proto"))
    enums: list[tuple[str, list[tuple[str, int]]]] = []
    messages: list[tuple[str, list[tuple[str, str, bool, bool]]]] = []

    for proto_file in proto_files:
        _parse_proto_file(proto_file, enums, messages)

    enum_names = {name for name, _ in enums}
    out: list[str] = [
        '"""Auto-generated stdlib dataclasses and IntEnums from contracts/proto/eigna/v1/*.proto.',
        "",
        "Do not edit by hand. Regenerate with `python3 scripts/generate-python-contracts.py`.",
        '"""',
        "",
        "from __future__ import annotations",
        "",
        "from dataclasses import dataclass, field, fields",
        "from enum import IntEnum",
        "from typing import Any",
        "",
        "",
        "def _proto_to_dict(instance: Any, wire_map: dict[str, str]) -> dict[str, Any]:",
        "    out: dict[str, Any] = {}",
        "    for f in fields(instance):",
        "        val = getattr(instance, f.name)",
        "        if val is None:",
        "            continue",
        "        key = wire_map.get(f.name, f.name)",
        "        if isinstance(val, IntEnum):",
        "            out[key] = int(val)",
        "        elif hasattr(val, 'to_dict'):",
        "            out[key] = val.to_dict()",
        "        elif isinstance(val, list):",
        "            out[key] = [",
        "                item.to_dict() if hasattr(item, 'to_dict') else (int(item) if isinstance(item, IntEnum) else item)",
        "                for item in val",
        "            ]",
        "        else:",
        "            out[key] = val",
        "    return out",
        "",
    ]

    seen_enums: list[str] = []
    for ename, vals in enums:
        if ename in seen_enums:
            continue
        seen_enums.append(ename)
        out.append(f"class {ename}(IntEnum):")
        for k, v in vals:
            out.append(f"    {k} = {v}")
        out.append("")

    seen_msgs: list[str] = []
    seen_msg_set: set[str] = set()
    for mname, msg_field_list in messages:
        if mname in seen_msg_set:
            continue
        seen_msg_set.add(mname)
        seen_msgs.append(mname)
        out.append("@dataclass")
        out.append(f"class {mname}:")
        wire_map: dict[str, str] = {}
        for fname, ftype, is_opt, is_rep in msg_field_list:
            safe = _safe_field_name(fname)
            if safe != fname:
                wire_map[safe] = fname
            scalar = PROTO_SCALAR_MAP.get(ftype)
            py_base = scalar[0] if scalar else ftype
            if ftype.startswith("dict["):
                out.append(f"    {safe}: {ftype} = field(default_factory=dict)")
            elif is_rep:
                out.append(f"    {safe}: list[{py_base}] = field(default_factory=list)")
            elif is_opt and ftype not in enum_names:
                out.append(f"    {safe}: {py_base} | None = None")
            elif ftype in enum_names:
                out.append(f"    {safe}: {ftype} = {ftype}(0)")
            elif scalar is not None:
                out.append(f"    {safe}: {scalar[0]} = {scalar[1]}")
            else:
                out.append(f"    {safe}: {py_base} | None = None")

        if msg_field_list:
            out.append("")
        out.append(f"    _WIRE_MAP = {wire_map!r}")
        out.append("")
        out.append("    def to_dict(self) -> dict[str, Any]:")
        out.append("        return _proto_to_dict(self, self._WIRE_MAP)")
        out.append("")
        out.append("    @classmethod")
        out.append(f"    def from_dict(cls, data: dict[str, Any]) -> {mname}:")
        out.append("        kwargs: dict[str, Any] = {}")
        for fname, _ftype, _is_opt, _is_rep in msg_field_list:
            safe = _safe_field_name(fname)
            out.append(f"        if {fname!r} in data:")
            out.append(f"            kwargs[{safe!r}] = data[{fname!r}]")
        out.append("        return cls(**kwargs)")
        out.append("")

    out.append("PROTO_FILES: tuple[str, ...] = (")
    for pf in proto_files:
        out.append(f'    "eigna/v1/{pf.name}",')
    out.append(")")
    out.append("")
    out.append("PROTO_ENUM_NAMES: tuple[str, ...] = (")
    for ename in seen_enums:
        out.append(f"    {ename!r},")
    out.append(")")
    out.append("")
    out.append("PROTO_MESSAGE_NAMES: tuple[str, ...] = (")
    for mname in seen_msgs:
        out.append(f"    {mname!r},")
    out.append(")")
    out.append("")

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "__init__.py").write_text(
        '"""Auto-generated REST, AsyncAPI, and Protobuf models for eigna-sdk."""\n',
        encoding="utf-8",
    )
    (OUT_DIR / "proto_models.py").write_text("\n".join(out), encoding="utf-8")
    return len(proto_files), len(seen_enums), len(seen_msgs)


if __name__ == "__main__":
    rest_count = generate_rest_models()
    op_count = generate_rest_operations()
    ch_count = generate_asyncapi_channels()
    proto_file_count, enum_count, msg_count = generate_proto_models()
    print(
        f"[python-codegen] Generated {rest_count} REST schemas, {op_count} OpenAPI operations, "
        f"{ch_count} AsyncAPI channels, {proto_file_count} proto files ({enum_count} enums, {msg_count} messages)."
    )
