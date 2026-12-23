"""Check the completeness of a local pilot record without transmitting it."""
import json
import sys
from pathlib import Path

FIELDS = 'workflow owner allowed_actions prohibited_actions baseline benefit_threshold error_ceiling stop_conditions rollback_owner'.split()
CONTROLS = 'access quality economics human_review recovery monitoring'.split()


def filled(value):
    return isinstance(value, str) and bool(value.strip())


def review(data):
    if not isinstance(data, dict) or set(data) != set(FIELDS + ['controls']):
        raise ValueError
    checks = data['controls']
    if not isinstance(checks, dict) or set(checks) != set(CONTROLS):
        raise ValueError
    gaps = [key for key in FIELDS if not filled(data[key])]
    for key in CONTROLS:
        item = checks[key]
        if not isinstance(item, dict) or item.get('status') not in ('pending', 'pass', 'fail'):
            raise ValueError
        if item['status'] != 'pass' or not all(filled(item.get(k)) for k in ('reviewer','evidence')):
            gaps.append(key)
    return gaps


if __name__ == '__main__':
    try:
        if len(sys.argv) != 2:
            raise ValueError
        gaps = review(json.loads(Path(sys.argv[1]).read_text(encoding='utf-8')))
    except (OSError, ValueError):
        sys.exit(2)
    print('Hold: ' + ', '.join(gaps) if gaps else 'Ready for human review')
    sys.exit(int(bool(gaps)))
