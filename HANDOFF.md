# Project handoff

- format: cross-agent-handoff/1
- task_status: in_progress
- handoff: ready
- writer: none
- updated_at: 2026-12-08T15:21:05+07:00

## Project
Cross-Agent Handoff: portable sequential project continuity and a Claude Code plugin wrapper.
Public source: https://github.com/kristianrolando/cross-agent-handoff
Rules: AGENTS.md. Contributor workflow: CONTRIBUTING.md. Claude adapter: CLAUDE.md.
User docs: README.md. Design: docs/architecture.md. Evidence: docs/validation.md.
Host loading/routing: skills/cross-agent-handoff/references/agents.md.
Release history: docs/releasing.md. Roadmap: docs/roadmap/.

## Task
Latest (2026-12-08, maintainer request): merge PR #4 and delete its branch; on a new branch record the merge, CI and raw-log status; write two plans without implementing them; check, push, open a PR; STOP before merging that PR. No skill, script or routing-block change, tag, release, force push, auto-merge, global setting or other project.
Added 2026-12-08: the maintainer approved fixing the Codex P2 finding on PR #5, with push and reply; still STOP before merge.
Earlier: 2026-12-06 watcher-order finding on PR #4; 2026-12-05 evidence-gap Experiments A and B, v0.3.2 release (PR #1 to #3).
Maintain the skill. Checkpoint format is unchanged. Talk to the maintainer in Indonesian; write code and docs in English.

## State
Done 2026-12-08: PR #4 merged (9bc8d0b), Codex P2 thread resolved, Package checks on main 9/9 (run 48016802340), branch docs/evidence-gap-trial deleted locally and on origin.
Raw logs of Experiments A and B: NOT FOUND (checked 2026-12-08, temporary folders only; backups not searched). Re-scoring from raw logs is not possible unless a copy turns up; scores, reduced transcripts, review-b.jsonl and the kit remain. Details: trial record, last section.
PR #5 (https://github.com/kristianrolando/cross-agent-handoff/pull/5): CI 18/18 on ea56c7d. Codex P2 verified and fixed: "6 fewer of 16" alone allowed p up to 0.076, so the probe plan now also requires Fisher p < 0.05. No trial has run.
Plans written, NOT implemented, waiting for the maintainer:
- docs/roadmap/plan-blocked-process-probe.md: yes, one skill sentence plus compaction, gated on a 32-run Codex trial.
- docs/roadmap/plan-shared-git-module.md: shared module no; F16 no longer holds; F35 holds (tidiness). New: Git output is decoded with the locale encoding (false warning or no resume context under a forced non-UTF-8 locale on macOS; Windows untested); small fix recommended, test first.
Evidence-gap results (docs/validation.md): A any save 8/8 vs 0/8 (supports), per-step 1/8 vs 0/8; B all primary checks inconclusive, 7/16 checkpoints called the live job stopped or absent, 10/16 failed helper check.
Released versions, one line each (details in CHANGELOG.md, docs/releases/ and docs/validation.md):
- v0.3.2: writer check, F14, Antigravity `systemMessage`, CLAUDE.md import; PR #1 57a7c03, prep PR #2 7f89f96, record PR #3 0e40fd7.
- v0.3.1: F28-F30, F33 fixes, PR #22 6b5fc70, 103 tests, 12 hosted checks; fixes were rewritten after the audit patches were lost. Skill-installed trial (PR #23): no measurable difference.
- v0.3.0: routing block 155 words with the clock and compaction sentences (trial 13/13 vs 6/13 size, 13/13 vs 7/13 clock, facts 35/36; docs/evidence/live-trial-2026-11-26-routing-block-v2.md), size hints, doctor plugin route, video profile; PR #19 7094708.
- v0.2.3: hook-command patch (F13), manifest reporting, save warnings (F23), edit-tool guidance (F08); PR #16 5662150.
- v0.2.2: audit fixes F01-F05, F07, F12, F13, F15-F17, F24 (docs/evidence/audit-2026-11-26.md); PR #12 1d63b79. The three audit `.pyc` files were deleted with the maintainer's approval.
- v0.2.1 (PR #10 cca0182), v0.2.0 (PR #9 de65729): CHANGELOG.md.
Unfinished: the routing block in another of the maintainer's projects (waits for the maintainer). Not done: Git decoding fix and shared module (plan above), rolling history, other-host hooks, media manifest, style-tokens template, Beads.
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
Done 2026-12-05: v0.3.2 branches deleted; plugin reinstalled at 0.3.2 (the Antigravity user copy ~/.gemini/config/plugins/cross-agent-handoff stays 0.3.1; another project's hooks point at it); Skills CLI `--copy` route checked; `cah-rewrite` scratch folder deleted with approval.
Writers / operations: none running (no trial runner or fake render job alive, 2026-12-08). A second desktop session had this folder open but idle; no writes of its own seen.
Noted, not acted on (2026-12-04): SKILL.md is at 1,597 of the tested 1,600 words, so the next addition needs compaction; the fake-render and parallel-run fixture faults are fixed in the 2026-12-05 kit (not in the v0.2.2 kit); Claude Code keeps large tool outputs and a project folder under ~/.claude/projects for each trial fixture despite --no-session-persistence.

## Evidence
- 2026-12-08: on this branch (docs only) 110 tests OK; index and locale-decoding probes in a scratch folder (results in the Git plan). `git diff --check` and privacy scan: see the PR description.
- 2026-12-06: 110 tests OK, diff check and privacy scan clean (final PR #4 comment); Experiment A re-scored from raw logs, W1 unchanged.
- 2026-12-05: v0.3.2 release checks (Package checks 9/9 on main and tag, publish run 47492881517, Latest, notes match), 106 tests on the PR #1 branch, Antigravity CLI 1.5.24 `systemMessage` probes, Python 3.15.2 runner builds: details in docs/validation.md.
- 2026-12-04: PR #26 (`@AGENTS.md` import, nested AGENTS.md fix 22e25f3, Codex review P2 reproduced on Claude Code 2.1.319) and the pointer/import trial (8/8 both arms on size, clock 8/8 vs 7/8, facts 8/8): docs/validation.md and docs/evidence/live-trial-2026-12-04-claude-md.md.
- Live: Claude Code 2.1.318 ran the SessionStart and Stop hooks and the model quoted the
  injected context. StopFailure, PreCompact, guard, Codex and Antigravity hooks not run live.
- CI lessons: Ubuntu 3.9 needs the pinned ubuntu-24.04 runner; on Windows NUL stdin reports
  isatty, so hooks.py treats EOF as no confirmation.
- Hook facts: official pages fetched 2026-11-08, links in docs/roadmap/v0.2.0-audit.md.

## Next
PR #5 from docs/record-pr4-and-plans waits for the maintainer: read CI and review comments on its latest head, do not merge without approval. Then the maintainer decides: (1) the blocked-probe plan, (2) the Git decoding fix, (3) the routing block in their other project. Never move the v0.1.0 to v0.3.2 tags (one exception: docs/releasing.md).

## Recent outcomes
- 2026-12-08, Claude Code: merged PR #4 on request, recorded the missing raw logs, wrote two plans (PR #5), fixed its review finding.
- 2026-12-06, Claude Code: fixed the watcher event-order finding on PR #4 and re-scored Experiment A (W1 unchanged).
- 2026-12-05, Claude Code: ran and recorded Experiment B (Codex).
- 2026-12-05, Claude Code: deleted merged branches, reinstalled the plugin at 0.3.2, tested the Skills CLI route, wrote the evidence-gap trial plan.
- 2026-12-05, Claude Code: merged PR #2, pushed tag v0.3.2 on approval, verified and recorded the release.
- 2026-12-05, Claude Code: PR #1 (writer check, F14, `systemMessage`, Python 3.15 CI) merged on approval.
