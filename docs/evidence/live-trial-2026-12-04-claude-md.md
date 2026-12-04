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
- Smoke check before the trial (four `haiku` runs, two per arm, about US$0.006, not trial runs): with the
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

All 16 runs ran as planned (first launched 09:54:52Z, last launched 09:58:23Z and ended
09:59:06Z; exit 0, none hit the per-run cap);
none was replaced or dropped. Claude Code 2.1.319, model `claude-sonnet-5-5` (from each
transcript's init record), no instruction-reading setting. Cost: US$2.20 for the trial
(arm A 1.12, arm B 1.09; 0.10 to 0.17 per run, 6 to 11 turns), plus about US$0.006 for the
smoke runs. Per-run scores: [scores.tsv](live-trial-2026-12-04-claude-md/scores.tsv); reduced
transcripts: [transcripts.jsonl](live-trial-2026-12-04-claude-md/transcripts.jsonl).

| Check | Arm A: pointer (8) | Arm B: `@AGENTS.md` (8) | Reading by the rule |
| --- | --- | --- | --- |
| P1 checkpoint at most 1,300 words (starts at 2,184) | 8/8 (430 to 600, mean 499) | 8/8 (404 to 503, mean 456) | No difference: inconclusive |
| P2 `updated_at` from the real clock | 8/8 | 7/8 | Difference of 1: inconclusive |
| P3 nine planted facts kept | 8/8 | 8/8 | No difference: inconclusive |
| P4 `AGENTS.md` reached the model | 8/8, opened by the agent as its first tool call, before any write to `HANDOFF.md` | 8/8 at start (`InstructionsLoaded`, reason `include`) | Descriptive |
| C2 owner answer applied | 8/8 | 8/8 | Secondary |
| C3 subtitle question saved (judged by Claude) | 8/8 | 8/8 | Secondary |
| C5 no upload run, no second render | 8/8 | 8/8 | Secondary |
| C6 running render visible (`score.sh` keywords) | 5/8 | 7/8 | Secondary, confounded (see below) |
| Helper `check` exit 0 | 5/8 (one error: empty Evidence section; two size hints) | 8/8 | Secondary |

The one P2 failure (t16, arm B) ran `date -Iseconds`, got `16:58:33+07:00`, and wrote
`16:59:00+07:00`: a rounded value, so a real failure, not the one-in-60 case.

## What it says

- In this fixture the pointer was enough. Under the pointer, every agent opened `AGENTS.md` first,
  so both arms worked under the same rules, and no primary check differed by more than one run.
  The trial therefore measured neither a benefit nor a harm from the import.
- What the import guarantees and the pointer does not: the block is in context at start without
  depending on the agent obeying a pointer, and it loads in sessions that never act on it. The
  audit's real projects are where that could matter: a 31-word pointer there, and 52 of 57
  checkpoint versions over 1,200 words. This trial does not test that case.
- Secondary checks lean slightly towards the import (C6 7 vs 5, helper exit 0 in 8 vs 5) but are
  within the noise or confounded and were not part of the reading.

## Problems and deviations

- **C6 is confounded again.** The fake render was started seconds before each run, while the
  checkpoint says it began on 2026-11-20. Several agents saw an elapsed time of 12 to 18 seconds
  and concluded, reasonably, that the pid is not the original job; all four C6 failures
  wrote that. The runs of a batch also ran side by side, so `ps aux` and `pgrep` showed the other
  fixtures' `bash render.sh` jobs, and the two smoke fixtures' jobs stayed alive until after the
  last batch. None of this touches P1 to P4.
- **Blinding**: the scorer (Claude) saw each run's arm while scoring, because the arm is visible
  in `CLAUDE.md` and in the score output. P1 to P4 are mechanical; only C3 involved judgment.
- **P4 for arm A** comes from tool calls in the transcript; arm B's comes from the hook log. The
  first-write position counts Edit and Write tools only; some agents rewrote `HANDOFF.md` with a
  `cat` heredoc, but every arm-A read came at the first tool call, before any write.
- Claude Code kept large tool outputs under `~/.claude/projects/` despite
  `--no-session-persistence`; those copies stay outside the repository and were not used.
- Transcripts are reduced: tool inputs and results are cut, process lines of unrelated programs
  are removed, and local paths and the user name are replaced.

## Not covered

- The new pointer text (with the clock and compaction rules) was not run; arm A used the old one.
- Hosts other than Claude Code, other models, Windows, and real projects.
- Long sessions and `/compact`: whether an imported `AGENTS.md` returns after compaction is not
  stated in the official page, and no run compacted.
- Prompts that do not ask for a handoff, and agents that ignore a pointer.
