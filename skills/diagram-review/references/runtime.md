# Runtime and optional integrations

Resolve all skill-relative paths from the installed `SKILL.md`, not the
repository being diagrammed. All six `diagram-*` folders must be siblings.
In Codex the user installation is `$CODEX_HOME/skills`, or `~/.codex/skills`
when `CODEX_HOME` is unset. No Claude environment variable or plugin is needed.
Use absolute, shell-quoted paths for `<engine>` and for files with spaces.

The engine requires Node and Python. Prefer a supported Node LTS version
compatible with the pinned dependencies (Node 24 is suitable). Python 3.10+
is required by the engine's type syntax. Select a working interpreter;
`python3` in examples may need to be `python`, `py -3`, or an absolute path.
If WindowsApps aliases fail, locate an installed interpreter with `py -0p`
or `uv python find` when those launchers are available, then use its absolute
path. Do not assume a machine-specific interpreter location.

On Windows PowerShell, use `npm.cmd` when execution policy blocks `npm.ps1`.
Quote paths and replace Bash line continuations with single-line commands
or PowerShell syntax. Use the host's temporary directory for scratch files.
Save generated Markdown as UTF-8 (for example, `Set-Content -Encoding utf8`
in PowerShell); do not rely on Windows PowerShell's UTF-16 redirection default.
Install parser dependencies in the engine directory with
`npm.cmd ci --prefix "<engine>" --ignore-scripts --no-audit --no-fund`
(use `npm` on Unix). This installs only the headless parser, not Chromium.

Quest is required only for live Quest task generation and `quest:` references.
Saved JSON can be supplied using the generator's `--input` and
`--input-milestones` and the truth check's repeatable `--quest-snapshot`.
Other trackers are not supported by these adapters. Do not claim their
dependencies received the automatic Quest edge check.

Lore is optional. Run lore queries only when both the CLI and a lore bundle
exist; otherwise read the repository's ordinary docs and ADRs directly and
use `path:` references. Do not initialize lore or Quest as a side effect.
Only run tracker writes or external publication within the user's authorized
task. Reader-level styles are optional too; use the user's audience or default
to intermediate when no style is active.

Examples describe the upstream repository and are illustrative, not facts
about the user's current repository. Never copy their references blindly.
The Claude pane, hooks and renderer are not part of the Codex installation.
Use Mermaid Markdown in Codex. For image export, follow the opt-in export
instructions; the large renderer/browser install is separate.

The bundled Mermaid version is an upstream compatibility pin, not a live
guarantee of the version any hosting service currently deploys. A parse pass
checks that pinned version. Report unavailable checks and manually verify
relationships and decision outcomes against their records.
