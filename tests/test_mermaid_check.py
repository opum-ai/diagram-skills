"""The parse gate must not silently skip Markdown with Windows line endings."""
import shutil
import subprocess
from pathlib import Path

import pytest

ENGINE = Path(__file__).resolve().parents[1] / 'skills/diagram-review/scripts'


@pytest.mark.skipif(not shutil.which('node') or not (ENGINE / 'node_modules/mermaid').exists(),
                    reason='requires Node and the pinned parser dependencies')
@pytest.mark.parametrize('newline', ['\n', '\r\n'])
@pytest.mark.parametrize('source, expected', [
    ('flowchart LR\n  a["Start"] --> b["End"]', 0),
    ('flowchart LR\n  a["Unclosed', 1),
])
def test_markdown_gate_checks_every_line_ending(tmp_path, newline, source, expected):
    doc = tmp_path / 'diagram with spaces.md'
    doc.write_bytes(('```mermaid\n' + source + '\n```\n').replace('\n', newline).encode('utf-8'))
    result = subprocess.run([shutil.which('node'), str(ENGINE / 'mermaid-check.mjs'), str(doc)],
                            capture_output=True, text=True, timeout=30)
    assert result.returncode == expected, result.stdout + result.stderr
    assert '/1 as expected' in result.stdout
