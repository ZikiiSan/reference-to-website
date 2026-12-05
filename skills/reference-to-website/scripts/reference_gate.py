#!/usr/bin/env python3
"""Check a recorded reference-sufficiency decision; does not authenticate evidence."""
import argparse
import json
import sys
from pathlib import Path
from urllib.parse import urlsplit

def require(value, message):
    if not value:
        raise ValueError(message)

def keys(obj, expected):
    require(isinstance(obj, dict) and set(obj) == set(expected), 'Missing or unexpected fields')

def text(value):
    require(isinstance(value, str) and 0 < len(value.strip()) <= 4000, 'Expected bounded nonempty text')

def evaluate(data, action):
    keys(data, ('schema_version', 'assessment', 'image_access', 'candidates', 'confirmation'))
    require(type(data['schema_version']) is int and data['schema_version'] == 1, 'Unsupported schema')
    require(action in ('art_commit', 'independent_work'), 'Unknown action')
    a = data['assessment']
    keys(a, ('sufficiency', 'impact', 'unresolved', 'evidence'))
    require(a['sufficiency'] in ('sufficient', 'insufficient', 'ambiguous'), 'Invalid sufficiency')
    require(a['impact'] in ('high', 'low'), 'Invalid impact')
    text(a['unresolved']); text(a['evidence'])
    require(data['image_access'] in ('available', 'unavailable'), 'Invalid access state')
    candidates = data['candidates']
    require(isinstance(candidates, list) and len(candidates) in (0, 2, 3), 'Use zero pending options or two to three researched directions')
    ids = set()
    for c in candidates:
        keys(c, ('id', 'source_url', 'credit', 'observed', 'relevance', 'added_assumption', 'unknown', 'image_inspected'))
        for field in ('id', 'source_url', 'credit', 'observed', 'relevance', 'added_assumption', 'unknown'):
            text(c[field])
        require(c['id'] not in ids, 'Duplicate candidate ID'); ids.add(c['id'])
        u = urlsplit(c['source_url'])
        require(u.scheme in ('http', 'https') and bool(u.netloc), 'Verified source URL required')
        require(c['image_inspected'] is True, 'Do not claim an uninspected image as visual evidence')
    require(not candidates or data['image_access'] == 'available', 'Unavailable image access cannot supply inspected research candidates')
    confirmation = data['confirmation']
    confirmed = False
    if confirmation is not None:
        keys(confirmation, ('kind', 'locator', 'resolution', 'choice', 'detail'))
        require(confirmation['kind'] == 'user_explicit', 'Confirmation must be attributable to the user')
        text(confirmation['locator']); text(confirmation['detail'])
        if confirmation['resolution'] == 'candidate':
            require(isinstance(confirmation['choice'], str) and confirmation['choice'] in ids, 'User must choose a shown candidate')
        elif confirmation['resolution'] == 'user_clarification':
            require(confirmation['choice'] is None, 'Text clarification uses choice null')
        else:
            raise ValueError('Invalid confirmation resolution')
        confirmed = True
    required = a['impact'] == 'high' and a['sufficiency'] != 'sufficient'
    pending = required and not confirmed
    return {'art_direction_pending': pending, 'allowed': not pending or action == 'independent_work', 'action': action,
            'next_step': ('request_additional_image_or_concrete_text' if data['image_access'] == 'unavailable' else 'search_2_to_3_visual_directions_then_ask' if not candidates else 'ask_user_to_confirm') if pending else 'continue_within_existing_authority',
            'limitation': 'Record validation only; independently verify user provenance, visual evidence and scope.'}

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('file'); p.add_argument('--action', required=True, choices=('art_commit', 'independent_work'))
    args = p.parse_args()
    try:
        path = Path(args.file)
        require(path.stat().st_size <= 1_000_000, 'Input too large')
        result = evaluate(json.loads(path.read_text(encoding='utf-8')), args.action)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        sys.exit(0 if result['allowed'] else 3)
    except (ValueError, OSError, TypeError, KeyError) as e:
        print('Error: ' + str(e), file=sys.stderr); sys.exit(2)
