"""Validate MCP server manifest/config files."""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path


REQUIRED_FIELDS = ["name", "version", "server"]
SERVER_REQUIRED = ["command"]


@dataclass
class ValidationResult:
    valid: bool
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)


def validate_manifest(path: str | Path) -> ValidationResult:
    """Validate an MCP server manifest.json file.

    Checks for required fields, correct types, and common mistakes.
    """
    path = Path(path)
    errors: list[str] = []
    warnings: list[str] = []

    # File must exist and be readable
    if not path.exists():
        return ValidationResult(valid=False, errors=[f"File not found: {path}"])

    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        return ValidationResult(valid=False, errors=[f"Invalid JSON: {e}"])

    # Check required top-level fields
    for field_name in REQUIRED_FIELDS:
        if field_name not in data:
            errors.append(f"Missing required field: '{field_name}'")

    # Validate server block
    server = data.get("server", {})
    if isinstance(server, dict):
        for sf in SERVER_REQUIRED:
            if sf not in server:
                errors.append(f"Missing required field in 'server': '{sf}'")
    elif "server" in data:
        errors.append("'server' must be an object")

    # Validate tools block if present
    tools = data.get("tools", [])
    if not isinstance(tools, list):
        errors.append("'tools' must be an array")
    else:
        for i, tool in enumerate(tools):
            if not isinstance(tool, dict):
                errors.append(f"Tool at index {i} must be an object")
            elif "name" not in tool:
                errors.append(f"Tool at index {i} is missing 'name'")

    # Warnings (non-fatal)
    if not data.get("description"):
        warnings.append("Missing 'description' — recommended for discoverability")
    if not data.get("author"):
        warnings.append("Missing 'author'")
    if not data.get("license"):
        warnings.append("Missing 'license'")

    return ValidationResult(valid=len(errors) == 0, errors=errors, warnings=warnings)
