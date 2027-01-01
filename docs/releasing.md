# Publishing and releases

## Publication status

Public repository: [kristianrolando/cross-agent-handoff](https://github.com/kristianrolando/cross-agent-handoff).
Latest release: [v0.3.3](https://github.com/kristianrolando/cross-agent-handoff/releases/tag/v0.3.3) ([notes](releases/v0.3.3.md)), annotated tag pushed by the agent at the maintainer's request on verified source commit `d2e7da3083dcfac2ea8395149a77b22e78fbf9e2`; [publish run](https://github.com/kristianrolando/cross-agent-handoff/actions/runs/53072072177) succeeded.
Previous release: [v0.3.2](https://github.com/kristianrolando/cross-agent-handoff/releases/tag/v0.3.2) ([notes](releases/v0.3.2.md)), annotated tag pushed by the agent at the maintainer's request on verified source commit `7f89f962efb653929a57663f74cd3072b07e30fb`; [publish run](https://github.com/kristianrolando/cross-agent-handoff/actions/runs/47492881517) succeeded.
Earlier release: [v0.3.1](https://github.com/kristianrolando/cross-agent-handoff/releases/tag/v0.3.1) ([notes](releases/v0.3.1.md)), source commit `d9417343bf8bf7f6c4c445d33b3949d78caa5660`; [publish run](https://github.com/kristianrolando/cross-agent-handoff/actions/runs/45749303535) succeeded.
Earlier release: [v0.3.0](https://github.com/kristianrolando/cross-agent-handoff/releases/tag/v0.3.0) ([notes](releases/v0.3.0.md)), source commit `af5c52f7a2b58a89fabd55698f8076cef5806f71`; [publish run](https://github.com/kristianrolando/cross-agent-handoff/actions/runs/45714596537) succeeded.
Earlier release: [v0.2.3](https://github.com/kristianrolando/cross-agent-handoff/releases/tag/v0.2.3) ([notes](releases/v0.2.3.md)), source commit `c7737aa2cca50457cacca3b48372ec340d5ee99a`; [publish run](https://github.com/kristianrolando/cross-agent-handoff/actions/runs/45711238994) succeeded.
Earlier release: [v0.2.2](https://github.com/kristianrolando/cross-agent-handoff/releases/tag/v0.2.2) ([notes](releases/v0.2.2.md)), source commit `521d566cf8d498ed4a656bf32f4c1ff46642f765`; [publish run](https://github.com/kristianrolando/cross-agent-handoff/actions/runs/45705163155) succeeded.
Earlier release: [v0.2.1](https://github.com/kristianrolando/cross-agent-handoff/releases/tag/v0.2.1) ([notes](releases/v0.2.1.md)), source commit `cca01823992a350319490923ff806b243dad3e10`; [publish run](https://github.com/kristianrolando/cross-agent-handoff/actions/runs/42661782630) succeeded.
Earlier release: [v0.2.0](https://github.com/kristianrolando/cross-agent-handoff/releases/tag/v0.2.0) ([notes](releases/v0.2.0.md)), source commit `3e5f3805441edb4ee17b170f8afe48e04cd92da7`; [publish run](https://github.com/kristianrolando/cross-agent-handoff/actions/runs/42439322328) succeeded.
Earlier release: [v0.1.1](https://github.com/kristianrolando/cross-agent-handoff/releases/tag/v0.1.1) ([notes](releases/v0.1.1.md)), tag pushed by the maintainer on verified source commit `5eb5279d461807582158474aead506692d5c8348`.
Published initial release: [v0.1.0](https://github.com/kristianrolando/cross-agent-handoff/releases/tag/v0.1.0). The tag targets verified source commit `666e04c279d312a375a9ba06b5f9e6dfd3d92204`.

All four release-source CI jobs and the release workflow succeeded; the public Skills CLI discovered and copied the complete skill to both host directories in a disposable project. See docs/validation.md for actual run links and limits. Contributor support is shared through AGENTS.md, CLAUDE.md, CONTRIBUTING.md and HANDOFF.md.

Keep a release frozen at its verified source commit. Closing handoff/evidence updates may follow on main without moving that tag. Never force-move an existing public tag.

Repository re-created (2026-12-04): as a one-time exception to that rule, v0.2.2 to v0.3.1 point to rewritten commits; v0.1.0 to v0.2.1 are unchanged. Pull request numbers and Actions run links in earlier records refer to the former repository and no longer resolve.

## v0.2.0 release checklist

Prepared on branch `feat/wp8-release-prep`; publishing needs the maintainer's explicit approval.

1. Merge the stacked PRs into `main` in order (#1 to #7) with merge commits, and confirm the
   six-job Package checks pass on `main`.
2. Confirm `.claude-plugin/plugin.json` and `skills/cross-agent-handoff/VERSION` read 0.2.0,
   [docs/releases/v0.2.0.md](releases/v0.2.0.md) exists, and the CHANGELOG has a 0.2.0 entry
   (a package test checks all four).
3. Optionally run the [live-trial kit](evidence/live-trial-kit-v0.2.0.md) first and adjust the
   notes' validation paragraph to what was observed.
4. Change the CHANGELOG heading `0.2.0 (unreleased)` to the release date.
5. Push an annotated tag `v0.2.0` on the verified `main` commit (the maintainer runs this):
   `git tag -a v0.2.0 -m "Cross-Agent Handoff v0.2.0"` then `git push origin v0.2.0`.
   The Publish release workflow checks version and notes, runs the suite and publishes.
6. After publication, update the README release badge to v0.2.0, record the run and release
   links in docs/validation.md and this file, and never move the v0.1.0 or v0.1.1 tags.

## Release procedure

1. Verify repository ownership, visibility and current state. Do not overwrite unrelated work.
2. Confirm origin points to the real repository.
3. Push the local main branch. Preserve existing commits and inspect divergence before changing refs; do not force-push.
4. Set topics: agent-skills, claude-code, codex, handoff, ai-agents. Inspect the first hosted Package checks run and fix actual failures.
5. Verify the public skill-install route and Claude plugin marketplace route against the hosted files. Use direct skills for the other documented hosts; the included plugin wrapper remains Claude-specific.
6. On an explicit maintainer release request, use a new tag matching the current plugin manifest version and prepare matching versioned notes. The initial v0.1.0 release below is historical; never reuse or move its tag.
7. Record actual repository, run and release links in HANDOFF.md and docs/validation.md. Keep maintainer feedback distinct from automated or directly observed evidence.

## Initial release notes

Title: Cross-Agent Handoff v0.1.0

Portable sequential handoff across Claude Code, Codex and filesystem-capable agents. Save project context in one compact checkpoint, inspect the actual project on resume, and recover supported facts after interruption without relying on another agent's conversation.

Included:

- Initialize, resume, checkpoint, handoff and recovery procedures.
- Reusable checkpoint template and optional standard-library Python helper.
- Claude Code plugin/catalog and direct skill installation for Codex.
- Shared Claude/Codex contributor instructions and PR template.
- Quick start, before/after examples and compatibility documentation.
- MIT license bundled with the standalone skill.
- Automated protocol/package checks and a configured cross-platform CI matrix.

The core has no cloud, vendor API, IDE or runtime dependency. Python 3.9+ is needed only for the optional helper. The skills CLI installer has its own Node.js requirement. Maintainer-reported successful use and automated evidence are documented separately. The workflow is sequential; no automatic crash save, cross-device synchronization or overlapping-source lock is promised.

## Release workflow

The Publish release workflow checks the manifest version, versioned notes, and package suite before publishing with GitHub's built-in token. Write permission is limited to the publishing job. It runs only on a pushed version tag or a manual dispatch naming the tag; it never runs on ordinary main-branch pushes. An existing release is left unchanged. No personal token is required. The earlier v0.1.0 bootstrap trigger was removed after that release was published, because it would now fail against the 0.1.1 manifest. For a future version, update the manifest and versioned notes in a reviewed change, then trigger explicitly.

## Resolved desktop synchronization

The initial desktop interruption is resolved. The original Mac checkout was reconciled with origin/main, and commit `b0d3e39` records the verification. The interrupted documentation commit `57c17ab` and its published equivalent `fddd8d1` have identical file snapshots; `git diff --quiet 57c17ab fddd8d1` succeeded. The equivalent local commit was dropped during rebase, with no documentation changes lost. Local main and the public branch subsequently matched at `b0d3e39` with a clean working tree.

This is historical evidence of the completed recovery, not a pending synchronization task or a claim that branches remain synchronized forever. For future work from another checkout, inspect current Git status, fetch the known origin, and compare history before choosing whether to fast-forward, rebase or merge. Preserve unfamiliar changes and resolve actual conflicts deliberately.
