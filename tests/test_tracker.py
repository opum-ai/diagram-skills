"""The project's folder decides which task command the scripts run (DSKI-22)."""
import shutil
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills" / "diagram-review" / "scripts"))
import tracker  # noqa: E402


@pytest.mark.parametrize("folders,installed,expected,note", [
    ([".opum/tasks"], ["opum-tasks", "quest"], "opum-tasks", False),
    ([".opum/tasks", ".quest"], ["opum-tasks", "quest"], "opum-tasks", False),
    ([".quest"], ["opum-tasks", "quest"], "quest", False),
    ([".quest"], ["opum-tasks"], "opum-tasks", True),
])
def test_the_folder_decides(tmp_path, monkeypatch, folders, installed, expected, note):
    for folder in folders:
        (tmp_path / folder).mkdir(parents=True)
    (tmp_path / "src").mkdir()
    monkeypatch.setattr(shutil, "which", lambda name: f"/bin/{name}" if name in installed else None)
    command, said = tracker.command(tmp_path / "src")  # from a subfolder
    assert command == f"/bin/{expected}"
    assert ("opum-tasks migrate" in (said or "")) is note


@pytest.mark.parametrize("folders,installed,message", [
    ([], ["opum-tasks", "quest"], "opum-tasks init"),
    ([".opum/tasks", ".quest"], ["quest"], "opum add tasks"),
    ([".quest"], [], "opum add tasks"),
])
def test_what_to_do_when_nothing_can_be_read(tmp_path, monkeypatch, folders, installed, message):
    (tmp_path / ".git").mkdir()
    for folder in folders:
        (tmp_path / folder).mkdir(parents=True)
    monkeypatch.setattr(shutil, "which", lambda name: f"/bin/{name}" if name in installed else None)
    with pytest.raises(tracker.NoTracker, match=message):
        tracker.command(tmp_path)
