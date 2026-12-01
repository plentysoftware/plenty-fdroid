<p align="center"><img src="brand/plenty-apps-icon.svg" width="120" height="120" alt="Plenty Apps logo"></p>
<h1 align="center">Plenty Apps</h1>
<p align="center"><b>Apps that stay yours.</b></p>
<p align="center">The website and F-Droid repo for every Plenty app: <a href="https://d-plenty.github.io/plenty-fdroid/">d-plenty.github.io/plenty-fdroid</a></p>

---

## Add the repo to F-Droid

On your phone, open **[d-plenty.github.io/plenty-fdroid](https://d-plenty.github.io/plenty-fdroid/#install)** and tap
**Add the Plenty Apps repo**, or in F-Droid go to Settings → Repositories → + and paste:

```
https://d-plenty.github.io/plenty-fdroid/repo?fingerprint=DA44D65827E471D60B6237021C0DF362D208F990466E1C71A360FDCD469E2A87
```

Repo signing key (SHA-256): `DA:44:D6:58:27:E4:71:D6:0B:62:37:02:1C:0D:F3:62:D2:08:F9:90:46:6E:1C:71:A3:60:FD:CD:46:9E:2A:87`

The APKs are the same files as on each app's GitHub releases, signed with the same key, so F-Droid, Obtainium and
GitHub give you exactly the same app. Restock and the Pilates apps have their own repos and aren't here.

| | App | |
|---|---|---|
| <img src="brand/icons/talk.svg" width="40" alt=""> | [Plenty Talk](https://d-plenty.github.io/plenty-fdroid/talk/) | Calls, texts and contacts in one app. |
| <img src="brand/icons/phone.svg" width="40" alt=""> | [Plenty Phone](https://d-plenty.github.io/plenty-fdroid/phone/) | Your calls and contacts, simply. |
| <img src="brand/icons/messages.svg" width="40" alt=""> | [Plenty Messages](https://d-plenty.github.io/plenty-fdroid/messages/) | Texts and picture messages, kept private. |
| <img src="brand/icons/contacts.svg" width="40" alt=""> | [Plenty Contacts](https://d-plenty.github.io/plenty-fdroid/contacts/) | Everyone you know, in one place. |
| <img src="brand/icons/calendar.svg" width="40" alt=""> | [Plenty Calendar](https://d-plenty.github.io/plenty-fdroid/calendar/) | All your calendars, in one place. |
| <img src="brand/icons/notes.svg" width="40" alt=""> | [Plenty Notes](https://d-plenty.github.io/plenty-fdroid/notes/) | Notes that are just files. |
| <img src="brand/icons/to-do.svg" width="40" alt=""> | [Plenty To Do](https://d-plenty.github.io/plenty-fdroid/to-do/) | To-do lists that stay on your phone. |
| <img src="brand/icons/maps.svg" width="40" alt=""> | [Plenty Maps](https://d-plenty.github.io/plenty-fdroid/maps/) | Plenty to explore. |
| <img src="brand/icons/connect.svg" width="40" alt=""> | [Plenty Connect](https://d-plenty.github.io/plenty-fdroid/connect/) | The household server they can all sync with (optional). |

## How it works

- **Every hour** the workflow picks up the newest three releases of each app listed in `apps.txt`, builds and signs the
  F-Droid index, and publishes it with the website to GitHub Pages. Each app's version on the website comes from that
  index, so it's always current.
- **`tools/apps.py`** is the one place that describes every app. `tools/make_site.py` turns it into the website
  (`site/`), the F-Droid names, descriptions, icons and banners (`metadata/`) and the brand files (`brand/`);
  `tools/make_readmes.py` writes every repo's README from it. Change the words there, then run:

```
python3 tools/make_site.py
python3 tools/make_readmes.py ~/path/to/the/repos
```

## Brand

`brand/` holds the Plenty Apps logo (a branching tree, for open source and growth, inside a shield whose top is the
evergreen canopy, for privacy, security and sustainability) and every app icon, as SVG and 512 px PNG. Colours: navy
`#0F1F3A`, evergreen `#0B6E4F`, mint `#3DDC97`, light `#F3F6F4`.

## Licence

GPL-3.0. See [LICENSE](LICENSE).
