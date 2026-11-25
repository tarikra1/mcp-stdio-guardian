import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import io
import unittest

from mcp_stdio_guardian.core import audit_tool_schemas, redirect_stray_stdout, validate_jsonrpc_line


class TestMcpStdioGuardian(unittest.TestCase):
    def test_valid_and_polluted_jsonrpc_lines(self) -> None:
        ok = validate_jsonrpc_line('{"jsonrpc": "2.0", "id": 1, "method": "tools/list"}')
        self.assertTrue(ok.valid)
        bad = validate_jsonrpc_line("Downloading weights 45%...")
        self.assertFalse(bad.valid)

    def test_redirect_stray_stdout_keeps_stdout_clean(self) -> None:
        fake_out, fake_err = io.StringIO(), io.StringIO()
        old_out, old_err = sys.stdout, sys.stderr
        try:
            sys.stdout, sys.stderr = fake_out, fake_err
            with redirect_stray_stdout():
                print("third-party library noise")
        finally:
            sys.stdout, sys.stderr = old_out, old_err
        self.assertEqual(fake_out.getvalue(), "")
        self.assertIn("third-party library noise", fake_err.getvalue())

    def test_audit_tool_schemas_flags_missing_descriptions(self) -> None:
        warns = audit_tool_schemas([{"name": "search", "description": "Search items", "inputSchema": {"properties": {"q": {"type": "string"}}}}])
        self.assertEqual(warns, ["search.q: parameter lacks description."])


if __name__ == "__main__":
    unittest.main()
