# mcp-stdio-guardian

[![CI](https://github.com/tarikra1/mcp-stdio-guardian/actions/workflows/ci.yml/badge.svg)](https://github.com/tarikra1/mcp-stdio-guardian/actions/workflows/ci.yml)
[![Version](https://img.shields.io/badge/release-v1.0.0-0EA5E9.svg)](CHANGELOG.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

**Stdout-hygiene context guard (`redirect_stray_stdout`), JSON-RPC 2.0 frame validator, and tool-schema linter for Python `stdio` MCP servers.**

One stray `print()` from an imported library breaks `stdio` JSON-RPC framing in Claude Desktop and Claude Code. Wrap noisy library calls in `with redirect_stray_stdout():` and validate captured streams in CI with `mcp-guardian`.

## Quickstart

```bash
pip install -e .
mcp-guardian check-stream captured_stdout.jsonl
mcp-guardian audit-schemas tools.json
```

## License

MIT License — see [LICENSE](LICENSE).
