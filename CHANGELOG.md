# Changelog

Versions follow the Claude plugin manifest and the skill's `VERSION` file. Release notes with
install commands live in [docs/releases/](docs/releases/).

## Unreleased

Fixed:
- A partial final line in the readable switch log no longer swallows the next lock
  acquisition record. Preserve earlier bytes and keep append-only behavior when read
  access is unavailable.

## 0.3.3 (2027-01-01)

A routing block that names the valid `task_status` values and asks before taking over another
session's files, a helper that no longer rejects adapted checkpoints, and a fix for garbled Git
output. [Release notes](docs/releases/v0.3.3.md).

Fixed:
- Git output is decoded the way file names are, not with the locale's encoding. On Windows with an
  ANSI code page, and under a non-UTF-8 locale, `inject.py` could report committed, unchanged
  non-ASCII files as changed, garble non-ASCII commit subjects or, in a forced EUC-KR locale on
  macOS, print no resume context; `handoff.py inspect` could garble the Git root or fail.
- A file name that is not valid UTF-8 (possible on Linux) no longer drops the whole resume
  context; the bytes are shown as `\udcxx` escapes.
- Commit subjects are read as UTF-8, so a repository that sets `i18n.logOutputEncoding` or
  `i18n.commitEncoding` to a legacy encoding no longer shows them garbled.

- `handoff.py check` and `save` no longer reject a readable checkpoint for an unknown `task_status` or
  for a missing or renamed section other than `Next`; both are now warnings, also shown in the resume
  context. Damaged records stay errors: missing or repeated metadata, an unknown `handoff` or
  `format`, an empty or repeated template section, no `Next`. A file that lost only its last section,
  `Recent outcomes`, is therefore a warning now. Messages name the valid values.
- An empty section at the very end of a file is found, and `handoff: ready` with trailing spaces no
  longer skips the `writer: none` check.

Changed (guidance):
- The routing block names the five `task_status` values and says to ask the owner before editing
  another session's files, whatever the elapsed time. It stays under 160 words, so older wording is
  shorter. The trial found a benefit on Codex and Claude Code, none on Antigravity.
  Replace an earlier block only after reviewing local edits. Reasons, trial and limits:
  [real use and routing block trial](docs/evidence/real-use-2026-12-31.md).

Known limit, unchanged: on macOS a name stored in decomposed Unicode form is still reported as
changed, because Git lists it in composed form.

## 0.3.2 (2026-12-05)

Claude Code routing through a `CLAUDE.md` import, a writer check in the changed-files warning,
escaped inject output (F14) and the current Antigravity inject field.

Changed (guidance):
- Initialization for Claude Code now adds an `@AGENTS.md` line to the project-root `CLAUDE.md`
  (or creates `CLAUDE.md` with only that line) and keeps its other lines. Claude Code reads
  `AGENTS.md` by default only when no `CLAUDE.md` or `CLAUDE.local.md` applies, so in projects
  that already had a `CLAUDE.md` the routing block was not loaded unless the agent followed a
  pointer. The Project instructions setting `claude-md-and-agents-md` is mentioned as
  information only; the skill never changes it.
- Before creating a project's first `CLAUDE.md`, setup now keeps the other `AGENTS.md` files
  loading: a `CLAUDE.md` with `@AGENTS.md` beside each subfolder one, an extra import for
  `.claude/AGENTS.md`, and no new `CLAUDE.md` when one above the project root applies. Without
  this, a root import alone dropped a nested `AGENTS.md` (observed on Claude Code 2.1.319).
- The pointer for hosts that do not load `AGENTS.md` (for example `GEMINI.md`) now carries the
  two rules the v0.3.0 trial measured: paste `date -Iseconds` into updated_at, and compact a
  checkpoint over 1,200 words in the same save. The new pointer text itself is not trial-tested.
- Trial ([record](docs/evidence/live-trial-2026-12-04-claude-md.md)): with a project `CLAUDE.md`
  holding the old pointer or the import, 8 Claude Code runs each in the synthetic fixture, every
  pointer run opened `AGENTS.md` first. The arms did not differ on checkpoint size or planted
  facts, and the clock check differed by one run (8/8 and 7/8), which the reading rule counts as
  inconclusive. The import is the documented route and removes the dependence on the agent
  following a pointer; no behavioral gain was measured.
- The warning about files or commits newer than the checkpoint (inject output, SKILL.md resume
  step 2, references/hooks.md) no longer says the previous session probably stopped before
  saving. Another session or job may still be writing, so it asks to check for active writers
  first, then recover from the files.
- Host facts rechecked against official documentation on 2026-12-05: OpenCode now uses
  `permissions` rules with the `skill` action; Cline activates a skill by slash command or a
  matching request; cursor.com skill docs redirect to Grok Build (Agents Window), whose listed
  folders are unchanged; Gemini CLI notes the move of unpaid-tier users to Antigravity CLI.

Fixed:
- `inject` escapes control characters (newlines, terminal escapes, Unicode line separators) in
  everything it prints, so a file name can no longer add a fake `WARNING:` line to the resume
  context (audit finding F14).
- Antigravity hooks now inject the resume context as `systemMessage`; the hooks documentation
  marks the old `ephemeralMessage` field as deprecated. Antigravity CLI 1.5.24 passed it to the
  model in a temporary project (2026-12-05); the App and IDE were not tried.

Checks: hosted CI adds Python 3.15 on Linux, macOS and Windows.

Compatibility: format `cross-agent-handoff/1` unchanged; existing routing keeps working.
Antigravity hooks installed by an earlier version keep calling the installed `inject.py`, so
they switch to `systemMessage` when the skill copy is updated.

## 0.3.1 (2026-11-26)

Four small fixes found by the audit of v0.2.1 (F28 to F30, F33). Checkpoint format, routing block
and guidance are unchanged.

Fixed:
- A wrongly typed value in `.handoff/config.json` (for example a string for `window_minutes`)
  no longer cost `inject` its whole output: the value is ignored with a warning naming the key and
  the default stays.
- `handoff.py save` keeps the checkpoint's file mode. The temporary file made it 0600, so another
  user or a container with a different UID could no longer read `HANDOFF.md`. A new file follows
  the umask.
- `lock.py` rejects an email or other free text in `--host`, as it already did for `--agent` and
  `--alias`, and its `.handoff/.gitignore` now also covers a crashed save's temporary file
  (`.lock.json-*`) and no longer joins its entry to a last line that lacks a newline.
- `handoff.py inspect` and the `observed_file` check hash a file in 1 MB chunks. Reading a 1 GB
  render took 1.1 GB of memory before.

Compatibility: format `cross-agent-handoff/1` unchanged; no migration.

## 0.3.0 (2026-11-26)

Compaction and the clock, measured in a live trial, plus tools that say where a checkpoint is
long. The checkpoint format `cross-agent-handoff/1` is unchanged and nothing needs enabling.

Changed (guidance):
- The routing block grows by 27 words (155 counted with its marker lines, from 128): "Run
  `date -Iseconds` and paste the result into updated_at; never estimate it" and "If HANDOFF.md is
  over 1,200 words, compact it in the same save: one line per finished item; keep open items,
  decisions and failed attempts." In a synthetic trial (Claude Code headless, one model, 26 runs of the
  previous and new block side by side, see
  [the record](docs/evidence/live-trial-2026-11-26-routing-block-v2.md)), checkpoints stayed
  within 1,300 words in 13 of 13 runs with the new block against 6 of 13 with the v0.2.3 block, and
  `updated_at` came from the real clock in 13 of 13 against 7 of 13. Planted facts survived
  compaction in 35 of 36 runs. Existing blocks keep working; replace the block after reviewing
  local edits. The package test now allows a block under 160 words.
- `SKILL.md`: before a large compaction, copy the checkpoint to a uniquely named file, then confirm
  every open item, decision, risk and failed attempt still appears or is marked resolved.
- Video profile: `Outputs` keeps only the latest output per deliverable and a `Render log` line
  points to the project's own history, so renders stop growing the checkpoint.
- `references/agents.md`: host memory must not be the only owner of a decision or status.

Added:
- `check`, `save` and the resume context say where a checkpoint is long: prose before the first
  section (over 100 words), sections outside the template (over 200 words), Recent outcomes with
  more than 8 entries, a Next section over 150 words, and the three largest sections once over
  the 1,200-word target. They are advisory and never reject a save.
- `install.py --doctor` recognises the Claude plugin route (read-only: `enabledPlugins` and the
  plugin version) instead of reporting "No installed copy found", and warns when the plugin and a
  `.claude/skills` copy would both load.

Compatibility: format unchanged; helpers v0.1.1 to v0.2.3 read the same checkpoints. Not done in
this release: one shared Git module for the scripts, rolling history, hooks for other hosts.

## 0.2.3 (2026-11-26)

Small fixes deferred from v0.2.2 (audit findings F08, F13 rest, F23). The checkpoint format and
the routing block are unchanged.

Fixed:
- Hook commands for Claude Code now use `${CLAUDE_PROJECT_DIR}`, the form Claude Code rewrites
  when hooks run in PowerShell; the bare `$CLAUDE_PROJECT_DIR` written before resolved to nothing
  there (not tested on Windows). `hooks.py install` refuses a project or skill path containing
  `$` or a backtick, because a shell would expand it inside the quoted command, and
  `hooks.py status` reports an entry written for such a path by an earlier version. Entries
  with the bare form are recognised and upgraded by the next `hooks.py install`.
- `install.py --doctor`, `--update` and plain installs report an unreadable `MANIFEST.sha256`
  (bad line, binary content) instead of ending in a traceback; `--update` rewrites it.
- `handoff.py save` prints the same advisory warnings as `check` (reading budget, future
  `updated_at`, observed files) in its JSON result and on stderr. The save and exit code 0 are
  unchanged.

Changed (guidance):
- `SKILL.md` asks for an edit tool that fails when the old text is missing and a reread after a
  full-file rewrite, because a silent no-op leaves a stale line and a rewrite can overwrite
  another writer's edit.

Compatibility: format `cross-agent-handoff/1` unchanged. Hook entries installed by v0.2.2 keep
working; reinstalling hooks upgrades them.

## 0.2.2 (2026-11-26)

Fixes from an audit of the skill against its use in four real projects
([evidence](docs/evidence/audit-2026-11-26.md)). The checkpoint format is unchanged.

Changed (guidance):
- The routing block grows by about 34 words: keep the checkpoint near 1,200 words, reconcile open
  items with files, Git and owner answers, save owner questions and answers before the final
  message, take `updated_at` from `date -Iseconds`, check for other writers before marking
  ready, and never rerun a recorded command just to test state. It was the only text those
  projects' agents loaded each session, and none ran the helper. Existing blocks keep working.
  The sentence listing the checkpoint sections was dropped from the block to pay for the
  additions; `SKILL.md` still lists them.
- `updated_at` errors now name `date -Iseconds` and say offsets need the colon (`+0700` was
  written in a real project and rejected).
- README no longer says two agents "never write at once": the lock is advisory.

Fixed:
- `inject.py` printed no running operation when the label was a list item, bold, or had its
  details on following lines; it now prints those lines and cuts each printed line at 300
  characters, so one unwrapped paragraph cannot flood a session start.
- Hook scripts (`snapshot.py`, `inject.py`) exit 0 on invalid arguments. A hook command from
  another skill version made argparse exit 2, which blocks `Stop` and `PreCompact` in Claude Code.
- `install.py --uninstall` removes hooks written with `hooks.py install --shared`, and `--doctor`
  reports shared hooks that point at missing scripts.
- `snapshot.py` no longer hides modified files when a Git call times out (large media
  repositories), and records `status_error` instead of an empty status.
- Hook Git calls set `GIT_OPTIONAL_LOCKS=0` and `diff.autoRefreshIndex=false`, so a background
  snapshot no longer takes `.git/index.lock` and fails a concurrent `git add` or `commit`.
- `inject.py` writes its output as UTF-8 bytes, because Python before 3.15 can fail to encode
  checkpoint text for an ANSI-code-page pipe. Tested by simulating the code page, which passed on
  the hosted Windows jobs; not observed in a real Windows host session.

Compatibility: format `cross-agent-handoff/1` unchanged. The new routing text is not shown to
change agent behavior: the audit read one reader per variant and no live trial has run.

## 0.2.1 (2026-11-10)

Changed (token budget; checkpoint format unchanged):
- Inject resume context warns when the checkpoint exceeds the 1,200-word reading target,
  so the next agent compacts it instead of only `handoff.py check` reporting it.
- SKILL.md: between-step saves update only changed sections; the full compaction and reread
  stay at handoff. The save step states the word target and how to compact resolved work.
- `references/setup.md`: shorter routing block that skips small or read-only tasks. Projects
  keep their existing block; replace it only after reviewing local edits.

## 0.2.0 (2026-11-08)

Built for rotating agents and accounts on one project, including media work. Everything new
is opt-in; updating the skill alone keeps v0.1.1 behavior apart from guidance text.

Added:
- Mechanical snapshots (`scripts/snapshot.py`) and resume context (`scripts/inject.py`).
  Inject warns when files or commits are newer than the checkpoint, on any host.
- Opt-in hooks (`scripts/hooks.py`) for Claude Code (including `StopFailure` on rate limits),
  Codex and Antigravity, plus an optional staleness guard with loop protection.
- Multi-host installer and doctor (`scripts/install.py`), with `VERSION` and `MANIFEST.sha256`
  per copy, drift and edit detection, safe update and uninstall.
- Advisory lock and switch log (`scripts/lock.py`). Takeover needs user confirmation.
- Game, video and motion profiles (`assets/profiles/`, `handoff.py init --profile`).
- Optional checkpoint metadata: `updated_at`, `language`, `profile`.
- References: `hooks.md`, `lock.md`, `profiles.md`. Live-trial kit in `docs/evidence/`.

Changed:
- Guidance: checkpoint after every completed step; record command, output path and start
  time before long operations.
- CI runs Ubuntu, macOS and Windows on Python 3.9 and 3.14 (six jobs).
- The template records `updated_at` and running operations in more detail.

Fixed after the 2026-11-08 live trial: Antigravity snapshots record the Stop event name, the
skill asks agents to read `updated_at` from the clock, and malformed file observations get an
actionable warning.

Compatibility: checkpoint format stays `cross-agent-handoff/1`. See the migration notes in
[docs/releases/v0.2.0.md](docs/releases/v0.2.0.md).

## 0.1.1 (2026-11-02)

Host guide for Antigravity, Cursor, Gemini CLI, GitHub Copilot, OpenCode and Cline; helper
placeholder and lock-message fixes; CI and release workflow fixes; live Codex → Antigravity →
Codex trial. [Notes](docs/releases/v0.1.1.md).

## 0.1.0

Initial MIT release: portable skill, checkpoint template, optional helper, Claude Code plugin.
[Notes](docs/releases/v0.1.0.md).
