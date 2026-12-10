"""Calculate review deadlines for fictional record categories using explicitly supplied retention days and hold flags."""
import argparse
import json
import re
import hashlib
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from collections import Counter, defaultdict
import random


def schema(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError('unexpected fields')


def integer(value, low=0, high=10**12):
    if type(value) is not int or not low <= value <= high:
        raise ValueError('integer out of range')
    return value


def items(value, limit=10000):
    if not isinstance(value, list) or len(value) > limit:
        raise ValueError('expected bounded list')
    return value


def label(value):
    if not isinstance(value, str) or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.-]{0,79}', value):
        raise ValueError('invalid label')
    return value


def day(value):
    if not isinstance(value,str) or not re.fullmatch(r'[0-9]{4}-[0-9]{2}-[0-9]{2}',value):
        raise ValueError('invalid ISO date')
    return date.fromisoformat(value)

def run(p):
    schema(p,['as_of','retention_days','records']); today=day(p['as_of']); rules=p['retention_days']
    if not isinstance(rules,dict) or not rules or len(rules)>1000: raise ValueError('invalid rules')
    for k,v in rules.items(): label(k); integer(v,0,36500)
    seen=set(); counts=Counter(); results=[]
    for row in items(p['records']):
        schema(row,['id','category','created','hold']); k=label(row['id']); cat=label(row['category']); created=day(row['created'])
        if k in seen or cat not in rules or created>today or type(row['hold']) is not bool: raise ValueError('invalid record')
        seen.add(k); deadline=created+timedelta(days=rules[cat]); status='hold' if row['hold'] else ('review-due' if deadline<=today else 'not-due')
        counts[status]+=1; results.append({'id':k,'review_date':deadline.isoformat(),'status':status})
    return {'counts':dict(sorted(counts.items())),'records':results}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    args = parser.parse_args()
    try:
        if not args.input.is_file():
            raise ValueError('regular file required')
        with args.input.open('rb') as handle:
            data = handle.read(2_000_001)
        if len(data) > 2_000_000:
            raise ValueError('input too large')
        print(json.dumps(run(json.loads(data)), indent=2, allow_nan=False))
    except (OSError, ValueError, TypeError, OverflowError, RecursionError) as exc:
        parser.exit(2, f'Invalid input: {type(exc).__name__}\n')


if __name__ == '__main__':
    main()
