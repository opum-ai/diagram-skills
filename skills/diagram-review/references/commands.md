# Which tracker and docs command

The skills write the 1.0 names: `opum-tasks` (tasks, decisions, milestones) and `opum-context` (the docs
bundle). Before 1.0 they were `quest` and `lore`, with the same subcommands. The project's folder decides
which to run, not only what is installed. Tasks use `.opum/tasks` (old: `.quest`); docs use `.opum/context`
(old: `.lore`). Decide each of the two separately.

| The project has | Do this |
|---|---|
| the 1.0 folder, or both folders | `opum-tasks` / `opum-context` |
| only the old folder, old command installed | `quest` / `lore` |
| only the old folder, old command missing | the 1.0 command, for reading only (it refuses to write there), and name `opum-tasks migrate` / `opum-context migrate` |
| neither folder | say the project has no tracker (or docs bundle); `opum-tasks init` / `opum-context init` starts one |

If the command you need is not installed, say which one and how to add it: `opum add tasks` or
`opum add context`. Install nothing yourself.
