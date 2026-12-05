#!/usr/bin/env python3
"""Puts one app's showcase pictures (from the Showcase workflow, plenty-apps tools/showcase.py) where they're used:
metadata/<app id>/en-US/phoneScreenshots/ for F-Droid (full size), and site/<slug>/shots/ for the website and the
READMEs (smaller WebP, with shots.json saying what each shows).

    python3 tools/place_shots.py <slug> <folder with shots.json and shots/>
"""
import json
import os
import shutil
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(__file__))
from apps import APPS  # noqa: E402

# pictures that came out badly in the last run, by mode and number (1 = the first of that mode), left out until the
# showcase is fixed for that app (plenty-apps docs/next-round.md): Calendar's later swipes land on empty January days,
# Messages isn't the texting app in the run so its list is empty, Talk's dark picture has the default-app tip over it,
# To Do's Today is empty, and Weather's forecast can't load there
DROP = {'calendar': {'light': [3, 4, 5]}, 'messages': {'light': [1], 'dark': [1]}, 'talk': {'dark': [1]},
        'to-do': {'light': [1]},
        # the forecast doesn't load on GitHub's servers (the weather services turn them away): only the radar is kept,
        # by hand, until the showcase can reach them
        'weather': {'light': [1, 2, 3, 4, 5], 'dark': [1]}}
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
slug, src = sys.argv[1], sys.argv[2]
app = next((a for a in APPS if a['slug'] == slug), None)
info_path = os.path.join(src, 'shots.json')
if app is None or not os.path.exists(info_path):
    print(f'{slug}: no pictures')
    sys.exit(0)
info = json.load(open(info_path))
shots = [s for s in info['shots'] if os.path.exists(os.path.join(src, 'shots', s['file']))]
# the light screens (up to five), then the main screen in dark
def kept(mode):
    return [x for n, x in enumerate((x for x in shots if x['mode'] == mode), 1) if n not in DROP.get(slug, {}).get(mode, [])]


light = kept('light')[:5]
dark = kept('dark')[:1]
pick = light + dark
if len(pick) < 2:
    print(f'{slug}: only {len(pick)} pictures, left as it was')
    sys.exit(0)
meta = os.path.join(ROOT, 'metadata', app['id'], 'en-US', 'phoneScreenshots')
site = os.path.join(ROOT, 'site', slug, 'shots')
for d in (meta, site):
    shutil.rmtree(d, ignore_errors=True)
    os.makedirs(d)
listed = []
for i, s in enumerate(pick, 1):
    img = Image.open(os.path.join(src, 'shots', s['file'])).convert('RGB')
    img.save(os.path.join(meta, f'{i}.png'), optimize=True)
    small = img.resize((540, round(img.height * 540 / img.width)), Image.LANCZOS)
    small.save(os.path.join(site, f'{i}.webp'), 'WEBP', quality=82, method=6)
    what = 'main screen' if s['what'] == 'main screen' else s['what']
    listed.append({'src': f'shots/{i}.webp', 'alt': f"{app['name']}: {what}{', dark' if s['mode'] == 'dark' else ''}",
                   'w': small.width, 'h': small.height})
json.dump(listed, open(os.path.join(site, 'shots.json'), 'w'), indent=1)
print(f'{slug}: {len(listed)} pictures')
