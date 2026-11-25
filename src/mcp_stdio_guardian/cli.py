"""CLI for mcp-stdio-guardian."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .core import audit_tool_schemas, validate_jsonrpc_line


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="mcp-guardian", description="Validate MCP stdio JSON-RPC streams and tool schemas.")
    sub = parser.add_subparsers(dest="command", required=True)

    st = sub.add_parser("check-stream", help="Validate newline-delimited JSON-RPC 2.0 frames in a log capture.")
    st.add_argument("path", help="Captured stdout file")

    sc = sub.add_parser("audit-schemas", help="Audit a JSON array of MCP tool definitions.")
    sc.add_argument("path", help="JSON file containing tool definitions")

    args = parser.parse_args(argv)
    if args.command == "check-stream":
        lines = Path(args.path).read_text(encoding="utf-8").splitlines()
        diags = [validate_jsonrpc_line(ln, idx) for idx, ln in enumerate(lines, start=1)]
        bad = [d.to_dict() for d in diags if not d.valid]
        print(json.dumps({"ok": len(bad) == 0, "frames": len(diags), "errors": bad}, indent=2))
        return 0 if not bad else 1

    data = json.loads(Path(args.path).read_text(encoding="utf-8"))
    tools = data if isinstance(data, list) else data.get("tools", [])
    warns = audit_tool_schemas(tools)
    print(json.dumps({"ok": len(warns) == 0, "warnings": warns}, indent=2))
    return 0 if not warns else 1


if __name__ == "__main__":
    raise SystemExit(main())
