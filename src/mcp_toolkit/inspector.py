"""Inspect running MCP servers — v0.2 feature, stub for now."""
from __future__ import annotations


def inspect_server(host: str = "localhost", port: int = 8080) -> dict:
    """Connect to a running MCP server and list its tools.

    NOTE: This is a v0.2 feature. The implementation will connect
    via stdio or HTTP transport and call tools/list.
    """
    raise NotImplementedError(
        "inspect is a v0.2 feature — coming soon. "
        "Track progress at: https://github.com/joshuajamerson12-cyber/mcp-toolkit"
    )
