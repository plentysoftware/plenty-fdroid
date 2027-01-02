"""Help: the questions people ask, answered once and shown everywhere (every app's README, its page on
plentysoftware.org/apps, and the Help page). Plain words, real menu names, nothing promised that the apps don't do.

COMMON is for every Plenty app. FAQ[slug] is each app's own. Answers are Markdown-lite: **bold** and `code` only, and
[text](link) links; make_site.py turns them into HTML.
"""

SETTINGS = 'Settings'
CONNECT_GUIDE = 'https://github.com/plentysoftware/plenty-connect/blob/main/docs/guide.md'
ISSUES = 'https://github.com/plentysoftware'

# ---- every Plenty app ------------------------------------------------------------------------------------------
COMMON = [
    ('Getting started', [
        ('Is it really free? What\'s the catch?',
         'There isn\'t one. Every Plenty app is free and open source (GPL-3.0): no ads, no account, no analytics, no '
         'tracking and nothing to pay for. The code is all on GitHub for anyone to read and check.'),
        ('Do I need a server or an account?',
         'No. Every app works fully on its own phone, offline. **Plenty Connect** is an optional server you can run '
         'at home so your phones and your household stay in step and backed up. Two phones of your own can also stay '
         'in step with no server at all (**Settings › Plenty Connect › Other ways to sync**). Nobody needs an account '
         'anywhere.'),
        ('Which Android do I need?',
         'Android 8 or newer, on any phone or tablet. No Google Play services needed, so they run on GrapheneOS, '
         'CalyxOS, /e/OS and LineageOS too.'),
        ('How do I get updates?',
         'If you installed from the [Plenty F-Droid repo](https://plentysoftware.org/apps/#install), F-Droid updates them for '
         'you. If you installed by hand from GitHub, download the newest APK from the app\'s releases and open it: it '
         'installs over the old one and keeps everything.'),
        ('Why is it called "beta"?',
         'Versions starting with 0 (like 0.21.0) are beta releases: they haven\'t been fully tested yet and aren\'t '
         'recommended for daily use, and the newest ones were released without a full check on a real phone. Expect '
         'rough edges and keep a backup of anything important. Version 1.0 means the app is finished and checked on '
         'real phones.'),
        ('Android says the app is from an unknown source, or blocks a setting',
         'That\'s normal for apps not from the Play Store. Allow your app store (or browser) to install apps when '
         'Android asks. On Android 13 and newer, some settings (like being the default phone app, or reading '
         'notifications) are blocked for side-loaded apps until you allow them: open **Settings › Apps ›** the app, '
         'tap the three dots at the top right, then **Allow restricted settings**, and confirm with your screen lock.'),
        ('I had the apps before December 2026, and now there are two of each',
         'The apps moved to Plenty Software, so each one has a new app ID (`org.plentysoftware.…`; it was '
         '`family.plenty.…`) and Android treats it as a new app. Install the new one, bring your things across (join '
         'Plenty Connect again, or **Move your data** in the old app and bring it in on the new one), check '
         'everything is there, then uninstall the old one. If you used the F-Droid repo, remove the old repo and add '
         'the new one: the fingerprint is the same.'),
    ]),
    ('Your data', [
        ('Where is my data kept? Is any of it sent anywhere?',
         'On your phone. It only leaves when you send it: to your own Plenty Connect server, your other phone if you '
         'pair them, an account you added (like Nextcloud or Jellyfin), or a person you share with. There is no '
         'analytics, crash reporting or advertising ID in any Plenty app.'),
        ('How do I back up?',
         'Open **Settings › Your data › Choose what to export**: tick what goes in (your data, your settings, your '
         'Plenty Connect details) and save one file, locked with a password if you like. Keep it somewhere safe, like '
         'a USB stick or a cloud folder. **Settings › Backups** makes automatic backups to a folder you pick. With '
         'Plenty Connect, your things are on your server too, and the server backs itself up every night.'),
        ('How do I move to a new phone?',
         '**With Plenty Connect:** install the apps on the new phone and join (scan the QR code in the Plenty Connect '
         'app and tap **Join all my apps**, or answer **Use Plenty Connect?** when an app starts for the first time). '
         'Everything of yours comes straight down.\n\n'
         '**Without a server:** on the old phone, open **Settings › Your data › Move to a new phone**, and follow the '
         'steps on both phones. Both phones need the same Wi-Fi (or one phone\'s hotspot). It\'s encrypted and goes '
         'straight from phone to phone. Or save a file with **Choose what to export** on the old phone and bring it in '
         'with **Choose what to import** on the new one.'),
        ('Can my two phones stay the same without a server?',
         'Yes. In **Settings › Plenty Connect › Other ways to sync**, choose **Sync with your other phone** on both '
         'phones and scan the code one shows with the other (check both show the same six numbers). After that they '
         'stay in step whenever they\'re on the same Wi-Fi, encrypted from phone to phone. The last change wins, and '
         'something deleted on one phone goes to the other\'s recycle bin. **Sync through a folder** does the same '
         'through a folder both phones can see (a USB stick, Syncthing, a cloud folder), locked with a password. Each '
         'app\'s page says what it keeps in step.'),
        ('Does bringing something in replace what I have?',
         'No. Bringing things in always adds: anything with the same name is kept twice rather than written over, and '
         'nothing you have is removed. With **Choose what to import**, you tick exactly what comes back.'),
        ('I deleted something by mistake',
         'Look in **Settings › Recycle bin** (some apps have it in their menu too): deleted things wait there for 30 '
         'days. With Plenty Connect, an admin can also put back anything deleted in the last 30 days from **Recently '
         'deleted** on the server\'s web page or in the Plenty Connect app, and it comes back on every phone it was '
         'on.'),
        ('What does the backup password do? I forgot it.',
         'It locks every automatic backup (in **Settings › Backups**), so a copied backup is no use to anyone else. '
         'It\'s kept sealed by your phone\'s secure hardware. If you forget it, backups made with it can\'t be opened: '
         'nobody (us included) can get it back. Set a new one and make a fresh backup straight away.'),
    ]),
    ('Plenty Connect (optional)', [
        ('How do I join my household\'s server?',
         'Easiest: install the **Plenty Connect** app, scan the QR code from the server\'s web page (**Add a device**), '
         'then tap **Join all my apps**. Every Plenty app on the phone joins as you. Apps installed later ask **Use '
         'Plenty Connect?** when they start, or say **Welcome back**: one tap and they\'re in. You can also join one '
         'app on its own from its **Settings › Plenty Connect › Scan the QR code**.'),
        ('How do I share something with my family?',
         'Join Plenty Connect first. Then open the list, calendar, note, card or recipe and tap **Share** (**Who sees '
         'it**), and choose **Shared with family**: **Everyone in the household** or the people you pick, each able to '
         'edit or view only. (**On your account** keeps it to yourself on all your phones; **This phone only** keeps it '
         'off the server altogether.) You stay the owner: only you can change who it\'s shared with, or delete it. '
         'Taking a share away takes it off their phones. Without a server, **Share with someone** sends one thing to '
         'a phone nearby with a QR code, or through any app.'),
        ('Something shared with me says "View only"',
         'Whoever shared it chose view only. Ask them to change you to **Can edit**.'),
        ('How do I stop syncing, or leave the server?',
         'In the app\'s **Settings › Plenty Connect**: **Disconnect this app** stops only that app (your data stays on '
         'the server). **Leave the server** takes you off on every phone: choose to keep your data on the server, or '
         'have it deleted in 30 days. What\'s on your phones stays on your phones either way.'),
        ('An app asks me to join again',
         'From version 0.20.0 the link between phone and server must be encrypted, and phones that joined before '
         'Plenty Connect 0.2.0 can\'t do that. Scan a new code (the server\'s **Add a device**, or **Join all my apps** '
         'in the Plenty Connect app) and everything carries on: nothing on the phone or the server is lost.'),
        ('Is it safe? Who can see my things on the server?',
         'The people you share with, and the household\'s admins. The link between phone and server is encrypted '
         '(even at home), the data is encrypted on the server\'s disk, and each app signs every request with its own '
         'key. But until end-to-end encryption arrives, the household\'s admins can see and download people\'s data '
         '(each download is logged, and shows in that person\'s **Who saw what**). Things sealed on the phone, like '
         'locked notes and folders, stay sealed. A household server is run by someone the family trusts. End-to-end '
         'encryption is planned as a step in setting up the server, on unless the admin turns it off.'),
        ('Where do I find the full guide?',
         f'The [Plenty Connect guide]({CONNECT_GUIDE}) covers setting the server up, people and admins, passphrases, '
         'phones, sharing, backups, updates, Home Assistant and getting to it away from home.'),
    ]),
    ('Settings and privacy', [
        ('Every app\'s settings are in the same order',
         'On purpose: **Plenty Connect** (with **Other ways to sync**), **Your data**, **Backups** and the **Recycle '
         'bin**, then the app\'s own settings, **Notifications**, **Permissions**, **Make it yours**, **Accessibility**, '
         '**Language and region**, **Format**, **Privacy and security**, and **Help**, **Send feedback** and **About**. '
         'An app with real technical settings has **Advanced** just before Help; rows an app has nothing for aren\'t '
         'there (Plenty Calculator has no Plenty Connect). **Search settings** at the top finds any setting.'),
        ('How do I lock the app?',
         'Open **Settings › Privacy and security › App lock** and choose fingerprint or face, a PIN or a pattern, and how '
         'long it stays unlocked after you leave it. The PIN and pattern are kept on the phone as a salted hash. Turn on '
         '**Hide from screenshots** there too: it also blanks the app\'s preview in your recent apps.'),
        ('What does the Permissions page show?',
         '**Settings › Permissions** lists every permission the app uses, what it\'s for in plain words and whether '
         'it\'s allowed. Tap one to allow it, or to open Android\'s page for it. **App permissions** at the bottom opens '
         'all of them in Android\'s settings.'),
        ('Where are units, dates and the 12 or 24-hour clock?',
         '**Settings › Format**: units and measurements, currency, how dates are written, 12 or 24-hour time and the '
         'first day of the week. Each starts from your region (**Settings › Language and region**), and you can change '
         'any of them. They\'re the same setting in every Plenty app.'),
        ('Can I copy my look and settings to another app or phone?',
         'Yes: **Settings › Your data › Choose what to export**, tick only **Settings**, then bring the file in on the '
         'other phone with **Choose what to import**. It holds settings only (colours, layout, accessibility), never '
         'your data or anything secret. **Reset all settings** (**Your data › On this phone**) puts every setting back '
         'without touching your data or app lock.'),
        ('Reminders or notifications come late, or not at all',
         'Some phones close apps in the background to save battery. In the app\'s **Settings › Permissions**, allow '
         'notifications and **Alarms and reminders** if it lists them, and set battery use to **Unrestricted**. '
         '[dontkillmyapp.com](https://dontkillmyapp.com/) has steps for each phone brand.'),
    ]),
    ('Problems and ideas', [
        ('The app closed unexpectedly',
         'Sorry about that. The next time you open it, it says so and offers **Copy details**. Those details stay on '
         'your phone: nothing is sent anywhere. Paste them into **Settings › Send feedback** (email Plenty Software, '
         'or report it on GitHub) and we\'ll fix it.'),
        ('How do I report a problem or suggest something?',
         '**Settings › Send feedback**: **Email Plenty Software** (no account needed; tick the box to add the app and '
         'Android versions and the phone\'s model, and it shows exactly what goes in), or **Report on GitHub** (needs '
         'a GitHub account; everyone can see it). Or email [support@plentysoftware.org]'
         '(mailto:support@plentysoftware.org) yourself. Security problems: please follow the app\'s **SECURITY.md** '
         'instead of a public issue.'),
        ('Can I help?',
         'Yes: report bugs, suggest ideas, or send a pull request. Every app builds with Android Studio from its GitHub '
         'repo (see **Build** on its page).'),
    ]),
]

# ---- each app's own -----------------------------------------------------------------------------------------------
TALK_FAMILY = [
    ('Talk, or Phone, Messages and Contacts: which should I install?',
     'Either. Plenty Talk has calls, texts and contacts in one app. Plenty Phone, Messages and Contacts are the same '
     'app split three ways, if you\'d rather keep them apart. They\'re built from the same code, share private contacts '
     'and the recycle bin, and you can mix them (say Talk for calls and texts, plus Contacts).'),
    ('How do I make it my phone or texting app?',
     'The app asks the first time you open it. To change it later: **Settings › Apps › Default apps** on your phone, '
     'then **Phone app** and **SMS app**. If Android won\'t let you pick it, allow restricted settings first (see '
     '"Android blocks a setting" above). Only one app can be the default for each.'),
    ('Do emergency calls work?',
     'Android always makes emergency calls through your phone\'s own built-in phone app, so keep that installed and '
     'enabled (you don\'t need to use it). Plenty Talk and Plenty Phone hand emergency numbers to it.'),
    ('Incoming calls ring, but the screen doesn\'t turn on',
     'Allow the app to show over other apps and to show full-screen notifications (it asks; or **Settings › Apps ›** '
     'the app). Some brands also need battery use set to **Unrestricted**. There\'s an **Incoming calls full screen** switch '
     'in **Settings › Calls and dialpad**.'),
    ('Some contacts are missing',
     'Check which accounts are shown (**Settings › Accounts**) and whether **Only contacts with numbers** is on '
     '(**Settings › Contacts**). Contacts in accounts the app can\'t see (some work profiles) won\'t appear.'),
    ('Group texts arrive as separate messages',
     'Turn on **Send group texts as picture messages** in **Settings › Messages**: replies then stay in one conversation (your '
     'carrier may charge for MMS).'),
    ('Picture messages won\'t send or arrive',
     'Picture messages (MMS) need mobile data, even on Wi-Fi. Check mobile data is on and, if your carrier needs it, '
     'the APN settings. If the other person doesn\'t get them, turn off **As big as my carrier allows** in '
     '**Settings › Messages**: carriers limit MMS size.'),
    ('How do I block someone?',
     'Add numbers (or bring in a list of them) and blocked words in **Settings › Blocking**, with switches for '
     'numbers not in your contacts and hidden numbers. **Silence unknown callers** sends them quietly to voicemail '
     'instead.'),
    ('Can I use the app during a call?',
     'Yes. Opening Talk, Phone, Messages or Contacts while you\'re on a call opens the app as usual, with a call bar at '
     'the top (Mute, Speaker and End; tap it for the full call screen). **Back to Talk** on the call screen leaves the '
     'call running.'),
    ('Do my texts and calls go to my server?',
     'Only if you join Plenty Connect. Then your contacts, call history and texts are kept on your own server (only '
     'you can see your calls and texts), so a new phone has them all. Nothing goes anywhere else.'),
    ('Why doesn\'t Plenty Talk use RCS?',
     'RCS is the "chat" kind of texting in Google Messages and on the iPhone. Its rules are open to read, but an app '
     'can only send RCS if a carrier\'s or Google\'s RCS server lets it in, and Android keeps its RCS parts for apps '
     'that come with the phone and are certified by the carrier. Apps from F-Droid, like Talk, can\'t get in, and we '
     'won\'t send your texts through Google Messages.\n\n'
     'So Talk uses ordinary texts and picture messages (SMS and MMS), which reach everyone, Google Messages and '
     'iPhone users included. Later, Plenty chat will let Plenty users text each other through their own Plenty '
     'Connect server, with read receipts, reactions and full-quality photos, falling back to SMS and MMS for '
     'everyone else. If RCS opens up to apps like Talk, we\'ll add it.\n\n'
     'Read more: [Android\'s documents on RCS for apps](https://source.android.com/docs/core/connect/ims-single-registration) '
     '· [the GSMA\'s RCS standard](https://www.gsma.com/solutions-and-impact/technologies/networks/rcs/) '
     '· [GrapheneOS\'s RCS work](https://www.privacyguides.org/news/2026/11/21/grapheneos-made-a-proof-of-concept-rcs-messaging-app/)'),
]

FAQ = {
    'talk': TALK_FAMILY,
    # 0 which app, 1 default app, 2 emergency calls, 3 screen on for calls, 4 missing contacts, 5 group texts,
    # 6 picture messages, 7 blocking, 8 using the app during a call, 9 what goes to the server, 10 why no RCS
    'phone': [TALK_FAMILY[i] for i in (0, 1, 2, 3, 4, 8, 9)],
    'messages': [TALK_FAMILY[i] for i in (0, 1, 4, 5, 6, 7, 8, 9, 10)],
    'contacts': [TALK_FAMILY[0], TALK_FAMILY[4], TALK_FAMILY[8],
                 ('What are private contacts?',
                  'Contacts kept only inside the Plenty apps, never in a phone account, so other apps can\'t read them. '
                  'Plenty Talk, Phone and Messages on the same phone see them too.'),
                 ('How do I move contacts in or out?',
                  'Import or export a standard **.vcf** file from the menu, or use **Settings › Your data**. '
                  'With Plenty Connect, an admin can also download everyone\'s contacts as .vcf from the server.')],
    'calendar': [
        ('Can I see my Google, Nextcloud or other calendars?',
         'Yes. Plenty Calendar shows every calendar on the phone. To sync one with an online account, add the '
         'account with an app like **DAVx⁵** (Nextcloud, Fastmail, iCloud and any CalDAV server) or the Google '
         "account, then switch those calendars on in Plenty Calendar's **Calendars** panel."),
        ('How do I subscribe to school terms, sport or public holidays?',
         "Tap **+** and **Add a linked calendar**, then paste the web address (it usually ends in .ics). It's "
         'read-only and updates by itself. With Plenty Connect (0.20.0 or newer), anyone can pick **Share with '
         'family** so the server fetches it and the whole household gets it; a link already on your phone can be '
         'moved there from its **Link settings**. Only an admin can add a link to an address on your home network.'),
        ('How do I share a calendar with my household?',
         "Join Plenty Connect, then open the calendar's **Share**: everyone or picked people, each **Can edit** or "
         '**View only**. Each person sees it in their own colour. **Link for any calendar app** gives a view-only '
         'link for people using another calendar app (it works away from home once your server has an away address).'),
        ('How do I delete a calendar?',
         'Tap **Calendars** on the bottom bar, tap **⋮** beside the calendar, then **Delete calendar** at the '
         'bottom. Or go to **Settings › Calendars** and tap **Delete a calendar** (or tap the calendar itself). The '
         'calendar and its events go to the recycle bin for 30 days, and from every phone it syncs to. Calendars '
         "that aren't yours to delete (someone else's shared with you, DAVx⁵ or Google ones, Home Assistant's, and "
         "this phone's first calendar) can be hidden instead, and the app says why."),
        ('Can Plenty Clock or other apps see my calendars?',
         'Yes, if you want them to: **Settings › Calendars › Show in other apps**. Plenty Calendar then keeps a '
         'read-only copy of every calendar in your phone\'s own calendar store (under "Plenty Calendar"), holidays '
         'as all-day events in the "Holidays" calendar, so Plenty Clock\'s next event and **Skip public holidays** '
         "find them. Any app you've allowed to read your calendar can read them too, so it's off until you turn it "
         'on. Turn it off and the copies go.'),
        ('Can my two phones share calendars without a server?',
         'Yes: **Settings › Plenty Connect › Other ways to sync › Sync with your other phone**. Scan the code on one '
         'phone with the other, check the six numbers match on both, and your calendars and events stay in step '
         'whenever both phones are on the same Wi-Fi (encrypted; nothing goes through the internet). A delete on one '
         "phone goes to the other phone's recycle bin. On a phone joined to Plenty Connect, calendars on your "
         'account already sync through the server, so only "this phone only" ones go phone to phone.'),
        ('How do I bring in or save an .ics file?',
         'Tap **+** and **Bring in calendar files** (you can pick many files at once), or open an .ics file from '
         'your files or email. Export saves standard .ics files, password-protected if you like.'),
        ('Reminders show but make no sound, or come late',
         "Check the reminder sound in Calendar's settings, that notifications are on, and that battery use is "
         '**Unrestricted**. See "Reminders or notifications come late" above.'),
        ('Do time zones work?',
         "Yes. Events are made in your current time zone, and you can set an event's own time zone when you edit it, "
         'so a flight shows at the right local time.'),
        ("Can I see Home Assistant's calendars?",
         'Yes, through Plenty Connect: an admin connects Home Assistant on the server and turns on **Show Home '
         "Assistant calendars**. They appear for everyone it's allowed for, two-way where Home Assistant can change "
         'them.'),
        ('I reinstalled and my calendars are missing',
         'From Plenty Calendar 0.10.0 and Plenty Connect 0.11.0, your own calendars come back when you join again. '
         'Update both, then rejoin (Settings › Plenty Connect). If something is still missing, an admin can check '
         '**Recently deleted** and the nightly backups on the server.'),
    ],
    'notes': [
        ('Where are my notes kept? Can I open them on my computer?',
         'Every note is a plain Markdown (.md) file in a folder you choose (in **Settings**, under **Notes**), or '
         "inside the app if you haven't picked one. Any app or computer can open them, and they'll still open in "
         'twenty years.'),
        ('Can I sync notes with Nextcloud, Syncthing or my computer?',
         'Yes: pick a folder that Nextcloud, Syncthing, Dropbox or OneDrive keeps in step (**Settings › Notes '
         'folder**), and Plenty Notes uses it directly. To keep two of your own phones the same without a server, '
         'use **Settings › Plenty Connect › Other ways to sync › Sync with your other phone** (scan a code once; it '
         "syncs over your Wi-Fi, encrypted). Or join Plenty Connect to keep notes on your household's server and "
         'share them.'),
        ('I changed the notes folder and my notes are gone',
         "They're not gone: notes made before stay in the old folder. Switch back to it, or move the .md files into "
         'the new folder with a file manager.'),
        ('What formatting can I use?',
         'Markdown: `# Heading`, `**bold**`, `_italic_`, `- lists`, `- [ ] checkboxes`, `> quotes` and links. The '
         'formatting row above the keyboard adds them for you, and the formatted view shows the note as it reads.'),
        ('How do I share a note or a folder?',
         'With Plenty Connect: open the note or folder and tap **Share**, then pick everyone or some people, each '
         'able to change it or only read it. Shared notes from others appear in their own folders.'),
        ('Can I get back an older version of a note?',
         'Yes: open the note, then its menu, **Old versions**. Your phone keeps a copy as you write (at most every '
         "10 minutes), and with Plenty Connect the server keeps every version it's sent, both for 30 days. Tap one "
         'to read it, and **Put this version back** if you want it. Deleted notes wait in the recycle bin for 30 '
         'days.'),
        ('Are my notes backed up?',
         'Turn on daily backups (**Settings › Backups**): every note, its photos and files, and your templates in '
         'one .zip in a folder you pick (the newest 10 kept), and with Plenty Connect on your server too (the last '
         '10 from each phone).'),
        ('Can I lock a single note?',
         'Yes: open the note, then its menu, **Lock with a password**. The note (and its photos and files) is sealed '
         'with AES-256 on your phone, so the file, a backup and your Plenty Connect server only ever hold the sealed '
         'note. It stays open 5 minutes after you leave it, and closes when you lock the phone. Share a locked note '
         "and the other person needs the password too. If you forget the password, the note can't be opened: nobody "
         "can get it back for you. The note's title isn't locked (it's the file's name)."),
        ('How do I add a photo or a file to a note?',
         'Tap 📎 at the start of the formatting row: take a photo, choose photos, or choose any file. It goes in '
         "where the cursor is, and shows in the formatted view. The note's photos and files are along the top of the "
         "note: tap one to open it, hold it to send it, save a copy or take it out. They're kept next to the note in "
         'a `.attachments` folder, so other Markdown apps show them too. Files up to 50 MB go to Plenty Connect and '
         'your other phone with the note (big ones in pieces; a server older than 0.12 takes 8 MB at most).'),
        ('How do templates work?',
         'Start a new note and pick one from **Start from** under the title, or hold **+**. Make your own from any '
         "note (its menu, **Save as template**), or from **Folders › Templates**. Put `{{date}}` in a template's "
         "name (like `Journal {{date}}`) and each new note gets that day's date as its title. `{{time}}` and "
         '`{{weekday}}` work too. Templates are plain .md files in `.templates` in your notes folder.'),
        ('Can I export a note as a PDF, or print it?',
         "Yes: the note's menu has **Export** (Markdown, PDF or plain text, then save it to a folder or send it to "
         'an app) and **Print** (which can also save a PDF). A locked note goes out unlocked: the app says so first.'),
        ('Can I open a .md file from my file manager?',
         'Yes: open it with Plenty Notes, then **Just read it** (nothing is saved) or **Add to my notes**. Sharing '
         'text, photos or a PDF to Plenty Notes makes a new note with them in it.'),
        ('Is there a widget?',
         'Three: **New note**, **A note** (one note you pick: hold the widget to pick another) and **Pinned notes**. '
         "There's a **New note** tile for Quick Settings too, and **New note** and **Search notes** when you hold "
         "the app's icon. With App lock on, widgets show titles only; a locked note only ever shows its title."),
    ],
    'to-do': [
        ('Reminders come a few minutes late',
         "Android may hold reminders back to save battery. In To Do's **Settings › Permissions**, allow **Alarms and "
         "reminders** so they arrive on the minute, and set battery use to **Unrestricted** if they still don't."),
        ('Where is the Shopping tab?',
         "It shows by itself once you have a shopping list (or Home Assistant's shopping list). To have it straight "
         "away, turn it on in To Do's settings. Ticked items slide to the bottom."),
        ('How do I change between Sticky notes and Planner?',
         "In To Do's settings, pick the look: sticky notes on charcoal and yellow, or Planner cards with a "
         "progress bar. Picking one sets its colours (change them any time in **Make it yours**). Your lists don't "
         'change.'),
        ('How do I share a list?',
         'With Plenty Connect: open the list and tap **Share**, then everyone or some people, each able to tick and '
         'change it or only see it. When someone else changes a shared list, To Do can tell you (in its notification '
         'settings).'),
        ('Can it work with Home Assistant?',
         'Yes, through Plenty Connect: an admin connects Home Assistant on the server (web page or Connect app, '
         '**Home Assistant**). Its to-do lists, including the shopping list, then stay in step both ways. Turn on '
         '**Add new lists by themselves** for new Home Assistant lists to appear on their own.'),
        ('How do I arrange, pin or archive lists?',
         'Hold a list to select it, then pin it to the top or archive it. Choose **Custom** order and drag lists '
         'where you want them. Archived lists are under **Archived**, and come back with your other lists on a new '
         'phone.'),
        ('Are my lists backed up?',
         'Turn on daily backups (**Settings › Backups › Back up every day**): every list in one file in a folder you '
         "pick (the newest 10 kept), and on your Plenty Connect server too. Restoring adds back what's missing and "
         'never removes anything.'),
    ],
    'clock': [
        ('Will my alarm ring if the phone restarted, or is on silent?',
         "Yes. Plenty Clock uses Android's own alarm clock, so alarms ring on silent, in Do Not Disturb and in "
         "battery saver, and even after an overnight restart before you've unlocked the phone."),
        ("My alarm was late or didn't show on the lock screen",
         'In **Settings › Permissions**, allow **exact alarms** (rings at exactly the right time), **full-screen** '
         'alarms (Snooze and Stop over the lock screen) and unrestricted battery use. Some phone brands need the '
         'battery step: see [dontkillmyapp.com](https://dontkillmyapp.com/).'),
        ('Can I wake up to my music?',
         "Yes, with Plenty Music installed: pick a playlist as the alarm's sound."),
        ('What does "Next calendar event" do?',
         "It's off until you turn it on. Then Clock shows your next event from the phone's calendars (Plenty "
         "Calendar's included) above your alarms. It only reads the next two weeks, on the phone, and keeps and "
         'sends nothing.'),
        ('Do timers keep going when I close the app?',
         'Yes, timers and the stopwatch keep running. Saved timers (like eggs or the washing machine) are kept with '
         'Plenty Connect; running ones stay on the phone.'),
        ("What's the difference between a wake-up alarm and a standard alarm?",
         'A wake-up alarm is for getting up. It has a sleep wheel: drag the moon to your bedtime and the sun to when '
         'you want to wake, and the colour shows how much sleep that gives you (green for 7 to 9 hours, as '
         "Australia's Sleep Health Foundation recommends for adults). It can remind you when it's time for bed, and "
         "it's the one the morning read-out follows. A standard alarm is a plain alarm for anything else."),
        ('How do I stop myself turning alarms off in my sleep?',
         "Turn on **Prove you're awake** in **Settings**, **Waking up**: before an alarm stops you type a simple "
         'word shown on the screen (or shake the phone). **Are you awake?** asks you to tap a few minutes later, and '
         "rings again if you don't. In **Settings**, **Ringing**, **Slide to stop** (on by default) means a sleepy "
         'tap can only snooze.'),
        ('Can my lights come on before my alarm?',
         'Yes, with Home Assistant: in **Settings**, **Home Assistant**, connect through Plenty Connect (or straight '
         'to Home Assistant with an access token), choose your lights and how early they start. Clock also sends a '
         '`plenty_clock_alarm` event each time an alarm rings, snoozes or stops, for your own automations.'),
        ('Can an alarm start a Home Assistant scene?',
         'Yes. Open the alarm and choose **Start a Home Assistant scene**, then pick one, like "Wake up" or '
         '"Bedtime": it starts as the alarm rings. Through Plenty Connect, the list shows what an admin has ticked '
         "on the server's **Home Assistant** page (scenes, lights, scripts and switches), and only for people an "
         'admin has given Home Assistant. Nothing in the list? Ask an admin to tick some in **Plenty Connect › Home '
         'Assistant**. This needs Plenty Connect 0.20.0 or newer. Without a server, connect straight to Home '
         'Assistant with its address and an access token instead.'),
        ('Can my alarms be the same on two phones without a server?',
         'Yes. In **Settings › Plenty Connect › Other ways to sync**, choose **Sync with your other phone** on both '
         "phones and scan the code one shows with the other. Your alarms, timers, world clocks and Clock's settings "
         "stay the same on both whenever they're on the same Wi-Fi, encrypted from phone to phone. The last change "
         "wins, and something deleted on one phone goes to the other's recycle bin. **Sync through a folder** does "
         'the same through a folder both phones can see (a USB stick, Syncthing, a cloud folder), locked with a '
         'password.'),
        ('How do I pause alarms for the holidays?',
         'On the **Alarms** tab, tap the options button at the top and choose **Pause all alarms**, then the day '
         'they should start again. For public holidays, choose a holidays calendar in **Settings**, **Alarms**, and '
         'turn on **Skip public holidays** for the alarms that should.'),
        ("Where does the morning read-out's weather come from?",
         'From Plenty Weather on the same phone once it shares its forecast, otherwise from '
         '[Open-Meteo](https://open-meteo.com) (free, no account) for the place you choose. Open-Meteo only sees '
         "that place. The voice is your phone's own text-to-speech: choose a natural one in **Settings**, **Waking "
         'up**, **Morning read-out**.'),
        ('Will my alarms be on my new phone?',
         "With Plenty Connect, your alarms, groups, saved timers, saved stopwatch times, world clocks and Clock's "
         'settings come back on a new phone straight away. Without it, use **Move your data** (see above).'),
    ],
    'calculator': [
        ("Why doesn't it sync or back up to my server?",
         "There's nothing worth syncing in a calculator, so it never joins Plenty Connect and your sums never leave "
         'the phone. Use **Settings › Your data** to take your history, memory, saved conversions and settings to '
         'another phone: **Choose what to export** saves a file, and **Transfer between devices** sends everything '
         'straight to the other phone over your Wi-Fi. For copies on a schedule, use **Settings › Backups**.'),
        ('Does it go online?',
         'For the internet, only for currency, and only once you turn it on (the first time you open Currency it '
         'asks, with **Turn on** and **Keep off**). It then fetches public exchange rates from '
         '[Frankfurter](https://frankfurter.dev): one HTTPS request, no account, nothing about you or your sums in '
         "it. The rates are kept on the phone so currency works offline, and they update when they're more than 6 "
         'hours old and you open Currency, or when you tap the rates line. Turn currency off in Settings, Converter, '
         'and the kept rates are deleted. A settings file or Transfer between devices can turn currency off but never on: '
         'going online is only ever your choice on that phone. (**Transfer between devices** talks to your other phone '
         'over your own Wi-Fi, encrypted, never through the internet.)'),
        ('How do I switch to the converter or a tool?',
         'Tap the name in the top bar (Basic, with a ▾) to open **Switch to**: Basic and Scientific, the '
         'Converter and every tool, in groups, with a search and your recent ones at the top. Settings, Numbers '
         'and keys, **Open in** picks what shows when you open the app. You can also hold the app icon for the '
         'converter, GST and tip and split.'),
        ('How does the converter work?',
         "Pick a kind of unit from the row at the top, then tap a unit's name to change it. Tap either box to type "
         'in it; the other one follows. ⇄ swaps the units, **Save this conversion** keeps it in the row of chips, '
         'with your recent ones beside it. From the calculator, hold the sum and tap **Convert this**.'),
        ('How do the memory keys work?',
         'In Scientific (or turned sideways): **M+** adds the number on screen to memory, **M−** takes it away, '
         "**MR** puts what's in memory into the sum, and **MC** empties it. An **M** on the display means memory "
         'holds something.'),
        ('Can I change the GST rate?',
         "Yes: Settings, Tools, GST rate. It's 10% (Australia's) to start with; set it to anything from 0 to 100% "
         "for another country's GST or VAT."),
        ('How do percentages work?',
         "The way you'd expect: 200 + 10% is 220 (10% of 200 added on)."),
        ('Where are the scientific keys?',
         'Tap the name in the top bar and pick **Scientific**, or turn the phone on its side to see every key at '
         'once. Degrees or radians: the **Deg** key, or settings.'),
        ('How do I copy an answer or paste a number?',
         'Hold the sum to copy the answer, or paste a number or a whole sum from anywhere.'),
        ('How much history does it keep?',
         "The last 200 sums, on the phone only, plus any you pin (pinned sums stay at the top and aren't cleared). "
         'Tap one to use it again. Hold one to choose it, tap others to choose them too, then **Pin to the top**, '
         '**Copy** or **Delete** from the top bar. You can search them, and turn history off in '
         'settings. A deleted sum, or a cleared history, goes to **Settings › Recycle bin** for 30 days, where you '
         'can put it back.'),
        ('Can I change decimal places or number grouping?',
         'Yes: **Auto** shows as many decimal places as the answer needs (up to 10), or pick a fixed number. '
         'Grouping shows 1,284,000 rather than 1284000.'),
        ('Can it use a decimal comma?',
         'Yes: numbers follow your region (**Settings › Language and region**). Where a region writes 1.284,5, the '
         'decimal key shows a comma and answers are written that way. You can still type a point on a keyboard that '
         'only has one, and pasting 1.284,50 or 1,284.50 both work.'),
        ('How do backups work?',
         '**Settings › Backups**: choose a folder (on the phone, an SD card or a cloud folder your phone shows), '
         'then **Back up** daily or weekly, or tap **Back up now**. Each backup is the whole Export everything '
         'file; the newest 8 are kept. Turn on **Password for backups** and every backup is locked with it '
         "(it's kept sealed by your phone's secure hardware; forget it and those backups can't be opened). Bring "
         'one back with **Your data › Import**, or **Bring back a backup** when you first open the app.'),
        ('How do I add up my shifts for the week?',
         'Open **Time maths** (Switch to), work out a shift with Start, Finish and the unpaid break, then tap **Add '
         'to the week**. The **This week** card lists each shift with its day (tap a day to change it, hold it to '
         'remove it) and the **Week total**. **Start a new week** clears it. The week stays on this phone.'),
    ],
    'voice-recorder': [
        ('Does it keep recording with the screen off?',
         'Yes. It also pauses for a phone call and carries on after, and if the phone fills up or the app is closed, '
         'what it has so far is saved.'),
        ('What format are recordings, and how big?',
         'M4A unless you change it (**Settings › Recording**, or for one recording on the recording screen). About a '
         'minute of mono speech takes:\n\n| Format | Size a minute | Good for |\n|---|---|---|\n| M4A, high / '
         'standard | about 1 MB / 0.5 MB | almost everything; plays everywhere |\n| MP3, high / standard | about 1 '
         'MB / 0.5 MB | old players and car stereos |\n| FLAC | about 2.5 MB at 44.1 kHz | keeping every bit, at '
         "half WAV's size |\n| WAV | about 5 MB at 44.1 kHz | editing in other software |\n| 3GP | about 0.2 MB | "
         'long voice notes on a full phone (always 16 kHz mono) |\n\nStereo doubles WAV and FLAC and adds half to '
         'M4A and MP3. 16 kHz is plenty for speech and a third the size in WAV and FLAC.'),
        ('How does transcription work? Is it private?',
         'It runs entirely on your phone with [whisper.cpp](https://github.com/ggml-org/whisper.cpp) and one of '
         "[FUTO's Whisper models](https://keyboard.futo.tech/voice-input-models) (OpenAI's Whisper, fine-tuned to be "
         "quick on phones). What you say is never sent anywhere. The first time you record, the app asks if you'd "
         'like it; it then needs a model, downloaded once from FUTO in **Settings › Transcription** (English-74, '
         'about 80 MB, is recommended; English-39 is quicker, English-244 more accurate). You can also download any '
         "of FUTO's models (including other languages) from their site and **Import a model file**.\n\nWords appear "
         "a few seconds after they're said. Turn **Start transcribing when recording starts** off to choose when: "
         'tap **Transcribe** on the recording screen for just the part you want. Any older recording can be '
         'transcribed from its details. If you leave the app, it carries on in the background with a notification.'),
        ('Can I use a Bluetooth headset or another microphone?',
         'Yes. Pick it in **Settings › Recording › Microphone**, or for one recording on the recording screen '
         "(choices show when it's connected). A Bluetooth headset records like a phone call: 16 kHz mono at most."),
        ('Where are my recordings? Can I copy them to my computer?',
         'Inside the app. **Settings › Your data › Save recordings to a folder** saves every recording as an '
         'ordinary sound file to a folder you pick (the phone, an SD card, a USB stick or a cloud app), with a list '
         'of their names, descriptions, transcripts, markers and stars. You can add recordings from a folder too.'),
        ('How do I send a recording to someone?',
         'Tap it and then **Share with someone** (or press and hold it in the list). **Send with another app** sends '
         'the recording itself at full quality (Quick Share, Bluetooth, messages, email). **Send to a phone nearby** '
         'shows a QR code: on the other phone open Plenty Voice Recorder, **Settings › Your data › Move to a new '
         "phone › Scan another phone's code** (same Wi-Fi, encrypted, straight from your phone, with its transcript "
         'and markers, any length). **People on Plenty Connect** shares it on your server, each person able to edit '
         'it or only listen. Where it was made never goes with it.'),
        ('Are recordings saved to my server?',
         'With Plenty Connect, every recording is saved to your household server with its description, transcript '
         'and markers, kept to yourself or shared with the household or some people. Long recordings (WAV and FLAC '
         'get big) go up in pieces and carry on after a dropped connection, up to 4 GB each. Recordings from your '
         'other phones take no room on this one until you play them. Update your server to 0.20.0 so a phone still '
         "on an older Voice Recorder can't wipe a transcript."),
        ('Can my two phones keep the same recordings without a server?',
         'Yes. On one phone open **Settings › Plenty Connect › Other ways to sync › Sync with your other phone** and '
         'show the code; scan it on the other phone in the same place, and check both show the same six numbers. '
         'From then on, whenever both are on the same Wi-Fi, your recordings (with descriptions, transcripts, '
         'markers and the sound itself, at full quality) stay in step, encrypted, phone to phone. Long WAV or FLAC '
         'recordings can take a few rounds: they carry on where they stopped. Recordings kept on this phone only, '
         'and ones shared with you, stay where they are. **Sync through a folder** does the same through a folder '
         "both phones can reach (a cloud app's, say), locked with your backup password."),
    ],
    'wallet': [
        ('How do I add a card?',
         'Tap **Add**, then scan the barcode, use a photo or screenshot, type the number, or open a .pkpass or PDF '
         'ticket. Moving from another app? Import Catima, FossWallet or PassAndroid backups, or a spreadsheet.'),
        ("How do I keep a gift card's balance?",
         'Add it with **Add › A gift card**: scan it and say how much is on it. After shopping, open it and tap '
         "**Update balance**. Type what's left, or what you spent, and Wallet works out the other. Turn on **Gift "
         "card balance** in Settings › Notifications for a reminder when it's low or about to run out with money on "
         'it.'),
        ('I have a PDF with several tickets',
         'Open or share the PDF to Wallet. It finds every ticket in it and offers to add them all (or the ones you '
         'tick), each as its own pass with a picture of its page, so the seat and small print are still there.'),
        ("The shop's scanner won't read my card",
         'Turn the screen brightness up (Wallet does it by itself while a barcode shows, if that setting is on), '
         "hold the phone still and flat, and try the card's number if the scanner still won't read it. Check the "
         'barcode type matches the card (edit the card to change it).'),
        ('Are my ID cards safe?',
         'ID cards (a licence or Medicare card) stay locked until you unlock with your fingerprint, face or PIN, are '
         'kept out of screenshots, and are never shared with anyone. **Keep ID cards on this phone only** in '
         "settings makes sure they're never sent to your server either (copies already there are taken off)."),
        ('Can I share a card with my family?',
         'With Plenty Connect, open the card and choose **Who sees it**: the household or some people (a shared '
         "supermarket card, say). ID cards can't be shared."),
        ('Do boarding passes and tickets update?',
         'Yes, passes (.pkpass) from airlines and venues update their gate, seat and time when the issuer changes '
         'them, on any connection (change it to Wi-Fi only in Settings › Pass updates). Wallet reminds you 3 hours '
         'before a flight and 2 hours before anything else (Settings › Notifications).'),
        ('How do I move my cards out?',
         "Settings › Your data › **Choose what to export**: choose the file (Plenty Wallet's own, Catima, Apple "
         'Wallet passes or a spreadsheet) and tick the cards. **Move to a new phone** takes everything, photos, '
         'passes and settings included. With **Keep ID cards on this phone only** on, ID cards only go when you tick '
         'them yourself (it asks for your fingerprint).'),
    ],
    'files': [
        ('How do I add my Nextcloud, NAS or other cloud?',
         'Add it as a cloud: Nextcloud, OpenCloud, ownCloud, Seafile, WebDAV, SFTP, FTP or S3 (SMB, for Windows '
         'shares, comes in a later version). Sign-ins are encrypted on the phone. Folders from other apps (like the Nextcloud app) '
         'open too.'),
        ('What does Plenty Connect keep for Files?',
         "Only Files' settings and your saved clouds, so a new phone has them. Never your files, and never your "
         'passwords.'),
        ('How do I scan a document?',
         'Use the scanner: it finds the page, straightens it and cleans it up. Add more pages, then save a PDF or '
         'pictures anywhere.'),
        ('Can I fill in and sign a PDF?',
         'Yes: open the PDF to highlight, draw, add text, fill in forms and sign. You can also merge, split, '
         'reorder, rotate or shrink PDFs.'),
        ('What is the safe folder?',
         "A folder only Plenty Files can open, behind your screen lock: other apps can't see what's in it."),
        ('Is the clean-up safe?',
         'Nothing is deleted without you seeing it first, and anything cleaned up waits in the recycle bin for 30 '
         'days.'),
        ('How do I send files to a computer or another phone?',
         'Send to phones nearby over Wi-Fi (it works with LocalSend on computers too), by QR code, or with any app.'),
        ('How do I send a file to someone through Plenty Connect?',
         "Share › **Send through Plenty Connect**, pick the files, then the person. They're sealed on your phone so "
         "only that person's phones can open them (your server can't), and they wait on the server until picked up, "
         'for 7 days at most. The person opens the same page in Plenty Files to save them. Your server needs Plenty '
         'Connect 0.20.0 or newer: if it\'s older, the page says "Your Plenty Connect server needs an update".'),
    ],
    'music': [
        ('Which servers does it work with?',
         'Jellyfin, Navidrome and any Subsonic server, WebDAV folders (like a NAS), and the music on '
         'your phone (SMB folders come in a later version), all merged into one library with no doubles. Add each one as a source in the app.'),
        ('Do my likes and playlists stay on my server?',
         "Yes. Likes are your server's favourites, playlists are its playlists and plays are reported to it, so the "
         'Jellyfin app (or your other players) see the same.'),
        ('How does Listen name a song? Does it record me?',
         'It sends a short fingerprint of the sound (never the recording itself) to a song-recognition service to name '
         'the song (a coming update moves this to services that officially allow it: AudD or ACRCloud, with your own '
         'key), then '
         'plays it from your library if you have it, or opens it in another app.'),
        ('How do music requests work?',
         "Ask for a song, album or artist, and your Plenty Connect server sends it to Lidarr (with an admin's "
         "approval if the household wants that). An admin sets Lidarr up on the server's **Music** page."),
        ('Can I play to speakers?',
         'Yes, to Music Assistant (set up on the server) and DLNA speakers. **Jam** lets friends on the same Wi-Fi '
         "add songs to the queue from their phone's browser."),
        ('Can I listen offline?',
         'Yes. Download albums and playlists, or turn on **Smart downloads** (Settings › Streaming and downloads) to '
         'keep your favourites and most-played songs on the phone within a limit you set. Then turn on **Offline '
         'mode** (in Library, next to Sort, or in Settings › Streaming and downloads): only music that plays with no '
         'connection shows, and nothing is fetched.'),
        ('Which kinds of music file does it play?',
         'On the phone: MP3, AAC and ALAC (M4A), FLAC, Ogg Vorbis, Opus, WAV, WebM and Matroska audio, AMR, AC-3, '
         "E-AC-3, DTS and TrueHD. Files the phone can't open by itself (WMA, APE, WavPack, AIFF, DSD, TTA, Musepack, "
         'TAK) play from Jellyfin, which converts them to FLAC as they play, or from Navidrome (converted to '
         'MP3). In a folder or on the phone, those files are counted under Settings › Music sources instead of '
         'failing to play.'),
        ("Can my household's Jellyfin be set up once for everyone?",
         'Yes, with Plenty Connect 0.20.0 or newer. An admin signs the server in to Jellyfin on its **Music** page '
         'and says which Jellyfin user each person is (or lets people pick). Then on any phone: Settings › Music '
         "sources › **Add from Plenty Connect**, and you're signed in without typing a password. Your sources, pins "
         "and settings are in your phone's backups on the server, so a new phone gets them back. (Jellyfin's Quick "
         "Connect can be turned off: then the address and user name are filled in and you type the "
         'password once.)'),
        ('Does it work with Android Auto?',
         'Yes. Plug in or connect to your car and Plenty Music is there with Home (pins, Liked songs, Recently '
         "played), Playlists, Albums, Artists and Downloads. If it doesn't show, open Android Auto's settings on the "
         'phone and turn Plenty Music on under Customise launcher.'),
        ('What\'s "Carry on"?',
         "If you've joined Plenty Connect, Home on your other phone or tablet shows what you were playing and where "
         'you were up to, with **Play here**. Only your own devices see it. Turn it off in Settings › Home and '
         'Library.'),
        ('Can I bring my Spotify playlists?',
         'Yes: import playlists from Spotify, Apple Music, M3U, XSPF, JSPF or CSV, with a check screen for near '
         'matches, and export any playlist the same ways.'),
    ],
    'recipes': [
        ('How do I save a recipe from a website?',
         "Share the page from your browser to Plenty Recipes (or paste the link): it's saved with its photo, "
         'ingredients and steps. Only links you give it are fetched from the web.'),
        ('How do I scan a cookbook?',
         'Choose **Scan a cookbook** and photograph page after page, or bring in a PDF. Every recipe is read on your '
         'phone (nothing is uploaded) and split out on its own, with its page kept beside it. A long scan carries on '
         "in the background. Lines it wasn't sure of are highlighted: check them against the page."),
        ('Will timers ring if my phone is on silent?',
         'Yes: cooking timers ring like an alarm, through silent and Do Not Disturb. Use **Try the sound** in '
         'settings to hear it.'),
        ('How do I share recipes and the meal plan with my family?',
         'Join Plenty Connect. Each recipe can be private, for the whole household, or some people (each able to '
         "edit or only view). Turn on the family meal plan in settings and everyone sees what's for dinner and can "
         'add meals.'),
        ('How do I share a whole book?',
         'On the **Books** tab, tap **⋮** on the book and **Share book**. Pick the household or some people, each '
         'able to edit or only view. Every recipe of yours in the book is shared that way too, as well as however '
         "it's shared on its own, and so is any recipe you add to the book later. A recipe that was on this phone "
         'only moves to your account so it can be shared. Unshare the book and its recipes go back to their own '
         'sharing.'),
        ('How does the shopping list work?',
         'On a recipe, tap **Add to shopping list** under the ingredients (or press and hold one ingredient, or use '
         "the week's **List** button on Plan). Each thing shows with its name ready to change: call it what you call "
         'it in the shop or in Restock ("Frozen peas and corn", not just "peas and corn"), untick anything you have, '
         'and tap **Add to shopping list**.\n\nThe first time, it asks where your list lives:\n\n- **Home '
         "Assistant**: things go on Home Assistant's Shopping List (or another to-do list you pick). With Plenty "
         'Connect and Home Assistant set up on the server, it goes through the server and Plenty To Do shows it too. '
         'Without a server, connect Home Assistant in **Settings > Shopping list** with its address and a long-lived '
         "access token.\n- **Plenty Recipes' own list**: a Shop tab appears at the bottom. This list stays on this "
         "phone: it isn't backed up or synced.\n\nChange it any time in **Settings > Shopping list**, where you can "
         "also turn the Shop tab on to see Home Assistant's list in the app."),
        ('Does it send the shopping list to Restock?',
         "Yes, through Home Assistant: Restock picks up what's added to Home Assistant's shopping list. Finding "
         "recipes from what's in your Restock pantry is planned."),
        ("How do I keep track of what we've cooked?",
         'Tap **We cooked this** on a recipe, or tap **Done** at the end of cooking step by step. Each recipe shows '
         'when it was last made, **Settings > Cooking history** lists everything (tap ✕ to take one out), and **Sort '
         '> Not cooked lately** brings back old favourites. The history is kept with your recipes and in your '
         'backups.'),
        ("How do I print a recipe or the week's plan?",
         'On a recipe, tap **⋮ > Print or share as PDF**. On Plan, tap the PDF button at the top for the week (with '
         'its shopping list). On Books, **⋮ > Print or share as PDF** makes the whole book. Choose **Print** '
         "(Android's printing can also save a PDF) or **Share**."),
        ('How do I add the Today widget?',
         '**Settings > Recipes and meal plan > Add the Today widget**, or press and hold your home screen, tap '
         "**Widgets** and find Plenty Recipes. It shows today's meals from your plan; tap one to open its recipe."),
        ('Can I bring my recipes from another app?',
         'Yes: Mealie, Nextcloud Cookbook, Paprika and Tandoor exports, a PDF, or a Plenty Recipes backup.'),
        ('Can it convert cups and °F?',
         'Yes. Turn on **Settings > Recipes and meal plan > Convert amounts** and every recipe shows in your units '
         'from **Settings > Format** (metric: g, ml, °C, or US: cups, oz, °F) without changing it. In the editor you '
         'can also turn cups into grams for common ingredients and °F into °C for good.'),
        ('What permissions does it need?',
         "What cooking timers need: notifications, alarms (to ring on time), full-screen alerts (Time's up over the "
         'lock screen) and, if you like, Do Not Disturb (to ring through it). The camera only when you take a photo. '
         "**Settings > Permissions** shows each one, what it's for, and lets you allow it. Photos need no "
         "permission: you pick them one at a time with Android's photo picker."),
    ],
    'maps': [
        ('How do I download a map?',
         "Search for a place or open the map where you want it, and Plenty Maps offers the area's map. Downloaded "
         'maps work with no signal at all and can update by themselves on Wi-Fi. With Plenty Connect, an admin can '
         'keep map regions on the server so phones get them from home.'),
        ('Why is there no traffic, satellite view or Street View?',
         "They need paid online services that track where you go, so they aren't here. Maps come from OpenStreetMap, "
         'made into offline maps by CoMaps every week.'),
        ('How do I set Home and Work, or save places?',
         'Tap the big **Home** or **Work** button, or open any place and save it to a list (with a colour). Lists '
         'can be shared with the household through Plenty Connect.'),
        ('Does it work in my car?',
         "Yes, Android Auto shows the map, search, saved places and turn-by-turn navigation on the car's screen "
         '(beta).'),
        ('How do I share a place?',
         'Open the place and share it as a QR code any phone can open. A whole list or a track goes to another '
         'Plenty Maps as a QR code it scans to fetch it over Wi-Fi (encrypted, once), or by Bluetooth or another '
         'app. With Plenty Connect, **Settings › Plenty Connect › Sharing lists** shares a list with the household '
         'or just some people, each able to edit it or only view it.'),
        ('How do I keep my two phones the same?',
         "With Plenty Connect, join on both phones: each shows the other's lists and places, and a change on one "
         'reaches the other. Without a server, open **Settings › Plenty Connect › Other ways to sync › Sync with '
         'your other phone** on both phones and scan the code: your lists, places, tracks, and Home and Work stay '
         "the same on both, straight from phone to phone over your Wi-Fi (encrypted). Downloaded maps aren't sent: "
         'download them on each phone. Lists kept on **This phone only** stay on their phone.'),
        ('Something on the map is wrong',
         'The map is OpenStreetMap, which anyone can fix: edit it at '
         '[openstreetmap.org](https://www.openstreetmap.org/), and the change reaches Plenty Maps when CoMaps next '
         'makes the maps.'),
        ("How do I get directions to a friend's house?",
         'Tap the search bar, then **Contacts** and pick them. Plenty Maps searches their address; pick the right '
         "place and it offers to save it in one of your lists under their name, so it's there next time."),
        ('How do I bring in places from another app, or save them all to a file?',
         'Settings › Your data › **Import saved places** takes a KML, KMZ or GPX file, or a whole folder of them. '
         '**Export all saved places** puts every list and track in one file.'),
        ('Why does my location take a moment?',
         'Plenty Maps shows where your phone last was straight away, then moves the dot once the GPS has a fresh fix '
         "(quickest outdoors). If you'd like it faster indoors and your phone has Google Play services, turn on "
         "Settings › Privacy and security › Map privacy › **Faster location with Google Play services**. It's off by "
         'default because it may send nearby Wi-Fi and mobile towers to Google.'),
    ],
    'mail': [
        ('Why does Gmail (or iCloud, Yahoo, AOL, Fastmail) want an app password?',
         "Plenty Mail doesn't sign up with Google or the others, so it signs in the plain way, with a password made "
         'just for it. Type your address in setup and Plenty Mail shows the steps: turn on two-step sign-in, make an '
         'app password on their website, and paste it in. Your normal password never goes in.'),
        ('Can I add an Outlook or Hotmail address?',
         'Not directly: Microsoft only lets apps it has approved sign in. Forward that mail to another address you '
         'add here (setup shows how), and add your Outlook address as an identity to reply from it.'),
        ('Does it work with my own mail server?',
         'Yes. Most servers are found and set up by themselves; if not, tap Edit configuration and type the IMAP or '
         'POP3 and SMTP details.'),
        ('Can I bring my accounts across from Thunderbird or K-9 Mail?',
         'Yes: in Thunderbird or K-9 Mail, Settings › Export settings, then in Plenty Mail, Settings › Backups › '
         'Import from K-9 Mail or Thunderbird. Plenty Mail installs alongside Thunderbird, so you can try it first.'),
        ('Is it encrypted?',
         'Connections to your mail server are encrypted (TLS) whenever the server allows it. For end-to-end '
         "encrypted mail, install OpenKeychain and turn on OpenPGP in the account's settings."),
    ],
    'warranty': [
        ("What's the quickest way to add a warranty?",
         "Open the shop's page for it in your browser and share it to Plenty Warranty (or copy the link, tap **+** "
         'and **Paste link**). **Find my product** fills in the name, brand, model number, category, price, shop and '
         "a picture, and how long it's covered when the page says. Add the serial number and the receipt, check it "
         'over and save. No link? Type its name and tap **No link? Search the web for it**.'),
        ("Find my product didn't fill everything in",
         "It reads what the shop's page says about the product. Some shops say a lot, some very little, and a few "
         "only let a web browser in (then it says so). Anything it couldn't find stays empty for you to fill in, and "
         "it never writes over something you've typed. How long it's covered comes from the shop's page: check it "
         'against the box or the receipt. Only the page you give it (and its picture) is opened, from your phone.'),
        ('Why does a new warranty start at 1 year?',
         "That's the usual maker's warranty in Australia. Change it for everything new in **Settings › New "
         'warranties › Usual warranty**, or for one warranty on its own page. On a household server, an admin can '
         "set everyone's starting length (Settings › New warranties, or the server's web page); you can still pick "
         'your own.'),
        ('How do I add a receipt or manual?',
         'On a warranty, tap **+ receipt**, **+ photo** or **+ manual**: take a photo or pick a file (a PDF from an '
         "email, say). Or share it from any app to Plenty Warranty and pick which warranty it's for. Every file is "
         'on the **Receipts** tab.'),
        ('When do reminders come?',
         '30 and 7 days before a warranty ends, at 9 in the morning, to start with. Change them in **Settings › '
         "Notifications**, or for one warranty: open it and tap **Reminders**. If you're on a household server, its "
         "admins set everyone's starting point, and you can still pick your own."),
        ('How do I keep track of a claim?',
         'Open the warranty and tap **Add a claim**: when you made it, the case number, what went wrong, and the '
         'emails or documents. Move it along (in progress, approved, resolved) as it goes. Open claims are on the '
         "**Claims** tab, and you get a nudge when one's been open a while."),
        ('How do I bring my warranties across from Warracker?',
         '**Settings › Your data › From a Warracker server**: type its address and sign in, and every warranty comes '
         'across with its files and claims. The password is used once and never kept. A Warracker spreadsheet (or '
         'any other) works too: **A spreadsheet (.csv)**.'),
        ('Where are import and export?',
         'All together in **Settings › Your data**: Choose what to export and import, Move to a new phone, then '
         'bringing warranties in (Warracker, a spreadsheet, a backup) and saving them out (a spreadsheet, a backup, '
         'a PDF list).'),
        ('Does the Australian Consumer Law cover me after the warranty ends?',
         'It can. Under the Australian Consumer Law a product has to last a reasonable time for what it cost, which '
         "can be longer than the maker's warranty. Keep the receipt even after the warranty ends. This isn't legal "
         "advice: the ACCC's website explains it."),
    ],
    'gallery': [
        ('Editing',
         'open a photo or video and tap Edit. Photos have Crop, Adjust, Filters, Draw and Text; videos have Trim, '
         'Turn, Sound, Text and Frame. Hold the compare button in the photo editor to see the original.'),
        ('Live photos',
         "they play once when opened. Tap Live to play one again with sound. An iPhone's live photo (IMG_1234.HEIC "
         'with IMG_1234.MOV beside it) shows as one, and deleting it deletes both (Settings › Videos and live '
         'photos).'),
        ('The recycle bin',
         'deleted things wait 30 days (Albums › Recycle bin), then go for good. Tap one to see it, hold to pick '
         'several, then Put back or Delete for good.'),
        ('A photo is missing',
         'check Settings › Folders and albums (left-out and hidden folders), or More › Look again for new photos.'),
        ('Plenty Connect',
         "it never backs up your photos. To keep copies, copy your phone's DCIM and Pictures folders somewhere safe."),
        ('Something wrong, or an idea?',
         'Settings (the cog at the top) › Send feedback: email support@plentysoftware.org, or [open an '
         'issue](https://github.com/plentysoftware/plenty-gallery/issues/new).'),
    ],
    'weather': [
        ("The weather takes a long time to load, or doesn't load",
         'Weather asks every service at the same time and shows each part as it arrives, so the first weather '
         "usually shows within a few seconds. If it doesn't, open **Settings › Connection check**: it asks each "
         "service (BOM's forecasts, Open-Meteo, BOM's radar pictures) and shows how long each took and what went "
         "wrong, in plain words. Tap **Copy results** and send them with **Send feedback** if you'd like us to look."),
        ("Where does the radar come from? Why does it look like BOM's old radar?",
         "It's BOM's own radar pictures, the ones BOM publishes for everyone: each radar's 64, 128, 256 and 512 km "
         "views, a new picture every 5 to 10 minutes, on BOM's own background, towns and range rings. BOM's new "
         "website draws its radar with a mapping company's service that needs BOM's private key, so apps like this "
         "can't use it. Tap **Change** on the Radar tab to pick another nearby radar."),
        ('Which map links can I paste or share?',
         'Coordinates (like `-35.28, 149.13` or `35.28 S 149.13 E`), `geo:` links, and links from Google Maps, Apple '
         'Maps, OpenStreetMap, Waze, HERE WeGo, Bing Maps, OsmAnd, Organic Maps, CoMaps and Plenty Maps. These are '
         'read on your phone. Short links (like `maps.app.goo.gl` or `maps.apple` links) hide the spot, so Weather '
         'asks before opening the link once to see where it points.'),
        ('What does Weather keep on Plenty Connect?',
         "Your places (in order) and your settings: Weather's own (sources, wind and pressure units, tiles, "
         'notifications, radar range) and the family look (Make it yours, Accessibility, Language and region, '
         "Format). Never the weather, your location, your Open-Meteo key or your own server's address. Only you can "
         "see them in the apps (the household's admins can see them on the server until end-to-end encryption arrives). It needs a Plenty Connect server that keeps Weather's places (0.20.0 or newer): if yours is "
         'older, Settings › Plenty Connect says it needs an update, and everything stays on your phone until '
         'then.\n\nA sync folder (**Settings › Plenty Connect › Other ways to sync**) keeps the same places and '
         'settings in step between your phones, with or without a server. (Pairing two phones over your Wi-Fi is '
         'coming back in a later version.)'),
        ('How do I set up a widget?',
         '**Settings › Make it yours › Widgets › Add a widget**, or touch and hold your home screen, tap **Widgets** '
         "and find Weather. Pick its place, look and background as it's added; change them later in **Settings › "
         'Make it yours › Widgets**. Widgets update themselves every hour by default.'),
        ('Where do I change °C or °F, millimetres or inches?',
         'In **Settings › Format**, the same in every Plenty app: **Temperature** for °C or °F, and **Units** for '
         'millimetres and kilometres or inches and miles. Each starts from your region (Settings › Language and '
         'region). Wind (km/h, m/s, knots, mph or Beaufort) and pressure (hPa, inHg or mmHg) are in **Settings › '
         'Weather units**.'),
        ('Can other apps see my weather?',
         "Only other Plenty apps on your phone, and only today's forecast for your first place (where it is by name, "
         'the temperature, high, low, chance of rain, a few words and any BOM warning). Plenty Clock uses it to read '
         'the forecast when you stop a morning alarm. Android only lets apps signed with the Plenty Apps key read '
         'it, nothing is fetched for them, and nothing leaves your phone. Turn it off in **Settings › Privacy and '
         "security › Share today's forecast**."),
        ('How do I give a place to someone?',
         "In **Places**, tap **⋮** next to the place, then **Share with someone**. Their phone's camera reads the QR "
         'code and opens the spot in a map app or in Plenty Weather; **Send another way** sends it by Bluetooth, a '
         "message or another app. The weather itself isn't sent: their phone asks for it."),
    ],
    'price-tracker': [
        ('A price can\'t be read',
         'Some shops turn apps away, or only show a price after you pick a size. Open the thing, tap the shop and '
         'choose **Read the price with me**: tick the shop\'s "I\'m not a robot" box if it has one, then **Use the '
         'price on this page**. Or choose **Type the price**.'),
        ('The wrong price',
         'Tap the shop and check the link opens the exact product. A price marked "Read from the page\'s words" is a '
         'best guess.'),
        ('Checks come late',
         'Android holds background work back to save battery. In Android\'s settings for Price Tracker, set battery '
         'use to Unrestricted. A missed check happens when you open the app.'),
        ('I had Price Tracker from its own F-Droid repo',
         'From 0.21.0 it\'s in the Plenty Apps repo. Add the Plenty Apps repo to F-Droid and it updates from there, '
         'keeping everything: it\'s the same app with the same key. You can then remove the old Price Tracker repo '
         '(pricetracker.plentysoftware.org) from F-Droid.'),
    ],
    'plants': [
        ('How good is the identifier?',
         'The built-in one (Iris) knows about 1,500 common plants and works with no internet: good for house plants '
         'and common garden plants. For anything unusual, add a free [Pl@ntNet](https://my.plantnet.org/) key in '
         '**Settings › Sources and AI › Identify** (adding the key switches Pl@ntNet on): it knows over 50,000 '
         'plants and gives you 500 identifications a day. If your household has a Plenty Connect server with '
         'Pl@ntNet set up, switch on **Your Plenty Connect server** there instead: no key of your own needed. '
         'Answers from every source you have on are combined. Clear daylight photos of a single leaf and a flower '
         'work best.'),
        ('How does Diagnose work?',
         "The plant checker works through what you've noticed, how often you water, its light, whether the pot "
         "drains, recent changes and the home's weather, and weighs up each likely cause. It works offline. With a "
         'Pl@ntNet key it also looks at your close-ups for diseases. Fixes are natural first; products are only '
         "suggested if those don't work. It's a guide, not a certainty."),
        ('Why did it skip watering my outdoor plants?',
         'When rain has fallen (yesterday) or is due today, outdoor plants skip a watering. You can set how much '
         'rain counts, or turn it off, in **Settings › Plants and care**. Tap **Water anyway** if they still need it.'),
        ('Why is there no weather, Wikipedia or Pl@ntNet?',
         "Every online source starts switched off, so nothing leaves your phone until you say so. Setting a home's "
         'town asks to turn on the weather (Open-Meteo). Switch on the rest, area by area, in **Settings › Sources '
         'and AI**. Phones that had Plenty Plants before 0.20.0 keep the sources they had on.'),
        ('How do I keep my plants in step on two phones?',
         'With Plenty Connect, join on both phones: they keep in step through your server. Without one: **Settings › '
         'Plenty Connect › Other ways to sync › Sync with your other phone** on both phones, scan the code once, and '
         'your homes, spots, plants, journals and photos sync over your Wi-Fi, encrypted. A phone that keeps plants '
         'on a Plenty Connect server uses the server for them instead.'),
        ('Do I need to use AI?',
         'No. AI is off to start with and everything works without it. If you turn it on, Diagnose adds a short '
         'write-up in plain words, using your own key or a model on your own computer or server.'),
        ('Can my partner and I both water the same plants?',
         'Yes: join Plenty Connect (0.20.0 or newer). Homes and plants are shared with the household, and when '
         "either of you waters a plant it's ticked off on both phones, with who did it in the journal."),
        ('Does it work with Home Assistant soil sensors?',
         'Yes, through your Plenty Connect server (it already talks to Home Assistant for Plenty To Do). Pick a '
         "sensor for a plant and it's watered when the soil gets dry instead of on a schedule. An admin has to give "
         'you Home Assistant on the server.'),
    ],
}

# ---- Plenty Connect: the short version (the long one is docs/guide.md in plenty-connect) ------------------------------
CONNECT_FAQ = [
    ('What do I need to run it?',
     'Any computer or NAS that runs Docker and stays on, such as an old laptop, a Proxmox mini PC, TrueNAS or Unraid; '
     'dedicated installs are coming. It\'s light: a little memory, and disk space for your things and backups.'),
    ('How do I set it up the first time?',
     'Start the container, open `http://<server>:8787`, and enter the **setup code** from the container\'s log. Then '
     'name your household and set your own passphrase: you\'re the first admin.'),
    ('How do I add people and phones?',
     'On the web page (or in the Plenty Connect app as an admin): **People › Add a person**, then **Add a device** for '
     'them. The new phone scans the QR code in the Plenty Connect app (or any Plenty app) within 15 minutes.\n\n'
     'Or send an **invite link** (**People › Invite links** in the Plenty Connect app): it works once, ends after 48 '
     'hours, and gives the role you choose. **Add a person** there prepares a whole phone with one QR code: their name, '
     'role, Simple mode, what of yours to share and the apps to offer.'),
    ('Can a visitor have access for a while?',
     'Add them as a **guest** (**People › Guests › New guest** in the Plenty Connect app) with the day their time ends. '
     'Tick just what they see, each **View only** or **Can change**: your calendars, lists and cards. Guests never see '
     'what\'s shared with the whole household, see only a few people, and lose all access when their time is up. A '
     'thing\'s page lists its guests, and one tap takes it back.'),
    ('How do I make someone an admin?',
     'Open them under **People** and turn on **Admin**. Admins can open the web page and change everything; someone '
     'always has to be an admin. Give them a passphrase there too, or they can sign in by scanning the web page\'s code '
     'with the Plenty Connect app.'),
    ('Someone forgot their passphrase, or nobody can sign in',
     'Any admin can set a new one: **People ›** the person **› Passphrase** (it signs them out of every browser). An admin '
     'who forgot their own can set a new one in the Plenty Connect app (**Run the server › Your passphrase**): the phone '
     'proves it\'s them. **Nobody can sign in?** On the server, run `docker exec plenty-connect touch /data/reset-passphrase`. '
     'Within a minute the log shows a one-time **RECOVERY CODE**: on the sign-in page, tap **Forgot your passphrase?** and '
     'use it to set a new passphrase (and turn two-step sign-in off, if you\'ve lost your phone).'),
    ('What is two-step sign-in?',
     'A yes on your phone when you sign in to the web page, like GitHub: the page shows a number, and you tap the same '
     'one in the Plenty Connect app. Turn it on under **Settings › Sign-in and security**. It\'s off until you do, and '
     'then asks away from home (https) but not at home (http) unless you tick that too. Only the web page uses it: '
     'phones keep syncing as they are.'),
    ('I lost a phone',
     'On the web page, **People ›** the person **›** that phone **› Remove from the server**. Every Plenty app on it stops '
     'syncing straight away. What it already synced stays on the server, ready for the new phone.'),
    ('How do I back it up, and put a backup back?',
     'It backs itself up every night, kept as long as you choose (**Backups**). Tap a backup to put the server back to '
     'that night (changes since are set aside, not deleted). **Also keep `data/keys.json` safe**, somewhere off the '
     'server: without it, the data and backups can\'t be read.\n\n'
     'Every Sunday the newest backup is opened in a closed-off copy and checked, so **Backups** can say "Last test '
     'restore: OK" (**Test now** runs it straight away). Each night\'s copy can also go to a USB drive on the server '
     '(**Off-site copy**; none until you choose). And everyday things (contacts, events, lists) keep each version for 30 '
     'days, so one thing can be put back without turning the whole server back.'),
    ('How do I update it?',
     'With the updater container added (see the README), tap **Update** on the web page\'s Settings or in the Plenty '
     'Connect app. Without it: pull the newest image and restart (Dockge: **Update**).'),
    ('How do phones reach it away from home?',
     'Give it an **away address** (Settings): a Cloudflare Tunnel, your own reverse proxy with a certificate, or '
     'Tailscale. Phones try home first, then away. Behind Cloudflare, set `PLENTY_TRUST_PROXY: "cloudflare"`; behind '
     'your own proxy, `"1"`. A proxy on another machine at home also needs its address in `PLENTY_TRUSTED_PROXIES`.\n\n'
     'In the Plenty Connect app, **Server settings › Away from home** explains each way, ticks off the steps it can '
     'see, and **Test from outside** (with Wi-Fi off) says how the phone reached the server.'),
    ('Someone has two accounts, or moved to a new one',
     'Open the person in the Plenty Connect app and choose **Move or merge**: their things, files and phones go into '
     'the other person\'s, and you choose what happens when both have the same thing. **Replace everything** needs '
     'REPLACE typed. A snapshot is kept for 30 days, and **Undo** works for an hour.'),
    ('The server is filling up',
     'Each person\'s page shows what takes their room (old phone backups, Recently deleted, everything else), with '
     '**Tidy** or **Empty** for each, asked first. Someone with 4 or more devices gets **Disconnect old ones**, with '
     'Undo; their phones\' backups stay unless you tick **Delete their data too**.'),
    ('Can I get a summary now and then?',
     'Turn on **the admin\'s letter** in **Server settings**: every week, month or 3 months, admins get a summary in '
     'the app of who joined, the backups, updates, room and sign-ins. It\'s off until you turn it on.'),
    ('Can I use my calendars and contacts in Thunderbird or on an iPhone?',
     'Yes, with CalDAV and CardDAV. An admin turns on **Calendars and contacts in other apps** in **Server settings**. '
     'Then each person, in **Settings › Plenty Connect › Calendars and contacts in other apps**, makes an **app '
     'password** for each app (Thunderbird, GNOME, KDE, an iPhone or DAVx⁵) and types the server address, user name and '
     'password shown. The app sees and changes exactly what your phones do. Remove an app password and that app stops '
     'at once. Away from home it only works over https.'),
    ('How do I move from Google or Microsoft?',
     'About 20 minutes, and your old account keeps working until you\'re ready. The same steps are in the Plenty Connect '
     'app (**Settings › Plenty Connect › Switching from Google or Microsoft**), ticked once your things come in.\n\n'
     '**Contacts:** at contacts.google.com (or People in Outlook), **Export › vCard**. In Plenty Talk, **Settings › Your '
     'data › Bring in from other apps** and pick the file: Talk only adds people who aren\'t there already.\n\n'
     '**Calendar:** calendar.google.com **› Settings › Import and export › Export** (Outlook: **Save calendar**), unzip '
     'it (one .ics file for each calendar) and bring each into Plenty Calendar the same way.\n\n'
     '**Texts and calls:** make Plenty Talk your phone\'s texting and phone app, and the texts and calls on your phone are '
     'there straight away. Talk keeps them with Plenty Connect from then on, so a new phone gets them back.\n\n'
     '**Photos:** download them (takeout.google.com › Google Photos, or OneDrive › Download) and copy them into your '
     'phone\'s Pictures folder. They stay on your phone; only photos you send to family pass through Plenty Connect.\n\n'
     '**Notes and to-dos:** export them (takeout.google.com › Keep, or OneNote\'s and To Do\'s own export) and bring them '
     'into Plenty Notes and Plenty To Do with **Settings › Your data › Bring in from other apps**.'),
    ('How do I connect Home Assistant?',
     'In Home Assistant, make a long-lived access token (your profile › Security). On the web page or Connect app, '
     '**Home Assistant › Connect Home Assistant**, with its address and the token. Then choose who gets its to-do lists '
     'and calendars.'),
    ('Can Plenty apps use my lights and scenes?',
     'Only what an admin ticks. On the **Home Assistant** tab, tick the scenes, lights and scripts people may use '
     '(switches only if you tick them too), and give Home Assistant to the people who should have it. Plenty Clock '
     'can then start a scene when an alarm rings. Tip: set up a few scenes in Home Assistant, like "Wake up" and '
     '"Bedtime", and tick those.'),
]

# apps whose own help is a short list of tips (**Topic**: answer) rather than questions
FAQ_AS_LIST = {'gallery', 'price-tracker'}
