# Plan: shared Git module (F35, F16)

Status: the decoding fix was implemented on 2026-12-08 after the maintainer's approval; the shared
module was not built. The sections below are the proposal as written against main `9bc8d0b`, except
"Outcome".

## Outcome

- Windows is affected: the new tests failed there before the fix on Python 3.9, 3.14 and 3.15
  ([run](https://github.com/kristianrolando/cross-agent-handoff/actions/runs/48085957870)).
- Also found by that run: on Linux, one file name that is not valid UTF-8 dropped the whole resume
  context. It is fixed too.
- Change from the proposal: the surrogates are escaped in `inject.escape`, not by changing the
  encoding in `inject.main`, so both output formats stay valid text.

## Do the findings still hold?

Findings: [audit of 2026-11-26](../evidence/audit-2026-11-26.md).

| Finding | Today | Evidence |
| --- | --- | --- |
| F16: a read-only Git call rewrites `.git/index` | **No.** Fixed in v0.2.2 | `snapshot.git` sets `GIT_OPTIONAL_LOCKS=0` and `diff.autoRefreshIndex=false`; `test_hook_git_calls_leave_the_index_alone`. Probe on 2026-12-08 (git 2.54.0, Python 3.15.2, 50 stat-dirty files): `git_state`, `tracked_clean`, `git_info` and both `check-ignore` calls left the index unchanged; a plain `git diff --stat HEAD` rewrote it |
| F35: several Git wrappers, repeated module loading (maintainability, rated low, not adversarially verified) | **Yes** | Four `subprocess` Git call sites: `snapshot.git`, `handoff.git_info`, `hooks.ignored_by_git`, `install.ignored` (the last two nearly identical); timeouts of 5 and 10 s. Six `spec_from_file_location` loads in five files; an `inject.py` process executes `snapshot.py` twice (directly and through `lock.py`) |

## A problem found while checking

`snapshot.git` and `handoff.git_info` use `text=True` with no encoding, so Git's UTF-8 output is
decoded with the locale's encoding. Probe of `inject.py` on 2026-12-08, macOS, Python 3.9.6,
`PYTHONUTF8=0`, one committed and unchanged file with a non-ASCII name and a newer time:

| Locale | Result |
| --- | --- |
| UTF-8 | Correct: the file is not reported |
| ISO 8859-1 | The unchanged file is reported as changed (false warning) |
| EUC-KR | No resume context at all: `UnicodeDecodeError` on stderr, exit 0 |

`tracked_clean` alone behaved the same on Python 3.15.2 with `PYTHONUTF8=0`. The locale was forced.
The realistic case is Windows with an ANSI code page on Python 3.14 or older; **Windows was not
tested**. Python 3.15 uses UTF-8 mode by default, which avoids it. `git_info` has the same pattern
but was not probed.

## Recommended approach

Do not build the shared module. Fix the decoding where it is:

1. In `snapshot.git` and `handoff.git_info`, take bytes from Git and decode them with
   `sys.getfilesystemencoding()` and `surrogateescape`, so names match what `os.scandir` returns.
2. In `inject.main`, encode the output with `errors='backslashreplace'`; the current strict
   encoding would fail on an escaped byte.

Alternative, not recommended: one `gitio.py` for all four call sites and the module loading. It
touches six scripts and changes nothing a user can see, and installed copies must move together.

## Files

`scripts/snapshot.py`, `scripts/handoff.py`, `scripts/inject.py`, `tests/test_autosave.py`,
`CHANGELOG.md`. A release is a separate maintainer decision.

## Tests

Write the failing test first: a committed, unchanged, non-ASCII file with a newer time, `inject.py`
run in a subprocess with `PYTHONUTF8=0`; expect context and no report of that file. It runs with the
native code page on the Windows CI jobs and with a forced locale on macOS; skip it where the
filesystem encoding follows the locale (Linux). If it passes on Windows before the fix, the Windows
claim above is wrong: record that and lower the priority. Also cover a non-ASCII commit subject, a
non-ASCII project path in `inspect`, and the existing index test.

## Risks

- Commit subjects are text, not paths; on a non-UTF-8 Linux locale they may still print wrongly,
  though without a crash.
- Escaped bytes must still pass through the control-character escaping added for F14.
- No user report of this exists; the evidence is the probe above.

## Worth doing?

- **Shared module: no, not now.** F16 is closed and F35 alone is tidiness. Reconsider when a fix
  next has to be made in more than one of those call sites for a reason users can see.
- **Decoding fix: yes, small**, starting with the test that shows whether Windows is affected.
