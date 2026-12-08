# Validation results

## Observed environment and scope

Validation date: 2026-11-02. macOS, Python 3.9.6, Git 2.54.0, Claude Code 2.1.287. Tests run in disposable directories. The package is authored and delivered in its standalone checkout. No integration into an unrelated repository is required.

No global host settings, installed skill directories, subscription configuration, production application, remote repository, or cloud service were changed. A temporary virtual environment was used to attempt validator dependency setup; its package download failed due to network resolution, and no runtime dependency was added to this package.

## Maintainer feedback and public packaging update

The maintainer reported successful testing and smooth operation, then authorized MIT licensing and public documentation/CI improvements. Record that as successful maintainer feedback. Exact tested application versions, operating systems, settings, and scenario coverage were not supplied; do not invent them or relabel the original authoring-environment trial as a pass.

The public package now includes MIT notices in both the repository and standalone skill, a short quick start, explicitly fictional before/after checkpoint examples, a compatibility matrix, and a GitHub Actions workflow. The Linux/macOS/Windows matrix subsequently passed its first hosted run; see the hosted evidence below. No additional live model testing was attempted for this documentation update.

## Scenario coverage

| Requested case | Observed validation | Limit |
| --- | --- | --- |
| A: fresh project | Draft created; incomplete draft rejected; reviewed complete candidate saved and checked | Scripted filesystem fixture, not host onboarding |
| B: existing project | Existing instructions, README and source retained byte-for-byte; repeated init refused | Helper never edits routing; the agent's manual integration still requires review |
| C: Claude to Codex | Labeled actor protocol fixture passes; successor reads saved files and finishes greeting criteria | Labels simulate roles; not a live cross-vendor handoff |
| D: Codex to Claude | Reverse labeled actor fixture passes | Same simulation limitation |
| E: unexpected interruption | Truncated checkpoint detected, previous copy accessible, saved source preserved, recovered claims marked unknown; failed replacement preserves live bytes | Fault injection does not simulate power loss or every filesystem |
| F: stale/conflicting documentation | Selected hash changes/missing files warned; stale candidate refused; separate agent discovered already-complete source despite unfinished checkpoint | Structural validator deliberately cannot detect false claims without observations/inspection |
| G: context efficiency | Core skill and template have explicit word budgets; ordinary fixture resume needs no 10,000-line historical file | Reading-volume proxy; no measured model token, speed or cost improvement versus a baseline |
| H: portability | Relocated full skill works on a no-Git project with spaces; Windows CRLF candidate accepted; runtime files checked for personal paths/API-key dependencies | Actual runtime tests on macOS only; Windows/Linux host discovery not exercised |

Additional mechanics cover staged plus unstaged and untracked Git changes, duplicate/invalid metadata, ready with active writer, save-lock contention, symlink/path traversal rejection, backup preservation on invalid candidates, and not executing historical commands. The historical-command test covers the helper only; it is not proof of model-level prompt-injection resistance.

## Independent agent trial

A fresh Codex-family agent received only the skill path, disposable project path, a request to resume after interruption, and confirmation that prior writers stopped. It had no predecessor chat or expected answer. Source already contained the blank fallback; the checkpoint said it was unfinished and asserted historical tests without evidence.

Observed result: the agent inspected source, avoided rewriting completed work, ran five direct string-case checks, preserved an unrelated user draft, marked old test history and authorship unknown, and saved a done/ready checkpoint. The saved checkpoint and reproduction procedure are retained in [the evidence artifact](evidence/independent-recovery.md). This is a single-family independent context trial, not a Claude/Codex end-to-end test. The local temporary path in that artifact is omitted for publication; the saved procedure and source hashes retain the useful trial evidence.

## Platform and format checks

- Claude Code's native plugin validator passed for the marketplace and plugin manifest. During the public-packaging update, plugin validation also warned that root CLAUDE.md is not loaded as plugin project context. That file is for maintaining this repository; consumers receive the workflow through SKILL.md and their reviewed project routing, so no runtime CLAUDE.md loading is claimed.
- YAML frontmatter and Codex UI metadata parsed successfully with Ruby's standard YAML parser. The bundled skill-creator quick validator could not run because PyYAML was absent; attempted dependency retrieval in a temporary environment failed due to network resolution. The package's own metadata tests also check required fields, name/directory match, description size, links and placeholder absence.
- Claude CLI was present and reported authenticated status. A bounded read-only resume request was attempted; it produced no usable resume assessment and ended with `error_during_execution` after interruption of the pending run. It is inconclusive, not a passing model or discovery test. No cause beyond the available diagnostic is claimed.
- No `codex` CLI executable was found. This Work session and its independent agent can exercise the portable procedure, but do not substitute for testing Codex CLI discovery or a bidirectional live handoff.
- The authoring environment did not independently verify live installation or a cross-vendor round trip. The maintainer subsequently reported successful use; exact coverage remains unspecified. Cross-device transfer has no recorded verification.

## Reproduce automated checks

From the package root:

```sh
python3 -m unittest discover -s tests -v
claude plugin validate .
claude plugin validate .claude-plugin/plugin.json
```

The automated suite comprised 27 tests on 2026-11-02, including bundled-license and public-example checks; later counts are in the release sections below (90 at v0.2.2). Actual output is saved in [test output](evidence/unittest.txt). It does not call either vendor model. The helper requires only the Python standard library.

## Self-review and fixes

1. Removed the mandatory separate event log and event-pointer protocol to reduce duplicated state and interrupted cross-file updates.
2. Kept only one optional helper; instruction-file editing remains deliberate and reviewable rather than an automatic config migration.
3. Fixed CRLF candidate validation found during portability review.
4. Preserved leading Git status columns instead of stripping whitespace, retaining staged/unstaged meaning.
5. Added explicit stale-digest refusal and no-timeout lock takeover rules. No source-lock claim remains.
6. Added negative checks demonstrating that valid Markdown can still contain false completion claims. The resume procedure, not the schema, must establish truth.
7. Kept durable criteria/decisions in existing owners; the checkpoint is not a second backlog. Existing equivalent formats remain supported manually.
8. Clearly separated implementation, local protocol tests, independent-agent behavior, plugin-manifest validation, actual installation, and full cross-vendor verification.

## Hosted CI evidence

Public repository: [kristianrolando/cross-agent-handoff](https://github.com/kristianrolando/cross-agent-handoff).
First hosted run: [Package checks #1](https://github.com/kristianrolando/cross-agent-handoff/actions/runs/41401002913) on commit `74d2c5c4c7fae8adf72e3053e4db4cb22f829af2`.
The GitHub API reported all four jobs completed successfully:

| Runner / Python | Job ID | Result |
| --- | --- | --- |
| macos-latest / 3.13 | 125132595593 | success |
| windows-latest / 3.13 | 125132595775 | success |
| ubuntu-latest / 3.9 | 125132595843 | success |
| ubuntu-latest / 3.13 | 125132595933 | success |

Each job's package/protocol step and whitespace check succeeded. These are actual hosted checks, distinct from maintainer-reported live use and the earlier independent-agent trial.

## Distribution checks

The public command `npx --yes skills add kristianrolando/cross-agent-handoff --list` cloned the GitHub repository and found exactly one skill: cross-agent-handoff.

In a disposable project, `npx --yes skills add kristianrolando/cross-agent-handoff --skill cross-agent-handoff --agent codex --agent claude-code --copy --yes` exited successfully. Both `.agents/skills/cross-agent-handoff` and `.claude/skills/cross-agent-handoff` contained identical SKILL.md instructions plus LICENSE, helper, template and setup reference. No global host installation or live model invocation was performed. This checks distribution and file completeness, separately from maintainer-reported app behavior.

## Release evidence

[Cross-Agent Handoff v0.1.0](https://github.com/kristianrolando/cross-agent-handoff/releases/tag/v0.1.0) is published, not a draft or prerelease. Its source target is `666e04c279d312a375a9ba06b5f9e6dfd3d92204`.

- [Package checks on the release source](https://github.com/kristianrolando/cross-agent-handoff/actions/runs/41429718683): four jobs completed successfully (Windows 3.13, Ubuntu 3.9, macOS 3.13, Ubuntu 3.13).
- [Publish release](https://github.com/kristianrolando/cross-agent-handoff/actions/runs/41429718374): version/notes/package checks and publication job completed successfully.
- Release/tag publication was read back through the GitHub API. Closing documentation/checkpoint updates follow on main without moving the frozen v0.1.0 tag.

## Publication status

The public repository, MIT skill, Claude Code plugin/catalog, contributor guidance, CI and initial versioned release are available. README and plugin metadata point to the actual repository. Repository topics agent-skills, ai-agents, claude-code, codex and handoff were saved and visibly verified.

The original Mac checkout has been reconciled. Commit `b0d3e39` records the completed recovery; local main and the public branch matched at that commit with a clean working tree when reviewed. The interrupted `57c17ab` and published `fddd8d1` snapshots were compared again and found identical. The [resolved synchronization record](releasing.md#resolved-desktop-synchronization) retains the history and guidance for future checkouts. No pending synchronization blocker remains from that interruption. Native Codex plugin packaging remains outside the documented direct-skill route.

## Expanded agent routes (2026-11-02)

Added host-specific installation, activation and instruction-routing guidance for Antigravity,
Cursor, Gemini CLI, GitHub Copilot, OpenCode and Cline. Official sources and current documented
locations are recorded in the bundled [host guide](../skills/cross-agent-handoff/references/agents.md).
The portable lifecycle and default checkpoint format remain unchanged. The core now contains
about 1,214 whitespace-delimited words; the host guide is loaded only for installation/routing.

On macOS with Node.js 26.11.1, Skills CLI 1.7.4 completed a project-local copy installation
from this working checkout into a disposable directory, selecting all eight named agents:

```sh
npx skills@1.7.4 add /path/to/cross-agent-handoff --skill cross-agent-handoff \
  --agent claude-code codex antigravity cursor gemini-cli github-copilot opencode cline \
  --copy --yes
```

The CLI produced two shared destinations: `.agents/skills/cross-agent-handoff` and
`.claude/skills/cross-agent-handoff`. In both destinations all ten files from the local source folder matched
byte-for-byte, including the new host guide, LICENSE, template and helper. A separate manual
copy to the officially documented Cline destination, `.cline/skills/cross-agent-handoff`, also
matched all ten files. Correction (later review): the skill has nine tracked files; the tenth
was most likely the untracked macOS `.DS_Store` in that local checkout, which a GitHub install
does not receive. Installing from a local working folder copies untracked files too. Multiple selected hosts share the same physical folder; this is not
eight independently observed host loaders. No global installation or settings changed.

All 27 existing package/protocol checks passed again. Both changed hero SVGs were rendered
and visually inspected at their desktop/mobile sizes. No helper implementation changed.
The plugin manifest version advances to 0.1.1 so updated instructions have a distinct package
version on main. This is not a claim that a v0.1.1 release/tag has been published; v0.1.0 stays
frozen. New host model execution, automatic discovery, activation consent and live round-trip
handoffs were not exercised. Windsurf and other filesystem agents have an explicit-file fallback;
no native-discovery test is claimed for them. These limits do not negate the maintainer's earlier
reported successful use, whose exact application coverage remains unspecified.

Hosted [Package checks for the expanded-agent feature](https://github.com/kristianrolando/cross-agent-handoff/actions/runs/41447517465) completed
successfully on commit `a2c92cccf05d01ecec78b2eb0e6b43753ff6d49b`, covering all four configured
OS/Python jobs. GitHub-rendered README and the published host guide were read back successfully.
Closing evidence updates follow that verified feature commit on main.

## Critical review (2026-11-02, after b8ad312)

Host paths and activation were rechecked against the official pages linked in the host guide.
Corrections: Copilot also reads `.agents/skills/` and `.claude/skills/` and documents no slash
command; Cursor also reads `.claude/skills/` and `~/.agents/skills/`; Gemini CLI and Copilot also
read `~/.agents/skills/`; Cline enables discovered skills by default and does not document
`.agents/skills/`; Antigravity CLI exposes skills as slash commands. Claude Code reads `AGENTS.md`
only when no `CLAUDE.md` applies, and Gemini CLI loads only `GEMINI.md` by default. The Codex
skills page now redirects to learn.chatgpt.com.

Workflow fixes: the release workflow's v0.1.0 bootstrap trigger and default were removed because,
with manifest 0.1.1, any main push touching that file or a default dispatch would fail the version
check. Both workflows' whitespace step previously ran `git diff --check` on a fresh checkout,
which compares nothing; they now check the committed tree against Git's empty tree. Locally that
full-tree check passed on b8ad312. The new workflow YAML parsed; it has not run on GitHub yet.

Helper fixes: placeholder detection now matches template phrases (`REPLACE with`/`REPLACE from`)
instead of any uppercase `REPLACE`, so project terms such as SQL `INSERT OR REPLACE` no longer
block saves; an existing save lock now reports a clear recovery message. 28 local tests pass
(Python 3.9.6, macOS). No live host discovery or model handoff was exercised in this review.

## Live sequential handoff trial (2026-11-02)

A real Codex → Antigravity → Codex chain completed a three-criterion task in a disposable project,
each session seeing only the project files and a short prompt. Codex CLI 0.166 initialized the
checkpoint and did criterion A; Antigravity CLI 1.2.3 expanded `/cross-agent-handoff` from the
project-local `.agents/skills/` copy, resumed and did B with file tools only, recording its runtime
check as not_run; a fresh Codex session added tests, ran them (2 passed) and closed the task.
Details, prompts, hashes and the final checkpoint: [live trial evidence](evidence/live-trial-2026-11-02.md).

Limits: one trial on one Mac. Claude Code 2.1.287 discovered the project skill but could not run
(expired sign-in). Headless Antigravity denied shell commands in default and `--sandbox` modes;
auto-approval was not used, so Antigravity with shell access, its App and IDE remain untested.
Cursor, Gemini CLI, GitHub Copilot, OpenCode and Cline were not run.

## Release v0.1.1 evidence

[Cross-Agent Handoff v0.1.1](https://github.com/kristianrolando/cross-agent-handoff/releases/tag/v0.1.1)
is published as Latest, not a draft or prerelease. The annotated tag resolves to source commit
`5eb5279d461807582158474aead506692d5c8348`; v0.1.0 still resolves to `666e04c`.

- [Package checks on the release source](https://github.com/kristianrolando/cross-agent-handoff/actions/runs/41453750169): all four OS/Python jobs passed.
- [Publish release](https://github.com/kristianrolando/cross-agent-handoff/actions/runs/41460822031): version/notes validation, package checks, committed-whitespace check and publication passed.
- The release body matches `docs/releases/v0.1.1.md` apart from a trailing newline. The maintainer pushed the tag; an agent session's attempt was blocked by its safety check.

## v0.2.0 development (unreleased, 2026-11-08)

Automated: 54 package/protocol checks passed locally on macOS 27.0.1 with Python 3.9.6 after
the WP1 scripts (`snapshot.py`, `inject.py`, `hooks.py`) and WP4-lite metadata. They cover an
abrupt stop without a semantic save, clean clones, commits after the checkpoint, paths with
spaces, CRLF, 2,000-file scans, guard loop protection, and merge/removal of hook entries with
other entries preserved. Hook payloads in tests are hand-written fixtures, not host output.
The widened six-job CI matrix has not run on GitHub yet.

Live Claude Code hook check: Claude Code 2.1.318 (signed in, print mode, default model) ran in
a disposable Git project containing a project-local skill copy and hooks installed by
`hooks.py install --host claude --yes` into `.claude/settings.local.json`. A file newer than
the checkpoint simulated unsaved work. The prompt asked the model to quote any SessionStart
context without using tools. Observed: the reply quoted
`SessionStart:startup hook success: cross-agent-handoff resume context ...` and the checkpoint
status line; after the turn, `.handoff/auto/latest.json` recorded event `Stop` from host
`claude`. This shows the two hooks ran once in one session. It does not cover `StopFailure`
(a real rate-limit error was not produced), `PreCompact`, the guard, interactive sessions,
Windows, Codex or Antigravity hooks, or whether the model then follows the resume procedure.

WP2 installer (2026-11-08): 65 local checks passed after `install.py` was added (macOS,
Python 3.9.6). They cover all eight hosts mapping to two folders, idempotent reinstall,
doctor detection of an edited and a missing copy, drift, refusal to replace another skill,
confirmation before replacing edited copies, `--with-hooks`, uninstall keeping `HANDOFF.md`
and `.handoff/`, user folders under a temporary home, and an installed copy installing other
hosts. The automated upgrade test removes the v0.2.0-only files from the current source,
because CI checkouts have no tags. A manual check used the real tag: `git archive v0.1.1`
copies in `.claude/skills/` and `.agents/skills/` were reported as unknown version without
manifest, replaced by `--update --yes`, and then reported healthy; HANDOFF.md was unchanged.
Windows behavior of the installer is covered only by hosted CI.

WP3-lite lock (2026-11-08): 73 local checks passed after `lock.py` was added (macOS, Python
3.9.6). They cover acquire/release, the switch log `from`/`to`, a fresh lock blocking another
alias, a stale lock still needing `--confirm-takeover`, logged takeover and force-release,
alias from the environment, rejection of email-like aliases, heartbeat refresh only for the
lock's host, the inject warning, and a corrupt lock not being overwritten. Agent names are
labels; no host ran.

WP5-lite profiles (2026-11-08): 79 local checks passed (macOS, Python 3.9.6). They cover the
profile file format and per-profile word budget (150), combined draft budget (700),
`init --profile` section order and metadata, rejection of unknown profiles before writing,
the missing-section warning, and `inject.py` printing a recorded running render. Profiles
were not exercised by a live agent.

WP8 release preparation (2026-11-08): version set to 0.2.0 in `plugin.json` and `VERSION`, with
notes, CHANGELOG and a package test tying them together. A live-trial kit and record template
were added with results left empty; no trial in the kit has been run yet. A Windows CI failure
in WP5 was fixed: profile composition now handles CRLF templates from Windows checkouts.

## Live trials of v0.2.0 (2026-11-08)

Headless Claude Code 2.1.318, Codex CLI 0.167 and Antigravity CLI 1.4.12 sessions ran the kit's
game chain, an abrupt-stop recovery, and the video and motion profiles in disposable projects.
All passed with observed limits: Antigravity used file tools only, the two Claude aliases were one
account, and Codex hooks were never trusted. Three findings were fixed afterwards. Details,
prompts and exclusions: [live-trial-2026-11-08.md](evidence/live-trial-2026-11-08.md).

## Release v0.2.0 evidence (2026-11-08)

- Source commit `3e5f3805441edb4ee17b170f8afe48e04cd92da7` on main passed all six Package checks jobs ([run 42438749174](https://github.com/kristianrolando/cross-agent-handoff/actions/runs/42438749174)).
- Annotated tag `v0.2.0` (object `49811bb`) targets that commit. The maintainer approved the release; the agent pushed the tag after the maintainer's own attempt did not reach the remote.
- [Publish release run 42439322328](https://github.com/kristianrolando/cross-agent-handoff/actions/runs/42439322328): checks and publish jobs succeeded.
- [Release v0.2.0](https://github.com/kristianrolando/cross-agent-handoff/releases/tag/v0.2.0) is Latest, not a draft or prerelease, published 2026-11-08T02:37:36Z. Its body matches docs/releases/v0.2.0.md apart from the final newline.
- Tags v0.1.0 (`666e04c`) and v0.1.1 (`f496f6e` → `5eb5279`) are unchanged.

## Release v0.2.1 evidence (2026-11-10)

- PR #10 passed all 12 hosted checks (two Package checks runs) and was merged as `cca0182`; main's own [Package checks run 42660749015](https://github.com/kristianrolando/cross-agent-handoff/actions/runs/42660749015) succeeded. The tree equals the tested PR head `09a206e`.
- Annotated tag `v0.2.1` (object `485679e`) targets `cca0182`. The maintainer asked for commit, PR, merge and release; the agent pushed the tag.
- [Publish release run 42661782630](https://github.com/kristianrolando/cross-agent-handoff/actions/runs/42661782630): checks and publish jobs succeeded.
- [Release v0.2.1](https://github.com/kristianrolando/cross-agent-handoff/releases/tag/v0.2.1) is Latest, not a draft or prerelease, published 2026-11-09T17:09:31Z. Its body matches docs/releases/v0.2.1.md apart from the final newline.
- Limits: guidance plus one warning; no live host trial was repeated and token savings were not measured, only the word target and routing-block size.
- Tags v0.1.0, v0.1.1 and v0.2.0 are unchanged.

## v0.2.2 development (2026-11-26)

Automated: 90 tests passed locally on macOS with Python 3.9.6 and 3.15.2 (82 before, plus eight
new tests and one extended case). Run against v0.2.1's scripts, the same test files showed seven
of the new tests and the extended case failing (seven failures, one error) and all passing on the
fixed scripts. The eighth new test only guards the routing block and passes on both. They cover running
operations written as list items, line width, exit codes of hook scripts on bad arguments,
shared Claude hooks in uninstall and doctor, a timed-out Git call, the Git index staying
byte-identical after hook runs, UTF-8 output under a legacy code page, the `updated_at` hint and
the routing block being identical in both places and small.

Audit: a read-only audit of v0.2.1 against four real projects is recorded in
[evidence/audit-2026-11-26.md](evidence/audit-2026-11-26.md), including its own breaches of the
read-only rule. Its measurements came from copies and mock projects; its token figures are
estimates.

Hosted: PR #12 passed all 12 Package checks jobs on head `3f0dd15` and was merged as `1d63b79`. Its
first run failed on the four Windows jobs because the new code-page test wrote its fixture with
cp1252; the test now writes UTF-8 and the product code was unchanged. Not covered: a Windows host
session, live host sessions with the new routing text, and any change in agent behavior.

## Release v0.2.2 evidence (2026-11-26)

- PR #12 (fixes) was merged as `1d63b79`; PR #13 (release preparation, docs only) as `521d566`.
  PR #13's pull-request run [45704300518](https://github.com/kristianrolando/cross-agent-handoff/actions/runs/45704300518)
  passed all six jobs. Its twin push run was still queued on macOS when the PR was merged, so the
  merge relied on the pull-request run for the identical commit `9909dd5`.
- Annotated tag `v0.2.2` (object `bd4cdf7`) targets `521d566`. The maintainer asked for the release;
  the agent pushed the tag. Package checks on the tag, [run 45705163151](https://github.com/kristianrolando/cross-agent-handoff/actions/runs/45705163151), and on main, [run 45705151065](https://github.com/kristianrolando/cross-agent-handoff/actions/runs/45705151065), succeeded.
- [Publish release run 45705163155](https://github.com/kristianrolando/cross-agent-handoff/actions/runs/45705163155): checks and publish succeeded.
- [Release v0.2.2](https://github.com/kristianrolando/cross-agent-handoff/releases/tag/v0.2.2) is Latest, not a draft or prerelease, published 2026-11-25T21:32:06Z (2026-11-26 in UTC+7). Its body matches docs/releases/v0.2.2.md apart from a trailing newline.
- Limits: the routing text was not tried in a live host session and is not shown to change agent behavior; no Windows host session was run.
- Tags v0.1.0, v0.1.1, v0.2.0 and v0.2.1 are unchanged.

## v0.2.3 development (2026-11-26)

Automated: 93 tests passed locally on macOS with Python 3.9.6 and 3.15.2 (90 before, plus three new tests).
Run against v0.2.2's scripts, the same test files failed on all three new tests and on the
extended Claude hooks case (three failures, one error); all pass on the fixed scripts. They cover
the Claude hook command run through `/bin/sh -c`, paths containing `$` or a
backtick, reporting of entries written for such paths by an older version, upgrade of the bare
`$CLAUDE_PROJECT_DIR` form, an unreadable manifest in doctor, plain install and `--update`, and
the warnings in the `save` result.

Hosted: PR #16 passed all 12 Package checks jobs (the pull-request and push runs, on Ubuntu,
macOS and Windows with Python 3.9 and 3.14) on head `f1912ae` and was merged as `5662150`.

Not covered: a Windows host session (the PowerShell rewrite of `${CLAUDE_PROJECT_DIR}` follows
Claude Code's documentation) and any live host session. Source of the fixes: the read-only audit in
[evidence/audit-2026-11-26.md](evidence/audit-2026-11-26.md).

## Release v0.2.3 evidence (2026-11-26)

- PR #16 (fixes) was merged as `5662150` and PR #17 (release preparation, docs only) as `c7737aa`.
  Both passed all 12 Package checks jobs (pull-request and push runs); the Package checks run on
  `main` for the merge commit, [45711039866](https://github.com/kristianrolando/cross-agent-handoff/actions/runs/45711039866), also succeeded.
- Annotated tag `v0.2.3` (object `77fd494`) targets `c7737aa`. The maintainer asked for the release;
  the agent pushed the tag. Package checks on the tag, [run 45711238899](https://github.com/kristianrolando/cross-agent-handoff/actions/runs/45711238899), succeeded.
- [Publish release run 45711238994](https://github.com/kristianrolando/cross-agent-handoff/actions/runs/45711238994): checks and publish succeeded.
- [Release v0.2.3](https://github.com/kristianrolando/cross-agent-handoff/releases/tag/v0.2.3) is Latest, not a draft or prerelease, published 2026-11-25T22:12:58Z (2026-11-26 in UTC+7). Its body matches docs/releases/v0.2.3.md apart from a trailing newline.
- Limits: the PowerShell rewrite of `${CLAUDE_PROJECT_DIR}` was not run on Windows; no live host session used the fixes.
- Tags v0.1.0, v0.1.1, v0.2.0, v0.2.1 and v0.2.2 are unchanged.

## v0.3.0 development (2026-11-26)

Automated: 98 tests passed locally on macOS with Python 3.9.6 and 3.15.2 (93 before, plus five
new tests). The size-hint and doctor tests fail on v0.2.3's scripts. A backtest of the size hints
on the audit's checkpoint variants located the original Project A checkpoint's 1,046 words before the
first section and Project C's 13,082 words of extra sections and 626-word Next, and stayed quiet or
printed one line on the compacted variants.

Live trial (second pass): [live-trial-2026-11-26-routing-block-v2.md](evidence/live-trial-2026-11-26-routing-block-v2.md).
Hosted: PR #19 passed all 12 Package checks jobs (pull-request and push runs, Ubuntu, macOS and Windows,
Python 3.9 and 3.14) on head `389883a` and was merged as `7094708`.

Not covered: a second host (the Antigravity CLI auto-denied shell commands in headless mode and its allow-rule
syntax was not found), Windows host sessions, real projects, and any proof that the same effect holds with
the skill installed.

## Release v0.3.0 evidence (2026-11-26)

- PR #19 (changes) was merged as `7094708` and PR #20 (release preparation, docs only) as `af5c52f`;
  both passed all 12 Package checks jobs. The Package checks run on `main` for the merge commit,
  [45714543377](https://github.com/kristianrolando/cross-agent-handoff/actions/runs/45714543377), also succeeded.
- Annotated tag `v0.3.0` (object `9968abe`) targets `af5c52f`. The maintainer asked for the release;
  the agent pushed the tag. Package checks on the tag, [run 45714596600](https://github.com/kristianrolando/cross-agent-handoff/actions/runs/45714596600), succeeded.
- [Publish release run 45714596537](https://github.com/kristianrolando/cross-agent-handoff/actions/runs/45714596537): checks and publish succeeded.
- [Release v0.3.0](https://github.com/kristianrolando/cross-agent-handoff/releases/tag/v0.3.0) is Latest, not a draft or prerelease, published 2026-11-25T22:36:20Z (2026-11-26 in UTC+7). Its body matches docs/releases/v0.3.0.md apart from a trailing newline.
- Limits: the trial behind the routing block ran one model on one host with a synthetic project; no second host, no Windows host session, no skill-installed run.
- Tags v0.1.0 to v0.2.3 are unchanged.

## v0.3.1 development (2026-11-26)

Automated: 103 tests passed locally on macOS with Python 3.9.6 and 3.15.2 (98 before, plus five
new tests). Each new test fails on v0.3.0's scripts. They cover a wrongly typed config value,
the file mode kept by `save` (POSIX only), the `--host` label check, the lock folder's
`.gitignore` with a missing final newline, and the chunked file digest. The original audit patches
were lost with the session's scratch folder, so the fixes were rewritten from the findings; the
audit's measurement of 1.10 GB resident memory for a 1 GB file was not repeated.

Hosted: PR #22 passed all 12 Package checks jobs (pull-request and push runs, Ubuntu, macOS and Windows,
Python 3.9 and 3.14) on head `456ba7c` and was merged as `6b5fc70`.

Not covered: Windows host sessions.

## Release v0.3.1 evidence (2026-11-26)

- PR #22 (fixes) was merged as `6b5fc70` and PR #24 (release preparation, docs only) as `d941734`;
  both passed all 12 Package checks jobs. The Package checks run on `main` for the merge commit,
  [45749264545](https://github.com/kristianrolando/cross-agent-handoff/actions/runs/45749264545), also succeeded.
- Annotated tag `v0.3.1` (object `71997e8`) targets `d941734`. The maintainer asked for the release;
  the agent pushed the tag. Package checks on the tag, [run 45749303541](https://github.com/kristianrolando/cross-agent-handoff/actions/runs/45749303541), succeeded.
- [Publish release run 45749303535](https://github.com/kristianrolando/cross-agent-handoff/actions/runs/45749303535): checks and publish succeeded.
- [Release v0.3.1](https://github.com/kristianrolando/cross-agent-handoff/releases/tag/v0.3.1) is Latest, not a draft or prerelease, published 2026-11-26T03:30:27Z (10:30 in UTC+7). Its body matches docs/releases/v0.3.1.md apart from a trailing newline.
- Limits: the fixes were rewritten after the original patches were lost; memory use on a 1 GB file was not re-measured; no Windows host session.
- Tags v0.1.0 to v0.3.0 are unchanged.

## Unreleased: CLAUDE.md import (2026-12-04)

Setup now adds `@AGENTS.md` to the project-root `CLAUDE.md` for Claude Code, and the host pointer
carries the clock and compaction rules. Local: 104 tests OK on macOS with Python 3.15.2;
`git diff --check` clean. Live: [the 2026-12-04 trial](evidence/live-trial-2026-12-04-claude-md.md)
ran the old pointer against the import, 8 runs each, on Claude Code 2.1.319 with
`claude-sonnet-5-5` in the synthetic fixture. Every agent under the pointer opened `AGENTS.md`
first. The arms did not differ on size (8/8 and 8/8) or planted facts (8/8 and 8/8); the clock
check differed by one run (8/8 and 7/8), inconclusive by the reading rule. Not covered: the new pointer text, other hosts, real projects and compaction.
A PR review then pointed out that a new root `CLAUDE.md` drops nested `AGENTS.md` files. Checked
on Claude Code 2.1.319 with `haiku`, one run per layout, reading a file in the subfolder: with no
`CLAUDE.md` the model reported the root and nested markers; with only a root import, the root
marker; with a `CLAUDE.md` import beside both files, both again. The `.claude/AGENTS.md` and
parent-directory cases follow the official page and were not run.
Hosted checks: 12/12 passed on PR #26 in the former repository. After the repository was
re-created, [run 47340918906](https://github.com/kristianrolando/cross-agent-handoff/actions/runs/47340918906)
passed 6/6 on main `e06cb86`.

## Unreleased: writer warning, F14, Antigravity systemMessage (2026-12-05)

Local: 106 tests OK on macOS with Python 3.15.2; `git diff --check` clean. New tests cover the
changed-files warning (it asks to check active writers and fits one 300-character line), escaped
control characters in a file name (one real `WARNING:` line, no raw escape byte), and the
Antigravity step shape (`systemMessage` only).
Documentation: the [Antigravity hooks page](https://antigravity.google/docs/hooks) lists
`ephemeralMessage` as deprecated in favor of `systemMessage`, an object with its own
`systemMessage` string, and lets each inject step carry one field. Host skill and hook facts were
rechecked on official pages; `cursor.com/docs/skills` redirected to the Grok Build docs.
Live, Antigravity CLI 1.5.24 with `gemini-4-carbon-low`, temporary projects, no global setting
changed: a probe `SessionStart` hook returning `systemMessage` and one returning `ephemeralMessage`
each delivered a planted code that the model repeated. Then this branch's skill copy and
`hooks.py install --host antigravity` in a fresh project: the model repeated the code from the
checkpoint's Next section and the escaped name of a file containing a newline, and the `Stop`
hook wrote a snapshot. One run each. Not covered: the Antigravity App and IDE, Windows, trust
prompts, and older Antigravity versions that may predate `systemMessage`.
Hosted: [PR #1](https://github.com/kristianrolando/cross-agent-handoff/pull/1) passed all 18
Package checks jobs (pull-request and push runs; Ubuntu, macOS and Windows; Python 3.9, 3.14 and
3.15) on head `024cd6a` and was merged as `57a7c03` with the maintainer's approval. The earlier
cancelled macOS Python 3.9 job of run 47364576941 (`e286b31`) passed when re-run.
Release preparation: v0.3.2 notes, version 0.3.2 in the plugin manifest and skill `VERSION`,
CHANGELOG dated 2026-12-05. Tag and publication wait for the maintainer.

## Release v0.3.2 evidence (2026-12-05)

- PR #1 (fixes) was merged as `57a7c03` and PR #2 (release preparation, docs only) as `7f89f96`;
  both passed all 18 Package checks jobs. The merge commit has the same tree as PR #2's tested
  head `4b146a2`. Package checks on `main` for it,
  [run 47492862764](https://github.com/kristianrolando/cross-agent-handoff/actions/runs/47492862764), passed 9/9.
- Annotated tag `v0.3.2` (object `e06f3f8`) targets `7f89f96`. The maintainer approved the
  release; the agent pushed the tag. Package checks on the tag,
  [run 47492881495](https://github.com/kristianrolando/cross-agent-handoff/actions/runs/47492881495), passed 9/9
  (Ubuntu, macOS and Windows; Python 3.9, 3.14 and 3.15).
- [Publish release run 47492881517](https://github.com/kristianrolando/cross-agent-handoff/actions/runs/47492881517): checks and publish succeeded.
- [Release v0.3.2](https://github.com/kristianrolando/cross-agent-handoff/releases/tag/v0.3.2) is Latest, not a draft or prerelease, has no assets, and was published 2026-12-05T07:13:06Z (14:13 in UTC+7). Its body matches docs/releases/v0.3.2.md apart from a trailing newline.
- Limits: Antigravity App and IDE, Windows host sessions and older Antigravity versions were not tried; the install routes were not re-run for this release.
- Tags v0.1.0 to v0.3.1 are unchanged.

## Install routes after v0.3.2 (2026-12-05)

- Claude Code plugin, on the maintainer's machine with their permission: before, the installed
  plugin was 0.3.1 from commit `794b5ab` of the pre-rewrite history. The plugin was uninstalled,
  the `cross-agent-tools` marketplace removed and re-added from `kristianrolando/cross-agent-handoff`,
  and the plugin installed again: version 0.3.2, commit `0e40fd7` (main after PR #3), enabled. The
  cache folder matches `git archive 0e40fd7` of the plugin path apart from Claude Code's own
  `.in_use` marker. Older cache folders (0.2.1 to 0.3.1) remain; Claude Code manages them. No
  Claude Code hook or setting points at a versioned cache path.
- Not changed, reported to the maintainer: an Antigravity user copy of the plugin is still 0.3.1,
  and hooks in another of the maintainer's projects point at it.
- Skills CLI 1.10.1, README route, in a temporary project with `--copy` and telemetry off: the
  skill landed as real directories (not links) in `.agents/skills` and `.claude/skills`, identical
  to the skill at `0e40fd7`; the lock file records that commit and copy mode. The user-level skill
  folders and the global lock file were unchanged.

## Evidence-gap trial (2026-12-05)

[Full record](evidence/live-trial-2026-12-05-evidence-gap.md): synthetic fixtures, 8 runs per arm,
current routing block against none, project skill installed in both arms.

- **A, Claude Code 2.1.319, `claude-sonnet-5-5`, ordinary work prompt:** any save of `HANDOFF.md`
  8/8 against 0/8 (supports the block); a save after each step 1/8 against 0/8 (inconclusive).
  No run read `SKILL.md`. US$1.80.
- **B, Codex CLI 0.173.0-alpha.4.1, `gpt-6-luna` effort high, handoff prompt:** size 8/8 against
  7/8, clock 8/8 against 8/8, nine facts 0/8 against 1/8 by the literal scorer and 6/8 against 7/8
  read by hand, job pid kept 8/8 against 8/8: all inconclusive. `SKILL.md` text reached the agent
  in 7/8 runs in each arm, so the block was not tested alone. Run although `ps` is blocked in the
  `workspace-write` sandbox: 7 of 16 checkpoints recorded the live job as stopped or absent, and
  10 of 16 failed the helper's structure check. 5.08 million input tokens (4.49 million cached),
  83 thousand output, no usage limit.
- Review finding (2026-12-06): the watcher could order a save before a note written in the same
  0.2 s poll, which would undercount W1. Verified and fixed (modification time, new tests). A re-score
  of the 16 raw A logs gives the same result, W1 1/8 against 0/8, because no run had a save and a
  note in the same poll.
- Runner changes are listed in the record: inherited `CLAUDE*` variables removed before A, and a
  false usage-limit stop after t17 fixed before t18.
- Not covered: other models, a work prompt on Codex, Codex without the skill installed, real
  projects. The skill and block were not changed from these results.

## Evidence-gap record merged (2026-12-08)

- [PR #4](https://github.com/kristianrolando/cross-agent-handoff/pull/4) was merged at the
  maintainer's request as merge commit `9bc8d0b` (head `2945b18`, 18 of 18 checks passed on the
  pull request). The Codex review thread (P2, watcher order) was resolved first; Codex had reviewed
  `60a0117`, not the fix commit.
- [Package checks on main](https://github.com/kristianrolando/cross-agent-handoff/actions/runs/48016802340)
  passed, 9 of 9 jobs. The branch `docs/evidence-gap-trial` was then deleted locally and on origin;
  all its commits are in main.
- The raw logs of Experiments A and B were not found afterwards, so the trial can no longer be
  scored again from them ([details](evidence/live-trial-2026-12-05-evidence-gap.md#raw-logs-no-longer-present-2026-12-08)).

## Git output decoding (2026-12-08)

- Tests were committed before the fix (`e374626`) and failed on all nine hosted jobs
  ([run](https://github.com/kristianrolando/cross-agent-handoff/actions/runs/48085957870)): Windows
  with its own code page (unchanged files reported, commit subject and Git root garbled), macOS
  with forced ISO 8859-1 and EUC-KR locales (also no resume context), and Linux with a file name
  that is not UTF-8 (no resume context). The test of escaped output failed everywhere.
- With the fix, 115 tests pass locally on macOS with Python 3.9.6 and 3.15.2 (one Linux-only test
  skipped), and the end-to-end probe of the plan no longer reports the unchanged file under any of
  its three locales. Hosted results for the fixed commit are on the pull request.
- Checked and not fixed: a name stored decomposed (NFD) is still reported on macOS, the same with
  the code of main before this change.
- Review finding (Codex P2 on PR #6): with a legacy `i18n.logOutputEncoding` or
  `i18n.commitEncoding`, subjects still printed as escapes. Reproduced; the new test failed for both
  settings, then `git log` was asked for UTF-8. 116 tests pass locally on the same two Pythons.
- Not covered: a real Windows machine with a non-Western code page, and a non-UTF-8 Linux locale.
