#!/usr/bin/env python3
"""F-Droid's "What's new" for each APK: its GitHub release notes, as plain text (F-Droid shows up to 500 characters),
written to metadata/<app id>/en-US/changelogs/<versionCode>.txt.

    python3 tools/changelogs.py <folder of APKs> <notes folder (apks.txt and one .md per release)> <metadata folder>
"""
import os
import re
import subprocess
import sys

apks, notes, meta = sys.argv[1:4]
tools = os.path.join(os.environ.get('ANDROID_HOME', '/usr/local/lib/android/sdk'), 'build-tools')
aapt = next((os.path.join(tools, v, 'aapt') for v in sorted(os.listdir(tools), reverse=True)
             if os.path.exists(os.path.join(tools, v, 'aapt'))), None)
which = {}
for line in open(os.path.join(notes, 'apks.txt')):
    parts = line.split()
    if len(parts) == 2:
        which[parts[0]] = parts[1]


def plain(md):
    md = re.sub(r'(?s)<!--.*?-->', '', md)
    md = re.sub(r'^\s*(Testing|Beta) release:[^\n]*\n', '', md)     # the line a testing or beta release may start with
    md = re.sub(r'^#+\s*', '', md, flags=re.M)                       # headings
    md = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', md)                 # links: just the words
    md = re.sub(r'[*_`]', '', md)
    md = re.sub(r'^\s*[-+]\s+', '• ', md, flags=re.M)
    md = re.sub(r'\n{3,}', '\n\n', md).strip()
    if len(md) > 500:
        cut = md[:480]
        md = cut[:cut.rfind('\n') if cut.rfind('\n') > 200 else cut.rfind(' ')].rstrip() + '\n…'
    return md


done = 0
for f in os.listdir(apks):
    if not f.endswith('.apk') or f not in which:
        continue
    note = os.path.join(notes, which[f])
    if not aapt or not os.path.exists(note):
        continue
    out = subprocess.run([aapt, 'dump', 'badging', os.path.join(apks, f)], capture_output=True, text=True).stdout
    m = re.search(r"package: name='([^']+)' versionCode='(\d+)'", out)
    text = plain(open(note).read())
    if not m or not text:
        continue
    d = os.path.join(meta, m.group(1), 'en-US', 'changelogs')
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, m.group(2) + '.txt'), 'w') as o:
        o.write(text + '\n')
    done += 1
print(f'{done} changelogs')
