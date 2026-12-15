"""Replay one real team case and print the checker-visible server state."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from logix.gen import load_slice
from logix.harness import load_parts, run_case


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--case-id', required=True)
    parser.add_argument('--seed', type=int, choices=(11, 22, 33), default=11)
    parser.add_argument('--implementation', choices=('product', 'baseline.product_v0'), default='product')
    args = parser.parse_args()
    pack = load_slice(ROOT / 'data/my_slice')
    case = next((c for c in pack['cases'] if c['case_id'] == args.case_id), None)
    if case is None:
        parser.error('case-id must belong to the team slice')
    trace = run_case(case, pack['world'], args.seed, load_parts(args.implementation))
    sys.stdout.reconfigure(encoding='utf-8')
    print(json.dumps({
        'case_id': args.case_id, 'seed': args.seed, 'implementation': args.implementation,
        'input': {'voice': case['voice'], 'receipt': case['receipt']},
        'steps': trace['steps'], 'error': trace['error'],
        'final_state': trace['final_state'], 'checker': trace['checker'],
    }, ensure_ascii=False, indent=2))
    return 0 if trace['checker']['pass'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
