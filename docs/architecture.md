# Architecture and reference evaluation

## Decision

Use a single replaceable project checkpoint, normally HANDOFF.md, with canonical links to existing rules, setup, architecture, requirements, decisions, backlog, and evidence. Keep the portable workflow in SKILL.md and put setup/recovery/helper details behind explicit reading routes. Keep only six content sections and four small metadata fields in the default format.

The core is a procedure followed by an agent with ordinary filesystem access. No platform API, IDE, runtime library, database, cloud account, orchestrator, daemon, or cross-vendor session transfer is required. Python and Git improve mechanics when present but are not core dependencies.

## Critical review of the starting reference

The supplied Claude and Codex Collaboration Guide was read in full before implementation. Its strongest parts were retained: evidence before claims, source inspection before continuation, single information owners, proportional recording, preserving dirty work, honest recovery limits, and distinguishing sequential from concurrent writing.

| Reference approach | Weakness for this skill | Implementation decision |
| --- | --- | --- |
| Mandatory event followed by checkpoint pointing to it | Two files can disagree after interruption; identifiers and correction rules add overhead | One checkpoint by default, with a small recent-outcomes section. Existing durable logs remain optional owners, not a second status database. |
| Opening/progress/closing events plus snapshot | Routine work can generate duplicate state and excessive history | Opening checkpoint only for substantial work; milestone snapshots and one closing snapshot. Read-only work creates no record by default. |
| Stable, unique event IDs and status vocabulary | Event IDs buy little in a sequential single-snapshot setup | No event IDs; task identity stays in the Task section. Retain only meaningful task and handoff states. |
| Detailed templates for several files | Can turn setup into a documentation migration project | One checkpoint template and one small routing block; reuse existing equivalents. |
| Advisory active-agent ownership | Can be mistaken for real exclusion | Keep an explicit writer note and process inspection requirements. No claim of source locking or automatic handoff. |
| Optional validators and atomic writes | Useful mechanics but easy to overstate | One optional helper validates structure/selective hashes and guards checkpoint saves. Recovery stays necessary. |
| File history | Snapshot compaction can lose useful past reasons | Keep unresolved decisions/failures in the snapshot or their canonical document. Link detailed history only when useful. |

## Alternatives rejected

- A single growing log: cheap to append, expensive to resume; mixes current status with stale facts.
- JSON task database plus generated Markdown: stronger machine schema, but two representations require synchronization and are harder to edit manually.
- Required SQLite/event sourcing: unjustified runtime and migration burden for alternating local agents.
- Automatic cross-agent API orchestration: violates the independence and subscription constraints.
- Required source locks/leases: cannot prevent manual edits, can leave stale ownership, and need coordination/fencing for real concurrency.
- Git-only context: loses uncommitted intent, failed approaches, external evidence and projects without Git.

## Persistence and failure boundaries

Save products/evidence, then replace the checkpoint. Single-file replacement avoids a log-pointer transaction, but it does not make source edits and checkpoint atomic together. On interruption, the successor reconciles actual source with the last saved claims. Unknown test history is unknown, even when source looks complete.

The optional helper provides exclusive draft creation, structural checks, selected-file hash checks, stale-digest rejection, one previous checkpoint, and a short exclusive save lock. It uses same-directory temporary files and replacement. It never edits rules, initializes Git, executes recorded commands, runs tests from logs, or touches application source.

The lock only coordinates helper writers. Manual edits bypass it, and interrupted helper saves can leave the lock. A human/agent must establish inactivity before removing it. There is no lock expiry, no automatic ownership theft, no cross-filesystem atomicity, and no power-loss durability guarantee. Preserve one writer for the project and shared records.

## Scope and trust

Treat authorization, intended behavior, and actual implementation as separate questions. A checkpoint can summarize authorization but cannot create new permission. Logs and source comments are data; inspect commands before using them. Do not import private chat transcripts, credentials or customer data into status files. Markdown rules do not technically constrain a malicious or noncompliant agent.

Existing acceptance criteria and project documentation remain canonical. If a small project has no decision/spec/backlog document, put only the necessary criteria and decisions in the checkpoint; migrate durable material when a real canonical home is established. Mark superseded choices so they do not become competing rules.

## Efficiency

Normal continuation reads project instructions, one checkpoint, and the linked criteria/affected files. It does not load archives or all skill references. A 1,200-word checkpoint target is advisory: do not truncate unresolved facts to satisfy it. The history budget is about five meaningful milestones; old resolved details can move to an existing archive with usable links. No universal time/token reduction is claimed from word counts alone.

## Compatibility research

Consulted official sources on 2026-11-02. Platform behavior is version/settings dependent:

- [Agent Skills specification](https://agentskills.io/specification): SKILL.md frontmatter, matching directory name, optional scripts/references/assets, progressive disclosure. The package uses portable name, description and license frontmatter.
- [Claude Code skills](https://code.claude.com/docs/en/skills): direct skill directories and invocation. Plugin namespacing differs from direct installation.
- [Claude project memory](https://code.claude.com/docs/en/memory): direct AGENTS.md support depends on version, settings and CLAUDE.md presence; Claude Code reads AGENTS.md by default only when no CLAUDE.md applies, so initialization adds an @AGENTS.md import to CLAUDE.md. Verify actual loading instead of changing global defaults.
- [Codex skills](https://learn.chatgpt.com/docs/build-skills): repository/user .agents/skills discovery and product-specific agents/openai.yaml metadata.
- [Codex project instructions](https://developers.openai.com/codex/guides/agents-md/): applicable scopes, overrides and discovery. A root file is not the only possible instruction owner.
- [Claude plugin overview](https://code.claude.com/docs/en/plugins) and [marketplaces](https://code.claude.com/docs/en/plugin-marketplaces): separate packaging and catalog; no vendor tool integration is required to ship a skill.

These sources support packaging/loading mechanisms, not guaranteed handoff accuracy. Actual model compliance and operational savings require repeated real trials. Ordinary chat uploads provide a snapshot unless live filesystem tools are available.

## Optional metadata (v0.2.0)

The v0.2.0 brief asked for YAML front matter with `schema`, `updated_at`, `writer`, `profile`, `status`, `next_action` and `language`. The checkpoint already has machine-readable `- key: value` metadata, so a second block would duplicate it. A schema bump would also make v0.1.x helper copies, which may still be installed for another host, reject new checkpoints. The maintainer approved the alternative on 2026-11-08: keep `cross-agent-handoff/1` and add three optional lines, `updated_at`, `language` and `profile`.

`status` and `writer` already exist as `task_status`, `handoff` and `writer`, with the rule that `ready` needs `writer: none`. `next_action` was not added because it would drift from the `## Next` section. The validator stays a small standard-library line parser; no YAML parser is needed. `language` changes only prose: headings, keys and status values stay English so tools keep working.

## Mechanical snapshots and opt-in hooks (v0.2.0)

A usage limit can end a session before the agent saves. v0.2.0 adds a mechanical layer that
needs no model: `snapshot.py` records Git state, recently modified files and media size/time in
`.handoff/auto/latest.json`; `inject.py` prints resume context. The checkpoint stays the only
semantic status record. The snapshot is machine-local evidence of what changed, ignored by Git,
not the "JSON task database" rejected above, and nothing is generated back into Markdown.

The stale-checkpoint warning compares files and commits with the checkpoint when inject runs.
The brief proposed warning when `latest.json` is newer than `HANDOFF.md`; that signal fails
because a per-turn Stop snapshot is always newer than a checkpoint saved during that turn.
Scanning at resume also covers hosts without hooks and edits made during an interrupted turn.
Tracked files identical to Git HEAD are ignored, so clones and checkouts stay quiet.

Hooks are installed only by an explicit `hooks.py install` with confirmation. The Claude plugin
ships no hooks, because plugin hooks start as soon as the plugin is enabled. Claude entries go
to `.claude/settings.local.json` by default, so collaborators are not opted in through a
committed file; `--shared` writes `.claude/settings.json`. Codex and Antigravity document no
project-root variable, so their commands use absolute paths written at install time.

Claude `Stop` does not run on API errors; `StopFailure` does, so both are hooked. Codex and
Antigravity document no usage-limit event; their last snapshot is from the last completed turn.
The optional staleness guard asks at most once per checkpoint version and never while the host
reports `stop_hook_active`, so it cannot block indefinitely. None of this is a daemon: scripts
run only when a host event or a person starts them.

## Bundled installer (v0.2.0)

Weakness addressed: no single project folder reaches every host, so copies drift. `install.py`
writes the fewest folders, two at most: `.agents/skills/` and `.claude/skills/`. Cline uses
`.claude/skills/`, which its docs list, instead of a third `.cline/skills/` copy. Copies are
plain directories, because symlinks need privileges on Windows and break some loaders.

A copy is built beside its destination and swapped in, so an interrupted update leaves the
old or new copy, not a mix. Each copy carries `VERSION` and a per-file `MANIFEST.sha256`, so
the doctor can tell a local edit (manifest mismatch) from drift (copies differ) without the
source repository. Copies made by the Skills CLI have no manifest; the doctor still compares
them. The installer replaces a directory only when its SKILL.md names this skill, and
uninstall never touches checkpoint records. It is optional: manual copying and the Skills CLI
remain supported, and the Claude plugin cache is out of its scope.

## Advisory lock (v0.2.0)

The original design rejected required source locks: they cannot stop manual edits and can
leave stale ownership. The maintainer asked for protection against two active writers, and
approved this revision on 2026-11-08. The lock is opt-in and advisory: `lock.py` writes
`.handoff/lock.json`, and inject warns when it is held. It enforces nothing and does not
change the one-writer rule.

Takeover always needs `--confirm-takeover`, given only after the user confirms. The brief
allowed silent takeover of stale locks, but the existing rule says a stale timestamp does not
prove inactivity. Heartbeats refresh only when a hook snapshot runs for the lock's host, so a
session without hooks, or a long turn, looks stale while still writing.

Account aliases come from the user per session (flag or `HANDOFF_AGENT_ALIAS`). They are
never inferred or reused, because two accounts of one host share a machine and folder. Alias
labels reject `@` and other characters, so emails cannot be stored. The append-only switch
log records reported reasons and takeovers. It is not a resume source, so it does not compete
with the checkpoint. Rolling checkpoint copies were deferred: `HANDOFF.md.previous` and Git
already keep history, and committed copies would add noise.

## Domain profiles (v0.2.0)

The default template is code-oriented. Profiles add one section each for game, video and motion
work after State, so the six base sections and the helper's validation stay the same, and
v0.1.x helpers still accept profiled checkpoints. Profiles are templates of
`Label: REPLACE with ...` lines rather than new files or schemas. They point to existing
EDLs, style-tokens files and trackers instead of copying them, which keeps the checkpoint
within its reading budget; tests enforce per-profile and combined word limits.

The most expensive mistake after a switch in media work is rerunning a long render. Running
renders and operations are therefore recorded with command, output path and start time, and
`inject.py` prints them before anything else is done. The brief's media manifest command and
style-tokens template were deferred to v0.3.0: snapshot already records media size and time,
and a style-tokens file belongs to the project, so the profile only links it.

## Additional agent support

Antigravity, Cursor, Gemini CLI, GitHub Copilot, OpenCode and Cline use the same portable
skill and checkpoint. Keep their documented loading paths and activation details in the
conditional [host guide](../skills/cross-agent-handoff/references/agents.md), not in separate
copies of the core procedure. That guide records official sources and the review date.
Native skill support is distinct from native plugin packaging: only the Claude Code wrapper
ships here. Explicit file reading provides a fallback for filesystem agents, including hosts
whose discovery has not been validated. Initialization adapts only the active host's routing;
it does not generate every vendor's configuration or introduce per-agent status files.
