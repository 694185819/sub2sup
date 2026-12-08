#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CI guard: the homepage must mention the current version and history."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
version = re.search(
    r"__version__ = '([^']+)'",
    (ROOT / 'src' / 'sub2sup' / '__init__.py').read_text(encoding='utf-8'),
).group(1)
readme = (ROOT / 'README.md').read_text(encoding='utf-8')
assert f'当前版本 **v{version}**' in readme, 'README current version is stale'
assert f'| **v{version}** |' in readme, 'README version history is missing'
print('README version', version)
