#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Run all portable self-tests (VobSub, text rendering, SUP input)."""
from __future__ import annotations

import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CASES = [
    (ROOT / 'tests' / 'selftest.py', [str(ROOT / 'demo' / 'demo.idx')]),
    (ROOT / 'tests' / 'text_selftest.py', []),
    (ROOT / 'tests' / 'sup_selftest.py', []),
    (ROOT / 'tests' / 'bitmap_selftest.py', []),
]


def main() -> int:
    for script, args in CASES:
        print(f'== {script.name} ==', flush=True)
        result = subprocess.run([sys.executable, str(script), *args], cwd=ROOT)
        if result.returncode != 0:
            return result.returncode
    print('All tests passed.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
