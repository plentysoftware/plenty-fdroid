#!/usr/bin/env python3
"""Makes the 1280x640 social preview picture for each repo (brand/cards/<repo>.png): what GitHub, chat apps and
social sites show when someone shares a repo link. Uses each app's colour, icon, tagline and Showcase pictures.
GitHub only takes these by hand: repo, Settings, General, Social preview, Edit, Upload an image.

    python3 tools/make_cards.py        (needs playwright with chromium)
"""
import base64
import json
import os
import sys

from playwright.sync_api import sync_playwright

sys.path.insert(0, os.path.dirname(__file__))
from apps import APPS, CONNECT  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'brand', 'cards')


def data(path, kind):
    with open(os.path.join(ROOT, path), 'rb') as f:
        return f'data:{kind};base64,' + base64.b64encode(f.read()).decode()


def light_shots(slug, n=2):
    p = os.path.join(ROOT, 'site', slug, 'shots', 'shots.json')
    if not os.path.exists(p):
        return []
    return [s['src'] for s in json.load(open(p)) if not s['alt'].endswith(', dark')][:n]


def card(slug, name, tagline, colour, where, icon=None):
    icon = icon or data(f'brand/icons/{slug}.svg', 'image/svg+xml')
    shots = light_shots(slug)
    phones = ''.join(f'<div class="phone p{i}"><img src="{data(f"site/{slug}/{s}", "image/webp")}"></div>'
                     for i, s in enumerate(shots))
    wide = '' if shots else ' wide'
    return f'''<!doctype html><html><head><style>
@font-face {{ font-family: Inter; src: local('Inter'); }}
* {{ margin: 0; box-sizing: border-box; }}
body {{ width: 1280px; height: 640px; overflow: hidden; font-family: Inter, sans-serif; color: #fff;
  background: radial-gradient(circle at 15% 10%, color-mix(in srgb, {colour} 70%, #fff) 0%, {colour} 45%,
  color-mix(in srgb, {colour} 70%, #000) 100%); position: relative; }}
.text {{ position: absolute; left: 80px; top: 0; bottom: 0; width: 620px; display: flex; flex-direction: column;
  justify-content: center; }}
.wide .text {{ width: 1100px; }}
.icon {{ width: 132px; height: 132px; border-radius: 30px; box-shadow: 0 18px 40px rgba(0,0,0,.3); margin-bottom: 34px; }}
h1 {{ font-size: 72px; font-weight: 800; letter-spacing: -2px; line-height: 1.02; }}
.tag {{ font-size: 32px; font-weight: 500; opacity: .92; margin-top: 16px; line-height: 1.25; }}
.pills {{ display: flex; gap: 10px; margin-top: 34px; flex-wrap: wrap; }}
.pills span {{ font-size: 19px; font-weight: 600; padding: 8px 16px; border-radius: 999px;
  background: rgba(255,255,255,.16); border: 1px solid rgba(255,255,255,.28); }}
.where {{ position: absolute; left: 80px; bottom: 38px; font-size: 20px; font-weight: 600; opacity: .75; }}
.phone {{ position: absolute; width: 270px; aspect-ratio: 540/1200; border-radius: 34px; padding: 9px;
  background: #0d0f14; box-shadow: 0 30px 70px rgba(0,0,0,.45); }}
.phone img {{ width: 100%; height: 100%; border-radius: 26px; display: block; object-fit: cover; }}
.p0 {{ left: 760px; top: 70px; transform: rotate(-6deg); z-index: 2; }}
.p1 {{ left: 960px; top: 40px; transform: rotate(5deg); }}
</style></head><body class="{wide.strip()}"><div class="text"><img class="icon" src="{icon}">
<h1>{name}</h1><div class="tag">{tagline}</div>
<div class="pills"><span>Free</span><span>Open source</span><span>No ads</span><span>No tracking</span></div></div>
<div class="where">{where}</div>{phones}</body></html>'''


def main():
    os.makedirs(OUT, exist_ok=True)
    jobs = []
    for a in APPS:
        if a['slug'] in ('phone', 'messages', 'contacts'):  # they live in plenty-talk
            continue
        jobs.append((a['repo'], card(a['slug'], a['name'], a['tagline'], a['colour'], f'apps.plentysoftware.org/{a["slug"]}')))
    jobs.append(('plenty-connect', card('connect', 'Plenty Connect', 'Your household\'s own server for the Plenty apps.',
                                        CONNECT['colour'], 'apps.plentysoftware.org/connect')))
    logo = data('brand/plenty-apps-icon.svg', 'image/svg+xml')
    jobs.append(('plenty-fdroid', card('none', 'Plenty Apps', 'Every Plenty app in one F-Droid repo.', '#0F6E4F',
                                       'apps.plentysoftware.org', logo)))
    jobs.append(('plenty-apps', card('none', 'Plenty Apps', 'The shared code behind every Plenty app.', '#0F6E4F',
                                     'github.com/plentysoftware', logo)))
    jobs.append(('plentysoftware.org', card('none', 'Plenty Software', 'Apps that stay yours.', '#13233F',
                                            'plentysoftware.org', logo)))
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={'width': 1280, 'height': 640})
        for repo, page in jobs:
            pg.set_content(page)
            pg.wait_for_timeout(300)
            pg.screenshot(path=os.path.join(OUT, f'{repo}.png'))
            print('made', repo)
        b.close()


if __name__ == '__main__':
    main()
