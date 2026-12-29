"""A fresh install has no node_modules: the parse check says how to get them and exits 2 (DSKI-20)."""
import shutil
import subprocess
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "skills/diagram-review/scripts/mermaid-check.mjs"


@pytest.mark.skipif(shutil.which("node") is None, reason="needs node")
def test_missing_packages_name_the_install_command(tmp_path):
    engine = tmp_path / "a path with spaces"
    engine.mkdir()
    shutil.copy(SCRIPT, engine)
    diagram = tmp_path / "d.md"
    diagram.write_text("```mermaid\nflowchart LR\n  A --> B\n```\n")
    run = subprocess.run(["node", str(engine / SCRIPT.name), str(diagram)], capture_output=True, text=True)
    assert run.returncode == 2, run.stderr
    assert f'npm ci --prefix "{engine.resolve()}" --no-audit --no-fund' in run.stderr
