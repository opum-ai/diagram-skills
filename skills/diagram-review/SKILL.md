---
name: diagram-review
description: Review, validate and fix Mermaid diagrams in Markdown or standalone Mermaid files. Check syntax with the bundled pinned parser, accessibility, readability, source references and agreement with the explanation. Use for broken rendering or diagram reviews, and validate output from the other diagram skills. Owns the shared engine and reference guidance.
---

# diagram-review

Checks diagrams the way a careful reviewer would. The first two questions are
cheap and mechanical: does it render, and does it follow the rules? The third
is the one that matters: is it true? The other five diagram skills draw;
this one judges, and it owns the engine they all call.

| Skill | Draws |
|---|---|
| diagram-architecture | C4 context, container and component views |
| diagram-process | Flows, lanes, sequences and state machines |
| diagram-decision | ADR and Quest decision diagrams |
| diagram-plan | Quest dependency and milestone views |
| diagram-data | ER and schema diagrams |

`<engine>` is the absolute path to this skill's `scripts/` directory.
Sibling skills resolve `../diagram-review/scripts` relative to their own
installed skill directory, not the current repository.

Read [the runtime guide](references/runtime.md) before running commands.

## Workflow

### 1. Find the diagrams

Take the files the user names. With none named, take the Markdown files
changed in the working tree or branch. Discover the actual base branch
before using a three-dot diff; do not assume `origin/dev` exists. If there
are no candidates, ask for the file. A diagram pasted into chat goes into a scratch `.md` file with the prose
around it.

### 2. Run the three checks

Set up once with `npm ci --prefix <engine> --no-audit --no-fund`. Then:

```bash
node    <engine>/mermaid-check.mjs <paths>
python3 <engine>/diagram_lint.py   <paths> [--level beginner|intermediate|advanced]
python3 <engine>/diagram_truth.py  --root <repo root> <paths>
```

Exit 2 from the parse check is an install problem, not a verdict. Fix the
install or report that the parse check could not run; never call an
unchecked diagram valid. `references/checks.md` explains every exit code and
rule.

### 3. Read each diagram as a reviewer

The scripts cannot judge everything. For each diagram, answer:

1. **One question.** Does the sentence before it say what it answers, and
   does every node serve that question? Two questions means two diagrams.
2. **Labels.** Does every edge have a verb? Can a reader name every box
   without opening the code?
3. **Prose agreement.** Walk the checklist in `references/truth.md`,
   section 4. Every component the explanation names is drawn, every
   relationship it claims has an edge in the right direction, and every
   count matches.
4. **Truth beyond refs.** A `%% ref` proves the node exists, not that the
   edge is right. Spot-check the two or three edges the claim depends on
   against the code or records.
5. **Level.** Do the node count, the labels and the explanation fit the
   reader (`references/levels.md`)?
6. **External assertions.** List every `ext:` ref. Each should be a person
   or a system outside the repository.

### 4. Report

Lead with the verdict per diagram: **pass**, **fix** or **redraw**. Then list
the findings, most serious first: false before broken, broken before
unclear. Each finding names the location (`file:line`), what is wrong, and
the exact fix. Quote the corrected Mermaid lines for syntax and labelling
fixes. Keep it at the user's level; a beginner gets the verdict and the one
fix that matters, not the rule names.

### 5. Fix, if asked

Change only what the findings name, then re-run all three checks and show
that they pass. A diagram that cannot be traced to a source gets its
invented nodes removed, or named in the prose as assumptions. It does not
get an `ext:` ref to make the check pass.

## Exporting images (opt-in)

Diagrams stay as Mermaid source by default. GitHub and the IDEs render it,
and source diffs cleanly. When the user needs a picture file for slides,
email or Confluence, use `<engine>/diagram_export.py`:

```bash
python3 <engine>/diagram_export.py install          # prints the cost (~650 MB); installs nothing
python3 <engine>/diagram_export.py install --yes    # only after the user agrees to that cost
python3 <engine>/diagram_export.py export --format svg|png|both --out <dir> <files>
python3 <engine>/diagram_export.py uninstall        # removes its cache directory, nothing else
```

Every diagram is parse-checked before rendering, and a failure is refused.
Every SVG is also inspected, because `mmdc` can exit 0 while writing an
image that only says "Syntax error". Renders happen locally; never send a
diagram to an online render service unless the user explicitly asks,
because that publishes its content. Exit 1 means at least one diagram was
refused or failed. Report which ones; never present a partial export as
complete.

## Honesty rules

- A check that did not run is reported as not run, not as passed.
- A pass on all three checks means "renders, follows the rules, every node
  exists". It does not mean every arrow is right. Say so when it matters.
- Do not soften a finding that the diagram contradicts its source; that is
  the finding the user most needs.

## Reference files

- `references/checks.md`: the three checks, exit codes, repair loop and limits.
- `references/mermaid-profile.md`: allowed types, parse traps, safe templates, comment conventions.
- `references/accessibility.md`: accTitle/accDescr, colour and legends, the measured palette.
- `references/levels.md`: beginner, intermediate and advanced caps and explanations.
- `references/truth.md`: reading the source, `%% ref` kinds, the prose-agreement checklist.
- `references/persisting.md`: where diagrams live in lore and how they link to Quest.
- `scripts/`: `mermaid-check.mjs`, `diagram_lint.py`, `diagram_truth.py`, the generators `quest_graph.py`, `schema_er.py`, `repo_inventory.py`, and the opt-in `diagram_export.py`.
