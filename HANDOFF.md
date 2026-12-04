# Project handoff

- format: cross-agent-handoff/1
- task_status: done
- handoff: ready
- writer: none
- updated_at: 2026-12-04T20:13:52+07:00

## Project
Cross-Agent Handoff: portable sequential project continuity and a Claude Code plugin wrapper.
Public source: https://github.com/kristianrolando/cross-agent-handoff
Rules: AGENTS.md. Contributor workflow: CONTRIBUTING.md. Claude adapter: CLAUDE.md.
User docs: README.md. Design: docs/architecture.md. Evidence: docs/validation.md.
Host loading/routing: skills/cross-agent-handoff/references/agents.md.
Release history: docs/releasing.md. Roadmap: docs/roadmap/.

## Task
Latest (2026-12-04, maintainer request): recommendation 1 of the v0.3.1 analysis, done on branch `fix/claude-md-import-routing`; reviewed before push, opened as PR #26 and merged into main on the maintainer's request (af5eed3, 2026-12-04T18:37:01+07:00; no tag or release). Claude Code setup adds `@AGENTS.md` to CLAUDE.md (other lines kept, `claude-md-and-agents-md` mentioned only); the host pointer carries the clock and compaction rules; CHANGELOG Unreleased. Trial pointer vs import, 16 runs, US$2.20: no difference on size, clock or planted facts; every pointer run opened AGENTS.md first (docs/evidence/live-trial-2026-12-04-claude-md.md). The plan was committed before the first run (1957151).
Maintain the skill. v0.3.1 (four small fixes) is released (2026-11-26; PR #22 6b5fc70, prep PR #24 d941734, tag object 71997e8, publish run 45749303535, Latest). v0.3.0 (compaction, size hints, doctor) is released (2026-11-26; PR #19 7094708, prep PR #20 af5c52f, tag object 9968abe, publish run 45714596537, Latest). v0.2.3 (small fixes) is released (2026-11-26; PR #16 5662150, prep PR #17 c7737aa, tag object 77fd494, publish run 45711238994, Latest). v0.2.1 is released. v0.2.2 (audit fixes) is released (2026-11-26; PR #12 1d63b79, prep PR #13 521d566, tag
object bd4cdf7, publish run 45705163155, Latest). Checkpoint format is
unchanged. Talk to the maintainer in Indonesian; write code and docs in English.

## State
Released versions, one line each (details in CHANGELOG.md, docs/releases/ and docs/validation.md):
- v0.3.1: F28-F30, F33 fixes, PR #22 6b5fc70, 103 tests, 12 hosted checks; fixes were rewritten after the audit patches were lost. Skill-installed trial (PR #23): no measurable difference.
- v0.3.0: routing block 155 words with the clock and compaction sentences (trial 13/13 vs 6/13 size, 13/13 vs 7/13 clock, facts 35/36; docs/evidence/live-trial-2026-11-26-routing-block-v2.md), size hints, doctor plugin route, video profile; PR #19 7094708.
- v0.2.3: hook-command patch (F13), manifest reporting, save warnings (F23), edit-tool guidance (F08); PR #16 5662150.
- v0.2.2: audit fixes F01-F05, F07, F12, F13, F15-F17, F24 (docs/evidence/audit-2026-11-26.md); PR #12 1d63b79. The three audit `.pyc` files were deleted with the maintainer's approval.
- v0.2.1 (2026-11-10, PR #10 cca0182) and v0.2.0 (2026-11-08, PR #9 de65729): see CHANGELOG.md and docs/evidence/live-trial-2026-11-08.md.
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
Writers / operations: none running. The 2026-12-04 trial finished (16 runs scored); its fake render jobs were stopped (`pgrep -fl render.sh` empty).
Noted, not acted on (2026-12-04): SKILL.md is at 1,597 of the tested 1,600 words, so the next addition needs compaction; the trial fixture's fake render starts seconds before a run while the checkpoint says 2026-11-20, and parallel runs see each other's jobs, which confounds C6; Claude Code keeps large tool outputs and a project folder under ~/.claude/projects for each trial fixture despite --no-session-persistence.

## Evidence
- 2026-12-04 PR #26 merge: the PR head had 12/12 hosted checks passed; merge commit af5eed3 has the same tree as that head (20993fd), and "Package checks" on the merge push succeeded in the former repository. On the re-created main e06cb86: 104 tests OK locally (macOS, Python 3.15.2); "Package checks" run 47340918906 passed 6/6 jobs. An earlier dispatch (47336671861) stayed queued and GitHub refused to cancel it.
- 2026-12-04 PR #26: 12/12 hosted checks passed on 246a81c. Before merging, a Codex review comment (P2, on 366ee13) was found: a new root `CLAUDE.md` drops nested `AGENTS.md`. Reproduced on Claude Code 2.1.319 (`haiku`, one run per layout, about US$0.01); a `CLAUDE.md` import beside the nested file restored it. Fixed in 22e25f3 with 104 tests OK.
- 2026-12-04 pre-push review: no local path, user name, personal email, token or unrelated process line found in the branch's added lines, commit messages, transcripts or scores. Guidance matched the official memory page; trial numbers matched scores.tsv; four wording errors fixed in a5e44f3. `claude plugin validate .` passed with warnings (no icon, untracked .DS_Store files).
- 2026-12-04 on `fix/claude-md-import-routing`: 104 tests OK (macOS, Python 3.15.2); `git diff --check` clean; hosted checks: see the merge entry above. Trial: Claude Code 2.1.319, `claude-sonnet-5-5`, default instruction setting; pointer 8/8 size, 8/8 clock, 8/8 facts; import 8/8, 7/8, 8/8. Not covered: new pointer text, other hosts, real projects, compaction.
- 82 tests OK on `feat/token-budget` (macOS, Python 3.9.6); `git diff --check` clean;
  `claude plugin validate .` passed with pre-existing warnings (root CLAUDE.md, no icon,
  system files).
- 82 tests OK on main aafa07e before PR #9; PR #8 passed six hosted jobs. Older runs:
  docs/validation.md.
- Live: Claude Code 2.1.318 ran the SessionStart and Stop hooks and the model quoted the
  injected context. StopFailure, PreCompact, guard, Codex and Antigravity hooks not run live.
- CI lessons: Ubuntu 3.9 needs the pinned ubuntu-24.04 runner; on Windows NUL stdin reports
  isatty, so hooks.py treats EOF as no confirmation.
- Hook facts: official pages fetched 2026-11-08, links in docs/roadmap/v0.2.0-audit.md.

## Next
No further step is required for PR #26; its change sits under CHANGELOG Unreleased. If this checkpoint is not yet on origin/main, pushing it waits for the maintainer's request. Also open: the routing block in the maintainer's other project (waits for a go-ahead). Later: a second host for the routing-block trial, shared Git module (F35, F16). Never move the v0.1.0 to v0.3.1 tags again (one exception: docs/releasing.md).

## Recent outcomes
- 2026-12-04, Claude Code: recorded the PR #26 merge; hosted checks passed on the re-created main.
- 2026-12-04, Claude Code: prepared the repository re-creation and updated commit references.
- 2026-12-04, Claude Code: held the PR #26 merge, reproduced the nested-AGENTS.md finding and fixed it locally.
- 2026-12-04, Claude Code: reviewed the branch, fixed four wording errors, rewrote two lines with a neutral label and pushed for a PR.
- 2026-12-04, Claude Code: CLAUDE.md import by default, pointer with clock and compaction rules; pointer-vs-import trial (16 runs, no difference).