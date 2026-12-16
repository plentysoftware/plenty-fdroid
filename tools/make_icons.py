#!/usr/bin/env python3
"""Turns the app icons in brand.py into Android adaptive icons (foreground, monochrome and background colour).

    python3 tools/make_icons.py /path/with/the/repos/side/by/side

The icon's tile becomes the adaptive icon's background colour; everything on the tile becomes the foreground,
scaled into the 66 dp circle every launcher shape shows in full. The monochrome layer (themed icons on
Android 13+) is a one-colour outline version, defined in MONO below.
"""
import os
import re
import sys
import xml.etree.ElementTree as ET

sys.path.insert(0, os.path.dirname(__file__))
import brand  # noqa: E402

BASE = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser('~')
SCALE = 0.62          # 120-unit design -> 108 dp canvas: everything fits inside the circle launchers show (72 dp)
OFFSET = 54 - 60 * SCALE

# Where each app's launcher icon lives: (repo, source set, name of its background colour). The Rust apps keep
# their Android shell in <repo>/android/app; an app still on Kotlin has it in <repo>/app. See res_dir().
TARGETS = {
    'talk': ('plenty-talk', 'main', 'talk_icon_background'),
    'phone': ('plenty-talk', 'phone', 'talk_icon_background'),
    'messages': ('plenty-talk', 'messages', 'talk_icon_background'),
    'contacts': ('plenty-talk', 'contacts', 'talk_icon_background'),
    'calendar': ('plenty-calendar', 'main', 'calendar_icon_background'),
    'notes': ('plenty-notes', 'main', 'notes_icon_background'),
    'to-do': ('plenty-to-do', 'main', 'todo_icon_background'),
    'connect': ('plenty-connect', 'main', 'connect_icon_background'),
    'calculator': ('plenty-calculator', 'main', 'calculator_icon_background'),
    'voice-recorder': ('plenty-voice-recorder', 'main', 'recorder_icon_background'),
    'clock': ('plenty-clock', 'main', 'clock_icon_background'),
    'wallet': ('plenty-wallet', 'main', 'wallet_icon_background'),
    'recipes': ('plenty-recipes', 'main', 'recipes_icon_background'),
    'files': ('plenty-files', 'main', 'files_icon_background'),
    'weather': ('plenty-weather', 'main', 'weather_icon_background'),
    'warranty': ('plenty-warranty', 'main', 'warranty_icon_background'),
    'gallery': ('plenty-gallery', 'main', 'gallery_icon_background'),
}

# The Android app module of each layout, Rust first. Connect is the odd one: its Rust phone app is app/android/app
# and its Kotlin app android/app.
RUST_APP, KOTLIN_APP = 'android/app', 'app'
APP_DIRS = {'plenty-connect': ('app/android/app', 'android/app')}


def res_dir(repo, source_set):
    """The res folder to write into, and whether it is a Rust app: the Rust shell when the repo has one, otherwise
    the Kotlin app's, otherwise None."""
    rust, kotlin = APP_DIRS.get(repo, (RUST_APP, KOTLIN_APP))
    for app, is_rust in ((rust, True), (kotlin, False)):
        if os.path.isdir(os.path.join(BASE, repo, app, 'src', 'main')):
            return os.path.join(BASE, repo, app, 'src', source_set, 'res'), is_rust
    return None, False

# Default colours for each app (top bar = icon tile, accent = the icon's highlight). See PlentyTheme.
COLOURS = {
    'talk': ('#13233F', '#17A35B'), 'phone': ('#0E4A4A', '#FFD166'), 'messages': ('#1E4FB3', '#FFB703'),
    'contacts': ('#C0265E', '#FFC23D'), 'calendar': ('#2E2A6B', '#FF6B5B'), 'notes': ('#3D1F5C', '#F2B705'),
    'to-do': ('#2A2823', '#F5C842'), 'connect': ('#0F1F3A', '#0B6E4F'),
    'calculator': ('#B3471D', '#FF8A4C'), 'voice-recorder': ('#8C1D2C', '#FF5A4E'), 'clock': ('#3B4A57', '#FFC23D'),
    'wallet': ('#5C3A21', '#F5B841'),
    'recipes': ('#2E4A2A', '#C2401F'),
    'files': ('#8A5A14', '#1E6B47'),
    'weather': ('#1D5FA6', '#F5B82E'),
    'warranty': ('#A9481F', '#2F5D50'),
    'gallery': ('#2A2F36', '#E0603F'),
    'plants': ('#2D6A45', '#DCEDE1'),
    'camera': ('#000000', '#F5B33A'),
    'budget': ('#6E1F33', '#F2B33D'),
    'mail': ('#0B6E99', '#F5B82E'),
}

H = brand.HANDSET
MONO = {
    'talk': '<path d="M24 34a12 12 0 0 1 12-12h48a12 12 0 0 1 12 12v32a12 12 0 0 1-12 12H58l-18 14V78h-4a12 12 0 0 1-12-12z" '
            'fill="none" stroke="#FFFFFF" stroke-width="7" stroke-linejoin="round"/>'
            f'<g transform="translate(37 26) scale(1.95)"><path d="{H}" fill="#FFFFFF"/></g>',
    'phone': f'<g transform="translate(20 22) scale(3.2)"><path d="{H}" fill="#FFFFFF"/></g>'
             '<path d="M74 28a20 20 0 0 1 18 18M74 40a8 8 0 0 1 6 6" stroke="#FFFFFF" stroke-width="6" '
             'stroke-linecap="round" fill="none"/>',
    'messages': '<path d="M22 36a14 14 0 0 1 14-14h48a14 14 0 0 1 14 14v28a14 14 0 0 1-14 14H52L34 94V78a14 14 0 0 1-12-14z" '
                'fill="none" stroke="#FFFFFF" stroke-width="7" stroke-linejoin="round"/>'
                '<circle cx="44" cy="50" r="6" fill="#FFFFFF"/><circle cx="60" cy="50" r="6" fill="#FFFFFF"/>'
                '<circle cx="76" cy="50" r="6" fill="#FFFFFF"/>',
    'contacts': '<rect x="31" y="23" width="64" height="76" rx="12" fill="none" stroke="#FFFFFF" stroke-width="6"/>'
                '<circle cx="63" cy="50" r="11" fill="#FFFFFF"/><path d="M43 88c3-11 11-17 20-17s17 6 20 17z" fill="#FFFFFF"/>'
                '<rect x="20" y="36" width="12" height="8" rx="4" fill="#FFFFFF"/><rect x="20" y="58" width="12" height="8" rx="4" fill="#FFFFFF"/>'
                '<rect x="20" y="78" width="12" height="8" rx="4" fill="#FFFFFF"/>',
    'calendar': '<rect x="25" y="31" width="70" height="64" rx="12" fill="none" stroke="#FFFFFF" stroke-width="6"/>'
                '<path d="M25 48h70" stroke="#FFFFFF" stroke-width="6"/>'
                '<rect x="38" y="18" width="9" height="20" rx="4.5" fill="#FFFFFF"/><rect x="73" y="18" width="9" height="20" rx="4.5" fill="#FFFFFF"/>'
                '<path d="M51 66l8-5v26" stroke="#FFFFFF" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" fill="none"/>',
    'notes': '<path d="M32 25h38l17 17v50a7 7 0 0 1-7 7H32a7 7 0 0 1-7-7V32a7 7 0 0 1 7-7z" fill="none" stroke="#FFFFFF" '
             'stroke-width="6" stroke-linejoin="round"/><path d="M34 56h30M34 68h24M34 80h16" stroke="#FFFFFF" '
             'stroke-width="6" stroke-linecap="round"/>',
    'to-do': '<path d="M30 27h56a3 3 0 0 1 3 3v39L67 93H30a3 3 0 0 1-3-3V30a3 3 0 0 1 3-3z" fill="none" stroke="#FFFFFF" '
             'stroke-width="6" stroke-linejoin="round"/><path d="M40 58l11 11 22-22" stroke="#FFFFFF" stroke-width="8" '
             'stroke-linecap="round" stroke-linejoin="round" fill="none"/>',
    'calculator': '<rect x="29" y="19" width="62" height="82" rx="12" fill="none" stroke="#FFFFFF" stroke-width="6"/>'
                  '<rect x="38" y="29" width="44" height="16" rx="4" fill="#FFFFFF"/>'
                  + ''.join(f'<circle cx="{x}" cy="{y}" r="5" fill="#FFFFFF"/>' for y in (59, 74, 89) for x in (44, 60, 76)),
    'voice-recorder': '<rect x="46" y="18" width="28" height="52" rx="14" fill="none" stroke="#FFFFFF" stroke-width="6"/>'
                      '<path d="M36 58a24 24 0 0 0 48 0M60 82v14M48 98h24" stroke="#FFFFFF" stroke-width="6" '
                      'stroke-linecap="round" fill="none"/><path d="M22 52v16M98 52v16" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round"/>',
    'clock': '<circle cx="60" cy="64" r="36" fill="none" stroke="#FFFFFF" stroke-width="6"/>'
             '<path d="M60 64L80 53M60 64L46 56M26 34l14-14M94 34L80 20" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round"/>'
             '<circle cx="60" cy="64" r="5" fill="#FFFFFF"/>',
    'wallet': '<g transform="rotate(-14 48 36)"><rect x="24" y="20" width="48" height="32" rx="7" fill="#FFFFFF"/></g>'
              '<g transform="rotate(12 72 36)"><rect x="48" y="20" width="48" height="32" rx="7" fill="#FFFFFF"/></g>'
              '<rect x="20" y="42" width="80" height="56" rx="14" fill="none" stroke="#FFFFFF" stroke-width="6"/>'
              '<rect x="68" y="60" width="36" height="22" rx="11" fill="#FFFFFF"/>',
    'recipes': '<g transform="scale(1.2)"><path d="M16 32q17-7 34 2v42q-17-8-34-2zM84 32q-17-7-34 2v42q17-8 34-2z" fill="none" stroke="#FFFFFF" '
               'stroke-width="4" stroke-linejoin="round"/><path d="M61 46c-2.5-2.5 2.5-5 0-8M67 46c-2.5-2.5 2.5-5 0-8M73 46c-2.5-2.5 2.5-5 0-8" '
               'fill="none" stroke="#FFFFFF" stroke-width="2.6" stroke-linecap="round"/><rect x="55" y="51" width="24" height="5" rx="2.5" fill="#FFFFFF"/>'
               '<path d="M57 56.5h20v5a7.5 7.5 0 0 1-7.5 7.5h-5a7.5 7.5 0 0 1-7.5-7.5z" fill="#FFFFFF"/></g>',
    'files': '<path d="M18 34a8 8 0 0 1 8-8h22l8 8h38a8 8 0 0 1 8 8v46a8 8 0 0 1-8 8H26a8 8 0 0 1-8-8z" fill="none" stroke="#FFFFFF" stroke-width="6" stroke-linejoin="round"/>'
             '<g transform="rotate(7 70 44)"><rect x="50" y="22" width="40" height="44" rx="6" fill="#FFFFFF"/></g>'
             '<path d="M14 52a8 8 0 0 1 8-8h76a8 8 0 0 1 8 8l-3 36a8 8 0 0 1-8 8H25a8 8 0 0 1-8-8z" fill="#FFFFFF"/>',
    'connect': '<path d="M80.5 24.49A41 41 0 0 1 56.43 100.84M39.5 95.51A41 41 0 0 1 63.57 19.16" stroke="#FFFFFF" '
               'stroke-width="6.5" stroke-linecap="round" fill="none"/>'
               '<path d="M50.08 99.78L57.46 108.41L58.25 93.48zM69.92 20.22L62.54 11.59L61.75 26.52z" fill="#FFFFFF" '
               'stroke="#FFFFFF" stroke-width="2" stroke-linejoin="round"/>'
               '<g transform="translate(28.8 29.8) scale(0.52)"><path d="M60 14l36 12v32c0 24-15 40-36 48-21-8-36-24-36-48V26z" '
               'fill="none" stroke="#FFFFFF" stroke-width="8" stroke-linejoin="round"/>'
               '<path d="M60 94V40M60 70L44 54M60 60l16-16M44 54V44M60 80l14-12" stroke="#FFFFFF" stroke-width="6" '
               'stroke-linecap="round" stroke-linejoin="round" fill="none"/><circle cx="60" cy="36" r="7" fill="#FFFFFF"/>'
               '<circle cx="44" cy="40" r="7" fill="#FFFFFF"/><circle cx="78" cy="42" r="7" fill="#FFFFFF"/>'
               '<circle cx="76" cy="66" r="6" fill="#FFFFFF"/></g>',  # no server badge: in one colour it runs into the shield
    'weather': '<circle cx="48" cy="50" r="16" fill="#FFFFFF"/><path d="M48 22v6M48 72v6M20 50h6M28.2 30.2l4.2 4.2M63.6 34.4l4.2-4.2M28.2 69.8l4.2-4.2" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round"/><path d="M46 88.5h36a12.4 12.4 0 0 0 1.6-24.7a17 17 0 0 0-32.4-3.8a13 13 0 0 0-5.2 28.5z" fill="#FFFFFF"/>',
    'warranty': '<g transform="scale(0.75)"><path d="M44 28h64v104l-10-7-11 7-10-7-11 7-11-7-11 7z" fill="none" stroke="#FFFFFF" stroke-width="7" stroke-linejoin="round"/>'
                '<path d="M56 48h40M56 62h28" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round"/>'
                '<path d="M104 78l26 9v18c0 16-11 25-26 30-15-5-26-14-26-30V87z" fill="#FFFFFF"/></g>',
    'gallery': '<g transform="scale(0.75)"><rect x="30" y="34" width="86" height="74" rx="12" fill="none" stroke="#FFFFFF" stroke-width="6" transform="rotate(-10 73 71)"/>'
               '<rect x="42" y="46" width="88" height="76" rx="12" fill="#FFFFFF"/></g>',
}

A = 'http://schemas.android.com/apk/res/android'


def num(v):
    return f'{float(v):g}'


def rect_path(x, y, w, h, rx):
    x, y, w, h, rx = map(float, (x, y, w, h, rx))
    rx = min(rx, w / 2, h / 2)
    if rx == 0:
        return f'M{x:g},{y:g}h{w:g}v{h:g}h{-w:g}z'
    return (f'M{x + rx:g},{y:g}h{w - 2 * rx:g}a{rx:g},{rx:g} 0 0 1 {rx:g},{rx:g}v{h - 2 * rx:g}'
            f'a{rx:g},{rx:g} 0 0 1 {-rx:g},{rx:g}h{-(w - 2 * rx):g}a{rx:g},{rx:g} 0 0 1 {-rx:g},{-rx:g}'
            f'v{-(h - 2 * rx):g}a{rx:g},{rx:g} 0 0 1 {rx:g},{-rx:g}z')


def circle_path(cx, cy, r):
    cx, cy, r = map(float, (cx, cy, r))
    return f'M{cx - r:g},{cy:g}a{r:g},{r:g} 0 1 0 {2 * r:g},0a{r:g},{r:g} 0 1 0 {-2 * r:g},0z'


def colour(c):
    if not c or c == 'none':
        return None
    return '#FF' + c.lstrip('#').upper() if len(c) == 7 else c


def convert(node, out, indent):
    pad = '    ' * indent
    tag = node.tag.split('}')[-1]
    if tag == 'g':
        attrs = []
        t = node.get('transform', '')
        for kind, args in re.findall(r'(translate|scale|rotate)\(([^)]*)\)', t):
            a = [float(v) for v in re.split(r'[ ,]+', args.strip())]
            if kind == 'translate':
                attrs += [f'android:translateX="{a[0]:g}"', f'android:translateY="{a[1] if len(a) > 1 else 0:g}"']
            elif kind == 'scale':
                attrs += [f'android:scaleX="{a[0]:g}"', f'android:scaleY="{a[1] if len(a) > 1 else a[0]:g}"']
            else:
                attrs += [f'android:rotation="{a[0]:g}"']
                if len(a) == 3:
                    attrs += [f'android:pivotX="{a[1]:g}"', f'android:pivotY="{a[2]:g}"']
        out.append(f'{pad}<group {" ".join(attrs)}>')
        for child in node:
            convert(child, out, indent + 1)
        out.append(f'{pad}</group>')
        return
    if tag == 'path':
        d = node.get('d')
    elif tag == 'rect':
        d = rect_path(node.get('x', 0), node.get('y', 0), node.get('width'), node.get('height'), node.get('rx', 0))
    elif tag == 'circle':
        d = circle_path(node.get('cx'), node.get('cy'), node.get('r'))
    else:
        return
    attrs = [f'android:pathData="{d}"']
    fill = colour(node.get('fill', '#000000'))
    if fill:
        attrs.append(f'android:fillColor="{fill}"')
    stroke = colour(node.get('stroke'))
    if stroke:
        attrs += [f'android:strokeColor="{stroke}"', f'android:strokeWidth="{num(node.get("stroke-width", 1))}"']
        if node.get('stroke-linecap'):
            attrs.append(f'android:strokeLineCap="{node.get("stroke-linecap")}"')
        if node.get('stroke-linejoin'):
            attrs.append(f'android:strokeLineJoin="{node.get("stroke-linejoin")}"')
    if node.get('fill-opacity'):
        attrs.append(f'android:fillAlpha="{node.get("fill-opacity")}"')
    out.append(f'{pad}<path {" ".join(attrs)} />')


def vector(inner_svg, comment):
    root = ET.fromstring(f'<svg xmlns="http://www.w3.org/2000/svg">{inner_svg}</svg>')
    out = ['<?xml version="1.0" encoding="utf-8"?>', f'<!-- {comment} Written by plenty-fdroid/tools/make_icons.py. -->',
           f'<vector xmlns:android="{A}"', '    android:width="108dp"', '    android:height="108dp"',
           '    android:viewportWidth="108"', '    android:viewportHeight="108">',
           f'    <group android:translateX="{OFFSET:g}" android:translateY="{OFFSET:g}" android:scaleX="{SCALE:g}" '
           f'android:scaleY="{SCALE:g}">']
    for child in root:
        convert(child, out, 2)
    out += ['    </group>', '</vector>', '']
    return '\n'.join(out)


def split_tile(svg_inner):
    """The first <rect> of the design is the tile: returns (tile colour, the rest)."""
    m = re.match(r'<rect width="120" height="120" rx="30" fill="(#[0-9A-Fa-f]{6})"/>', svg_inner)
    return m.group(1), svg_inner[m.end():]


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w') as f:
        f.write(text)


def colour_file(values_dir, name):
    """The values file that already defines <color name=...>, if any (Rust apps keep theirs in e.g. values/calc.xml)."""
    if os.path.isdir(values_dir):
        for f in sorted(os.listdir(values_dir)):
            path = os.path.join(values_dir, f)
            if f.endswith('.xml') and f'<color name="{name}">' in open(path).read():
                return path
    return None


def set_colour(values_dir, name, value, create=True):
    """Sets <color name=...> where the app defines it; otherwise, if create, adds it to plenty_app_colours.xml
    (creating the file as needed). Never defines a colour twice."""
    value = '#FF' + value.lstrip('#').upper()
    values_file = colour_file(values_dir, name)
    if values_file:
        text = re.sub(rf'(<color name="{name}">)[^<]*(</color>)', rf'\g<1>{value}\g<2>', open(values_file).read())
    elif not create:
        return
    else:
        values_file = os.path.join(values_dir, 'plenty_app_colours.xml')
        if os.path.exists(values_file):
            text = open(values_file).read().replace('</resources>', f'    <color name="{name}">{value}</color>\n</resources>')
        else:
            text = f'<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <color name="{name}">{value}</color>\n</resources>\n'
    write(values_file, text)


def main():
    for slug, (repo, source_set, bg_name) in TARGETS.items():
        res, is_rust = res_dir(repo, source_set)
        if not res:
            print('skip', slug)
            continue
        tile, rest = split_tile(brand.ICONS[slug]())
        name = slug.replace('-', ' ').title().replace('To Do', 'To Do')
        write(os.path.join(res, 'drawable', 'ic_launcher_foreground.xml'), vector(rest, f'Plenty {name} app icon.'))
        write(os.path.join(res, 'drawable', 'ic_launcher_monochrome.xml'),
              vector(MONO[slug], f'Plenty {name} themed (one-colour) icon.'))
        bar, accent = COLOURS[slug]
        values = os.path.join(res, 'values')
        set_colour(values, bg_name, tile)
        # The Kotlin apps' PlentyTheme reads the default bar and accent; a Rust app has them only where it uses them.
        set_colour(values, 'plenty_default_bar', bar, create=not is_rust)
        set_colour(values, 'plenty_default_accent', accent, create=not is_rust)
        print('icon', slug, tile, os.path.relpath(res, BASE))


if __name__ == '__main__':
    main()
