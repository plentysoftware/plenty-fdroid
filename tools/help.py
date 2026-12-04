"""Help: the questions people ask, answered once and shown everywhere (every app's README, its page on
apps.plentysoftware.org, and the Help page). Plain words, real menu names, nothing promised that the apps don't do.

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
         'at home so your phones and your household stay in step and backed up. Nobody needs an account anywhere.'),
        ('Which Android do I need?',
         'Android 8 or newer, on any phone or tablet. No Google Play services needed, so they run on GrapheneOS, '
         'CalyxOS, /e/OS and LineageOS too.'),
        ('How do I get updates?',
         'If you installed from the [Plenty F-Droid repo](https://apps.plentysoftware.org/), F-Droid (or Droid-ify, '
         'Neo Store) updates them for you. With Obtainium, use the **Add to Obtainium** button on each app\'s page. From '
         'GitHub, download the newest APK from the app\'s releases and open it: it installs over the old one and keeps '
         'everything.'),
        ('Why is it called "testing"?',
         'Versions starting with 0 (like 0.9.0) are testing releases: they work, and people use them every day, but '
         'expect the odd rough edge and keep a backup of anything important. Version 1.0 means the app is finished '
         'and checked on real phones.'),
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
         'On your phone. It only leaves when you send it: to your own Plenty Connect server, an account you added '
         '(like Nextcloud or Jellyfin), or a person you share with. There is no analytics, crash reporting or '
         'advertising ID in any Plenty app.'),
        ('How do I back up?',
         'Open **Settings › Backups and moving**. **Export everything** saves one file with all your data, settings and '
         'look, locked with a password if you like: keep it somewhere safe, like a USB stick or a cloud folder. Some '
         'apps (Notes, To Do and others) also make automatic backups to a folder you pick. With Plenty Connect, your '
         'things are on your server too, and the server backs itself up every night.'),
        ('How do I move to a new phone?',
         '**With Plenty Connect:** install the apps on the new phone and join (scan the QR code in the Plenty Connect '
         'app and tap **Join all my apps**, or answer **Use Plenty Connect?** when an app starts for the first time). '
         'Everything of yours comes straight down.\n\n'
         '**Without a server:** on the old phone, open **Settings › Backups and moving › Move your data › Send to a '
         'phone nearby**. On the new phone, open the same app, then **Move your data › Scan another phone\'s code**. '
         'Both phones need the same Wi-Fi (or one phone\'s hotspot). It\'s encrypted and goes straight from phone to '
         'phone. Or save a file on the old phone and bring it in on the new one.'),
        ('Does bringing something in replace what I have?',
         'No. Bringing things in always adds: anything with the same name is kept twice rather than written over, and '
         'nothing you have is removed. With **Export everything**, you tick exactly what comes back.'),
        ('I deleted something by mistake',
         'Look in the app\'s **Recycle bin** (in Settings, or the app\'s menu): deleted things wait there for 30 days. '
         'With Plenty Connect, an admin can also put back anything deleted in the last 30 days from **Recently deleted** '
         'on the server\'s web page or in the Plenty Connect app, and it comes back on every phone it was on.'),
        ('What does the backup password do? I forgot it.',
         'It locks every automatic backup, so a copied backup is no use to anyone else. It\'s kept sealed by your '
         'phone\'s secure hardware. If you forget it, backups made with it can\'t be opened: nobody (us included) can '
         'get it back. Set a new one and make a fresh backup straight away.'),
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
         'off the server altogether.) You stay the owner: only you can change who it\'s shared with, or delete it. Taking a share away takes '
         'it off their phones. Without a server, you can still send one thing to a phone nearby with a QR code.'),
        ('Something shared with me says "View only"',
         'Whoever shared it chose view only. Ask them to change you to **Can edit**.'),
        ('How do I stop syncing, or leave the server?',
         'In the app\'s **Settings › Plenty Connect**: **Disconnect this app** stops only that app (your data stays on '
         'the server). **Leave the server** takes you off on every phone: choose to keep your data on the server, or '
         'have it deleted in 30 days. What\'s on your phones stays on your phones either way.'),
        ('Is it safe? Who can see my things on the server?',
         'Only you, and the people you share with. The link between phone and server is encrypted (even at home), the '
         'data is encrypted on the server\'s disk, and each app signs every request with its own key. Admins run the '
         'server, but each person has their own space.'),
        ('Where do I find the full guide?',
         f'The [Plenty Connect guide]({CONNECT_GUIDE}) covers setting the server up, people and admins, passphrases, '
         'phones, sharing, backups, updates, Home Assistant and getting to it away from home.'),
    ]),
    ('Settings and privacy', [
        ('How do I lock the app?',
         'Open **Settings › Privacy and security › App lock** and choose fingerprint or face, a PIN or a pattern, and how '
         'long it stays unlocked after you leave it. The PIN and pattern are kept on the phone as a salted hash. Turn on '
         '**Hide from screenshots** there too: it also blanks the app\'s preview in your recent apps.'),
        ('Every app\'s settings are in the same order',
         'On purpose: **Search settings**, then the app\'s own settings, **Make it yours** (colours, dark mode, text '
         'size), **Notifications**, **Plenty Connect**, **Backups and moving**, **Privacy and security**, and **Help and '
         'About**.'),
        ('Can I copy my look and settings to another app or phone?',
         'Yes: **Settings › Backups and moving › Save my settings to a file**, then bring the file in on the other phone. '
         'It holds settings only (colours, layout, accessibility), never your data or anything secret. **Reset settings** '
         'puts every setting back without touching your data or app lock.'),
        ('Reminders or notifications come late, or not at all',
         'Some phones close apps in the background to save battery. In the app\'s settings, allow **Alarms and '
         'reminders** if it asks, turn notifications on, and set the app\'s battery use to **Unrestricted** (**Settings › '
         'Apps ›** the app **› Battery**). [dontkillmyapp.com](https://dontkillmyapp.com/) has steps for each phone '
         'brand.'),
    ]),
    ('Problems and ideas', [
        ('The app closed unexpectedly',
         'Sorry about that. The next time you open it, it says so and offers **Copy details**. Those details stay on '
         'your phone: nothing is sent anywhere. Paste them into a GitHub issue (or **Settings › Help and About › Send '
         'feedback**) and we\'ll fix it.'),
        ('How do I report a problem or suggest something?',
         'Open an issue on the app\'s GitHub page (**Issues › New issue**): say what you did, what you expected and '
         'what happened, with your app and Android versions. Or email [support@plentysoftware.org]'
         '(mailto:support@plentysoftware.org). Security problems: please follow the app\'s **SECURITY.md** instead of a '
         'public issue.'),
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
     'the app). Some brands also need battery use set to **Unrestricted**. There\'s an **Always display incoming calls '
     'on full screen** option in the app\'s settings.'),
    ('Some contacts are missing',
     'Check which accounts are shown (Contacts settings, accounts to show) and whether **Show only contacts with phone '
     'numbers** is on. Contacts in accounts the app can\'t see (some work profiles) won\'t appear.'),
    ('Group texts arrive as separate messages',
     'Turn on **Send group messages as MMS** in the texting settings: replies then stay in one conversation (your '
     'carrier may charge for MMS).'),
    ('Picture messages won\'t send or arrive',
     'Picture messages (MMS) need mobile data, even on Wi-Fi. Check mobile data is on and, if your carrier needs it, '
     'the APN settings. If the other person doesn\'t get them, set a smaller picture size limit in the texting '
     'settings: carriers limit MMS size.'),
    ('Can I schedule a text, or block someone?',
     'Hold the **Send** button to pick a date and time. Block a number from a conversation or the call history, and manage blocked numbers (and, for texts, blocked '
     'words) in the app\'s settings. Keep the phone on and the app free to run in the background for '
     'scheduled texts.'),
    ('What are family contacts?',
     'With Plenty Connect, the household\'s shared contacts (the plumber, the school, grandparents) show in a '
     '**Family** group on everyone\'s phone, kept in step both ways.'),
    ('Do my texts and calls go to my server?',
     'Only if you join Plenty Connect. Then your contacts, call history and texts are kept on your own server (only '
     'you can see your calls and texts), so a new phone has them all. Nothing goes anywhere else.'),
]

FAQ = {
    'talk': TALK_FAMILY,
    # 0 which app, 1 default app, 2 emergency calls, 3 screen on for calls, 4 missing contacts, 5 group texts,
    # 6 picture messages, 7 schedule or block, 8 family contacts, 9 what goes to the server
    'phone': [TALK_FAMILY[i] for i in (0, 1, 2, 3, 4, 8, 9)],
    'messages': [TALK_FAMILY[i] for i in (0, 1, 4, 5, 6, 7, 8, 9)],
    'contacts': [TALK_FAMILY[0], TALK_FAMILY[4], TALK_FAMILY[8],
                 ('What are private contacts?',
                  'Contacts kept only inside the Plenty apps, never in a phone account, so other apps can\'t read them. '
                  'Plenty Talk, Phone and Messages on the same phone see them too.'),
                 ('How do I move contacts in or out?',
                  'Import or export a standard **.vcf** file from the menu, or use **Settings › Backups and moving**. '
                  'With Plenty Connect, an admin can also download everyone\'s contacts as .vcf from the server.')],
    'calendar': [
        ('Can I see my Google, Nextcloud or other calendars?',
         'Yes. Plenty Calendar shows every calendar on the phone. To sync one with an online account, add the account '
         'with an app like **DAVx⁵** (Nextcloud, Fastmail, iCloud and any CalDAV server) or the Google account, then '
         'switch those calendars on in Plenty Calendar\'s **Calendars** panel.'),
        ('How do I subscribe to school terms, sport or public holidays?',
         'In the **Calendars** panel, add a **calendar link** and paste the web address (it usually ends in .ics). It\'s '
         'read-only and updates by itself. With Plenty Connect, an admin can add a link on the server so the whole '
         'household gets it.'),
        ('How do I share a calendar with my household?',
         'Join Plenty Connect, then open the calendar\'s **Share**: everyone or picked people, each **Can edit** or '
         '**View only**. Each person sees it in their own colour. **Link for any calendar app** gives a view-only link '
         'for people using another calendar app (it works away from home once your server has an away address).'),
        ('How do I bring in or save an .ics file?',
         'Use **Import** in the Calendars panel (you can pick many files at once), or open an .ics file from your files '
         'or email. Export saves standard .ics files, password-protected if you like.'),
        ('Reminders show but make no sound, or come late',
         'Check the reminder sound in Calendar\'s settings, that notifications are on, and that battery use is '
         '**Unrestricted**. See "Reminders or notifications come late" above.'),
        ('Do time zones work?',
         'Yes. Events are made in your current time zone, and you can set an event\'s own time zone when you edit it, so '
         'a flight shows at the right local time.'),
        ('Can I see Home Assistant\'s calendars?',
         'Yes, through Plenty Connect: an admin connects Home Assistant on the server and turns on **Show Home Assistant '
         'calendars**. They appear for everyone it\'s allowed for, two-way where Home Assistant can change them.'),
        ('I reinstalled and my calendars are missing',
         'From Plenty Calendar 0.10.0 and Plenty Connect 0.11.0, your own calendars come back when you join again. '
         'Update both, then rejoin (Settings › Plenty Connect). If something is still missing, an admin can check '
         '**Recently deleted** and the nightly backups on the server.'),
    ],
    'notes': [
        ('Where are my notes kept? Can I open them on my computer?',
         'Every note is a plain Markdown (.md) file in a folder you choose (in **Settings**, under **Notes**), or '
         'inside the app if you haven\'t picked one. Any app or computer can open them, and they\'ll still open in '
         'twenty years.'),
        ('Can I sync notes with Nextcloud, Syncthing or my computer?',
         'Yes: pick a folder that Nextcloud, Syncthing, Dropbox or OneDrive keeps in step, and Plenty Notes uses it '
         'directly. Or join Plenty Connect to keep notes in step between your phones and share them with the household.'),
        ('I changed the notes folder and my notes are gone',
         'They\'re not gone: notes made before stay in the old folder. Switch back to it, or move the .md files into '
         'the new folder with a file manager.'),
        ('What formatting can I use?',
         'Markdown: `# Heading`, `**bold**`, `_italic_`, `- lists`, `- [ ] checkboxes`, `> quotes` and links. The '
         'formatting row above the keyboard adds them for you, and the formatted view shows the note as it reads.'),
        ('How do I share a note or a folder?',
         'With Plenty Connect: open the note or folder and tap **Share**, then pick everyone or some people, each able '
         'to change it or only read it. Shared notes from others appear in their own folders.'),
        ('Can I get back an older version of a note?',
         'With Plenty Connect, old versions of every note are kept on the server for 30 days: open the note\'s '
         '**History**. Deleted notes wait in the recycle bin for 30 days.'),
        ('Are my notes backed up?',
         'Turn on daily backups (**Settings › Backups and moving**): every note in one .zip in a folder you pick (the '
         'newest 10 kept), and with Plenty Connect on your server too (the last 10 from each phone).'),
        ('Can I lock a single note?',
         'Not yet: lock the whole app instead (**Settings › Privacy and security › App lock**). Locking single notes is on '
         'the ideas list.'),
    ],
    'to-do': [
        ('Reminders come a few minutes late',
         'Android may hold reminders back to save battery. In To Do\'s settings, allow **Alarms and reminders** so they '
         'arrive on the minute, and set battery use to **Unrestricted** if they still don\'t.'),
        ('Where is the Shopping tab?',
         'It shows by itself once you have a shopping list (or Home Assistant\'s shopping list). To have it straight '
         'away, turn it on in To Do\'s settings. Ticked items slide to the bottom.'),
        ('How do I change between Sticky notes and Planner?',
         'In To Do\'s settings, pick the look: sticky notes on charcoal and yellow, or calm Planner cards with a progress '
         'bar. Picking one sets its colours (change them any time in **Make it yours**). Your lists don\'t change.'),
        ('How do I share a list?',
         'With Plenty Connect: open the list and tap **Share**, then everyone or some people, each able to tick and '
         'change it or only see it. When someone else changes a shared list, To Do can tell you (in its notification '
         'settings).'),
        ('Can it work with Home Assistant?',
         'Yes, through Plenty Connect: an admin connects Home Assistant on the server (web page or Connect app, **Home '
         'Assistant**). Its to-do lists, including the shopping list, then stay in step both ways. Turn on **Add new '
         'lists by themselves** for new Home Assistant lists to appear on their own.'),
        ('How do I arrange, pin or archive lists?',
         'Hold a list to select it, then pin it to the top or archive it. Choose **Custom** order and drag lists where '
         'you want them. Archived lists are under **Archived**, and come back with your other lists on a new phone.'),
        ('Are my lists backed up?',
         'Turn on daily backups (**Settings › Backups and moving**): every list in one file in a folder you pick (the '
         'newest 10 kept), and on your Plenty Connect server too. Restoring adds back what\'s missing and never removes '
         'anything.'),
    ],
    'clock': [
        ('Will my alarm ring if the phone restarted, or is on silent?',
         'Yes. Plenty Clock uses Android\'s own alarm clock, so alarms ring on silent, in Do Not Disturb and in battery '
         'saver, and even after an overnight restart before you\'ve unlocked the phone.'),
        ('My alarm was late or didn\'t show on the lock screen',
         'In **Settings**, under making sure alarms ring, allow **exact alarms** (rings at exactly the right time), '
         '**full-screen** alarms (Snooze and Stop over the lock screen) and unrestricted battery use. Some phone brands '
         'need the battery step: see [dontkillmyapp.com](https://dontkillmyapp.com/).'),
        ('Can I wake up to my music?',
         'Yes, with Plenty Music installed: pick a playlist as the alarm\'s sound.'),
        ('What does "Next calendar event" do?',
         'It\'s off until you turn it on. Then Clock shows your next event from the phone\'s calendars (Plenty '
         'Calendar\'s included) above your alarms. It only reads the next two weeks, on the phone, and keeps and sends '
         'nothing.'),
        ('Do timers keep going when I close the app?',
         'Yes, timers and the stopwatch keep running. Saved timers (like eggs or the washing machine) are kept with '
         'Plenty Connect; running ones stay on the phone.'),
        ('Will my alarms be on my new phone?',
         'With Plenty Connect, your alarms, saved timers and world clocks come back on a new phone straight away. '
         'Without it, use **Move your data** (see above).'),
    ],
    'calculator': [
        ('Why doesn\'t it sync or back up to my server?',
         'Plenty Calculator has no internet permission at all, so it can\'t: your sums never leave the phone. Use **Move '
         'your data** to take your history to another phone.'),
        ('How do percentages work?',
         'The way you\'d expect: 200 + 10% is 220 (10% of 200 added on).'),
        ('Where are the scientific keys?',
         'Tap **Scientific**, or turn the phone on its side to see every key at once. To always show them in portrait, '
         'turn on the option in settings. Degrees or radians: the **Deg** key, or settings.'),
        ('How do I copy an answer or paste a number?',
         'Hold the sum to copy the answer, or paste a number or a whole sum from anywhere.'),
        ('How much history does it keep?',
         'The last 200 sums, on the phone only. Tap one to use it again. You can turn history off in settings.'),
        ('Can I change decimal places or number grouping?',
         'Yes: **Auto** shows as many decimal places as the answer needs (up to 10), or pick a fixed number. Grouping '
         'shows 1,284,000 rather than 1284000.'),
    ],
    'voice-recorder': [
        ('Does it keep recording with the screen off?',
         'Yes. It also pauses for a phone call and carries on after, and if the phone fills up or the app is closed, '
         'what it has so far is saved.'),
        ('What format are recordings, and how big?',
         'Ordinary .m4a files any player opens. **High** is about 1 MB a minute (best for music and meetings), '
         '**Standard** about 0.5 MB a minute (fine for voice notes).'),
        ('Where are my recordings? Can I copy them to my computer?',
         'Inside the app. **Settings › Backups and moving** saves every recording as an ordinary sound file to a folder '
         'you pick (the phone, an SD card, a USB stick or a cloud app), with a list of their names, notes and stars. '
         'You can add recordings from a folder too.'),
        ('How do I send a recording to someone?',
         'Share it to any app, or send it by QR code to a phone nearby on the same Wi-Fi (encrypted, straight from your '
         'phone).'),
        ('Are recordings saved to my server?',
         'With Plenty Connect, every recording is saved to your household server, kept to yourself or shared with the '
         'household or some people. Recordings from your other phones take no room on this one until you play them.'),
    ],
    'wallet': [
        ('How do I add a card?',
         'Tap **Add**, then scan the barcode, use a photo or screenshot, type the number, or open a .pkpass or PDF '
         'ticket. Moving from another app? Import Catima, FossWallet or PassAndroid backups, or a spreadsheet.'),
        ('The shop\'s scanner won\'t read my card',
         'Turn the screen brightness up (Wallet does it by itself while a barcode shows, if that setting is on), hold '
         'the phone still and flat, and try the card\'s number if the scanner still won\'t read it. Check the barcode '
         'type matches the card (edit the card to change it).'),
        ('Are my ID cards safe?',
         'ID cards (a licence or Medicare card) stay locked until you unlock with your fingerprint, face or PIN, are kept '
         'out of screenshots, and are never shared with anyone. **Keep ID cards on this phone only** in settings makes '
         'sure they\'re never sent to your server either (copies already there are taken off).'),
        ('Can I share a card with my family?',
         'With Plenty Connect, open the card and choose **Who sees it**: the household or some people (a shared '
         'supermarket card, say). ID cards can\'t be shared.'),
        ('Do boarding passes and tickets update?',
         'Yes, passes (.pkpass) from airlines and venues update their gate, seat and time when the issuer changes them, '
         'and Wallet reminds you a few hours before.'),
        ('How do I move my cards out?',
         'Export to Catima, .pkpass or .csv, or **Export everything** for one file with photos and passes.'),
    ],
    'files': [
        ('How do I add my Nextcloud, NAS or other cloud?',
         'Add it as a cloud: Nextcloud, OpenCloud, ownCloud, Seafile, WebDAV, SMB (Windows shares and most NAS), SFTP, '
         'FTP or S3. Sign-ins are encrypted on the phone. Folders from other apps (like the Nextcloud app) open too.'),
        ('What does Plenty Connect keep for Files?',
         'Only Files\' settings and your saved clouds, so a new phone has them. Never your files, and never your '
         'passwords.'),
        ('How do I scan a document?',
         'Use the scanner: it finds the page, straightens it and cleans it up. Add more pages, then save a PDF or '
         'pictures anywhere.'),
        ('Can I fill in and sign a PDF?',
         'Yes: open the PDF to highlight, draw, add text, fill in forms and sign. You can also merge, split, reorder, '
         'rotate or shrink PDFs.'),
        ('What is the safe folder?',
         'A folder only Plenty Files can open, behind your screen lock: other apps can\'t see what\'s in it.'),
        ('Is the clean-up safe?',
         'Nothing is deleted without you seeing it first, and anything cleaned up waits in the recycle bin for 30 days.'),
        ('How do I send files to a computer or another phone?',
         'Send to phones nearby over Wi-Fi (it works with LocalSend on computers too), by QR code, or with any app.'),
    ],
    'music': [
        ('Which servers does it work with?',
         'Jellyfin, Emby, Navidrome and any Subsonic server, SMB and WebDAV folders (like a NAS), and the music on your '
         'phone, all merged into one library with no doubles. Add each one as a source in the app.'),
        ('Do my likes and playlists stay on my server?',
         'Yes. Likes are your server\'s favourites, playlists are its playlists and plays are reported to it, so the '
         'Jellyfin app (or your other players) see the same.'),
        ('How does Listen name a song? Does it record me?',
         'It sends a short fingerprint of the sound (never the recording itself) to Shazam to name the song, then plays '
         'it from your library if you have it, or opens it in another app.'),
        ('How do music requests work?',
         'Ask for a song, album or artist, and your Plenty Connect server sends it to Lidarr (with an admin\'s approval if '
         'the household wants that). An admin sets Lidarr up on the server\'s **Music** page.'),
        ('Can I play to speakers?',
         'Yes, to Music Assistant (set up on the server) and DLNA speakers. **Jam** lets friends on the same Wi-Fi add '
         'songs to the queue from their phone\'s browser.'),
        ('Can I listen offline?',
         'Smart downloads keep your favourites and most-played songs on the phone, within a limit you set.'),
        ('Can I bring my Spotify playlists?',
         'Yes: import playlists from Spotify, Apple Music, M3U, XSPF, JSPF or CSV, with a check screen for near matches, '
         'and export any playlist the same ways.'),
    ],
    'recipes': [
        ('How do I save a recipe from a website?',
         'Share the page from your browser to Plenty Recipes (or paste the link): it\'s saved with its photo, '
         'ingredients and steps. Only links you give it are fetched from the web.'),
        ('How do I scan a cookbook?',
         'Choose **Scan a cookbook** and photograph page after page, or bring in a PDF. Every recipe is read on your phone '
         '(nothing is uploaded) and split out on its own, with its page kept beside it. A long scan carries on in the '
         'background. Lines it wasn\'t sure of are highlighted: check them against the page.'),
        ('Will timers ring if my phone is on silent?',
         'Yes: cooking timers ring like an alarm, through silent and Do Not Disturb. Use **Try the sound** in settings to '
         'hear it.'),
        ('How do I share recipes and the meal plan with my family?',
         'Join Plenty Connect. Each recipe can be private, for the whole household, or some people (each able to edit or '
         'only view). Turn on the family meal plan in settings and everyone sees what\'s for dinner and can add meals.'),
        ('Can I bring my recipes from another app?',
         'Yes: Mealie, Nextcloud Cookbook, Paprika and Tandoor exports, a PDF, or a Plenty Recipes backup.'),
        ('Can it convert cups and °F?',
         'Yes: in the editor, turn cups into grams for common ingredients and °F into °C.'),
        ('Does it send the shopping list to Restock?',
         'Not yet: for now, share or copy the week\'s shopping list. Sending it to Restock is planned.'),
    ],
    'maps': [
        ('How do I download a map?',
         'Search for a place or open the map where you want it, and Plenty Maps offers the area\'s map. Downloaded maps '
         'work with no signal at all and can update by themselves on Wi-Fi. With Plenty Connect, an admin can keep map '
         'regions on the server so phones get them from home.'),
        ('Why is there no traffic, satellite view or Street View?',
         'They need paid online services that track where you go, so they aren\'t here. Maps come from OpenStreetMap, '
         'made into offline maps by CoMaps every week.'),
        ('How do I set Home and Work, or save places?',
         'Tap the big **Home** or **Work** button, or open any place and save it to a list (with a colour). Lists can be '
         'shared with the household through Plenty Connect.'),
        ('Does it work in my car?',
         'Yes, Android Auto shows the map, search, saved places and turn-by-turn navigation on the car\'s screen (beta).'),
        ('How do I share a place?',
         'Open the place and share it as a QR code any phone can open, or send whole lists to another Plenty Maps over '
         'Wi-Fi.'),
        ('Something on the map is wrong',
         'The map is OpenStreetMap, which anyone can fix: edit it at [openstreetmap.org](https://www.openstreetmap.org/), '
         'and the change reaches Plenty Maps when CoMaps next makes the maps.'),
    ],
    'mail': [
        ('Why does Gmail (or iCloud, Yahoo, AOL, Fastmail) want an app password?',
         'Plenty Mail doesn\'t sign up with Google or the others, so it signs in the plain way, with a password made just '
         'for it. Type your address in setup and Plenty Mail shows the steps: turn on two-step sign-in, make an app '
         'password on their website, and paste it in. Your normal password never goes in.'),
        ('Can I add an Outlook or Hotmail address?',
         'Not directly: Microsoft only lets apps it has approved sign in. Forward that mail to another address you add '
         'here (setup shows how), and add your Outlook address as an identity to reply from it.'),
        ('Does it work with my own mail server?',
         'Yes. Most servers are found and set up by themselves; if not, tap Edit configuration and type the IMAP or POP3 '
         'and SMTP details.'),
        ('Can I bring my accounts across from Thunderbird or K-9 Mail?',
         'Yes: in Thunderbird or K-9 Mail, Settings › Export settings, then in Plenty Mail, Settings › Import settings. '
         'Plenty Mail installs alongside Thunderbird, so you can try it first.'),
        ('Is it encrypted?',
         'Connections to your mail server are encrypted (TLS) whenever the server allows it. For end-to-end encrypted '
         'mail, install OpenKeychain and turn on OpenPGP in the account\'s settings.'),
    ],
}

# ---- Plenty Connect: the short version (the long one is docs/guide.md in plenty-connect) ------------------------------
CONNECT_FAQ = [
    ('What do I need to run it?',
     'Any computer that can run Docker and stays on: a NAS (TrueNAS, Unraid, Synology, QNAP), a mini PC, a Raspberry Pi '
     '4 or 5, or an old laptop. It\'s light: a little memory, and disk space for your things and backups.'),
    ('How do I set it up the first time?',
     'Start the container, open `http://<server>:8787`, and enter the **setup code** from the container\'s log. Then '
     'name your household and set your own passphrase: you\'re the first admin.'),
    ('How do I add people and phones?',
     'On the web page (or in the Plenty Connect app as an admin): **Users › Add a person**, then **Add a device** for '
     'them. The new phone scans the QR code in the Plenty Connect app (or any Plenty app) within 15 minutes.'),
    ('How do I make someone an admin?',
     'Open them under **Users** and turn on **Admin**. Admins can open the web page and change everything; someone '
     'always has to be an admin. Give them a passphrase there too, or they can sign in by scanning the web page\'s code '
     'with the Plenty Connect app.'),
    ('Someone forgot their passphrase, or nobody can sign in',
     'Any admin can set a new one: **Users ›** the person **› Passphrase** (it signs them out of every browser). An admin '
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
     'On the web page, **Users ›** the person **›** that phone **› Remove from the server**. Every Plenty app on it stops '
     'syncing straight away. What it already synced stays on the server, ready for the new phone.'),
    ('How do I back it up, and put a backup back?',
     'It backs itself up every night, kept as long as you choose (**Backups**). Tap a backup to put the server back to '
     'that night (changes since are set aside, not deleted). **Also keep `data/keys.json` safe**, somewhere off the '
     'server: without it, the data and backups can\'t be read.'),
    ('How do I update it?',
     'With the updater container added (see the README), tap **Update** on the web page\'s Settings or in the Plenty '
     'Connect app. Without it: pull the newest image and restart (Dockge: **Update**).'),
    ('How do phones reach it away from home?',
     'Give it an **away address** (Settings): a Cloudflare Tunnel, your own reverse proxy with a certificate, or '
     'Tailscale. Phones try home first, then away. Behind Cloudflare, set `PLENTY_TRUST_PROXY: "cloudflare"`.'),
    ('How do I connect Home Assistant?',
     'In Home Assistant, make a long-lived access token (your profile › Security). On the web page or Connect app, '
     '**Home Assistant › Connect Home Assistant**, with its address and the token. Then choose who gets its to-do lists '
     'and calendars.'),
]
