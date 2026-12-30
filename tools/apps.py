"""Everything the website, the F-Droid repo and the READMEs say about each Plenty app. Change it here once."""

REPO_URL = 'https://apps.plentysoftware.org/repo'
REPO_FP = 'DA44D65827E471D60B6237021C0DF362D208F990466E1C71A360FDCD469E2A87'
REPO_FP_COLONS = ':'.join(REPO_FP[i:i + 2] for i in range(0, len(REPO_FP), 2))
APP_FP = '1A:5E:1A:45:D5:A3:11:F2:80:6E:65:D2:73:CE:D9:68:AE:A7:37:F7:D7:0C:9C:5C:8E:B4:BF:E6:2A:45:D8:3B'
SITE = 'https://plentysoftware.org/apps'  # the pages are built into plentysoftware.org; the F-Droid repo stays at REPO_URL
GH = 'https://github.com/plentysoftware'

# The lines about what every Plenty app shares (Plenty Connect, Your data, the look, privacy, feedback, settings files).
# Put one in an app's features where its README lists it; make_readmes.py writes the family's words for it, and the
# website and F-Droid leave it out (the app page has its own "every Plenty app" row).
FAMILY_CONNECT, FAMILY_SYNC, FAMILY_DATA, FAMILY_LOOK, FAMILY_PRIVACY, FAMILY_FEEDBACK, FAMILY_TINKER = (
    'family:connect', 'family:sync', 'family:data', 'family:look', 'family:privacy', 'family:feedback', 'family:tinker')
FAMILY = (FAMILY_CONNECT, FAMILY_SYNC, FAMILY_DATA, FAMILY_LOOK, FAMILY_PRIVACY, FAMILY_FEEDBACK, FAMILY_TINKER)

FOSSIFY = 'the Fossify team and everyone who worked on Simple Mobile Tools before them'

# The Rust Talk family (Talk, Phone, Messages, Contacts) is one library, so every one of the four carries the same code.
TALK_CREDITS = ('- [whisper.cpp](https://github.com/ggml-org/whisper.cpp) (MIT), through [whisper-rs](https://codeberg.org/tazz4843/whisper-rs) (Unlicense): voicemail turned into words on the phone.\n'
                "- [FUTO's Whisper models](https://keyboard.futo.tech/voice-input-models) (Apache-2.0, fine-tuned from OpenAI's Whisper): English-74, downloaded from FUTO only if you say yes. None comes with the app.\n"
                '- [SQLite](https://sqlite.org) (public domain) through [rusqlite](https://github.com/rusqlite/rusqlite) (MIT): reading 0.20.4\'s data once, when it updates. [zip](https://github.com/zip-rs/zip2) (MIT): backups.\n'
                '- [Plenty Core](https://github.com/plentysoftware/plenty-core) (GPL-3.0) and [Slint](https://slint.dev) (GPL-3.0): the app\'s base and its screens.')

APPS = [
    dict(slug='talk', name='Plenty Talk', id='org.plentysoftware.talk', repo='plenty-talk', apk='plenty-talk', colour='#13233F',
         lang='rust',  # rewritten in Rust on Plenty Core (0.21.0)
         category='Phone & SMS', licence='GPL-3.0-or-later',
         summary='Calls, texts and contacts in one private app',
         tagline='Calls, texts and contacts in one app.',
         intro='Plenty Talk is your phone, texting and contacts app in one: calls, voicemail, texts and picture '
               'messages, and every contact, with no ads and no tracking. Your contacts, calls and texts stay in '
               "Android's own lists, so other apps still see them and nothing is locked in. With Plenty Connect, your "
               "household's own server, they stay in step across your phones, and the same contact is never made "
               'twice.',
         features=[
             ('Three tabs', 'Calls, Messages and Contacts, in a coloured bar at the bottom. Turn off a tab you use '
                            'another app for.'),
             ('Pinned people', 'Up to 8 favourites at the top of every tab, one tap to call or text; hold one '
                               'for Copy number, Open contact or Unpin.'),
             ('Needs you', "Missed calls and unread texts you haven't got back to yet, first."),
             ('Use the app during a call', 'Opening Talk during a call no longer jumps to the call screen: a call bar '
                                           'stays at the very top with Mute, Speaker and End, and Back to Talk '
                                           'leaves the call running. An incoming call rings full screen, with round '
                                           'keys and nothing dropped down over it.'),
             ('Calls', 'A full dialler, speed dial, call back, call details with a note on any call, hold, merge and '
                       'swap, blocking, and Silence unknown callers (they still reach voicemail and your history). A '
                       'missed call shows a notification with Call back and Text. With two SIMs, choose which one calls '
                       'each number; give anyone their own ringtone.'),
             ('Voicemail', 'Call it and, where your carrier sends visual voicemail, play each message or turn it into '
                           'words on the phone itself (after a one-time download of the speech model, if you say yes).'),
             ('Scam checks', 'Every incoming call and text is checked on the phone. **Suspicious number** marks the '
                             'patterns scammers use (one-ring numbers on international networks, a number made to look '
                             'like your own, a text with a link and scam wording); **Potential scam** marks numbers '
                             "you've reported with This is a scam. Mark any number Not a scam, and send scam numbers "
                             'to voicemail if you like (off to start). Your scam reports sync through Plenty Connect '
                             'from its next update; until then they stay on the phone (and go to your paired phone). '
                             'There is no downloaded scam list: no free list covers Australian numbers, so that '
                             'download is off.'),
             ('Messages', 'Texts and picture messages, archive, the recycle bin, quick replies (in the conversation '
                          'and on the notification), a Copy button for one-time codes (and an option to tidy them away '
                          'after a day), reactions from iPhones and Google Messages shown on the right message, blocked '
                          'words, and picture messages as big as your carrier allows. **Scheduled texts** send '
                          'themselves at the time you pick; mute a conversation for 1 to 24 hours or until you turn it '
                          'back on; give a person or a whole contact group their own message sound.'),
             ('Contacts', 'Every account in one list (this phone, DAVx⁵, Google and more), private contacts, every '
                          'call and text with someone in one timeline, a colour for each person that shows round their '
                          'photo, in their texts and when they call, **emergency contacts** with a red ✱ (and a shortcut '
                          "to your phone's own emergency information), **Find duplicates** to merge copies of one person, "
                          "birthdays in Plenty Calendar, sharing a contact by QR code, and the household's **Family** "
                          'group: with Plenty Connect, the contacts your household shares (and contact groups people '
                          'share with you) are kept as private contacts, and a change you make goes back to everyone '
                          "where you're allowed to edit."),
             ('Recycle bin', 'Deleted contacts, calls and texts wait 30 days, so you can put them back.'),
             FAMILY_CONNECT,
             ('Sync with your other phone', 'Pair two phones by QR code (the six digits checked on both) and your '
                                            'contacts, call history (with call notes) and texts stay the same on both, '
                                            'over your own Wi-Fi, encrypted. Or sync through a folder. Calls and texts '
                                            'sync while Talk is your phone and texting app, because Android only lets '
                                            'that app write them.'),
             ('Backups', 'Daily or weekly, keeping as many as you choose, and locked with a password if you like.'),
             FAMILY_DATA,
             FAMILY_LOOK,
             ('App lock and Hide from screenshots', 'lock the app with a PIN, pattern or fingerprint (a call can always '
                                                    'be answered), and keep its screens out of screenshots and the '
                                                    'recent apps.'),
             FAMILY_FEEDBACK,
         ],
         privacy='No ads, no account, no analytics, no tracking. Your calls, texts and contacts stay on your phone '
                 'unless you join your own Plenty Connect server or pair your other phone. Scam checks happen on the '
                 'phone, and numbers are never sent anywhere for them; there is no scam list download. Apart from your '
                 'own server, the app goes online in one place only: FUTO (keyboard.futo.org), once, for the voicemail '
                 'speech model, and only if you say yes. Texts and picture messages go through your carrier, as every '
                 'texting app\'s do.',
         credits=[],
         credits_note=TALK_CREDITS,
         default_app=True),
    dict(slug='phone', name='Plenty Phone', id='org.plentysoftware.phone', repo='plenty-talk', apk='plenty-phone', colour='#0E4A4A',
         lang='rust',  # rewritten in Rust on Plenty Core (0.21.0), from plenty-talk
         category='Phone & SMS', licence='GPL-3.0-or-later', source='plenty-talk',
         summary='A private phone app for calls and contacts',
         tagline='Calls and contacts, nothing else.',
         intro='Plenty Phone is Plenty Talk without the texting: a private phone app for your calls and contacts. '
               'Rewritten in Rust from 0.21.0; your settings, call notes and private contacts come across by themselves.',
         features=[
             ('Two tabs', 'Calls and Contacts, in a coloured bar at the bottom.'),
             ('Pinned people', 'Up to 8 favourites at the top, one tap to call.'),
             ('Needs you', "Missed calls you haven't returned yet, first."),
             ('Use the app during a call', 'A call bar stays at the top with Mute, Speaker and End, so you can look up '
                                           'a contact while you talk. An incoming call still rings full screen.'),
             ('Calls', 'A full dialler, speed dial, call back, call details with a note on any call, hold, merge and '
                       'swap, blocking, and Silence unknown callers (they still reach voicemail and your history). A '
                       'missed call shows a notification with Call back and Text. With two SIMs, choose which one calls '
                       'each number; give anyone their own ringtone.'),
             ('Voicemail', 'Call it and, where your carrier sends visual voicemail, play each message or turn it into '
                           'words on the phone itself (after a one-time download of the speech model, if you say yes).'),
             ('Scam checks', 'Incoming calls are checked on the phone for the patterns scammers use and for numbers '
                             "you've reported (they sync through Plenty Connect from its next update). There is no "
                             'downloaded scam list: no free list covers Australian numbers, so that download is off.'),
             ('Contacts', 'Every account in one list (this phone, DAVx⁵, Google and more), private contacts, every '
                          'call with someone in one timeline, a colour for each person, emergency contacts with a red ✱, '
                          'Find duplicates, birthdays in Plenty Calendar, sharing a contact by QR code, and the '
                          "household's Family group through Plenty Connect."),
             ('Sync with your other phone', 'Pair two phones by QR code and your contacts and call history (with call '
                                            'notes) stay the same on both, over your own Wi-Fi, encrypted. Or sync '
                                            'through a folder. No server needed.'),
         ],
         privacy='No ads, no account, no analytics, no tracking. Your calls and contacts stay on your phone unless you '
                 'join your own Plenty Connect server or pair your other phone. Scam checks happen on the phone. Apart '
                 'from your own server, the app goes online in one place only: FUTO (keyboard.futo.org), once, for the '
                 'voicemail speech model, and only if you say yes.',
         credits=[],
         credits_note=TALK_CREDITS,
         default_app=True),
    dict(slug='messages', name='Plenty Messages', id='org.plentysoftware.messages', repo='plenty-talk', apk='plenty-messages',
         lang='rust',  # rewritten in Rust on Plenty Core (0.21.0), from plenty-talk
         colour='#1E4FB3', category='Phone & SMS', licence='GPL-3.0-or-later', source='plenty-talk',
         summary='Private texting for SMS and picture messages',
         tagline='Texts and picture messages.',
         intro='Plenty Messages is a private texting app for SMS and picture messages (MMS). Rewritten in Rust from '
               '0.21.0; your settings, archived conversations and the recycle bin come across by themselves.',
         features=[
             ('Two tabs', 'Messages and Contacts, in a coloured bar at the bottom.'),
             ('Pinned people', 'Up to 8 favourites at the top of your conversations.'),
             ('Messages', 'Texts and picture messages, archive, the recycle bin, quick replies (in the conversation '
                          'and on the notification), a Copy button for one-time codes (and an option to tidy them away '
                          'after a day), reactions from iPhones and Google Messages shown on the right message, blocked '
                          'words, and picture messages as big as your carrier allows. **Scheduled texts** send '
                          'themselves at the time you pick; mute a conversation for 1 to 24 hours or until you turn it '
                          'back on; give a person or a whole contact group their own message sound.'),
             ('Scam checks', 'Incoming texts are checked on the phone for a link with scam wording and for numbers '
                             "you've reported (they sync through Plenty Connect from its next update). There is no "
                             'downloaded scam list: no free list covers Australian numbers, so that download is off.'),
             ('Contacts', 'Every account in one list, to start a conversation in a tap.'),
             ('Sync with your other phone', 'Pair two phones by QR code and your texts and contacts stay the same on '
                                            'both, over your own Wi-Fi, encrypted. Or sync through a folder. No '
                                            'server needed.'),
         ],
         privacy='No ads, no account, no analytics, no tracking. Your texts and contacts stay on your phone unless you '
                 'join your own Plenty Connect server or pair your other phone. Scam checks happen on the phone. Texts '
                 'and picture messages go through your carrier, as every texting app\'s do.',
         credits=[],
         credits_note=TALK_CREDITS,
         default_app=True),
    dict(slug='contacts', name='Plenty Contacts', id='org.plentysoftware.contacts', repo='plenty-talk', apk='plenty-contacts',
         lang='rust',  # rewritten in Rust on Plenty Core (0.21.0), from plenty-talk
         colour='#C0265E', category='Phone & SMS', licence='GPL-3.0-or-later', source='plenty-talk',
         summary='Every contact from every account, in one list',
         tagline='Everyone you know, from every account.',
         intro='Plenty Contacts gathers the people from every account on your phone into one tidy list. Rewritten in '
               'Rust from 0.21.0; your private contacts and the recycle bin come across by themselves.',
         features=[
             ('Every account', 'This phone, DAVx⁵, Google and more, in one list, with a page for which accounts show.'),
             ('Pinned people', 'Up to 8 favourites at the top.'),
             ('Private contacts', 'Kept only in the app, never in an account, and shared with Plenty Talk, Phone and '
                                  'Messages on the same phone.'),
             ('A colour each', "Chosen from a wheel or picked from their photo, shown round their photo and on their "
                               'page.'),
             ('Tidy and safe', 'Emergency contacts with a red ✱, Find duplicates (merge copies of one person), birthdays '
                               'in Plenty Calendar, and sharing a contact by QR code.'),
             ('Family contacts', "With Plenty Connect, the contacts your household shares (and contact groups people "
                                 "share with you) are kept as private contacts, and a change you make goes back to "
                                 "everyone where you're allowed to edit."),
             ('Recycle bin', 'Deleted contacts wait 30 days, so you can put them back.'),
             ('Sync with your other phone', 'Pair two phones by QR code and your contacts stay the same on both, over '
                                            'your own Wi-Fi, encrypted. Or sync through a folder. No server needed.'),
         ],
         privacy='No ads, no account, no analytics, no tracking. Your contacts stay on your phone unless you join your '
                 'own Plenty Connect server or pair your other phone.',
         credits=[],
         credits_note=TALK_CREDITS),
    dict(slug='calendar', name='Plenty Calendar', id='org.plentysoftware.calendar', repo='plenty-calendar',
         lang='rust',  # rewritten in Rust on Plenty Core (0.21.0)
         colour='#2E2A6B', category='Time', licence='GPL-3.0-only',
         summary='Your calendars and the household\'s, side by side',
         tagline='Your calendar and the family\'s, side by side.',
         intro='Plenty Calendar brings together the calendars on your phone, the ones you share with your household '
               "and calendar links you subscribe to, with no account and nothing sent anywhere you didn't choose. "
               'Rebuilt in Rust from 0.21.0.',
         features=[
             ('The bottom bar', "Calendars, the view you're on (tap to switch between Day, Week, Month, Agenda and "
                                'Year), a + for a new event, task, calendar, linked calendar or files, Today, and '
                                'Menu (go to a date, sync now, print, holidays, contact birthdays and anniversaries).'),
             ('The whole month', 'Every day of the month with its events, swipe to the next month, or tap the handle '
                                 "for a smaller month with the day's events below."),
             ('Calendars panel', 'Every calendar you have: account, shared, linked (read only) and local '
                                 "(this phone only) calendars, each saying where it's kept. Tick to show or hide; "
                                 'tap ⋮ beside one to edit it, share it, send a copy or delete it (deleted calendars '
                                 'go to the recycle bin for 30 days).'),
             ('Every calendar', 'Your server, this phone, DAVx⁵ and other phone accounts, side by side in their own '
                                'colours.'),
             ('Linked calendars', 'Subscribe to read-only calendar links (school terms, sport, public holidays), '
                                  'built in, no extra app needed. With Plenty Connect, **Share with family** hands a '
                                  'link to your server, which fetches it for everyone.'),
             ('Household calendars', 'Share each calendar with the household or just some people (each can change it '
                                     'or only see it) through Plenty Connect, see theirs in your own colour, and '
                                     'give anyone a view-only link for their own calendar app (for a day, a week, a '
                                     'month, three months, a year, or until you turn it off).'),
             ('Home Assistant', "Home Assistant's calendars through Plenty Connect, two-way where Home Assistant can "
                                'change them.'),
             ('Reminders', 'Up to three reminders per event, and repeating events.'),
             ('Import and export', 'Standard .ics files, to move calendars in or out, password-protected if you like.'),
             FAMILY_CONNECT,
             ('Sync with your other phone', 'pair two phones once with a QR code and your calendars stay in step '
                                            'over your Wi-Fi, encrypted, with no server. Or sync through a folder '
                                            'you pick (Settings › Plenty Connect › Other ways to sync).'),
             ('Show in other apps', 'a read-only copy of every calendar (holidays as all-day events too) in your '
                                    "phone's own calendar store, so Plenty Clock, widgets and other apps can see "
                                    'them. Off until you turn it on.'),
             FAMILY_DATA,
             FAMILY_LOOK,
             FAMILY_PRIVACY,
             FAMILY_TINKER,
         ],
         credits=[]),
    dict(slug='notes', name='Plenty Notes', id='org.plentysoftware.notes', repo='plenty-notes', colour='#3D1F5C',
         lang='rust',  # rewritten in Rust on Plenty Core (0.21.0)
         category='Writing', licence='GPL-3.0-only',
         summary='Notes that are just Markdown files you own',
         tagline='Write it down, find it later.',
         intro='Every note in Plenty Notes is a plain Markdown (.md) file in a folder you choose, so any app or '
               'computer can open it, today and in twenty years. Rebuilt in Rust from 0.21.0.',
         features=[
             ('Three tabs', 'Notes, Folders and Tags, in a coloured bar at the bottom.'),
             ('Your folder', 'Pick any folder, including a Nextcloud, Syncthing or Dropbox folder, or keep notes '
                             'inside the app.'),
             ('Organise', 'Folders, pins and #tags. Search looks through every word of every note.'),
             ('Sort and view', 'by when it was changed or made, or by title; as a list, a compact list of titles, or '
                               'a grid of cards.'),
             ('Write', 'A formatting row for headings, bold, strikethrough, lists, checkboxes, tables, quotes, code '
                       'and links, and a formatted view.'),
             ('Photos and files', 'Take a photo or add photos and files to a note. They sit next to it (in '
                                  '`.attachments`), so the note still shows them in any Markdown app. Photos are '
                                  'made smaller and lose where they were taken.'),
             ('Locked notes', 'Give any note a password of its own (AES-256). Not another app, not your server, not '
                              'us can read it without the password, and someone you share it with needs it too.'),
             '**Find in note**, and **details**: words, characters, lines, reading time, when it was made and '
             'changed.',
             ('Old versions', "Your phone keeps a copy as you write, and Plenty Connect keeps every version it's "
                              'sent, both for 30 days. Look at one and put it back.'),
             ('Templates', 'Start a note from a shopping list, meeting notes, a journal page or your own. '
                           '`{{date}}`, `{{time}}` and `{{weekday}}` are filled in.'),
             ('Export and print', 'A note as Markdown (with its photos, a .zip), plain text or a PDF, or printed.'),
             '**Open .md and .txt files** from any file app: read them, or add them to your notes. Share text, '
             'photos or PDFs to Plenty Notes to make a note.',
             ('Widgets', 'New note, one note you pick, and your pinned notes. A **New note** tile for Quick '
                         "Settings, and shortcuts on the app's icon."),
             ('Recycle bin', 'Deleted notes (with their photos) wait 30 days, and go back to the folder they were in.'),
             ('Shared notes', 'Share a folder or a single note with the household or just some people (each can '
                              'change it or only read it) through Plenty Connect, or keep it on this phone only.'),
             ('Plenty Connect', "sync and back up with your household's own server, over an encrypted link, photos "
                                'and files included (up to 50 MB each). Scan its QR code once and every Plenty app '
                                'on the phone can join; an app installed later says Welcome back and joins with a '
                                'tap. Syncs every 15 minutes (or as often as you pick) and a few seconds after you '
                                'change something. Old versions say who changed the note and on which phone.'),
             '**Sync with another device**, no server needed: pair two phones once with a QR code, and your notes, '
             'folders and templates (photos and files too) stay the same on both, encrypted, over your Wi-Fi. Or '
             'sync through a folder, locked with a password. Locked notes stay locked all the way.',
             ('Your data', 'Choose what to export (notes, photos and files, templates, the recycle bin, settings), '
                           'Choose what to import, Move to a new phone, and Bring in notes from .md and .txt files. '
                           '**Backups** (notes, photos and templates, to a folder and your server, locked with your '
                           'backup password if you set one) have their own row.'),
             FAMILY_LOOK,
             ('Privacy and security', 'App lock (fingerprint, PIN or pattern), Hide from screenshots, and locked '
                                      'notes.'),
             ('For tinkerers', "see exactly what the app stores (**Settings › Your data › What's stored**), and save "
                               'your settings as a readable file.'),
         ],
         privacy='No ads, no account, no analytics, no tracking. Your data stays on your phone, on your own Plenty '
                 'Connect server if you join one, and on your other phone if you pair one (straight over your Wi-Fi, '
                 'encrypted; nothing goes through the internet). Plenty Notes never fetches pictures from the '
                 "internet that a note links to. A locked note can't be read by anyone without its password, the "
                 'server included, and photos added to notes lose where they were taken.',
         credits=[]),
    dict(slug='to-do', name='Plenty To Do', id='org.plentysoftware.todo', repo='plenty-to-do', colour='#2A2823',
         lang='rust',  # rewritten in Rust on Plenty Core (0.21.0): its GitHub topics say rust, not kotlin
         category='Time', licence='GPL-3.0-only',
         summary='To-do and shopping lists that stay on your phone',
         tagline='Lists for the day and for the shops.',
         intro='Plenty To Do keeps your to-do and shopping lists on your phone, works offline, and can keep them in '
               'step with your household and Home Assistant. Rebuilt in Rust from 0.21.0, with everything it did '
               'before.',
         features=[
             ('Three tabs', 'Today, Lists and Shopping, in a coloured bar at the bottom. Settings is the cog at the '
                            'top right.'),
             ('Two looks', 'Sticky notes or the simpler Planner, picked when you start and changeable any time.'),
             ('Lists as notes', 'A grid of colourful lists you can pin, archive and arrange by dragging.'),
             ('Due dates and reminders', "Dates, times, reminders before they're due and repeats, with a Done button "
                                         'on the notification.'),
             ('Shopping', 'Shopping lists get their own tab, with ticked items sliding to the bottom.'),
             ('Shared lists', 'Share each list with the household or just some people (each can tick it or only see '
                              'it) through Plenty Connect, or keep it on this phone only.'),
             ('Home Assistant', 'Keep lists in step with Home Assistant to-do lists through Plenty Connect.'),
             ('Your other phone', 'keep your lists in step with your other phone without a server (paired once with '
                                  'a QR code, encrypted, over Wi-Fi), or through a folder you both sync (Settings › '
                                  'Plenty Connect › Other ways to sync).'),
             ('Plenty Clock', "Clock's morning read-out can read out what's due today. Only Plenty apps on the phone "
                              'can see it, and you can turn it off (Settings › Privacy and security).'),
             FAMILY_CONNECT,
             '**Your data** and **Backups**: export and import with tick boxes for exactly what goes in (your '
             'settings file too), moving to a new phone by QR code over Wi-Fi, and automatic backups to a folder and '
             'your server.',
                          ('Widgets, shortcuts and a tile', 'Today, or any one list, on your home screen with ticks you can tap; '
                                               'New to-do and Shopping when you hold the icon; a New to-do tile in '
                                               'Quick Settings.'),
             ('Calendar files and Markdown', 'export your lists as an .ics calendar file or Markdown, and bring them '
                                             'in again.'),
             ('Choose what To Do sends', 'lists and their to-dos, shopping lists, and To Do\'s settings, each with its '
                                         'own switch for Plenty Connect and your other phones, with a note of what '
                                         'stays on this phone.'),
             FAMILY_LOOK,
             FAMILY_PRIVACY,
             ('For tinkerers', 'save your settings as a readable JSON file (Your data › Choose what to export), '
                               'bring them into another phone, and see exactly what the app stores (Your data › '
                               "What's stored)."),
             ('Send feedback', 'email support (no account needed) or open a GitHub issue, whichever suits you.'),
         ],
         privacy='No ads, no account, no analytics, no tracking. Your data stays on your phone, and on your own '
                 'Plenty Connect server if you join one. It only goes anywhere else when you choose: your other '
                 'phone or a sync folder (Other ways to sync, encrypted), a backup folder, a file you export, or '
                 "someone you share a list with. Other Plenty apps on the same phone (Plenty Clock) can see what's "
                 'due today, unless you turn that off; no other app can.',
         credits=[]),
    dict(slug='clock', name='Plenty Clock', id='org.plentysoftware.clock', repo='plenty-clock', colour='#3B4A57',
         lang='rust',  # rewritten in Rust on Plenty Core (0.21.0): its GitHub topics say rust, not kotlin
         category='Time', licence='GPL-3.0-only',
         summary='Alarms, timers, a stopwatch and world clocks',
         tagline='Alarms, timers and world clocks.',
         intro='Plenty Clock has your alarms, timers, stopwatch and world clocks in one simple app, and can keep '
               'them on your own Plenty Connect server so a new phone has them straight away. Rebuilt in Rust from '
               '0.21.0, with everything it did before.',
         features=[
             ('Wake-up and standard alarms', 'A wake-up alarm has a colourful sleep wheel (green for 7 to 9 hours, '
                                             'yellow a bit under, red well under), bedtimes between sleep cycles and '
                                             'a bedtime reminder. A standard alarm is for everything else.'),
             ('Alarms your way', 'Repeat on the days you pick, or ring on a set date. Your own sound (wake-up '
                                 'music from Plenty Music is coming back soon: until then such an alarm rings with '
                                 'the phone\'s alarm sound), getting louder slowly, five vibration patterns, snooze '
                                 'length, a snooze limit and snoozes that get shorter.'),
             ('Groups and pausing', 'Put alarms in groups ("Work week", "Night shift") and turn a whole group on or '
                                    'off. Pause every alarm until a day you pick, skip public holidays, or turn off '
                                    'just the next ring from the "upcoming alarm" notice.'),
             ("Prove you're awake", 'Type a word (or shake the phone) before an alarm stops, slide to stop so a '
                                    'sleepy tap can\'t, and "Are you awake?" a few minutes later.'),
             ('Morning read-out', "After a wake-up alarm, a good morning read aloud: the date, the weather, today's "
                                  'calendar and to-dos, your next alarm and a thought for the day.'),
             ('Home Assistant', 'An alarm can start a scene as it rings ("Wake up"), lights can come on slowly '
                                'before you wake, and alarm events can run your own automations, through Plenty '
                                'Connect or straight to Home Assistant.'),
             ('Next up', 'Your next alarm at the top of the screen, a note if an alarm was missed, and (if you turn '
                         'it on) your next calendar event.'),
             ('Rings after a restart', "Alarms ring even if the phone restarted overnight and hasn't been unlocked "
                                       'yet.'),
             ('Timers', 'As many as you like at once, named, repeating if you like, and saved timers you can add, '
                        'change and reorder. Plus an interval timer for workouts.'),
             ('Stopwatch', 'Laps with the fastest and slowest marked, still running when you close the app. Save '
                           'laps and time with a name, then share them or save them as a file.'),
             ('World clocks', 'Other cities with how far ahead or behind they are, and Compare times: slide to any '
                              'time and see it everywhere.'),
             ('Bedside', "A big, dim nightstand clock (also the phone's screen saver), two home-screen widgets, a "
                         'quick settings tile and app-icon shortcuts.'),
             ('Plenty Connect', "Alarms, groups, timers, saved times, cities and Clock's settings saved to your "
                                'household server, and back on a new phone straight away. Sync and back up with your '
                                "household's own server, over an encrypted link. Scan its QR code once and every "
                                'Plenty app on the phone can join; an app installed later says Welcome back and '
                                'joins with a tap. Syncs every 15 minutes (or as often as you pick) and a few '
                                'seconds after you change something.'),
             ('Sync with your other phone', 'no server needed. Pair two phones once with a QR code, and your alarms, '
                                            'timers, world clocks and settings stay the same on both, encrypted, '
                                            'over your Wi-Fi (or through a folder you pick).'),
             ('Share with someone', "give an alarm or a world clock to someone else's phone with a QR code (hold it "
                                    'in the list, then Share with someone).'),
                          ('Alarms might not ring?', 'If something would stop your alarms ringing (notifications off, alarm '
                                        'volume at 0, battery saving), a card on the Alarms tab says so, with '
                                        'Fix it.'),
             ('Choose what Clock sends', 'Four switches for Plenty Connect and your other phones: alarms and '
                                         'groups, timers and saved times, world clocks, and settings. A note says '
                                         'what never leaves this phone.'),
             ('Little extras', 'Quick nap, Make a copy, +1 min on a ringing timer, volume buttons, flip or shake to '
                               'snooze, and Big words and buttons on the ringing screen.'),
             FAMILY_DATA,
             FAMILY_LOOK,
             FAMILY_PRIVACY,
             FAMILY_TINKER,
         ],
         privacy='No ads, no account, no analytics, no tracking. Your data stays on your phone, and on your own '
                 'Plenty Connect server if you join one (or your other phone, if you pair them).\n\nClock only goes '
                 "online for what you turn on: the morning read-out's weather from "
                 '[Open-Meteo](https://open-meteo.com) (it sees only the place you chose, or nothing when Plenty '
                 'Weather shares its forecast), Home Assistant (through your Plenty Connect server, or straight to '
                 'your own Home Assistant; plain http only on your home network), and your Plenty Connect server.',
         credits=[]),
    dict(slug='calculator', name='Plenty Calculator', id='org.plentysoftware.calculator', repo='plenty-calculator',
         lang='rust',  # rewritten in Rust on Plenty Core (0.21.0): its GitHub topics say rust, not kotlin
         no_connect=True,  # nothing to sync: no Plenty Connect and no phone sync
         colour='#B3471D', category='Science & Education', licence='GPL-3.0-only',
         summary='A simple calculator, with scientific keys when you need them',
         tagline='Sums, conversions and currency.',
         intro='Plenty Calculator is a clean calculator that grows into a full toolkit: Basic and Scientific, a '
               'converter with 18 kinds of units (currency included), and 16 everyday tools, from GST, tip and '
               'split and loans to pay, time maths, power cost, paint and statistics. Everything works offline; '
               'only currency goes online, and only once you turn it on. Rebuilt in Rust from 0.21.0, with '
               'everything it did before.',
         features=[
             ('Switch to', 'tap the name in the top bar for every mode and tool in one place, in groups, with a '
                           'search and your recent ones first.'),
             ('Answers as you type', 'See the answer before you press equals.'),
             ('Scientific', 'Trig in degrees or radians, powers, roots, logs, factorials, π and e, plus memory keys '
                            '(MC, MR, M+, M−). Turn your phone on its side and every key shows at once.'),
             ('Answers as fractions', '0.75 as 3/4, 1.5 as 1 1/2, with the a/b key or in settings.'),
             ('Converter', 'currency, length, weight, temperature, volume (Australian cups and 20 mL tablespoons), '
                           'area (squares and acres), speed, time, data, internet speed, fuel use, power, energy, '
                           'pressure, angle, force, torque and frequency. Type in either box, swap, save the ones '
                           'you use, and send an answer to the calculator.'),
             ('Tools', 'GST (rate changeable in settings), percent and discount, tip and split, date maths (days '
                       'between dates, working days, add or take away), loan repayments and savings, unit price '
                       '(which pack is cheaper), trip cost (fuel or electric), and number bases (decimal, hex, '
                       'binary, octal).'),
             ('New tools', 'Pay (hourly to yearly), Time maths (shift length, add up the week, add or take away '
                           'hours), Power cost, Paint and materials (with tiles and concrete), Speed, distance and '
                           'time, Ratio and scaling, Statistics, and Equations. Round cash to 5c is an option.'),
             ('History', 'Your past sums on their own screen, searchable, with pins for the ones you keep coming '
                         'back to. Hold to choose several, then pin, copy or delete them. Deleted sums go to the '
                         'recycle bin for 30 days.'),
             ('Copy and Paste', 'Hold the sum to copy the answer, paste a number or sum from anywhere, or convert it.'),
             ('Widget, tile and shortcuts', 'a working calculator on your home screen, a Quick Settings tile, and '
                                            'icon shortcuts to the converter, GST and tip and split.'),
             ('Percentages done properly', '200 + 10% is 220.'),
             ('Offline', 'Only currency goes online, only once you turn it on, and only for public exchange rates. '
                         "Plenty Calculator doesn't sync and never joins Plenty Connect: there's nothing to sync."),
             ('Your data', 'choose what to export (history, memory and saved conversions, your settings) to a file, '
                           'or transfer everything between devices by QR code over your own Wi-Fi.'),
             ('Backups', 'once a day (or once a week) to a folder you choose, locked with a password if you like; '
                         'it keeps the newest 7 (4 for weekly), or as many as you choose.'),
             ('Screenshots off to start with', 'so nothing private ends up in your photos. Try one and Calculator '
                                               'asks once whether to allow them (Settings › Privacy and security).'),
             ('Numbers the way your region writes them',
              '1,284.5 in Australia, 1.284,5 in Germany, 1 284,5 in France (Settings › Language and region). Money '
              'in the tools uses the currency in Settings › Format.'),
             '**Make it yours** and **Accessibility**: its own colours or the Plenty Apps family colours, any colour '
             'from a wheel, corners, spacing, light, dark or true black, text size, contrast and more. Add the '
             'widget or the Quick Settings tile from Make it yours.',
             FAMILY_PRIVACY,
             ('For tinkerers', 'export just your settings as a readable JSON file (Your data › Choose what to '
                               'export), bring them into another phone, and see exactly what the app stores.'),
         ],
         privacy='No ads, no account, no analytics, no tracking, and no Plenty Connect: Plenty Calculator sends '
                 'nothing about you anywhere, and your sums stay on your phone. The only time it uses the internet '
                 'is to fetch public currency rates from Frankfurter, and only once you turn currency on. **Transfer '
                 'between devices** goes straight to your other phone over your own Wi-Fi, encrypted. The camera is '
                 "only used to scan the other phone's code when you transfer between devices.",
         credits=[],
         credits_note='Currency rates from [Frankfurter](https://frankfurter.dev), an open-source service gathering central '
                      'banks\' reference rates.'),
    dict(slug='voice-recorder', name='Plenty Voice Recorder', id='org.plentysoftware.recorder', repo='plenty-voice-recorder',
         lang='rust',  # rewritten in Rust on Plenty Core (0.21.0)
         colour='#8C1D2C', category='Multimedia', licence='GPL-3.0-only',
         summary='Record in any format and transcribe on your phone. Private, no account.',
         tagline='Record it now, read it back later.',
         intro='Plenty Voice Recorder records voice notes, meetings, lectures and ideas in the format you want, '
               'writes down what was said on the phone itself (nothing is sent anywhere), keeps recording with the '
               'screen off, and can save every recording to your own Plenty Connect server. Rebuilt in Rust from 0.21.0, '
               'with everything it did before, and transcription now on 32-bit phones too.',
         features=[
             ('One tap to record', 'from the app, a Record button on the home screen, or a Record tile in quick '
                                   'settings. Pause, carry on, mark a moment, then save or throw it away. It pauses '
                                   'for a phone call and carries on after.'),
             ('Every format', "M4A (small, plays everywhere), WAV, FLAC (every bit kept, half WAV's size), MP3 and "
                              '3GP. Sample rates from 8 to 48 kHz, mono or stereo. Set your defaults, or change any '
                              'of them for one recording just before it starts.'),
             ('Any microphone', "the phone's own, a wired or USB microphone, or a Bluetooth headset. Background "
                                'noise reduction and steady volume, if the phone has them.'),
             ('Transcription on the phone', "what's said is written down as you record (or later, for any "
                                            "recording), with OpenAI's Whisper fine-tuned by FUTO and whisper.cpp. "
                                            'Nothing you say leaves the phone. Download English-39, English-74 '
                                            '(recommended) or English-244 with one tap, or import your own model. '
                                            'Turn it on and off while recording to write down just the part you want.'),
             ('Transcripts you can use', 'tap a time to play from there, fix a word or delete a line, copy it, share '
                                         'it (to Plenty Notes or any app), or save it as text or subtitles (.srt, '
                                         '.vtt). Search finds words inside transcripts too.'),
             ('Details', 'a description, who recorded it and on what, the format, sample rate, channels, bit rate, '
                         'length, size, when, and (if you switch it on) where.'),
             ('Play back', 'a waveform with your markers, skip back and forward, speed from 0.75× to 2×, and skip '
                           'silence.'),
             ('Trim and cut', 'keep just a part, or take a part out. Save it as a new recording, or replace the old '
                              'one (which goes to the recycle bin for 30 days). The transcript and markers move with '
                              'the sound.'),
             ('Never lost', 'If the phone fills up or the app is closed, what it has so far is saved (WAV, FLAC and '
                            'MP3 keep everything up to a few seconds before).'),
             ('Name and find', 'Give recordings names and descriptions, star the ones that matter, and search them.'),
             ('Share with someone', 'send a recording at full quality to another app (Quick Share, Bluetooth, '
                                    'messages), or by QR code to a phone nearby (same Wi-Fi, encrypted, no server), '
                                    'or share it with people on Plenty Connect, each able to edit it or only listen.'),
             ('Sync with your other phone', 'pair two phones once with a QR code and your recordings, transcripts '
                                            'and markers stay in step over Wi-Fi, encrypted, with no server. Or sync '
                                            'through a folder (**Settings › Plenty Connect › Other ways to sync**).'),
             ('Move them all', 'Save every recording to a folder as ordinary sound files, or add recordings from one.'),
             ('Plenty Connect', 'Every recording saved to your household server (long ones go up in pieces that '
                                'carry on after a dropped connection), with its transcript and markers, shared with '
                                'the household or just some people if you like, or kept on this phone only. Where a '
                                'recording was made is yours alone: nobody you share it with sees it.'),
             FAMILY_CONNECT,
             ('Your data', 'export everything (or just what you tick) to a file, any size, or move it to a new phone '
                           'by QR code over Wi-Fi.'),
             FAMILY_LOOK,
             FAMILY_PRIVACY,
             ('For tinkerers', 'export just your settings as a readable file, bring them into another phone, and see '
                               'exactly what the app stores (**Settings › Your data**).'),
         ],
         privacy='No ads, no account, no analytics, no tracking. Your data stays on your phone, and goes only where '
                 'you send it: your own Plenty Connect server if you join one, your other phone or a folder if you '
                 'set that up, or someone you share a recording with. Transcription happens on the phone: what you '
                 'say is never sent anywhere. The only other thing the app ever downloads is a transcription model, '
                 'from FUTO, when you tap one. Location is only saved with recordings if you switch it on, and is '
                 'never sent anywhere but your own server.',
         fdroid_note='Transcription models are downloaded from FUTO (keyboard.futo.org) only when you tap one in Settings, '
                     'Transcription: they\'re Apache-2.0 (FUTO\'s fine-tune of OpenAI\'s Whisper), checked against their '
                     'SHA-256, and nothing about you is sent. The app is 16 to 26 MB (by phone type) because transcription and MP3 '
                     'recording are built in.',
         credits=[],
         credits_note=('- [whisper.cpp](https://github.com/ggml-org/whisper.cpp) (MIT), through [whisper-rs](https://codeberg.org/tazz4843/whisper-rs) (Unlicense): transcription on the phone.\n'
                       "- [FUTO's Whisper models](https://keyboard.futo.tech/voice-input-models) (Apache-2.0, fine-tuned from OpenAI's Whisper): downloaded from FUTO only when you choose one. None comes with the app.\n"
                       '- [LAME](https://lame.sourceforge.io) 3.100 (LGPL-2.0), through [mp3lame-encoder](https://github.com/DoumanAsh/mp3lame-encoder) (LGPL-3.0): MP3 recording.\n'
                       '- [Symphonia](https://github.com/pdeljanov/Symphonia) (MPL-2.0): reading recordings to play, trim and transcribe them.')),
    dict(slug='wallet', name='Plenty Wallet', id='org.plentysoftware.wallet', repo='plenty-wallet',
         lang='rust',  # rewritten in Rust on Plenty Core (0.21.0)
         colour='#5C3A21', category='Money', licence='GPL-3.0-only',
         summary='Loyalty cards, passes, tickets and ID cards in one wallet',
         tagline='Cards and tickets, ready at the till.',
         intro='Plenty Wallet keeps your loyalty cards, memberships, tickets and passes together, ready to scan '
               'at the till or the gate. It opens Apple Wallet passes (.pkpass) for flights, games and events, keeps '
               'ID cards locked behind your fingerprint, and can save everything to your own Plenty Connect server. Rebuilt in Rust from 0.21.0.',
         features=[
             ('Add anything', 'Scan a barcode, use a photo or screenshot, type the number, or open a .pkpass or PDF '
                              'ticket. A PDF with several tickets gives one pass per ticket, each with its page.'),
             ('Every barcode', 'QR, Code 128, EAN, PDF417, Aztec, Data Matrix, UPC, Code 39 and more, at full '
                               'brightness.'),
             ('Passes', 'Boarding passes, game and cinema tickets with their gate, seat and time and their own logo, '
                        'updated by whoever issued them (on any connection, https only), and a reminder on the day: 3 hours before a flight, 2 '
                        'hours before anything else.'),
             ('Gift cards', "Say how much is on it when you add it. **Update balance** takes what's left or what you "
                            "spent, and works out the other. Each update is kept in the card's **Balance history**. Reminders when it's low or about to run out with money "
                            'on it, if you turn them on.'),
             ('Add to calendar', "A pass's day and time, or the day a card runs out. With Plenty Connect it goes "
                                 'straight onto your own calendar on your server (a card running out gets a reminder '
                                 "two weeks before); without it, into any calendar app on your phone. Never a card's "
                                 'number or barcode.'),
             ('Quick Settings tile, widget and shortcuts', 'Swipe down, tap Wallet, and the card you need opens: a '
                                                          'pass on the day, otherwise your starred card. The widget '
                                                          "shows today's pass first, then your most used cards. Hold "
                                                          'the icon for Add a card and the cards you use most.'),
             ('ID cards', 'A licence or Medicare card, locked until you unlock with your fingerprint, face or PIN, '
                          'never shared, kept out of screenshots, and kept on this phone only if you like.'),
             ('Move in, move out', 'Imports Catima, FossWallet and PassAndroid backups, spreadsheets, PDF tickets '
                                   'and pictures of barcodes; **Choose what to export** lets you tick exactly which '
                                   "cards go to Plenty Wallet's own file, Catima, .pkpass or .csv."),
             ('Plenty Connect', 'Your cards on your household server, each shared with the household or just some '
                                'people if you like. ID cards are never shared.'),
             ('Share with someone', 'send a card or pass to a phone nearby with a QR code (photos and pass included, '
                                    'straight from phone to phone), or through any app. Never an ID card.'),
             ('Sync with your other phone', 'no server needed. Pair two phones once with a QR code and your cards '
                                            'and passes (with their photos) stay in step over your Wi-Fi, encrypted, '
                                            'or through a folder you pick (Settings › Plenty Connect › Other ways to '
                                            'sync). ID cards kept on this phone only stay out of it.'),
             FAMILY_CONNECT,
             FAMILY_DATA,
             FAMILY_LOOK,
             FAMILY_PRIVACY,
             FAMILY_TINKER,
         ],
         privacy='No ads, no account, no analytics, no tracking. Your data stays on your phone, and on your own '
                 'Plenty Connect server if you join one. Plenty Wallet only ever connects to: your Plenty Connect '
                 "server (if you join one), your other phone on your own Wi-Fi (if you pair them), a pass's issuer "
                 'when it checks for a new gate or time (over https only; you can turn this off in Settings › Pass '
                 'updates), and a phone nearby you send a card to. ID cards are never shared, and with **Keep ID '
                 'cards on this phone only** they never leave this phone unless you export them yourself.',
         credits=[('ZXing', 'https://github.com/zxing/zxing')]),
    dict(slug='music', name='Plenty Music', id='org.plentysoftware.music', repo='plenty-music',
         lang='rust',  # rewritten in Rust on Plenty Core (0.21.0)
         colour='#1D4ED8', category='Multimedia', licence='GPL-3.0-only',
         summary='Your own music, from this phone, Jellyfin, Navidrome or your NAS',
         tagline='Your own music, from home or the phone.',
         intro='Plenty Music is a normal music player for the audio files downloaded to your phone, and it also plays your own library '
               'from Jellyfin, Navidrome or any Subsonic server and from folders on your NAS, all in one familiar app. Hear a song you like? '
               'Listen names it, plays it if you already have it, and can ask your server to get it. Rebuilt in Rust from 0.21.0.',
         features=[
             ('A normal music player too', 'With no server at all, Plenty Music plays the audio files downloaded to your phone: albums, artists, '
                                           'playlists, a queue, gapless playback and the equaliser all work on their own.'),
             ('All your music together', 'Jellyfin, Navidrome and Subsonic servers, WebDAV folders on your NAS, and the songs on this phone, '
                                         'merged into one library with no doubles.'),
             ('Plays nearly everything', 'MP3, AAC, ALAC, FLAC, Ogg Vorbis, WAV, AIFF, WebM and Matroska on the phone. '
                                         'Anything else (Opus, WMA, APE, WavPack, DSD and more) plays from Jellyfin '
                                         'and Navidrome, which convert it as it plays.'),
             ('Sounds right', 'Gapless playback, a 10-band equaliser saved for each pair of headphones or speaker, '
                              'volume levelling and a sleep timer.'),
             ('Android Auto', "your pins, Liked songs, playlists, albums, artists and downloads on the car's screen, "
                              'and "Hey Google, play … on Plenty Music".'),
             ('Home your way', 'pin albums, artists and playlists; choose which sections Home shows and in what '
                               'order, and which tab it opens on. Recently played and pinned items sit at the top of '
                               'Library too.'),
             ('Offline mode', 'one switch shows only downloaded songs and music on the phone, and nothing is fetched.'),
             ('Carry on elsewhere', 'start a song on your phone and pick it up at the same spot on your tablet '
                                    '(through Plenty Connect 0.20.0 or newer).'),
             ('Share with someone', 'send a song, album or playlist as a link, by QR code or any app.'),
             ('Sync with your other phone', 'your sources, pins and settings, end to end encrypted between your own '
                                            'two phones on the same Wi-Fi (Settings › Plenty Connect › Other ways to '
                                            'sync). Never the music itself.'),
             ('Widgets', 'Now playing on your home screen, and a one-tap Listen button.'),
             ('Listen', 'Names the song playing around you, plays it from your library if you have it, or opens it '
                        'in Apple Music, Spotify, YouTube Music, Qobuz, Tidal and more.'),
             ('Request', 'Ask for a song, album or whole artist and Plenty Connect sends it to Lidarr, with approval '
                         'if the household wants it.'),
             ('Discover', 'Recently added songs, albums and artists, new releases from artists you have, and your '
                          'requests.'),
             ('Smart downloads', 'Keeps your favourites and most-played songs on the phone, within a limit you set.'),
             ('Your server stays in charge', "Likes are your server's favourites, playlists are its playlists and "
                                             'plays are reported to it, so the Jellyfin app sees the same. Share '
                                             'playlists with people on your Jellyfin server.'),
             ('No lock-in', 'Import playlists from Spotify, Apple Music, M3U, XSPF, JSPF or CSV, with a check screen '
                            'for near matches, and export any playlist the same ways.'),
             ('Jam and speakers', "Friends on the same Wi-Fi add songs to the queue from their phone's browser, and "
                                  'music plays on Music Assistant and DLNA speakers.'),
             ('Your listening story', 'What you played most, by week, month and year, kept on your phone.'),
             ('Car mode and alarms', 'Big buttons that open by themselves when the phone connects to your car, and '
                                     'Plenty Clock can wake you to a playlist.'),
             FAMILY_CONNECT,
             FAMILY_DATA,
             FAMILY_LOOK,
             FAMILY_PRIVACY,
             FAMILY_TINKER,
         ],
         credits=[],
         credits_note=('- [Symphonia](https://github.com/pdeljanov/Symphonia) (MPL-2.0): reading songs on the phone.\n'
                       '- [LRCLIB](https://lrclib.net/): lyrics. [MusicBrainz](https://musicbrainz.org/): new releases.'),
         extra_note='Listen sends a short fingerprint of the sound (never the recording) to a song-recognition service to '
                    'name the song. A coming update moves it to services that officially allow it (AudD or ACRCloud, with '
                    'your own key). Lyrics come from LRCLIB and new releases from MusicBrainz.'),
    dict(slug='recipes', name='Plenty Recipes', id='org.plentysoftware.recipes', repo='plenty-recipes',
         lang='rust',  # rewritten in Rust on Plenty Core (0.21.0)
         colour='#2E4A2A', category='Science & Education', licence='GPL-3.0-only',
         summary='Recipes, meal plans and cooking timers, from links, scans or your own',
         tagline="What's for dinner, and what to buy.",
         intro="Plenty Recipes keeps the family's recipes together: saved from a link, scanned from a cookbook, "
               "pasted from a message or written yourself. Find something by what's in the fridge, the time you have "
               "or how much effort you feel like, plan the week's meals, and cook with timers that ring like an "
               'alarm. It can share everything with your household through your own Plenty Connect server. Rebuilt in Rust from 0.21.0.',
         features=[
             ('From a link', "Share a recipe page from your browser (or paste the link) and it's saved with its "
                             'photo, ingredients and steps.'),
             ('Scan a cookbook', 'Photograph page after page, or bring in a PDF: every recipe is read on the phone '
                                 'and split out on its own, with its page kept beside it. A long scan carries on in '
                                 'the background and can be kept for later.'),
             ('A real editor', "Tidy boxes or one page of plain text, highlighted lines the scan wasn't sure of, "
                               'fractions, °F to °C and cups to grams.'),
             ('Find', 'By ingredients (tomato finds tomato pasta, bruschetta and shakshuka), by the time you have, '
                      'and by effort.'),
             ('Cook', 'Step by step, big and clear, with a timer button on every step that has a time in it. Timers '
                      'ring through silent and Do Not Disturb, with Pause, +1 min and Stop on the notification. With messy '
                     'hands: tap either half of the step, swipe, or use the volume keys; and make the text bigger.'),
             ('Meal plan', "The week at a glance, shared with the household, and the week's shopping list added up."),
             ('Shopping list', "Send a recipe's ingredients (or the whole week's) to your shopping list, changing "
                               "each name first so it matches what you buy. It goes to Home Assistant's shopping "
                               'list (through your Plenty Connect server, or straight from the app), where Restock '
                               'picks it up too, or to a list in the app on its own Shop tab.'),
             ('Cooking history', '"We cooked this" (or finishing a recipe step by step) keeps a log; each recipe '
                                 "shows when it was last made, and you can sort by what you haven't cooked lately."),
             ('Nutrition per serve', 'Filled in from recipe pages that give it, or typed in yourself.'),
             ('Print or share', "A clean A4 card of a recipe, the week's plan with its shopping list, or a whole "
                                'book, as a PDF.'),
             ('Shortcuts', 'Hold the icon for Add a recipe, This week\'s plan and Shopping list.'),
             ('Today widget', "Today's meals on your home screen; tap one to open the recipe."),
             ('Amounts your way', 'As written, or converted to your units from Settings › Format: metric (g, ml, °C) '
                                  'or US (cups, oz, °F), without changing the recipe.'),
             ('Tablets and sideways', "Recipes, plan days and books as tiles, and a recipe's ingredients beside its "
                                      'method.'),
             ('Books', 'Scanned cookbooks, PDF books and your own collections, with Mealie, Nextcloud Cookbook, '
                       'Paprika and Tandoor imports.'),
             ('Household sharing', 'Recipes, whole books and the plan on your household server: private, the whole '
                                   'household, or just some people, each able to edit or only view. A recipe added '
                                   'to a shared book is shared with it.'),
             ('Share with someone, once', 'send a recipe or a whole book to a phone nearby with a QR code (over '
                                          'Wi-Fi), or through another app, no server needed.'),
             ('Your other phone', 'keep your recipes (with their photos), books, meal plan and shopping list in step '
                                  'with your other phone without a server (paired once with a QR code, encrypted, '
                                  'over Wi-Fi), or through a folder you both sync (Settings › Plenty Connect › Other '
                                  'ways to sync).'),
             FAMILY_CONNECT,
             ('Your data', 'export and import with tick boxes for exactly what goes in (your settings file too), and '
                           'moving to a new phone by QR code over Wi-Fi.'),
             FAMILY_LOOK,
             FAMILY_PRIVACY,
             ('For tinkerers', 'save your settings as a readable JSON file (Your data › Choose what to export), '
                               'bring them into another phone, and see exactly what the app stores (Your data › '
                               "What's stored)."),
             ('Send feedback', 'email support (no account needed) or open a GitHub issue, whichever suits you.'),
         ],
         privacy='No ads, no account, no analytics, no tracking. Your data stays on your phone, and on your own '
                 'Plenty Connect server if you join one.\n\nWhat Plenty Recipes reaches over the network, and '
                 'nothing else:\n\n- **Recipe links you give it**, and their photos. A page out on the internet '
                 "can't send the phone on to an address on your home network, and a link another app sends in is "
                 "only fetched straight away when it's out on the internet.\n- **Your own Plenty Connect server**, "
                 'if you join one, over its encrypted link.\n- **Your other phone**, only if you pair it (Other ways '
                 'to sync): straight to it on your Wi-Fi, encrypted, or through a sync folder you pick (locked with '
                 'a password).\n- **Home Assistant**, only if you use it for the shopping list: through your Plenty '
                 'Connect server, or straight from the app with an address and a long-lived access token. That token '
                 "is sealed with a key in the phone's keystore and is never in backups, exports, settings files or "
                 'anything sent to the server or another phone. Plain http is only allowed for addresses on your '
                 'home network (or Tailscale, or .local), and a name is checked to still point there each time. A '
                 'recipe link given as plain http to a site out on the internet is fetched over https.\n\nScans and '
                 "PDFs are read on the phone. Photos are picked one at a time with Android's photo picker, so the "
                 "app never sees the rest of your photos. Plenty Recipes' own shopping list stays on the phone, and "
                 'your other phone if you pair them (not backed up, and not on Plenty Connect). Your cooking history '
                 "goes in your backups with your recipes. Only a PDF card you choose to print or share, the camera's "
                 'photo and a scanned page opened in the photo viewer can ever be handed to another app.',
         credits=[],
         credits_note=('- [ocrs](https://github.com/robertknight/ocrs) and [RTen](https://github.com/robertknight/rten), by Robert Knight (MIT or Apache-2.0): reading scanned pages on the phone.\n'
                       '- [Ocrs models](https://github.com/robertknight/ocrs-models) by Robert Knight (CC BY-SA 4.0, trained on the HierText dataset by Google Research): built into the app, checked against their SHA-256.')),
    dict(slug='files', name='Plenty Files', id='org.plentysoftware.files', repo='plenty-files',
         lang='rust',  # rewritten in Rust on Plenty Core (0.21.0)
         colour='#8A5A14', category='System', licence='GPL-3.0-only',
         summary='A private file manager with clouds, a document scanner and PDF editing',
         tagline='Your phone\'s files and your clouds.',
         intro='Plenty Files brings this phone, SD cards, USB drives and your own clouds (Nextcloud, OpenCloud, your '
               'NAS) together in one private file manager. Scan documents, rearrange and split PDFs, edit text, '
               "free up space safely and send files to phones nearby. Your files never go anywhere you didn't send "
               'them. Rebuilt in Rust from 0.21.0.',
         features=[
             ('Browse', 'Downloads, Images, Videos, Audio, Documents and Apps at a tap; Favourites, a Safe folder '
                        'and the Bin; this phone, SD cards and USB drives (with eject), and your clouds, all on one '
                        'page.'),
             ('Clouds and network shares', 'Nextcloud, OpenCloud, ownCloud and Seafile; WebDAV, SFTP, FTP/FTPS and S3-compatible storage; import remotes '
                                           'from an rclone config. Any folder another app offers (Google Drive, '
                                           'OneDrive, Dropbox apps) opens too. Browse, open, upload, download, '
                                           'rename and delete.'),
             ('Scan', 'Finds the page, straightens it and cleans it up (colour, grey or crisp black and white), even '
                      'crinkled receipts. Take each page yourself, or switch Auto on and it takes the page when you '
                      'hold still (once per page). Save as a PDF or pictures to any folder or cloud. PDFs can have '
                      'their words read on the phone and laid under the picture, so you can select, copy and search '
                      'them anywhere.'),
             ('PDFs', 'Read and find words; add PDFs together, split, reorder, turn or remove pages. A clear Save '
                      "as soon as something's changed, every change can be undone, and saving over the original puts "
                      'the old version in the bin. (Marking up, signing and filling in forms come back in a later '
                      'version.)'),
             ('Opens almost anything, right in the app',
              'Word, Excel and PowerPoint (and OpenDocument, RTF and CSV) to read, e-books (EPUB), Markdown, '
              'pictures, songs and videos; look inside zip, 7z, tar and other archives and take things out safely (RAR opens in another app). '
              'Calendar invites, contact cards and passes go straight to Plenty Calendar, Contacts and Wallet when '
              'you have them. Apps (APKs) show what they are and what they ask for before you install. File info '
              'shows a SHA-256 checksum. A settings page walks you through making Plenty Files the app that opens '
              'them.'),
             ('Search inside documents', 'Search finds PDFs, Word, Excel, PowerPoint, text and e-books by the words '
                                         'in them, from a small list kept on the phone.'),
             ('Text and Markdown', 'Open and edit text, Markdown, JSON and other plain-text files. Zip files in and '
                                   'out (with passwords), tucked away in the menu.'),
             ('Clean', 'A storage map, then clean-up you check first: junk, duplicates, large files, old screenshots '
                       'and downloads, installed APKs and app caches. Nothing is ticked that you might want, and '
                       'everything goes to the bin for 30 days.'),
             ('Share', 'Send to phones and computers nearby over Wi-Fi (works with the LocalSend app), by QR code, '
                       'by Bluetooth or with any app. Receiving asks you first, every time. Through your Plenty '
                       "Connect server, send full-quality files to someone in your household even when you're not "
                       'home, sealed on your phone so only their phones can open them (up to 2 GB each to start; '
                       "your server's admin can change that)."),
             ('Safe folder', 'Files only Plenty Files can see, behind your fingerprint or screen lock. It asks every '
                             "time, however it's opened (a favourite, a shortcut, another app), locks again when "
                             "you've been away a couple of minutes, and stays shut while another app is choosing a "
                             'file.'),
             ('Plenty Connect', 'Your settings and saved clouds (never their passwords) follow you to your other '
                                'phones through your own server. Your settings can also go straight to your other '
                                'phone over Wi-Fi, or through a folder (Settings › Plenty Connect › Other ways to '
                                'sync). Your files are never sent to it, and nor is anything about one phone (its '
                                'folders, root access, its name for nearby sharing). A reinstall or a new phone gets '
                                'your clouds back, and a cloud you remove is removed on your other phones too.'),
         ],
         credits=[],
         credits_note=('- Phones nearby speak the open [LocalSend](https://localsend.org/) protocol.\n'
                       '- [lopdf](https://github.com/J-F-Liu/lopdf) and pdf-writer (MIT): PDF pages. [russh](https://github.com/Eugeny/russh) (Apache-2.0) and suppaftp (Apache-2.0 or MIT): SFTP and FTP. sevenz-rust2, tar, zip and friends: archives. [Symphonia](https://github.com/pdeljanov/Symphonia) (MPL-2.0): songs.\n'
                       '- [ocrs](https://github.com/robertknight/ocrs) and the [Ocrs models](https://github.com/robertknight/ocrs-models) by Robert Knight (MIT or Apache-2.0; models CC BY-SA 4.0, trained on the HierText dataset by Google Research): reading words in scans on the phone.')),
    dict(slug='weather', name='Plenty Weather', id='org.plentysoftware.weather', repo='plenty-weather',
         lang='rust',  # rewritten in Rust on Plenty Core (0.21.0)
         colour='#1D5FA6', category='Science & Education', licence='GPL-3.0-only',
         summary='Weather from the Bureau of Meteorology, with radar and warnings',
         tagline='Forecasts, radar and warnings from the BOM.',
         intro="Plenty Weather puts the Bureau of Meteorology's forecasts, live radar and warnings in one "
               'private app, with Open-Meteo filling in the rest and covering everywhere outside Australia. No '
               'account, no ads and no tracking: your places stay on your phone. Rebuilt in Rust from 0.21.0.',
         features=[
             ('Today', 'One long page: the next hours, rain in the next two hours, the week ahead, and tiles for '
                       'wind, rain, air quality, humidity, UV, visibility, pressure, sunrise and sunset, the moon '
                       'and more.'),
             ('Hourly and week', 'A chart of the next two days, and every day of the week with its rain, wind, UV '
                                 'and fire danger.'),
             ('Live radar from BOM', "The Bureau's own radar pictures from the radar nearest you (or any radar you "
                                     "pick), at 64, 128, 256 or 512 km, on BOM's own map with towns and range rings, "
                                     'played back over the last hour. Pinch to zoom.'),
             ('Warnings', 'Storm, cyclone, flood, fire and heat warnings for your places, with a notification when '
                          'one is issued, and urgent ones able to come through Do Not Disturb.'),
             ('Your places', 'Where you are, a search, a point on the map, a place shared from Plenty Maps or any '
                             'map app (Google Maps, Apple Maps, OpenStreetMap, Waze, HERE, Bing, OsmAnd, Organic '
                             'Maps, CoMaps), or coordinates. Swipe between them. Places outside Australia '
                             'are named by OpenStreetMap if you allow it, or by their coordinates.'),
             ('Share a place', 'give one of your places to anyone, as a QR code their camera reads, or by Bluetooth, '
                               'a message or another app. Nothing goes through a server.'),
             ('Your choice of source', 'The Bureau first in Australia, then Open-Meteo: the free service, your own '
                                       'key, or your own Open-Meteo server. Pick the forecast model too.'),
             ('Widgets', 'Each widget shows the place you pick, now only or with the next five days, on the app '
                         'colour, dark, light or see-through, and keeps itself up to date.'),
             ("Today's forecast for your other Plenty apps",
              "Plenty Clock can read today's forecast for your first place aloud when you stop a morning alarm. Only "
              'Plenty apps can read it, and you can turn it off.'),
             ('Like the family', 'The same look, settings (in the same order), recycle bin and Export everything as '
                                 'the other Plenty apps, a Permissions page that shows what Weather may use, and a '
                                 'connection check that shows which weather service is slow or out. Temperature, '
                                 'rain and distance units come from Format, like every Plenty app.'),
             ('Plenty Connect', 'your places and settings (never the weather itself) synced and backed up with your '
                                "household's own server, over an encrypted link, so a new phone gets them back. Scan "
                                'its QR code once and every Plenty app on the phone can join; an app installed later '
                                'says Welcome back and joins with a tap. Syncs every 15 minutes (or as often as you '
                                'pick) and a few seconds after you change something.'),
             ('Sync without a server', 'sync through a folder you pick (a USB stick, Syncthing, a cloud folder), '
                                       'locked with a password. (Pairing two phones over your Wi-Fi is coming back '
                                       'in a later version.)'),
             FAMILY_DATA,
             FAMILY_LOOK,
             ('Privacy and security', 'App lock (fingerprint, PIN or pattern), Hide from screenshots, and whether '
                                      "other Plenty apps may read today's forecast."),
             ('For tinkerers', 'save your settings as a readable JSON file (Settings › Your data), bring them into '
                               'another phone, and see exactly what the app stores.'),
         ],
         privacy='No ads, no account, no analytics, no tracking. Your data stays on your phone, on your own Plenty '
                 "Connect server if you join one (private to you there, though your household's admins can see them until end-to-end encryption arrives), and in a sync folder if "
                 'you pick one.\n\nWeather asks the Bureau of Meteorology and Open-Meteo about the places you add, '
                 "straight from your phone: only the place is sent, nothing about you. BOM's radar pictures come "
                 "from BOM's public radar server, which only offers them unencrypted (only which radar is asked "
                 'for). A short map link (like `maps.app.goo.gl`) is only opened after you say yes. Picking a place '
                 "on a map loads OpenStreetMap's map pictures, only while it's open. A point you add outside Australia is "
                 "named by OpenStreetMap's Nominatim (sent the point, once); turn OpenStreetMap off in Going online and "
                 "it's named by its coordinates instead. Other Plenty apps on your phone can read today's "
                 'forecast for your first place, unless you turn that off.',
         credits=[('Bureau of Meteorology', 'https://www.bom.gov.au/'), ('Open-Meteo', 'https://open-meteo.com/'),
                  ('OpenStreetMap contributors (the map, and names through Nominatim)', 'https://www.openstreetmap.org/copyright')],
         extra_note='Forecasts, radar and warnings come straight to your phone from the Bureau of Meteorology and '
                    'Open-Meteo, for your own personal use. Lightning, satellite pictures and pollen outside Europe '
                    "need paid services, so they aren't here."),
    dict(slug='warranty', name='Plenty Warranty', id='org.plentysoftware.warranty', repo='plenty-warranty',
         lang='rust',  # rewritten in Rust on Plenty Core (0.21.0)
         colour='#A9481F', category='Money', licence='GPL-3.0-only',
         summary='Warranties and receipts, with a reminder before each one ends',
         tagline='Every warranty and receipt, with a reminder before it ends.',
         intro="Plenty Warranty keeps what you've bought, when, where from and how long it's covered, with the "
               'receipt, a photo and the manual, and reminds you before each warranty ends. Share them with the '
               'household through Plenty Connect, keep track of claims, and bring everything across from Warracker. '
               'Rebuilt in Rust from 0.21.0.',
         features=[
             ('Warranties', 'What it is, brand, model and serial numbers, where and when you bought it, the price, '
                            "and how long it's covered (1 year to start with, the usual maker's warranty in "
                            'Australia, or anything up to life). Ending soon, covered and ended, at a glance.'),
             ('Find my product', "paste the shop's page for it (or share it from your browser) and the name, brand, "
                                 'model number, category, price, shop, picture and, when the page says, how long '
                                 "it's covered fill themselves in."),
             ('Scan a receipt', 'take a photo with your camera app and Warranty finds the receipt\'s edges, '
                                'straightens and cleans it, and keeps it as a picture or a PDF, several pages if you '
                                'like. Or add the PDF from the email, photos, manuals and other documents.'),
             ('Receipts on their own', 'keep a receipt before you know which warranty it belongs to, see every '
                                       'receipt with its shop, date and price, and open photos and PDFs right in '
                                       'the app. Share a receipt to Plenty Warranty from any app.'),
             ('Reminders', '30 and 7 days before a warranty ends, and on the day, or whenever you like. Each '
                           "warranty can have its own. The household's admins set everyone's starting point."),
             ('Claims', "When, the case number, how it's going and what happened, with its documents, a chase-up "
                        'day with a nudge, and Add to calendar.'),
             ('Widget, shortcuts and buttons', 'an Ending soon widget, shortcuts for Add a warranty, Add a receipt '
                                               'and Find my product, and Start a claim or Add to calendar on a '
                                               'reminder.'),
             ('Stats', "What's covered and what it's worth, what ends in the next 12 months, and by category, shop "
                       'and whose.'),
             ('Household sharing', 'Keep one to yourself, share it with everyone, or with some people, each able to '
                                   'change it or only see it. Receipts come too.'),
             ('Moves both ways', "From a Warracker server (with every file), Warracker's spreadsheet or any other, "
                                 'and out as a spreadsheet Warracker reads, a backup, or a list on paper (PDF). All '
                                 'of it in **Settings › Your data**.'),
             ('Add to calendar', 'the day a warranty ends. With Plenty Connect it goes straight onto your own '
                                 'calendar on your server, with a reminder before it; without it, into any calendar '
                                 'app on your phone.'),
             ('Share with someone', 'on Plenty Connect with the household or some people, or send a warranty with '
                                    'its receipts and claims to a phone nearby with a QR code (straight from phone '
                                    'to phone), or its details and files through any app.'),
             ('Sync with your other phone', 'no server needed. Pair two phones once with a QR code and your '
                                            'warranties, claims and every receipt stay in step over your Wi-Fi, '
                                            'encrypted, or through a folder you pick (Settings › Plenty Connect › '
                                            'Other ways to sync). Ones kept on "This phone only" stay out of it.'),
             FAMILY_CONNECT,
             FAMILY_DATA,
             FAMILY_LOOK,
             FAMILY_PRIVACY,
             FAMILY_TINKER,
         ],
         privacy='No ads, no account, no analytics, no tracking. Your data stays on your phone, and on your own '
                 'Plenty Connect server if you join one. Plenty Warranty only ever connects to: your Plenty Connect '
                 'server (if you join one), your other phone on your own Wi-Fi (if you pair them), a phone nearby '
                 'you send a warranty to, your Warracker server (once, when you bring warranties across), and for '
                 'Find my product only the shop page you give it (and its picture), from your phone, the way a '
                 'browser would, over https. It never goes to an address on your home network unless you typed it '
                 'yourself.',
         credits=[],
         extra_note='Paperless-ngx, for keeping receipts and manuals in your own Paperless-ngx, is coming in a later '
                    'version.'),
    dict(slug='gallery', name='Plenty Gallery', id='org.plentysoftware.gallery', repo='plenty-gallery',
         lang='rust',  # rewritten in Rust on Plenty Core (0.21.0)
         colour='#2A2F36', category='Multimedia', licence='GPL-3.0-only',
         summary='Your photos and videos, on your phone, with a proper editor',
         tagline='Your photos, kept on your phone.',
         intro='Plenty Gallery shows every photo and video on your phone, newest first, with memories from this day '
               'in earlier years. It plays nearly anything (GIFs, live photos from Pixel, Samsung and iPhone, and '
               'videos in almost every format), edits photos and videos, and shares at full quality with your family '
               'through your own Plenty Connect server, or phone to phone with a QR code. Nothing is ever uploaded '
               'by itself. Rebuilt in Rust from 0.21.0.',
         features=[
             ('Photos', 'Everything by day, newest first, with memories at the top. Photos or videos only, search, '
                        'and pick several to share, favourite or delete.'),
             ('Albums and Favourites', 'Every folder as an album, Favourites, and a recycle bin that keeps deleted '
                                       'photos for 30 days.'),
             ('Plays what your phone plays', 'photos and videos are decoded by the phone itself: JPEG, PNG, WebP, GIF '
                                             'and, on newer phones, HEIC and AVIF; MP4, MOV, MKV and WebM videos in the '
                                             "formats your phone supports. Something the phone can't show gets a plain "
                                             'tile.'),
             ('GIFs and live photos', 'short videos with no sound (most "GIFs") play by themselves and loop. Live '
                                      'photos from Pixel, Samsung and iPhone: tap Live to play one with sound.'),
             ('A proper photo editor', 'Crop (turn, flip, straighten, any shape), Adjust (Auto, then light, colour, '
                                       'detail and effects: brightness, exposure, contrast, highlights, shadows, '
                                       'saturation, vibrance, warmth, tint, sharpen, clarity, fade, vignette, '
                                       'grain), Filters with a strength, Draw (pen, highlighter, arrow, line, box, '
                                       'circle, blur for faces and number plates, and an eraser you rub over). '
                                       'Saves a copy that keeps the photo\'s date and camera.'),
             ('Video editing', 'Trim, turn, mute, and save any moment as a photo. Saved as a new '
                               'video; the original is never changed.'),
             ('Share with family', 'Full quality through your own Plenty Connect server, to everyone or just some '
                                   "people. They're taken off the server once everyone has them."),
             ('Phone to phone', 'A QR code, and the photos go straight to a phone next to you over Wi-Fi. No server, '
                                'no internet.'),
             ('Your location stays private', 'Take out where photos were taken before you send them (on unless you '
                                             'turn it off).'),
             ('And the rest', 'The viewer, videos, slideshows, hidden and left-out folders, '
                                                 'wallpapers and widgets.'),
             ('Plenty Connect', "your household's own server, for one thing only: sending photos and videos to your "
                                'family. Photos sent to you are saved straight into Pictures › Shared with me. It '
                                'never backs up your photos. Scan its QR code once and every Plenty app '
                                'on the phone can join; an app installed later says Welcome back and joins with a '
                                'tap.'),
             ('Your other phone', 'Settings › Plenty Connect › Other ways to sync keeps your favourites and settings '
                                  'the same on your other phone (paired with a QR code, encrypted, over your Wi-Fi) '
                                  'or through a folder, without a server. Never the photos themselves.'),
             ('Your data', 'favourites, hidden folders and settings to a folder you pick, or to another phone by QR '
                           'code over Wi-Fi. Your settings as a readable file are there too.'),
             FAMILY_LOOK,
             FAMILY_PRIVACY,
             '**Help in the app**, and **Send feedback** by email or on GitHub, whichever you prefer.',
             FAMILY_TINKER,
         ],
         credits=[],
         extra_note='Plenty Gallery never backs your photos up anywhere. Only the photos you choose to send go to '
                    'your Plenty Connect server, and only until everyone you sent them to has them.'),
    dict(slug='mail', name='Plenty Mail', id='org.plentysoftware.mail', repo='plenty-mail',
         standalone=True,  # Thunderbird underneath: its README keeps its own words (only Mail's settings go to Plenty Connect)
         colour='#0B6E99', category='Internet', licence='GPL-3.0-only',
         summary='Every email account in one private app, built on Thunderbird for Android',
         tagline='All your email in one app.',
         intro='Plenty Mail is Thunderbird for Android made to look and work like the rest of Plenty Apps: every '
               "Thunderbird feature and setting, for every email account you have, in Plenty's screens and menus. It "
               "never signs up with Google or Microsoft, so nothing goes through them that doesn't have to, and "
               'setup shows you step by step what to do for the providers that make it harder.',
         features=[
             ('Every account', 'IMAP and POP3, as many accounts as you like, all inboxes together or one account at '
                               'a time, folders, push and sync on your schedule. Self-hosted and most other servers '
                               'are found and set up by themselves.'),
             ('The Plenty look', 'the Plenty top and bottom bars (Mail, Folders, Accounts, Settings), Filter and '
                                 'Sort at the top, messages on cards, an account sheet to switch accounts, and Make '
                                 'it yours for the colours.'),
             ("Help where it's needed", 'Type a Gmail, iCloud, Yahoo, AOL or Fastmail address and setup shows how to '
                                        'make an app password, step by step. Outlook and Hotmail addresses get a '
                                        'guide to forwarding that mail to one that works.'),
             ('Everything Thunderbird does', 'Threads, search, swipe actions, identities and signatures, OpenPGP '
                                             'encryption with OpenKeychain, and Import from K-9 Mail or Thunderbird.'),
             ('Locked settings backup', 'your accounts and settings (never your email, never passwords), locked with '
                                        'your passphrase before they leave the phone, on your Plenty Connect server '
                                        'or your other phone (Other ways to sync), so a new phone is set up in a '
                                        'minute.'),
             ('Private', "No telemetry, no Thundermail sign-up, no donation prompts, and none of Thunderbird's "
                         'remote settings. App lock and Hide from screenshots, like every Plenty app. Your mail goes '
                         'only between your phone and your mail server.'),
         ],
         privacy='No ads, no analytics, no tracking. Your mail goes only between your phone and your own mail '
                 'servers, and your passwords stay on your phone. When you add an account, setup looks up the '
                 "settings for the part after the @ (like `example.com`) in Thunderbird's public list of mail "
                 'providers, and asks that domain itself; nothing else about you goes with it.\n\nIf your phone is '
                 "joined to your household's Plenty Connect server, Mail backs up its settings there: your accounts, "
                 'servers, identities, signatures and every setting, never your email and never a password or '
                 'sign-in. The backup is locked on the phone with your passphrase (AES-256-GCM, with a key made from '
                 "it by PBKDF2-HMAC-SHA256), so the server only keeps a box it can't open. You can turn it off in "
                 'Settings, Backups. If you pair your other phone (Settings, Plenty Connect, Other ways to sync), '
                 'the same locked backup goes to it over your Wi-Fi, encrypted on the way too, and nothing goes in '
                 'on its own: you bring it in with your passphrase.',
         credits=[('Thunderbird for Android', 'https://github.com/thunderbird/thunderbird-android'),
                  ('K-9 Mail', 'https://k9mail.app/')]),
    dict(slug='maps', name='Plenty Maps', id='org.plentysoftware.maps', repo='plenty-maps', colour='#37653F',
         category='Navigation', licence='GPL-3.0-or-later', icon_file='maps',
         summary='Plenty to explore. Free offline maps with no tracking.',
         tagline='Offline maps, with no tracking.',
         intro='Plenty Maps is a modern, easy offline maps app. Download the area you need once, then search, get '
               'directions and navigate with no signal at all. Everything you save stays on your phone, and you '
               'decide exactly what to export, share or sync.',
         features=[
             ('Works offline', 'Search, directions and turn-by-turn voice navigation for driving, walking and '
                               'cycling, plus public transport routes where the data exists. Download a country, '
                               'state or region once and you need no signal at all.'),
             ('A familiar layout', 'A search card across the top, and Explore, Saved and Menu along the bottom. The '
                                   'menu has Offline maps, Record track, Add a place to OpenStreetMap, Share my '
                                   'location and Settings.'),
             ('Easy start', 'A short welcome with our privacy promise, then either restore your maps and saved '
                            'places from a backup folder (no downloading again) or download the world map and pick '
                            'your areas.'),
             ('Navigation', 'Lane guidance, speed limits, speed camera alerts, stops along the way, things to avoid '
                            '(tolls, motorways, ferries, unpaved roads), and a dark map at night.'),
             ('Saved', 'Big Home and Work buttons (tap for directions, hold to change), your lists with their own '
                       'colours, notes on places, recorded tracks with stats and an elevation graph.'),
             ('Android Auto (beta)', "The map, search, saved places and turn-by-turn on your car's screen."),
             ('Record tracks', 'Walks, rides and drives, saved into your lists.'),
             ('Share like the other Plenty apps', "A place as a QR code any phone's camera opens in a maps app; a "
                                                  'list or track as a QR code another Plenty Maps scans to fetch it '
                                                  'over Wi-Fi (encrypted, once); or Bluetooth or another app.'),
             ('Your data, your way', 'Settings › Your data puts all your lists in one file (password-protected if '
                                     'you like) or moves them to a new phone; import KML, KMZ, GPX and GeoJSON. '
                                     'Deleted lists, places and tracks wait 30 days in the recycle bin.'),
             ('Plenty Connect', "Your saved places back up to your household's own server, your phones show each "
                                "other's places, and you can share lists with the household (each person can edit or "
                                'only view).'),
             ('Sync with your other phone', 'Your lists, places, tracks, and Home and Work kept the same on two of '
                                            'your phones, straight from phone to phone over Wi-Fi (encrypted, no '
                                            'server needed), or through a folder you pick. Map regions stay on each '
                                            'phone.'),
             ('Settings like every Plenty app', 'The same pages, look and accent colour as the rest of the family, '
                                                "with the map's own detailed settings one tap away."),
             ('Map layers', 'Hiking, contour lines, public transport, 3D buildings, and a light or dark map.'),
         ],
         credits=[('the CoMaps map engine', 'https://www.comaps.app/'), ('Organic Maps', 'https://organicmaps.app/'),
                  ('OpenStreetMap contributors', 'https://www.openstreetmap.org/copyright')],
         extra_note='Maps download from the CoMaps map servers, which turn OpenStreetMap into offline maps every week. '
                    'Live traffic, satellite imagery and Street View need paid online services, so they aren\'t here.'),
    dict(slug='plants', name='Plenty Plants', id='org.plentysoftware.plants', repo='plenty-plants',
         lang='rust',  # rewritten in Rust on Plenty Core (0.21.0)
         colour='#2D6A45', category='Science & Education', licence='GPL-3.0-only',
         summary='Identify plants, fix sick ones and keep up with their care',
         tagline='Know your plants and when to water them.',
         intro="Plenty Plants identifies plants from a photo, works out what's wrong with a sick one, and reminds "
               "you what needs water and care, home by home, following each home's own weather and seasons. It's a "
               'free, private alternative to PictureThis: no subscription, no account, and it works offline. It can '
               'share your plants and their care journal with the household through your own Plenty Connect server, '
               'so whoever waters a plant ticks it off for everyone. Rebuilt in Rust from 0.21.0.',
         features=[
             ('Identify', 'Take up to five photos (a leaf, a flower, the whole plant). The built-in identifier knows '
                          'about 1,500 common plants and works offline; add a free Pl@ntNet key for over 50,000. '
                          'Toxic plants and Queensland weeds are flagged.'),
             ('Diagnose', 'A photo of the whole plant and up to three close-ups, a few questions (most filled in '
                          "from the plant's spot, its journal and the weather), and what you've noticed. It ranks "
                          'causes as **Likely**, **Possible**, **Normal** or **Rule out**, with natural fixes first, '
                          'and can remind you to check again in a week.'),
             ('Today', 'What needs water, feeding, misting or turning across your homes. Outdoor plants skip a '
                       'watering when it rains and get it early on hot days; watering slows in the cool or dry '
                       'season. Snooze, skip, or tick it off.'),
             ('More than one home', "Your place, a family member's, a holiday house or your desk, each with its own "
                                    'town, weather and climate, and spots inside (Lounge, Back patio) with their '
                                    'light.'),
             ('Plant pages', 'Care schedule, its spot and whether the light suits it, pet safety, a photo journal '
                             'and timeline, care notes from the built-in library and Wikipedia, and a family tree '
                             'for cuttings.'),
             ('Tools', 'A light meter (with a graph, saved to a spot), water calculator, repot checker, pet and kid '
                       'safety, Queensland weeds, a pest guide, Home Assistant soil sensors, away mode with a '
                       'plant-sitter note, QR pot labels, propagation, a veggie calendar for your climate, supplies '
                       'and care guides.'),
             ('Your sources', 'The ones on your phone are on to start with; every online source (Pl@ntNet, '
                              'Open-Meteo weather, Wikipedia, GBIF and the rest) stays off until you switch it on. '
                              'Switch them on, off or reorder them area by area (Identify, Diagnose, Plant info and '
                              'care, Safety, Weather). Add your own to any area: a Pl@ntNet or Plant.id key, your '
                              'own server, or a web page to look plants up on.'),
             ('AI, if you want it', 'Off to start with. Bring your own: an API key (OpenAI-style or Anthropic), a '
                                    'model on your own computer (Ollama, LM Studio), or your Plenty Connect server. '
                                    'Plenty Plants works fully without it.'),
             ('Household sharing', 'Homes and plants on your household server: everyone sees what needs doing and '
                                   'who did it.'),
             ('Share with someone', 'A plant, or a home with its plants: on Plenty Connect with the household or '
                                    'some people (each able to change it or only see it), to a phone nearby with a '
                                    'QR code (with its journal and photos, straight from phone to phone), or as '
                                    'words through any app.'),
             ('Sync with your other phone', 'No server needed. Pair two phones once with a QR code and your homes, '
                                            'spots, plants, care journals and photos stay in step over your Wi-Fi, '
                                            'encrypted, or through a folder you pick (Settings › Plenty Connect › '
                                            'Other ways to sync).'),
         ],
         credits=[('the Iris plant identifier (Bruno Paiva)', 'https://huggingface.co/brunopaiva15/iris'),
                  ('Pl@ntNet', 'https://my.plantnet.org/'), ('Open-Meteo', 'https://open-meteo.com/'),
                  ('Wikipedia', 'https://www.wikipedia.org/'), ('GBIF', 'https://www.gbif.org/')],
         credits_note=('- [The Iris plant identifier](https://huggingface.co/brunopaiva15/iris) by Bruno Paiva (CC BY 4.0): fetched when the app is built, checked against its SHA-256, and run on the phone.\n'
                       '- [RTen](https://github.com/robertknight/rten), by Robert Knight (MIT or Apache-2.0): runs it.')),
    dict(slug='camera', name='Plenty Camera', id='org.plentysoftware.camera', repo='plenty-camera',
         lang='rust',  # rewritten in Rust on Plenty Core (0.21.0)
         colour='#000000', category='Multimedia', licence='GPL-3.0-only',
         summary='Photos, video and scanning that stay on your phone',
         tagline='Photos, video and scanning.',
         intro='Plenty Camera reads what your phone can do and shows only that. Photo, Video and Scan sit along the '
               'bottom (and Pro, on phones that allow manual control). Photos, videos and scans never leave your '
               'phone. Camera has no sync and no internet permission, and moves its settings to a new phone with Your data. '
               'Rebuilt in Rust from 0.21.0. 0.21.1 fixes the live picture\'s shape, adds a buzz when a photo is '
               'taken, and is quicker: a photo is taken about a tenth of a second after the tap.',
         features=[
             ('Photo and Video', 'Quick to the shutter, with zoom, tap to focus, a timer, grid, level, flash, '
                                 'picture shape and a shutter that works from the volume keys or a Bluetooth button.'),
             ('It reads your phone', 'Lenses, photo and video sizes and what the camera can do are found on the '
                                     "phone itself. Anything it can't do isn't shown, rather than greyed out."),
             ('Picture processing', 'None keeps exactly what the camera made. Light tidies colour and sharpness in '
                                    'the background, and "Never make me wait" keeps the shutter ready. A picture is '
                                    'never lost: if processing fails, the picture as the camera made it is saved.'),
             ('Bursts', 'Hold the shutter for a run of pictures. The sharpest is marked as the cover.'),
             ('Video modes', 'Video, Video with no sound, Time-lapse and Slow motion (on phones that can film fast).'),
             ('Flash and torch', 'Auto, On when taking a photo, Off, and Always on, which keeps the light on like a '
                                 'torch while you frame.'),
             ('Shapes and formats', 'Full, 4:3, 16:9 or 1:1, and the saved photo matches the box. JPEG or HEIC, '
                                    'with RAW beside it if you want.'),
             ('Feedback', 'A short buzz and a dimmed shutter when a photo is taken. The buzz can be turned off.'),
             ('Scan', 'QR codes and barcodes are read on the phone and each kind gets the right next step: a link '
                      'shows its real address first, a Wi-Fi network can be added, a contact or event can be saved, '
                      'a member card can go to Plenty Wallet. Pages are straightened and saved as a PDF, and text '
                      'is read on the phone by Plenty\'s own reader.'),
             ('Lock-screen camera', 'Opens over the lock screen and only ever shows what you took in that visit. It '
                                    'has no Settings and no sending.'),
             ('Default camera', 'Other apps can ask Camera for a photo or a video (a profile picture, a scanned '
                                'receipt).'),
             ('Private', 'Where a photo was taken is off unless you turn it on, and is taken out of anything you '
                         'share from Camera. Nothing is downloaded unless you choose it.'),
             ('Send to', 'Send a photo straight to Plenty Plants, Notes, Warranty or Recipes.'),
             FAMILY_DATA,
             FAMILY_LOOK,
             FAMILY_PRIVACY,
             FAMILY_TINKER,
         ],
         privacy='No ads, no account, no analytics, no tracking. Photos, videos and scans stay on your phone and '
                 'never go anywhere: Camera has no sync and no internet permission. Where a photo was taken is off '
                 'unless you turn it on, and is removed from anything you share.',
         credits=[],
         credits_note=('- [CameraX](https://developer.android.com/jetpack/androidx/releases/camera) (Apache-2.0): the camera itself.\n'
                       '- [rxing](https://github.com/rxing-core/rxing) (Apache-2.0): reading codes.\n'
                       '- [ocrs](https://github.com/robertknight/ocrs) and [RTen](https://github.com/robertknight/rten), by Robert Knight (MIT or Apache-2.0): reading words on the phone.\n'
                       '- [Ocrs models](https://github.com/robertknight/ocrs-models) by Robert Knight (CC BY-SA 4.0, trained on the HierText dataset by Google Research): built into the app, checked against their SHA-256.')),
    dict(slug='budget', name='Plenty Budget', id='org.plentysoftware.budget', repo='plenty-budget',
         lang='rust',  # rewritten in Rust on Plenty Core (0.21.0)
         colour='#6E1F33', category='Money', licence='GPL-3.0-only',
         summary='Income and spending, kept by you',
         tagline='What comes in, and what goes out.',
         intro='Plenty Budget is a simple, fully manual income and spending app. You type it in (or scan a receipt) '
               'and it works out where the money went, like a spreadsheet with the formulas already done. There is '
               'no bank or card connection, ever. Rebuilt in Rust from 0.21.0.',
         features=[
             ('Five tabs', 'Home, Activity, Scan, Budget and Insights, in a coloured bar at the bottom.'),
             ('Several accounts', 'Split your money the way you do: tick Bills, Spending, Savings or Investments when '
                                  'you start, and write in your own (a pet, anything). Everything is broken down by '
                                  'account and by category.'),
             ('Left to spend', 'This month (or fortnight) at a glance, with what you can spend each day.'),
             ('Budget sheet', 'Plan an amount for each category and account, see Plan, Spent and Left, and tap any '
                              'number to change it. Monthly or fortnightly, with unspent money rolling over if you like.'),
             ('Keep track your way', 'Log every dollar, fill in a budget sheet like a spreadsheet, or both.'),
             ('Receipts', 'Scan or pick a receipt photo. Budget reads it on the phone, finds the items and suggests '
                          'categories. Save it as one expense, or split it item by item across categories and accounts. Up to 4 '
                          'photos for a long receipt. The photos are kept '
                          'with the receipt (you can turn that off), in your backups and, with Plenty Connect, on your '
                          'own server.'),
             ('Bills and regular payments', 'Bills and pay that repeat, paid by themselves or as reminders, with what '
                                            'is coming up. A reminder the evening before has Mark paid right on it.'),
             ('Change several at once', 'Hold an entry to select, then delete, change the category or move them, '
                                        'with Undo.'),
             ('Shortcuts', 'Hold Budget\'s icon for Add an expense or Scan a receipt.'),
             ('Savings goals', 'Set a target, and put money aside towards it.'),
             ('Insights', 'Week, month or year: where it went, by category and by account, with a one-line summary.'),
             ('Bring in and take out', 'Bring in CSV, QIF and OFX files from other apps, and export a CSV.'),
             FAMILY_CONNECT,
             FAMILY_SYNC,
             FAMILY_DATA,
             FAMILY_LOOK,
             FAMILY_PRIVACY,
             FAMILY_TINKER,
         ],
         privacy='No ads, no account, no analytics, no tracking, and no bank or card connection. Receipts are read on '
                 'the phone. Your money stays on your phone unless you join your own Plenty Connect server or pair '
                 'your other phone; receipt photos go with it, private to you on the server (your household\'s admins can see them until end-to-end encryption arrives).',
         credits=[],
         credits_note=('- [ocrs](https://github.com/robertknight/ocrs) and [RTen](https://github.com/robertknight/rten), by Robert Knight (MIT or Apache-2.0): reading receipts on the phone.\n'
                       '- [Ocrs models](https://github.com/robertknight/ocrs-models) by Robert Knight (CC BY-SA 4.0, trained on the HierText dataset by Google Research): built into the app, checked against their SHA-256.')),
    dict(slug='bookmarks', name='Plenty Bookmarks', id='org.plentysoftware.bookmarks', repo='plenty-bookmarks',
         lang='rust',  # Rust on Plenty Core from the start (0.1.0)
         colour='#0F766E', category='Internet', licence='GPL-3.0-only',
         summary='Your household\'s links, folders and reading list',
         tagline='Links, folders and a reading list.',
         intro='Plenty Bookmarks keeps a household\'s links. Save a link from any app with the share button, sort it '
               'into folders and tags, keep a reading list with offline copies and a reader view, find broken links '
               'each week, and share folders through your own Plenty Connect server, with an optional public '
               'view-only page and RSS feed. New in the family (0.1.0, beta). The browser extension comes later.',
         features=[
             ('Save from anywhere', 'Share a link to Bookmarks (it goes straight to the last folder used, with '
                                    'Change to pick another) or to Add to reading list. A message with several links '
                                    'saves each one. Tracking bits like utm_source and fbclid are taken out.'),
             ('Folders and tags', 'Folders inside folders, each with its own icon and colour; tags on any link; '
                                  'Unsorted for quick saves; smart folders (saved searches); favourites.'),
             ('Search', 'Titles, addresses, notes, tags and page copies, plus tag:, folder:, site:, is:reading, '
                        'added:2026-12 and more.'),
             ('Reading list', 'Page copies to read offline, a reader view with text size, spacing, theme and font, '
                              'where you\'re up to (each person\'s own), and reminders.'),
             ('Link checks', 'Each week on Wi-Fi, broken and moved links are found, with the page copy or the '
                             'Wayback copy offered for a dead one. Every hop of a redirect is checked first.'),
             ('Rules', 'Tag and sort new links by themselves, by site or words. No AI anywhere.'),
             ('Locked folders', 'Behind your fingerprint, face or PIN, hidden from search, and sealed on your phone '
                                'before they reach your server, which keeps them but can\'t read them.'),
             ('Sharing', 'Share a folder with the household or chosen people through Plenty Connect (reading lists '
                         'and favourites stay each person\'s own), with an optional public view-only page and RSS '
                         'feed. Notes and page copies are never public.'),
             ('Clean up', 'Saved twice (merge), broken, moved, not opened in a year, unread for 60 days.'),
             ('Bring in and take out', 'Browser bookmarks (HTML from Firefox, Chrome, Edge, Brave, Vivaldi and '
                                       'Safari) and XBEL both ways, Karakeep and Linkwarden (files or straight from '
                                       'their servers), Pocket CSV, CSV out, a folder as a web page, and the Plenty '
                                       'Bookmarks file. A backup a day.'),
             ('Quick to reach', 'Favourites and reading list widgets, a Quick Settings tile (Save copied link), and '
                                'shortcuts (New link, Reading list).'),
             FAMILY_CONNECT,
             FAMILY_SYNC,
             FAMILY_DATA,
             FAMILY_LOOK,
             FAMILY_PRIVACY,
             FAMILY_TINKER,
         ],
         privacy='No ads, no account, no analytics, no tracking, and no AI. Your links stay on your phone unless you '
                 'join your own Plenty Connect server or pair your other phone. The app only goes online to the '
                 'websites you save (for titles, pictures, page copies and link checks), and you can turn that off. '
                 'Locked folders are sealed on the phone, so your server can\'t read them.',
         credits=[],
         credits_note=('- [libreadability](https://crates.io/crates/libreadability) (MIT), a port of readeck\'s readability and Mozilla\'s Readability: readable page copies.\n'
                       '- [ammonia](https://github.com/rust-ammonia/ammonia) (MIT or Apache-2.0): page copies cleaned of anything unsafe.\n'
                       '- [scraper](https://github.com/rust-scraper/scraper) and [html5ever](https://github.com/servo/html5ever) (ISC, MIT or Apache-2.0): reading pages. [quick-xml](https://github.com/tafia/quick-xml) (MIT): XBEL and RSS. [url](https://github.com/servo/rust-url) (MIT or Apache-2.0): cleaning addresses.\n'
                       '- [Plenty Core](https://github.com/plentysoftware/plenty-core) (GPL-3.0) and [Slint](https://slint.dev) (GPL-3.0): the app\'s base and its screens.')),
    dict(slug='price-tracker', name='Plenty Price Tracker', id='org.plentysoftware.pricetracker', repo='plenty-price-tracker',
         lang='rust',  # rewritten in Rust on Plenty Core (0.21.0); in this repo from 0.21.0 (Declan, 16 Dec 2026)
         colour='#0A6661', category='Money', licence='GPL-3.0-only',
         summary='Watch a price at every shop, and buy when it\'s right',
         tagline='Watch a price at every shop.',
         intro='Plenty Price Tracker watches the price of anything you want to buy. Add a link from each shop that '
               'sells it, and your phone checks them every day and tells you when a price moves. Rebuilt in Rust '
               'from 0.21.0, when it joined the Plenty Apps repo (it had its own before).',
         features=[
             ('Watching', 'Each thing with its best price now, which shop has it and what changed, grouped into '
                          'Price dropped, Went up and No change. Search, sort, and filter by Dropped, On sale or '
                          'Went up.'),
             ('Alerts you choose', 'Any change up or down, at or below your price, on sale, the lowest yet, or back '
                                   'in stock. All in one notification if you like, and quiet time at night.'),
             ('Price history', 'A line for each shop, over 30 days, 3 months or all of it, with your own price '
                               'dashed across it and the lowest and highest marked.'),
             ('Any shop\'s website', 'Paste links, or share a page from your browser straight to Price Tracker. '
                                     'Each shop can be turned off in Settings › Shops.'),
             ('When a shop turns apps away', 'Open its page in the app and Read the price with me, or type the '
                                             'price. A price is never taken from an error or "too many requests" '
                                             'page: the last good price stays.'),
             ('Archive', 'What you bought, what you paid and what you saved, and the things you stopped watching.'),
             ('Send to someone', 'Share a thing and its shop links with a QR code or any app.'),
             ('Widget', 'Watching on your home screen: up to four things with their best price.'),
             FAMILY_CONNECT,
             FAMILY_SYNC,
             FAMILY_DATA,
             FAMILY_LOOK,
             FAMILY_PRIVACY,
             FAMILY_TINKER,
         ],
         privacy='No ads, no account, no analytics, no tracking. Your phone opens only the shop pages you add, over '
                 'https, the way a browser would; the shops see that visit and may keep their usual cookies inside '
                 'the app. Product pictures can be turned off. Your list stays on your phone unless you join your own '
                 'Plenty Connect server or pair your other phone, and the server never looks up prices.',
         credits=[('Restock (its price reading)', 'https://github.com/plentysoftware/Restock')]),
    dict(slug='health', name='Plenty Health', id='org.plentysoftware.health', repo='plenty-health',
         lang='rust',  # Rust on Plenty Core from the start (0.1.0)
         colour='#0F7A6C', category='Sports & Health', licence='GPL-3.0-only',
         summary='Steps, food, water, sleep and weight, kept private',
         tagline='Steps, food, water, sleep and weight.',
         intro='Plenty Health keeps your steps, water, food, workouts, sleep and weight in one private app, with '
               'fasting and cycle tracking when you turn them on. It reads your watch through Health Connect only if '
               'you allow it. It records and shows; it never gives medical, diet or fitness advice. New in the family '
               '(0.1.0, beta).',
         features=[
             ('Five tabs', 'Today, Food, Move, Sleep and Trends, in a coloured bar at the bottom.'),
             ('Today', 'Up to three rings for the goals you pick, and cards for water, food, sleep, weight, resting '
                       'heart rate, workouts and more. Edit Today chooses the cards and their order.'),
             ('Food', 'Log meals from the Australian food list (FSANZ, about 1,600 foods, kept on the phone: searching '
                      'it never goes online), your recent and favourite foods, your own foods and saved meals, or Open '
                      'Food Facts by name or barcode (with the camera, or from a photo). Quick add energy too. Energy '
                      'shows in kJ or Calories, as **Settings › Format › Energy** says (kJ in Australia and New '
                      'Zealand to start).'),
             ('Water and drinks', 'Add water in a tap, other drinks with their caffeine, and reminders that stop once '
                                  'you reach your goal.'),
             ('Move', 'Steps and move minutes from Health Connect, workouts you log (energy worked out from the 2024 '
                      'Compendium of Physical Activities), and streaks. On Android 8 to 13 the phone counts its own '
                      'steps too (**Count steps on this phone**), used only for the hours Health Connect has none.'),
             ('Sleep', 'From your watch or logged by hand, with naps kept apart from the main sleep.'),
             ('Trends', 'Week, a month grid of the days you reached your goal, and year.'),
             ('You', 'Your weight history, and About you and Your goals (every question can be skipped; goals are '
                     'what you type, never worked out for you).'),
             ('Fasting and cycle', 'Both off until you turn them on. Fasting with your own plan, and End fast on its '
                                   'reminder. Cycle days with estimates of the next start and fertile days (never '
                                   '"safe days"), its own lock, reminders that only ever say "Health reminder", and a '
                                   'cycle report as a PDF (the last 3, 6 or 12 cycles; sex and notes only if you tick '
                                   'them), made on the phone and sent only where you share it.'),
             ('Health Connect', 'Reads what your watch app puts in Health Connect, only the kinds you allow: when the '
                                'app opens, on Read now and every 30 minutes. Readings from another of your phones say '
                                'where they came from. Android 9 and newer; Health works without it too.'),
             ('Bring in and take out', 'The Health file, your food as CSV, and imports from Apple Health, '
                                       'OpenNutriTracker (its export .zip: what you ate and your workouts), openScale '
                                       'and a plain weights CSV.'),
             ('Quick to reach', 'Today, Water and Steps widgets, an Add water tile, and shortcuts for Add water, Log '
                                'food, Scan a barcode and Start a fast.'),
             FAMILY_CONNECT,
             FAMILY_SYNC,
             FAMILY_DATA,
             FAMILY_LOOK,
             FAMILY_PRIVACY,
             FAMILY_TINKER,
         ],
         privacy='No ads, no account, no analytics, no tracking. Health reads Health Connect only for the kinds you '
                 'allow. Your records, what it reads from Health Connect and your cycle data stay on your phone unless '
                 'you join your own Plenty Connect server or pair your other phone (on the server they\'re private to '
                 'you, though your household\'s admins can see them until end-to-end encryption arrives), and Keep cycle data on this phone only keeps cycle data off the server. The only other place Health goes online '
                 'is Open Food Facts (world.openfoodfacts.org), for food searches and barcode lookups: only the words or '
                 'the barcode you look up are sent. It\'s on to start; turn it off in Privacy and security › Going '
                 'online. The Australian food list is inside the app and searched on the phone.',
         credits=[],
         credits_note=('- [Australian Food Composition Database](https://www.foodstandards.gov.au/), Release 3, © Food Standards Australia New Zealand (CC BY 4.0): the Australian food list. Built into the app from FSANZ\'s own file (checked against its SHA-256) and only changed into a list the phone can search.\n'
                       '- [Open Food Facts](https://world.openfoodfacts.org) (ODbL): food searches and barcode lookups, while they\'re switched on.\n'
                       '- The [2024 Adult Compendium of Physical Activities](https://pacompendium.com/) (Herrmann SD, Willis EA, Ainsworth BE and others, *Journal of Sport and Health Science* 13, 2024): the energy a workout uses. Each MET value in `crates/health/src/energy.rs` names its Compendium code (checked 17 December 2026).\n'
                       '- [pdf-writer](https://github.com/typst/pdf-writer) (MIT or Apache-2.0), through Plenty Core\'s PDF piece: the cycle report.\n'
                       '- [Health Connect client](https://developer.android.com/jetpack/androidx/releases/health-connect) (Apache-2.0): Health Connect on Android 9 to 13.\n'
                       '- [SQLite](https://sqlite.org) (public domain) through [rusqlite](https://github.com/rusqlite/rusqlite) (MIT): the food list. [quick-xml](https://github.com/tafia/quick-xml) (MIT), [csv](https://github.com/BurntSushi/rust-csv) (MIT or Unlicense) and [zip](https://github.com/zip-rs/zip2) (MIT): bringing in and taking out. [jiff](https://github.com/BurntSushi/jiff) (MIT or Unlicense): days in your time zone.\n'
                       '- [Plenty Core](https://github.com/plentysoftware/plenty-core) (GPL-3.0) and [Slint](https://slint.dev) (GPL-3.0): the app\'s base and its screens.')),
    dict(slug='code-scanner', name='Plenty Code Scanner', id='org.plentysoftware.codescanner', repo='plenty-code-scanner',
         lang='rust',  # Rust on Plenty Core from the start (0.1.0)
         colour='#5E35B1', category='Multimedia', licence='GPL-3.0-only',
         summary='Scan and make barcodes, QR codes and NFC tags',
         tagline='Barcodes, QR codes and NFC tags.',
         intro='Plenty Code Scanner (Codes on your home screen) reads barcodes, QR codes and NFC tags on the phone, '
               'says plainly what each one is, and makes and designs codes of your own. Links never open by '
               'themselves, and every online lookup is off until you turn it on. New in the family (0.1.0, beta, '
               'released 17 December 2026 and not yet checked on a real phone).',
         features=[
             ('Three tabs', 'Scan, History and Make, in a coloured bar at the bottom.'),
             ('Scan', 'One code, Keep scanning for many, or Count, with torch, zoom and the other camera. It also '
                      'reads a picture, a PDF page and the clipboard, and NFC tags when you switch that on.'),
             ('What it is, in plain words', 'A link (checked on the phone for look-alike names, number addresses and '
                                            'other tricks, with tracking bits taken off, and its real address shown '
                                            'first), Wi-Fi, a contact, an event, an email, a text, a phone number, a '
                                            'place, a product, a book, a medicine\'s GS1 details or a Home Assistant '
                                            'tag, each with the right next step. A Home Assistant tag can be sent to '
                                            'your Home Assistant through your own Plenty Connect server (0.34.0 or '
                                            'newer).'),
             ('Lookups, only if you want them', 'Open Food Facts, Open Beauty Facts, Open Pet Food Facts, Open Products '
                                                'Facts, Open Library and MusicBrainz, each its own switch, all off to '
                                                'start. Only the barcode number is sent.'),
             ('History', 'Codes by day, with search, filter and sort, folders, favourites and a private folder.'),
             ('Make', '21 kinds of code, from links and Wi-Fi to contacts, events and product barcodes, each checked '
                      'as you type, with a live preview that\'s read back to be sure it scans.'),
             ('Design', 'Colours, fades, dots and corners, a picture in the middle, a frame and a caption, with a '
                        'contrast check. Share it as PNG, JPEG, SVG or PDF, or show it full screen.'),
             ('My card', 'Your own contact as a QR code, ready to show.'),
             ('Batch make and label sheets', 'Up to 5,000 codes from a list, a run of numbers or a CSV column, on '
                                             'label sheets of 21, 24, 65, 14, 8 or 1, or your own.'),
             ('Check a barcode', 'Type a product number to check its digit and see where it was registered.'),
             ('NFC', 'Read and write NFC tags (links, text, contacts, Wi-Fi), format an empty tag, and lock one after '
                     'a question.'),
             ('Quick to reach', 'Favourite code and Scan widgets, a Scan a code tile, and shortcuts for Scan, Scan a '
                                'picture, Make a QR code and My card.'),
             FAMILY_CONNECT,
             FAMILY_SYNC,
             ('Wi-Fi passwords', 'go between your own paired phones, encrypted. Through Plenty Connect they go only '
                                 'sealed, once you set a password typed once on each phone (**Settings › Privacy and '
                                 'security › Wi-Fi passwords on Plenty Connect**); until then a Wi-Fi code syncs without '
                                 'its password, which stays on the phone.'),
             FAMILY_DATA,
             FAMILY_LOOK,
             FAMILY_PRIVACY,
             FAMILY_TINKER,
         ],
         privacy='No ads, no account, no analytics, no tracking. Codes are read on the phone, and the camera\'s '
                 'pictures never leave it. Your codes stay on your phone unless you join your own Plenty Connect server '
                 'or pair your other phone; a Wi-Fi password goes only to your paired phones, and to the server only '
                 'sealed with a password the server never sees. '
                 'Codes goes online only for a lookup you\'ve switched on: world.openfoodfacts.org, '
                 'world.openbeautyfacts.org, world.openpetfoodfacts.org, world.openproductsfacts.org, openlibrary.org '
                 'or musicbrainz.org get the barcode number and nothing else, and a product\'s picture is fetched only '
                 'with Show product pictures on. Links and search sites open in your browser only when you tap them.',
         credits=[],
         credits_note=('- [rxing](https://github.com/rxing-core/rxing) (Apache-2.0), a Rust port of ZXing: reading and making the codes.\n'
                       '- [psl](https://github.com/addr-rs/psl) (MIT or Apache-2.0) and [url and idna](https://github.com/servo/rust-url) (MIT or Apache-2.0): the real site name behind a link.\n'
                       '- [resvg](https://github.com/linebender/resvg) (Apache-2.0 or MIT): designed codes drawn as pictures.\n'
                       '- [csv](https://github.com/BurntSushi/rust-csv) (MIT or Unlicense): batch lists, History and Count lists in and out.\n'
                       '- Product details, only when you switch them on: [Open Food Facts](https://world.openfoodfacts.org), [Open Beauty Facts](https://world.openbeautyfacts.org), [Open Pet Food Facts](https://world.openpetfoodfacts.org) and [Open Products Facts](https://world.openproductsfacts.org) (database ODbL, pictures CC BY-SA), [Open Library](https://openlibrary.org) (Internet Archive) and [MusicBrainz](https://musicbrainz.org) (core data CC0).\n'
                       '- [Plenty Core](https://github.com/plentysoftware/plenty-core) (GPL-3.0) and [Slint](https://slint.dev) (GPL-3.0): the app\'s base and its screens.')),
    dict(slug='news', name='Plenty News', id='org.plentysoftware.news', repo='plenty-news',
         lang='rust',  # Rust on Plenty Core from the start (0.1.0)
         colour='#2F4A5E', category='Reading', licence='GPL-3.0-only',
         summary='A feed reader that goes straight to each website',
         tagline='Your feeds, straight from each website.',
         intro='Plenty News reads RSS, Atom and JSON Feed straight from each website you add, with no feed service in '
               'between. Sort feeds into coloured folders, read stories in a clean reader view, like and save them, '
               'and bring your feeds in and out as OPML. New in the family (0.1.0, beta): it syncs with your other phone '
               'now, and through your own Plenty Connect server (0.34.0 or newer).',
         features=[
             ('Four tabs', 'Today, Feeds, Saved and History, in a coloured bar at the bottom.'),
             ('Today', 'New stories from every feed by day, with a big top story, a chip for Unread and for each '
                       'folder, pull to refresh, and Mark all as read in one tap, with Undo.'),
             ('Its own reader', 'RSS, Atom and JSON Feed, read on the phone. Feeds are checked politely (never one '
                                'website more than once every 15 minutes), and a feed with a problem says what\'s '
                                'wrong in plain words.'),
             ('Reading', 'The full story in a reader view with your own text size, spacing and font, pictures without '
                         'tracking pixels, Like, Save (kept to read offline), Share, read aloud with the screen off, '
                         'and a swipe sideways to the next story.'),
             ('Folders', 'Feeds in folders, each with one of 48 icons and 13 colours.'),
             ('Add a feed', 'Paste a website or scan a code, or pick from bundles (Australian news, weather and '
                            'warnings, open source, self-hosting, staying safe online); YouTube channels and podcasts '
                            'too. Feeds without a locked connection (plain http) are allowed after a warning, marked, '
                            'and can all be paused with one switch.'),
             ('Saved, Liked and History', 'Saved stories kept in full and searchable offline, your likes, stories '
                                          'shared with you by your household, and what you\'ve read.'),
             ('Hidden and watch words', 'Hide stories with words you don\'t want to see, and hear straight away about '
                                        'the words you do.'),
             ('Notifications', 'New stories from the feeds you choose, once a day at the time you pick, with Save and '
                               'Mark as read on them.'),
             ('Bring in and take out', 'OPML both ways (from Feedly, Inoreader, Nextcloud News and others), and share a '
                                       'feed or a folder by QR code.'),
             ('Quick to reach', 'Today and unread widgets, and shortcuts for Add a feed and Saved.'),
             FAMILY_CONNECT,
             FAMILY_SYNC,
             FAMILY_DATA,
             FAMILY_LOOK,
             FAMILY_PRIVACY,
             FAMILY_TINKER,
         ],
         privacy='No ads, no account, no analytics, no tracking, and no feed service: News goes straight to each '
                 'website you add, the way a browser does, and nowhere else. It reaches the feeds you add, a website '
                 'you ask it to look for feeds on, a story\'s own page for the full story, and the pictures in stories, '
                 'each with its own switch in Privacy and security › Going online. Tracking pixels are never loaded, and '
                 'tracking bits are taken out of links you open, copy or share. Podcast episodes and YouTube videos open '
                 'in another app. Your feeds, read marks, likes and saved stories stay on your phone unless you join '
                 'your own Plenty Connect server or pair your other phone. A feed\'s login stays on the phone it was '
                 'typed on.',
         credits=[],
         credits_note=('- [libreadability](https://crates.io/crates/libreadability) (MIT), a port of readeck\'s readability and Mozilla\'s Readability: the full story in the reader view.\n'
                       '- [ammonia](https://github.com/rust-ammonia/ammonia) (MIT or Apache-2.0): stories cleaned of anything unsafe.\n'
                       '- [quick-xml](https://github.com/tafia/quick-xml) (MIT): reading RSS, Atom and OPML. [scraper](https://github.com/rust-scraper/scraper) and [html5ever](https://github.com/servo/html5ever) (ISC, MIT or Apache-2.0): finding feeds and reading pages. [url](https://github.com/servo/rust-url) (MIT or Apache-2.0): cleaning links.\n'
                       '- [Plenty Core](https://github.com/plentysoftware/plenty-core) (GPL-3.0) and [Slint](https://slint.dev) (GPL-3.0): the app\'s base and its screens.')),
    dict(slug='find', name='Plenty Find', id='org.plentysoftware.find', repo='plenty-find',
         lang='rust',  # Rust on Plenty Core from the start (0.1.0)
         colour='#16324F', category='Navigation', licence='GPL-3.0-only',
         no_pair=True,  # shares only through the household's Plenty Connect server: no phone-to-phone sync
         summary='Where your family is, on your own server',
         tagline='Where your family is, on your own server.',
         intro='Plenty Find shows where your family is on a live map, tells you when they arrive and leave, and lets you '
               'look back over the day. Your location goes only to your household\'s own Plenty Connect server (0.34.0 '
               'or newer), and each person chooses who sees what. No ads, no tracking, no account. New in the family '
               '(0.1.0, beta, not yet checked on a real phone).',
         features=[
             ('Three tabs', 'Map, People and Places, in a coloured bar at the bottom.'),
             ('Map', 'Everyone in your household on one map, with their circles, a panel you pull up for the list, and '
                     '**Switch to** another group from the title. Live every few seconds while someone watches a pin; '
                     'otherwise it follows how you move (GPS off while you\'re still), so the battery lasts.'),
             ('People', 'Each person\'s day of history, their drives, Call and Message (your phone\'s own dial and '
                        'messages screens; Find never calls or sends by itself).'),
             ('Places', 'Home, school, work, with alerts when someone arrives or leaves, isn\'t there by a time, their '
                        'phone goes quiet, or its battery runs low. Add a place by moving the map under the pin.'),
             ('Drives', 'Top speed, fast driving, hard braking, fast starts and phone use, and the week\'s drives.'),
             ('Who sees what', 'Each person chooses who in the household sees them, **Show only my area** for a while, '
                               'and **Pause sharing** (also a tile).'),
             ('Check in and get help', 'Check in with a message, **Get help** by holding a button, and **Are you OK?** '
                                       'after what looks like a crash: it rings through Do Not Disturb and tells your '
                                       'family if you don\'t answer. It never calls emergency services by itself, and '
                                       'it can miss a crash or mistake a bump for one.'),
             ('Share for a while', 'A link and QR code that show your first name and where you are, for 1 hour, 4 '
                                   'hours or a day.'),
             ('History', 'Kept 30 days to start (or 60, 90, 365, your own number of days, or until you delete it), and '
                         '**Export my history** as GPX, KML or CSV.'),
             ('Maps', 'From your own server (it gets your country\'s map once and keeps it up to date), or OpenFreeMap '
                      'until it has one. The country you\'re in is worked out on the phone.'),
             ('Quick to reach', 'Family, Person and Check in widgets, the Pause sharing tile, and shortcuts.'),
             FAMILY_CONNECT,
             FAMILY_DATA,
             FAMILY_LOOK,
             FAMILY_PRIVACY,
         ],
         privacy='No ads, no account, no analytics, no tracking. Your location, history, drives and places go only to '
                 'your household\'s own Plenty Connect server, and each person chooses who in the household sees what. '
                 'Maps come from your server at home (a country\'s map, which the server gets from Protomaps\' build '
                 'server, build.protomaps.com: the server reaches it, never your phone), or, when the server has no map '
                 'there yet, from OpenFreeMap (tiles.openfreemap.org), which sees which part of the map you look at, not '
                 'who you are; turn OpenFreeMap off in Settings › Maps. The country you\'re in is worked out on the '
                 'phone. A share-for-a-while link shows your first name and where you are to whoever has it, until it '
                 'ends. Crash detection can miss a crash or mistake a bump for one, and never calls emergency services '
                 'by itself.',
         credits=[],
         credits_note=('- Maps © [OpenStreetMap](https://www.openstreetmap.org/copyright) contributors (ODbL), cut by [Protomaps](https://protomaps.com) on your server or served by [OpenFreeMap](https://openfreemap.org), drawn by [MapLibre Native](https://maplibre.org) (BSD-2-Clause).\n'
                       '- [country-boundaries](https://github.com/westnordost/countryboundaries) (Apache-2.0; its data ODbL, © OpenStreetMap contributors): the country you\'re in, worked out on the phone.\n'
                       '- [Plenty Core](https://github.com/plentysoftware/plenty-core) (GPL-3.0) and [Slint](https://slint.dev) (GPL-3.0): the app\'s base and its screens.')),
]

# The four groups the apps are shown in, on the website's Plenty Apps page and the GitHub profile. An app not named
# here shows up under Everything else until it's given its group.
GROUPS = [('Calls, texts and contacts', 'Plenty Talk does all three in one app, or you can have Phone, Messages and Contacts on their own.', ['talk', 'phone', 'messages', 'contacts']),
          ('Your day', 'The things you look at every day: notes, lists, your calendar, the time, the weather, your cards and the news.', ['notes', 'to-do', 'calendar', 'clock', 'weather', 'wallet', 'news']),
          ('Everyday tools', 'Handy things you reach for without thinking about it.', ['maps', 'calculator', 'files', 'camera', 'gallery', 'voice-recorder', 'mail', 'budget', 'code-scanner']),
          ('Everything else', 'Music, food, plants, health, bookmarks, prices and more.', ['music', 'recipes', 'health', 'plants', 'bookmarks', 'warranty', 'price-tracker', 'find'])]


def grouped():
    """GROUPS with every app in one: [(title, line, [slug, ...]), ...]."""
    out = [(t, line, list(xs)) for t, line, xs in GROUPS]
    listed = {x for _, _, xs in out for x in xs}
    out[-1][2].extend(a['slug'] for a in APPS if a['slug'] not in listed)
    return out


CONNECT = dict(slug='connect', name='Plenty Connect', repo='plenty-connect', colour='#0F1F3A',
               summary='The household server for the Plenty apps',
               tagline='Your household\'s own server.',
               intro='Run Plenty Connect at home, on any NAS, mini PC or old laptop with Docker, and every phone in the '
                     'house syncs and backs up through it. No account, no cloud, no tracking: everything stays on your '
                     'server. Rewritten in Rust from 0.30.0.',
               features=[
                   ('Apps switch on as you use them', 'The first time anyone\'s phone syncs an app, it switches on. '
                                                      'Turn off any you don\'t want, and phones are told in plain words.'),
                   ('One look, app and web page', 'Home, Apps, People and Server in both, in navy and Plenty green: '
                                                  'what needs you, each app\'s page with Sync now and Resync, and '
                                                  'everyone else sees a simple joined screen.'),
                   ('Every app', 'Contacts, call history, texts, calendars, notes, to-do lists, alarms and timers, saved places, cards'
                                 ' and passes, voice recordings, recipes and the meal plan, warranties with their receipts and claims,'
                                 ' plants with their care journals, photos you send your family (they go straight into Pictures › '
                                 'Shared with me on their phones, and the server keeps them only until then), music finds and '
                                 "requests, Plenty Code Scanner's codes, folders and styles (never shown on the web page), Little "
                                 "Joey's feeds, sleeps and nappies (shared live between parents, with Log only for daycare; never "
                                 "shown on the web page), Plenty Bookmarks' links, folders and reading list (locked folders sealed so "
                                 "the server can't read them; a shared folder can have a public page and RSS feed), Plenty Health's "
                                 'food, water, workouts, sleep, weight and cycle (private to each person, never shared or shown on the'
                                 " web page; in Download data, which admins can use), Plenty News' feeds, folders and saved stories (what you've read stays "
                                 "your own), Plenty Find's places and where the family is (each person chooses who sees what; a "
                                 "share-for-a-while link is the only page a browser can open), Plenty Refuel's cars and fill-ups (a "
                                 "car can be shared), Weather's places, a locked backup of Plenty Mail's settings (never mail or "
                                 "passwords), and Plenty Files' settings and saved clouds (never your files or passwords)."),
                   ('Fuel prices and chargers for Plenty Refuel', "An admin adds each state's key once, on the web page or in the Plenty Connect app, and the server "
                                                                  'fetches prices and chargers for every phone in the house (the keys never leave the server).'),
                   ('Country maps for Plenty Find and Plenty Refuel', "Anyone can ask for their country's map; the server gets it once and every phone in the house reads "
                                                                      'it from there.'),
                   ('Join once for the whole phone', 'Scan the QR code in any Plenty app and tick the other Plenty apps '
                                                     'on the phone: they all join. An app installed later says '
                                                     'Welcome back and joins with a tap. Each app signs every request '
                                                     'with its own key.'),
                   ('People and devices', 'Each person with each of their phones and tablets once, the Plenty apps on '
                                          'it, their versions and when each last synced.'),
                   ('Invite links that end', 'A link works once and ends after 48 hours, with a label and the role '
                                             'someone new gets. The list says which are waiting, used (and by whom) or '
                                             'ended, and a link can be ended early.'),
                   ('A new person in one QR code', 'Prepare someone once (their name, role, Simple mode on their phone, '
                                                   'what of yours to share and the apps to offer) and one QR code sets '
                                                   'up their phone. It works once and ends in 48 hours.'),
                   ('Guests with an end date', 'A babysitter or a visiting relative gets just what you give them, View '
                                               'only or Can change, until the day you choose. Guests never see what\'s '
                                               'shared with the whole household, and lose all access when their time '
                                               'is up.'),
                   ('Move or merge', 'Put one person\'s things, files and phones into another\'s, choosing what happens '
                                     'when both have the same thing. Replace everything needs REPLACE typed; a snapshot '
                                     'is kept for 30 days, and Undo works for an hour.'),
                   ('The household\'s things', 'Calendars (with a colour each person can change), notes, to-do lists '
                                               'and family contacts made on the server: every admin can change them, '
                                               'and everyone else gets what the share says.'),
                   ('Calendar links for everyone', 'Anyone can share a calendar link (school terms, sport) with the '
                                                   'family and the server fetches it for everyone; view-only links for '
                                                   'other calendar apps can stop working after a day, a week or a year.'),
                   ('The web page', 'Notes (locked ones stay locked), recordings with their transcripts, shopping '
                                    'lists and everything else the household keeps, with Download everything and a '
                                    'list of where the page is signed in.'),
                   ('Send files', 'Plenty Files sends a file to someone in the household at full quality, sealed on '
                                  'the phone so the server can\'t read it or its name. It waits up to 7 days, then '
                                  'it\'s gone.'),
                   ('Music for the household', 'Connect your Jellyfin once and everyone signs in to Plenty Music '
                                               'without a password; requests go to Lidarr, and Carry on elsewhere '
                                               'picks up the same song on your other device.'),
                   ('Encrypted', 'Data is encrypted on the server\'s disk, and the link between phone and server is '
                                 'encrypted too, even at home: from 0.20.0 it\'s required. Names, settings and the '
                                 'activity log (kept 90 days) are sealed on disk, and 0.20.0 had a full security '
                                 'review with every finding fixed.'),
                   ('Home and away', 'Phones try the home address first, then the away address (Cloudflare Tunnel, '
                                     'a reverse proxy or Tailscale). Away from home, in Server settings, explains each '
                                     'way, ticks off the steps it can see, and Test from outside says how this phone '
                                     'reached the server.'),
                   ('Share in the household', 'Keep things to yourself, share with everyone (view only or can change), '
                                              'or with picked people. Taking a share away takes it off their phones.'),
                   ('The Plenty Connect app', 'Join once and every Plenty app on the phone joins with it. Admins run '
                                              'the whole server from their phone, and sign in to the web page by '
                                              'scanning its code: "Is this you signing in?", with big number buttons.'),
                   ('Everyone their own passphrase', 'Each person has their own. Admins (you pick them) open the web '
                                                     'page; everyone else just syncs.'),
                   ('Two-step sign-in', 'Signing in to the web page can also need a yes in the Plenty Connect app: tap '
                                        'the number the page shows. Off until you turn it on; then away from home, and '
                                        'at home too if you like. Locked out? A one-time recovery code from the server.'),
                   ('Calendars and contacts in other apps', 'Use your Plenty calendars and contacts in Thunderbird, '
                                                            'GNOME, KDE, an iPhone or DAVx⁵ (CalDAV and CardDAV). Off '
                                                            'until an admin turns it on; then each person makes an app '
                                                            'password for each app, and can remove one at any time.'),
                   ('Switching from Google or Microsoft', 'A step list in Settings › Plenty Connect brings in your '
                                                          'contacts, calendars, texts, photos and notes, each ticked '
                                                          'once your things have come in. About 20 minutes, and your '
                                                          'old account keeps working until you\'re ready.'),
                   ('Home Assistant', 'Household to-do lists in step with Home Assistant, both ways, and Home '
                                      'Assistant\'s calendars in Plenty Calendar (two-way where Home Assistant can '
                                      'change them).'),
                   ('Home Assistant for apps', 'Tick the scenes, lights and scripts people may use, and Plenty Clock '
                                               'can start one when an alarm rings. Nothing else in Home Assistant is '
                                               'reachable from a phone.'),
                   ('Your data, your way', 'Download contacts (.vcf), calls and lists (.csv), calendars (.ics) and '
                                           'notes (.md), everyone\'s or one person\'s.'),
                   ('Nightly backups', 'A copy of everything every night, kept as long as you choose, and put back '
                                       'from the web page or the app in a tap. Each night\'s copy can also go to a USB '
                                       'drive on the server.'),
                   ('Backups that prove themselves', 'Every Sunday the newest backup is opened in a closed-off copy and '
                                                     'checked, kind by kind, and Backups says "Last test restore: OK". '
                                                     'Nothing on the server changes, and Test now runs it straight away.'),
                   ('History on the server', 'Contacts, events, lists and other everyday things keep each version for '
                                             '30 days, and one can be put back without losing today\'s. It\'s on, and '
                                             'admins can turn it off in Backups.'),
                   ('Room for everyone', 'Each person gets 20 GB on the server for their things, pictures, recordings '
                                         'and phone backups (of any size). An admin changes one person\'s room on the '
                                         'web page, or gives them no limit.'),
                   ('Storage clean-up', 'Each person\'s page shows what takes their room on the server (old phone '
                                        'backups, Recently deleted, the rest), with Tidy or Empty for each, asked first.'),
                   ('The admin\'s letter', 'A summary for admins in the app every week, month or 3 months: who joined, '
                                           'backups, updates, room and sign-ins. It\'s off and silent until you turn it '
                                           'on in Server settings.'),
                   ('Leaving and removing', 'Leave keeping your data, or have it deleted after 30 days. People an admin '
                                            'takes off wait in a recycle bin for 30 days, their data kept or deleted.'),
                   ('Updates in a tap', 'Update the server from its web page or the app, with the small updater '
                                        'container beside it.'),
                   ('Small and quick', 'Written in Rust, on Plenty Core: the server uses about 32 MB of memory, and the '
                                       'app updates in place and stays joined.'),
                   ('Careful by default', 'Downloads protected by a password, phone sign-in to the web page only at '
                                          'home unless you allow it, private things never shown on the web page, and '
                                          'calendar link addresses only shown to admins. Admins can still download '
                                          "people's data until end-to-end encryption arrives (planned as a set-up "
                                          'step, on by default).'),
               ])

PROMISES = [
    ('Nothing to sign up for', "No accounts and no ads. We don't collect anything, so there's nothing to sell.", 'lock'),
    ('Works without signal', 'Your things are kept on your phone, so the apps work anywhere, with or without the internet.', 'leaf'),
    ('Your own server, if you like', "Plenty Connect keeps the house in step on a box you own. Nothing goes to anyone else's cloud.", 'shield'),
    ('Open for anyone to check', "Every line of code is on GitHub. Read it, build it yourself, or tell us what's wrong.", 'code'),
]

# Every app (and the Connect app) is built on plenty-apps, which carries Fossify Commons: say so on every page.
COMMONS = ('Fossify Commons', 'https://github.com/FossifyOrg/Commons')
# Apps rebuilt in Rust on Plenty Core (lang='rust') carry none of Fossify's code, so they don't get it.
for _a in APPS:
    if _a.get('lang') == 'rust':
        continue
    _c = list(_a.get('credits') or [])
    if not any('fossify' in u.lower() for _, u in _c):
        _a['credits'] = _c + [COMMONS]


# ---- what every app is built with: the libraries in the shared code (plenty-apps), in every Plenty app, and each app's
# own (from its Gradle files). Name, link, licence. "credits" (above) is the code each app started from.
APACHE = 'Apache-2.0'
SHARED_BUILT_WITH = [
    ('Fossify Commons', 'https://github.com/FossifyOrg/Commons', 'GPL-3.0'),
    ('Android Jetpack (AndroidX)', 'https://developer.android.com/jetpack', APACHE),
    ('Material Components for Android', 'https://github.com/material-components/material-components-android', APACHE),
    ('Kotlin and kotlinx.serialization', 'https://kotlinlang.org/', APACHE),
    ('Glide', 'https://github.com/bumptech/glide', 'BSD, MIT and Apache-2.0'),
    ('Gson', 'https://github.com/google/gson', APACHE),
    ('Joda-Time', 'https://www.joda.org/joda-time/', APACHE),
    ('ez-vcard', 'https://github.com/mangstadt/ez-vcard', 'BSD-2-Clause'),
    ('ZXing and ZXing Android Embedded', 'https://github.com/zxing/zxing', APACHE),
    ('Reprint', 'https://github.com/ajalt/reprint', APACHE),
    ('PatternLockView', 'https://github.com/aritraroy/PatternLockView', APACHE),
    ('RtlViewPager', 'https://github.com/duolingo/rtl-viewpager', APACHE),
]
BUILT_WITH = {
    'talk': [('libphonenumber', 'https://github.com/google/libphonenumber', APACHE), ('EventBus', 'https://github.com/greenrobot/EventBus', APACHE),
             ('Fossify MMS library', 'https://github.com/FossifyOrg/mmslib', APACHE), ('IndicatorFastScroll', 'https://github.com/FossifyOrg/IndicatorFastScroll', APACHE),
             ('AutoFitTextView', 'https://github.com/grantland/android-autofittextview', APACHE)],
    'notes': [('Markwon', 'https://github.com/noties/Markwon', APACHE, ' (with its image plugin)'),
              ('commonmark-java', 'https://github.com/commonmark/commonmark-java', 'BSD-2-Clause')],
    'wallet': [('Zip4j', 'https://github.com/srikanth-lingala/zip4j', APACHE)],
    'music': [('Media3 ExoPlayer', 'https://github.com/androidx/media', APACHE),
              ('Jellyfin\'s Media3 FFmpeg decoder', 'https://github.com/jellyfin/jellyfin-androidx-media', 'GPL-3.0',
               ' and [FFmpeg](https://ffmpeg.org/)'),
              ('OkHttp', 'https://github.com/square/okhttp', APACHE), ('smbj', 'https://github.com/hierynomus/smbj', APACHE)],
    'recipes': [('Tesseract OCR', 'https://github.com/tesseract-ocr/tesseract', APACHE), ('Tesseract4Android', 'https://github.com/adaptech-cz/Tesseract4Android', APACHE)],
    'files': [('PdfBox-Android', 'https://github.com/TomRoush/PdfBox-Android', APACHE), ('Zip4j', 'https://github.com/srikanth-lingala/zip4j', APACHE),
              ('OkHttp', 'https://github.com/square/okhttp', APACHE), ('smbj', 'https://github.com/hierynomus/smbj', APACHE),
              ('sshj', 'https://github.com/hierynomus/sshj', APACHE), ('Apache Commons Net', 'https://commons.apache.org/proper/commons-net/', APACHE),
              ('Bouncy Castle', 'https://www.bouncycastle.org/', 'MIT'), ('RootTools and RootShell', 'https://github.com/Stericson/RootTools', APACHE),
              ('GestureViews', 'https://github.com/alexvasilkov/GestureViews', APACHE), ('AutoFitTextView', 'https://github.com/grantland/android-autofittextview', APACHE),
              ('CameraX', 'https://developer.android.com/jetpack/androidx/releases/camera', APACHE)],
    'maps': [('CoMaps', 'https://www.comaps.app/', APACHE), ('OpenStreetMap data', 'https://www.openstreetmap.org/copyright', 'ODbL')],
    'weather': [('osmdroid', 'https://github.com/osmdroid/osmdroid', APACHE)],
    'voice-recorder': [('whisper.cpp', 'https://github.com/ggml-org/whisper.cpp', 'MIT'), ('LAME', 'https://lame.sourceforge.io', 'LGPL-2.0'),
                       ('Media3', 'https://github.com/androidx/media', APACHE)],
    'plants': [('Iris plant identifier (Bruno Paiva)', 'https://huggingface.co/brunopaiva15/iris', 'CC BY 4.0'), ('TensorFlow Lite', 'https://github.com/tensorflow/tensorflow', APACHE)],
    'gallery': [('Glide', 'https://github.com/bumptech/glide', 'BSD, MIT and Apache-2.0'), ('Media3 ExoPlayer, Transformer and Effect', 'https://github.com/androidx/media', APACHE),
                ('NextLib', 'https://github.com/anilbeesetti/nextlib', 'GPL-3.0', ' (FFmpeg\'s decoders for Media3)'),
                ('FFmpeg', 'https://ffmpeg.org', 'LGPL-2.1+ and BSD-2-Clause', ' and [dav1d](https://code.videolan.org/videolan/dav1d) (in NextLib)'),
                ('Android Image Cropper', 'https://github.com/CanHub/Android-Image-Cropper', APACHE), ('AndroidPhotoFilters', 'https://github.com/Zomato/AndroidPhotoFilters', APACHE),
                ('Subsampling Scale Image View', 'https://github.com/davemorrissey/subsampling-scale-image-view', APACHE), ('Room', 'https://developer.android.com/jetpack/androidx/releases/room', APACHE)],
    'connect': [('Plenty Core', 'https://github.com/plentysoftware/plenty-core', 'GPL-3.0'), ('Slint', 'https://slint.dev/', 'GPL-3.0'),
                ('SQLite and rusqlite', 'https://github.com/rusqlite/rusqlite', 'Public domain and MIT'), ('hyper', 'https://hyper.rs/', 'MIT'),
                ('Inter (the web page\'s font)', 'https://rsms.me/inter/', 'OFL-1.1'), ('Node.js (for the Restock inside)', 'https://nodejs.org/', 'MIT'),
                ('Watchtower (the optional updater)', 'https://github.com/nicholas-fedor/watchtower', APACHE)],
}
for _k in ('phone', 'messages', 'contacts'):
    BUILT_WITH[_k] = BUILT_WITH['talk']
for _a in APPS + [CONNECT]:
    _a['built_with'] = BUILT_WITH.get(_a['slug'], [])
# Rust apps are built on Plenty Core and Slint, not the Android libraries listed for their Kotlin versions.
RUST_BUILT_WITH = [('Plenty Core', 'https://github.com/plentysoftware/plenty-core', 'GPL-3.0'), ('Slint', 'https://slint.dev/', 'GPL-3.0')]
for _a in APPS:
    if _a.get('lang') == 'rust':
        _a['built_with'] = RUST_BUILT_WITH
# Plenty Connect: from 0.30.0 the server and the app are Rust on Plenty Core, with none of Fossify's code
CONNECT['credits'] = []
CONNECT['lang'] = 'rust'
CONNECT['apk'] = 'plenty-connect'
CONNECT['id'] = 'org.plentysoftware.connect'


def obtainium(a):
    """An Obtainium link for the app. Talk, Phone, Messages and Contacts share one GitHub repo (each release carries all
    four), so theirs says which APK to pick."""
    import json
    import urllib.parse
    if not a.get('apk'):
        return f'https://apps.obtainium.imranr.dev/redirect?r=obtainium://add/{GH}/{a["repo"]}'
    # every Plenty release is a beta, marked pre-release on GitHub: without this, Obtainium would offer an old one
    settings = {'apkFilterRegEx': '^' + a['apk'] + '-', 'includePrereleases': True}
    if a['slug'] == 'connect':
        # the repo's newest release is often the server (no APK): only the Android app's releases, by their title
        settings.update({'filterReleaseTitlesByRegEx': 'Android app', 'fallbackToOlderReleases': True})
    app = {'id': a['id'], 'url': f'{GH}/{a["repo"]}', 'author': 'Plenty Software', 'name': a['name'],
           'additionalSettings': json.dumps(settings)}
    return 'https://apps.obtainium.imranr.dev/redirect?r=obtainium://app/' + urllib.parse.quote(json.dumps(app, separators=(',', ':')), safe='')


# ---- What the website shows on each app's page (plentysoftware.org's tools/build_site.py reads these) ----------------
# SYNC: what the app keeps in step through Plenty Connect. ONLINE: every place it goes online. An app without a line
# gets the family's usual one. STANDOUT: the 4 to 6 features shown first on the app's page; a feature's title (its first
# sentence is shown), or a (title, sentence) pair where the card's wording doesn't fit one sentence. Every feature
# stays in the page's "Find out more" list. No claims about other apps by name.
SYNC = {
    'talk': ("Contacts, call history with call notes, texts and picture messages, each person's colour, and your scam reports. Your calls and texts are yours "
         'only.'),
    'phone': 'Contacts, call history with call notes, and your scam reports.',
    'messages': 'Texts and picture messages, contacts and your scam reports.',
    'contacts': "Contacts, private contacts and the household's Family group, where you're allowed to edit.",
    'calendar': "Your calendars, the household's shared calendars (each person picks their colour) and calendar links the server fetches for everyone.",
    'notes': "Notes and folders. Locked notes are sealed on the phone, so the server keeps them but can't read them.",
    'to-do': 'Lists and shopping lists, shared with the people you pick, and in step with Home Assistant if your household links it.',
    'clock': ('Alarms and groups, timers and saved times, world clocks and settings, each with its own switch. An alarm can start a Home Assistant scene as it '
         'rings.'),
    'calculator': "Nothing. Plenty Calculator has no Plenty Connect: there's nothing in it worth sending anywhere.",
    'voice-recorder': 'Recordings with their transcripts.',
    'wallet': 'Cards and passes, shared with the household if you like.',
    'music': "Music finds and requests. Link your household's Jellyfin once and everyone signs in without a password.",
    'recipes': 'Recipes and the meal plan, shared with the household.',
    'files': "Settings and saved clouds, never your files or passwords. Send a file to someone at home, sealed so the server can't read it.",
    'weather': 'Your places.',
    'warranty': 'Warranties with their receipts and claims.',
    'gallery': 'Photos you send your family: they go straight into Shared with me on their phones, and the server keeps them only until then.',
    'mail': "A locked backup of Plenty Mail's settings, never your mail or passwords.",
    'maps': 'Saved places.',
    'plants': 'Plants with their care journals.',
    'camera': ('Nothing. Camera has no sync and no internet permission: photos, videos and scans stay on your phone. Its settings move to a new phone with Your '
         'data.'),
    'budget': "Your money and receipt photos, private to you on the server (your household's admins can see them until end-to-end encryption arrives).",
    'bookmarks': 'Links, folders and the reading list. Locked folders are sealed; a shared folder can have a public page and RSS feed.',
    'price-tracker': 'Your list of watched products. The server never looks up prices.',
    'health': "Food, water, workouts, sleep, weight and cycle, private to each person and never shown on the web page (your household's admins can see them until end-to-end encryption arrives).",
    'code-scanner': 'Codes, folders and styles, never shown on the web page.',
    'news': "Feeds, folders and saved stories. What you've read stays your own.",
    'find': 'Places, and where the family is: each person chooses who sees what. A share-for-a-while link is the only page a browser can open.',
}
ONLINE = {
    'talk': 'Only your own server, and FUTO once for the voicemail speech model, if you say yes.',
    'phone': 'Only your own server, and FUTO once for the voicemail speech model, if you say yes.',
    'messages': "Only your own server. Texts go through your carrier, as every texting app's do.",
    'contacts': 'Only your own server, and the accounts you add.',
    'calculator': 'Frankfurter, once a day, for currency rates, and only when you use currency.',
    'weather': 'Open-Meteo for forecasts (or your own server), and the Bureau of Meteorology for warnings and radar.',
    'plants': 'Pl@ntNet, Wikipedia and GBIF when you name a plant from a photo, and Open-Meteo for its weather.',
    'music': 'Your own music server, and MusicBrainz and LRCLIB for album details and lyrics if you turn them on.',
    'code-scanner': 'Open Food Facts, Open Library or MusicBrainz, only when you look up a code.',
    'health': "Open Food Facts when you scan a food's barcode. The Australian food list is kept in the app.",
    'bookmarks': 'The websites you save, for titles, pictures, page copies and link checks. You can turn that off.',
    'news': 'The feeds you follow, straight from each website.',
    'find': 'Your own server, and the map tiles from OpenFreeMap or your server.',
    'maps': 'The map downloads you ask for. Maps, search and directions then work offline.',
    'mail': 'Your own email accounts.',
    'price-tracker': "The shops' own pages for the products you watch.",
    'recipes': 'Only the recipe pages you give it.',
    'files': 'Only the clouds you add.',
}
STANDOUT = {
    'talk': ['Scam checks',
         'Needs you',
         'Pinned people',
         ('Voicemail in words', 'Where your carrier sends visual voicemail, play each message or turn it into words on the phone itself.'),
         ('Use the app during a call', 'A call bar stays at the top with Mute, Speaker and End, so you can look something up while you talk.')],
    'phone': [('Scam checks', "Incoming calls are checked on the phone for the patterns scammers use and for numbers you've reported."),
         'Needs you',
         'Pinned people',
         ('Voicemail in words', 'Where your carrier sends visual voicemail, play each message or turn it into words on the phone itself.'),
         ('Use the app during a call', 'A call bar stays at the top with Mute, Speaker and End, so you can look something up while you talk.')],
    'messages': [('Scam checks', "Incoming texts are checked on the phone for scam wording in links and for numbers you've reported."),
         'Pinned people',
         ('One-time codes made easy', 'A Copy button for one-time codes, and an option to tidy them away after a day.'),
         'Sync with your other phone'],
    'contacts': ['Private contacts',
         'Tidy and safe',
         ('Family contacts',
          "With Plenty Connect, the contacts your household shares stay in step, and your changes go back to everyone where you're allowed to edit."),
         'A colour each',
         'Every account'],
    'calendar': [('Household calendars',
          'Share each calendar with the household or just some people, each able to change it or only see it, through Plenty Connect.'),
         'Linked calendars',
         'Every calendar',
         'Home Assistant',
         'Import and export'],
    'notes': ['Locked notes', 'Old versions', 'Shared notes', 'Write', 'Templates'],
    'to-do': ['Shared lists', 'Shopping', 'Lists as notes', 'Home Assistant', 'Widgets, shortcuts and a tile'],
    'clock': ["Prove you're awake",
         'Groups and pausing',
         'Rings after a restart',
         'Morning read-out',
         ('Home Assistant', 'An alarm can start a scene as it rings, and lights can come on slowly before you wake.')],
    'calculator': ['Answers as you type',
         'Percentages done properly',
         ('Converter', 'Currency, length, weight, temperature, volume with Australian cups and tablespoons, and many more.'),
         'Answers as fractions',
         'Offline'],
    'voice-recorder': ['Transcription on the phone', 'Never lost', 'Transcripts you can use', 'Trim and cut', 'One tap to record'],
    'wallet': ['Add anything',
         'Every barcode',
         ('Passes', 'Boarding passes and tickets with their gate, seat and time, and a reminder on the day.'),
         'ID cards',
         'Quick Settings tile, widget and shortcuts'],
    'music': [('A normal music player too', 'With no server at all, it plays the audio files downloaded to your phone.'),
         ('All your music together',
          'Jellyfin, Navidrome and Subsonic servers, folders on your NAS and the songs on this phone, merged into one library with no doubles.'),
         ('Listen', 'Names the song playing around you, and plays it from your library if you have it.'),
         'Offline mode',
         'Your server stays in charge',
         'No lock-in'],
    'recipes': ['From a link', 'Scan a cookbook', 'Find', 'Cook', 'Meal plan'],
    'files': ['Clouds and network shares', 'PDFs', 'Search inside documents', 'Safe folder', 'Share'],
    'weather': [('Live radar from the BOM', "The Bureau's own radar pictures from the radar nearest you, played back over the last hour."),
         'Warnings',
         'Your choice of source',
         "Today's forecast for your other Plenty apps",
         ('Your places', 'Where you are, a search, a point on the map, or a place shared from a map app.')],
    'warranty': ['Scan a receipt',
         'Reminders',
         'Claims',
         ('Find my product', "Paste the shop's page and the name, brand, model, price and picture fill themselves in."),
         'Household sharing'],
    'gallery': [('A proper photo editor', 'Crop, straighten and adjust light, colour and detail, without leaving the app.'),
         'Your location stays private',
         'Share with family',
         'Video editing',
         'Photos'],
    'mail': ['Every account',
         "Help where it's needed",
         ('Locked settings backup', 'Your accounts and settings, never your email or passwords, locked with your passphrase before they leave the phone.'),
         'Private'],
    'maps': ['Works offline', 'Navigation', 'Record tracks', 'Android Auto (beta)', 'Your data, your way'],
    'plants': [('Identify', 'Name a plant from up to five photos: a leaf, a flower, the whole plant.'),
         ('Diagnose', "Photos, a few questions and what you've noticed, to work out what's wrong with a plant."),
         'Today',
         'More than one home',
         'Household sharing'],
    'camera': [('Scan', 'QR codes and barcodes are read on the phone, and a link shows its real address before you open it.'),
         'Private',
         'Lock-screen camera',
         'Video modes'],
    'budget': ['Left to spend', 'Budget sheet', 'Receipts', 'Bills and regular payments', 'Savings goals'],
    'bookmarks': ['Reading list', 'Link checks', 'Locked folders', 'Rules', 'Save from anywhere'],
    'price-tracker': ["Any shop's website", 'Alerts you choose', 'Price history', 'When a shop turns apps away', 'Watching'],
    'health': [('Food', 'Log meals from the Australian food list, kept on the phone so searching it never goes online.'),
         'Health Connect',
         'Trends',
         'Bring in and take out',
         ('Fasting and cycle', 'Both there if you want them, and off until you turn them on.')],
    'code-scanner': [('What it is, in plain words', 'A link is checked on the phone for look-alike names and other tricks, and its real address is shown first.'),
         'Lookups, only if you want them',
         'Make',
         'NFC',
         'Wi-Fi passwords'],
    'news': ['Its own reader',
         ('Reading', 'The full story in a clean reader view, without tracking pixels, saved to read offline or read aloud.'),
         'Hidden and watch words',
         ('Add a feed', 'Paste a website, scan a code, or pick from bundles such as Australian news, weather and warnings.'),
         'Bring in and take out'],
    'find': ['Who sees what',
         'Share for a while',
         ('Check in and get help', 'Check in with a message, or hold a button to get help from your family.'),
         'Drives',
         'Places'],
}
for _a in APPS:
    for _key, _lines in (('sync', SYNC), ('online', ONLINE), ('standout', STANDOUT)):
        if _a['slug'] in _lines:
            _a[_key] = _lines[_a['slug']]
    for _t in _a.get('standout', []):
        assert not isinstance(_t, str) or any(isinstance(_f, tuple) and _f[0] == _t for _f in _a['features']), (_a['slug'], _t)
