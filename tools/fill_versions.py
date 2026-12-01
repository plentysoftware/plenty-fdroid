#!/usr/bin/env python3
"""Puts each app's newest version from the built F-Droid index into the website (every <span data-v="...">).

    python3 tools/fill_versions.py fdroid/repo/index-v1.json site [connect-version]
"""
import json
import pathlib
import re
import sys

index, site = sys.argv[1], pathlib.Path(sys.argv[2])
newest = {}
for pkg, builds in json.load(open(index))['packages'].items():
    best = max(builds, key=lambda b: b.get('versionCode', 0))
    newest[pkg] = best['versionName']
if len(sys.argv) > 3 and sys.argv[3]:
    newest['connect'] = sys.argv[3].lstrip('v')
for page in site.rglob('*.html'):
    text = page.read_text()
    new = re.sub(r'(<span data-v="([^"]+)">)[^<]*(</span>)',
                 lambda m: m.group(1) + newest.get(m.group(2), m.group(0)[len(m.group(1)):-7]) + m.group(3), text)
    if new != text:
        page.write_text(new)
print(newest)
