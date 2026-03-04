import json
from pathlib import Path

import pytest

from mcp_toolkit.scaffold import scaffold_server


def test_scaffold_creates_files(tmp_path):
    project_dir = scaffold_server("test-server", tmp_path)
    assert project_dir.exists()
    assert (project_dir / "server.py").exists()
    assert (project_dir / "manifest.json").exists()
    assert (project_dir / "README.md").exists()
    assert (project_dir / "requirements.txt").exists()


def test_scaffold_manifest_valid_json(tmp_path):
    project_dir = scaffold_server("my-server", tmp_path)
    manifest_text = (project_dir / "manifest.json").read_text(encoding="utf-8")
    data = json.loads(manifest_text)
    assert data["name"] == "my-server"


def test_scaffold_server_contains_name(tmp_path):
    project_dir = scaffold_server("cool-server", tmp_path)
    server_text = (project_dir / "server.py").read_text(encoding="utf-8")
    assert "cool-server" in server_text
