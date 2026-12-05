"""Everything the website, the F-Droid repo and the READMEs say about each Plenty app. Change it here once."""

REPO_URL = 'https://apps.plentysoftware.org/repo'
REPO_FP = 'DA44D65827E471D60B6237021C0DF362D208F990466E1C71A360FDCD469E2A87'
REPO_FP_COLONS = ':'.join(REPO_FP[i:i + 2] for i in range(0, len(REPO_FP), 2))
APP_FP = '1A:5E:1A:45:D5:A3:11:F2:80:6E:65:D2:73:CE:D9:68:AE:A7:37:F7:D7:0C:9C:5C:8E:B4:BF:E6:2A:45:D8:3B'
SITE = 'https://apps.plentysoftware.org'
GH = 'https://github.com/plentysoftware'

FOSSIFY = 'the Fossify team and everyone who worked on Simple Mobile Tools before them'

APPS = [
    dict(slug='talk', name='Plenty Talk', id='org.plentysoftware.talk', repo='plenty-talk', apk='plenty-talk', colour='#13233F',
         category='Phone & SMS', licence='GPL-3.0-only',
         summary='Calls, texts and contacts in one private app',
         tagline='Calls, texts and contacts in one app.',
         intro='Plenty Talk puts your calls, texts and contacts together in one calm, private app. Everything stays '
               'on your phone, and it can sync with your household\'s own Plenty Connect server.',
         features=[
             ('Three tabs', 'Calls, Messages and Contacts, in a coloured bar at the bottom.'),
             ('Pinned people', 'Up to 8 favourites at the top, one tap to call or text.'),
             ('Needs you', 'Missed calls and unread texts you haven\'t got back to yet, first.'),
             ('Calls', 'A full dialler, speed dial, call back, text, call details and blocking.'),
             ('Messages', 'Texts and picture messages, archive, recycle bin, scheduled messages and an app lock.'),
             ('Contacts', 'Every account in one list (this phone, DAVx⁵, Google and more), private contacts and groups.'),
             ('Family contacts', 'The household\'s contacts from Plenty Connect, in a Family group, kept in step both ways.'),
             ('Recycle bin', 'Deleted contacts (with their photos), calls and texts wait 30 days, in one bin shared '
                             'with Plenty Phone, Messages and Contacts.'),
             ('Share by QR code', 'Show a contact as a QR code any phone\'s camera can read; bigger things go over '
                                  'Wi-Fi, encrypted.'),
         ],
         credits=[('Fossify Phone', 'https://github.com/FossifyOrg/Phone'),
                  ('Fossify Messages', 'https://github.com/FossifyOrg/Messages'),
                  ('Fossify Contacts', 'https://github.com/FossifyOrg/Contacts')],
         default_app=True),
    dict(slug='phone', name='Plenty Phone', id='org.plentysoftware.phone', repo='plenty-talk', apk='plenty-phone', colour='#0E4A4A',
         category='Phone & SMS', licence='GPL-3.0-only', source='plenty-talk',
         summary='A private phone app for calls and contacts',
         tagline='Your calls and contacts, simply.',
         intro='Plenty Phone is Plenty Talk without the texting: a private phone app for your calls and contacts.',
         features=[
             ('Two tabs', 'Calls and Contacts, in a coloured bar at the bottom.'),
             ('Pinned people', 'Up to 8 favourites at the top, one tap to call.'),
             ('Needs you', 'Missed calls you haven\'t returned yet, first.'),
             ('Calls', 'A full dialler, speed dial, call back, call details and blocking.'),
             ('Contacts', 'Every account in one list (this phone, DAVx⁵, Google and more), private contacts and groups.'),
             ('Family contacts', 'The household\'s contacts from Plenty Connect, in a Family group, kept in step both ways.'),
         ],
         credits=[('Fossify Phone', 'https://github.com/FossifyOrg/Phone'),
                  ('Fossify Contacts', 'https://github.com/FossifyOrg/Contacts')],
         default_app=True),
    dict(slug='messages', name='Plenty Messages', id='org.plentysoftware.messages', repo='plenty-talk', apk='plenty-messages',
         colour='#1E4FB3', category='Phone & SMS', licence='GPL-3.0-only', source='plenty-talk',
         summary='Private texting for SMS and picture messages',
         tagline='Texts and picture messages, kept private.',
         intro='Plenty Messages is a private texting app for SMS and picture messages (MMS).',
         features=[
             ('Two tabs', 'Messages and Contacts, in a coloured bar at the bottom.'),
             ('Pinned people', 'Up to 8 favourites at the top of your conversations.'),
             ('Messages', 'Texts and picture messages, archive, recycle bin, scheduled messages and an app lock.'),
             ('Contacts', 'Every account in one list, to start a conversation in a tap.'),
         ],
         credits=[('Fossify Messages', 'https://github.com/FossifyOrg/Messages'),
                  ('Fossify Contacts', 'https://github.com/FossifyOrg/Contacts')],
         default_app=True),
    dict(slug='contacts', name='Plenty Contacts', id='org.plentysoftware.contacts', repo='plenty-talk', apk='plenty-contacts',
         colour='#C0265E', category='Phone & SMS', licence='GPL-3.0-only', source='plenty-talk',
         summary='Every contact from every account in one place',
         tagline='Everyone you know, in one place.',
         intro='Plenty Contacts gathers the people from every account on your phone into one tidy list.',
         features=[
             ('Every account', 'This phone, DAVx⁵, Google and more, in one list, with switches for what syncs where.'),
             ('Pinned people', 'Up to 8 favourites at the top.'),
             ('Private contacts', 'Kept only in the app, never in an account, and shared with Plenty Talk, Phone and '
                                  'Messages on the same phone.'),
             ('Recycle bin', 'Deleted contacts wait 30 days with their photos, so you can put them back.'),
             ('Groups', 'Make groups and text or email a whole group at once, and share a group with the household '
                        'through Plenty Connect.'),
             ('Family contacts', 'The household\'s contacts from Plenty Connect, in a Family group, kept in step both ways.'),
         ],
         credits=[('Fossify Contacts', 'https://github.com/FossifyOrg/Contacts')]),
    dict(slug='calendar', name='Plenty Calendar', id='org.plentysoftware.calendar', repo='plenty-calendar',
         colour='#2E2A6B', category='Time', licence='GPL-3.0-only',
         summary='All your calendars in one place, kept private',
         tagline='All your calendars, in one place.',
         intro='Plenty Calendar brings together the calendars on your phone, the ones you share with your household '
               'and calendar links you subscribe to, with no account and nothing sent anywhere you didn\'t choose.',
         features=[
             ('Five views', 'Month, Week, Day, Agenda and Year, one tap away at the top.'),
             ('The whole month', 'Every day of the month with its events, swipe to the next month, or tap the handle '
                                 'for a smaller month with the day\'s events below.'),
             ('Calendars panel', 'Every calendar in one place, saying where each is kept (synced, shared or on this '
                                 'phone only), to show, hide, add or bring in many .ics files at once.'),
             ('Every calendar', 'This phone, DAVx⁵ and other accounts, side by side in their own colours.'),
             ('Calendar links', 'Subscribe to read-only calendar links (school terms, sport, public holidays), '
                                'built in, no extra app needed.'),
             ('Household calendars', 'Share each calendar with the household or just some people (each can change it '
                                     'or only see it) through Plenty Connect, see theirs in your own colour, and give '
                                     'anyone a view-only link for their own calendar app.'),
             ('Home Assistant', 'Home Assistant\'s calendars through Plenty Connect, two-way where Home Assistant '
                                'can change them.'),
             ('Reminders', 'Up to three reminders per event, and repeating events.'),
             ('Import and export', 'Standard .ics files, to move calendars in or out, password-protected if you like.'),
         ],
         credits=[('Fossify Calendar', 'https://github.com/FossifyOrg/Calendar')]),
    dict(slug='notes', name='Plenty Notes', id='org.plentysoftware.notes', repo='plenty-notes', colour='#3D1F5C',
         category='Writing', licence='GPL-3.0-only',
         summary='Notes that are just Markdown files you own',
         tagline='Notes that are just files.',
         intro='Every note in Plenty Notes is a plain Markdown (.md) file in a folder you choose, so any app or '
               'computer can open it, today and in twenty years.',
         features=[
             ('Three tabs', 'Notes, Folders and Tags, in a coloured bar at the bottom.'),
             ('Your folder', 'Pick any folder, including a Nextcloud, Syncthing or Dropbox folder, or keep notes '
                             'inside the app.'),
             ('Organise', 'Folders, pins and #tags, with search across titles, text and tags.'),
             ('Write', 'A formatting row for headings, bold, lists, checkboxes, quotes and links, and a formatted view.'),
             ('Trash', 'Deleted notes wait in the trash, so you can put them back.'),
             ('History', 'With Plenty Connect, old versions of every note are kept for 30 days.'),
             ('Shared notes', 'Share a folder or a single note with the household or just some people (each can '
                              'change it or only read it) through Plenty Connect, or keep it on this phone only.'),
         ],
         credits=[('ideas from Joplin and FUTO Notes (the code is new)', 'https://joplinapp.org/')]),
    dict(slug='to-do', name='Plenty To Do', id='org.plentysoftware.todo', repo='plenty-to-do', colour='#2A2823',
         category='Time', licence='GPL-3.0-only',
         summary='To-do and shopping lists that stay on your phone',
         tagline='To-do lists that stay on your phone.',
         intro='Plenty To Do keeps your to-do and shopping lists on your phone, works offline, and can keep them in step '
               'with your household and Home Assistant.',
         features=[
             ('Three tabs', 'Today, Lists and Shopping, in a coloured bar at the bottom.'),
             ('Two looks', 'Sticky notes or the calmer Planner, picked when you start and changeable any time.'),
             ('Lists as notes', 'A grid of colourful lists you can pin, archive and arrange by dragging.'),
             ('Due dates and reminders', 'Dates, times, reminders before they\'re due and repeats, with a Done button '
                                         'on the notification.'),
             ('Shopping', 'Shopping lists get their own tab, with ticked items sliding to the bottom.'),
             ('Shared lists', 'Share each list with the household or just some people (each can tick it or only see '
                              'it) through Plenty Connect, or keep it on this phone only.'),
             ('Home Assistant', 'Keep lists in step with Home Assistant to-do lists through Plenty Connect.'),
         ],
         credits=[]),
    dict(slug='clock', name='Plenty Clock', id='org.plentysoftware.clock', repo='plenty-clock', colour='#3B4A57',
         category='Time', licence='GPL-3.0-only',
         summary='Alarms, timers, a stopwatch and world clocks',
         tagline='Wake up on time, with no tracking.',
         intro='Plenty Clock has your alarms, timers, stopwatch and world clocks in one simple app, and can keep them '
               'on your own Plenty Connect server so a new phone has them straight away.',
         features=[
             ('Alarms', 'Repeat on the days you pick, a label, your own sound, snooze, and a gentle rise in volume.'),
             ('Next up', 'Your next alarm at the top of the screen, a note if an alarm was missed, and (if you turn it on) your next calendar event.'),
             ('Rings after a restart', 'Alarms ring even if the phone restarted overnight and hasn\'t been unlocked yet.'),
             ('Timers', 'As many as you like at once, with presets like eggs or the washing machine.'),
             ('Stopwatch', 'With laps, still running when you close the app.'),
             ('World clocks', 'Other cities with how far ahead or behind they are.'),
             ('Plenty Connect', 'Alarms, timers and cities saved to your household server, and back on a new phone straight away.'),
         ],
         credits=[]),
    dict(slug='calculator', name='Plenty Calculator', id='org.plentysoftware.calculator', repo='plenty-calculator',
         colour='#B3471D', category='Science & Education', licence='GPL-3.0-only',
         summary='A simple calculator, with scientific keys when you need them',
         tagline='Sums, simply.',
         intro='Plenty Calculator is a clean, simple calculator. Tap Scientific, or turn your phone on its side, for '
               'the scientific keys. It has no internet access at all.',
         features=[
             ('Answers as you type', 'See the answer before you press equals.'),
             ('Scientific', 'Trig in degrees or radians, powers, roots, logs, factorials, π and e.'),
             ('Sideways', 'Turn your phone on its side and every key shows at once.'),
             ('History', 'Your past sums, ready to use again or copy.'),
             ('Copy and Paste', 'Hold the sum to copy the answer, or paste a number or sum from anywhere.'),
             ('Percentages done properly', '200 + 10% is 220.'),
             ('Offline for good', 'No internet permission at all.'),
         ],
         credits=[]),
    dict(slug='voice-recorder', name='Plenty Voice Recorder', id='org.plentysoftware.recorder', repo='plenty-voice-recorder',
         colour='#8C1D2C', category='Multimedia', licence='GPL-3.0-only',
         summary='Record voice notes and keep them on your own server',
         tagline='Say it once, keep it.',
         intro='Plenty Voice Recorder records voice notes, meetings and ideas in good quality, keeps recording with the '
               'screen off, and can save every recording to your own Plenty Connect server.',
         features=[
             ('One tap to record', 'Pause, carry on, then save or throw it away. It pauses for a phone call and carries on after.'),
             ('Never lost', 'If the phone fills up or the app is closed, what it has so far is saved.'),
             ('Name and find', 'Give recordings names, star the ones that matter, and search them.'),
             ('Play back', 'Skip back and forward, and change the speed.'),
             ('Quality', 'Standard or high quality, in .m4a files any player opens.'),
             ('Share', 'Send a recording to another app, or by QR code to a phone nearby (same Wi-Fi, encrypted, no server).'),
             ('Move them all', 'Save every recording to a folder, or add recordings from one.'),
             ('Plenty Connect', 'Every recording saved to your household server, shared with the household or just '
                                'some people if you like, or kept on this phone only.'),
         ],
         credits=[]),
    dict(slug='wallet', name='Plenty Wallet', id='org.plentysoftware.wallet', repo='plenty-wallet',
         colour='#5C3A21', category='Money', licence='GPL-3.0-only',
         summary='Loyalty cards, passes, tickets and ID cards in one wallet',
         tagline='Every card, one wallet.',
         intro='Plenty Wallet keeps your loyalty cards, memberships, tickets and passes in one place, ready to scan at the '
               'till or the gate. It opens Apple Wallet passes (.pkpass) for flights, games and events, keeps ID cards '
               'locked behind your fingerprint, and can save everything to your own Plenty Connect server.',
         features=[
             ('Add anything', 'Scan a barcode, use a photo or screenshot, type the number, or open a .pkpass or PDF ticket.'),
             ('Every barcode', 'QR, Code 128, EAN, PDF417, Aztec, Data Matrix, UPC, Code 39 and more, at full brightness.'),
             ('Passes', 'Boarding passes, game and cinema tickets with their gate, seat and time, updated by whoever issued them, and a reminder on the day.'),
             ('ID cards', 'A licence or Medicare card, locked until you unlock with your fingerprint, face or PIN, never shared, kept out of screenshots, and kept on this phone only if you like.'),
             ('Move in, move out', 'Imports Catima, FossWallet and PassAndroid backups and spreadsheets; exports to Catima, .pkpass and .csv.'),
             ('Plenty Connect', 'Your cards on your household server, each shared with the household or just some '
                                'people if you like. ID cards are never shared.'),
         ],
         credits=[('Catima', 'https://catima.app/'), ('FossWallet', 'https://github.com/SeineEloquenz/fosswallet'),
                  ('ZXing', 'https://github.com/zxing/zxing')]),
    dict(slug='music', name='Plenty Music', id='org.plentysoftware.music', repo='plenty-music',
         colour='#1D4ED8', category='Multimedia', licence='GPL-3.0-only',
         summary='Your own music from Jellyfin, Emby, Navidrome or this phone',
         tagline='Your music, your server.',
         intro='Plenty Music plays your own music library from Jellyfin, Emby, Navidrome or any Subsonic server, folders '
               'on your NAS, and the songs on your phone, all in one familiar app. Hear a song you like? Listen names it, '
               'plays it if you already have it, and can ask your server to get it.',
         features=[
             ('All your music together', 'Jellyfin, Emby, Navidrome and Subsonic servers, SMB and WebDAV folders, and this '
                                         'phone, merged into one library with no doubles.'),
             ('Sounds right', 'Gapless playback, a 10-band equaliser saved for each pair of headphones or speaker, volume '
                              'levelling and a sleep timer.'),
             ('Listen', 'Names the song playing around you, plays it from your library if you have it, or opens it in '
                        'Apple Music, Spotify, YouTube Music, Qobuz, Tidal and more.'),
             ('Request', 'Ask for a song, album or whole artist and Plenty Connect sends it to Lidarr, with approval if '
                         'the household wants it.'),
             ('Discover', 'Recently added songs, albums and artists, new releases from artists you have, and your requests.'),
             ('Smart downloads', 'Keeps your favourites and most-played songs on the phone, within a limit you set.'),
             ('Your server stays in charge', 'Likes are your server\'s favourites, playlists are its playlists and plays '
                                             'are reported to it, so the Jellyfin app sees the same. Share playlists with '
                                             'people on your Jellyfin server.'),
             ('No lock-in', 'Import playlists from Spotify, Apple Music, M3U, XSPF, JSPF or CSV, with a check screen for '
                            'near matches, and export any playlist the same ways.'),
             ('Jam and speakers', 'Friends on the same Wi-Fi add songs to the queue from their phone\'s browser, and '
                                  'music plays on Music Assistant and DLNA speakers.'),
             ('Your listening story', 'What you played most, by week, month and year, kept on your phone.'),
             ('Car mode and alarms', 'Big buttons that open by themselves when the phone connects to your car, and '
                                     'Plenty Clock can wake you to a playlist.'),
         ],
         credits=[('Audile', 'https://github.com/aleksey-saenko/MusicRecognizer'),
                  ('SongRec', 'https://github.com/marin-m/SongRec'), ('Media3 ExoPlayer', 'https://github.com/androidx/media'),
                  ('LRCLIB', 'https://lrclib.net/'), ('MusicBrainz', 'https://musicbrainz.org/')],
         extra_note='Listen sends a short fingerprint of the sound (never the recording) to Shazam to name the song. '
                    'Lyrics come from LRCLIB and new releases from MusicBrainz.'),
    dict(slug='recipes', name='Plenty Recipes', id='org.plentysoftware.recipes', repo='plenty-recipes',
         colour='#2E4A2A', category='Science & Education', licence='GPL-3.0-only',
         summary='Recipes, meal plans and cooking timers, from links, scans or your own',
         tagline='What\'s for dinner, sorted.',
         intro='Plenty Recipes keeps the family\'s recipes in one place: saved from a link, scanned from a cookbook, pasted '
               'from a message or written yourself. Find something by what\'s in the fridge, the time you have or how much '
               'effort you feel like, plan the week\'s meals, and cook with timers that ring like an alarm. It can share '
               'everything with your household through your own Plenty Connect server.',
         features=[
             ('From a link', 'Share a recipe page from your browser (or paste the link) and it\'s saved with its photo, ingredients and steps.'),
             ('Scan a cookbook', 'Photograph page after page, or bring in a PDF: every recipe is read on the phone and split out on its own, with its page kept beside it. A long scan carries on in the background and can be kept for later.'),
             ('A real editor', 'Tidy boxes or one page of plain text, highlighted lines the scan wasn\'t sure of, fractions, °F to °C and cups to grams.'),
             ('Find', 'By ingredients (tomato finds tomato pasta, bruschetta and shakshuka), by the time you have, and by effort.'),
             ('Cook', 'Step by step, big and clear, with a timer button on every step that has a time in it. Timers ring through silent and Do Not Disturb.'),
             ('Meal plan', 'The week at a glance, shared with the household, and the week\'s shopping list added up.'),
             ('Tablets and sideways', 'Recipes, plan days and books as tiles, and a recipe\'s ingredients beside its method.'),
             ('Books', 'Scanned cookbooks, PDF books and your own collections, with Mealie, Nextcloud Cookbook, Paprika and Tandoor imports.'),
             ('Household sharing', 'Recipes and the plan on your household server: private, the whole household, or just some people, each able to edit or only view.'),
         ],
         credits=[('Tesseract OCR', 'https://github.com/tesseract-ocr/tesseract'), ('Tesseract4Android', 'https://github.com/adaptech-cz/Tesseract4Android'),
                  ('Fossify Commons', 'https://github.com/FossifyOrg/Commons'), ('Fossify Clock (its timers)', 'https://github.com/FossifyOrg/Clock')]),
    dict(slug='files', name='Plenty Files', id='org.plentysoftware.files', repo='plenty-files',
         colour='#8A5A14', category='System', licence='GPL-3.0-only',
         summary='A private file manager with clouds, a document scanner and PDF editing',
         tagline='All your files, in one place.',
         intro='Plenty Files brings this phone, SD cards, USB drives and your own clouds (Nextcloud, OpenCloud, '
               'your NAS) together in one calm, private file manager. Scan documents, fill in and sign PDFs, edit '
               'text and Markdown, free up space safely and send files to phones nearby.',
         features=[
             ('Browse', 'Categories, favourites, a safe folder, and this phone, SD cards and USB drives with safe eject.'),
             ('Clouds and your NAS', 'Nextcloud, OpenCloud, ownCloud, Seafile, WebDAV, SMB, SFTP, FTP and S3, with '
                                     'sign-ins encrypted on the phone. Folders from other apps open too.'),
             ('Scan', 'Finds the page, straightens it and cleans it up, then saves a PDF or pictures anywhere.'),
             ('PDFs', 'Read, highlight, draw, add text, fill in forms and sign, then merge, split, reorder, rotate or shrink.'),
             ('Text and Markdown', 'Open and edit text and Markdown files, and zip files in and out (with passwords).'),
             ('Clean', 'A storage map and clean-up you check first: nothing goes without you seeing it, and it waits in the '
                       'recycle bin for 30 days.'),
             ('Share', 'To phones nearby over Wi-Fi (works with LocalSend), by QR code, or with any app.'),
         ],
         credits=[('Fossify File Manager', 'https://github.com/FossifyOrg/File-Manager'), ('Fossify Commons', 'https://github.com/FossifyOrg/Commons'),
                  ('LocalSend', 'https://localsend.org/'), ('PdfBox-Android', 'https://github.com/TomRoush/PdfBox-Android'),
                  ('Zip4j', 'https://github.com/srikanth-lingala/zip4j')]),
    dict(slug='weather', name='Plenty Weather', id='org.plentysoftware.weather', repo='plenty-weather',
         colour='#1D5FA6', category='Science & Education', licence='GPL-3.0-only',
         summary='Weather from the Bureau of Meteorology, with radar and warnings',
         tagline='Plenty of weather, nothing else.',
         intro='Plenty Weather puts the Bureau of Meteorology\'s forecasts, live radar and warnings in one calm, private '
               'app, with Open-Meteo filling in the rest and covering everywhere outside Australia. No account, no ads '
               'and no tracking: your places stay on your phone.',
         features=[
             ('Today', 'One long page: the next hours, rain in the next two hours, the week ahead, and tiles for wind, '
                       'rain, air quality, humidity, UV, visibility, pressure, sunrise and sunset, the moon and more.'),
             ('Hourly and week', 'A chart of the next two days, and every day of the week with its rain, wind, UV and fire danger.'),
             ('Live radar from BOM', 'The Bureau\'s own radar on a map you can move and zoom, played back over the last hour.'),
             ('Warnings', 'Storm, cyclone, flood, fire and heat warnings for your places, with a notification when one is issued, '
                          'and urgent ones able to come through Do Not Disturb.'),
             ('Your places', 'Where you are, a search, a point on the map, a place from Plenty Maps or a pasted link or coordinates. '
                             'Swipe between them.'),
             ('Your choice of source', 'The Bureau first in Australia, then Open-Meteo: the free service, your own key, or your own '
                                       'Open-Meteo server. Pick the forecast model too.'),
             ('Like the family', 'The same look, settings, recycle bin and Export everything as the other Plenty apps, plus a '
                                 'home screen widget.'),
         ],
         credits=[('Bureau of Meteorology', 'https://www.bom.gov.au/'), ('Open-Meteo', 'https://open-meteo.com/'),
                  ('Socket Weather (how the BOM data is read)', 'https://github.com/chris-horner/SocketWeather'),
                  ('osmdroid', 'https://github.com/osmdroid/osmdroid'), ('OpenStreetMap contributors', 'https://www.openstreetmap.org/copyright')],
         extra_note='Forecasts, radar and warnings come straight to your phone from the Bureau of Meteorology and Open-Meteo, '
                    'for your own personal use. Lightning, satellite pictures and pollen outside Europe need paid services, so '
                    'they aren\'t here.'),
    dict(slug='warranty', name='Plenty Warranty', id='org.plentysoftware.warranty', repo='plenty-warranty',
         colour='#A9481F', category='Money', licence='GPL-3.0-only',
         summary='Every warranty and receipt in one place, with reminders before they end',
         tagline='Keep the receipt. Plenty does.',
         intro='Plenty Warranty keeps what you\'ve bought, when, where from and how long it\'s covered, with the receipt, a '
               'photo and the manual, and reminds you before each warranty ends. Share them with the household through '
               'Plenty Connect, keep track of claims, and bring everything across from Warracker.',
         features=[
             ('Warranties', 'What it is, brand, model and serial numbers, where and when you bought it, the price, and how long '
                            'it\'s covered (or for life). Ending soon, covered and ended, at a glance.'),
             ('Receipts and files', 'Take a photo of the receipt or add the PDF from the email, with photos, manuals and other '
                                    'documents. Share a receipt to Plenty Warranty from any app.'),
             ('Reminders', '30 and 7 days before a warranty ends, and on the day, or whenever you like. Each warranty can have its '
                           'own. The household\'s admins set everyone\'s starting point.'),
             ('Claims', 'When, the case number, how it\'s going and what happened, with its documents, and a nudge when one '
                        'has been open a while.'),
             ('Stats', 'What\'s covered and what it\'s worth, what ends in the next 12 months, and by category, shop and whose.'),
             ('Household sharing', 'Keep one to yourself, share it with everyone, or with some people, each able to change it '
                                   'or only see it. Receipts come too.'),
             ('Moves both ways', 'From a Warracker server (with every file), Warracker\'s spreadsheet or any other, and out as a '
                                 'spreadsheet Warracker reads, a backup, or a list on paper (PDF).'),
         ],
         credits=[('Warracker (what it does, written again)', 'https://github.com/sassanix/Warracker'),
                  ('Fossify Commons', 'https://github.com/FossifyOrg/Commons')],
         extra_note='Paperless-ngx, for keeping receipts and manuals in your own Paperless-ngx, is coming in a later version.'),
    dict(slug='gallery', name='Plenty Gallery', id='org.plentysoftware.gallery', repo='plenty-gallery',
         colour='#2A2F36', category='Multimedia', licence='GPL-3.0-only',
         summary='Your photos and videos, on your phone, with a proper editor',
         tagline='Plenty of memories, all yours.',
         intro='Plenty Gallery shows every photo and video on your phone, newest first, with memories from this day in '
               'earlier years. Edit with crop, light and colour, filters and markup, and share at full quality with your '
               'family through your own Plenty Connect server, or phone to phone with a QR code. Nothing is ever uploaded '
               'by itself.',
         features=[
             ('Photos', 'Everything by day, newest first, with memories at the top. Photos or videos only, search, and '
                        'pick several to share, favourite or delete.'),
             ('Albums and Favourites', 'Every folder as an album, Favourites, and a recycle bin that keeps deleted photos '
                                       'for 30 days.'),
             ('A proper editor', 'Crop and turn, light and colour (exposure, contrast, highlights, shadows, warmth and more), '
                                 'filters, and markup: pen, highlighter, arrows, shapes, text, and blur to hide a number plate '
                                 'or a face. Saves a copy unless you say otherwise.'),
             ('Share with family', 'Full quality through your own Plenty Connect server, to everyone or just some people. '
                                   'They\'re taken off the server once everyone has them.'),
             ('Phone to phone', 'A QR code, and the photos go straight to a phone next to you over Wi-Fi. No server, no '
                                'internet.'),
             ('Your location stays private', 'Take out where photos were taken before you send them (on unless you turn it '
                                             'off).'),
             ('Everything Fossify Gallery does', 'The viewer, videos, slideshows, hidden and left-out folders, '
                                                 'wallpapers and widgets.'),
         ],
         credits=[('Fossify Gallery', 'https://github.com/FossifyOrg/Gallery'), ('Fossify Commons', 'https://github.com/FossifyOrg/Commons'),
                  ('Android Image Cropper', 'https://github.com/CanHub/Android-Image-Cropper'),
                  ('Image Toolbox (the editor\'s ideas, written again)', 'https://github.com/T8RIN/ImageToolbox')],
         extra_note='Plenty Gallery never backs your photos up anywhere. Only the photos you choose to send go to your Plenty '
                    'Connect server, and only until everyone you sent them to has them.'),
    dict(slug='mail', name='Plenty Mail', id='org.plentysoftware.mail', repo='plenty-mail',
         standalone=True,  # Thunderbird underneath, not the shared Plenty code: no Plenty Connect or shared settings yet
         colour='#0B6E99', category='Internet', licence='GPL-3.0-only',
         summary='Every email account in one private app, built on Thunderbird for Android',
         tagline='Plenty of mail, sealed and sent.',
         intro='Plenty Mail is Thunderbird for Android with the Plenty look: every Thunderbird feature, for every email account '
               'you have. It never signs up with Google or Microsoft, so nothing goes through them that doesn\'t have to, and '
               'setup shows you step by step what to do for the providers that make it harder.',
         features=[
             ('Every account', 'IMAP and POP3, as many accounts as you like, a unified inbox, folders, push and sync on your '
                               'schedule. Self-hosted and most other servers are found and set up by themselves.'),
             ('Help where it\'s needed', 'Type a Gmail, iCloud, Yahoo, AOL or Fastmail address and setup shows how to make an '
                                         'app password, step by step. Outlook and Hotmail addresses get a guide to forwarding '
                                         'that mail to one that works.'),
             ('Everything Thunderbird does', 'Threads, search, swipe actions, identities and signatures, OpenPGP encryption '
                                             'with OpenKeychain, and settings import and export.'),
             ('Private', 'No telemetry, no Thundermail sign-up, no donation prompts, and none of Thunderbird\'s remote settings. '
                         'Your mail goes only between your phone and your mail server.'),
         ],
         credits=[('Thunderbird for Android', 'https://github.com/thunderbird/thunderbird-android'),
                  ('K-9 Mail', 'https://k9mail.app/')],
         extra_note='Coming in 0.2.0: the Plenty bottom bar (Mail, Folders, Accounts, Settings) and an encrypted backup of your '
                    'settings to Plenty Connect (only your settings, never your mail, and never a sign-in token).'),
    dict(slug='maps', name='Plenty Maps', id='org.plentysoftware.maps', repo='plenty-maps', colour='#37653F',
         category='Navigation', licence='GPL-3.0-or-later', icon_file='maps',
         summary='Plenty to explore. Free offline maps with no tracking.',
         tagline='Plenty to explore.',
         intro='Plenty Maps is a modern, easy offline maps app, built on CoMaps. Download the area you need once, then search, get '
               'directions and navigate with no signal at all. Everything you save stays on your phone.',
         features=[
             ('Works offline', 'Search, directions and turn-by-turn voice navigation for driving, walking and cycling. '
                              'Downloaded maps can update by themselves on Wi-Fi.'),
             ('Navigation', 'Lane guidance, speed limits, speed camera alerts, stops along the way and things to avoid.'),
             ('Saved', 'Big Home and Work buttons, your own lists with colours, and recorded tracks.'),
             ('Android Auto', 'The map, search, saved places and turn-by-turn on your car\'s screen (beta).'),
             ('Share and move', 'Places as a QR code any phone opens, lists to another Plenty Maps over Wi-Fi, and all your '
                                'lists in one file, password-protected if you like.'),
             ('Like the family', 'The same look, settings, recycle bin, Export everything and Plenty Connect as the other '
                                 'Plenty apps, and the map goes dark with your phone.'),
         ],
         credits=[('the CoMaps map engine', 'https://www.comaps.app/'), ('Organic Maps', 'https://organicmaps.app/'),
                  ('OpenStreetMap contributors', 'https://www.openstreetmap.org/copyright')],
         extra_note='Maps download from the CoMaps map servers, which turn OpenStreetMap into offline maps every week. '
                    'Live traffic, satellite imagery and Street View need paid online services, so they aren\'t here.'),
    dict(slug='plants', name='Plenty Plants', id='org.plentysoftware.plants', repo='plenty-plants',
         colour='#2D6A45', category='Science & Education', licence='GPL-3.0-only',
         summary='Identify plants, fix sick ones and keep up with their care',
         tagline='Know your plants. Keep them happy.',
         intro='Plenty Plants identifies plants from a photo, works out what is wrong with a sick one, and reminds you what '
               'needs water and care, home by home, following each home\'s own weather and seasons. A free, private '
               'alternative to PictureThis: no subscription, no account, and it works offline.',
         features=[
             ('Identify', 'Up to five photos of a leaf, a flower or the whole plant. The built-in identifier knows about '
                          '1,500 common plants and works offline; add a free Pl@ntNet key for over 50,000. Toxic plants and '
                          'Queensland weeds are flagged.'),
             ('Diagnose', 'A photo of the whole plant and a few close-ups, a few questions, and the likely causes with '
                          'natural fixes first, and a reminder to check again in a week.'),
             ('Today', 'What needs water, feeding, misting or turning across your homes. Outdoor plants skip a watering '
                       'when it rains and get it early on hot days.'),
             ('More than one home', 'Your place, family\'s, a holiday house or your desk, each with its own town, weather '
                                    'and climate, and spots inside with their light.'),
             ('Tools', 'A light meter, water calculator, repot checker, pet and kid safety, Queensland weeds, a pest guide, '
                       'Home Assistant soil sensors, away mode, QR pot labels, propagation and a veggie calendar.'),
             ('Household sharing', 'Homes, plants and their care journal on your own Plenty Connect server: everyone sees '
                                   'what needs doing and who did it. AI is off unless you bring your own.'),
         ],
         credits=[('the Iris plant identifier (Bruno Paiva)', 'https://huggingface.co/brunopaiva15/iris'),
                  ('Pl@ntNet', 'https://my.plantnet.org/'), ('Open-Meteo', 'https://open-meteo.com/'),
                  ('Wikipedia', 'https://www.wikipedia.org/'), ('GBIF', 'https://www.gbif.org/')]),
]

CONNECT = dict(slug='connect', name='Plenty Connect', repo='plenty-connect', colour='#0F1F3A',
               summary='The household server for the Plenty apps',
               tagline='Your household\'s own server.',
               intro='Run Plenty Connect at home, on any NAS, mini PC or old laptop with Docker, and every phone in the '
                     'house syncs and backs up through it. No account, no cloud, no tracking: everything stays on your '
                     'server.',
               features=[
                   ('Every app', 'Contacts, call history, texts, calendars, notes, to-do lists, alarms and timers, saved places, cards '
                                 'and passes, voice recordings, recipes and the meal plan, warranties with their receipts and claims, plants '
                                 'with their care journals, photos you send your family (only until they have them), music finds and requests, and Plenty Files\' '
                                 'settings and saved clouds (never your files or passwords).'),
                   ('Join once for the whole phone', 'Scan the QR code in any Plenty app and tick the other Plenty apps '
                                                     'on the phone: they all join. An app installed later says '
                                                     'Welcome back and joins with a tap. Each app signs every request '
                                                     'with its own key.'),
                   ('People and devices', 'Each person with each of their phones and tablets once, the Plenty apps on '
                                          'it, their versions and when each last synced.'),
                   ('The household\'s things', 'Calendars (with a colour each person can change), notes, to-do lists '
                                               'and family contacts made on the server: every admin can change them, '
                                               'and everyone else gets what the share says.'),
                   ('Encrypted', 'Data is encrypted on the server\'s disk, and the link between phone and server is '
                                 'encrypted too, even at home.'),
                   ('Home and away', 'Phones try the home address first, then the away address (Cloudflare Tunnel, '
                                     'a reverse proxy or Tailscale).'),
                   ('Share in the household', 'Keep things to yourself, share with everyone (view only or can change), '
                                              'or with picked people. Taking a share away takes it off their phones.'),
                   ('The Plenty Connect app', 'Join once and every Plenty app on the phone joins with it. Admins run '
                                              'the whole server from their phone, and sign in to the web page by '
                                              'scanning its code.'),
                   ('Everyone their own passphrase', 'Each person has their own. Admins (you pick them) open the web '
                                                     'page; everyone else just syncs.'),
                   ('Two-step sign-in', 'Signing in to the web page can also need a yes in the Plenty Connect app: tap '
                                        'the number the page shows. Off until you turn it on; then away from home, and '
                                        'at home too if you like. Locked out? A one-time recovery code from the server.'),
                   ('Home Assistant', 'Household to-do lists in step with Home Assistant, both ways, and Home '
                                      'Assistant\'s calendars in Plenty Calendar (two-way where Home Assistant can '
                                      'change them).'),
                   ('Your data, your way', 'Download contacts (.vcf), calls and lists (.csv), calendars (.ics) and '
                                           'notes (.md), everyone\'s or one person\'s.'),
                   ('Nightly backups', 'A copy of everything every night, kept as long as you choose, and put back '
                                       'from the web page or the app in a tap.'),
                   ('Leaving and removing', 'Leave keeping your data, or have it deleted after 30 days. People an admin '
                                            'takes off wait in a recycle bin for 30 days, their data kept or deleted.'),
                   ('Updates in a tap', 'Update the server from its web page or the app, with the small updater '
                                        'container beside it.'),
                   ('Careful by default', 'Downloads protected by a password, phone sign-in to the web page only at '
                                          'home unless you allow it, each person their own space, and calendar link '
                                          'addresses only shown to admins.'),
               ])

PROMISES = [
    ('Private by design', 'No accounts, no ads, no analytics, no tracking. Your data lives on your phone, and on your '
                          'own household server if you choose one.', 'lock'),
    ('Open source', 'Every app is free software under the GPL-3.0. Every line is on GitHub for anyone to read, check '
                    'and improve.', 'code'),
    ('Secure', 'Signed releases you can verify, password-protected exports and backups, an encrypted link to your '
               'server, and encryption on its disk.',
     'shield'),
    ('Built to last', 'Local-first, so the apps keep working offline and never depend on a company\'s servers. They run '
                      'on phones back to Android 8, so older phones stay useful.', 'leaf'),
]

# Every app (and the Connect app) is built on plenty-apps, which carries Fossify Commons: say so on every page.
COMMONS = ('Fossify Commons', 'https://github.com/FossifyOrg/Commons')
for _a in APPS:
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
    'notes': [('Markwon', 'https://github.com/noties/Markwon', APACHE)],
    'wallet': [('Zip4j', 'https://github.com/srikanth-lingala/zip4j', APACHE)],
    'music': [('Media3 ExoPlayer', 'https://github.com/androidx/media', APACHE), ('OkHttp', 'https://github.com/square/okhttp', APACHE),
              ('smbj', 'https://github.com/hierynomus/smbj', APACHE)],
    'recipes': [('Tesseract OCR', 'https://github.com/tesseract-ocr/tesseract', APACHE), ('Tesseract4Android', 'https://github.com/adaptech-cz/Tesseract4Android', APACHE)],
    'files': [('PdfBox-Android', 'https://github.com/TomRoush/PdfBox-Android', APACHE), ('Zip4j', 'https://github.com/srikanth-lingala/zip4j', APACHE),
              ('OkHttp', 'https://github.com/square/okhttp', APACHE), ('smbj', 'https://github.com/hierynomus/smbj', APACHE),
              ('sshj', 'https://github.com/hierynomus/sshj', APACHE), ('Apache Commons Net', 'https://commons.apache.org/proper/commons-net/', APACHE),
              ('Bouncy Castle', 'https://www.bouncycastle.org/', 'MIT'), ('RootTools and RootShell', 'https://github.com/Stericson/RootTools', APACHE),
              ('GestureViews', 'https://github.com/alexvasilkov/GestureViews', APACHE), ('AutoFitTextView', 'https://github.com/grantland/android-autofittextview', APACHE),
              ('CameraX', 'https://developer.android.com/jetpack/androidx/releases/camera', APACHE)],
    'maps': [('CoMaps', 'https://www.comaps.app/', APACHE), ('OpenStreetMap data', 'https://www.openstreetmap.org/copyright', 'ODbL')],
    'weather': [('osmdroid', 'https://github.com/osmdroid/osmdroid', APACHE)],
    'plants': [('Iris plant identifier (Bruno Paiva)', 'https://huggingface.co/brunopaiva15/iris', 'CC BY 4.0'), ('TensorFlow Lite', 'https://github.com/tensorflow/tensorflow', APACHE)],
    'gallery': [('Glide', 'https://github.com/bumptech/glide', 'BSD, MIT and Apache-2.0'), ('Media3 ExoPlayer', 'https://github.com/androidx/media', APACHE),
                ('Android Image Cropper', 'https://github.com/CanHub/Android-Image-Cropper', APACHE), ('AndroidPhotoFilters', 'https://github.com/Zomato/AndroidPhotoFilters', APACHE),
                ('Subsampling Scale Image View', 'https://github.com/davemorrissey/subsampling-scale-image-view', APACHE), ('Room', 'https://developer.android.com/jetpack/androidx/releases/room', APACHE)],
    'connect': [('Node.js', 'https://nodejs.org/', 'MIT'), ('Watchtower (the optional updater)', 'https://github.com/nicholas-fedor/watchtower', APACHE)],
}
for _k in ('phone', 'messages', 'contacts'):
    BUILT_WITH[_k] = BUILT_WITH['talk']
for _a in APPS + [CONNECT]:
    _a['built_with'] = BUILT_WITH.get(_a['slug'], [])
# Plenty Connect: the server is its own code (no outside libraries but Node.js); its phone app uses the shared code
CONNECT['credits'] = [COMMONS]
CONNECT['apk'] = 'plenty-connect'
CONNECT['id'] = 'org.plentysoftware.connect'


def obtainium(a):
    """An Obtainium link for the app. Talk, Phone, Messages and Contacts share one GitHub repo (each release carries all
    four), so theirs says which APK to pick."""
    import json
    import urllib.parse
    if not a.get('apk'):
        return f'https://apps.obtainium.imranr.dev/redirect?r=obtainium://add/{GH}/{a["repo"]}'
    settings = {'apkFilterRegEx': '^' + a['apk'] + '-'}
    if a['slug'] == 'connect':
        # the repo's newest release is often the server (no APK): only the Android app's releases, by their title
        settings.update({'filterReleaseTitlesByRegEx': 'Android app', 'fallbackToOlderReleases': True})
    app = {'id': a['id'], 'url': f'{GH}/{a["repo"]}', 'author': 'Plenty Software', 'name': a['name'],
           'additionalSettings': json.dumps(settings)}
    return 'https://apps.obtainium.imranr.dev/redirect?r=obtainium://app/' + urllib.parse.quote(json.dumps(app, separators=(',', ':')), safe='')
