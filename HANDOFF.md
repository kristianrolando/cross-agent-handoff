# Project handoff

- format: cross-agent-handoff/1
- task_status: in_progress
- handoff: ready
- writer: none
- updated_at: 2026-12-05T22:38:03+07:00

## Project
Cross-Agent Handoff: portable sequential project continuity and a Claude Code plugin wrapper.
Public source: https://github.com/kristianrolando/cross-agent-handoff
Rules: AGENTS.md. Contributor workflow: CONTRIBUTING.md. Claude adapter: CLAUDE.md.
User docs: README.md. Design: docs/architecture.md. Evidence: docs/validation.md.
Host loading/routing: skills/cross-agent-handoff/references/agents.md.
Release history: docs/releasing.md. Roadmap: docs/roadmap/.

## Task
Latest (2026-12-05 evening, maintainer request): run Experiment B (t17-t32) as planned with `ps` blocked and the sandbox unchanged; score and record as found; do not change the skill or routing block from it; test, privacy scan, push, PR with the owner account, report CI; STOP before merge. No tag, release, force push, auto-merge, global settings or other projects.
Earlier today (done): merged v0.3.2 branches deleted, plugin reinstalled, evidence-gap plan and Experiment A, `cah-rewrite` inventory and approved deletion.
Previous (2026-12-05): recommendations 2, 3, 6 merged as PR #1 (57a7c03); v0.3.2 released (prep PR #2 7f89f96, tag object e06f3f8, publish run 47492881517); release record merged as PR #3 (0e40fd7, Package checks run 47495915579 passed on main).
Maintain the skill. Checkpoint format is unchanged. Talk to the maintainer in Indonesian; write code and docs in English.

## State
Experiment B done 2026-12-05 22:03-22:33: 16/16 runs, no usage limit, all primary checks inconclusive; SKILL.md text reached 7/8 agents per arm; 7/16 checkpoints called the live job stopped or absent; 10/16 failed helper check. Details: trial record and docs/validation.md. The runner stopped once after t17 on a false limit match (SKILL.md text); detector narrowed, t17 kept, resumed at t18. Raw transcripts and fixtures: session scratch folder `evidence-gap-b` (temporary, not committed).
Released versions, one line each (details in CHANGELOG.md, docs/releases/ and docs/validation.md):
- v0.3.2: writer check, F14, Antigravity `systemMessage`, CLAUDE.md import; PR #1 57a7c03, prep PR #2 7f89f96, record PR #3 0e40fd7.
- v0.3.1: F28-F30, F33 fixes, PR #22 6b5fc70, 103 tests, 12 hosted checks; fixes were rewritten after the audit patches were lost. Skill-installed trial (PR #23): no measurable difference.
- v0.3.0: routing block 155 words with the clock and compaction sentences (trial 13/13 vs 6/13 size, 13/13 vs 7/13 clock, facts 35/36; docs/evidence/live-trial-2026-11-26-routing-block-v2.md), size hints, doctor plugin route, video profile; PR #19 7094708.
- v0.2.3: hook-command patch (F13), manifest reporting, save warnings (F23), edit-tool guidance (F08); PR #16 5662150.
- v0.2.2: audit fixes F01-F05, F07, F12, F13, F15-F17, F24 (docs/evidence/audit-2026-11-26.md); PR #12 1d63b79. The three audit `.pyc` files were deleted with the maintainer's approval.
- v0.2.1 (PR #10 cca0182), v0.2.0 (PR #9 de65729): CHANGELOG.md.
Unfinished: the routing block in another of the maintainer's projects (waits for the maintainer). Not done: shared Git module (F35, F16), rolling history, other-host hooks, media manifest, style-tokens template, Beads.
Unfinished (optional, maintainer-only): Antigravity App/IDE, a second Claude account, Windows, StopFailure on a real limit, trusted Codex hooks, guard; steps in docs/evidence/live-trial-kit-v0.2.0.md.
Decisions (maintainer approved 2026-11-08; read conservatively):
- Hooks are installed only by an explicit command; none ship inside the existing plugin.
- Keep format `cross-agent-handoff/1`; new metadata are optional bullets, no YAML front matter.
- Lock is advisory and opt-in; takeover of a stale lock needs user confirmation and a reason.
- Account aliases come from the session (prompt or env var); never persisted as identity.
- Stacked PRs: retarget the next PR to main before deleting a merged base branch (deleting
  #1's base once closed #2).
- PR commands need the owner's GitHub account (`kristianrolando`); the other gh account lacks
  write access.
Open question for the maintainer: agents and accounts available for live trials (brief
placeholders unfilled).
Done this session (2026-12-05): (1) merged v0.3.2 branches deleted on origin and locally. (2) Plugin reinstalled: before 0.3.1 (794b5ab, old history), after 0.3.2 (0e40fd7, cache identical to `git archive` except `.in_use`); old cache folders 0.2.1-0.3.1 remain; no Claude hook or setting points at a versioned cache path. Not changed: the Antigravity user copy (~/.gemini/config/plugins/cross-agent-handoff) is 0.3.1 and another project's hooks point at it. Skills CLI 1.10.1 `--copy` in a temporary project: real directories identical to the 0e40fd7 skill; global skill folders unchanged.
(3) Evidence-gap plan approved 17:03; Experiment A (US$1.80): any save 8/8 with the block vs 0/8 (supports); per-step 1/8 vs 0/8 (inconclusive); SKILL.md read 0/16.
(4) `cah-rewrite` scratch folder (3.1 MB; private names, not copied here): old refs identical to the private archive repository, rewritten commits all reachable from public main or tags; only the rewrite scripts, replacement map, plan notes and test log were unique. Nothing referenced the folder. Deleted with the maintainer's approval at 17:04 (old checkout and archive repository untouched).
Writers / operations: none running (Experiment B runner finished 22:33; no fake render job alive).
Noted, not acted on (2026-12-04): SKILL.md is at 1,597 of the tested 1,600 words, so the next addition needs compaction; the fake-render and parallel-run fixture faults are fixed in the 2026-12-05 kit (not in the v0.2.2 kit); Claude Code keeps large tool outputs and a project folder under ~/.claude/projects for each trial fixture despite --no-session-persistence.

## Evidence
- 2026-12-05 (before PR #4): 106 tests OK, `git diff --check` clean, privacy scan of unpushed commits clean; session scratch path replaced by `$SCRATCH` in two unpushed commits before the first push.
- 2026-12-05: v0.3.2 release checks (Package checks 9/9 on main and tag, publish run 47492881517, Latest, notes match), 106 tests on the PR #1 branch, Antigravity CLI 1.5.24 `systemMessage` probes, Python 3.15.2 runner builds: details in docs/validation.md.
- 2026-12-04: PR #26 (`@AGENTS.md` import, nested AGENTS.md fix 22e25f3, Codex review P2 reproduced on Claude Code 2.1.319) and the pointer/import trial (8/8 both arms on size, clock 8/8 vs 7/8, facts 8/8): docs/validation.md and docs/evidence/live-trial-2026-12-04-claude-md.md.
- Live: Claude Code 2.1.318 ran the SessionStart and Stop hooks and the model quoted the
  injected context. StopFailure, PreCompact, guard, Codex and Antigravity hooks not run live.
- CI lessons: Ubuntu 3.9 needs the pinned ubuntu-24.04 runner; on Windows NUL stdin reports
  isatty, so hooks.py treats EOF as no confirmation.
- Hook facts: official pages fetched 2026-11-08, links in docs/roadmap/v0.2.0-audit.md.

## Next
PR #4 (https://github.com/kristianrolando/cross-agent-handoff/pull/4) is open from docs/evidence-gap-trial; check its CI on GitHub. STOP: merge waits for the maintainer. Also open for the maintainer: the routing block in their other project (waits for a go-ahead); shared Git module (F35, F16). Possible later, not started: a blocked process probe was recorded as "stopped" in the Codex runs. Never move the v0.1.0 to v0.3.2 tags (one exception: docs/releasing.md).

## Recent outcomes
- 2026-12-05, Claude Code: ran and recorded Experiment B (Codex).
- 2026-12-05, Claude Code: deleted merged branches, reinstalled the plugin at 0.3.2, tested the Skills CLI route, wrote the evidence-gap trial plan.
- 2026-12-05, Claude Code: merged PR #2, pushed tag v0.3.2 on approval, verified and recorded the release.
- 2026-12-05, Claude Code: PR #1 (writer check, F14, `systemMessage`, Python 3.15 CI) merged on approval.
- 2026-12-04, Claude Code: recorded the PR #26 merge; prepared the repository re-creation.
