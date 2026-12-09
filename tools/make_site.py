#!/usr/bin/env python3
"""Builds the Plenty Apps brand files, website, and F-Droid metadata from brand.py and apps.py.

    python3 tools/make_site.py            # writes brand/, site/, metadata/ and repo-icon.png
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
               f'S.browser_fallback_url=https%3A%2F%2Fapps.plentysoftware.org%2F%23install;end')
VERSIONS = {'org.plentysoftware.talk': '0.2.0', 'org.plentysoftware.phone': '0.2.0', 'org.plentysoftware.messages': '0.2.0',
            'org.plentysoftware.contacts': '0.2.0', 'org.plentysoftware.calendar': '0.2.0', 'org.plentysoftware.notes': '0.2.0',
            'org.plentysoftware.todo': '0.2.0', 'org.plentysoftware.maps': '0.2.1', 'connect': '0.2.1'}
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
    return brand.svg(design if slug in ('connect', 'plants', 'camera', 'budget') else brand.breathe(design), size, name)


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
        lines += ['', 'Built on ' + (ns[0] if len(ns) == 1 else ', '.join(ns[:-1]) + ' and ' + ns[-1]) + '. Thank you to everyone who made them.']
    if a.get('built_with'):
        lines += ['', 'Also uses ' + ', '.join(x[0] + re.sub(r'\[(.+?)\]\(.+?\)', r'\1', x[3] if len(x) > 3 else '') for x in a['built_with']) + '. Every library and its licence: ' + SITE + '/credits/']
    lines += ['', 'Part of Plenty Apps: ' + SITE + '/']
    return '\n'.join('  ' + l if l else '' for l in lines)


# The Plenty Connect phone app, in the F-Droid repo like the others (the server itself is a Docker image).
CONNECT_APP = dict(CONNECT, id='org.plentysoftware.connect', category='Connectivity', licence='GPL-3.0-only', credits=[COMMONS],
                   summary='Join every Plenty app to your household server, and run it',
                   intro='The phone side of Plenty Connect, your household\'s own server. Join it once and every '
                         'Plenty app on the phone joins with it. Admins can run the whole server from here, and sign '
                         'in to its web page by scanning a code.')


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


def page(title, desc, body, depth=0, path=''):
    up = '../' * depth
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE}/brand/plenty-apps-icon-512.png">
<meta property="og:url" content="{SITE}/{path}">
<meta name="theme-color" content="#0F1F3A">
<link rel="icon" href="{up}brand/plenty-apps-icon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{up}brand/plenty-apps-icon-512.png">
<link rel="stylesheet" href="{up}site.css?v={CSS_V}">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap bar">
  <a class="brand" href="https://plentysoftware.org/" aria-label="Plenty Software home"><img src="{up}brand/plenty-apps-icon.svg" alt="" width="36" height="36"><span><b>Plenty</b> Software</span></a>
  <nav aria-label="Main"><a href="{up}#apps">Apps</a><a href="{up}#install">Install</a><a href="{up}connect/">Plenty Connect</a><a href="{up}help/">Help</a><a href="{up}privacy/">Privacy</a><a href="{up}credits/">Credits</a><a href="{GH}">GitHub</a></nav>
</div></header>
<main id="main">
{body}
</main>
<footer class="foot"><div class="wrap">
  <div class="foot-brand"><img src="{up}brand/plenty-apps-icon.svg" alt="" width="32" height="32"><span><b>Plenty</b> Software</span></div>
  <p>Free, open-source, local-first apps for your household. GPL-3.0. No ads, no account, no tracking, and this site has no cookies, analytics or outside fonts either.</p>
  <p class="small">Built on the work of many open-source projects, from the <a href="https://github.com/FossifyOrg">Fossify</a> apps on. Every one is named, with its licence, on the <a href="{up}credits/">credits page</a>. Thank you.</p>
  <p class="small">Plenty Apps is made by <a href="https://plentysoftware.org/">Plenty Software</a> in Australia · <a href="mailto:support@plentysoftware.org">support@plentysoftware.org</a></p>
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


def gallery(a, up=''):
    """A row of small phone pictures on the app's own page, swiped sideways; tap one for the full size."""
    shots = shots_of(a['slug'])
    if not shots:
        return ''
    # the size is in the tag too, so a phone with an old copy of site.css still shows them small
    imgs = ''.join(f'<figure><a href="{up}{s["src"]}"><img src="{up}{s["src"]}" width="200" height="{round(s["h"] * 200 / s["w"])}" '
                   f'alt="{e(s["alt"])}" loading="lazy"></a></figure>' for s in shots)
    return (f'<section class="gallery" aria-label="Pictures of {e(a["name"])}"><div class="wrap">'
            f'<div class="strip">{imgs}</div><p class="hint">Swipe for more · tap a picture to see it full size</p></div></section>')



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
    out += ('<p class="fine">And the libraries in every Plenty app (Android Jetpack, Material Components, Glide, ZXing and more): '
            '<a href="../credits/">every one, with its licence</a>.</p>')
    return out


def install_block(name='the apps', repo=None, app=None):
    gh = f'{GH}/{repo}/releases' if repo else f'{GH}/plentysoftware'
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
    # the official F-Droid badge (F-Droid's own artwork), and GitHub as a plain link for people who install by hand
    return (f'<div class="badges"><a href="#install" data-fdroid="{FDROID_LINK}"><img src="../brand/badges/fdroid.svg" height="58" '
            'alt="Get it on F-Droid"></a>'
            f'<a class="gh-link" href="{GH}/{a["repo"]}">Source and releases on GitHub</a></div>'
            '<p class="get-fdroid">No F-Droid yet? <a href="https://f-droid.org/F-Droid.apk">Download F-Droid</a> first.</p>')


def app_card(a):
    return f'''<a class="card" href="{a["slug"]}/">
  {icon_svg(a.get("icon_file", a["slug"]), 64)}
  <div><h3>{e(a["name"])}</h3><p>{e(a["tagline"])}</p><span class="ver">Version {ver(a.get("id", "connect"))}</span></div>
</a>'''


def look_inside():
    tiles = []
    for a in APPS:
        sh = shots_of(a['slug'])
        if sh:
            tiles.append(f'<a class="peek" href="{a["slug"]}/"><img src="{a["slug"]}/{sh[0]["src"]}" width="{sh[0]["w"]}" height="{sh[0]["h"]}" alt="{e(sh[0]["alt"])}" loading="lazy"><span>{e(a["name"])}</span></a>')
    if len(tiles) < 3:
        return ''
    return ('<section class="section look"><div class="wrap"><h2>A look inside</h2><p class="note" style="background:transparent;padding:0">'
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
        built_on = ('<p>Built on ' + ', '.join(ps) + '.</p>') if ps else ''
        names = a['name'] + (' (and Plenty Phone, Messages and Contacts)' if a['slug'] == 'talk' else '')
        per += f'<div class="credit"><h3><a href="../{a["slug"]}/">{e(names)}</a></h3>{built_on}{libs(a["built_with"]) if a.get("built_with") else "<p class=\"fine\">Only the libraries every Plenty app uses.</p>"}</div>'
    body = f'''<section class="app-hero" style="--app:#0B6E4F"><div class="wrap app-hero-in">
  <img src="../brand/plenty-apps-icon.svg" width="120" height="120" alt="">
  <div><p class="eyebrow">Plenty Apps</p><h1>Credits</h1><p class="lede">Plenty Apps stand on the shoulders of a lot of generous people. Here is every project the apps are built on and with, and its licence.</p></div>
</div></section>
<section class="wrap section narrow">
  <h2>In every Plenty app</h2>
  <p>The shared code, <a href="{GH}/plenty-apps">plenty-apps</a>, started as a fork of Fossify Commons. Thank you to the Fossify team and everyone who worked on Simple Mobile Tools before them.</p>
  {libs(SHARED_BUILT_WITH)}
  <h2>App by app</h2>
  <div class="credits-grid">{per}</div>
  <p class="fine">Each app's full list of libraries and versions is in its source code on GitHub (gradle/libs.versions.toml). Spotted something missing? <a href="{GH}/plenty-fdroid/issues">Tell us</a>.</p>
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
              ('Everyday tools', 'The things you reach for without thinking.', ['maps', 'weather', 'calculator', 'files', 'wallet', 'camera', 'voice-recorder']),
              ('Everything else', 'Email, photos, music, food and more.', ['mail', 'gallery', 'music', 'recipes', 'warranty', 'plants'])]
    by = {a['slug']: a for a in APPS}
    listed = {x for _, _, xs in groups for x in xs}
    missing = [a['slug'] for a in APPS if a['slug'] not in listed]
    if missing:
        groups[-1][2].extend(missing)  # a new app shows up somewhere until it's given its group
    cards = ''.join(f'<h3 class="group-title">{e(t)}</h3><p class="note group-line">{e(line)}</p><div class="cards">'
                    + ''.join(app_card(by[x]) for x in xs if x in by) + '</div>' for t, line, xs in groups)
    body = f'''<section class="hero"><div class="wrap hero-in">
  <div>
    <p class="eyebrow">Free · Open source · No ads · No account</p>
    <h1>Apps that stay yours.</h1>
    <p class="lede">Calendar, notes, calls, maps and more. Every app looks the same and keeps its settings in the same place, so once you know one, you know them all. Use one, or all of them together.</p>
    <div class="cta"><a class="btn" href="#install" data-fdroid="{FDROID_LINK}">Get them on F-Droid</a><a class="btn ghost" href="https://github.com/plentysoftware">GitHub</a></div>
    <p class="get-fdroid">No F-Droid yet? <a href="https://f-droid.org/F-Droid.apk">Download F-Droid</a> first.</p>
  </div>
  <img class="hero-logo" src="brand/plenty-apps-icon.svg" alt="The Plenty Apps logo: a branching tree inside a shield" width="280" height="280">
</div></section>
<section id="privacy" class="wrap section">
  <h2>What you can count on</h2>
  <p class="note" style="background:transparent;padding:0"><a href="privacy/">Read the privacy policy</a> · every app's SECURITY.md on GitHub says exactly how each promise is kept.</p>
  <ul class="promises">{promises}</ul>
</section>
<section id="apps" class="wrap section">
  <h2>The apps</h2>
  <p class="note">Every app is in beta (versions 0.x). They work and people use them every day, but expect the odd rough edge, and back up anything important.</p>
  {cards}
</section>
<section class="band"><div class="wrap band-in">
  <img src="brand/icons/connect.svg" width="88" height="88" alt="">
  <div><h2>Plenty Connect: your household's own server</h2>
  <p>Every app works fully on its own. Add Plenty Connect on a NAS, mini PC or old laptop, and the whole household syncs, shares and backs up through a server you own, encrypted, with no cloud in the middle.</p>
  <a class="btn light" href="connect/">About Plenty Connect</a></div>
</div></section>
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
  {icon_svg(a.get("icon_file", a["slug"]), 132)}
  <div><p class="eyebrow">Plenty Apps · version {ver(key)} (beta)</p><h1>{e(a["name"])}</h1><p class="lede">{e(a["tagline"])}</p>
  {get_buttons(a) if not connect else '<div class="cta"><a class="btn light" href="#install">Run it</a><a class="btn ghost-light" href="' + SITE + '/#install">Get the phone app (F-Droid)</a><a class="btn ghost-light" href="' + GH + '/' + a["repo"] + '">GitHub</a></div>'}
  <p class="jump"><a href="#features">What it does</a> · <a href="#install">{"Get it" if not connect else "Run it"}</a> · <a href="#help">Help</a> · <a href="#privacy">Privacy</a> · <a href="{GH}/{a["repo"]}/releases">What's new</a> · <a href="{GH}/{a["repo"]}/issues">Report a problem</a> · <a href="{GH}/{a.get("source", a["repo"])}">Source code</a></p></div>
</div></section>
{gallery(a)}
<section class="wrap section narrow">
  <p class="intro">{e(a["intro"])}</p>
  {shared}
  <ul class="features" id="features">{feats}</ul>
  {"" if connect or a.get("standalone") else family_row(a)}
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


CSS = '''
:root{--navy:#0F1F3A;--green:#0B6E4F;--mint:#3DDC97;--bg:#F6F8F7;--card:#FFFFFF;--ink:#0F1F3A;--muted:#4A5A70;--line:#E1E7E4;--radius:20px;
font-family:Inter,"Segoe UI",Roboto,system-ui,-apple-system,Helvetica,Arial,sans-serif;color:var(--ink);background:var(--bg)}
@media (prefers-color-scheme:dark){:root{--bg:#0B1220;--card:#121C2E;--ink:#E8EEF4;--muted:#A9B6C6;--line:#22304A}}
*{box-sizing:border-box}body{margin:0;line-height:1.55;font-size:17px}img,svg{max-width:100%}
a{color:var(--green)}@media (prefers-color-scheme:dark){a{color:var(--mint)}}
.wrap{max-width:1120px;margin:0 auto;padding:0 24px}.narrow{max-width:820px}
.skip{position:absolute;left:-999px}.skip:focus{left:12px;top:12px;background:#fff;padding:8px 12px;z-index:9}
.top{background:var(--navy);color:#fff;position:sticky;top:0;z-index:5}.bar{display:flex;align-items:center;justify-content:space-between;gap:16px;min-height:64px;flex-wrap:wrap}
.brand{display:flex;align-items:center;gap:10px;color:#fff;text-decoration:none;font-size:21px}.brand b{font-weight:700}
.top nav{display:flex;gap:18px;flex-wrap:wrap}.top nav a{color:#DCE6F0;text-decoration:none;font-size:15px;padding:6px 0}.top nav a:hover{color:#fff;text-decoration:underline}
.hero{background:linear-gradient(160deg,#0F1F3A 0%,#13305A 60%,#0B6E4F 140%);color:#fff;padding:72px 0}
.hero-in{display:grid;grid-template-columns:1.4fr 1fr;gap:40px;align-items:center}.hero-logo{justify-self:center;filter:drop-shadow(0 18px 40px rgba(0,0,0,.35));border-radius:64px}
.eyebrow{text-transform:uppercase;letter-spacing:.08em;font-size:13px;font-weight:600;opacity:.85;margin:0 0 10px}
h1{font-size:clamp(38px,6vw,62px);line-height:1.05;letter-spacing:-.02em;margin:0 0 16px}
h2{font-size:30px;letter-spacing:-.01em;margin:0 0 18px}h3{font-size:18px;margin:0 0 4px}
.lede{font-size:20px;max-width:620px;opacity:.92;margin:0 0 26px}
.cta{display:flex;gap:12px;flex-wrap:wrap}
.btn{display:inline-block;background:var(--green);color:#fff;text-decoration:none;font-weight:600;padding:12px 22px;border-radius:999px;border:2px solid var(--green)}
.btn:hover{filter:brightness(1.1)}.btn.ghost{background:transparent;color:var(--green)}
.hero .btn.ghost,.btn.ghost-light{background:transparent;color:#fff;border-color:rgba(255,255,255,.7)}
.btn.light{background:#fff;color:var(--navy);border-color:#fff}
.group-title{margin:28px 0 4px;font-size:22px}.group-line{margin:0 0 12px;background:transparent;padding:0}
.gh-link{color:#fff;font-weight:700;text-decoration:underline;font-size:16px}
.get-fdroid{margin:10px 0 0;font-size:15px}.app-hero .get-fdroid,.hero .get-fdroid{color:rgba(255,255,255,.88)}.get-fdroid a{color:inherit;text-decoration:underline;font-weight:700}
@media (prefers-color-scheme:dark){.btn.ghost{color:var(--mint);border-color:var(--mint)}}
.section{padding:64px 24px}
.promises{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
.promises li,.card,.features li,.install .fdroid,.others li,.faq details{background:var(--card);border:1px solid var(--line);border-radius:var(--radius);padding:22px}
.promises svg{width:34px;height:34px;fill:none;stroke:var(--green);stroke-width:2;stroke-linecap:round;stroke-linejoin:round;margin-bottom:8px}
@media (prefers-color-scheme:dark){.promises svg{stroke:var(--mint)}}
.promises p,.card p,.features p,.others p{margin:0;color:var(--muted);font-size:15.5px}
.cards{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.card{display:flex;gap:16px;align-items:flex-start;text-decoration:none;color:inherit;transition:transform .15s,box-shadow .15s}
.card:hover{transform:translateY(-2px);box-shadow:0 10px 24px rgba(15,31,58,.10)}.card svg{flex:none;border-radius:16px}
.ver{display:inline-block;margin-top:8px;font-size:13px;color:var(--muted);background:var(--bg);border-radius:999px;padding:2px 10px}
[id]{scroll-margin-top:84px}
.origins{display:flex;flex-wrap:wrap;gap:8px;list-style:none;padding:0;margin:6px 0 12px}.origins li a{display:inline-block;background:var(--card);border:1px solid var(--line);border-radius:999px;padding:6px 14px;text-decoration:none;font-weight:600;font-size:15px}.libs-more .libs{margin:10px 0}
.qas{margin:8px 0 18px}.qa{background:var(--card);border:1px solid var(--line);border-radius:14px;margin:8px 0;padding:0 16px}
.qa summary{cursor:pointer;font-weight:650;padding:13px 0;list-style-position:inside}.qa[open] summary{border-bottom:1px solid var(--line)}
.qa p{margin:10px 0}.qa code{font-size:.92em}.apps-inline{display:flex;flex-wrap:wrap;gap:8px 16px;padding:0;list-style:none;margin:0 0 8px}
.note{background:#FFF7E0;color:#4A3B00;border-radius:14px;padding:12px 16px;font-size:15.5px;margin:0 0 20px}
@media (prefers-color-scheme:dark){.note{background:#2B2610;color:#F6E7A8}}
.band{background:var(--navy);color:#fff}.band-in{display:flex;gap:28px;align-items:center;padding:52px 24px}.band p{opacity:.9;max-width:720px}.band svg,.band img{flex:none;border-radius:22px;box-shadow:0 0 0 3px rgba(255,255,255,.18)}
.install{display:grid;grid-template-columns:1.3fr 1fr;gap:18px}
.fdroid .qr{display:flex;gap:14px;align-items:center;margin:18px 0 6px}.fdroid .qr img{background:#fff;border-radius:12px;padding:8px}.fdroid .qr p{margin:0;color:var(--muted);font-size:15px}
.tag{font-size:12px;background:var(--mint);color:var(--navy);border-radius:999px;padding:2px 10px;vertical-align:middle;margin-left:6px}
.others{list-style:none;padding:0;margin:0;display:grid;gap:18px}.others .btn{margin-top:12px;padding:8px 16px}
code{font-family:ui-monospace,"SF Mono",Menlo,Consolas,monospace;font-size:.86em;background:var(--bg);border-radius:6px;padding:1px 5px}
.wrapcode{word-break:break-all}pre{background:#0F1F3A;color:#E8EEF4;border-radius:14px;padding:16px;overflow:auto}pre code{background:none;color:inherit}
.fine{font-size:14px;color:var(--muted)}details summary{cursor:pointer;font-weight:600}.faq{display:grid;gap:12px}.faq p{color:var(--muted);margin:10px 0 0}
.app-hero{background:linear-gradient(150deg,var(--app) 0%,var(--app) 55%,#0F1F3A 160%);color:#fff;padding:56px 0}
.app-hero-in{display:flex;gap:32px;align-items:center}.app-hero svg{flex:none;border-radius:34px;box-shadow:0 0 0 3px rgba(255,255,255,.22),0 14px 34px rgba(0,0,0,.3)}
.intro{font-size:20px}.badges{display:flex;gap:12px;flex-wrap:wrap;margin:6px 0 14px}.badges{align-items:center}.badges img{height:54px;width:auto;display:block}.badges img.obt{height:70px;margin:-8px -6px}.jump{font-size:15px;margin:0}.jump a{color:#fff;opacity:.9}.features{list-style:none;padding:0;margin:24px 0;display:grid;grid-template-columns:1fr 1fr;gap:14px}
.features.also li{background:transparent}
.foot{background:var(--navy);color:#C9D4E0;padding:40px 0;font-size:15px}.foot a{color:#fff}.foot-brand{display:flex;gap:10px;align-items:center;color:#fff;font-size:19px}.foot .small{font-size:13.5px;opacity:.85}
.gallery{background:linear-gradient(180deg,var(--app-soft,#E9EFEC) 0,var(--bg) 100%);padding:28px 0 8px}
.strip{display:flex;gap:18px;overflow-x:auto;scroll-snap-type:x mandatory;padding:6px 2px 22px;scrollbar-width:thin}
.strip figure{margin:0;flex:none;scroll-snap-align:start}.hint{margin:0 0 6px;font-size:14px;color:var(--muted,#5B6B66)}
.strip img,.peek img{width:200px;height:auto;border-radius:26px;border:6px solid #0F1F3A;box-shadow:0 14px 34px rgba(15,31,58,.22);background:#0F1F3A;display:block}
.strip.wide{max-width:none;padding:6px 24px 26px}.peek{flex:none;text-decoration:none;color:inherit;text-align:center;scroll-snap-align:start}
.peek span{display:block;margin-top:10px;font-weight:600;font-size:15px}.peek:hover img{transform:translateY(-3px);transition:transform .15s}
.look h2{margin-bottom:6px}
.libs{list-style:none;padding:0;margin:14px 0;display:grid;grid-template-columns:1fr 1fr;gap:8px}
.libs li{display:flex;justify-content:space-between;gap:12px;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:9px 14px;font-size:15px}
.libs span{color:var(--muted);font-size:13.5px;white-space:nowrap}
.credits-grid{display:grid;gap:18px}.credit{background:var(--card);border:1px solid var(--line);border-radius:var(--radius);padding:20px}.credit .libs li{background:var(--bg)}
@media (max-width:960px){.promises,.cards{grid-template-columns:1fr 1fr}.hero-in,.install{grid-template-columns:1fr}.hero-logo{width:180px;height:180px}}
@media (max-width:600px){.promises,.cards,.features,.libs{grid-template-columns:1fr}.strip img,.peek img{width:150px}.hint{display:block}.app-hero-in,.band-in{flex-direction:column;align-items:flex-start}.top nav{gap:12px}.top nav a{font-size:14px}body{font-size:16px}}
@media (prefers-reduced-motion:reduce){.card{transition:none}}
'''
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
    <li><b>Your own Plenty Connect server</b>, if you join one: every request is signed with a key that never leaves your phone, and everything is encrypted to your server's key, which the phone checks against the QR code. The server keeps it encrypted on its disk. Whoever runs the server (your household) can see what's shared with it.</li>
    <li><b>Accounts you add</b> (DAVx⁵, Google and so on) sync through those apps, under their own policies.</li>
    <li><b>Another phone</b>, when you use Share with someone or Move to a new phone: by QR code, or directly over your Wi-Fi with a one-time key, or through an app you pick from the share menu.</li>
    <li><b>Your other phone</b>, if you pair two of your phones (Settings, Plenty Connect, Other ways to sync): straight from phone to phone over your Wi-Fi, encrypted with keys only those two phones have, or through a folder you pick, locked with a password. Plenty Mail only ever sends its locked settings backup this way, never your mail or passwords.</li>
    <li><b>Calendar links</b> you subscribe to are fetched from where they're hosted. <b>Plenty Maps</b> downloads maps from the CoMaps map servers; they see your address on the internet and which map you asked for, nothing else.</li>
    <li><b>Services an app is for.</b> <b>Plenty Weather</b> asks the Bureau of Meteorology and Open-Meteo (or your own Open-Meteo server) for the forecast of the places you look at. <b>Plenty Mail</b> talks to your own mail servers, and when you add an account, looks up the part after the @ in Thunderbird's public list of mail providers; if the phone has joined Plenty Connect, it keeps a backup of its settings there, locked with your passphrase on the phone (never your mail or passwords). <b>Plenty Music</b> talks to your own music server, <b>Plenty Recipes</b> to a recipe page you import from, <b>Plenty Warranty</b> to your Warracker server if you bring warranties across from it, and to a shop's page you give Find my product (and its picture), the way a browser would, and <b>Plenty Plants</b> to the sources you leave on (Pl@ntNet with your own key, Open-Meteo for each home's weather, Wikipedia and GBIF for plant names and care notes), each of which stays off until you switch it on. <b>Plenty Voice Recorder</b> downloads a transcription model from FUTO only when you tap one (transcription itself happens on the phone). <b>Plenty Calculator</b> fetches public currency rates from Frankfurter, only once you turn currency on. <b>Plenty Clock</b> asks Open-Meteo for the morning read-out's weather (only the place you chose), and talks to your Home Assistant if you connect it. They see your address on the internet and what was asked for, nothing else.</li>
  </ul>
  <h2>Permissions</h2>
  <p>Each app asks only for what it needs (contacts for Contacts, the phone for Phone, location for Maps and Weather, photos for Gallery, the camera for Plants, Camera and Budget (to scan receipts), the microphone for Voice Recorder), and explains why when it asks. Every app's Settings, Permissions page lists each one, what it's for and whether it's allowed. You can take any permission away in Android's settings.</p>
  <h2>Children</h2>
  <p>The apps collect nothing from anyone, children included.</p>
  <h2>Changes</h2>
  <p>If this ever changes, it will change here first, and in the open on GitHub, where you can see every change to the apps' code.</p>
  <h2>Questions</h2>
  <p>Ask on <a href="{GH}/plenty-fdroid/issues">GitHub</a>. To report a security problem privately, see each app's SECURITY.md.</p>
  <p class="fine">Last updated 6 December 2026.</p>
  <p><a href="../">← Plenty Apps</a></p>
</section>'''
    write('site/privacy/index.html', page('Privacy policy · Plenty Apps', 'The Plenty Apps privacy policy: we collect nothing.', body, 1, 'privacy/'))


def make_site():
    import qrcode
    import qrcode.image.svg
    img = qrcode.make(f'fdroidrepos://{REPO_URL.split("://")[1]}?fingerprint={REPO_FP}', image_factory=qrcode.image.svg.SvgPathFillImage, box_size=10, border=2)
    img.save(os.path.join(ROOT, 'site/fdroid-qr.svg'))
    write('site/site.css', CSS.strip() + '\n')
    write('site/fdroid.js', FDROID_JS)
    make_index()
    for a in APPS:
        make_app_page(a)
    make_app_page(CONNECT, connect=True)
    make_privacy()
    make_credits()
    make_help()
    shutil.copytree(os.path.join(ROOT, 'brand'), os.path.join(ROOT, 'site/brand'), dirs_exist_ok=True)
    write('site/.nojekyll', '')


if __name__ == '__main__':
    os.makedirs(os.path.join(ROOT, 'site'), exist_ok=True)
    make_brand()
    make_metadata()
    make_site()
    print('done')
