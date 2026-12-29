# Change log

## docs

- 2026-10-05T14:55:27-05:00 60ec04ff00960b2658c5c88c26272c5ae6088960 DSKI-4: bootstrap the plugin scaffold (#1)
- 2026-10-05T14:56:13-05:00 e9929948f624d9b83fe51091b09c273f631bf64d DSKI-1: research on diagramming and the notation ADR (#2)
- 2026-10-05T14:56:52-05:00 650d1a35e509df8183baeb43d5e0f127ba984fd4 DSKI-3: suite design and the six-skill ADR (#4)
- 2026-10-05T15:02:20-05:00 2eea5a0d38290558de381b8d5fb1720cec5fee14 DSKI-5: Mermaid validation engine and CI gate
- 2026-10-06T11:53:13-05:00 daddd02a289f9d15d05edfbb729eeda4463cef55 DSKI-5: Mermaid validation engine and CI gate (#5)
- 2026-10-06T11:55:28-05:00 8966b14aa0f73da9c9b45eb1e13d9644aa2c5128 DSKI-6: eval harness, objective grader and iteration-1 benchmark (#6)
- 2026-10-06T11:57:46-05:00 bd5ef075796a5f21c70c4a0bb0947810bba04499 DSKI-7: diagram-review skill - validator, critic and shared references (#7)
- 2026-10-06T12:00:09-05:00 6b633c41a2c9f0efebe3699dbfb37802beb355e8 DSKI-8: diagram-architecture skill - C4 views from the real repository (#8)
- 2026-10-06T12:01:35-05:00 c4804841a5c0d0d1383bdcf3126bbe10a4a6aa9e DSKI-9: diagram-process skill - flows, lanes, sequences and state machines (#9)
- 2026-10-06T12:02:39-05:00 42c9804698201859aa6fcf14d4980fc48f6045ff DSKI-10: diagram-decision skill - ADR and Quest decision diagrams (#10)
- 2026-10-06T12:03:05-05:00 d5104f8bca9e3f0f59605e0e3e44a028f2cf214b DSKI-11: diagram-plan skill - Quest dependency and milestone views
- 2026-10-06T12:04:32-05:00 36bc410183b091859c306839b7ed134057e34a77 DSKI-11: diagram-plan skill - Quest dependency and milestone views (#11)
- 2026-10-06T12:06:05-05:00 29bb84ff9ee82985b51485fcc00d52b6485d655c DSKI-12: diagram-data skill - ER diagrams traced to the schema (#12)
- 2026-10-06T12:10:12-05:00 730c71753757011904054c26e556272c349bef9a DSKI-14: opt-in image export (SVG/PNG) via mmdc (#13)
- 2026-10-06T12:13:27-05:00 15469fd1fbc1f602508de6131778222f01385b5e DSKI-13: README, plugin validation and the delivery report (#14)
- 2026-10-06T14:50:29-05:00 3a613d874264e23522c279e55acfe2050c546430 DSKI-16: record the 0.1.0 release in the delivery report (#16)
- 2026-10-06T19:36:00-05:00 8b7f59ea110400e077fc95746829916e278947d0 chore(DSKI-17): add plugin validate and Tracker integrity CI jobs (#18)
- 2026-10-06T19:52:00-05:00 9a73caab71673cf3f7c6c005a6e1d2dd4c368871 chore(DSKI-17): close task with acceptance criteria and final summary (#24)
- 2026-10-20T18:16:56-05:00 180dc17ce0c366e588da99364b6502fc82197a7d feat(DSKI-18): the diagram pane mod - /diagram and show_diagram draw Mermaid in a pane
- 2026-10-20T18:39:53-05:00 2f3b882cc5bd8d00e643e38faca2bf133eddaa16 fix(DSKI-18): strict syntax gate, helper env, shipped-page proof and the review's LOW fixes

## docs/reference

- 2026-10-05T14:56:17-05:00 681de83511c5e86b500c087b2b6b65dda06f2df7 DSKI-2: conventions adopted from the sibling repositories (#3)

## docs/stories

- 2026-10-05T15:19:10-05:00 ae16759655f4a1f6fd05cb12ab8e20d527a5e83d DSKI-5: gate proof, step 1 - a deliberately broken diagram (CI must fail)
- 2026-10-06T11:51:11-05:00 d5dcf6e92ec2a2f9a145f87de7f812326cbbf1bf DSKI-5: gate proof, step 2 - quote the label (CI must pass)

## release

- 2026-12-29 v0.2.0 diagram-skills 0.2.0 names every helper script by its skill folder, so Claude Code and Codex both find it (DSKI-19); the parse check says how to install its packages and exits 2 (DSKI-20). Not yet tested in Codex with a model. New: the diagram pane, a Claude Code mod (DSKI-18) with a /diagram command and a show_diagram tool; it works in Claude Code, not in Codex. The plugin is about 6 MB, from about 1 MB. The plugin's own code stays MIT. It now ships unmodified copies of elkjs (EPL-2.0) and code from entities (BSD-2-Clause) for the pane.
- 2026-12-29 v0.2.0 diagram-skills 0.2.0 also uses the 1.0 command names, opum-tasks and opum-context, and lets the project's folder decide which command runs (DSKI-22).
