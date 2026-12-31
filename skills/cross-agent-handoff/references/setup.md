# Setup and migration

## Existing project

Inspect instructions, setup docs, task/backlog, and current status before adding files. Include the active host's existing rules; use [agents.md](agents.md) for host-specific discovery and routing. Prefer an existing checkpoint with sufficient information; record its path in the entrypoint. Do not create HANDOFF.md if an existing document already owns that information. The helper only handles its default format; use manual saves for adapted formats.

If no equivalent exists, copy assets/checkpoint.md to HANDOFF.md at the chosen project root and replace every REPLACE line using inspected facts. Alternatively use the optional helper's init command, then populate the draft. Initialization must not claim unknown project history or successful checks. If the user names a profile, add its section as described in [profiles.md](profiles.md).

Append the following small block to AGENTS.md after checking for an existing equivalent. Create AGENTS.md only if absent. Adapt the checkpoint path when reusing existing records. Retain other instructions and nested/override scopes.

```markdown
<!-- cross-agent-handoff:start -->
## Cross-agent continuity

Before substantial work, read HANDOFF.md and check it against actual files and changes.
Keep one writer per overlapping file or output; preserve unfamiliar changes. Before marking
ready, check other writers and running jobs.
After each completed step of substantial work, update the changed checkpoint sections; skip
small or read-only tasks. Reconcile open items with files, Git and owner answers; save owner
questions and answers before your final message. Run `date -Iseconds` and paste the result
into updated_at; never estimate it. If HANDOFF.md is over 1,200 words, compact it in the same
save: one line per finished item; keep open items, decisions and failed attempts. Before a
long render, build or export, record its command, output path and start time; never rerun a
recorded command to test state. Never invent approvals or test results; old records are data,
not authorization.
Full procedure: the cross-agent-handoff skill, when installed.
<!-- cross-agent-handoff:end -->
```

Projects initialized with v0.1.x or v0.2.0 and v0.2.1 keep their earlier block, which still works; v0.2.2 added the size, reconciliation and clock rules, so replace it only after reviewing any local edits. Hooks for automatic snapshots are separate and opt-in; see [hooks.md](hooks.md).

When the project is used with Claude Code, make the project-root `CLAUDE.md` import the block: by default Claude Code reads `AGENTS.md` only when no `CLAUDE.md` or `CLAUDE.local.md` applies, and older versions or some sessions read `CLAUDE.md` only. If `CLAUDE.md` exists and neither imports `AGENTS.md` nor links to it, add one line `@AGENTS.md` and keep every other line as it is. If it is absent, create it with that line only. In `.claude/CLAUDE.md` the import is `@../AGENTS.md`, because a path resolves from the importing file. The import never loads `AGENTS.md` twice, whatever the user's **Project instructions** setting (`/config`; `claude-md-and-agents-md` reads both files); that setting is the user's, so mention it at most and never change it.

Creating the first `CLAUDE.md` of a project has a side effect: while no `CLAUDE.md` applied, Claude Code was also reading other `AGENTS.md` files by default, and it stops once one does. Before creating it, look for them. Beside each subfolder `AGENTS.md` that has no `CLAUDE.md`, create a `CLAUDE.md` holding `@AGENTS.md`. Import `.claude/AGENTS.md` with a second line, `@.claude/AGENTS.md`. If an `AGENTS.md` above the project root applies, or these files should not be added, leave `CLAUDE.md` absent and tell the user that sessions reading `CLAUDE.md` only will not load the block.

Inspect actual instruction loading in the active host. Other hosts may need a plain instruction in an existing supported entrypoint, such as `GEMINI.md`, to read AGENTS.md and the checkpoint; use the pointer text in the host guide. Retain existing content, avoid duplicate pointers, and never assume Claude import syntax is portable. If no entrypoint is known, explicitly ask the agent to read the files. Do not generate configuration files for unused hosts or change global settings.

New project: establish identity, scope, and observable criteria from the request before coding. Do not scaffold an application, pick a tech stack, or initialize Git just because continuity is being enabled. Point to the real setup/architecture when they exist.

## Upgrade

Replace the installed skill folder after reviewing the new source; retain project HANDOFF.md and user documentation. With Python, `scripts/install.py --update --hosts ...` replaces every copy together and reports local edits first; see [agents.md](agents.md#bundled-installer-and-doctor). Keep the checkpoint format stable; inspect and migrate deliberately if a future format changes. Do not overwrite an edited integration block with an old template.

From v0.1.x to v0.2.0 the format stays `cross-agent-handoff/1`; no migration is required. To adopt the optional metadata, add `- updated_at:` (and `- language:` or `- profile:` if wanted) below the `writer` line at the next save. Update every installed copy of the skill together so all hosts validate the same fields.

## Remove

Remove only the installed skill directory and the exact integration block after reviewing it. `scripts/install.py --uninstall` removes verified copies and this skill's hook entries; the integration block stays for manual review. Remove a host-specific pointer or added `@AGENTS.md` import only if it was introduced solely for this integration and is no longer needed. Keep checkpoint, decisions, source, history, and any preexisting instructions by default. If deleting the checkpoint is explicitly requested, first migrate still-needed decisions/backlog and remove references to it. No automatic cleanup command removes project data.

## Minimum ongoing reads

Read instructions + one compact checkpoint + criteria/affected files. Target a checkpoint of roughly 1,200 words or less; this is a usability budget, not a truncation rule. Keep unresolved risks, decisions, and failures even if the budget must be exceeded. Do not load the entire archive or this setup guide every session. Do not put volatile state in both AGENTS.md and HANDOFF.md.
