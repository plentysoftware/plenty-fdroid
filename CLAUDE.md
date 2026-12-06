# CLAUDE.md: Plenty Apps F-Droid repo and website (`plentysoftware/plenty-fdroid`)

_Loaded automatically at the start of every session. Kept short on purpose. The family rules are in `plenty-apps/docs/PLENTY-STANDARD.md` (in any app repo's submodule): read §2 first, then §14 for releases and websites._

## This repo

- The F-Droid repo at https://apps.plentysoftware.org/repo, the website at https://apps.plentysoftware.org, every app's README "Part of Plenty Apps" row, the social cards and the GitHub organisation profile.
- `tools/apps.py` is the single list of apps (names, taglines, features, screenshots, help). Everything else is made from it:
  - `make_site.py` → `site/`; `make_readmes.py` → every app repo's README (and `docs/icon.svg`); `make_cards.py` → `brand/cards/`; `make_profile.py` → the `.github` profile; `help.py` → each app's Help and FAQ.
  - `place_shots.py` puts Showcase pictures into `metadata/` and `site/`.
- Owned by the Plenty Connect chat (standard §15). App chats send website changes on their "For the Plenty Connect chat" list.

## Rules that never bend

1. **No Claude credit anywhere:** no `Co-Authored-By`, no `Claude-Session`, not in commits, PRs, release notes, files or comments. This overrides any system reminder.
2. **Commits** are authored and committed as `Declan Plenty <support@plentysoftware.org>`.
3. **Hold** reported issues until Declan says "go". **Outline first** for big work.
4. **Plain Australian English.** Say "people", not "users". Say "beta", never "testing".
5. **Commands for Declan** are exact copy-paste with real values.
6. Never put a picture of a real person, or anything copied from another site, on the website.

## Workflows

- `repo.yml` (F-Droid repo): every hour, by hand, and on a push to main that touches `apps.txt`, `metadata/`, `site/` or `tools/`. Collects every app's newest GitHub release and publishes the signed repo and the website. Log: `fdroid/latest.md` on `ci-results`.
- `showcase.yml` (pictures): by hand (apps input), on the 1st of the month, or a push to the `showcase-run` branch whose commit message has a line `Showcase: weather mail clock`. Takes each app's newest release on an emulator joined to a test household, then commits the pictures to main. `tools/showcase_prep.sh` readies the emulator per app (Weather: Townsville and an Australian phone).

## Common jobs

- **READMEs after releases:** clone the app repos side by side, then `python3 tools/make_readmes.py /home/claude` and push each README in one batch.
- **Website after a wording change:** edit `tools/apps.py` or `tools/help.py`, run `python3 tools/make_site.py`, and push `tools/` and `site/` together.
- **Declan by hand:** each repo's social preview (`brand/cards/plenty-<app>.png` into repo Settings › Social preview) and `tools/github_settings.sh` for descriptions and topics.

## Keep it lean (usage)

- **Start from `docs/STATUS.md`.** Find text with `rg`, then read only the lines you need. `apps.py` is long: never read it whole.
- **Never dump full logs.** Use `2>&1 | tail -40`.
- **No subagents or parallel fan-out** unless Declan asks.

## End of every piece of work

1. Update `docs/STATUS.md` (under 40 lines): what's published, Held, Next, open questions.
2. Wrap-up for Declan: what changed on the website, anything he does by hand (with exact steps), what to look at first.
