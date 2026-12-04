#!/usr/bin/env python3
"""Writes SECURITY.md into every Plenty repo: how to report a problem, and what the app protects and how."""
import os
import sys

BASE = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser('~')

REPORT = '''## Reporting a problem

Found a way to get at someone's data, or anything else that weakens the promises below? Please tell us privately
first: open a [security advisory](https://github.com/plentysoftware/{repo}/security/advisories/new) on this repo
(only the maintainers can see it). Say what you found and how to repeat it. You'll get an answer within a week,
and credit in the release notes if you'd like it.

Please don't open a public issue for security problems until they're fixed.
'''

APP = '''# Security and privacy

{name} is built on one rule: **your data is yours.** This page says exactly what that means, so you (or anyone)
can check it against the code.

## What it promises

- **No ads, no analytics, no tracking, no crash reporting, no account.** The app contains no advertising or
  analytics libraries and never talks to Plenty Apps or anyone else on its own.
- **Your data stays on the phone**, in the app's private storage, which other apps can't read.
- **No accidental cloud copies.** Android's cloud backup and device-to-device copy are switched off for the app
  (`allowBackup="false"` and `dataExtractionRules` excluding everything), so nothing ends up in Google's cloud.
  You move data yourself with *Move your data*, or through your own Plenty Connect server.
- **Encrypted when it leaves.** To a Plenty Connect server: every request is signed with a key made in the phone's
  hardware keystore (it can't be copied out), and the content is encrypted (P-256 key agreement, HKDF-SHA256,
  AES-256-GCM) to the server's key, which the phone checks against the fingerprint in the QR code. To another
  phone: encrypted with a one-time key that's only in the QR code, and only to a phone on the same Wi-Fi.
- **No plain http on the internet.** http:// is only used for addresses on your own network (192.168..., 10...,
  .local, Tailscale); anything going out to the internet must be https.
- **App lock**: fingerprint, PIN or pattern (Settings, Privacy and security). PINs and patterns are stored as a
  salted PBKDF2-SHA256 hash, not the PIN itself.
- **Hide from screenshots**: keeps the app out of screenshots, screen recordings and the recent-apps preview.
- **Only the permissions it needs**, each explained when it's asked for.
- **Settings files never hold secrets**: saving your settings to a file leaves out PINs, keys, tokens, passwords
  and server addresses.

## What it can't protect against

- Someone who has your unlocked phone, or a phone that's rooted or has malware with full access.
- What happens to data after you send it somewhere yourself (a file you share, an account you add).
- Your Plenty Connect server can read the household's data (that's how its web page shows it). It's encrypted on
  the server's disk, so a copied disk or backup can't be read without its key. See plenty-connect's SECURITY.md.

{extra}
{report}'''

CONNECT = '''# Security and privacy

Plenty Connect is the household's own server. It's designed so that only your household's phones and the people
who know the household passphrase can get at anything, and so that a copied disk or backup is unreadable.

## How it's protected

- **First set-up needs a code from the server's log** (or `PLENTY_SETUP_CODE`), so nobody who reaches a new
  server first can claim it.
- **Phones sign every request** with their own P-256 key (made in the phone's hardware keystore). Requests more
  than 10 minutes off the clock are refused, and every request's nonce is remembered (on disk, so also across
  restarts), so a captured request can't be sent again.
- **The encrypted link**: everything a phone sends and gets back is encrypted (a new P-256 key per request,
  HKDF-SHA256, AES-256-GCM) to the server's key, whose fingerprint is in every QR code. At home over plain http,
  nobody else on the network can read or change it. `PLENTY_REQUIRE_ENCRYPTION=1` refuses anything else.
- **Joining**: QR codes are single-use and run out. A general code always makes a new person: a phone can't join
  as someone already on the server.
- **Sharing**: every record is private, shared with picked people, or with the household, and the server checks
  that on every read and write.
- **The web page**: the household passphrase is stored as an scrypt hash; sessions are random 256-bit tokens kept
  only as hashes, in `HttpOnly`, `SameSite=Strict` cookies (`Secure` over https). Requests from other sites are
  refused. Wrong passphrases are slowed down per address and across all addresses. Strict security headers:
  a Content Security Policy with no inline scripts, no framing, no referrer, HSTS over https.
- **Encrypted at rest**: every record and file is sealed with AES-256-GCM under the data key in `keys.json` (or
  `PLENTY_DATA_KEY_FILE`, to keep it off the data disk).
- **Small and plain**: no npm packages at all (only Node itself), runs as an ordinary user in the container, works
  with a read-only filesystem and no capabilities.

## What it can't protect against

- It isn't end-to-end encrypted: the server can read the household's data, so its web page can show it and let
  you download it. Anyone with the passphrase can see everything on the web page.
- Someone with both your data folder and its key.
- The web page over plain http at home: the passphrase crosses your own network unencrypted. Use https if that
  matters to you.

See [docs/configuration.md](docs/configuration.md) for a hardened compose file.

{report}'''

APPS = {
    'plenty-talk': ('Plenty Talk', 'Plenty Talk, Phone, Messages and Contacts are built from this one codebase.'),
    'plenty-calendar': ('Plenty Calendar', 'Calendar links (like ICSx⁵) are fetched over https only (or http to your own network), redirects to http are refused, and each calendar is limited to 5 MB.'),
    'plenty-notes': ('Plenty Notes', 'Notes are plain files in the folder you choose: if that folder syncs somewhere (Nextcloud, Syncthing), the notes go there too, as you chose.'),
    'plenty-to-do': ('Plenty To Do', 'Home Assistant tokens are kept only in the app\'s private storage and never go into settings files.'),
    'plenty-weather': ('Plenty Weather', 'Plenty Weather never joins Plenty Connect: it only asks the Bureau of Meteorology and Open-Meteo (or your own Open-Meteo server) for the weather, straight from the phone. Your own Open-Meteo key stays in the app\'s private storage and never goes into settings files.'),
    'plenty-warranty': ('Plenty Warranty', 'Receipts and other files are kept in the app\'s private storage; opening or sending one hands another app a copy from the cache, never the original. A Warracker password is used once to bring warranties across and never kept, and nothing on the Warracker server is changed.'),
    'plenty-gallery': ('Plenty Gallery', 'Plenty Gallery never uploads your photos by itself. Photos you send to family go to your own Plenty Connect server (encrypted on the way and on its disk) and are taken off it once everyone has them; photos sent phone to phone go over the Wi-Fi with a one-time key in the QR code. Where photos were taken is taken out before sending unless you turn that off (for photos that can hold it: JPEG and similar).'),
    'plenty-apps': ('Every Plenty app', 'This is the shared code: the encrypted link, signing, the app lock, Move your data and the network rules live here.'),
}

for repo, (name, extra) in APPS.items():
    d = os.path.join(BASE, repo)
    if os.path.isdir(d):
        open(os.path.join(d, 'SECURITY.md'), 'w').write(APP.format(name=name, extra=extra + '\n', report=REPORT.format(repo=repo)).strip() + '\n')
d = os.path.join(BASE, 'plenty-connect')
if os.path.isdir(d):
    open(os.path.join(d, 'SECURITY.md'), 'w').write(CONNECT.format(report=REPORT.format(repo='plenty-connect')).strip() + '\n')
print('ok')

# Plenty Mail is Thunderbird for Android underneath, not the shared Plenty code, so it gets its own page.
MAIL = """# Security and privacy

Plenty Mail is Thunderbird for Android with the Plenty look. This page says exactly what it does with your mail and
passwords, so you (or anyone) can check it against the code.

## What it promises

- **No ads, no analytics, no tracking, no account.** Thunderbird's telemetry is replaced with a version that does
  nothing, its donation prompts are left out, and it never downloads Thunderbird's remote feature flags.
- **Your mail goes only between your phone and your mail servers**, over TLS whenever the server offers it (you
  choose, per account, and certificates you haven't seen before are shown to you to accept or refuse).
- **No sign-in through Google or Microsoft.** Plenty Mail isn't registered with either, so there's no OAuth token
  anywhere. Providers that need it get an app password, made on their website and kept on the phone.
- **Passwords stay on the phone**, in the app's private storage, which other apps can't read.
- **No accidental cloud copies.** Android's cloud backup is switched off (`allowBackup="false"`). You move accounts
  yourself with Settings, Export settings.
- **End-to-end encryption** with OpenPGP, through OpenKeychain, if you turn it on for an account.
- **What setup looks up.** When you add an account, setup asks Thunderbird's public list of mail providers, and the
  domain itself, for the server settings of the part after the @. Nothing else about you goes with it.

## Permissions

Internet and network state (to fetch and send mail), notifications, start at boot, exact alarms and a foreground
service (to check for mail on time and keep push connections open), contacts (only to suggest addresses while you
type, if you allow it) and camera (only to scan a QR code to bring settings across, if you choose to).

## Security fixes from Thunderbird

Plenty Mail is kept up to date with Thunderbird for Android, so security fixes found there come here too.
Thunderbird's own audits (OSTIF and 7ASecurity, 2023; CASA tier 2) covered the code this is built on.

## Release signing

Plenty Mail is signed with the Plenty Apps release key, like every Plenty app (fingerprint in the README). It
installs alongside Thunderbird and K-9 Mail; it doesn't replace them.

{report}"""
d = os.path.join(BASE, 'plenty-mail')
if os.path.isdir(d):
    open(os.path.join(d, 'SECURITY.md'), 'w').write(MAIL.format(report=REPORT.format(repo='plenty-mail')).strip() + '\n')
