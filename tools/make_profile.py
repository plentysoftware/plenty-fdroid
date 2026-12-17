#!/usr/bin/env python3
"""Writes the Plenty Software GitHub profile page (the plentysoftware/.github repo's profile/README.md) from apps.py:
every app in the website's groups, with its icon and first pictures from plentysoftware.org/apps, and the own brands
(Restock, Little Joey, Refuel) beside them:

    python3 tools/make_profile.py ~/path/to/.github
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from apps import APPS, CONNECT, SITE, REPO_FP as FINGERPRINT, grouped  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GH = 'https://github.com/plentysoftware'


def shots(slug, n=2):
    p = os.path.join(ROOT, 'site', slug, 'shots', 'shots.json')
    if not os.path.exists(p):
        return []
    with open(p) as f:
        return [s for s in json.load(f) if '-dark' not in s.get('src', '') and 'dark' not in s.get('alt', '')][:n]


def card(slug, name, tag, link, repo):
    icon = f'<img src="{SITE}/brand/icons/{slug}.svg" width="56" height="56" alt="">'
    # a picture whose label says nothing (Calculator's was ".") is labelled with the app's name
    pics = ''.join(f'<img src="{SITE}/{slug}/{s["src"]}" width="96" alt="{s["alt"] if len(s["alt"].split(": ", 1)[-1].strip(" .")) > 1 else name}"> '
                   for s in shots(slug))
    return (f'<td width="33%" valign="top" align="center"><a href="{link}">{icon}<br><b>{name}</b></a><br>'
            f'<sub>{tag}</sub><br>{pics}<br><sub><a href="{link}">Website</a> · <a href="{GH}/{repo}">Code</a></sub></td>')


def main(out_dir):
    by = {a['slug']: a for a in APPS}
    tables = []
    for title, line, slugs in grouped():
        cells = [card(x, by[x]['name'], by[x]['tagline'], f'{SITE}/{x}/', by[x]['repo']) for x in slugs if x in by]
        if title == 'Everything else':
            cells.append(card('connect', 'Plenty Connect', CONNECT['tagline'] + ' Optional.', f'{SITE}/connect/', 'plenty-connect'))
        rows = ['<tr>' + ''.join(cells[i:i + 3]) + '</tr>' for i in range(0, len(cells), 3)]
        tables.append(f'### {title}\n\n{line}\n\n<table>\n' + '\n'.join(rows) + '\n</table>')
    add = f'https://apps.plentysoftware.org/repo?fingerprint={FINGERPRINT}'
    text = f'''<p align="center"><a href="https://plentysoftware.org/"><img src="{SITE}/brand/plenty-apps-icon.svg" width="96" height="96" alt="Plenty Software"></a></p>
<h1 align="center">Plenty Software</h1>
<p align="center"><b>Apps that stay yours.</b><br>Free, open-source apps for everyday life. No ads, no tracking, no accounts.<br>
Your data stays on your phone, or on your household's own server.</p>
<p align="center"><a href="https://plentysoftware.org/">plentysoftware.org</a> · <a href="{SITE}/">Plenty Apps</a> · <a href="https://plentysoftware.org/restock/">Restock</a> · <a href="https://plentysoftware.org/little-joey/">Little Joey</a> · <a href="https://plentysoftware.org/refuel/">Refuel</a> · <a href="https://plentysoftware.org/download/">Download</a> · <a href="{SITE}/help/">Help</a> · <a href="{SITE}/credits/">Credits</a></p>

## Plenty Apps

{len(APPS)} everyday Android apps that look and work alike, and can share one household server. Every app is in beta
(versions 0.x): back up anything important.

{(chr(10) * 2).join(tables)}

**Install:** add the Plenty Apps repo to [F-Droid]({SITE}/#install) (one repo, every app), follow them in
[Obtainium]({SITE}/#install), or download the APKs from each app's releases. Every route gives you the same signed app.

<details><summary>F-Droid repo address</summary>

```
{add}
```
</details>

## Our own brands

Apps made for one job, each with its own F-Droid repo (see [Download](https://plentysoftware.org/download/)).

<table>
<tr><td width="96" valign="top"><a href="https://plentysoftware.org/restock/"><img src="https://plentysoftware.org/brand/restock.svg" width="80" height="80" alt=""></a></td>
<td valign="top"><b><a href="https://plentysoftware.org/restock/">Restock</a></b>: a free grocery price tracker for Coles, Woolworths and Aldi, with
shopping lists your household shares. Android, iPhone and iPad.<br>
<sub><a href="{GH}/Restock">Restock</a> · <a href="{GH}/restock-server">Restock server</a> · <a href="{GH}/restock-prices">Shared prices</a></sub></td></tr>
<tr><td width="96" valign="top"><a href="https://plentysoftware.org/little-joey/"><img src="https://plentysoftware.org/brand/little-joey.svg" width="80" height="80" alt=""></a></td>
<td valign="top"><b><a href="https://plentysoftware.org/little-joey/">Little Joey</a></b> (beta): a baby tracker that stays with your family. Feeds,
sleeps and nappies in a tap, made for 3am, shared live between parents. Android.<br>
<sub><a href="https://plentysoftware.org/little-joey/">Website</a> · <a href="{GH}/little-joey">Code</a></sub></td></tr>
<tr><td width="96" valign="top"><a href="https://plentysoftware.org/refuel/"><img src="https://plentysoftware.org/brand/refuel.svg" width="80" height="80" alt=""></a></td>
<td valign="top"><b><a href="https://plentysoftware.org/refuel/">Plenty Refuel</a></b> (beta, Australia only): the cheapest fuel and the nearest
chargers, straight from each state's own price scheme. Your location never leaves your phone. Android.<br>
<sub><a href="https://plentysoftware.org/refuel/">Website</a> · <a href="{GH}/plenty-refuel">Code</a></sub></td></tr>
</table>

## Help

Questions about the apps (backing up, moving to a new phone, sharing with family, Plenty Connect) are answered on
[the help page]({SITE}/help/) and in each app's README. Running Plenty Connect? The
[Plenty Connect guide](https://github.com/plentysoftware/plenty-connect/blob/main/docs/guide.md) covers it step by step.
Restock has its [questions](https://github.com/plentysoftware/Restock#questions) and its
[server guide](https://github.com/plentysoftware/restock-server#readme). Or email
[support@plentysoftware.org](mailto:support@plentysoftware.org).

## Get involved

Found a bug or have an idea? Open an issue on the app's repo: the form asks for just what's needed.
Security problems go privately through the repo's **Security** tab. The apps build on the work of many open-source
projects: see the [credits]({SITE}/credits/) and [About](https://plentysoftware.org/about/).
'''
    path = os.path.join(out_dir, 'profile', 'README.md')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w') as f:
        f.write(text)
    print('wrote', path)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(ROOT), '.github'))
