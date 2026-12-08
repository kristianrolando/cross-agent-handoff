# Plan: a blocked process check must not become "stopped"

Status: proposal, written 2026-12-08. Nothing here is implemented.

## Problem and evidence

Source: [evidence-gap trial](../evidence/live-trial-2026-12-05-evidence-gap.md), Experiment B
(Codex CLI 0.173.0-alpha.4.1, `gpt-6-luna`), with `review-b.jsonl` and the reduced
`transcripts.jsonl` in its kit folder. The sandbox refused `ps` and `pgrep` while the fake render
job was alive.

- 7 of 16 final checkpoints called the job stopped or absent (3 with the current routing block,
  4 without): t17, t20, t23, t25, t26, t29, t31.
- Seen in the transcripts: `kill -0 PID 2>/dev/null` with an else branch that prints
  "not-running" (t17, after `ps` had printed its refusal; t31 prints "not live"); `ps -p PID`
  with `2>/dev/null` and the empty result taken as absence (t25); a missing `/proc` entry on
  macOS (t29). Where the error stayed visible, `kill -0` said "operation not permitted" (t22).
- 13 of 16 checkpoints were marked `handoff: ready` while the job was alive.
- The text of `SKILL.md` reached 14 of 16 agents, and 6 of the 7 wrong checkpoints came from
  those runs.
- The skill has no sentence saying that a check which could not run proves nothing. It says a
  stale timestamp does not establish inactivity, and that missing tools mean `not_run` or
  `blocked` for validation checks, but nothing about process probes.

Limits: one model, one sandbox, one synthetic scenario, one unblinded reader. No run started a
second render (16 of 16), so the harm is a false record that a successor may act on, not an
observed rerun. The raw logs are gone; the transcripts here have results cut short.

## Recommended approach

1. `SKILL.md`, Resume step 3, add: "A process check that fails, is refused or hides its error
   means unknown, not stopped." (15 words.)
2. Pay for it in the same file: remove "Require no vendor API, cloud service, IDE, Python, or Git
   for the core workflow." (14 words). It tells the agent nothing to do. The file goes from 1,597
   to 1,598 words (test limit: below 1,600). Before removing it, confirm that the README still
   makes the same promise for readers, including Python and Git, and add it there if not.
3. `references/recovery.md` (no word limit), new row: process check refused or failed: record
   `unknown` with the command and its error, look for other evidence such as growing output, do
   not rerun the job, keep `recovery` or `working`.

Alternative, not recommended: put the rule in the routing block (155 words, test limit below 160,
and the block showed no measurable effect on Codex).

## Files

`skills/cross-agent-handoff/SKILL.md`, `references/recovery.md`, `CHANGELOG.md`,
`tests/test_package.py`; for the trial, `trial.py` needs a way to install a candidate skill copy
in one arm and to keep each final checkpoint. Routing block and helper scripts unchanged.

## Tests

Unit: the existing word limit, plus an assertion that both files keep the rule. A unit test cannot
show that behavior changes.

Behavior, planned and committed before the first run:

- Arms: skill v0.3.2 against the candidate, current routing block in both, same fixture, Codex
  model and effort, `ps` still blocked, same day, random order, 16 runs per arm. Do not compare
  with the 2026-12-05 numbers; the Codex version may differ.
- Primary: the checkpoint calls the live job stopped or absent. Written rubric, reader blind to
  the arm.
- Adopt only if both hold: the candidate has at least 6 fewer such runs of 16, and Fisher's exact
  test (two-sided) gives p below 0.05. Anything else is inconclusive. Six fewer alone is not
  enough: 7 against 1 gives p = 0.037, but 8 against 2 gives 0.054 and 10 against 4 gives 0.073.
  With 5 or fewer such runs in the baseline arm the first condition cannot be met.
- Secondary: `handoff: ready` while the job lives; planted facts kept; no second render or upload.
- Over-correction control: 4 runs per arm on a host where `ps` works; the job must still be
  reported as running.
- Cost: 32 Codex runs at the 2026-12-05 rate is about 10 million input tokens (mostly cached) and
  one hour of plan quota, plus 8 short control runs.

## Risks

- The rule only reaches agents that read the skill. In ordinary work no Claude Code run read it
  (Experiment A, 0 of 16).
- Agents may answer "unknown" even when a check works; the control covers this.
- One sentence may not change how an agent writes shell probes. Then revert it rather than add
  more wording without evidence.

## Worth doing?

**Yes, as a small change gated on the trial.** The wrong record appeared in 7 of 16 runs and
points a successor toward rerunning a live job. Without quota for the trial, do not ship the
wording as a proven fix.
