"""Skill texts must not name files through variables only one client fills in (DSKI-19).

Codex passes them to the model as written, so each SKILL.md names its own folder instead.
"""
import re
from pathlib import Path

SKILLS = Path(__file__).resolve().parents[1] / "skills"
VARIABLE = re.compile(r"\$\{?CLAUDE_(?:SKILL_DIR|PLUGIN_ROOT)\b")


def test_no_client_variable_in_skill_texts():
    # Positive control: the matcher sees every spelling it forbids and nothing else.
    for found in ("${CLAUDE_SKILL_DIR}/x", "$CLAUDE_SKILL_DIR/x", "${CLAUDE_PLUGIN_ROOT}"):
        assert VARIABLE.search(found), found
    assert not VARIABLE.search('"$CLAUDE_PROJECT_DIR/tools"')

    texts = sorted(SKILLS.glob("*/SKILL.md")) + sorted(SKILLS.glob("*/references/*.md"))
    skills = list(SKILLS.glob("*/SKILL.md"))
    assert skills and len(texts) > len(skills), "read too little to clear anything"
    assert [str(p) for p in texts if VARIABLE.search(p.read_text())] == []
    assert [str(p) for p in skills if p.read_text().count("**This skill's folder.**") != 1] == []
    # A list gives `r1/<skill>/SKILL.md`; that is not a path a shell can use.
    assert [str(p) for p in skills if "turned into the absolute one" not in " ".join(p.read_text().split())] == []
