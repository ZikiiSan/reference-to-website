#!/usr/bin/env python3
"""Project-local, dependency-free constraint revisions. Never executes feedback."""
import argparse
import hashlib
import json
import os
import re
import sys
from pathlib import Path

DIMENSIONS = ('composition', 'architecture', 'navigation', 'reading_path', 'image_text', 'space', 'typography', 'color', 'material', 'motion', 'interaction', 'responsive', 'accessibility', 'content')

def check(ok, message):
    if not ok:
        raise ValueError(message)

def exact(obj, keys):
    check(isinstance(obj, dict) and set(obj) == set(keys), 'Unexpected or missing fields: ' + ', '.join(keys))

def string(value, maximum=2000):
    check(isinstance(value, str) and 0 < len(value.strip()) <= maximum, 'Expected bounded nonempty text')

def read(path):
    check(not path.is_symlink(), 'Symlinks are not accepted')
    check(path.stat().st_size <= 1_000_000, 'Input exceeds 1 MB')
    return json.loads(path.read_text(encoding='utf-8'))

def digest(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, ensure_ascii=False).encode()).hexdigest()

def write_new(path, obj):
    with path.open('x', encoding='utf-8') as stream:
        json.dump(obj, stream, ensure_ascii=False, indent=2)
        stream.write('\n')

def replace(path, obj):
    check(not path.is_symlink(), 'Symlinks are not accepted')
    tmp = path.with_suffix('.pending')
    write_new(tmp, obj)
    os.replace(tmp, path)

def storage(project, create=False):
    p = Path(project).absolute()
    check(p.is_dir(), 'Project directory must already exist')
    check(all(not x.is_symlink() for x in (p, *p.parents)), 'Project symlink paths are not accepted')
    root = p / '.reference-design'
    if create:
        root.mkdir()
    check(root.is_dir() and not root.is_symlink(), 'Initialize a real project-local directory first')
    check(not any(x.is_symlink() for x in root.rglob('*')), 'Ledger symlinks are not accepted')
    return root

def load_state(root):
    state = read(root / 'state.json')
    exact(state, ('schema_version', 'project', 'revision', 'constraints', 'events'))
    check(type(state['schema_version']) is int and state['schema_version'] == 1 and type(state['revision']) is int and state['revision'] >= 0, 'Invalid state version')
    string(state['project'], 100)
    check(isinstance(state['constraints'], dict) and set(state['constraints']) <= set(DIMENSIONS), 'Invalid constraint dimensions')
    for value in state['constraints'].values():
        string(value)
    check(isinstance(state['events'], list), 'Invalid event ledger')
    replay = dict(state, revision=0, constraints={}, events=[])
    for event in state['events']:
        exact(event, ('revision', 'kind', 'record', 'sha256'))
        check(type(event['revision']) is int and event['revision'] > 0, 'Invalid event revision')
        check(event['kind'] in ('feedback', 'rollback'), 'Invalid event kind')
        check(re.fullmatch(r'record-\d{6}\.json', event['record']) is not None, 'Invalid event path')
        record = read(root / event['record'])
        check(digest(record) == event['sha256'], 'Record hash mismatch')
        exact(record, ('kind', 'payload', 'before_sha256', 'constraints'))
        check(record['kind'] == event['kind'], 'Record kind mismatch')
        check(record['before_sha256'] == digest(replay), 'Broken before-state chain')
        check(isinstance(record['constraints'], dict) and set(record['constraints']) <= set(DIMENSIONS), 'Invalid recorded constraints')
        for value in record['constraints'].values():
            string(value)
        replay = dict(replay, revision=event['revision'], constraints=record['constraints'], events=replay['events'] + [event])
    check([x['revision'] for x in state['events']] == list(range(1, state['revision'] + 1)), 'Revision chain mismatch')
    check(digest(state) == digest(replay), 'Current state does not match recorded revisions')
    return state

def validate_feedback(f):
    exact(f, ('schema_version', 'project', 'source', 'feedback', 'changes', 'checks'))
    check(type(f['schema_version']) is int and f['schema_version'] == 1, 'Unsupported feedback schema')
    string(f['project'], 100)
    exact(f['source'], ('kind', 'locator'))
    check(f['source']['kind'] == 'user_explicit', 'Only explicit user feedback can update constraints')
    string(f['source']['locator'], 500)
    string(f['feedback'], 4000)
    check(isinstance(f['changes'], list) and 0 < len(f['changes']) <= len(DIMENSIONS), 'Invalid change count')
    seen = set()
    for c in f['changes']:
        exact(c, ('dimension', 'constraint', 'evidence'))
        check(c['dimension'] in DIMENSIONS and c['dimension'] not in seen, 'Invalid or duplicate dimension')
        seen.add(c['dimension'])
        string(c['constraint']); string(c['evidence'], 1000)
    check(isinstance(f['checks'], list) and 0 < len(f['checks']) <= 20, 'Expected acceptance checks')
    for c in f['checks']:
        string(c, 1000)
    return f

def proposal(root, file):
    state = load_state(root)
    f = validate_feedback(read(Path(file)))
    check(f['project'] == state['project'], 'Feedback belongs to another project')
    return {'schema_version': 1, 'project': state['project'], 'base_revision': state['revision'], 'base_sha256': digest(state), 'feedback': f}

def validate_proposal(root, file):
    p = read(Path(file))
    exact(p, ('schema_version', 'project', 'base_revision', 'base_sha256', 'feedback'))
    check(type(p['schema_version']) is int and p['schema_version'] == 1, 'Invalid proposal version')
    state = load_state(root)
    validate_feedback(p['feedback'])
    check(p['project'] == p['feedback']['project'] == state['project'], 'Project mismatch')
    check(type(p['base_revision']) is int and p['base_revision'] == state['revision'] and p['base_sha256'] == digest(state), 'Stale or changed baseline')
    return p, state

def save_revision(root, state, constraints, kind, payload):
    n = state['revision'] + 1
    before = root / ('revision-%06d.json' % state['revision'])
    if before.exists():
        check(read(before) == state, 'Snapshot conflict')
    else:
        write_new(before, state)
    record = {'kind': kind, 'payload': payload, 'before_sha256': digest(state), 'constraints': constraints}
    filename = 'record-%06d.json' % n
    write_new(root / filename, record)
    after = dict(state, revision=n, constraints=constraints, events=state['events'] + [{'revision': n, 'kind': kind, 'record': filename, 'sha256': digest(record)}])
    replace(root / 'state.json', after)
    return after

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest='command', required=True)
    p = sub.add_parser('init'); p.add_argument('project'); p.add_argument('--name', required=True)
    for command in ('validate', 'show'):
        sub.add_parser(command).add_argument('project')
    p = sub.add_parser('propose'); p.add_argument('project'); p.add_argument('--feedback', required=True); p.add_argument('--out', required=True)
    p = sub.add_parser('apply'); p.add_argument('project'); p.add_argument('--proposal', required=True); p.add_argument('--reviewed', action='store_true', help='Assert that source, scope, safety and acceptance checks were reviewed; this is not permission verification')
    p = sub.add_parser('rollback'); p.add_argument('project'); p.add_argument('--to', type=int, required=True); p.add_argument('--reviewed', action='store_true')
    args = ap.parse_args()
    if args.command == 'init':
        string(args.name, 100)
        root = storage(args.project, True)
        result = {'schema_version': 1, 'project': args.name, 'revision': 0, 'constraints': {}, 'events': []}
        write_new(root / 'state.json', result)
    else:
        root = storage(args.project)
        if args.command in ('validate', 'show'):
            result = load_state(root)
        elif args.command == 'propose':
            result = proposal(root, args.feedback)
            out = Path(args.out).absolute()
            check(out.parent.resolve() == root.resolve() and not out.is_symlink(), 'Proposals must stay directly inside project .reference-design')
            check(re.fullmatch(r'proposal-[a-zA-Z0-9_-]+\.json', out.name) is not None, 'Use proposal-NAME.json')
            write_new(out, result)
        elif args.command == 'apply':
            check(args.reviewed, 'Review source, scope and checks; then use --reviewed')
            p, state = validate_proposal(root, args.proposal)
            constraints = dict(state['constraints'])
            constraints.update({c['dimension']: c['constraint'] for c in p['feedback']['changes']})
            result = save_revision(root, state, constraints, 'feedback', p)
        else:
            check(args.reviewed, 'Review rollback; then use --reviewed')
            state = load_state(root)
            check(0 <= args.to < state['revision'], 'Rollback must name an earlier revision')
            old = read(root / ('revision-%06d.json' % args.to))
            check(old['project'] == state['project'] and old['revision'] == args.to, 'Invalid snapshot')
            # Match the snapshot to the immutable record chain, not a bare revision number.
            next_record = read(root / ('record-%06d.json' % (args.to + 1)))
            check(digest(old) == next_record['before_sha256'], 'Snapshot hash mismatch')
            result = save_revision(root, state, old['constraints'], 'rollback', {'to_revision': args.to})
    print(json.dumps(result, ensure_ascii=False, indent=2))

if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError, KeyError, TypeError, json.JSONDecodeError) as error:
        print('Error: ' + str(error), file=sys.stderr)
        sys.exit(2)
