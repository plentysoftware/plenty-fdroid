"""The Plenty Apps logo and app icons, as SVG. One place for every shape and colour, used by make_site.py."""

NAVY = '#0F1F3A'
GREEN = '#0B6E4F'
MINT = '#3DDC97'
LIGHT = '#F3F6F4'
WHITE = '#FFFFFF'

SHIELD = 'M60 14l36 12v32c0 24-15 40-36 48-21-8-36-24-36-48V26z'
CANOPY = 'M24 26l36-12 36 12v30c-6 7-12 7-18 0-6 7-12 7-18 0-6 7-12 7-18 0-6 7-12 7-18 0z'
HANDSET = ('M6.62 10.79c1.44 2.83 3.76 5.14 6.59 6.59l2.2-2.2c.27-.27.67-.36 1.02-.24 1.12.37 2.33.57 3.57.57.55 0 1 '
           '.45 1 1V20c0 .55-.45 1-1 1-9.39 0-17-7.61-17-17 0-.55.45-1 1-1h3.5c.55 0 1 .45 1 1 0 1.25.2 2.45.57 3.57.11'
           '.35.03.74-.25 1.02l-2.2 2.2z')


def tile(colour):
    return f'<rect width="120" height="120" rx="30" fill="{colour}"/>'


def shield_tree(top=GREEN, bottom=NAVY, tree=WHITE):
    """The Plenty Apps mark: a branching tree on a shield whose top is the canopy."""
    return (f'<path d="{SHIELD}" fill="{bottom}"/><path d="{CANOPY}" fill="{top}"/>'
            f'<path d="M60 94V40M60 70L44 54M60 60l16-16M44 54V44M60 80l14-12" stroke="{tree}" stroke-width="6" '
            'stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
            f'<circle cx="60" cy="36" r="7" fill="{tree}"/><circle cx="44" cy="40" r="7" fill="{tree}"/>'
            f'<circle cx="78" cy="42" r="7" fill="{tree}"/><circle cx="76" cy="66" r="6" fill="{tree}"/>')


def svg(inner, size=None, label='', view='0 0 120 120'):
    s = f' width="{size}" height="{size}"' if size else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{view}"{s} role="img" aria-label="{label}">'
            f'<title>{label}</title>{inner}</svg>')


# ---- the Plenty Apps logo --------------------------------------------------------------------------------
def logo_icon():          # the chosen one: light tile, evergreen canopy over navy, white tree
    return tile(LIGHT) + shield_tree()


def logo_mark():          # the shield on its own, for headers and the wordmark
    return shield_tree()


def logo_mark_mono(c=WHITE, cut=NAVY):
    return shield_tree(c, c, cut)


# ---- app icons --------------------------------------------------------------------------------------------
def talk():
    return (tile('#13233F') + '<path d="M24 34a12 12 0 0 1 12-12h48a12 12 0 0 1 12 12v32a12 12 0 0 1-12 12H58l-18 '
            '14V78h-4a12 12 0 0 1-12-12z" fill="#FFFFFF"/>'
            f'<g transform="translate(37 26) scale(1.95)"><path d="{HANDSET}" fill="#17A35B"/></g>')


def phone():
    return (tile('#0E4A4A') + f'<g transform="translate(20 22) scale(3.2)"><path d="{HANDSET}" fill="#FFD166"/></g>'
            '<path d="M74 28a20 20 0 0 1 18 18M74 40a8 8 0 0 1 6 6" stroke="#FFFFFF" stroke-width="6" '
            'stroke-linecap="round" fill="none"/>')


def messages():
    return (tile('#1E4FB3') + '<path d="M22 36a14 14 0 0 1 14-14h48a14 14 0 0 1 14 14v28a14 14 0 0 1-14 14H52L34 '
            '94V78a14 14 0 0 1-12-14z" fill="#FFFFFF"/><circle cx="44" cy="50" r="6" fill="#FFB703"/>'
            '<circle cx="60" cy="50" r="6" fill="#FFB703"/><circle cx="76" cy="50" r="6" fill="#FFB703"/>')


def contacts():
    return (tile('#C0265E') + '<rect x="28" y="20" width="70" height="82" rx="14" fill="#FFFFFF"/>'
            '<circle cx="63" cy="50" r="13" fill="#13233F"/><path d="M40 90c3-13 12-20 23-20s20 7 23 20z" '
            'fill="#13233F"/><rect x="20" y="34" width="14" height="10" rx="5" fill="#FFC23D"/>'
            '<rect x="20" y="56" width="14" height="10" rx="5" fill="#FFC23D"/>'
            '<rect x="20" y="78" width="14" height="10" rx="5" fill="#FFC23D"/>')


def calendar():
    return (tile('#2E2A6B') + '<rect x="22" y="28" width="76" height="70" rx="14" fill="#FFF7EC"/>'
            '<path d="M22 42a14 14 0 0 1 14-14h48a14 14 0 0 1 14 14v8H22z" fill="#FF6B5B"/>'
            '<rect x="38" y="18" width="9" height="20" rx="4.5" fill="#FFF7EC"/>'
            '<rect x="73" y="18" width="9" height="20" rx="4.5" fill="#FFF7EC"/>'
            '<path d="M51 66l8-5v26" stroke="#2E2A6B" stroke-width="7" stroke-linecap="round" '
            'stroke-linejoin="round" fill="none"/><circle cx="83" cy="80" r="6" fill="#FFC23D"/>')


def notes():
    return (tile('#3D1F5C') + '<path d="M32 22h40l18 18v52a10 10 0 0 1-10 10H32a10 10 0 0 1-10-10V32a10 10 0 0 1 '
            '10-10z" fill="#FFF6D8"/><path d="M72 22v18h18" fill="#EEDDA6"/><path d="M34 54h34M34 66h28M34 78h18" '
            'stroke="#3D1F5C" stroke-width="6" stroke-linecap="round"/><g transform="rotate(40 84 76)">'
            '<rect x="78" y="44" width="12" height="8" rx="3" fill="#FF8FB1"/><rect x="78" y="50" width="12" '
            'height="38" fill="#F2B705"/><path d="M78 88h12l-6 11z" fill="#3D1F5C"/></g>')


def todo():
    return (tile('#2A2823') + '<path d="M30 24h56a6 6 0 0 1 6 6v40L68 96H30a6 6 0 0 1-6-6V30a6 6 0 0 1 6-6z" '
            'fill="#F5C842"/><path d="M92 70L68 96V76a6 6 0 0 1 6-6z" fill="#D9A92A"/><path d="M40 58l11 11 22-22" '
            'stroke="#2A2823" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" fill="none"/>')


def connect():
    """Plenty Connect, the household server: the Plenty shield and tree with the sync arrows round it, and a gold
    server badge (the redesign's icon, Designs/Plenty Connect.svg; its design lives in tools/connect-icon.svg)."""
    src = open(__import__('os').path.join(__import__('os').path.dirname(__file__), 'connect-icon.svg')).read()
    return src.split('</title>', 1)[1].rsplit('</svg>', 1)[0]


def calculator():
    return (tile('#B3471D') + '<rect x="26" y="16" width="68" height="88" rx="14" fill="#FFF4E6"/><rect x="34" y="25" width="52" height="20" rx="6" fill="#3A2A1F"/><path d="M71 35h9" stroke="#FFC23D" stroke-width="5" stroke-linecap="round"/><rect x="34" y="52" width="14" height="12" rx="4" fill="#F2D3BE"/><rect x="53" y="52" width="14" height="12" rx="4" fill="#F2D3BE"/><rect x="72" y="52" width="14" height="12" rx="4" fill="#FF8A4C"/><rect x="34" y="69" width="14" height="12" rx="4" fill="#F2D3BE"/><rect x="53" y="69" width="14" height="12" rx="4" fill="#F2D3BE"/><rect x="72" y="69" width="14" height="12" rx="4" fill="#FF8A4C"/><rect x="34" y="86" width="33" height="10" rx="4" fill="#F2D3BE"/><rect x="72" y="86" width="14" height="10" rx="4" fill="#3A2A1F"/>')


def recorder():
    return (tile('#8C1D2C') + '<path d="M18 60h6M28 50v20M36 42v36M84 42v36M92 50v20M96 60h6" stroke="#FF9AA6" stroke-width="5" stroke-linecap="round"/><rect x="46" y="18" width="28" height="52" rx="14" fill="#FFF1EC"/><path d="M52 34h16M52 44h16M52 54h16" stroke="#E8C9C3" stroke-width="3" stroke-linecap="round"/><path d="M38 58a22 22 0 0 0 44 0" stroke="#FFF1EC" stroke-width="7" stroke-linecap="round" fill="none"/><path d="M60 80v14M48 98h24" stroke="#FFF1EC" stroke-width="7" stroke-linecap="round"/><circle cx="84" cy="24" r="7" fill="#FF5A4E"/>')


def clock():
    return (tile('#3B4A57') + '<path d="M26 34l14-14M94 34L80 20" stroke="#FFC23D" stroke-width="8" stroke-linecap="round"/><circle cx="60" cy="64" r="38" fill="#FFF8EC"/><circle cx="60" cy="64" r="38" fill="none" stroke="#FFC23D" stroke-width="5"/><path d="M60 34v4M60 90v4M30 64h4M86 64h4" stroke="#3B4A57" stroke-width="4" stroke-linecap="round"/><path d="M60 64L82 52" stroke="#3B4A57" stroke-width="6" stroke-linecap="round"/><path d="M60 64L45 55" stroke="#FF6B5B" stroke-width="7" stroke-linecap="round"/><circle cx="60" cy="64" r="5" fill="#3B4A57"/><path d="M44 100l-5 8M76 100l5 8" stroke="#FFF8EC" stroke-width="6" stroke-linecap="round"/>')


def wallet():
    return (tile('#5C3A21') + '<g transform="rotate(-14 48 36)"><rect x="24" y="20" width="48" height="32" rx="7" fill="#2F7D4A"/></g>'
            '<g transform="rotate(-2 60 30)"><rect x="36" y="14" width="48" height="32" rx="7" fill="#1F5FAF"/></g>'
            '<g transform="rotate(12 72 36)"><rect x="48" y="20" width="48" height="32" rx="7" fill="#E2513B"/></g>'
            '<rect x="20" y="40" width="80" height="58" rx="14" fill="#F5E6D3"/><path d="M20 54h80" stroke="#E3CDB3" stroke-width="3"/>'
            '<rect x="66" y="60" width="40" height="24" rx="12" fill="#F5B841"/><circle cx="80" cy="72" r="5" fill="#5C3A21"/>'
            '<path d="M28 88h26" stroke="#C9AE90" stroke-width="3" stroke-linecap="round" stroke-dasharray="4 4"/>')


def music():
    # the "Classic label" icon, drawn on a 108 grid: a square sleeve with equaliser bars in front of a record
    inner = ('<circle cx="73" cy="54" r="24" fill="#0A0F1F"/>'
             + ''.join(f'<circle cx="73" cy="54" r="{r}" fill="none" stroke="#FFFFFF" stroke-opacity=".12"/>' for r in (21, 18, 15))
             + '<path d="M83.2 35.6A21 21 0 0 1 92 45.1" fill="none" stroke="#FFFFFF" stroke-opacity=".35" stroke-width="2" stroke-linecap="round"/>'
             '<circle cx="73" cy="54" r="11" fill="#FACC15"/><circle cx="73" cy="54" r="1.8" fill="#0A0F1F"/>'
             '<rect x="11" y="30" width="48" height="48" rx="8" fill="#FFFFFF"/>'
             '<rect x="18" y="56" width="6" height="14" rx="3" fill="#1D4ED8"/><rect x="27" y="46" width="6" height="24" rx="3" fill="#1D4ED8"/>'
             '<rect x="36" y="38" width="6" height="32" rx="3" fill="#FACC15"/><rect x="45" y="51" width="6" height="19" rx="3" fill="#1D4ED8"/>')
    return tile('#1D4ED8') + f'<g transform="scale({120 / 108:.5f})">{inner}</g>'


def recipes():
    """An open cookbook with a steaming pot on its page (drawn at 100 units, scaled to the 120 tile)."""
    return (tile('#2E4A2A') + '<g transform="scale(1.2)">'
            '<path d="M16 32q17-7 34 2v42q-17-8-34-2z" fill="#F3E9D2"/>'
            '<path d="M84 32q-17-7-34 2v42q17-8 34-2z" fill="#FFFFFF"/>'
            '<path d="M23 44h20M23 51h20M23 58h14" fill="none" stroke="#B9AF95" stroke-width="3" stroke-linecap="round"/>'
            '<path d="M61 47c-2.5-2.5 2.5-5 0-8M67 47c-2.5-2.5 2.5-5 0-8M73 47c-2.5-2.5 2.5-5 0-8" fill="none" stroke="#5E9A4E" stroke-width="2.4" stroke-linecap="round"/>'
            '<rect x="64.5" y="49" width="5" height="3.5" rx="1.5" fill="#9A3016"/>'
            '<rect x="55" y="52" width="24" height="4.5" rx="2.2" fill="#E8704C"/>'
            '<rect x="52" y="58" width="5" height="3.5" rx="1.7" fill="#C2401F"/>'
            '<rect x="77" y="58" width="5" height="3.5" rx="1.7" fill="#C2401F"/>'
            '<path d="M57 56.5h20v5a7.5 7.5 0 0 1-7.5 7.5h-5a7.5 7.5 0 0 1-7.5-7.5z" fill="#C2401F"/>'
            '</g>')
def files():
    return (tile('#8A5A14') + '<path d="M18 34a8 8 0 0 1 8-8h22l8 8h38a8 8 0 0 1 8 8v46a8 8 0 0 1-8 8H26a8 8 0 0 1-8-8z" fill="#E7B865"/>'
            '<g transform="rotate(-8 52 46)"><rect x="30" y="24" width="44" height="44" rx="6" fill="#FFFFFF"/>'
            '<path d="M38 36h26M38 45h20" stroke="#C9BFAE" stroke-width="4" stroke-linecap="round" fill="none"/></g>'
            '<g transform="rotate(7 70 44)"><rect x="50" y="22" width="40" height="44" rx="6" fill="#2F7D4A"/>'
            '<path d="M58 34h22" stroke="#9FD5B3" stroke-width="4" stroke-linecap="round" fill="none"/></g>'
            '<path d="M14 52a8 8 0 0 1 8-8h76a8 8 0 0 1 8 8l-3 36a8 8 0 0 1-8 8H25a8 8 0 0 1-8-8z" fill="#FCEBC8"/>')


def breathe(design, scale=0.9):
    """An app icon with a little more room round its picture, so nothing touches the tile's edge."""
    m = __import__('re').match(r'(<rect width="120" height="120" rx="30" fill="#[0-9A-Fa-f]{6}"/>)(.*)', design, __import__('re').S)
    if not m:
        return design
    return m.group(1) + f'<g transform="translate({60 - 60 * scale:g} {60 - 60 * scale:g}) scale({scale})">{m.group(2)}</g>'


def weather():
    """A textured sun behind a layered cloud: Plenty Weather."""
    rays = ''.join(f'<path d="M{48+20*__import__("math").cos(a):.1f} {50+20*__import__("math").sin(a):.1f}L{48+27*__import__("math").cos(a):.1f} {50+27*__import__("math").sin(a):.1f}" stroke="#F5B82E" stroke-width="5" stroke-linecap="round"/>'
                   for a in [i * 0.7853981634 for i in (0, 4, 5, 6, 7, 1, 3)])
    return (tile('#1D5FA6') + rays +
            '<circle cx="48" cy="50" r="16.5" fill="#E09A12"/><circle cx="48" cy="50" r="14.5" fill="#F5B82E"/>'
            '<path d="M42 43a7 7 0 1 1 0 9a8 8 0 0 0 0-9z" fill="#FFD978"/>'
            '<path d="M46 92h36a13.5 13.5 0 0 0 1.7-26.9a18 18 0 0 0-34.4-4a14 14 0 0 0-3.3 30.9z" fill="#B9CADD"/>'
            '<path d="M46 88.5h36a12.4 12.4 0 0 0 1.6-24.7a17 17 0 0 0-32.4-3.8a13 13 0 0 0-5.2 28.5z" fill="#FFFFFF"/>'
            '<path d="M53 64.5a13.5 13.5 0 0 1 23.5-4a11.5 11.5 0 0 0-23.5 4z" fill="#E4EEF8"/>')


def warranty():
    """A receipt with a green shield and a tick on rust: Plenty Warranty."""
    return (tile('#A9481F') + '<g transform="scale(0.75)">'
            '<path d="M44 28h64v104l-10-7-11 7-10-7-11 7-11-7-11 7z" fill="#FFF6EE"/>'
            '<g stroke="#D9B8A4" stroke-width="5" stroke-linecap="round"><path d="M56 48h40M56 62h40M56 76h22"/></g>'
            '<path d="M104 78l26 9v18c0 16-11 25-26 30-15-5-26-14-26-30V87z" fill="#2F5D50" stroke="#A9481F" stroke-width="4"/>'
            '<path d="M93 106l8 8 15-16" fill="none" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
            '</g>')


def gallery():
    """A stack of photos (a landscape on top, with hills and a gold sun) on charcoal: Plenty Gallery."""
    return (tile('#2A2F36') + '<g transform="scale(0.75)">'
            '<rect x="30" y="34" width="86" height="74" rx="12" fill="#E0603F" transform="rotate(-12 73 71)"/>'
            '<rect x="36" y="38" width="86" height="74" rx="12" fill="#7FA3B8" transform="rotate(-5 79 75)"/>'
            '<rect x="42" y="46" width="88" height="76" rx="12" fill="#F5F4F2"/>'
            '<rect x="48" y="52" width="76" height="64" rx="8" fill="#A6C2D6"/>'
            '<circle cx="106" cy="68" r="8" fill="#F5B82E"/>'
            '<path d="M48 104l20-22 14 14 10-10 32 28v2H56a8 8 0 0 1-8-8z" fill="#5E7D5A"/>'
            '<path d="M68 82l14 14-18 20H48v-12z" fill="#7FA36F"/>'
            '</g>')


def mail():
    """A white envelope sealed with a gold wax seal, a paper plane pressed into it: Plenty Mail."""
    return (tile('#0B6E99') + '<g transform="scale(0.75)">'
            '<rect x="24" y="42" width="112" height="78" rx="14" fill="#FFFFFF"/>'
            '<path d="M33 54l47 34 47-34" fill="none" stroke="#B7D6E5" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
            '<path d="M80 66l7 6 9-1 2 9 7 6-6 7 1 9-9 2-6 7-7-6-9 1-2-9-7-6 6-7-1-9 9-2z" fill="#F5B82E"/>'
            '<circle cx="80" cy="88" r="15" fill="none" stroke="#D99A14" stroke-width="2"/>'
            '<path d="M92 78 68 88l9 3 3 9z" fill="#0B6E99"/>'
            '<path d="M92 78 77 91" stroke="#F5B82E" stroke-width="1.5"/>'
            '</g>')


def plants():
    """A green leaf over a circle: Plenty Plants (its design lives in plenty-plants/docs/icon.svg)."""
    src = open(__import__('os').path.join(__import__('os').path.dirname(__file__), 'plants-icon.svg')).read()
    return src.split('</title>', 1)[1].rsplit('</svg>', 1)[0]


def camera():
    """A true-black tile with a pastel shutter (its design lives in plenty-camera/docs/icon.svg)."""
    src = open(__import__('os').path.join(__import__('os').path.dirname(__file__), 'camera-icon.svg')).read()
    return src.split('</title>', 1)[1].rsplit('</svg>', 1)[0]


def budget():
    """The braided-stem money tree in a pot with a coin (its design lives in plenty-budget/docs/icon.svg)."""
    src = open(__import__('os').path.join(__import__('os').path.dirname(__file__), 'budget-icon.svg')).read()
    # drawn on a 512 square: scaled to the 120-unit design every other icon uses
    return '<g transform="scale(0.234375)">' + src.split('</title>', 1)[1].rsplit('</svg>', 1)[0] + '</g>'


def bookmarks():
    """Three ribbons with a globe, an open book and a link, on teal (its design lives in plenty-bookmarks/docs/icon.svg)."""
    src = open(__import__('os').path.join(__import__('os').path.dirname(__file__), 'bookmarks-icon.svg')).read()
    return src.split('</title>', 1)[1].rsplit('</svg>', 1)[0]


def price_tracker():
    """A price tag with a falling arrow and a bell, on teal (its design lives in plenty-price-tracker/docs/icon.svg)."""
    src = open(__import__('os').path.join(__import__('os').path.dirname(__file__), 'price-tracker-icon.svg')).read()
    return src.split('</title>', 1)[1].rsplit('</svg>', 1)[0]


def _design(file, units):
    """An app's own icon design (kept in tools/, from its repo's docs/designs/), scaled to the 120-unit square."""
    import os
    import re
    src = open(os.path.join(os.path.dirname(__file__), file)).read()
    inner = re.sub(r'^.*?<svg[^>]*>', '', src, count=1, flags=re.S).rsplit('</svg>', 1)[0]
    inner = re.sub(r'<title>.*?</title>', '', inner, flags=re.S)
    return inner if units == 120 else f'<g transform="scale({120 / units:.7f})">' + inner + '</g>'


def health():
    """A goal ring round three rising bars and a figure, on green (its design lives in plenty-health/docs/designs/Plenty Health.svg)."""
    return _design('health-icon.svg', 120)


def find():
    """A map pin over ripples, on navy (its design lives in plenty-find/docs/icon.svg)."""
    return _design('find-icon.svg', 150)


def code_scanner():
    """A code in a viewfinder's corners, on violet (its design lives in plenty-code-scanner/docs/designs/)."""
    return _design('code-scanner-icon.svg', 148)


def news():
    """Paper and a cuppa on slate (its design lives in plenty-news/docs/designs/Plenty News.svg)."""
    return _design('news-icon.svg', 150)


ICONS = {'talk': talk, 'phone': phone, 'messages': messages, 'contacts': contacts, 'calendar': calendar,
         'notes': notes, 'to-do': todo, 'connect': connect,
         'calculator': calculator, 'voice-recorder': recorder, 'clock': clock, 'wallet': wallet, 'music': music,
         'recipes': recipes, 'files': files, 'weather': weather, 'warranty': warranty, 'gallery': gallery, 'mail': mail, 'plants': plants, 'camera': camera, 'budget': budget,
         'bookmarks': bookmarks, 'price-tracker': price_tracker, 'health': health, 'code-scanner': code_scanner, 'news': news, 'find': find}
