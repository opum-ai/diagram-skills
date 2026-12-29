# Which tracker and docs command

The skills write the 1.0 names: `opum-tasks` (tasks, decisions, milestones) and `opum-context` (the docs
bundle). Before 1.0 they were `quest` and `lore`, with the same subcommands. The project's folder decides
which to run, not only what is installed. Tasks use `.opum/tasks` (old: `.quest`); docs use `.opum/context`
(old: `.lore`). Decide each of the two separately.

| The project has | Do this |
|---|---|
| the 1.0 folder, or both folders | `opum-tasks` / `opum-context` |
| only the old folder, old command installed | `quest` / `lore` |
| only the old folder, old command missing | the 1.0 command, for reading only (it refuses to write there); say that moving the project is possible, and ask first |
| neither folder | say the project has no tracker (or docs bundle), and ask first before starting one |

## Moving or starting a project is the person's decision

`opum-tasks migrate` and `opum-context migrate` move a project to the 1.0 folders, and `opum-tasks init` and
`opum-context init` start one. Name them to the person, and ask first. Never run them unasked, also when a
command's own error message says to run one.

A `quest` or `lore` of version 1.x is the 1.0 command under the old name. In a project with only the old
folder it reads, but every write exits 6 and names `migrate`. Then nothing was saved: say so, and ask the
person what to do.

If the command you need is not installed, say which one and how to add it: `opum add tasks` or
`opum add context`. Install nothing yourself.
