"""Advisory lock and switch-log scenarios; agent names are labels, not running hosts."""
from datetime import datetime, timedelta, timezone
import importlib.util
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / 'skills' / 'cross-agent-handoff' / 'scripts'
sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_handoff import checkpoint  # noqa: E402

spec = importlib.util.spec_from_file_location('fixture_lock', SCRIPTS / 'lock.py')
lock_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lock_module)


class LockTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = (Path(self.temp.name) / 'motion project').resolve()
        self.root.mkdir()
        (self.root / 'HANDOFF.md').write_text(checkpoint())
        self.lock_file = self.root / '.handoff' / 'lock.json'
        self.log_file = self.root / '.handoff' / 'log.jsonl'

    def tearDown(self):
        self.temp.cleanup()

    def lock(self, *args, expected=0, env=None):
        result = subprocess.run([sys.executable, str(SCRIPTS / 'lock.py'), *args, '--project', str(self.root)],
                                text=True, capture_output=True, timeout=60,
                                env=dict(os.environ, **(env or {})))
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        return json.loads(result.stdout) if expected == 0 else result

    def log(self):
        return [json.loads(line) for line in self.log_file.read_text().splitlines()]

    def age_heartbeat(self, minutes):
        record = json.loads(self.lock_file.read_text())
        record['heartbeat'] = (datetime.now(timezone.utc) - timedelta(minutes=minutes)).isoformat()
        self.lock_file.write_text(json.dumps(record))

    def test_acquire_release_and_switch_log(self):
        self.assertEqual(self.lock('status')['state'], 'free')
        first = self.lock('acquire', '--agent', 'claude', '--alias', 'claude-A', '--reason', 'new-session')
        self.assertEqual(first['result'], 'acquired')
        self.assertEqual(self.lock('status')['state'], 'fresh')
        self.assertEqual(self.lock('acquire', '--agent', 'claude', '--alias', 'claude-A')['result'], 'already-held')
        self.lock('release', '--agent', 'claude', '--alias', 'claude-A')
        self.assertFalse(self.lock_file.exists())
        self.lock('acquire', '--agent', 'codex', '--reason', 'limit')
        entries = self.log()
        self.assertEqual([e['to'] for e in entries], ['claude/claude-A', 'codex'])
        self.assertEqual(entries[1]['from'], 'claude/claude-A')
        self.assertEqual(entries[1]['reason'], 'limit')
        self.assertEqual(entries[1]['reason_source'], 'reported')
        self.assertEqual(len(entries[1]['checkpoint_sha256']), 64)
        self.assertIn('lock.json', (self.root / '.handoff' / '.gitignore').read_text())

    def test_log_append_preserves_empty_and_complete_line_bytes(self):
        self.log_file.parent.mkdir()
        self.log_file.write_bytes(b'')
        first = self.lock('acquire', '--agent', 'claude')['log']
        first_bytes = (json.dumps(first) + os.linesep).encode('utf-8')
        self.assertEqual(self.log_file.read_bytes(), first_bytes)
        self.lock('release', '--agent', 'claude')
        second = self.lock('acquire', '--agent', 'codex')['log']
        self.assertEqual(second['from'], 'claude')
        self.assertEqual(self.log_file.read_bytes(),
                         first_bytes + (json.dumps(second) + os.linesep).encode('utf-8'))

    def test_missing_final_newline_does_not_glue_two_records(self):
        self.lock('acquire', '--agent', 'claude')
        self.lock('release', '--agent', 'claude')
        # Complete JSON record, but interrupted before its line terminator.
        previous = self.log_file.read_bytes().rstrip(b'\r\n')
        self.log_file.write_bytes(previous)
        second = self.lock('acquire', '--agent', 'codex')['log']
        self.assertEqual(second['from'], 'claude')
        self.assertEqual(self.log_file.read_bytes(),
                         previous + os.linesep.encode() + (json.dumps(second) + os.linesep).encode())
        self.lock('release', '--agent', 'codex')
        self.assertEqual(self.lock('acquire', '--agent', 'cursor')['log']['from'], 'codex')
        self.assertEqual([entry['to'] for entry in self.log()], ['claude', 'codex', 'cursor'])

    def test_partial_tail_keeps_existing_bytes_and_next_record_readable(self):
        self.lock('acquire', '--agent', 'claude')
        self.lock('release', '--agent', 'claude')
        # An interrupted append left invalid JSON, which last_writer already skips.
        previous = self.log_file.read_bytes() + b'{"to": "interrupted'
        self.log_file.write_bytes(previous)
        second = self.lock('acquire', '--agent', 'codex')['log']
        self.assertEqual(second['from'], 'claude')
        self.assertEqual(self.log_file.read_bytes(),
                         previous + os.linesep.encode() + (json.dumps(second) + os.linesep).encode())
        self.lock('release', '--agent', 'codex')
        self.assertEqual(self.lock('acquire', '--agent', 'cursor')['log']['from'], 'codex')
        lines = self.log_file.read_bytes().splitlines()
        self.assertEqual(lines[1], b'{"to": "interrupted')
        self.assertEqual(json.loads(lines[2])['to'], 'codex')

    def test_existing_cr_without_lf_is_completed_without_rewriting(self):
        self.lock('acquire', '--agent', 'claude')
        self.lock('release', '--agent', 'claude')
        previous = self.log_file.read_bytes().rstrip(b'\r\n') + b'\r'
        self.log_file.write_bytes(previous)
        second = self.lock('acquire', '--agent', 'codex')['log']
        self.assertEqual(self.log_file.read_bytes(),
                         previous + b'\n' + (json.dumps(second) + os.linesep).encode())
        self.assertEqual([entry['to'] for entry in self.log()], ['claude', 'codex'])

    def test_unreadable_log_keeps_baseline_acquire_and_force_release_behavior(self):
        self.lock('acquire', '--agent', 'claude')
        self.lock('release', '--agent', 'claude')
        previous = self.log_file.read_bytes()
        original_open = open
        original_read_text = Path.read_text

        def write_only_open(path, mode='r', *args, **kwargs):
            if Path(path) == self.log_file and ('r' in mode or '+' in mode):
                raise PermissionError('synthetic read denial')
            return original_open(path, mode, *args, **kwargs)

        def write_only_read_text(path, *args, **kwargs):
            if path == self.log_file:
                raise PermissionError('synthetic read denial')
            return original_read_text(path, *args, **kwargs)

        with mock.patch.object(lock_module, 'open', side_effect=write_only_open, create=True), \
                mock.patch.object(Path, 'read_text', write_only_read_text):
            acquired = lock_module.run(['acquire', '--project', str(self.root), '--agent', 'codex'])
            # Baseline cannot read the previous writer, but acquisition and append still succeed.
            self.assertEqual(acquired['result'], 'acquired')
            self.assertIsNone(acquired['log']['from'])
            self.assertEqual(json.loads(self.lock_file.read_text())['agent'], 'codex')
            released = lock_module.run(['force-release', '--project', str(self.root), '--yes'])
            self.assertEqual(released['result'], 'released')
            self.assertFalse(self.lock_file.exists())

        lines = self.log_file.read_bytes().splitlines()
        self.assertEqual(self.log_file.read_bytes()[:len(previous)], previous)
        self.assertEqual(json.loads(lines[1]), acquired['log'])
        self.assertEqual(json.loads(lines[2])['reason'], 'force-release')
        self.assertEqual(len(lines), 3)

    def test_unreadable_partial_tail_preserves_baseline_append_bytes(self):
        self.log_file.parent.mkdir()
        previous = b'{"to": "interrupted'
        self.log_file.write_bytes(previous)
        original_open = open

        def write_only_open(path, mode='r', *args, **kwargs):
            if Path(path) == self.log_file and ('r' in mode or '+' in mode):
                raise PermissionError('synthetic read denial')
            return original_open(path, mode, *args, **kwargs)

        entry = {'to': 'codex'}
        with mock.patch.object(lock_module, 'open', side_effect=write_only_open, create=True):
            lock_module.append_log(self.root, entry)
        # Without reading the tail, preserve the original append behavior rather than
        # inventing a separator that would change all healthy write-only logs.
        self.assertEqual(self.log_file.read_bytes(),
                         previous + (json.dumps(entry) + os.linesep).encode())

    def test_append_write_failure_propagates_without_retry(self):
        writer = mock.MagicMock()
        writer.__enter__.return_value = writer
        writer.write.side_effect = OSError('synthetic write failure')
        writer.tell.return_value = 0

        def synthetic_open(path, mode='r', *args, **kwargs):
            if 'a' in mode:
                return writer
            return io.BytesIO()

        with mock.patch.object(lock_module, 'open', side_effect=synthetic_open, create=True):
            with self.assertRaisesRegex(OSError, 'synthetic write failure'):
                lock_module.append_log(self.root, {'to': 'codex'})
        writer.write.assert_called_once()

    def test_log_append_failure_is_not_reported_as_success(self):
        self.log_file.mkdir(parents=True)
        result = self.lock('acquire', '--agent', 'claude', expected=1)
        self.assertEqual(result.stdout, '')
        self.assertTrue(self.log_file.is_dir())
        # Preserve acquisition-before-logging behavior: no rollback or silent success.
        self.assertEqual(json.loads(self.lock_file.read_text())['agent'], 'claude')

    def test_fresh_lock_blocks_silent_resume(self):
        self.lock('acquire', '--agent', 'claude', '--alias', 'claude-A')
        result = self.lock('acquire', '--agent', 'claude', '--alias', 'claude-B', expected=3)
        self.assertIn('held by claude/claude-A', result.stderr)
        self.assertIn('--confirm-takeover', result.stderr)
        self.assertEqual(json.loads(self.lock_file.read_text())['alias'], 'claude-A')
        result = self.lock('release', '--agent', 'codex', expected=3)
        self.assertTrue(self.lock_file.exists())

    def test_stale_lock_still_needs_confirmation_then_logs_takeover(self):
        self.lock('acquire', '--agent', 'antigravity')
        self.age_heartbeat(30)
        self.assertEqual(self.lock('status')['state'], 'stale')
        result = self.lock('acquire', '--agent', 'claude', '--alias', 'claude-B', expected=3)
        self.assertIn('stale heartbeat does not prove', result.stderr)
        taken = self.lock('acquire', '--agent', 'claude', '--alias', 'claude-B', '--reason', 'limit',
                          '--confirm-takeover')
        self.assertEqual(taken['result'], 'taken-over')
        entry = self.log()[-1]
        self.assertTrue(entry['takeover'])
        self.assertEqual(entry['from'], 'antigravity')
        self.assertEqual(entry['previous_state'], 'stale')
        self.assertEqual(json.loads(self.lock_file.read_text())['alias'], 'claude-B')

    def test_alias_from_environment_and_privacy_check(self):
        self.lock('acquire', '--agent', 'claude', env={'HANDOFF_AGENT_ALIAS': 'claude-A'})
        self.assertEqual(json.loads(self.lock_file.read_text())['alias'], 'claude-A')
        result = self.lock('acquire', '--agent', 'codex', '--alias', 'me@example.com', expected=2)
        self.assertIn('no emails', result.stderr)

    def test_host_label_is_checked_like_the_alias(self):
        result = self.lock('acquire', '--agent', 'claude', '--host', 'me@example.com', expected=2)
        self.assertIn('no emails', result.stderr)
        self.assertFalse(self.lock_file.exists())
        self.lock('acquire', '--agent', 'claude', '--host', 'claude')
        self.assertEqual(json.loads(self.lock_file.read_text())['host'], 'claude')

    def test_ignore_file_keeps_lock_and_temp_files_out_of_git_and_survives_a_missing_newline(self):
        ignore = self.root / '.handoff' / '.gitignore'
        ignore.parent.mkdir()
        ignore.write_bytes(b'notes.txt')  # No trailing newline: appending must not glue two names together.
        self.lock('acquire', '--agent', 'claude')
        lines = ignore.read_text().splitlines()
        self.assertIn('notes.txt', lines)
        self.assertIn('lock.json', lines)
        self.assertIn('.lock.json-*', lines)
        self.lock('release', '--agent', 'claude')
        self.lock('acquire', '--agent', 'claude')
        self.assertEqual(ignore.read_text().splitlines().count('lock.json'), 1)

    def test_force_release_requires_yes_and_is_logged(self):
        self.lock('acquire', '--agent', 'codex')
        self.lock('force-release', expected=2)
        self.lock('force-release', '--yes')
        self.assertFalse(self.lock_file.exists())
        self.assertEqual(self.log()[-1]['reason'], 'force-release')

    def test_snapshot_refreshes_heartbeat_only_for_the_lock_host(self):
        self.lock('acquire', '--agent', 'codex', '--host', 'codex')
        self.age_heartbeat(30)
        payload = json.dumps({'hook_event_name': 'Stop', 'cwd': str(self.root)})
        for host, expected in (('claude', 'stale'), ('codex', 'fresh')):
            subprocess.run([sys.executable, str(SCRIPTS / 'snapshot.py'), '--hook', '--host', host],
                           input=payload, text=True, capture_output=True, check=True, timeout=60)
            self.assertEqual(self.lock('status')['state'], expected, host)

    def test_inject_warns_about_a_held_lock(self):
        self.lock('acquire', '--agent', 'claude', '--alias', 'claude-A')
        output = subprocess.run([sys.executable, str(SCRIPTS / 'inject.py'), '--project', str(self.root)],
                                text=True, capture_output=True, check=True, timeout=60).stdout
        self.assertIn('WARNING: Advisory lock held by claude/claude-A (fresh', output)

    def test_corrupt_lock_is_reported_not_overwritten_silently(self):
        self.lock_file.parent.mkdir(parents=True)
        self.lock_file.write_text('{broken')
        status = self.lock('status')
        self.assertEqual(status['holder'], 'unknown')
        self.lock('acquire', '--agent', 'codex', expected=3)
        self.assertEqual(self.lock_file.read_text(), '{broken')


if __name__ == '__main__':
    unittest.main(verbosity=2)
