"""Which task command to run, decided by the project's folder (DSKI-22).

`.opum/tasks` means `opum-tasks` (1.0). A project that only has `.quest` is read with `quest` when it is
installed, and otherwise with `opum-tasks`, which reads that folder but does not write to it.
"""
from __future__ import annotations

import shutil
from pathlib import Path


class NoTracker(Exception):
    """Nothing can be read; the message says what to do."""


def command(start: Path) -> tuple[str, str | None]:
    """The task command for the project holding `start` (full path), and a note to pass on, if any."""
    start = start.resolve()
    for folder in (start, *start.parents):
        new, old = (folder / ".opum" / "tasks").is_dir(), (folder / ".quest").is_dir()
        if new or old or (folder / ".git").exists():
            break
    if not (new or old):
        raise NoTracker("this project has no tracker (no .opum/tasks and no .quest). Starting one (`opum-tasks init`) "
                        "is the person's decision: ask first.")
    if not new and (quest := shutil.which("quest")):
        return quest, None
    found = shutil.which("opum-tasks")
    if not found:
        raise NoTracker("`opum-tasks` is not installed. Add it with `opum add tasks`.")
    if new:
        return found, None
    return found, ("`quest` is not installed, so the .quest records are read with `opum-tasks`, which does not write "
                   "to them. Moving the project (`opum-tasks migrate`) is the person's decision: ask first.")
