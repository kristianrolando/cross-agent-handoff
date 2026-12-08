#!/usr/bin/env python3
"""Print compact resume context from the checkpoint and the actual files.

Python 3.9+, standard library only. Works with or without hooks: the scan for files
changed after the checkpoint runs now, so an abrupt stop is detected on any host.
Output is a route to inspection, not evidence. Always exits 0 so a session-start hook
cannot break the host.
"""
import argparse
import importlib.util
import json
import os
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('cross_agent_handoff_snapshot', HERE / 'snapshot.py')
snapshot = importlib.util.module_from_spec(spec)
spec.loader.exec_module(snapshot)
handoff = snapshot.handoff
spec = importlib.util.spec_from_file_location('cross_agent_handoff_lock', HERE / 'lock.py')
lock = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lock)
LISTED_FILES = 15
WIDTH = 300  # Characters per printed line; the checkpoint keeps the full text.
# Lines a successor must see before rerunning long jobs (base template and profiles), also when
# written as a list item or in bold, as agents often do.
OPERATIONS = re.compile(r'^(?:[-*+]\s+)?(?:\*\*)?(?:Writers ?/ ?operations|Running renders|Renders)(?:\*\*)?\s*:', re.I)
ITEM = re.compile(r'^(\s*)[-*+]\s+\S')
# C0 and C1 controls except tab, Unicode line and paragraph separators, and the surrogates that
# stand for undecodable bytes in names (they cannot be encoded as UTF-8).
CONTROL = re.compile('[\x00-\x08\x0a-\x1f\x7f-\x9f\ud800-\udfff  ]')
ESCAPES = {'\n': '\\n', '\r': '\\r'}


def operation_lines(text):
    """Operation labels, plus the list items under a label that has no text of its own."""
    lines = text.splitlines()
    found = []
    for index, line in enumerate(lines):
        label = line.strip()
        if not OPERATIONS.match(label):
            continue
        found.append(label)
        if OPERATIONS.sub('', label).strip():
            continue
        indent = len(line) - len(line.lstrip())
        nested = ITEM.match(line) is not None  # A list-item label owns only deeper items.
        for follow in lines[index + 1:index + 6]:
            item = ITEM.match(follow)
            if not item or (nested and len(item.group(1)) <= indent):
                break
            found.append('  ' + follow.strip())
    return found


def section(text, name, limit):
    match = re.search(r'^## ' + re.escape(name) + r'\n(.*?)(?=^## |\Z)', text, re.M | re.S)
    lines = [line for line in (match[1].strip().splitlines() if match else []) if line.strip()]
    return lines[:limit] + (['(... see ' + name + ' in the checkpoint)'] if len(lines) > limit else [])


def latest_snapshot(root):
    try:
        return json.loads((root / '.handoff' / 'auto' / 'latest.json').read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return None


def build(root, checkpoint, config):
    lines = ['cross-agent-handoff resume context (generated from project files; verify before trusting)']
    path = root / checkpoint
    if not path.is_file():
        lines.append('No ' + checkpoint + ' found. Use the cross-agent-handoff skill to recover or initialize.')
        return lines
    text = path.read_text(encoding='utf-8', errors='replace').replace('\r\n', '\n')
    meta = {key: (handoff.fields(text, key) or ['?'])[0].strip()
            for key in ('task_status', 'handoff', 'writer', 'updated_at', 'language', 'profile')}
    summary = 'Checkpoint: {} | task_status: {} | handoff: {} | writer: {}'.format(
        checkpoint, meta['task_status'], meta['handoff'], meta['writer'])
    for key in ('updated_at', 'language', 'profile'):
        if meta[key] != '?':
            summary += ' | {}: {}'.format(key, meta[key])
    lines.append(summary)

    warnings = []
    errors = handoff.validate(text)
    if errors:
        warnings.append('Checkpoint fails structural checks: ' + '; '.join(errors[:3]))
    words = len(text.split())
    if words > handoff.WORD_TARGET:
        warnings.append('{} ({} words) At the next save, collapse completed work to one line with a link '
                        'to its durable record.'.format(handoff.WORD_WARNING, words))
    warnings.extend(handoff.size_hints(text))
    if meta['handoff'] in ('working', 'recovery'):
        warnings.append('Checkpoint says handoff: {} (writer: {}). Confirm that session has stopped '
                        'before editing overlapping files.'.format(meta['handoff'], meta['writer']))
    changes = snapshot.changes_since_checkpoint(root, checkpoint, config)
    if changes['files'] or changes['commits']:
        warnings.append('{} files and {} commits changed after {} was saved ({}). Another session or job may '
                        'still be writing, or the last one stopped before saving. Check for active writers '
                        'first, then recover from the actual files, not the checkpoint alone.'.format(
                            len(changes['files']), len(changes['commits']), checkpoint, changes['reference']))
    if changes['truncated']:
        warnings.append('The change scan stopped early after {} entries; inspect the project directly.'.format(
            changes['scanned']))
    held = lock.state(root, float(config['lock_stale_minutes']))
    if held['state'] != 'free':
        warnings.append('Advisory lock held by {} ({}, heartbeat {} min ago). Do not edit overlapping files until '
                        'the user confirms that session has stopped; then take over with lock.py acquire '
                        '--confirm-takeover.'.format(held['holder'], held['state'], held.get('heartbeat_minutes')))
    last = latest_snapshot(root)
    event = (last or {}).get('event') or {}
    if event.get('error') and last.get('checkpoint', {}).get('sha256') == handoff.digest(path.read_bytes()):
        warnings.append('The last recorded session ended with error "{}" at {}.'.format(
            event['error'], last.get('created_at')))
    lines.extend('WARNING: ' + item for item in warnings)

    lines.append('Task:')
    lines.extend('  ' + line for line in section(text, 'Task', 8))
    lines.append('Next:')
    lines.extend('  ' + line for line in section(text, 'Next', 6))
    operations = operation_lines(text)
    if operations:
        lines.append('Running operations (check before rerunning anything):')
        lines.extend('  ' + line for line in operations[:8])
    if changes['files']:
        lines.append('Changed after the checkpoint (newest first):')
        for rel, size, mtime in changes['files'][:LISTED_FILES]:
            lines.append('  {}  ({} bytes, {})'.format(rel, size, snapshot.iso(mtime)))
        if len(changes['files']) > LISTED_FILES:
            lines.append('  ... {} more'.format(len(changes['files']) - LISTED_FILES))
    if changes['commits']:
        lines.append('Commits after the checkpoint:')
        lines.extend('  ' + commit for commit in changes['commits'][:10])
    if last:
        lines.append('Last mechanical snapshot: {} (event: {}, recent files: {})'.format(
            last.get('created_at'), event.get('hook_event_name') or event.get('hookEventName') or 'manual',
            (last.get('recent_files') or {}).get('count')))
    lines.append('Use the cross-agent-handoff skill to resume: read applicable instructions and the '
                 'checkpoint, inspect actual files and changes, preserve unfinished work, then continue.')
    return lines


def escape(line):
    """Show control characters and undecodable bytes from project text (names, commits) as escapes."""
    return CONTROL.sub(lambda match: ESCAPES.get(match.group(), '\\u{:04x}'.format(ord(match.group()))), line)


def render(lines, limit, output_format):
    # Escape first: a file name with a newline could otherwise print a fake WARNING line.
    lines = [escape(line) for line in lines]
    # The line cap alone does not bound size: one unwrapped checkpoint paragraph is one line.
    lines = [line if len(line) <= WIDTH else line[:WIDTH - 3] + '...' for line in lines]
    if len(lines) > limit:
        lines = lines[:limit - 1] + ['(output capped at {} lines)'.format(limit)]
    text = '\n'.join(lines)
    if output_format == 'antigravity':
        # Antigravity documents ephemeralMessage as deprecated; systemMessage replaces it.
        return json.dumps({'injectSteps': [{'systemMessage': {'systemMessage': text}}]})
    return text


def run(argv=None, stdin=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--project', help='Project directory; default: hook input, then cwd')
    parser.add_argument('--checkpoint', default='HANDOFF.md')
    parser.add_argument('--hook', action='store_true', help='Read the host hook JSON from stdin')
    parser.add_argument('--format', default='text', choices=('text', 'antigravity'))
    parser.add_argument('--max-lines', type=int)
    args = parser.parse_args(argv)
    payload = snapshot.read_event((stdin or sys.stdin).read())[1] if args.hook else {}
    workspaces = payload.get('workspacePaths') or []
    start = (args.project or payload.get('cwd') or (workspaces[0] if workspaces else None)
             or os.environ.get('CLAUDE_PROJECT_DIR') or os.getcwd())
    root = snapshot.find_root(start, args.checkpoint)
    if root is None:
        return ''  # Not a continuity project; stay silent inside hooks.
    config = snapshot.load_config(root)
    return render(build(root, args.checkpoint, config), args.max_lines or int(config['max_lines']), args.format)


def main():
    try:
        output = run()
        if output:
            # Hook stdout is a pipe; on Windows before Python 3.15 it defaults to the ANSI code
            # page, which cannot encode checkpoint text such as arrows and would drop the output.
            stream = getattr(sys.stdout, 'buffer', None)
            if stream is None:
                print(output)
            else:
                stream.write((output + '\n').encode('utf-8'))
                stream.flush()
    except SystemExit as exc:  # argparse exits 2 on a hook command from another skill version.
        if exc.code not in (0, None):
            print('inject: invalid arguments; no resume context printed.', file=sys.stderr)
    except Exception as exc:  # A session-start hook must never break the host.
        print('inject: failed: {}: {}'.format(type(exc).__name__, exc), file=sys.stderr)
    return 0


if __name__ == '__main__':
    sys.exit(main())
