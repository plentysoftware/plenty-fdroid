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
    """Plenty Connect, the household server: a house with a sync ring, in the brand colours."""
    return (tile(NAVY) + '<path d="M34 60L60 38l26 22v26a6 6 0 0 1-6 6H40a6 6 0 0 1-6-6z" fill="#FFFFFF"/>'
            '<rect x="53" y="66" width="14" height="26" rx="3" fill="' + GREEN + '"/>'
            '<path d="M24 52A38 38 0 0 1 92 32M96 68A38 38 0 0 1 28 88" stroke="' + MINT + '" stroke-width="6" '
            'stroke-linecap="round" fill="none"/><path d="M92 20v13H79M28 100V87h13" stroke="' + MINT + '" '
            'stroke-width="6" stroke-linecap="round" stroke-linejoin="round" fill="none"/>')


ICONS = {'talk': talk, 'phone': phone, 'messages': messages, 'contacts': contacts, 'calendar': calendar,
         'notes': notes, 'to-do': todo, 'connect': connect}
