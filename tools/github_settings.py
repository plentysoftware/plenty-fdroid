#!/usr/bin/env python3
"""Writes tools/github_settings.sh: every Plenty Software repo's GitHub description, website, topics and features
(Wiki and Projects off, Issues on), from apps.py, so they all match. GitHub only lets the owner change these, so the
owner runs the script (it uses their gh login):

    python3 tools/github_settings.py && bash tools/github_settings.sh
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from apps import APPS, CONNECT, SITE  # noqa: E402

BASE = ['plenty-apps', 'android', 'open-source', 'privacy', 'local-first', 'fdroid', 'kotlin']
TOPICS = {
    'talk': ['dialer', 'sms', 'contacts', 'phone', 'messaging'], 'calendar': ['calendar', 'ics', 'caldav', 'events'],
    'notes': ['notes', 'markdown', 'note-taking'], 'to-do': ['todo', 'shopping-list', 'home-assistant', 'tasks'],
    'clock': ['alarm', 'alarm-clock', 'timer', 'stopwatch', 'world-clock'], 'calculator': ['calculator', 'scientific-calculator'],
    'voice-recorder': ['voice-recorder', 'audio-recorder', 'recording', 'transcription', 'whisper'], 'wallet': ['wallet', 'loyalty-cards', 'pkpass', 'barcode', 'tickets'],
    'files': ['file-manager', 'document-scanner', 'pdf', 'webdav', 'smb'], 'music': ['music-player', 'jellyfin', 'navidrome', 'music-recognition'],
    'recipes': ['recipes', 'meal-planner', 'cooking', 'ocr'], 'maps': ['maps', 'offline-maps', 'navigation', 'openstreetmap', 'comaps'],
    'gallery': ['gallery', 'photos', 'photo-editor', 'image-viewer', 'fossify'],
    'budget': ['budget', 'budgeting', 'expense-tracker', 'personal-finance', 'receipt-scanner'],
    'camera': ['camera', 'camera-app', 'qr-code-scanner', 'document-scanner', 'camerax'],
    'plants': ['plants', 'plant-identification', 'gardening', 'plant-care', 'home-assistant'],
    'mail': ['email', 'mail', 'imap', 'thunderbird', 'k-9-mail', 'openpgp'],
    'warranty': ['warranty', 'warranties', 'receipts', 'warracker', 'home-inventory'],
    'price-tracker': ['price-tracker', 'price-alerts', 'price-history', 'shopping', 'price-monitoring'],
    'weather': ['weather', 'bom', 'weather-radar', 'open-meteo', 'australia', 'weather-warnings'],
    'bookmarks': ['bookmarks', 'bookmark-manager', 'read-later', 'reading-list', 'link-checker'],
    'health': ['health', 'step-counter', 'food-diary', 'sleep-tracker', 'water-tracker'],
    'code-scanner': ['barcode-scanner', 'qr-code-scanner', 'qr-code-generator', 'nfc', 'barcode'],
    'news': ['rss', 'rss-reader', 'feed-reader', 'atom', 'news'],
    'find': ['location-sharing', 'family-locator', 'self-hosted', 'maps', 'gps'],
}
TAIL = ' Free, open source, no ads, no tracking. Android.'
repos = []
for a in APPS:
    if a.get('source'):
        continue
    repos.append((a['repo'], f'{a["name"]}: {a["summary"][0].lower() + a["summary"][1:].rstrip(".")}.{TAIL}', f'{SITE}/{a["slug"]}/', [('rust' if x == 'kotlin' and a.get('lang') == 'rust' else x) for x in BASE] +
                  # a Rust app has none of Fossify's or CameraX's code, so its topics don't name them
                  [t for t in TOPICS.get(a['slug'], []) if not (a.get('lang') == 'rust' and t in ('fossify', 'camerax'))]))
repos += [
    ('plenty-connect', 'Plenty Connect: your household\'s own server for the Plenty apps. Docker, encrypted, no cloud.', f'{SITE}/connect/',
     ['plenty-apps', 'self-hosted', 'docker', 'rust', 'sync-server', 'homelab', 'privacy', 'local-first', 'android']),
    ('plenty-core', 'Plenty Core: the Rust workspace every Plenty Software app and the Plenty Connect server are built on', f'{SITE}/',
     ['plenty-apps', 'rust', 'android', 'slint', 'open-source', 'privacy', 'local-first']),
    ('plenty-fdroid', 'The Plenty Apps F-Droid repo and website: every app, one repo.', f'{SITE}/', ['plenty-apps', 'fdroid', 'fdroid-repo', 'android', 'open-source', 'website']),
    ('plenty-apps', 'The shared Kotlin code of Plenty Mail and Plenty Maps (a Fossify Commons fork), and the shared Household check.', f'{SITE}/', ['plenty-apps', 'android', 'kotlin', 'android-library', 'fossify', 'open-source']),
    ('plentysoftware.org', 'The Plenty Software website: Plenty Apps, Restock, Little Joey, Refuel and Privacy Tools.', 'https://plentysoftware.org/', ['plenty-apps', 'restock', 'website', 'static-site', 'cloudflare-workers']),
    ('little-joey', 'Little Joey: a baby tracker for feeds, sleeps and nappies, shared live between parents. Free, open source, no ads, no tracking. Android.', 'https://plentysoftware.org/little-joey/',
     ['baby-tracker', 'parenting', 'android', 'open-source', 'privacy', 'local-first', 'fdroid', 'rust', 'self-hosted']),
    ('plenty-refuel', 'Plenty Refuel: fuel prices and chargers near you, straight from each Australian state. Free, open source, no ads, no tracking. Android.', 'https://plentysoftware.org/refuel/',
     ['fuel-prices', 'ev-charging', 'australia', 'android', 'open-source', 'privacy', 'local-first', 'fdroid', 'rust']),
    ('Restock', 'Restock: a free, open-source grocery price tracker for Coles, Woolworths and Aldi. Android, iPhone and iPad.', 'https://plentysoftware.org/restock/',
     ['restock', 'grocery', 'price-tracker', 'australia', 'coles', 'woolworths', 'aldi', 'android', 'ios', 'open-source', 'privacy', 'local-first']),
    ('restock-server', 'Restock server: your household\'s own sync server for Restock. Docker or a Home Assistant app.', 'https://plentysoftware.org/restock/',
     ['restock', 'self-hosted', 'docker', 'home-assistant-addon', 'sync-server', 'homelab']),
    ('restock-prices', 'Shared Australian supermarket prices for Restock: Coles, Woolworths, Aldi and Costco. Free open data.', 'https://plentysoftware.org/restock/',
     ['restock', 'grocery-prices', 'australia', 'coles', 'woolworths', 'aldi', 'open-data']),
]
lines = ['#!/usr/bin/env bash',
         '# Every Plenty Software repo\'s description, website, topics and features, made by tools/github_settings.py.',
         '# Run it on your computer, logged in to gh as the owner: bash github_settings.sh', 'set -u', 'ok=0; bad=0']
for repo, desc, home, topics in repos:
    d = desc.replace('"', '\\"')
    t = ' '.join(f'-f "names[]={x}"' for x in topics[:20])
    lines += [f'echo "== {repo}"',
              f'if gh api -X PATCH repos/plentysoftware/{repo} -f description="{d}" -f homepage="{home}" -F has_wiki=false -F has_projects=false -F has_issues=true >/dev/null '
              f'&& gh api -X PUT repos/plentysoftware/{repo}/topics {t} >/dev/null; then ok=$((ok+1)); echo "   done"; else bad=$((bad+1)); echo "   FAILED"; fi']
lines += ['echo', 'echo "$ok repos set, $bad failed."']
out = os.path.join(os.path.dirname(__file__), 'github_settings.sh')
open(out, 'w').write('\n'.join(lines) + '\n')
print(f'wrote {out}: {len(repos)} repos')
