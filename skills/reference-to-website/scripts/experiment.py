#!/usr/bin/env python3
"""Dependency-free local experiment records. No network, model calls or publishing."""
import argparse
import hashlib
import json
import shutil
from datetime import datetime, timezone
from pathlib import Path


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_new(path, obj):
    with path.open('x', encoding='utf-8') as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
        f.write('\n')


def contained(root, rel):
    path = (root / rel).resolve()
    if not path.is_relative_to(root.resolve()):
        raise ValueError('Path must stay within the record directory')
    return path


def inventory(root):
    files = {}
    for p in sorted(root.rglob('*')):
        if p.is_symlink():
            raise ValueError(f'Symlink not allowed in frozen source: {p}')
        if p.is_file():
            files[p.relative_to(root).as_posix()] = sha(p)
    if not files:
        raise ValueError('Cannot freeze an empty directory')
    return files


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    init = sub.add_parser('init')
    init.add_argument('directory', type=Path)
    cap = sub.add_parser('capture')
    cap.add_argument('directory', type=Path)
    cap.add_argument('--kind', choices=['prompt', 'output', 'receipt', 'reference', 'review'], required=True)
    cap.add_argument('--file', type=Path, required=True)
    cap.add_argument('--note', required=True, help='Scope and provenance; no secrets')
    check = sub.add_parser('validate')
    check.add_argument('directory', type=Path)
    freeze = sub.add_parser('freeze')
    freeze.add_argument('source', type=Path)
    freeze.add_argument('destination', type=Path)
    verify = sub.add_parser('verify')
    verify.add_argument('snapshot', type=Path)
    args = parser.parse_args()
    if args.command == 'init':
        args.directory.mkdir(parents=True, exist_ok=False)
        (args.directory / 'artifacts').mkdir()
        write_new(args.directory / 'ledger.json', {'schema': 1, 'created_utc': datetime.now(timezone.utc).isoformat(), 'records': []})
        print('Initialized. Empty ledger does not establish experiment completion.')
    elif args.command == 'capture':
        root = args.directory.resolve()
        ledger_path = root / 'ledger.json'
        ledger = json.loads(ledger_path.read_text(encoding='utf-8'))
        if ledger.get('schema') != 1 or not isinstance(ledger.get('records'), list):
            raise ValueError('Invalid ledger')
        if not args.file.is_file():
            raise ValueError('Capture needs an existing file')
        digest = sha(args.file)
        index = len(ledger['records']) + 1
        rel = f'artifacts/{index:04d}-{args.kind}-{digest[:12]}{args.file.suffix}'
        dest = contained(root, rel)
        if dest.exists():
            raise ValueError('Refusing to overwrite artifact')
        shutil.copyfile(args.file, dest)
        ledger['records'].append({'id': index, 'kind': args.kind, 'captured_utc': datetime.now(timezone.utc).isoformat(), 'file': rel, 'sha256': digest, 'note': args.note})
        # Single-writer tool: do not run captures concurrently.
        tmp = root / 'ledger.json.tmp'
        write_new(tmp, ledger)
        tmp.replace(ledger_path)
        print(json.dumps(ledger['records'][-1], ensure_ascii=False))
    elif args.command == 'validate':
        root = args.directory.resolve()
        ledger = json.loads((root / 'ledger.json').read_text(encoding='utf-8'))
        if ledger.get('schema') != 1 or not isinstance(ledger.get('records'), list):
            raise ValueError('Invalid ledger schema')
        for i, rec in enumerate(ledger['records'], 1):
            if rec.get('id') != i or rec.get('kind') not in {'prompt', 'output', 'receipt', 'reference', 'review'}:
                raise ValueError(f'Invalid record {i}')
            if not rec.get('note') or not rec.get('captured_utc'):
                raise ValueError(f'Missing provenance {i}')
            p = contained(root, rec['file'])
            if not p.is_file() or sha(p) != rec['sha256']:
                raise ValueError(f'Hash mismatch or missing file: {rec["file"]}')
        print(f'PASS: {len(ledger["records"])} captured file hashes. Truth, dispatch and completeness are not validated.')
    elif args.command == 'freeze':
        src, dst = args.source.resolve(), args.destination.resolve()
        if dst == src or dst.is_relative_to(src) or src.is_relative_to(dst):
            raise ValueError('Snapshot and source must be separate non-nested directories')
        if dst.exists():
            raise ValueError('Snapshot destination already exists; never overwrite a freeze')
        files = inventory(src)
        dst.mkdir(parents=True)
        shutil.copytree(src, dst / 'payload')
        if inventory(dst / 'payload') != files or inventory(src) != files:
            raise ValueError('Source changed during freeze; do not use this snapshot')
        manifest = {'schema': 1, 'created_utc': datetime.now(timezone.utc).isoformat(), 'files': files}
        write_new(dst / 'manifest.json', manifest)
        print(f'{dst / "manifest.json"}\nSHA256 {sha(dst / "manifest.json")}')
    else:
        manifest = json.loads((args.snapshot / 'manifest.json').read_text(encoding='utf-8'))
        if manifest.get('schema') != 1 or inventory(args.snapshot / 'payload') != manifest['files']:
            raise ValueError('Snapshot content does not match manifest')
        print(f'PASS: frozen payload matches manifest; SHA256 {sha(args.snapshot / "manifest.json")}')


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError) as exc:
        raise SystemExit(f'ERROR: {exc}')
