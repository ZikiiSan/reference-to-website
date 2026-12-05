#!/usr/bin/env python3
"""Validate declared structural hypotheses, not visual quality or semantic truth."""
import argparse
import itertools
import json
import sys
from pathlib import Path
AXES = ('architecture', 'entry', 'navigation', 'reading_path', 'image_text', 'space', 'motion')

def validate(data):
    if not isinstance(data, dict) or set(data) != {'schema_version', 'candidates'} or type(data['schema_version']) is not int or data['schema_version'] != 1:
        raise ValueError('Expected schema_version 1 and candidates')
    candidates = data['candidates']
    if not isinstance(candidates, list) or len(candidates) < 3:
        raise ValueError('At least three structural candidates are required')
    ids = set()
    for c in candidates:
        if not isinstance(c, dict) or set(c) != {'id', 'evidence', 'axes', 'risk', 'check'}:
            raise ValueError('Invalid candidate fields')
        if not isinstance(c['id'], str) or not c['id'] or c['id'] in ids:
            raise ValueError('Unique candidate IDs are required')
        ids.add(c['id'])
        if not isinstance(c['evidence'], list) or not c['evidence'] or not all(isinstance(x,str) and x.strip() for x in c['evidence']):
            raise ValueError('Evidence anchors or explicit assumption IDs required')
        if not isinstance(c['axes'], dict) or set(c['axes']) != set(AXES):
            raise ValueError('All seven structural axes required')
        if not all(isinstance(v, str) and v.strip() for v in [*c['axes'].values(),c['risk'],c['check']]):
            raise ValueError('Nonempty axis descriptions, risk and check required')
    pairs = []
    for a,b in itertools.combinations(candidates, 2):
        different = [k for k in AXES if a['axes'][k].strip().casefold() != b['axes'][k].strip().casefold()]
        if len(different) < 3:
            raise ValueError('Pair %s/%s differs on fewer than three declared structural axes' % (a['id'],b['id']))
        pairs.append({'pair': [a['id'],b['id']], 'declared_different_axes': different})
    return {'record_check': 'pass', 'semantic_visual_check': 'not_tested', 'pairs': pairs}

if __name__ == '__main__':
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('file'); a=p.parse_args()
    try:
        path=Path(a.file)
        if path.stat().st_size > 1_000_000: raise ValueError('Input exceeds 1 MB')
        print(json.dumps(validate(json.loads(path.read_text(encoding='utf-8'))), ensure_ascii=False, indent=2))
    except (ValueError, OSError, KeyError, TypeError) as e:
        print('Error: '+str(e), file=sys.stderr); sys.exit(2)
