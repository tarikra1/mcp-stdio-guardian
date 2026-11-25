# Changelog

All notable changes to `mcp-stdio-guardian` are documented in this file.

## [1.0.0] - 2026-11-25

### Added
- `redirect_stray_stdout()` context manager routing accidental `print()` calls from noisy third-party libraries safely to `sys.stderr`.
- JSON-RPC 2.0 line-delimited `stdio` stream validator (`validate_jsonrpc_line`) catching ANSI escape sequences and malformed frames.
- MCP tool JSON Schema linter, CLI (`mcp-guardian`), and GitHub Actions CI matrix.
