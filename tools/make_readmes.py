#!/usr/bin/env python3
"""Writes the README (and docs/icon.svg) of every Plenty repo from apps.py, so they all match the website.

    python3 tools/make_readmes.py /path/with/the/repos/side/by/side
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from apps import APPS, CONNECT, REPO_URL, REPO_FP, REPO_FP_COLONS, APP_FP, SITE, GH  # noqa: E402

BASE = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BRAND = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'brand')
ADD = f'{REPO_URL}?fingerprint={REPO_FP}'
ICON_URL = f'{SITE}/brand/icons'


def family_table(skip=None):
    rows = []
    for a in APPS:
        if a['slug'] == skip:
            continue
        rows.append(f'| <img src="{ICON_URL}/{a.get("icon_file", a["slug"])}.svg" width="40" alt=""> | '
                    f'[**{a["name"]}**]({SITE}/{a["slug"]}/) | {a["tagline"]} |')
    if skip != 'connect':
        rows.append(f'| <img src="{ICON_URL}/connect.svg" width="40" alt=""> | [**Plenty Connect**]({SITE}/connect/) | '
                    'The household server they can all sync with (optional). |')
    return '| | App | |\n|---|---|---|\n' + '\n'.join(rows)


def badges(repo):
    return (f'<a href="{GH}/{repo}/releases"><img alt="Latest version" src="https://img.shields.io/github/v/release/'
            f'd-plenty/{repo}?include_prereleases&label=version&color=0B6E4F"></a> '
            f'<img alt="Licence GPL-3.0" src="https://img.shields.io/badge/licence-GPL--3.0-0F1F3A"> '
            f'<img alt="Android 8 and newer" src="https://img.shields.io/badge/Android-8%2B-0F1F3A">')


def header(a, icon_path='docs/icon.svg'):
    return f'''<p align="center"><img src="{icon_path}" width="112" height="112" alt="{a["name"]} icon"></p>
<h1 align="center">{a["name"]}</h1>
<p align="center"><b>{a["tagline"]}</b></p>
<p align="center">Free · Open source · No ads · No account · No tracking</p>
<p align="center">{badges(a["repo"])}</p>

---
'''


def install(a):
    obt = f'https://apps.obtainium.imranr.dev/redirect?r=obtainium://add/{GH}/{a["repo"]}'
    return f'''## Install

| | |
|---|---|
| **F-Droid** (recommended) | Add the Plenty Apps repo: on your phone, open [{SITE}/{a["slug"]}/]({SITE}/{a["slug"]}/) and tap **Add the Plenty Apps repo**, or in F-Droid go to Settings → Repositories → + and paste the link below. Then search for {a["name"]}. |
| **Obtainium** | [Add {a["name"]} to Obtainium]({obt}), or add `{GH}/{a["repo"]}`. |
| **APK** | Download it from [Releases]({GH}/{a["repo"]}/releases/latest). |

```
{ADD}
```

Every Plenty app is signed with the same key, so all three give you exactly the same app. To check you have the
real thing (SHA-256):

- App signing certificate: `{APP_FP}`
- F-Droid repo key: `{REPO_FP_COLONS}`
'''


def features(a):
    out = '## What it does\n\n' + '\n'.join(f'- **{t}**: {d}' for t, d in a['features'])
    if a['slug'] != 'connect':
        out += ('\n- **Plenty Connect**: sync and back up with your household\'s own server, joined by scanning its QR '
                'code, over an encrypted link.'
                '\n- **Move your data**: back up to a folder you pick, or send it to another phone by QR code over Wi-Fi.'
                '\n- **Make it yours** and **Accessibility**: your colours, light, dark or true black, text size, '
                'contrast and more, the same in every Plenty app.')
    return out + '\n'


def status(a, version):
    return (f'> **Testing.** {a["name"]} is at version {version}. It works, but expect rough edges, and back up anything '
            'important. Releases marked "(testing)" may not have been tried on a phone yet.\n')


def credits_block(a):
    if not a.get('credits'):
        return ''
    parts = [f'[{n}]({u})' for n, u in a['credits']]
    names = parts[0] if len(parts) == 1 else ', '.join(parts[:-1]) + ' and ' + parts[-1]
    if a['credits'][0][1].startswith('https://github.com/FossifyOrg'):
        return (f'## Credits\n\nBuilt on {names} (GPL-3.0). Thank you to the Fossify team and everyone who worked on '
                'Simple Mobile Tools before them.\n')
    return f'## Credits\n\nBuilt on {names}. Thank you to everyone who made them.\n'


def default_app(a):
    if not a.get('default_app'):
        return ''
    return (f'### Making it your default app\n\nOn Android 15 and newer, apps that didn\'t come from a big app store '
            f'need one extra step: Settings → Apps → {a["name"]} → ⋮ (top right) → **Allow restricted settings**. '
            'Then choose it under Settings → Apps → Default apps.\n')


def footer(skip):
    return f'''## Part of Plenty Apps

<img src="{SITE}/brand/plenty-apps-icon.svg" width="56" align="left" alt="Plenty Apps logo">

**[Plenty Apps]({SITE}/)** is a family of free, open-source, local-first Android apps. Private by design, open for
anyone to check, and built to keep working for years without anyone's cloud.
<br clear="left">

{family_table(skip)}

All built on [plenty-apps]({GH}/plenty-apps), the shared code that gives them one look, the same settings and
Plenty Connect sync.
'''


def write(repo, text, icon_slug):
    d = os.path.join(BASE, repo)
    if not os.path.isdir(d):
        print('skip', repo)
        return
    os.makedirs(os.path.join(d, 'docs'), exist_ok=True)
    if icon_slug:
        with open(os.path.join(BRAND, 'icons', icon_slug + '.svg')) as f:
            svg = f.read()
        with open(os.path.join(d, 'docs', 'icon.svg'), 'w') as f:
            f.write(svg)
    with open(os.path.join(d, 'README.md'), 'w') as f:
        f.write(text.strip() + '\n')
    print('wrote', repo)


VERSIONS = {'talk': '0.2.0', 'phone': '0.2.0', 'messages': '0.2.0', 'contacts': '0.2.0', 'calendar': '0.2.0',
            'notes': '0.2.0', 'to-do': '0.2.0', 'maps': '0.2.1', 'connect': '0.2.1'}

BUILD = {
    'plenty-talk': '''## Build

One codebase makes four apps: Plenty Talk, [Plenty Phone](https://github.com/d-plenty/plenty-phone),
[Plenty Messages](https://github.com/d-plenty/plenty-messages) and [Plenty Contacts](https://github.com/d-plenty/plenty-contacts)
(the `talk`, `phone`, `messages` and `contacts` flavours). Raising a version in `gradle.properties` on `main` makes that
app's release.

```
git clone --recurse-submodules https://github.com/d-plenty/plenty-talk
cd plenty-talk
./gradlew :app:assembleFossTalkDebug
```
''',
    'plenty-calendar': '''## Build

```
git clone --recurse-submodules https://github.com/d-plenty/plenty-calendar
cd plenty-calendar
./gradlew :app:assembleFossDebug
```
''',
    'plenty-notes': '''## Build

```
git clone --recurse-submodules https://github.com/d-plenty/plenty-notes
cd plenty-notes
./gradlew :app:assembleFossDebug
```
''',
    'plenty-to-do': '''## Build

```
git clone --recurse-submodules https://github.com/d-plenty/plenty-to-do
cd plenty-to-do
./gradlew :app:assembleFossDebug
```
''',
}


def app_readme(a):
    v = VERSIONS[a['slug']]
    shared = ''
    if a.get('source'):
        shared = (f'{a["name"]} is built from the same code as [Plenty Talk]({GH}/plenty-talk) (its '
                  f'`{a["slug"]}` flavour), so the two always match. This repo holds the {a["name"]} releases: report '
                  f'problems and ideas for it [here]({GH}/{a["repo"]}/issues).\n')
    note = f'\n> {a["extra_note"]}\n' if a.get('extra_note') else ''
    return '\n'.join(x for x in [
        header(a), a['intro'] + '\n', shared, status(a, v), features(a), note, default_app(a), install(a),
        BUILD.get(a['repo'], ''), credits_block(a),
        f'## Privacy\n\nNo ads, no account, no analytics, no tracking. Your data stays on your phone, and on your own '
        f'Plenty Connect server if you join one.\n',
        footer(a['slug']),
        '## Licence\n\nGPL-3.0. See [LICENSE](LICENSE).\n'] if x)


def main():
    for a in APPS:
        if a['slug'] == 'maps':
            continue    # Plenty Maps keeps its own longer README; make_maps() only refreshes its header and install
        write(a['repo'], app_readme(a), a['slug'])
    c = CONNECT
    write('plenty-connect', '\n'.join([
        header(c), c['intro'] + '\n', status(c, VERSIONS['connect']).replace('Releases marked', 'Images tagged')
        .replace('on a phone', 'on a server'), features(c),
        '''## Run it

Plenty Connect runs in Docker. Add this to Dockge, Portainer or a `compose.yaml` and start it:

```yaml
services:
  plenty-connect:
    image: ghcr.io/d-plenty/plenty-connect:latest
    restart: unless-stopped
    ports:
      - "8787:8787"
    environment:
      TZ: Australia/Brisbane
    volumes:
      - ./data:/data
```

Open `http://<your server>:8787`, set up your household and passphrase, then scan the QR code from any Plenty app
(Settings → Plenty Connect).

Keep `data/keys.json` safe: without it the data can't be read. To keep the key off the data disk, put it in a file and
set `PLENTY_DATA_KEY_FILE`. To update, pull the newest image and restart (in Dockge: **Update**).

Every app works fully without a server; Plenty Connect is optional.
''',
        '''## Develop

Node 22.13 or newer, no npm packages. `npm test` runs the tests; [docs/protocol.md](docs/protocol.md) is what the apps
and the server agree on, including the encrypted link. Raising the version in `package.json` on `main` makes a release
and a new image.

## Credits

Parts of the sync, address and file handling come from [Restock server](https://github.com/d-plenty/restock-server).
''',
        footer('connect'), '## Licence\n\nGPL-3.0. See [LICENSE](LICENSE).\n']), 'connect')
    write('plenty-apps', f'''<p align="center"><img src="docs/icon.svg" width="112" height="112" alt="Plenty Apps logo"></p>
<h1 align="center">plenty-apps</h1>
<p align="center"><b>The shared code every Plenty app is built on.</b></p>
<p align="center"><img alt="Licence GPL-3.0" src="https://img.shields.io/badge/licence-GPL--3.0-0F1F3A"> <img alt="Android 8 and newer" src="https://img.shields.io/badge/Android-8%2B-0F1F3A"></p>

---

This library gives every [Plenty app]({SITE}/) one look, the same settings and the same sync. If you just want the
apps, see **[{SITE.split("//")[1]}]({SITE}/)**.

## What's in it

- **The Plenty look**: the top bar and bottom bar, pinned items, and Make it yours (top bar, accent and app icon
  colours with a colour wheel; light, dark or true black).
- **Settings the same in every app**: Restock-style pages, Accounts and sync, Backups and About.
- **Accessibility done properly**: text size, bold text, high contrast, reduced motion, bigger touch targets, no swiping,
  longer messages and labels for screen readers.
- **Plenty Connect**: joining by QR code, signed requests, and the encrypted link (P-256 key agreement, HKDF-SHA256,
  AES-256-GCM) to the household server. See plenty-connect's `docs/protocol.md`.
- **Move your data**: export and import for every app, to a folder, a share button, or another phone by QR code over
  encrypted local Wi-Fi.
- **Default app guide**: walks people through Android's restricted settings when it won't make an app the phone or
  texting app.

## How the apps use it

Each app has this repo as a Git submodule in `plenty-apps/`, and its `settings.gradle.kts` swaps it in:

```kotlin
includeBuild("plenty-apps") {{
    dependencySubstitution {{
        substitute(module("org.fossify:commons")).using(project(":commons"))
    }}
}}
```

## Credits

Built on [Fossify Commons](https://github.com/FossifyOrg/Commons) (GPL-3.0), the shared library of the Fossify apps.
Fossify's code keeps its own package names (`org.fossify.commons`) and credits; the Plenty parts are in `family.plenty`.
Thank you to the Fossify team and everyone who worked on Simple Mobile Tools before them.

{footer(None)}
## Licence

GPL-3.0. See [LICENSE](LICENSE).
''', None)
    import shutil
    if os.path.isdir(os.path.join(BASE, 'plenty-apps')):
        shutil.copy(os.path.join(BRAND, 'plenty-apps-icon.svg'), os.path.join(BASE, 'plenty-apps', 'docs', 'icon.svg'))


if __name__ == '__main__':
    main()
