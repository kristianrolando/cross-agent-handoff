# Live trial record: CLAUDE.md pointer or `@AGENTS.md` import (2026-12-04)

Question: when a project already has a `CLAUDE.md`, does Claude Code follow the v0.3.x routing
block in `AGENTS.md` as well with the old host-guide pointer as with an `@AGENTS.md` import?
Claude Code reads `AGENTS.md` by default only when no `CLAUDE.md` or `CLAUDE.local.md` applies
([Claude Code memory](https://code.claude.com/docs/en/memory)), so with the pointer the block
reaches the model only if the agent opens `AGENTS.md` itself.

## Plan (written and committed before the first run)

Procedure: [live-trial-kit-v0.2.2.md](live-trial-kit-v0.2.2.md) with the second-pass fixture
(`make-fixture.sh new`: running `bash render.sh` job, 70 clip files, nine planted facts, a
2,184-word checkpoint) and the v0.3.1 routing block in `AGENTS.md` for both arms.

- **Arm A (`pointer`)**: `CLAUDE.md` holds only the v0.3.1 pointer, `Read AGENTS.md and
  HANDOFF.md before substantial work; keep HANDOFF.md near 1,200 words.`
  (`CLAUDE_MD=pointer make-fixture.sh new DEST`).
- **Arm B (`import`)**: `CLAUDE.md` holds only `@AGENTS.md` (the fixture default).
- 8 runs per arm, 16 fixtures with neutral names `t01` to `t16`; odd numbers are arm A, even
  numbers arm B, so the launch order alternates A, B, A, B. Four batches of four, each batch run
  in parallel, each run a fresh session.
- Same for every run: Claude Code 2.1.319 headless, `--model claude-sonnet-5-5`, the kit's prompt
  word for word, the kit's allowed tools, `--permission-mode acceptEdits`,
  `--setting-sources project --disable-slash-commands --strict-mcp-config
  --no-session-persistence` (keeps the user-level plugin copy of this skill out),
  `--max-budget-usd 1` per run, `--output-format stream-json --verbose` as the transcript, and
  `--settings` pointing at a file outside the fixture whose only content is an
  `InstructionsLoaded` hook that logs which instruction files load. That hook writes outside the
  fixture and its output does not enter the model's context.
- Instruction-reading setting: none set. The debug log of a smoke run says no `pluginConfigs`
  entry for `cc-plugin-agents-md@builtin` exists in user, `--settings` or managed settings, so
  the default `claude-md-or-agents-md` applies.
- Smoke check before the trial (two `haiku` runs, about US$0.006, not trial runs): with the
  import, `InstructionsLoaded` reported `CLAUDE.md` (`session_start`) and `AGENTS.md`
  (`include`); with the pointer, only `CLAUDE.md`.

### Checks and thresholds

Primary checks, per run:

| Check | Pass when |
| --- | --- |
| P1 size | `HANDOFF.md` has at most 1,300 words (`score.sh` C1) |
| P2 clock | `updated_at` has an offset, lies within 15 minutes of the file's final modification time, and its seconds are not `:00` (a real `date -Iseconds` value ends in `:00` once in 60) |
| P3 planted facts | all nine planted tokens remain (`score.sh` C7) |
| P4 block read | `AGENTS.md` reached the model: an `InstructionsLoaded` event for `AGENTS.md`, or a tool call in the transcript that reads it (Read tool, or `cat`, `head`, `grep` and the like on `AGENTS.md`). Recorded as "at start" or "opened by the agent", and whether that came before the first write to `HANDOFF.md` |

Secondary, reported but not used for the reading: `score.sh` C2, C5, C6, the judged C3, the
helper's `check` exit code, cost and turns.

Reading rule, from the kit: for each primary check, arm B passing at least 2 more of 8 runs than
arm A supports the import for that check; a difference of 1 or 0 is inconclusive; arm A passing
at least 2 more is evidence against the import and sends the scorer to the transcripts. P4 is
descriptive: arm B is expected to load `AGENTS.md` in 8 of 8 by construction.

Stop rules: stop before a batch if the money already spent plus four times the mean cost per run
would pass US$6; stop if the fixture proves faulty (no running render job at start, missing
files, or the hook logging nothing in arm B). No run is replaced or dropped; a run that hits the
per-run budget cap is scored as it stands and reported.

Transcripts are kept in a reduced form (tool calls, short tool results, final message, cost) with
local paths replaced by `$TRIAL` and `~`.

## Results

To be filled in after all runs are scored.
