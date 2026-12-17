#!/usr/bin/env python3
"""Builds the Plenty Apps brand files, website, and F-Droid metadata from brand.py and apps.py.

    python3 tools/make_site.py            # writes brand/, metadata/, repo-icon.png and the moved-page notes in site/
Needs rsvg-convert for the PNGs and the qrcode module for the add-to-F-Droid QR code.
"""
import html
import os
import shutil
import subprocess
import sys

sys.path.insert(0, os.path.dirname(__file__))
import brand  # noqa: E402
import re  # noqa: E402
from help import COMMON, FAQ, CONNECT_FAQ, CONNECT_GUIDE  # noqa: E402
from apps import APPS, CONNECT, COMMONS, FAMILY, SHARED_BUILT_WITH, obtainium, PROMISES, REPO_URL, REPO_FP, REPO_FP_COLONS, APP_FP, SITE, GH  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAPS_ICON = os.path.join(ROOT, 'brand', 'icons', 'maps.svg')   # Declan's original Plenty Maps icon, kept as is
ADD_LINK = f'{REPO_URL}?fingerprint={REPO_FP}'
# Android's own link format: Chrome, Brave and Firefox hand it to F-Droid (or Droid-ify), and open the install
# section if no F-Droid is installed. A bare fdroidrepos:// link is often ignored by phone browsers.
FDROID_LINK = (f'intent://{REPO_URL.split("://")[1]}?fingerprint={REPO_FP}#Intent;scheme=fdroidrepos;'
               f'S.browser_fallback_url=https%3A%2F%2Fplentysoftware.org%2Fapps%2F%23install;end')
VERSIONS = {}  # filled in from the F-Droid repo by tools/fill_versions.py when the site is published
e = html.escape


def write(path, text, mode='w'):
    path = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, mode) as f:
        f.write(text)


def png(svg_path, out, size, w=None, h=None):
    os.makedirs(os.path.dirname(os.path.join(ROOT, out)), exist_ok=True)
    if not shutil.which('rsvg-convert'):  # e.g. a fresh runner: cairosvg draws the same
        import cairosvg
        cairosvg.svg2png(url=os.path.join(ROOT, svg_path), write_to=os.path.join(ROOT, out), output_width=w or size,
                         output_height=h or size)
        return
    subprocess.run(['rsvg-convert', '-w', str(w or size), '-h', str(h or size), '-o', os.path.join(ROOT, out),
                    os.path.join(ROOT, svg_path)], check=True)


def icon_svg(slug, size=None):
    if slug == 'maps':
        with open(MAPS_ICON) as f:
            s = f.read()
        return s if size is None else s.replace('width="1024" height="1024"', f'width="{size}" height="{size}"', 1)
    name = next((a['name'] for a in APPS if a['slug'] == slug), 'Plenty Connect')
    design = brand.ICONS[slug]()
    # Connect's and Plants' designs already leave room round the picture
    return brand.svg(design if slug in ('connect', 'plants', 'camera', 'budget', 'bookmarks', 'price-tracker', 'health', 'code-scanner', 'news', 'find') else brand.breathe(design), size, name)


# ---- brand files --------------------------------------------------------------------------------------------
def make_brand():
    write('brand/plenty-apps-icon.svg', brand.svg(brand.logo_icon(), 512, 'Plenty Apps'))
    write('brand/plenty-apps-mark.svg', brand.svg(brand.logo_mark(), 512, 'Plenty Apps', '20 10 80 100'))
    write('brand/plenty-apps-mark-white.svg', brand.svg(brand.logo_mark_mono(), 512, 'Plenty Apps', '20 10 80 100'))
    for colour, name in ((brand.NAVY, 'plenty-apps-logo'), ('#FFFFFF', 'plenty-apps-logo-white')):
        mark = brand.logo_mark() if colour == brand.NAVY else brand.shield_tree(brand.GREEN, '#1E3A66')
        write(f'brand/{name}.svg',
              '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 520 120" width="520" height="120" role="img" '
              'aria-label="Plenty Apps"><title>Plenty Apps</title>' + mark +
              f'<text x="112" y="80" font-family="Inter, Segoe UI, Roboto, Helvetica, Arial, sans-serif" '
              f'font-size="56" letter-spacing="-1" fill="{colour}"><tspan font-weight="700">Plenty</tspan>'
              '<tspan font-weight="400"> Apps</tspan></text></svg>')
    for slug in brand.ICONS:
        write(f'brand/icons/{slug}.svg', icon_svg(slug, 512))
    png('brand/plenty-apps-icon.svg', 'brand/plenty-apps-icon-512.png', 512)
    png('brand/plenty-apps-icon.svg', 'repo-icon.png', 512)
    for slug in list(brand.ICONS) + ['maps']:
        png(f'brand/icons/{slug}.svg', f'brand/icons/{slug}-512.png', 512)


# ---- F-Droid metadata -----------------------------------------------------------------------------------------
def feature_graphic(a):
    """1024x500 banner for F-Droid: the app icon and name on its own colour, with the Plenty Apps mark."""
    icon = icon_svg(a.get('icon_file', a['slug']))
    inner = icon.split('>', 1)[1].rsplit('</svg>', 1)[0]
    view = '0 0 108 108' if a['slug'] == 'maps' else '0 0 120 120'
    return ('<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 1024 500" '
            'width="1024" height="500">'
            f'<rect width="1024" height="500" fill="{a["colour"]}"/>'
            '<rect width="1024" height="500" fill="url(#g)"/><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">'
            '<stop offset="0" stop-color="#FFFFFF" stop-opacity="0.10"/><stop offset="1" stop-color="#000000" '
            'stop-opacity="0.18"/></linearGradient></defs>'
            f'<svg x="80" y="130" width="240" height="240" viewBox="{view}">{inner}</svg>'
            '<text x="370" y="232" font-family="Inter" font-weight="700" font-size="66" fill="#FFFFFF" '
            f'letter-spacing="-1">{e(a["name"])}</text>'
            f'<text x="372" y="292" font-family="Inter" font-size="32" fill="#FFFFFF" fill-opacity="0.86">'
            f'{e(a["tagline"])}</text>'
            '<g transform="translate(372 340) scale(0.36)">' + brand.shield_tree(brand.GREEN, '#FFFFFF', a['colour']) +
            '</g><text x="420" y="372" font-family="Inter" font-size="24" fill="#FFFFFF" fill-opacity="0.86">'
            '<tspan font-weight="700">Plenty</tspan> Apps</text></svg>')


# lines of an app's features that the "every Plenty app" row already says (the README keeps them)
FAMILY_TITLES = {'Move your data', 'Your data', 'Make it yours', 'Privacy and security', 'For tinkerers', 'Send feedback'}


def own_features(a):
    """The app's own features as (title, words): without the family's lines, bold marks taken out."""
    out = []
    for f in a['features']:
        if f in FAMILY:
            continue
        if isinstance(f, str):   # written with its own bold words: '**Find in note**, and **details**: ...'
            t, _, d = f.replace('**', '').partition(': ')
            f = (t, d)
        t, d = f[0].replace('**', ''), f[1].replace('**', '')
        if t in FAMILY_TITLES or t.split(' and ')[0] in FAMILY_TITLES:
            continue
        out.append((t, d[:1].upper() + d[1:]))
    return out


def fdroid_description(a):
    lines = [a['intro'], '']
    lines += [f'* {t}: {d}' for t, d in own_features(a)]
    lines += ['', 'Free and open source, with no ads, no account and no tracking.' + (
        ' Your data moves to a file or a new phone whenever you like.' if a.get('no_connect') else
        '' if a.get('standalone') else
        ' It shares through Plenty Connect, your household\'s own server, and moves your data to a file or a new phone '
        'whenever you like.' if a.get('no_pair') else
        ' It can sync with Plenty Connect, your household\'s own server, or straight with your other phone, and moves '
        'your data to a file or a new phone whenever you like.')]
    if a.get('default_app'):
        lines += ['', 'On Android 15 and newer, to make it your default app: Settings, Apps, ' + a['name'] +
                  ', the ⋮ menu, Allow restricted settings. Then choose it under Default apps.']
    if a.get('extra_note'):
        lines += ['', a['extra_note']]
    if a.get('fdroid_note'):
        lines += ['', a['fdroid_note']]
    if a['credits']:
        ns = [n for n, _ in a['credits']]
        names = ns[0] if len(ns) == 1 else ', '.join(ns[:-1]) + ' and ' + ns[-1]
        # a Rust app carries none of the code it started from: it thanks them instead of saying it's built on them
        lines += ['', ('With thanks to ' + names + ', and everyone who worked on them.') if a.get('lang') == 'rust' else
                  ('Built on ' + names + '. Thank you to everyone who made them.')]
    if a.get('built_with'):
        lines += ['', 'Also uses ' + ', '.join(x[0] + re.sub(r'\[(.+?)\]\(.+?\)', r'\1', x[3] if len(x) > 3 else '') for x in a['built_with']) + '. Every library and its licence: ' + SITE + '/credits/']
    lines += ['', 'Part of Plenty Apps: ' + SITE + '/']
    return '\n'.join('  ' + l if l else '' for l in lines)


# The Plenty Connect phone app, in the F-Droid repo like the others (the server itself is a Docker image).
# from 0.30.0 the app is Rust on Plenty Core, with none of Fossify's code (CONNECT's credits are empty)
CONNECT_APP = dict(CONNECT, id='org.plentysoftware.connect', category='Connectivity', licence='GPL-3.0-only', credits=[], standalone=True,
                   summary='Join every Plenty app to your household server, and run it',
                   intro='The phone side of Plenty Connect, your household\'s own server. Join it once and every '
                         'Plenty app on the phone joins with it. Admins run the whole server from here (Home, Apps, '
                         'People and Server), and sign in to its web page by scanning a code; everyone else sees a '
                         'simple joined screen.')


def make_metadata():
    for a in APPS + [CONNECT_APP]:
        src = a.get('source', a['repo'])
        anti = ''
        if a['slug'] == 'maps':
            anti = ('AntiFeatures:\n  TetheredNet:\n    en-US: Maps are downloaded from the CoMaps map servers by '
                    'default. A different map server can be set in the app.\n')
        write(f'metadata/{a["id"]}.yml',
              f'# Written by tools/make_site.py from tools/apps.py: change it there.\n'
              f'Categories:\n  - {a["category"]}\nLicense: {a["licence"]}\nAuthorName: Plenty Software\n'
              f'WebSite: {SITE}/{a["slug"]}/\nSourceCode: {GH}/{src}\nIssueTracker: {GH}/{a["repo"]}/issues\n'
              f'Changelog: {GH}/{a["repo"]}/releases\n\nAutoName: {a["name"]}\nName: {a["name"]}\n'
              f'Summary: {a["summary"]}\nDescription: |-\n{fdroid_description(a)}\n\n{anti}')
        assert len(a['summary']) <= 80, a['summary']
        d = f'metadata/{a["id"]}/en-US'
        os.makedirs(os.path.join(ROOT, d), exist_ok=True)
        shutil.copy(os.path.join(ROOT, f'brand/icons/{a.get("icon_file", a["slug"])}-512.png'),
                    os.path.join(ROOT, d, 'icon.png'))
        write(d + '/featureGraphic.svg', feature_graphic(a))
        png(d + '/featureGraphic.svg', d + '/featureGraphic.png', 0, 1024, 500)
        os.remove(os.path.join(ROOT, d + '/featureGraphic.svg'))
        write(d + '/summary.txt', a['summary'] + '\n')
        write(d + '/description.txt', fdroid_description(a).replace('\n  ', '\n').strip() + '\n')


# ---- the website --------------------------------------------------------------------------------------------
ICON_PATHS = {
    'lock': '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
    'code': '<path d="M8 7l-5 5 5 5M16 7l5 5-5 5M14 4l-4 16"/>',
    'shield': '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
    'leaf': '<path d="M5 19c0-9 6-14 15-14 0 9-5 15-14 15"/><path d="M5 19c3-4 6-6 9-8"/>',
}


def ver(key):
    return f'<span data-v="{key}">{VERSIONS.get(key, '')}</span>'


A11Y_ICON = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
             'stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="4.5" r="1.8"/>'
             '<path d="M5 8.5c2.3.7 4.6 1 7 1s4.7-.3 7-1M12 9.5v5M12 14.5l-3 6M12 14.5l3 6"/></svg>')
MENU_ICON = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
             'aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>')
A11Y_PANEL = (
    '<section class="a11y" id="a11y" role="dialog" aria-label="Accessibility options" hidden>\n'
    '<div class="a11y-head"><h2>Accessibility</h2><button class="reset" type="button">Reset</button></div>\n'
    '<p class="label">Text size</p>\n'
    '<div class="sizes" role="radiogroup" aria-label="Text size"><button type="button" role="radio" data-size="0" aria-checked="true">Standard</button>'
    '<button type="button" role="radio" data-size="1" aria-checked="false">Large</button>'
    '<button type="button" role="radio" data-size="2" aria-checked="false">Larger</button></div>\n'
    + ''.join(f'<div class="switch-row"><div><b>{t}</b><span>{d}</span></div><button class="switch" type="button" role="switch" '
              f'data-key="{k}" aria-checked="false" aria-label="{t}"></button></div>\n'
              for k, t, d in [('hc', 'High contrast', 'Stronger colours and clearer edges.'),
                              ('rm', 'Reduce motion', 'No sliding or moving pictures.'),
                              ('ul', 'Underline links', 'Makes every link easy to spot.'),
                              ('ls', 'More space between lines', 'Easier to follow long text.')])
    + '<p class="note-a11y">Remembered on this device only. Your own browser and phone text settings are followed too.</p>\n'
    '</section>')


def page(title, desc, body, depth=0, path=''):
    up = '../' * depth
    return f'''<!doctype html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE}/brand/plenty-apps-icon-512.png">
<meta property="og:url" content="{SITE}/{path}">
<meta name="theme-color" content="#08142A">
<link rel="icon" href="{up}brand/plenty-apps-icon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{up}brand/plenty-apps-icon-512.png">
<link rel="preload" href="{up}fonts/inter-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{up}site.css?v={CSS_V}">
<script src="{up}a11y.js?v={CSS_V}"></script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="betabar" role="note"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3L2 20h20z"/><path d="M12 10v4"/><path d="M12 17h.01"/></svg><span><b>Beta releases.</b> Plenty Apps haven’t been fully tested yet and aren’t recommended for daily use.</span><a href="{up}#apps">What this means</a></div>
<header class="top"><div class="wrap bar">
<a class="brand" href="https://plentysoftware.org/"><img src="{up}brand/plenty-apps-icon.svg" alt="" width="36" height="36">Plenty Software</a>
<nav class="nav" id="nav" aria-label="Main">
<div class="prod"><a href="{up}#apps">Apps</a><a href="{up}connect/">Plenty Connect</a><a href="{up}help/">Help</a><a href="{up}privacy/">Privacy</a><a href="{up}credits/">Credits</a><a href="{GH}">GitHub</a></div>
<span class="sep" aria-hidden="true"></span>
<a class="dl" href="https://plentysoftware.org/download/">Download</a>
</nav>
<div class="top-tools">
<button class="iconbtn" id="a11y-btn" type="button" aria-label="Accessibility options" aria-expanded="false" aria-controls="a11y">{A11Y_ICON}</button>
<button class="iconbtn menu-btn" id="menu-btn" type="button" aria-label="Menu" aria-expanded="false" aria-controls="nav">{MENU_ICON}</button>
</div>
</div>
{A11Y_PANEL}
</header>
<main id="main">
{body}
</main>
<footer class="foot"><div class="wrap">
<div class="foot-row">
<a class="brand" href="https://plentysoftware.org/"><img src="{up}brand/plenty-apps-icon.svg" alt="" width="28" height="28">Plenty Software</a>
<nav aria-label="More"><a href="{up}help/">Help</a><a href="{up}privacy/">Privacy</a><a href="{up}credits/">Credits</a><a href="https://plentysoftware.org/about/">About</a><a href="{GH}">GitHub</a><a href="mailto:support@plentysoftware.org">Contact</a></nav>
</div>
<p class="small">© 2026 Plenty Software · Free, open-source apps under the GPL-3.0. No ads, no account, no tracking, and this site has no cookies, analytics or outside fonts either. Built on the work of many open-source projects, every one named on the <a href="{up}credits/">credits page</a>.</p>
</div></footer>
<script src="{up}fdroid.js" defer></script>
</body>
</html>
'''


def shots_of(slug):
    """An app's showcase pictures (site/<slug>/shots/shots.json, from the Showcase workflow), or []."""
    p = os.path.join(ROOT, 'site', slug, 'shots', 'shots.json')
    if not os.path.exists(p):
        return []
    import json
    return json.load(open(p))


def hero_shots(a):
    """Up to three of the app's pictures, in phone frames, beside its name."""
    shots = shots_of(a['slug'])[:3]
    if not shots:
        return ''
    cls = ['side', 'mid', 'side'] if len(shots) == 3 else ['mid'] * len(shots)
    return '<div class="hero-shots">' + ''.join(
        f'<a class="phone {c}" href="{s["src"]}"><img src="{s["src"]}" width="{s["w"]}" height="{s["h"]}" alt="{e(s["alt"])}"></a>'
        for c, s in zip(cls, shots)) + '</div>'


def gallery(a, up=''):
    """The rest of the app's pictures, swiped sideways; tap one for the full size."""
    shots = shots_of(a['slug'])[3:]
    if not shots:
        return ''
    imgs = ''.join(f'<figure><a href="{up}{s["src"]}"><img src="{up}{s["src"]}" width="200" height="{round(s["h"] * 200 / s["w"])}" '
                   f'alt="{e(s["alt"])}" loading="lazy"></a></figure>' for s in shots)
    return (f'<section class="gallery" aria-label="More pictures of {e(a["name"])}"><div class="wrap">'
            f'<h2>More pictures</h2><div class="strip">{imgs}</div><p class="hint">Swipe for more · tap a picture to see it full size</p></div></section>')


def lib_li(x):
    """One library: (name, link, licence) or (name, link, licence, words after it, with [links](...))."""
    after = re.sub(r'\[(.+?)\]\((.+?)\)', r'<a href="\2">\1</a>', e(x[3])) if len(x) > 3 else ''
    name = f'<a href="{x[1]}">{e(x[0])}</a>'
    return f'<li>{"<div>" + name + after + "</div>" if after else name}<span>{e(x[2])}</span></li>'


def credits_html(a):
    """The thanks at the bottom of an app's page: the projects it started from, then the libraries it uses."""
    out = (f'<p>{e(a["name"])} wouldn\'t exist without these open-source projects. Thank you to their teams, and to '
           f'everyone who worked on them.</p>')
    if a.get('credits'):
        out += '<ul class="origins">' + ''.join(f'<li><a href="{u}">{e(n)}</a></li>' for n, u in a['credits']) + '</ul>'
    if a.get('built_with'):
        out += ('<details class="qa libs-more"><summary>Also built with</summary><ul class="libs">' +
                ''.join(lib_li(x) for x in a['built_with']) + '</ul></details>')
    if a.get('lang') == 'rust':
        out += '<p class="fine">Every library it uses, with its licence: <a href="../credits/">the credits page</a>.</p>'
    else:
        out += ('<p class="fine">And the libraries in every Plenty app not yet rebuilt in Rust (Android Jetpack, Material '
                'Components, Glide, ZXing and more): <a href="../credits/">every one, with its licence</a>.</p>')
    return out


def install_block(name='the apps', repo=None, app=None):
    gh = f'{GH}/{repo}/releases' if repo else GH
    return f'''<div class="install">
  <div class="fdroid">
    <h3>F-Droid <span class="tag">recommended</span></h3>
    <p>One repo for every Plenty app, with automatic updates. On your phone, tap the button, or in F-Droid go to Settings, Repositories, + and add the link.</p>
    <a class="btn" href="#install" data-fdroid="{FDROID_LINK}">Add the Plenty Apps repo</a>
    <p class="get-fdroid">No F-Droid yet? <a href="https://f-droid.org/F-Droid.apk">Download F-Droid</a> from f-droid.org, open it once, then add the repo.</p>
    <div class="qr"><img src="{'../' if repo else ''}fdroid-qr.svg" width="132" height="132" alt="QR code that adds the Plenty Apps repo to F-Droid"><p>Or scan this with F-Droid on your phone.</p></div>
    <details><summary>Repo link and fingerprint</summary><p><code class="wrapcode">{ADD_LINK}</code></p><p>Repo key (SHA-256): <code class="wrapcode">{REPO_FP_COLONS}</code></p></details>
  </div>
  <ul class="others"><li><h3>GitHub</h3><p>Every release has the APK, for anyone who'd rather install by hand.</p><a class="btn ghost" href="{gh}">Releases on GitHub</a></li></ul>
</div>
<p class="fine">Every Plenty app is signed with the same key, so F-Droid and GitHub give you exactly the same app. App signing certificate (SHA-256): <code class="wrapcode">{APP_FP}</code></p>'''


def get_buttons(a):
    # F-Droid is the coloured button; GitHub is a plain link for people who install by hand
    return (f'<div class="cta"><a class="btn" href="#install" data-fdroid="{FDROID_LINK}">Get it on F-Droid</a>'
            f'<a class="gh-link" href="{GH}/{a["repo"]}">Source and releases on GitHub</a></div>'
            '<p class="get-fdroid">No F-Droid yet? <a href="https://f-droid.org/F-Droid.apk">Download F-Droid</a> first.</p>')


def app_card(a):
    return (f'<a class="tile" href="{a["slug"]}/"><span class="well" style="background:{a["colour"]}22">'
            f'{icon_svg(a.get("icon_file", a["slug"]), 56)}</span><div><h3>{e(a["name"])}</h3><p>{e(a["tagline"])}</p>'
            f'<span class="ver">Version {ver(a.get("id", "connect"))}</span></div></a>')


def look_inside():
    tiles = []
    for a in APPS:
        sh = shots_of(a['slug'])
        if sh:
            tiles.append(f'<a class="peek" href="{a["slug"]}/"><img src="{a["slug"]}/{sh[0]["src"]}" width="{sh[0]["w"]}" height="{sh[0]["h"]}" alt="{e(sh[0]["alt"])}" loading="lazy"><span>{e(a["name"])}</span></a>')
    if len(tiles) < 3:
        return ''
    return ('<section class="section look"><div class="wrap"><h2>A look inside</h2><p class="note" style="background:transparent;padding:0;border:0;color:var(--muted)">'
            'Every picture is the real app, taken on a test phone with made-up data.</p></div>'
            f'<div class="strip wide">{"".join(tiles)}</div></section>')


def make_credits():
    def libs(items):
        return '<ul class="libs">' + ''.join(lib_li(x) for x in items) + '</ul>'
    per = ''
    for a in APPS + [CONNECT]:
        if a.get('source'):
            continue
        ps = [f'<a href="{u}">{e(n)}</a>' for n, u in a.get('credits', [])]
        built_on = (('<p>With thanks to ' if a.get('lang') == 'rust' else '<p>Built on ') + ', '.join(ps) + '.</p>') if ps else ''
        names = a['name'] + (' (and Plenty Phone, Messages and Contacts)' if a['slug'] == 'talk' else '')
        per += f'<div class="credit"><h3><a href="../{a["slug"]}/">{e(names)}</a></h3>{built_on}{libs(a["built_with"]) if a.get("built_with") else "<p class=\"fine\">Only the libraries every Plenty app uses.</p>"}</div>'
    body = f'''<section class="app-hero" style="--app:#0B6E4F"><div class="wrap app-hero-in">
  <img src="../brand/plenty-apps-icon.svg" width="120" height="120" alt="">
  <div><p class="eyebrow">Plenty Apps</p><h1>Credits</h1><p class="lede">Plenty Apps stand on the shoulders of a lot of generous people. Here is every project the apps are built on and with, and its licence.</p></div>
</div></section>
<section class="wrap section narrow">
  <h2>In every app rebuilt in Rust</h2>
  <p>Plenty Connect and every app marked "rebuilt in Rust" are written in Rust on <a href="{GH}/plenty-core">Plenty Core</a>, our own shared code, with screens drawn by Slint. Each app's own libraries are listed below it.</p>
  {libs([('Plenty Core', GH + '/plenty-core', 'GPL-3.0'), ('Slint', 'https://slint.dev/', 'GPL-3.0')])}
  <h2>In the apps not yet rebuilt</h2>
  <p>Plenty Talk (with Phone, Messages and Contacts), Mail and Maps are still Kotlin apps. Their shared code, <a href="{GH}/plenty-apps">plenty-apps</a>, started as a fork of Fossify Commons. Thank you to the Fossify team and everyone who worked on Simple Mobile Tools before them.</p>
  {libs(SHARED_BUILT_WITH)}
  <h2>App by app</h2>
  <div class="credits-grid">{per}</div>
  <p class="fine">Each app's full list of libraries and versions is in its source code on GitHub (Cargo.lock for the Rust apps, gradle/libs.versions.toml for the others). Spotted something missing? <a href="{GH}/plenty-fdroid/issues">Tell us</a>.</p>
  <p><a href="../">← Plenty Apps</a></p>
</section>'''
    write('site/credits/index.html', page('Credits · Plenty Apps', 'Every open-source project the Plenty apps are built on and with, and its licence.', body, 1, 'credits/'))


NUMBERS = {12: 'twelve', 13: 'thirteen', 14: 'fourteen', 15: 'fifteen', 16: 'sixteen', 17: 'seventeen', 18: 'eighteen', 19: 'nineteen', 20: 'twenty'}
NUMBER_WORD = NUMBERS.get(len(APPS), str(len(APPS)))


def make_index():
    promises = ''.join(f'<li><svg viewBox="0 0 24 24" aria-hidden="true">{ICON_PATHS[i]}</svg><h3>{e(t)}</h3><p>{e(d)}</p></li>'
                       for t, d, i in PROMISES)
    groups = [('Calls, texts and contacts', 'Plenty Talk is all three in one app. Or take Phone, Messages and Contacts on their own.', ['talk', 'phone', 'messages', 'contacts']),
              ('Your day', 'Plans, lists and money, kept on your phone.', ['calendar', 'notes', 'to-do', 'budget', 'clock']),
              ('Everyday tools', 'The things you reach for without thinking.', ['maps', 'weather', 'calculator', 'files', 'wallet', 'camera', 'gallery', 'voice-recorder']),
              ('Everything else', 'Email, music, food, plants, prices and more.', ['mail', 'music', 'recipes', 'warranty', 'plants', 'price-tracker'])]
    by = {a['slug']: a for a in APPS}
    listed = {x for _, _, xs in groups for x in xs}
    missing = [a['slug'] for a in APPS if a['slug'] not in listed]
    if missing:
        groups[-1][2].extend(missing)  # a new app shows up somewhere until it's given its group
    cards = ''.join(f'<div class="group"><h2 class="group-title">{e(t)}</h2><p class="group-line">{e(line)}</p></div><div class="tiles">'
                    + ''.join(app_card(by[x]) for x in xs if x in by) + '</div>' for t, line, xs in groups)
    body = f'''<section class="hero"><div class="wrap hero-in">
  <div class="hero-text">
    <p class="eyebrow">Plenty Apps</p>
    <h1>Everyday apps, one look.</h1>
    <p class="lede">{len(APPS)} apps for the things you do every day. They look and work the same, back up the same way, and can share one server at home. Take one or take them all.</p>
  </div>
  <div class="get-panel">
    <a class="btn wide" href="#install" data-fdroid="{FDROID_LINK}">Get them on F-Droid</a>
    <p>Adds the Plenty Apps repo to F-Droid, then install the ones you want. No F-Droid yet? <a href="https://f-droid.org/F-Droid.apk">Download F-Droid</a>.</p>
  </div>
</div></section>
<section id="apps" class="wrap section">
  <p class="note">Every app is in beta (versions 0.x). That means they haven’t been fully tested yet and aren’t recommended for daily use. Expect rough edges, and back up anything important.</p>
  {cards}
</section>
<section class="wrap"><div class="band">
  <img src="brand/icons/connect.svg" width="72" height="72" alt="">
  <div class="txt"><h2>Made to work together</h2>
  <p>With Plenty Connect at home, the family shares calendars, lists, contacts and recipes, and each person's own things follow them to a new phone. Without it, two phones can still sync straight to each other over Wi-Fi.</p></div>
  <a class="btn" href="connect/">See Plenty Connect</a>
</div></section>
<section id="privacy" class="wrap section">
  <h2>What you can count on</h2>
  <p class="sub"><a href="privacy/">Read the privacy policy</a> · every app's SECURITY.md on GitHub says exactly how each promise is kept. All of it follows <a href="https://plentysoftware.org/standard/">the Plenty Software Standard</a>.</p>
  <ul class="promises">{promises}</ul>
</section>
<section id="install" class="wrap section">
  <h2>Install</h2>
  {install_block()}
</section>
<section class="wrap section">
  <h2>Good to know</h2>
  <div class="faq">
  <details><summary>Android won't let me make Plenty Talk, Phone or Messages my default app</summary><p>On Android 15 and newer, apps that didn't come from a big app store need one extra step first: open Settings, Apps, the app, the ⋮ menu at the top, then Allow restricted settings. After that, pick it under Settings, Apps, Default apps.</p></details>
  <details><summary>Do I need Plenty Connect?</summary><p>No. Every app works fully without it. Plenty Connect is for households that want their phones to sync and back up to a server at home. Two phones of your own can also stay in step with no server at all: Settings, Plenty Connect, Other ways to sync.</p></details>
  <details><summary>Where is my data?</summary><p>On your phone. If you join a Plenty Connect server, a copy is kept there too, encrypted. Nothing goes to Plenty Apps or anyone else, and you can move your data to a folder or another phone at any time.</p></details>
  <details><summary>I had the apps before December 2026. Why do they show up twice?</summary><p>The apps moved to Plenty Software, so each one has a new app ID (org.plentysoftware, it was family.plenty) and Android sees it as a new app. Install the new one, move your things across (each app's Settings, Your data, or join Plenty Connect again), then uninstall the old one. If you used F-Droid, remove the old repo and add this one: the fingerprint is the same.</p></details>
  <details><summary>Which phones does it work on?</summary><p>Android 8 and newer. iPhone versions may come later.</p></details>
  <details><summary>Where do I report a problem or an idea?</summary><p>In any app: Settings, Send feedback, then email Plenty Software (no account needed) or report it on GitHub. Each app's page here links to its GitHub issues too.</p></details>
  </div>
</section>'''
    write('site/index.html', page('Plenty Apps: free, private, open-source Android apps',
                                  'A family of free, open-source, local-first Android apps: ' +
                                  ', '.join(x['name'].replace('Plenty ', '') for x in APPS[:-1]) + ' and ' +
                                  APPS[-1]['name'].replace('Plenty ', '') + '. No ads, no account, no tracking.', body))


def md(t):
    """help.py's answers to HTML: paragraphs, **bold**, `code` and [links](...)."""
    def inline(x):
        x = e(x)
        x = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', x)
        x = re.sub(r'`(.+?)`', r'<code>\1</code>', x)
        return re.sub(r'\[(.+?)\]\((.+?)\)', r'<a href="\2">\1</a>', x)
    out = []
    for para in t.split('\n\n'):
        if para.startswith('- '):   # a list
            out.append('<ul>' + ''.join(f'<li>{inline(x[2:])}</li>' for x in para.split('\n')) + '</ul>')
        else:
            out.append(f'<p>{inline(para)}</p>')
    return ''.join(out)


def qa_html(items):
    return '<div class="qas">' + ''.join(f'<details class="qa"><summary>{e(q)}</summary>{md(a[:1].upper() + a[1:])}</details>'
                                         for q, a in items) + '</div>'


def make_help():
    """One page with the questions every Plenty app shares, and links to each app's own."""
    groups = ''.join(f'<h2 id="{re.sub(r"[^a-z]+", "-", g.lower()).strip("-")}">{e(g)}</h2>{qa_html(items)}' for g, items in COMMON)
    apps = ''.join(f'<li><a href="../{a["slug"]}/#help">{e(a["name"])}</a></li>' for a in APPS)
    body = f'''<section class="wrap section narrow">
  <p class="eyebrow">Help</p><h1>Questions and answers</h1>
  <p class="intro">Every Plenty app works the same way where it can: the same settings, the same backups, the same sharing. Learn it once here. Each app's page has its own questions too.</p>
  <ul class="apps-inline">{apps}<li><a href="../connect/#help">Plenty Connect</a></li></ul>
  {groups}
  <h2 id="connect">Running Plenty Connect</h2>
  <p>The <a href="{CONNECT_GUIDE}">Plenty Connect guide</a> covers everything step by step: setting it up, people and admins, passphrases, phones, sharing, backups, updates, Home Assistant, getting to it away from home and fixing problems.</p>
  {qa_html(CONNECT_FAQ)}
  <h2>Still stuck?</h2>
  <p>Open an issue on the app's GitHub page (Issues, New issue): say what you did, what you expected and what happened, with the app and Android versions. Or email <a href="mailto:support@plentysoftware.org">support@plentysoftware.org</a>.</p>
</section>'''
    write('site/help/index.html', page('Help · Plenty Apps', 'Questions and answers for every Plenty app and Plenty Connect.', body, 1, 'help/'))


def family_row(a):
    """What every Plenty app has, under the app's own features."""
    items = [] if a.get('no_connect') else [
        ('Plenty Connect', 'Sync and back up with your household server, joined by scanning its QR code, over an encrypted link.'),
        ('Sync with your other phone', 'Two phones paired once by QR code stay in step over Wi-Fi, encrypted, or through a folder. No server needed.')]
    if a.get('no_pair'):  # nothing to pair: it works only through the household's server
        items = [x for x in items if x[0] != 'Sync with your other phone']
    items += [
        ('Your data', 'Choose what to export or import, with a tick box for each part, or move everything to a new phone by QR code.'),
        ('Make it yours', 'Its own colours or the family’s, any colour from a wheel, corners, spacing, light, dark or true black, '
                          'Format for units and dates, and full Accessibility settings.'),
        ('Privacy and security', 'App lock with your fingerprint, a PIN or a pattern, Hide from screenshots, and a Permissions page '
                                 'that says what each permission is for.'),
        ('Send feedback', 'Email Plenty Software (no account needed) or report it on GitHub, from Settings.')]
    own = {t for t, _ in own_features(a)}
    items = [x for x in items if x[0] not in own]   # the app already says it in its own words
    return '<ul class="features also">' + ''.join(f'<li><h3>{e(t)}</h3><p>{e(d)}</p></li>' for t, d in items) + '</ul>'


def make_app_page(a, connect=False):
    feats = ''.join(f'<li><h3>{e(t)}</h3><p>{e(d)}</p></li>' for t, d in own_features(a))
    key = 'connect' if connect else a['id']
    src = a.get('source', a['repo'])
    credits = '<h2 id="credits">Thank you</h2>' + credits_html(a)
    shared = ''
    if a.get('source'):
        shared = (f'<p>{e(a["name"])} is built from the same code as <a href="../talk/">Plenty Talk</a> '
                  f'(<a href="{GH}/{src}">plenty-talk on GitHub</a>). Its releases and issues live at '
                  f'<a href="{GH}/{a["repo"]}">{a["repo"]}</a>.</p>')
    default = ''
    if a.get('default_app'):
        default = ('<div class="note"><b>Making it your default app.</b> On Android 15 and newer: Settings, Apps, '
                   f'{e(a["name"])}, the ⋮ menu, Allow restricted settings. Then choose it under Default apps.</div>')
    if connect:
        get = f'''<h2>Run it</h2>
<p>Plenty Connect runs in Docker. Add this to Dockge, Portainer or a <code>compose.yaml</code> and start it:</p>
<pre><code>services:
  plenty-connect:
    image: ghcr.io/plentysoftware/plenty-connect:latest
    restart: unless-stopped
    ports:
      - "8787:8787"
    environment:
      TZ: Australia/Brisbane
    volumes:
      - ./data:/data</code></pre>
<p>Open <code>http://your-server:8787</code>, set up your household and passphrase, then scan the QR code from any Plenty app (Settings, Plenty Connect). Keep <code>data/keys.json</code> safe: without it the data can't be read.</p>
<p>To update, pull the newest image and restart it (in Dockge: Update), or add the small updater and update in a tap. Everything else, from people and admins to getting to it away from home, is in the <a href="{CONNECT_GUIDE}">Plenty Connect guide</a>.</p>'''
    else:
        get = '<h2>Install</h2>' + install_block(a['name'], a['repo'], a)
    extra = f'<p class="note">{e(a["extra_note"])}</p>' if a.get('extra_note') else ''
    body = f'''<section class="app-hero" style="--app:{a["colour"]}"><div class="wrap app-hero-in">
  <div class="hero-text">
  <p class="back"><a href="../#apps">← All Plenty Apps</a></p>
  <div class="name-row">{icon_svg(a.get("icon_file", a["slug"]), 88)}<div><p class="eyebrow">Version {ver(key)} · beta</p><h1>{e(a["name"])}</h1></div></div>
  <p class="lede">{e(a["tagline"])}</p>
  {get_buttons(a) if not connect else '<div class="cta"><a class="btn" href="#install">Run it</a><a class="gh-link" href="' + SITE + '/#install">Get the phone app (F-Droid)</a><a class="gh-link" href="' + GH + '/' + a["repo"] + '">GitHub</a></div>'}
  <p class="jump"><a href="#features">What it does</a> · <a href="#install">{"Get it" if not connect else "Run it"}</a> · <a href="#help">Help</a> · <a href="#privacy">Privacy</a> · <a href="{GH}/{a["repo"]}/releases">What's new</a> · <a href="{GH}/{a["repo"]}/issues">Report a problem</a> · <a href="{GH}/{a.get("source", a["repo"])}">Source code</a></p>
  </div>
  {hero_shots(a)}
</div></section>
{gallery(a)}
<section class="wrap section narrow">
  <p class="intro">{e(a["intro"])}</p>
  {shared}
  <ul class="features" id="features">{feats}</ul>
  {"" if connect or a.get("standalone") else '<h2 class="like">Like every Plenty app</h2>' + family_row(a)}
  {extra}
  {default}
  <div id="install">{get}</div>
  <h2 id="privacy">Privacy</h2>
  {md(a['privacy']) if a.get('privacy') else '<p>No ads, no account, no analytics, no tracking. Your data stays on your phone' + (", and on your own server" if connect else ("" if a.get("standalone") else ", and on your own Plenty Connect server if you join one")) + '.</p>'}
  <h2 id="help">Help</h2>
  {('<p>The <a href="' + CONNECT_GUIDE + '">Plenty Connect guide</a> covers everything step by step. The usual questions:</p>' + qa_html(CONNECT_FAQ)) if connect else qa_html(FAQ.get(a['slug'], []))}
  <p>{'' if connect or a.get('standalone') else 'Settings, backups, moving phones, sharing and Plenty Connect work the same in every app: see <a href="../help/">the help page</a>. '}<a href="{GH}/{a["repo"]}/issues">Report a problem or share an idea</a> · <a href="{GH}/{src}">Source code</a> · <a href="{GH}/{a["repo"]}/releases">What's new</a></p>
  {credits}
  <p class="fine">Free software under the {"GPL-3.0 or later" if a.get("licence") == "GPL-3.0-or-later" else "GPL-3.0"}.</p>
  <p><a href="../#apps">← All Plenty apps</a></p>
</section>'''
    write(f'site/{a["slug"]}/index.html',
          page(f'{a["name"]}: {a["tagline"].rstrip(".")} · Plenty Apps', a['summary'], body, 1, a['slug'] + '/'))


CSS = open(os.path.join(ROOT, 'tools', 'site.css')).read()
FDROID_JS = """// Android phones get the link that opens F-Droid; anywhere else the button goes to the QR code to scan with a phone.
if (/Android/i.test(navigator.userAgent)) for (const a of document.querySelectorAll("a[data-fdroid]")) a.href = a.dataset.fdroid;
"""
import hashlib  # noqa: E402
CSS_V = hashlib.sha256(CSS.encode()).hexdigest()[:8]  # changes the stylesheet's address whenever it changes



def make_privacy():
    body = f'''<section class="app-hero" style="--app:#0F1F3A"><div class="wrap app-hero-in">
  <img src="../brand/plenty-apps-icon.svg" width="120" height="120" alt="">
  <div><p class="eyebrow">Plenty Apps</p><h1>Privacy policy</h1><p class="lede">Short, because there's very little to say: we don't collect anything.</p></div>
</div></section>
<section class="wrap section narrow">
  <h2>What we collect</h2>
  <p>Nothing. The Plenty apps have no accounts, no ads, no analytics, no crash reporting and no tracking of any kind. They never send anything to Plenty Apps, and we have no servers that could receive it.</p>
  <h2>Where your data is</h2>
  <p>On your phone, in each app's private storage, which other apps can't read. Android's cloud backup and phone-to-phone copy are switched off for the apps, so your data doesn't end up in Google's cloud by accident.</p>
  <h2>When it leaves your phone</h2>
  <p>Only when you send it, and only to where you choose:</p>
  <ul>
    <li><b>Your own Plenty Connect server</b>, if you join one: every request is signed with a key that never leaves your phone, and everything is encrypted to your server's key, which the phone checks against the QR code. The server keeps it encrypted on its disk. Whoever runs the server (your household) can see what's shared with it. Photos and videos someone sends you go straight into Pictures › Shared with me on your phone, and the server keeps them only until your phone has them.</li>
    <li><b>Accounts you add</b> (DAVx⁵, Google and so on) sync through those apps, under their own policies.</li>
    <li><b>Another phone</b>, when you use Share with someone or Move to a new phone: by QR code, or directly over your Wi-Fi with a one-time key, or through an app you pick from the share menu.</li>
    <li><b>Your other phone</b>, if you pair two of your phones (Settings, Plenty Connect, Other ways to sync): straight from phone to phone over your Wi-Fi, encrypted with keys only those two phones have, or through a folder you pick, locked with a password. Plenty Mail only ever sends its locked settings backup this way, never your mail or passwords.</li>
    <li><b>Calendar links</b> you subscribe to are fetched from where they're hosted. <b>Plenty Maps</b> downloads maps from the CoMaps map servers; they see your address on the internet and which map you asked for, nothing else.</li>
    <li><b>Services an app is for.</b> <b>Plenty Weather</b> asks the Bureau of Meteorology and Open-Meteo (or your own Open-Meteo server) for the forecast of the places you look at. <b>Plenty Mail</b> talks to your own mail servers, and when you add an account, looks up the part after the @ in Thunderbird's public list of mail providers; if the phone has joined Plenty Connect, it keeps a backup of its settings there, locked with your passphrase on the phone (never your mail or passwords). <b>Plenty Music</b> talks to your own music server, to MusicBrainz, Cover Art Archive, LRCLIB and Odesli for song details, covers and lyrics, and, only while Listen is listening, sends Shazam a short fingerprint of the sound (never the recording); <b>Plenty Recipes</b> to a recipe page you import from, <b>Plenty Warranty</b> to your Warracker server if you bring warranties across from it, and to a shop's page you give Find my product (and its picture), the way a browser would, and <b>Plenty Plants</b> to the sources you leave on (Pl@ntNet with your own key, Open-Meteo for each home's weather, Wikipedia and GBIF for plant names and care notes, and an AI service you bring yourself), each of which stays off until you switch it on. <b>Plenty Voice Recorder</b> downloads a transcription model from FUTO only when you tap one (transcription itself happens on the phone). <b>Plenty Calculator</b> fetches public currency rates from Frankfurter, only once you turn currency on. <b>Plenty Clock</b> asks Open-Meteo for the morning read-out's weather (only the place you chose), and talks to your Home Assistant if you connect it. They see your address on the internet and what was asked for, nothing else.</li>
  </ul>
  <h2>Permissions</h2>
  <p>Each app asks only for what it needs (contacts for Contacts, the phone for Phone, location for Maps and Weather, photos for Gallery, the camera for Plants, Camera and Budget (to scan receipts), the microphone for Voice Recorder), and explains why when it asks. Every app's Settings, Permissions page lists each one, what it's for and whether it's allowed. You can take any permission away in Android's settings.</p>
  <h2>Children</h2>
  <p>The apps collect nothing from anyone, children included.</p>
  <h2>Changes</h2>
  <p>If this ever changes, it will change here first, and in the open on GitHub, where you can see every change to the apps' code.</p>
  <h2>Questions</h2>
  <p>Ask on <a href="{GH}/plenty-fdroid/issues">GitHub</a>. To report a security problem privately, see each app's SECURITY.md.</p>
  <p class="fine">Last updated 16 December 2026.</p>
  <p><a href="../">← Plenty Apps</a></p>
</section>'''
    write('site/privacy/index.html', page('Privacy policy · Plenty Apps', 'The Plenty Apps privacy policy: we collect nothing.', body, 1, 'privacy/'))


def make_site():
    """The pages themselves are built into plentysoftware.org/apps/ (its tools/make_apps.py uses the functions above).
    This leaves site/ with the app pictures it reads, and a page at each old address here that sends people there."""
    for old in ['site.css', 'fdroid.js', 'a11y.js', 'fdroid-qr.svg']:
        if os.path.exists(os.path.join(ROOT, 'site', old)):
            os.remove(os.path.join(ROOT, 'site', old))
    for old in ['fonts', 'brand']:
        shutil.rmtree(os.path.join(ROOT, 'site', old), ignore_errors=True)
    for path in [''] + [a['slug'] + '/' for a in APPS] + ['connect/', 'privacy/', 'credits/', 'help/']:
        write(f'site/{path}index.html', moved(path))
    write('site/404.html', moved(''))
    write('site/.nojekyll', '')


def moved(path):
    url = f'{SITE}/{path}'
    return f'''<!doctype html>
<html lang="en-AU"><head><meta charset="utf-8"><title>Plenty Apps has moved</title>
<meta name="robots" content="noindex"><link rel="canonical" href="{url}">
<meta http-equiv="refresh" content="0; url={url}">
<script>location.replace("{url}" + location.hash)</script></head>
<body><p>Plenty Apps has moved to <a href="{url}">{url.replace('https://', '')}</a>. The F-Droid repo hasn't moved: keep using it as it is.</p></body></html>
'''


if __name__ == '__main__':
    os.makedirs(os.path.join(ROOT, 'site'), exist_ok=True)
    make_brand()
    make_metadata()
    make_site()
    print('done')
