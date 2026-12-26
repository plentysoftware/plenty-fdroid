#!/usr/bin/env python3
"""Writes the README (and docs/icon.svg) of every Plenty repo from apps.py, so they all match the website.

    python3 tools/make_readmes.py /path/with/the/repos/side/by/side
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from help import COMMON, FAQ, FAQ_AS_LIST, CONNECT_FAQ, CONNECT_GUIDE  # noqa: E402
from apps import APPS, CONNECT, FAMILY, FAMILY_CONNECT, FAMILY_SYNC, FAMILY_DATA, FAMILY_LOOK, FAMILY_PRIVACY, FAMILY_FEEDBACK, FAMILY_TINKER, SHARED_BUILT_WITH, obtainium, REPO_URL, REPO_FP, REPO_FP_COLONS, APP_FP, SITE, GH  # noqa: E402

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


OBTAINIUM_BADGE = 'https://raw.githubusercontent.com/ImranR98/Obtainium/main/assets/graphics/badge_obtainium.png'


def shields(a):
    repo = a['repo']
    return (f'<a href="{GH}/{repo}/releases"><img alt="Beta version" src="https://img.shields.io/github/v/release/'
            f'plentysoftware/{repo}?include_prereleases&label=beta&color=ffcd00"></a>\n'
            '  <img alt="Android 8.0 or newer" src="https://img.shields.io/badge/Android-8.0%2B-0B6E4F">\n'
            '  <img alt="Licence: GPL-3.0" src="https://img.shields.io/badge/licence-GPL--3.0-0F1F3A">\n'
            '  <img alt="No account, no ads, no tracking" src="https://img.shields.io/badge/no%20account%20·%20no%20ads%20·%20no%20tracking-grey">')


def buttons(a):
    if a['slug'] == 'connect':
        return ''
    return f'''<p align="center">
  <a href="{GH}/{a["repo"]}/releases"><img alt="Download the APK from GitHub" src="docs/badge-download-apk.svg" height="54"></a>
  <a href="{SITE}/{a["slug"]}/#install"><img alt="Get it on F-Droid from the Plenty Apps repo" src="docs/badge-fdroid.svg" height="54"></a>
  <a href="{obtainium(a)}"><img alt="Get it on Obtainium" src="{OBTAINIUM_BADGE}" height="62"></a>
</p>
'''


def nav(a):
    links = [('Get it', '#install'), ('What it does', '#what-it-does')]
    if a['slug'] == 'connect':
        links = [('Run it', '#run-it'), ('What it does', '#what-it-does'), ('Develop', '#develop')]
    if a.get('default_app'):
        links.append(('Default app', '#making-it-your-default-app'))
    if a['slug'] in ('talk', 'phone', 'messages', 'contacts', 'calendar', 'notes', 'to-do', 'maps', 'clock', 'calculator', 'voice-recorder', 'wallet', 'music', 'mail'):
        if a['slug'] not in ('phone', 'messages', 'contacts', 'maps'):
            links.append(('Build it', '#build'))
    links.append(('Help', '#help') if a['slug'] != 'connect' else ('Guide', 'docs/guide.md'))
    links += [('Privacy', '#privacy'), ('Security', 'SECURITY.md'), ('Website', f'{SITE}/{a["slug"]}/'),
              ('All Plenty apps', '#part-of-plenty-apps')]
    return '<p align="center">\n  ' + ' ·\n  '.join(f'<a href="{u}">{t}</a>' for t, u in links) + '\n</p>\n'


def header(a, icon_path='docs/icon.svg'):
    return f'''<p align="center">
  <img src="{icon_path}" width="112" alt="{a["name"]} icon">
</p>

<h1 align="center">{a["name"]}</h1>

<p align="center">
  <strong>{a["tagline"]}</strong><br>
  Free and open source, for Android. Private by design: no account, no ads, no tracking.
</p>

<p align="center">
  {shields(a)}
</p>

{buttons(a)}
{nav(a)}
'''


def install(a):
    obt = obtainium(a)
    return f'''## Install

| | |
|---|---|
| **F-Droid** (recommended) | Add the Plenty Apps repo: on your phone, open [{SITE}/{a["slug"]}/]({SITE}/{a["slug"]}/) and tap **Add the Plenty Apps repo**, or in F-Droid go to Settings → Repositories → + and paste the link below. Then search for {a["name"]}. |
| **Obtainium** | [Add {a["name"]} to Obtainium]({obt}), or add `{GH}/{a["repo"]}`. |
| **APK** | Download it from [Releases]({GH}/{a["repo"]}/releases). |

```
{ADD}
```

Every Plenty app is signed with the same key, so all three give you exactly the same app. To check you have the
real thing (SHA-256):

- App signing certificate: `{APP_FP}`
- F-Droid repo key: `{REPO_FP_COLONS}`
'''


# What every Plenty app shares, in the words every README uses (apps.py's FAMILY_* lines say where each goes)
FAMILY_TEXT = {
    FAMILY_CONNECT: ('**Plenty Connect**: sync and back up with your household\'s own server, over an encrypted link. '
                     'Scan its QR code once and every Plenty app on the phone can join; an app installed later says '
                     'Welcome back and joins with a tap. Syncs every 15 minutes (or as often as you pick) and a few '
                     'seconds after you change something.'),
    FAMILY_SYNC: ('**Sync with your other phone**: no server needed. Pair two phones once with a QR code and they stay '
                  'in step over your Wi-Fi, encrypted, or through a folder you pick (**Settings › Plenty Connect › '
                  'Other ways to sync**).'),
    FAMILY_DATA: ('**Your data**: choose what to export or import, with a tick box for each part (your settings too), '
                  'or move everything to a new phone by QR code over Wi-Fi.'),
    FAMILY_LOOK: ('**Make it yours** and **Accessibility**: its own colours or the Plenty Apps family colours, any '
                  'colour from a wheel, corners, spacing, date format, light, dark or true black, text size, contrast '
                  'and more.'),
    FAMILY_PRIVACY: '**Privacy and security**: App lock (fingerprint, PIN or pattern) and Hide from screenshots.',
    FAMILY_FEEDBACK: ('**Send feedback**: email Plenty Software (no account needed) or report it on GitHub; the app and '
                      'phone details go in only if you tick them.'),
    FAMILY_TINKER: ('**For tinkerers**: export just your settings as a readable JSON file (**Settings › Your data › '
                    'Choose what to export**), bring them into another phone, and see exactly what the app stores '
                    '(**Your data › What\'s stored**).'),
}
FAMILY_DEFAULT = [FAMILY_CONNECT, FAMILY_SYNC, FAMILY_DATA, FAMILY_LOOK, FAMILY_PRIVACY, FAMILY_FEEDBACK, FAMILY_TINKER]


def feature_md(f):
    if f in FAMILY_TEXT:
        return FAMILY_TEXT[f]
    if isinstance(f, tuple):
        return f'**{f[0]}**: {f[1]}'
    return f    # written with its own bold words


def features(a):
    fs = list(a['features'])
    if a['slug'] != 'connect' and not a.get('standalone'):
        if not any(f in FAMILY for f in fs):
            # an app that doesn't say where the family's lines go: all of them, after its own
            fs += FAMILY_DEFAULT
        elif FAMILY_FEEDBACK not in fs and not any(isinstance(f, tuple) and f[0].startswith('Send feedback') for f in fs) \
                and not any(isinstance(f, str) and 'Send feedback' in f for f in fs):
            # every app has Send feedback (email or GitHub) from 0.20.0
            at = fs.index(FAMILY_TINKER) if FAMILY_TINKER in fs else len(fs)
            fs.insert(at, FAMILY_FEEDBACK)
    return '## What it does\n\n' + '\n'.join('- ' + feature_md(f) for f in fs) + '\n'


def status(a, version):
    if a['slug'] == 'connect':
        return ('> **Beta.** Plenty Connect is in beta (versions 0.x; the badge above shows the newest). It\'s well '
                'tested and in daily use, but back up anything important. Update the server and the Plenty apps '
                'together.\n')
    return (f'> **Beta.** {a["name"]} is in beta (versions 0.x; the badge above shows the newest). It hasn\'t been fully '
            'tested yet and isn\'t recommended for daily use. Expect rough edges, and back up anything important. '
            'Releases are marked "(beta)".' + (' ' + a['status_note'] if a.get('status_note') else '') + '\n')


def credits_block(a):
    out = '## Credits\n\n'
    if a.get('credits'):
        parts = [f'[{n}]({u})' for n, u in a['credits']]
        names = parts[0] if len(parts) == 1 else ', '.join(parts[:-1]) + ' and ' + parts[-1]
        if a.get('lang') == 'rust':
            # a Rust app carries none of the code it started from: it thanks them instead of saying it's built on them
            out += f'With thanks to {names}, and everyone who worked on them.\n\n'
        elif a['credits'][0][1].startswith('https://github.com/FossifyOrg'):
            out += (f'Built on {names} (GPL-3.0). Thank you to the Fossify team and everyone who worked on Simple Mobile '
                    'Tools before them.\n\n')
        else:
            out += f'Built on {names}. Thank you to everyone who made them.\n\n'
    if a.get('credits_note'):
        out += a['credits_note'] + '\n\n'
    elif a.get('built_with'):
        out += '| Also uses | Licence |\n|---|---|\n' + ''.join(f'| [{x[0]}]({x[1]}){x[3] if len(x) > 3 else ""} | {x[2]} |\n'
                                                            for x in a['built_with']) + '\n'
    if a.get('lang') == 'rust':
        out += f'Every library it uses, with its licence: [the credits page]({SITE}/credits/).\n'
    else:
        out += (f'And the libraries in every Plenty app not yet rebuilt in Rust (Android Jetpack, Material Components, '
                f'Glide, ZXing and more): [every one, with its licence]({SITE}/credits/).\n')
    return out


def gallery(a):
    """The app's pictures from the website (the Showcase workflow), in a row."""
    import json
    p = os.path.join(os.path.dirname(BRAND), 'site', a['slug'], 'shots', 'shots.json')
    if not os.path.exists(p):
        return ''
    shots = json.load(open(p))[:4]
    return ('<p align="center">\n' + '\n'.join(f'  <img src="{SITE}/{a["slug"]}/{x["src"]}" width="200" alt="{x["alt"]}">' for x in shots) +
            '\n</p>\n')


def default_app(a):
    if not a.get('default_app'):
        return ''
    return (f'### Making it your default app\n\nOn Android 15 and newer, apps that didn\'t come from a big app store '
            f'need one extra step: Settings → Apps → {a["name"]} → ⋮ (top right) → **Allow restricted settings**. '
            'Then choose it under Settings → Apps → Default apps.\n')


def footer(skip):
    icons = ' '.join(f'<a href="{SITE}/{x["slug"]}/"><img src="{ICON_URL}/{x.get("icon_file", x["slug"])}.svg" width="52" '
                     f'alt="{x["name"]}" title="{x["name"]}"></a>' for x in APPS if x['slug'] != skip)
    if skip != 'connect':
        icons += (f' <a href="{SITE}/connect/"><img src="{ICON_URL}/connect.svg" width="52" alt="Plenty Connect" '
                  'title="Plenty Connect"></a>')
    return f'''## Part of Plenty Apps

<p align="center"><a href="{SITE}/"><img src="{SITE}/brand/plenty-apps-logo.svg" width="300" alt="Plenty Apps"></a></p>

<p align="center">A family of free, open-source, local-first Android apps. Private by design, open for anyone to
check, and built to keep working for years without anyone's cloud.</p>

<p align="center">{icons}</p>

<p align="center"><a href="{SITE}/">See all the apps</a> · <a href="{GH}/plenty-core">The shared code</a></p>
'''


def qa(q, a):
    """One question, folded away until it's opened (GitHub shows <details> as a click-to-open row)."""
    return f'<details>\n<summary><b>{q}</b></summary>\n\n{a}\n\n</details>\n'


def help_md(a):
    """The Help section: this app's own questions, then the ones every Plenty app shares."""
    slug = a['slug']
    out = ['## Help\n']
    if slug == 'connect':
        out.append(f'The full **[Plenty Connect guide](docs/guide.md)** covers everything step by step: setting it up, '
                   f'people and admins, passphrases, phones, sharing, backups, updates, Home Assistant, getting to it '
                   f'away from home and fixing problems. The usual questions:\n')
        out += [qa(q, x) for q, x in CONNECT_FAQ]
    else:
        own = FAQ.get(slug, [])
        if own:
            out.append(f'### {a["name"]}\n')
            if slug in FAQ_AS_LIST:   # a short list of tips rather than questions
                out.append('\n'.join(f'- **{q}**{"" if q.endswith("?") else ":"} {x}' for q, x in own) + '\n')
            else:
                out += [qa(q, x) for q, x in own]
        out.append(f'### Every Plenty app\n\nThe same in every app, so you only learn it once. Also on '
                   f'[the help page]({SITE}/help/).\n' if not a.get('standalone') else '### Getting it\n')
        for group, items in COMMON:
            if a.get('standalone'):
                # not built on the shared Plenty code: only the questions that are true for it too
                if group not in ('Getting started', 'Problems and ideas'):
                    continue
                items = [(q, x) for q, x in items if not q.startswith(('Do I need a server', 'I had the apps before',
                                                                        'The app closed unexpectedly'))]
            out.append(f'**{group}**\n')
            out += [qa(q, x) for q, x in items]
    out.append(f'Still stuck? [Open an issue]({GH}/{a.get("source", a["repo"])}/issues/new) or email '
               f'[support@plentysoftware.org](mailto:support@plentysoftware.org).\n')
    return '\n'.join(out)


def put_help(repo, text):
    """Hand-written READMEs (Files, Maps): the Help section between markers, or before ## Build / ## Credits."""
    path = os.path.join(BASE, repo, 'README.md')
    if not os.path.exists(path):
        return
    s = open(path).read()
    block = '<!-- help:start (made by plenty-fdroid tools/make_readmes.py) -->\n' + text.strip() + '\n<!-- help:end -->\n'
    if '<!-- help:start' in s:
        s = re.sub(r'<!-- help:start.*?<!-- help:end -->\n', lambda m: block, s, flags=re.S)
    else:
        for anchor in ('\n## How it\'s made', '\n## Build\n', '\n## Credits', '\n## Privacy'):
            if anchor in s:
                s = s.replace(anchor, '\n' + block + anchor, 1)
                break
        else:
            s = s.rstrip() + '\n\n' + block
    if '#help' not in s.split('\n## ')[0]:
        s = re.sub(r'(<a href="#privacy">Privacy</a>)', r'<a href="#help">Help</a> ·\n  \1', s, count=1)
    open(path, 'w').write(s)
    print('help in', repo)


def put_family(repo, slug):
    """Hand-written READMEs (Files, Maps): keep their table of the other Plenty apps up to date."""
    path = os.path.join(BASE, repo, 'README.md')
    if not os.path.exists(path):
        return
    s = open(path).read()
    new = re.sub(r'\| \| App \| \|\n\|---\|---\|---\|\n(?:\|.*\n?)+', lambda m: family_table(slug) + '\n', s, count=1)
    # or the row of app icons, as in footer()
    icons = next((l for l in footer(slug).split('\n') if l.startswith(f'<p align="center"><a href="{SITE}/') and 'icons/' in l), None)
    if icons:
        new = re.sub(r'^<p align="center"><a href="' + re.escape(SITE) + r'/[a-z-]+/"><img src="' + re.escape(ICON_URL) + r'.*$',
                     lambda m: icons, new, count=1, flags=re.M)
    if new != s:
        open(path, 'w').write(new)
        print('apps table in', repo)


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
    import shutil
    for badge in ('download-apk', 'fdroid'):
        shutil.copy(os.path.join(BRAND, 'badges', badge + '.svg'), os.path.join(d, 'docs', f'badge-{badge}.svg'))
    with open(os.path.join(d, 'README.md'), 'w') as f:
        f.write(text.strip() + '\n')
    print('wrote', repo)


def live_versions():
    """Each app's newest release on GitHub (the tag without its v), so nothing here is typed in by hand."""
    import json
    import subprocess
    out = {}
    for a in APPS + [CONNECT]:
        try:
            q = '[.[] | select(.draft | not) | select(any(.assets[]; .name | endswith(".apk")))][0].tag_name'
            tag = subprocess.run(['gh', 'api', f'repos/plentysoftware/{a["repo"]}/releases?per_page=10', '--jq', q],
                                 capture_output=True, text=True, timeout=30).stdout.strip()
            if tag:
                out[a['slug']] = re.sub(r'^(android-)?v', '', tag)
        except Exception:
            pass
    return out


VERSIONS = {**{a['slug']: '0.20.0' for a in APPS}, 'connect': '0.20.1'}   # read from the live releases when run

BUILD = {
    'plenty-calculator': '''## Build

All in Rust since 0.21.0 (`crates/calc`, the maths; `crates/app`, the screens on
[Plenty Core](https://github.com/plentysoftware/plenty-core)); `android/` only wraps it for Android. Raising `VERSION_NAME`
in `gradle.properties` on `main` makes a release.

```
git clone --recurse-submodules https://github.com/plentysoftware/plenty-calculator
cd plenty-calculator
cargo test                                   # the maths and its tests
cd crates/app && cargo ndk --platform 26 -t arm64-v8a -o jniLibs build --release && cd ../..
./gradlew -p android assembleDebug           # the app
```

Building the app needs Rust, cargo-ndk, the Android NDK and Slint's screen-reader branch (see
`.github/workflows/build.yml` for the exact steps).
''',
    'plenty-mail': '''## Build

Plenty Mail is built from Thunderbird for Android's own code, with Java 21. Raising `PLENTY_VERSION_NAME` in
`gradle.properties` on `main` makes a release.

```
git clone https://github.com/plentysoftware/plenty-mail
cd plenty-mail
./gradlew :app-thunderbird:assembleFossDebug
```
''',
    'plenty-talk': '''## Build

One codebase makes four apps: Plenty Talk, [Plenty Phone](https://apps.plentysoftware.org/phone/), [Plenty Messages](https://apps.plentysoftware.org/messages/) and
[Plenty Contacts](https://apps.plentysoftware.org/contacts/) (the `talk`, `phone`, `messages` and `contacts` flavours). Every release here carries
all four APKs. Raising `VERSION_NAME` in `gradle.properties` on `main` makes a release.

```
git clone --recurse-submodules https://github.com/plentysoftware/plenty-talk
cd plenty-talk
./gradlew :app:assembleFossTalkDebug
```
''',
    'plenty-calendar': '''## Build

```
git clone --recurse-submodules https://github.com/plentysoftware/plenty-calendar
cd plenty-calendar
./gradlew :app:assembleFossDebug
```
''',
    'plenty-notes': '''## Build

```
git clone --recurse-submodules https://github.com/plentysoftware/plenty-notes
cd plenty-notes
./gradlew :app:assembleFossDebug
```
''',
    'plenty-clock': '''## Build

```
git clone --recurse-submodules https://github.com/plentysoftware/plenty-clock
cd plenty-clock
./gradlew :app:assembleFossDebug
```
''',
    'plenty-voice-recorder': '''## Build

```
git clone --recurse-submodules https://github.com/plentysoftware/plenty-voice-recorder
cd plenty-voice-recorder
./gradlew :app:assembleFossDebug
```

The native code (whisper.cpp for transcription, LAME for MP3, in `app/src/main/cpp`) builds with the Android NDK and CMake, which Android Studio installs for you. The **Native** check builds it on a computer and transcribes a test recording with each of FUTO's models.
''',
    'plenty-recipes': '''## Build

```
git clone --recurse-submodules https://github.com/plentysoftware/plenty-recipes
cd plenty-recipes
./gradlew :app:assembleFossDebug
```
''',
    'plenty-wallet': '''## Build

```
git clone --recurse-submodules https://github.com/plentysoftware/plenty-wallet
cd plenty-wallet
./gradlew :app:assembleFossDebug
```
''',
    'plenty-music': '''## Build

```
git clone --recurse-submodules https://github.com/plentysoftware/plenty-music
cd plenty-music
./gradlew :app:assembleFossDebug
```
''',
    'plenty-to-do': '''## Build

```
git clone --recurse-submodules https://github.com/plentysoftware/plenty-to-do
cd plenty-to-do
./gradlew :app:assembleFossDebug
```
''',
}


# Apps rebuilt in Rust on Plenty Core build with Cargo and a small Android wrapper, not the old Gradle app.
RUST_BUILD_EXTRA = {
    'plenty-budget': 'sh plenty-core/tools/ocr-models.sh android/app/src/main/assets\n',
    'plenty-recipes': 'sh plenty-core/tools/ocr-models.sh android/app/src/main/assets\n',
    'plenty-plants': 'sh tools/iris-model.sh android/app/src/main/assets\n',
    'plenty-health': ('curl -sSfL -o afcd-nutrient-profiles.xlsx '
                      '"https://www.foodstandards.gov.au/sites/default/files/2025-12/AFCD%20Release%203%20-%20Nutrient%20profiles.xlsx"\n'
                      'sha256sum -c tools/afcd.sha256\n'
                      'python3 -I tools/afcd.py afcd-nutrient-profiles.xlsx android/app/src/main/assets/afcd.sqlite\n'),
}
# Set before cargo ndk, for apps with C or C++ built from source.
RUST_NDK_ENV = {
    'plenty-voice-recorder': 'GGML_NATIVE=OFF GGML_CPU_ARM_ARCH=armv8.2-a+dotprod+fp16 ',
    'plenty-talk': 'GGML_NATIVE=OFF GGML_CPU_ARM_ARCH=armv8.2-a+dotprod+fp16 ',
}
# A paragraph after the build steps.
RUST_BUILD_NOTE = {
    'plenty-voice-recorder': ('\nwhisper.cpp (for transcription) and LAME (for MP3) are built from source by `cargo ndk` with the '
                              'Android NDK, CMake and clang. arm64 is built for ARMv8.2 (dot product and half-precision maths); '
                              'a phone whose processor is older (Cortex-A53 only) says "Transcription needs a newer phone", and '
                              'records and plays as usual. The 32-bit build goes through `plenty-core/tools/android-bindgen.sh`.\n'),
    'plenty-talk': ('\nOne Rust library serves all four apps; `assembleDebug` makes Talk, Phone, Messages and Contacts (product '
                    'flavours `talk`, `phone`, `messages`, `contacts`). whisper.cpp (for voicemail\'s Turn into words) is '
                    'built from source by `cargo ndk` with the Android NDK, CMake and clang; the 32-bit and x86_64 builds go '
                    'through `plenty-core/tools/android-bindgen.sh`.\n'),
    'plenty-health': ('\nThe Australian food list is made from FSANZ\'s own file at build time (checked against '
                      '`tools/afcd.sha256`) and never kept in the repo. `tools/afcd.py` needs only Python\'s standard library.\n'),
}


def rust_build(a):
    repo = a['repo']
    return (f"## Build\n\n{a['name']} is written in Rust on [Plenty Core](https://github.com/plentysoftware/plenty-core) "
            "(its screens in\n[Slint](https://slint.dev)). GitHub Actions builds every APK (`.github/workflows/build.yml`); "
            "to build one yourself:\n\n```\n"
            f"git clone --recurse-submodules https://github.com/plentysoftware/{repo}\ncd {repo}\ncargo test --workspace\n"
            f"(cd crates/app && {RUST_NDK_ENV.get(repo, '')}cargo ndk --platform 26 -t arm64-v8a -o jniLibs build --release)\n"
            f"{RUST_BUILD_EXTRA.get(repo, '')}./gradlew -p android assembleDebug\n```\n{RUST_BUILD_NOTE.get(repo, '')}")



def app_readme(a):
    VERSIONS.update(LIVE)
    v = VERSIONS.get(a['slug'], '')
    shared = ''
    if a.get('source'):
        shared = (f'{a["name"]} is built from the same code as [Plenty Talk]({GH}/plenty-talk) (its '
                  f'`{a["slug"]}` flavour), so the two always match. This repo holds the {a["name"]} releases: report '
                  f'problems and ideas for it [here]({GH}/{a["repo"]}/issues).\n')
    note = f'\n> {a["extra_note"]}\n' if a.get('extra_note') else ''
    return '\n'.join(x for x in [
        header(a), gallery(a), a['intro'] + '\n', shared, status(a, v), features(a), note, default_app(a), install(a),
        help_md(a), (rust_build(a) if a.get('lang') == 'rust' else BUILD.get(a['repo'], '')), credits_block(a),
        ('## Privacy\n\n' + a['privacy'] + '\n' if a.get('privacy') else
         f'## Privacy\n\nNo ads, no account, no analytics, no tracking. Your data stays on your phone, and on your own '
         f'Plenty Connect server if you join one.\n'),
        footer(a['slug']),
        '## Licence\n\nGPL-3.0. See [LICENSE](LICENSE).\n'] if x)


def fdroid_readme():
    """This repo's own README: every app, how to add the repo, and how the site is made."""
    rows = ''.join(f'| <img src="brand/icons/{a.get("icon_file", a["slug"])}.svg" width="44" alt=""> | [**{a["name"]}**]({SITE}/{a["slug"]}/) | '
                   f'{a["tagline"]} | [GitHub]({GH}/{a.get("source", a["repo"])}) |\n' for a in APPS)
    rows += f'| <img src="brand/icons/connect.svg" width="44" alt=""> | [**Plenty Connect**]({SITE}/connect/) | The household server they can all sync with (optional). | [GitHub]({GH}/plenty-connect) |\n'
    return f'''<p align="center"><a href="{SITE}/"><img src="brand/plenty-apps-icon.svg" width="120" height="120" alt="Plenty Apps logo"></a></p>
<h1 align="center">Plenty Apps</h1>
<p align="center"><b>Apps that stay yours.</b><br>The F-Droid repo for every Plenty app, and the words and pictures for its pages on plentysoftware.org: <a href="{SITE}/">plentysoftware.org/apps</a></p>

<p align="center">
  <a href="{SITE}/#install"><img alt="Get it on F-Droid from the Plenty Apps repo" src="brand/badges/fdroid.svg" height="54"></a>
</p>

## Add the repo to F-Droid

On your phone, open **[plentysoftware.org/apps]({SITE}/#install)** and tap **Add the Plenty Apps repo**, or scan
its QR code in F-Droid. Or in F-Droid go to Settings → Repositories → **+** and paste:

```
{ADD}
```

Repo signing key (SHA-256): `{REPO_FP_COLONS}`

The APKs are the same files as on each app's GitHub releases, signed with the same key (SHA-256 `{APP_FP}`), so
F-Droid, Obtainium and GitHub give you exactly the same app. Restock has its own repo
([restock.plentysoftware.org](https://plentysoftware.org/restock/)).

## The apps

| | App | | Source |
|---|---|---|---|
{rows}
## How it works

- **Every hour**, the [F-Droid repo workflow](.github/workflows/repo.yml) picks up the newest three releases of each app
  in [`apps.txt`](apps.txt), adds each release's notes as F-Droid's *What's new*, builds and signs the index, and
  publishes it on GitHub Pages at apps.plentysoftware.org/repo (that address never changes).
- **[`tools/apps.py`](tools/apps.py)** is the one place that describes every app: its words, features, credits and
  the libraries it uses. [`tools/make_site.py`](tools/make_site.py) makes the F-Droid listings
  (`metadata/`) and the brand files (`brand/`). The web pages are built from the same words by plentysoftware.org's
  [`tools/build_site.py`](https://github.com/plentysoftware/plentysoftware.org/blob/main/tools/build_site.py) into
  plentysoftware.org/apps; `site/` here keeps only the app pictures and notes that send old links there; [`tools/make_readmes.py`](tools/make_readmes.py) writes every repo's
  README, with versions read from the live releases.
- **Pictures**: the [Showcase workflow](.github/workflows/showcase.yml) photographs each app's newest release on a test
  phone with made-up data, for the website, the READMEs and F-Droid.

```
python3 tools/make_site.py
python3 tools/make_readmes.py ~/path/to/the/repos
```

## Brand

`brand/` holds the Plenty Apps logo (a branching tree, for open source and growth, inside a shield whose top is the
evergreen canopy, for privacy, security and sustainability) and every app icon, as SVG and 512 px PNG. Colours: navy
`#0F1F3A`, evergreen `#0B6E4F`, mint `#3DDC97`, light `#F3F6F4`.

## Licence

GPL-3.0. See [LICENSE](LICENSE). Every open-source project the apps use: [credits]({SITE}/credits/).
'''


def main():
    with open(os.path.join(os.path.dirname(BRAND), 'README.md'), 'w') as f:
        f.write(fdroid_readme())
    print('wrote plenty-fdroid')
    for a in APPS:
        if a.get('source'):
            continue    # Phone, Messages and Contacts are released from plenty-talk; their old repos are archived
        if a['slug'] == 'files':
            put_help('plenty-files', help_md(a))
            put_family('plenty-files', 'files')
            continue    # Plenty Files keeps its own longer README (every feature and every library it uses)
        if a['slug'] == 'budget':
            put_family('plenty-budget', 'budget')
            continue    # Plenty Budget keeps its own README
        if a['slug'] == 'camera':
            put_family('plenty-camera', 'camera')
            continue    # Plenty Camera keeps its own README
        if a['slug'] == 'plants':
            put_family('plenty-plants', 'plants')
            continue    # Plenty Plants keeps its own README, with its own help
        if a['slug'] == 'maps':
            put_help('plenty-maps', help_md(a))
            put_family('plenty-maps', 'maps')
            continue    # Plenty Maps keeps its own longer README; make_maps() only refreshes its header and install
        write(a['repo'], app_readme(a), a['slug'])
    c = CONNECT
    write('plenty-connect', '\n'.join([
        header(c), c['intro'] + '\n', status(c, VERSIONS['connect']).replace('Releases marked', 'Images tagged')
        .replace('on a phone', 'on a server'), features(c),
        '''## Run it

> **From 0.30, `:latest` is the Rust server.** It opens the same `data` folder as the Node server. Copy your `data`
> folder before you update. To go back, use `ghcr.io/plentysoftware/plenty-connect:node` (the last Node server,
> 0.22.0) and restart.

Plenty Connect runs in Docker. Add this to Dockge, Portainer or a `compose.yaml` and start it:

```yaml
services:
  plenty-connect:
    image: ghcr.io/plentysoftware/plenty-connect:latest
    restart: unless-stopped
    ports:
      - "8787:8787"
    environment:
      TZ: Australia/Brisbane
    volumes:
      - ./data:/data
```

Open `http://<your server>:8787`. The first time, it asks for the **setup code** from the server's log (in Dockge:
open the container's log and look for "setup code"; or set `PLENTY_SETUP_CODE`), so nobody else can claim your
server first. Then set up your household and your own passphrase (you're the first admin).

On each phone, install the **Plenty Connect app** (from the [Plenty F-Droid repo](https://apps.plentysoftware.org/) or the
[releases](https://github.com/plentysoftware/plenty-connect/releases) marked "Android app"), scan the QR code from the web
page's **Add a phone**, then tap **Join all my apps**: every Plenty app on the phone joins as you, no more scanning.
You can still join one app on its own from its Settings → Plenty Connect.

Admins can make other people admins and give them a passphrase, and anyone who's an admin can sign in to the web page
with their name and passphrase, or by scanning its code with the Plenty Connect app.

Every option is in [docs/configuration.md](docs/configuration.md), with a hardened compose file; every route is in
[docs/api.md](docs/api.md).

Behind Cloudflare Tunnel, add `PLENTY_TRUST_PROXY: "cloudflare"` (behind your own reverse proxy, `"1"`), so the server
sees each visitor's real address for its wrong-passphrase limits and for telling home from away.

Keep `data/keys.json` safe: without it the data can't be read. To keep the key off the data disk, put it in a file and
set `PLENTY_DATA_KEY_FILE`.

### Updating from the web page

To update with a button (on the web page's Settings, or in the Plenty Connect app), add the small updater container
to the same stack. It's [Watchtower](https://github.com/nicholas-fedor/watchtower), and it only updates containers
labelled for it. Plenty Connect asks it to pull the new image and restart; Plenty Connect itself never touches Docker.
Both read the same long random token from the stack's `.env` file (in Dockge, the **.env** box under the compose
file), so it never sits in the compose file itself: make one with `echo "PLENTY_UPDATE_TOKEN=$(openssl rand -hex 24)"`
and paste the line it prints there.

```yaml
services:
  plenty-connect:
    image: ghcr.io/plentysoftware/plenty-connect:latest
    container_name: plenty-connect
    restart: unless-stopped
    ports:
      - "8787:8787"
    environment:
      TZ: Australia/Brisbane
      PLENTY_REQUIRE_ENCRYPTION: "1"
      PLENTY_UPDATE_TOKEN: ${PLENTY_UPDATE_TOKEN}
    labels:
      com.centurylinklabs.watchtower.enable: "true"
    volumes:
      - ./data:/data
    read_only: true
    tmpfs:
      - /tmp
    security_opt:
      - no-new-privileges:true
    cap_drop:
      - ALL

  plenty-updater:
    image: nickfedor/watchtower:latest
    container_name: plenty-updater
    restart: unless-stopped
    volumes:
      - /var/run/docker.sock:/var/run/docker.sock
    environment:
      WATCHTOWER_HTTP_API_ENDPOINTS: update
      WATCHTOWER_HTTP_API_TOKEN: ${PLENTY_UPDATE_TOKEN}
      WATCHTOWER_LABEL_ENABLE: "true"
      WATCHTOWER_CLEANUP: "true"
    labels:
      com.centurylinklabs.watchtower.enable: "false"
```

Without it, update the usual way: pull the newest image and restart (in Dockge: **Update**).

**Adding it to a server you already have running** (in Dockge: open the stack, **Edit**):

1. Make a token: run `echo "PLENTY_UPDATE_TOKEN=$(openssl rand -hex 24)"` and paste the line it prints into the
   stack's `.env` (in Dockge, the **.env** box).
2. Under `plenty-connect:` › `environment:`, add `PLENTY_UPDATE_TOKEN: ${PLENTY_UPDATE_TOKEN}`, lined up with the other
   environment lines.
3. Under `plenty-connect:`, at the same indent as `environment:`, add the `labels:` lines shown above.
4. Add the whole `plenty-updater:` block inside `services:`, 2 spaces in, lined up with `plenty-connect:`. It must go
   above anything else at the top level (like `networks:`).
5. Keep everything else you already had (your ports, data folder, `user:`, other settings) as it was.
6. **Save**, then **Update** (or `docker compose up -d` from the stack's folder). The web page's Settings › Update
   card should then say it's up to date. From then on, update from that card or the Connect app.

Indentation matters in compose files: each level is 2 more spaces, and tabs aren't allowed. If Dockge won't save, the
error usually points to a line that's indented one step too far or not far enough.

### Calendar links

Anyone can subscribe to one of your calendars (view only) with a link from Plenty Calendar: the calendar's Share
button, then **Link for any calendar app**. For the link to work away from home, set the server's **Away from home**
address (Settings on the web page) to one people outside your house can reach, like a domain behind Cloudflare Tunnel.

Every app works fully without a server; Plenty Connect is optional.
''',
        help_md(c),
        '''## Develop

- **The server** is in [`server/`](server), in Rust (`cd server && cargo build`, then `cargo test`). It serves the web
  page from [`public/`](public): HTML, CSS and JavaScript, no outside code. The Node server it replaces (`src/`) stays
  for the tests and to go back to, until 1.0.
- **The tests** are black-box: `npm test` runs them against the Node server (Node 22.13 or newer, no npm packages);
  with `PLENTY_TEST_URL` set, against any server, like the Rust one (`PLENTY_TEST_FIXTURES=1
  server/target/debug/plenty-connect test-server 18990`). [docs/protocol.md](docs/protocol.md) is what the apps and the
  server agree on, including the encrypted link.
- **The phone app** is in [`app/`](app), in Rust on [Plenty Core](https://github.com/plentysoftware/plenty-core) (the
  `app/plenty-core` submodule): `cd app/crates/app && cargo test`, and for a phone `cargo ndk --platform 26 -t arm64-v8a
  -o jniLibs build --release`, then `android/gradlew -p app/android assembleDebug`. `android/` is the Kotlin app it
  replaced.
- **Releases:** raising the version in `package.json` on `main` makes a server release and image; raising
  `VERSION_NAME` in `android/gradle.properties` makes an app release tagged `android-v<version>`, which the F-Droid
  repo picks up. Both always share one version number.

## Credits

Parts of the sync, address and file handling come from [Restock server](https://github.com/plentysoftware/restock-server).
''',
        footer('connect'), '## Licence\n\nGPL-3.0. See [LICENSE](LICENSE).\n']), 'connect')
    write('plenty-apps', f'''<p align="center"><img src="docs/icon.svg" width="112" height="112" alt="Plenty Apps logo"></p>
<h1 align="center">plenty-apps</h1>
<p align="center"><b>The shared Kotlin code of Plenty Mail and Plenty Maps.</b></p>
<p align="center"><img alt="Licence GPL-3.0" src="https://img.shields.io/badge/licence-GPL--3.0-0F1F3A"> <img alt="Android 8 and newer" src="https://img.shields.io/badge/Android-8%2B-0F1F3A"></p>

---

This library gives the Plenty apps still written in Kotlin, [Plenty Mail]({SITE}/mail/) and
[Plenty Maps]({SITE}/maps/), the Plenty look, settings and sync, and holds the shared Household check workflow some
apps' checks still use. Every other Plenty app is rebuilt in Rust on [Plenty Core]({GH}/plenty-core). This repo is
archived once Mail and Maps are rewritten. If you just want the apps, see **[{SITE.split("//")[1]}]({SITE}/)**.

## What's in it

- **The Plenty look**: the top bar and bottom bar, pinned items, and Make it yours (top bar, accent and app icon
  colours with a colour wheel; light, dark or true black).
- **Settings the same in every app**: one fixed order (Plenty Connect with Other ways to sync, Your data, Backups,
  Recycle bin, the app's own, Notifications, Permissions, Make it yours, Accessibility, Language and region, Format,
  Privacy and security, Help, Send feedback and About), built once in `SharedPages.main` and checked by the screens
  check.
- **First-time setup**: the welcome, **Use Plenty Connect?** when the phone is already joined, or bring in a backup.
- **Your data**: Choose what to export and Choose what to import with a tick box for each part, Move to a new phone
  (any size, a piece at a time), the recycle bin, automatic backups with a password, and the app lock.
- **Sync with your other phone**: two phones paired once by QR code stay in step over Wi-Fi, encrypted, or through a
  folder, with no server; and Share with someone, once, by QR code or any app.
- **Send feedback**: email Plenty Software (the app and phone details only if ticked) or report on GitHub.
- **A crash note**: after a crash, the next launch offers Copy details. Saved on the phone only, never sent.
- **Accessibility done properly**: text size, bold text, high contrast, reduced motion, bigger touch targets, no swiping,
  longer messages and labels for screen readers.
- **Plenty Connect**: joining by QR code, signed requests, and the encrypted link (P-256 key agreement, HKDF-SHA256,
  AES-256-GCM) to the household server. See plenty-connect's `docs/protocol.md`.
- **Default app guide**: walks people through Android's restricted settings when it won't make an app the phone or
  texting app.

## How the apps use it

Each Kotlin app has this repo as a Git submodule in `plenty-apps/`, and its `settings.gradle.kts` swaps it in:

```kotlin
includeBuild("plenty-apps") {{
    dependencySubstitution {{
        substitute(module("org.fossify:commons")).using(project(":commons"))
    }}
}}
```

## Credits

Built on [Fossify Commons](https://github.com/FossifyOrg/Commons) (GPL-3.0), the shared library of the Fossify apps.
Fossify's code keeps its own package names (`org.fossify.commons`) and credits; the Plenty parts are in `org.plentysoftware`.
Thank you to the Fossify team and everyone who worked on Simple Mobile Tools before them.

{footer(None)}
## Licence

GPL-3.0. See [LICENSE](LICENSE).
''', None)
    import shutil
    if os.path.isdir(os.path.join(BASE, 'plenty-apps')):
        shutil.copy(os.path.join(BRAND, 'plenty-apps-icon.svg'), os.path.join(BASE, 'plenty-apps', 'docs', 'icon.svg'))


LIVE = {}
if __name__ == '__main__':
    LIVE.update(live_versions())
    main()
