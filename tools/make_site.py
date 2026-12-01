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
from apps import APPS, CONNECT, PROMISES, REPO_URL, REPO_FP, REPO_FP_COLONS, APP_FP, SITE, GH  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAPS_ICON = os.path.join(ROOT, 'brand', 'icons', 'maps.svg')   # Declan's original Plenty Maps icon, kept as is
ADD_LINK = f'{REPO_URL}?fingerprint={REPO_FP}'
FDROID_LINK = f'fdroidrepos://{REPO_URL.split("://")[1]}?fingerprint={REPO_FP}'
VERSIONS = {'family.plenty.talk': '0.2.0', 'family.plenty.phone': '0.2.0', 'family.plenty.messages': '0.2.0',
            'family.plenty.contacts': '0.2.0', 'family.plenty.calendar': '0.2.0', 'family.plenty.notes': '0.2.0',
            'family.plenty.todo': '0.2.0', 'family.plenty.maps': '0.2.1', 'connect': '0.2.1'}
e = html.escape


def write(path, text, mode='w'):
    path = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, mode) as f:
        f.write(text)


def png(svg_path, out, size, w=None, h=None):
    os.makedirs(os.path.dirname(os.path.join(ROOT, out)), exist_ok=True)
    subprocess.run(['rsvg-convert', '-w', str(w or size), '-h', str(h or size), '-o', os.path.join(ROOT, out),
                    os.path.join(ROOT, svg_path)], check=True)


def icon_svg(slug, size=None):
    if slug == 'maps':
        with open(MAPS_ICON) as f:
            s = f.read()
        return s if size is None else s.replace('width="1024" height="1024"', f'width="{size}" height="{size}"', 1)
    name = next((a['name'] for a in APPS if a['slug'] == slug), 'Plenty Connect')
    return brand.svg(brand.ICONS[slug](), size, name)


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


def fdroid_description(a):
    lines = [a['intro'], '']
    lines += [f'* {t}: {d}' for t, d in a['features']]
    lines += ['', 'Free and open source, with no ads, no account and no tracking. It can sync with Plenty Connect, '
              'your household\'s own server, and moves your data to a folder or another phone whenever you like.']
    if a.get('default_app'):
        lines += ['', 'On Android 15 and newer, to make it your default app: Settings, Apps, ' + a['name'] +
                  ', the ⋮ menu, Allow restricted settings. Then choose it under Default apps.']
    if a.get('extra_note'):
        lines += ['', a['extra_note']]
    if a['credits']:
        ns = [n for n, _ in a['credits']]
        lines += ['', 'Built on ' + (ns[0] if len(ns) == 1 else ', '.join(ns[:-1]) + ' and ' + ns[-1]) + '. Thank you to everyone who made them.']
    lines += ['', 'Part of Plenty Apps: ' + SITE + '/']
    return '\n'.join('  ' + l if l else '' for l in lines)


def make_metadata():
    for a in APPS:
        src = a.get('source', a['repo'])
        anti = ''
        if a['slug'] == 'maps':
            anti = ('AntiFeatures:\n  TetheredNet:\n    en-US: Maps are downloaded from the CoMaps map servers by '
                    'default. A different map server can be set in the app.\n')
        write(f'metadata/{a["id"]}.yml',
              f'# Written by tools/make_site.py from tools/apps.py: change it there.\n'
              f'Categories:\n  - {a["category"]}\nLicense: {a["licence"]}\nAuthorName: Plenty Apps\n'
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
    return f'<span data-v="{key}">{VERSIONS[key]}</span>'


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
<link rel="stylesheet" href="{up}site.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap bar">
  <a class="brand" href="{up}" aria-label="Plenty Apps home"><img src="{up}brand/plenty-apps-icon.svg" alt="" width="36" height="36"><span><b>Plenty</b> Apps</span></a>
  <nav aria-label="Main"><a href="{up}#apps">Apps</a><a href="{up}#install">Install</a><a href="{up}connect/">Plenty Connect</a><a href="{up}#privacy">Privacy</a><a href="{GH}">GitHub</a></nav>
</div></header>
<main id="main">
{body}
</main>
<footer class="foot"><div class="wrap">
  <div class="foot-brand"><img src="{up}brand/plenty-apps-icon.svg" alt="" width="32" height="32"><span><b>Plenty</b> Apps</span></div>
  <p>Free, open-source, local-first apps for your household. GPL-3.0. No ads, no account, no tracking, and this site has no cookies, analytics or outside fonts either.</p>
  <p class="small">Built on the work of the <a href="https://github.com/FossifyOrg">Fossify</a> apps, <a href="https://www.comaps.app/">CoMaps</a> and <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors</a>. Thank you.</p>
</div></footer>
</body>
</html>
'''


def install_block(name='the apps', repo=None):
    obt = f'https://apps.obtainium.imranr.dev/redirect?r=obtainium://add/{GH}/{repo}' if repo else None
    obt_li = (f'<li><h3>Obtainium</h3><p>Updates straight from GitHub.</p><a class="btn ghost" href="{obt}">Add to Obtainium</a></li>'
              if obt else '<li><h3>Obtainium</h3><p>Add any app\'s GitHub page, for example <code>' + GH +
              '/plenty-talk</code>.</p></li>')
    apk = (f'<li><h3>APK</h3><p>Download it yourself from GitHub.</p><a class="btn ghost" href="{GH}/{repo}/releases/latest">Latest release</a></li>'
           if repo else '<li><h3>APK</h3><p>Every app\'s releases page on GitHub has the APK.</p></li>')
    return f'''<div class="install">
  <div class="fdroid">
    <h3>F-Droid <span class="tag">recommended</span></h3>
    <p>One repo for every Plenty app, with automatic updates. On your phone, tap the button, or in F-Droid go to Settings, Repositories, + and add the link.</p>
    <a class="btn" href="{FDROID_LINK}">Add the Plenty Apps repo</a>
    <div class="qr"><img src="{'../' if repo else ''}fdroid-qr.svg" width="132" height="132" alt="QR code that adds the Plenty Apps repo to F-Droid"><p>Or scan this with F-Droid on your phone.</p></div>
    <details><summary>Repo link and fingerprint</summary><p><code class="wrapcode">{ADD_LINK}</code></p><p>Repo key (SHA-256): <code class="wrapcode">{REPO_FP_COLONS}</code></p></details>
  </div>
  <ul class="others">{obt_li}{apk}</ul>
</div>
<p class="fine">Every Plenty app is signed with the same key, so F-Droid, Obtainium and GitHub give you exactly the same app. App signing certificate (SHA-256): <code class="wrapcode">{APP_FP}</code></p>'''


def app_card(a):
    return f'''<a class="card" href="{a["slug"]}/">
  {icon_svg(a.get("icon_file", a["slug"]), 64)}
  <div><h3>{e(a["name"])}</h3><p>{e(a["tagline"])}</p><span class="ver">Version {ver(a.get("id", "connect"))}</span></div>
</a>'''


def make_index():
    promises = ''.join(f'<li><svg viewBox="0 0 24 24" aria-hidden="true">{ICON_PATHS[i]}</svg><h3>{e(t)}</h3><p>{e(d)}</p></li>'
                       for t, d, i in PROMISES)
    cards = ''.join(app_card(a) for a in APPS)
    body = f'''<section class="hero"><div class="wrap hero-in">
  <div>
    <p class="eyebrow">Free · Open source · No ads · No account</p>
    <h1>Apps that stay yours.</h1>
    <p class="lede">Plenty Apps is a family of Android apps for your calls, texts, contacts, calendars, notes, lists and maps. Private by design, open for anyone to check, and built to keep working for years without anyone's cloud.</p>
    <div class="cta"><a class="btn" href="#install">Get the apps</a><a class="btn ghost" href="#apps">See the apps</a></div>
  </div>
  <img class="hero-logo" src="brand/plenty-apps-icon.svg" alt="The Plenty Apps logo: a branching tree inside a shield" width="280" height="280">
</div></section>
<section id="privacy" class="wrap section">
  <h2>What every Plenty app promises</h2>
  <ul class="promises">{promises}</ul>
</section>
<section id="apps" class="wrap section">
  <h2>The apps</h2>
  <p class="note">Every app is in testing (versions 0.x). They work, but expect rough edges, and back up anything important.</p>
  <div class="cards">{cards}</div>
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
  <details><summary>Do I need Plenty Connect?</summary><p>No. Every app works fully without it. Plenty Connect is for households that want their phones to sync and back up to a server at home.</p></details>
  <details><summary>Where is my data?</summary><p>On your phone. If you join a Plenty Connect server, a copy is kept there too, encrypted. Nothing goes to Plenty Apps or anyone else, and you can move your data to a folder or another phone at any time.</p></details>
  <details><summary>Which phones does it work on?</summary><p>Android 8 and newer. iPhone versions may come later.</p></details>
  <details><summary>Where do I report a problem or an idea?</summary><p>On the app's GitHub page, under Issues. Each app's page here links to it.</p></details>
  </div>
</section>'''
    write('site/index.html', page('Plenty Apps: free, private, open-source Android apps',
                                  'A family of free, open-source, local-first Android apps: Talk, Phone, Messages, Contacts, '
                                  'Calendar, Notes, To Do and Maps. No ads, no account, no tracking.', body))


def make_app_page(a, connect=False):
    feats = ''.join(f'<li><h3>{e(t)}</h3><p>{e(d)}</p></li>' for t, d in a['features'])
    key = 'connect' if connect else a['id']
    src = a.get('source', a['repo'])
    credits = ''
    if a.get('credits'):
        ps = [f'<a href="{u}">{e(n)}</a>' for n, u in a['credits']]
        credits = ('<p>Built on ' + (ps[0] if len(ps) == 1 else ', '.join(ps[:-1]) + ' and ' + ps[-1]) +
                   '. Thank you to everyone who made them.</p>')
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
    image: ghcr.io/d-plenty/plenty-connect:latest
    restart: unless-stopped
    ports:
      - "8787:8787"
    environment:
      TZ: Australia/Brisbane
    volumes:
      - ./data:/data</code></pre>
<p>Open <code>http://your-server:8787</code>, set up your household and passphrase, then scan the QR code from any Plenty app (Settings, Plenty Connect). Keep <code>data/keys.json</code> safe: without it the data can't be read.</p>
<p>To update, pull the newest image and restart it (in Dockge: Update).</p>'''
    else:
        get = '<h2 id="install">Install</h2>' + install_block(a['name'], a['repo'])
    extra = f'<p class="note">{e(a["extra_note"])}</p>' if a.get('extra_note') else ''
    body = f'''<section class="app-hero" style="--app:{a["colour"]}"><div class="wrap app-hero-in">
  {icon_svg(a.get("icon_file", a["slug"]), 132)}
  <div><p class="eyebrow">Plenty Apps · version {ver(key)} (testing)</p><h1>{e(a["name"])}</h1><p class="lede">{e(a["tagline"])}</p>
  <div class="cta"><a class="btn light" href="{"#install" if not connect else "#run"}">{"Get it" if not connect else "Run it"}</a><a class="btn ghost-light" href="{GH}/{a["repo"]}">GitHub</a></div></div>
</div></section>
<section class="wrap section narrow">
  <p class="intro">{e(a["intro"])}</p>
  {shared}
  <ul class="features">{feats}</ul>
  {"" if connect else '<ul class="features also"><li><h3>Plenty Connect</h3><p>Sync and back up with your household server, joined by scanning its QR code, over an encrypted link.</p></li><li><h3>Move your data</h3><p>Back up to a folder you pick, or send it to another phone by QR code over Wi-Fi.</p></li><li><h3>Make it yours</h3><p>Your colours, light, dark or true black, and full Accessibility settings.</p></li></ul>'}
  {extra}
  {default}
  <div id="run">{get}</div>
  <h2>Privacy</h2>
  <p>No ads, no account, no analytics, no tracking. Your data stays on your phone{", and on your own server" if connect else ", and on your own Plenty Connect server if you join one"}.</p>
  <h2>Help and source</h2>
  <p><a href="{GH}/{a["repo"]}/issues">Report a problem or share an idea</a> · <a href="{GH}/{src}">Source code</a> · <a href="{GH}/{a["repo"]}/releases">What's new</a></p>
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
.intro{font-size:20px}.features{list-style:none;padding:0;margin:24px 0;display:grid;grid-template-columns:1fr 1fr;gap:14px}
.features.also li{background:transparent}
.foot{background:var(--navy);color:#C9D4E0;padding:40px 0;font-size:15px}.foot a{color:#fff}.foot-brand{display:flex;gap:10px;align-items:center;color:#fff;font-size:19px}.foot .small{font-size:13.5px;opacity:.85}
@media (max-width:960px){.promises,.cards{grid-template-columns:1fr 1fr}.hero-in,.install{grid-template-columns:1fr}.hero-logo{width:180px;height:180px}}
@media (max-width:600px){.promises,.cards,.features{grid-template-columns:1fr}.app-hero-in,.band-in{flex-direction:column;align-items:flex-start}.top nav{gap:12px}.top nav a{font-size:14px}body{font-size:16px}}
@media (prefers-reduced-motion:reduce){.card{transition:none}}
'''


def make_site():
    import qrcode
    import qrcode.image.svg
    img = qrcode.make(FDROID_LINK, image_factory=qrcode.image.svg.SvgPathFillImage, box_size=10, border=2)
    img.save(os.path.join(ROOT, 'site/fdroid-qr.svg'))
    write('site/site.css', CSS.strip() + '\n')
    make_index()
    for a in APPS:
        make_app_page(a)
    make_app_page(CONNECT, connect=True)
    shutil.copytree(os.path.join(ROOT, 'brand'), os.path.join(ROOT, 'site/brand'), dirs_exist_ok=True)
    write('site/.nojekyll', '')


if __name__ == '__main__':
    os.makedirs(os.path.join(ROOT, 'site'), exist_ok=True)
    make_brand()
    make_metadata()
    make_site()
    print('done')
