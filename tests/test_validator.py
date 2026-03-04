import json
from pathlib import Path

from mcp_toolkit.validator import validate_manifest


def _write_manifest(tmp_path: Path, data: dict) -> Path:
    p = tmp_path / "manifest.json"
    p.write_text(json.dumps(data), encoding="utf-8")
    return p


def test_valid_manifest(tmp_path):
    p = _write_manifest(
        tmp_path,
        {
            "name": "test",
            "version": "0.1.0",
            "server": {"command": "python", "args": ["server.py"]},
            "description": "A test server",
            "author": "Test",
            "license": "MIT",
        },
    )
    result = validate_manifest(p)
    assert result.valid
    assert not result.errors


def test_missing_required_field(tmp_path):
    p = _write_manifest(tmp_path, {"name": "test"})
    result = validate_manifest(p)
    assert not result.valid
    assert any("version" in e for e in result.errors)


def test_missing_server_command(tmp_path):
    p = _write_manifest(tmp_path, {"name": "test", "version": "0.1.0", "server": {}})
    result = validate_manifest(p)
    assert not result.valid
    assert any("command" in e for e in result.errors)


def test_file_not_found():
    result = validate_manifest("nonexistent.json")
    assert not result.valid
    assert any("not found" in e for e in result.errors)


def test_warnings_for_missing_optional(tmp_path):
    p = _write_manifest(
        tmp_path, {"name": "test", "version": "0.1.0", "server": {"command": "python"}}
    )
    result = validate_manifest(p)
    assert result.valid  # no errors
    assert len(result.warnings) > 0  # but warnings
