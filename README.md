# MCP Toolkit

[![CI](https://github.com/joshuajamerson12-cyber/mcp-toolkit/actions/workflows/ci.yml/badge.svg)](https://github.com/joshuajamerson12-cyber/mcp-toolkit/actions)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

**Developer toolkit for building, testing, and debugging MCP servers.**

Scaffold a new server in seconds. Catch config mistakes before they hit Claude.

## Install

```bash
pip install mcp-toolkit
```

## Usage

```bash
# Scaffold a new MCP server project
mcp-toolkit init my-server

# Validate a manifest.json
mcp-toolkit validate ./my-server/manifest.json

# Inspect a running server (v0.2 — coming soon)
mcp-toolkit inspect
```

## Features

- **`init`** — Generate a complete MCP server project from a template (server.py, manifest.json, README)
- **`validate`** — Check your manifest.json for missing fields, bad types, and common mistakes
- **`inspect`** — (v0.2) Connect to a running server and list its tools
- **Tested & linted** — CI with pytest + ruff on Python 3.10–3.12

## Quick Example

```bash
$ mcp-toolkit init my-weather-server
✓ Created: ./my-weather-server

$ mcp-toolkit validate ./my-weather-server/manifest.json
✓ Valid — 0 warning(s)
```

## Why MCP Toolkit?

Building MCP servers from scratch means copy-pasting boilerplate, hand-writing manifests, and debugging config mistakes.
MCP Toolkit gives you a clean starting point and catches errors before they surface in Claude.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). PRs welcome!

## License

MIT
