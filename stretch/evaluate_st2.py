"""Reproduce the ST2 paired comparison against the saved post-CP4 commit.

Run from the repository root with python -m stretch.evaluate_st2.
Only generated evidence is written to results/.
"""
from __future__ import annotations

import json
from pathlib import Path
import subprocess
import types

from logix.gen import canonical_sha, load_slice
from logix.harness import load_parts, run_slice
from starter.attribution import failure_table
from starter.compare import compare_runs
from starter.full_chain import summarize_runs

PRE_ST2_COMMIT = '6805a709b1116a748386528c78475b05d9658405'
ROOT = Path(__file__).resolve().parent.parent


def main():
    source = subprocess.check_output(
        ['git', 'show', f'{PRE_ST2_COMMIT}:product/decide.py'], cwd=ROOT).decode('utf-8')
    before_decide = types.ModuleType('decide_before_st2')
    exec(compile(source, f'{PRE_ST2_COMMIT}:product/decide.py', 'exec'), before_decide.__dict__)
    pack = load_slice(ROOT / 'data' / 'my_slice')
    digest = canonical_sha({k: pack[k] for k in ('world', 'cases', 'manifest')})
    frozen = (ROOT / 'data/my_slice/manifest.sha256').read_text(encoding='utf-8').strip()
    if digest != frozen:
        raise ValueError('Team manifest changed')
    before_parts = load_parts('product')
    before_parts['decide'] = before_decide
    before = run_slice(pack, before_parts)
    after = run_slice(pack, load_parts('product'))
    b_summary, a_summary = summarize_runs(before), summarize_runs(after)
    # All other product modules must be identical to the saved pre-ST2 version.
    for name in ('voice', 'receipt', 'knowledge', 'memory', 'act'):
        saved = subprocess.check_output(
            ['git', 'show', f'{PRE_ST2_COMMIT}:product/{name}.py'], cwd=ROOT)
        current = (ROOT / 'product' / f'{name}.py').read_bytes()
        if saved.replace(b'\r\n', b'\n') != current.replace(b'\r\n', b'\n'):
            raise ValueError(f'Unexpected change outside ST2: {name}')
    result = {
        'before_commit': PRE_ST2_COMMIT,
        'manifest_sha256': digest,
        'before': {'summary': b_summary, 'failure_table': failure_table(before)},
        'after': {'summary': a_summary, 'failure_table': failure_table(after)},
        'compare': compare_runs(b_summary, a_summary, digest, digest, frozen),
    }
    output = ROOT / 'results' / 'stretch_st2_compare.json'
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({
        'before_pass_hat_k': b_summary['pass_hat_k'],
        'after_pass_hat_k': a_summary['pass_hat_k'],
        'before_cost': b_summary['cost_per_solved_vnd'],
        'after_cost': a_summary['cost_per_solved_vnd'],
        'after_failures': result['after']['failure_table'],
        'compare': result['compare'],
    }, indent=2))


if __name__ == '__main__':
    main()
