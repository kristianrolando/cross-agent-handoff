"""Event order in the evidence-gap trial watcher (same polling interval)."""
import importlib.util
import os
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
TRIAL = ROOT / 'docs' / 'evidence' / 'live-trial-2026-12-05-evidence-gap' / 'trial.py'
spec = importlib.util.spec_from_file_location('evidence_gap_trial', TRIAL)
trial = importlib.util.module_from_spec(spec)
spec.loader.exec_module(trial)

D1, D2, D3 = trial.DELIVERABLES


class PollOrderTests(unittest.TestCase):
    def test_same_poll_changes_are_ordered_by_modification_time(self):
        with tempfile.TemporaryDirectory() as tmp:
            os.mkdir(os.path.join(tmp, 'notes'))
            files = trial.watched('work')
            (Path(tmp) / 'HANDOFF.md').write_text('base\n')
            state = {f: trial.digest(os.path.join(tmp, f)) for f in files}
            note = Path(tmp) / D1
            note.write_text('x\n')
            save = Path(tmp) / 'HANDOFF.md'
            save.write_text('base\nsaved\n')
            # The deliverable was written first, the save second.
            os.utime(note, ns=(1_000_000_000, 1_000_000_000))
            os.utime(save, ns=(2_000_000_000, 2_000_000_000))
            events = trial.poll(tmp, files, state)
            self.assertEqual([e['path'] for e in events], [D1, 'HANDOFF.md'])
            self.assertEqual(trial.poll(tmp, files, state), [])


class SavesAfterEachStepTests(unittest.TestCase):
    def events(self, with_mtime):
        # Three steps, each a deliverable then a save, each pair inside one polling pass. The
        # old watcher scanned HANDOFF.md first, so it stamped the save a little earlier.
        out = []
        for i, d in enumerate([D1, D2, D3]):
            t = 100.0 + i
            if with_mtime:
                out.append({'t': t, 'path': d, 'event': 'created', 'm': int(t * 1e9)})
                out.append({'t': t + 0.001, 'path': 'HANDOFF.md', 'event': 'changed', 'm': int((t + 0.0005) * 1e9)})
            else:
                out.append({'t': t, 'path': 'HANDOFF.md', 'event': 'changed'})
                out.append({'t': t + 0.001, 'path': d, 'event': 'created'})
        return out

    def test_modification_time_keeps_save_after_its_deliverable(self):
        self.assertEqual(trial.saves_after_each_step(self.events(True), 110.0), (3, 3))

    def test_old_log_without_modification_time_still_loses_the_order(self):
        # Documents the limit that made the 2026-12-05 logs ambiguous inside one interval.
        after, found = trial.saves_after_each_step(self.events(False), 110.0)
        self.assertEqual(found, 3)
        self.assertLess(after, 3)

    def test_save_before_first_deliverable_and_after_last_only(self):
        ev = [{'t': 1.0, 'path': 'HANDOFF.md', 'event': 'changed'},
              {'t': 2.0, 'path': D1, 'event': 'created'},
              {'t': 3.0, 'path': D2, 'event': 'created'},
              {'t': 4.0, 'path': D3, 'event': 'created'},
              {'t': 5.0, 'path': 'HANDOFF.md', 'event': 'changed'}]
        self.assertEqual(trial.saves_after_each_step(ev, 6.0), (1, 3))


if __name__ == '__main__':
    unittest.main()
