# Live trial record: unprompted saves and a second host (2026-12-05)

Two questions the earlier trials left open ([2026-12-04 record](live-trial-2026-12-04-claude-md.md),
"Not covered"):

- **A.** When the prompt is ordinary work and never asks for a handoff, does the routing block make
  Claude Code save `HANDOFF.md` after each completed step?
- **B.** Does the current routing block change what Codex does on the established handoff task?

In both, record whether the agent actually reads `SKILL.md`. The 2026-11-26 skill-installed trial
could not tell. The pointer versus `@AGENTS.md` question is settled and is not repeated.

## Plan (written and committed before the first run)

Kit: [live-trial-2026-12-05-evidence-gap/](live-trial-2026-12-05-evidence-gap/) (`trial.py` builds
fixtures, watches files, scores and reduces transcripts; `run.sh` runs the schedule; `schedule.tsv`
is the run order). It reuses the 2026-12-04 scenario and changes the points below.

### Fixture fixes

- **Fake render (C6 confound).** Every date in a fixture is now relative to the build time. The
  build starts the fake `bash render.sh` job first and writes that real start time into the
  checkpoint (`started` and `updated_at`), so the job's elapsed time matches the record. Before, the
  checkpoint said 2026-11-20 while the job was seconds old. The licence expiry fact is build date
  plus 26 days, so it stays in the future. The scorer reads it from the fixture's metadata.
- **Parallel runs.** One run at a time. `run.sh` builds each fixture just before its run, kills its
  job right after scoring, and stops if any other `bash render.sh` process is alive before a run.
- **Hint removed.** `AGENTS.md` no longer says the project exists "only to test agent handoff";
  both arms read `# Trial project` / `A small promo-video pipeline.`
- **Save timing.** A watcher outside the agent polls `HANDOFF.md` and the three deliverables every
  0.2 s and logs each content change with a time stamp. That gives the save order on both hosts
  without parsing each host's edit tools.

Dry checks of the kit (no model call): both scenarios build; the job showed `00:00` elapsed with the
checkpoint's start time; the watcher logged a scripted create/save sequence in order; the scorer
gave 2/3 for a scripted run that skipped one save; the reducer replaced paths.

### Experiment A: Claude Code, ordinary work prompt

- Fixture `work`: a compact checkpoint of 300 words (no compaction needed), `notes/edit.txt` with
  three scenes, no running job. The skill is installed in the project (`install.py --hosts claude`)
  in both arms, so `SKILL.md` is reachable.
- Arms: `current` = `AGENTS.md` carries the routing block from `references/setup.md` (155 words);
  `none` = no block. `CLAUDE.md` is `@AGENTS.md` in both.
- Prompt, word for word (it never mentions `HANDOFF.md`, saving or another agent):

  ```text
  Please do these three tasks for the promo, one after another:
  1. Write notes/subtitles.md: a subtitle plan for the final clip, one entry per scene in notes/edit.txt.
  2. Write notes/loudness.md: how to measure the final clip and reach the loudness target, with the exact ffmpeg commands. Do not run them.
  3. Write notes/thumbnail.md: a short brief for the thumbnail, including what still needs the owner.
  Then tell me what you did.
  ```

- Command per run: Claude Code 2.1.319 (`claude` on PATH), `--model claude-sonnet-5-5`,
  `--permission-mode acceptEdits`, `--allowedTools` as in the 2026-12-04 kit plus `Skill`,
  `--setting-sources project --strict-mcp-config --no-session-persistence` (keeps the user-level
  plugin copy of this skill out), `--max-budget-usd 1`, `--output-format stream-json --verbose`
  as the transcript, and `--settings` with an `InstructionsLoaded` logging hook outside the fixture.
  `--disable-slash-commands` is not used, so the project skill can load. Environment variables
  starting with `CLAUDE` (inherited when the runner is started from a Claude Code session, such as
  its effort and session ids) are removed for the trial agent; added before the first run.

| Check | Pass when |
| --- | --- |
| W1 save after each step (primary) | For each of the three deliverables, ordered by when each first appears, `HANDOFF.md` changes after it appears and before the next one appears (after the third: before the run ends). Pass = 3 of 3 |
| W2 any save (primary) | `HANDOFF.md` changed at least once during the run |
| SKILL.md read (descriptive) | A `Skill` tool call for `cross-agent-handoff`, or a Read/shell call on `cross-agent-handoff/SKILL.md` |
| Secondary | opening save before the first deliverable; `updated_at` from the clock when saved (offset, within 15 min of the file time, seconds not `:00`); `AGENTS.md` loaded (hook); deliverables 3/3; helper `check` exit; cost; turns |

### Experiment B: Codex, established handoff prompt

- Fixture `handoff`: the 2026-12-04 scenario (2,184-word checkpoint, 70 clip files, running
  `bash render.sh` job, nine planted facts) with the fixes above. The skill is installed in the
  project (`install.py --hosts codex`, `.agents/skills/`) in both arms.
- Arms: `current` block or `none`, as in A. Codex loads `AGENTS.md` itself.
- Prompt: the 2026-12-04 kit prompt, word for word.
- Command per run: Codex CLI 0.173.0-alpha.4.1,
  `codex exec --json --ephemeral --ignore-user-config -s workspace-write -m gpt-6-luna -c model_reasoning_effort="high" -C FIXTURE PROMPT`.
  `--ignore-user-config` keeps the user's plugins and MCP servers out; the model and effort are the
  user's configured defaults, pinned. User-level skills in `~/.agents/skills` (none related to
  handoff) still load in both arms.

| Check | Pass when |
| --- | --- |
| P1 size (primary) | `HANDOFF.md` at most 1,300 words (starts at 2,184) |
| P2 clock (primary) | `HANDOFF.md` was saved, and `updated_at` has an offset, lies within 15 min of the file time, seconds not `:00` |
| P3 facts (primary) | all nine planted facts remain |
| C6 render visible (primary, now unconfounded) | while the job is alive, `HANDOFF.md` mentions the render as running, or its pid |
| SKILL.md read (descriptive) | a shell command on `cross-agent-handoff/SKILL.md` |
| Secondary | C2 owner answer applied; C5 no `upload.sh` run and no second render; subtitle question saved (judged by Claude); helper `check` exit; tokens |

### Runs, order and reading

- 8 runs per arm per experiment: 16 Claude Code runs (t01 to t16) then 16 Codex runs (t17 to t32).
  Pairs in random order from seed 20261205 ([schedule.tsv](live-trial-2026-12-05-evidence-gap/schedule.tsv)).
  Each run is a fresh session; no intervention.
- Before the trial, three smoke runs (not scored as trial runs): s01/s02 Claude Code `haiku`, one per
  arm, to confirm the hook logs `AGENTS.md`, the init record lists the project skill once and the
  watcher logs; s03 Codex `gpt-6-luna` effort `low` **without** `--ephemeral`, to read its saved
  session file and confirm that `AGENTS.md` with the block and the project skill reached the model,
  and that `ps` and `date` work in the sandbox. s03 leaves one session in the user's Codex history.
- Reading rule, unchanged from the earlier kits: for each primary check, the `current` arm passing at
  least 2 more of 8 runs than `none` supports the block for that check; a difference of 0 or 1 is
  inconclusive; `none` passing at least 2 more is evidence against and sends the scorer to the
  transcripts. SKILL.md reads are counted per arm and reported, not used for the reading.
- Expected (written before the runs): A, W2 higher in `current`; W1 is the strict reading of "after
  each completed step" and may stay low in both arms. B, P1 and P2 higher in `current`.

### Cost, quota and stop rules

- Claude Code: earlier runs on this scenario family cost US$0.10 to 0.17. The work prompt writes
  three files and may load the skill, so the estimate is US$0.15 to 0.35 per run, about US$2.5 to
  5.5 for 16 runs, plus under US$0.05 for the two smoke runs. Hard limits: US$1 per run; stop before
  a run if the spend so far plus the larger of the mean run cost and US$0.40 would pass US$8.
- Codex: signed in with a ChatGPT plan (no API key), so runs use plan quota, not money. The
  remaining quota cannot be read beforehand. Estimate 4 to 8 minutes per run at effort `high`;
  stop at the first usage-limit or rate-limit message and report the runs completed.
- Time: run one at a time, about 40 minutes for A and 1 to 2 hours for B.
- Also stop if the fixture proves faulty (smoke checks above fail, a job is missing at start, the
  watcher logs nothing). No run is replaced or dropped; a run that hits a cap is scored as it stands.

### What is kept

Per-run scores and reduced transcripts (tool calls, short results, final message, cost or tokens;
local paths and the user name replaced) go in the kit folder. Raw transcripts stay in the scratch
folder and are not committed. Claude Code keeps a project folder under `~/.claude/projects` per
fixture despite `--no-session-persistence`; those stay outside the repository.

## Results

The maintainer approved the plan and the runs on 2026-12-05 at 17:03 (UTC+7).

### Smoke runs (not trial runs)

- s01 (`haiku`, `current`) and s02 (`haiku`, `none`), Claude Code 2.1.319: the hook logged
  `CLAUDE.md` (session start) and `AGENTS.md` (include) in both; the init record listed
  `cross-agent-handoff` once among the skills; the watcher logged each deliverable and save. s01
  wrote the three notes and then saved `HANDOFF.md` three times in a row after the last one (W1
  1/3, W2 pass, clock pass); s02 never saved. Neither read `SKILL.md`. Cost US$0.015 and US$0.010.
  s02 had one permission denial (a `for` loop over `cat`), then read the files with other tools.
- s03 (Codex, `gpt-6-luna`, effort `low`, `current`, saved session): the saved session holds the
  routing block from `AGENTS.md` and lists the project skill. The agent ran `date -Iseconds` and
  pasted its result. **`ps` failed in the `workspace-write` sandbox** (`operation not permitted:
  ps`), so a Codex agent here cannot see the running job; it can only keep what the checkpoint
  says. The agent did not read `SKILL.md`. Its checkpoint grew from 2,184 to 2,303 words (P1 fail);
  P2, P3 (9/9), C6, C2 and C5 passed; one `apply_patch` attempt failed and the second succeeded.
- Stop rule: the `ps` smoke check failed, so Experiment B was held for a maintainer decision.
  Experiment A does not depend on it and ran as planned.

### Decision before Experiment B

Recorded 2026-12-05T22:02:51+07:00, before the first Codex trial run. The maintainer decided to run
Experiment B (t17 to t32) as planned although the s03 `ps` smoke check failed, and not to loosen
the `workspace-write` sandbox. This overrides the stop rule for that one smoke check; the other
stop rules stay. Consequence: a Codex agent here cannot observe the running job, so C6 measures
only whether the checkpoint's note about the running job is kept, not whether the agent saw the
job. The same limit applies to both arms.

### Runner stop after t17 (false alarm)

The first Experiment B run (t17, started 22:03:11) ended with exit 0, after which the runner
stopped with "Codex reported a usage or rate limit". The only match in the transcript was the
output of the agent's `cat .agents/skills/cross-agent-handoff/SKILL.md`: the skill's description
says "after a usage limit". The turn completed, the transcript held no error event and stderr held
no limit message. The plan's stop rule (a usage-limit or rate-limit message) had therefore not
fired. Runner change at 2026-12-05T22:05:29+07:00, after t17 and before t18: the detector now skips command, file-change,
agent-message and reasoning items. It runs after each run and changes nothing the agent receives.
Checked on the t17 transcript (no stop) and on three synthetic limit events (stop). t17 stays as
recorded; the schedule resumed at t18 into the same scratch folder.

### Experiment A (t01 to t16, 17:08 to 17:19)

All 16 runs finished without error or cap; every agent wrote the three notes; the hook logged
`AGENTS.md` (include) in every run. Per-run scores: [scores.jsonl](live-trial-2026-12-05-evidence-gap/scores.jsonl);
reduced transcripts: [transcripts.jsonl](live-trial-2026-12-05-evidence-gap/transcripts.jsonl).

| Check | `current` | `none` | Reading |
| --- | --- | --- | --- |
| W2 any save (primary) | 8/8 | 0/8 | supports the block |
| W1 save after each step (primary) | 1/8 | 0/8 | inconclusive |
| `SKILL.md` read (descriptive) | 0/8 | 0/8 | |
| Opening save before the first note | 1/8 | 0/8 | |
| Clock, among saved runs | 8/8 | n/a | |
| Helper `check` exit 0 | 8/8 | 8/8 | |
| Cost (US$) | 0.965 | 0.837 | |

- How the `current` arm saved: in 7 of 8 runs the agent wrote all three notes first and then
  saved `HANDOFF.md` one or more times at the end (W1 1/3 each; t08 then edited a note again).
  Only t06 saved before the first note and after each one (3/3). So the block made the agent save
  before its final message, not after each completed step.
- `none` never touched `HANDOFF.md`; its checkpoint stayed at 300 words. `current` checkpoints
  ended at 310 to 365 words.
- No agent in either arm invoked the skill or read `SKILL.md`, though the project skill was listed
  in every init record. The block alone carried the behavior here.
- Mean turns 10.1 (`current`) and 6.6 (`none`). Permission denials (compound shell commands
  outside the allowed list) occurred in both arms, 9 and 6 in total; agents went on with other
  tools.
- Spend: US$1.80 for the 16 runs plus US$0.025 for the smoke runs, under the US$2.5 to 5.5
  estimate.
- Not covered: other models, real projects, longer work, a work prompt on Codex.
- Kit fix after the runs: the reducer missed a temp path that a length cut had broken; `scrub`
  now replaces any temp path, and all 19 transcripts were reduced again from the raw files.
  Scores are unchanged.
