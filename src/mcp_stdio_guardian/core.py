"""Stdout-hygiene guard and JSON-RPC 2.0 frame validator for Python stdio MCP servers."""

from __future__ import annotations

import contextlib
import json
import sys
from dataclasses import asdict, dataclass
from typing import Iterator


@dataclass(frozen=True)
class FrameDiagnostic:
    line_number: int
    valid: bool
    error: str | None = None

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


@contextlib.contextmanager
def redirect_stray_stdout() -> Iterator[None]:
    """Redirect accidental `sys.stdout` writes inside a tool handler to `sys.stderr` so MCP stdio stays pure."""
    with contextlib.redirect_stdout(sys.stderr):
        yield


def validate_jsonrpc_line(raw_line: str, line_number: int = 1) -> FrameDiagnostic:
    stripped = raw_line.strip()
    if not stripped:
        return FrameDiagnostic(line_number, False, "Empty line on stdio JSON-RPC stream.")
    if "\x1b[" in stripped:
        return FrameDiagnostic(line_number, False, "ANSI escape code detected on stdout stream.")
    try:
        payload = json.loads(stripped)
    except json.JSONDecodeError as exc:
        return FrameDiagnostic(line_number, False, f"Invalid JSON frame: {exc.msg}")
    if not isinstance(payload, dict) or payload.get("jsonrpc") != "2.0":
        return FrameDiagnostic(line_number, False, "Missing 'jsonrpc': '2.0' envelope field.")
    if not any(k in payload for k in ("method", "result", "error")):
        return FrameDiagnostic(line_number, False, "Frame must contain 'method', 'result', or 'error'.")
    return FrameDiagnostic(line_number, True, None)


def audit_tool_schemas(tools: list[dict[str, object]]) -> list[str]:
    warnings: list[str] = []
    for t in tools:
        name = str(t.get("name", "<unnamed>"))
        if not str(t.get("description", "")).strip():
            warnings.append(f"{name}: missing tool description.")
        schema = t.get("inputSchema") or t.get("parameters") or {}
        if isinstance(schema, dict):
            props = schema.get("properties", {})
            if isinstance(props, dict):
                for p_name, p_def in props.items():
                    if isinstance(p_def, dict) and not str(p_def.get("description", "")).strip():
                        warnings.append(f"{name}.{p_name}: parameter lacks description.")
    return warnings
