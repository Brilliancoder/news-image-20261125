"""Build-time renderer for entry.png (make.fun news-image-20261125).

Needs Pillow and the Noto fonts; run `python3 build.py`. main.py only copies the result.
Every story below was checked against reporting dated 25 Nov 2026 (see README.md).
"""
from PIL import Image, ImageDraw, ImageFont

S = 2  # supersample factor
W = H = 1024
NOTO = '/usr/share/fonts/truetype/noto/'

PAPER, CARD, INK, GREY = '#f3efe6', '#fffefa', '#141414', '#4a4a4a'
NAVY, GOLD = '#0f2240', '#f2a93b'
TAG = {  # category colours, also used for map pins
    'conflict': '#c0392b', 'politics': '#2b5797', 'business': '#1e8449',
    'science': '#138d9c', 'sport': '#d35400', 'society': '#8e6c1a',
}

_fonts = {}


def sans(weight, px):
    key = (weight, px)
    if key not in _fonts:
        name = 'NotoSans-Condensed' + ('' if weight == 'Regular' else weight) + '.ttf'
        _fonts[key] = ImageFont.truetype(NOTO + name, round(px * S))
    return _fonts[key]


def serif(px):
    return ImageFont.truetype(NOTO + 'NotoSerif-CondensedBlack.ttf', round(px * S))


img = Image.new('RGB', (W * S, H * S), PAPER)
d = ImageDraw.Draw(img, 'RGBA')


def sc(pts):
    return [(x * S, y * S) for x, y in pts]


def rect(x0, y0, x1, y1, fill=None, outline=None, width=1, r=0):
    d.rounded_rectangle([x0 * S, y0 * S, x1 * S, y1 * S], radius=r * S, fill=fill,
                        outline=outline, width=round(width * S))


def circle(x, y, r, fill=None, outline=None, width=1):
    d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=fill,
              outline=outline, width=round(width * S))


def poly(pts, fill, outline=None):
    d.polygon(sc(pts), fill=fill, outline=outline)


def line(pts, fill, width):
    d.line(sc(pts), fill=fill, width=round(width * S), joint='curve')


def text(x, y, s, font, fill=INK, anchor='la'):
    d.text((x * S, y * S), s, font=font, fill=fill, anchor=anchor)


def tw(s, font):
    return d.textlength(s, font=font) / S


def wrap(s, font, width):
    lines, cur = [], ''
    for word in s.split():
        trial = (cur + ' ' + word).strip()
        if tw(trial, font) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    return lines + [cur]


def block(x, y, s, weight, px, width, max_lines, fill=INK, lead=1.18):
    """Draw wrapped text, shrinking the size until it fits max_lines; returns the bottom y."""
    while True:
        f = sans(weight, px)
        lines = wrap(s, f, width)
        if len(lines) <= max_lines or px <= 9:
            break
        px -= 0.5
    assert len(lines) <= max_lines, s  # never silently drop text
    for i, ln in enumerate(lines):
        text(x, y + i * px * lead, ln, f, fill)
    return y + len(lines) * px * lead


# ---------------------------------------------------------------- stories
# (number, tag, kicker, headline, deck, lon, lat)
HEROES = [
    (1, 'business', 'USA · WORLD TRADE', 'Trump unveils new tariffs on 14 partners',
     'USTR proposes 20% on China (up to 40%), 15% on EU, up to 35% on Vietnam; could start in January.',
     -77, 38.9),
    (2, 'conflict', 'SAUDI ARABIA · YEMEN', 'Houthis claim hit on Ras Tanura refinery',
     'Saudi-led coalition says it downed 4 drones; satellite images show thick smoke at the kingdom\'s largest refinery.',
     50.1, 26.6),
    (3, 'society', 'EGYPT', 'Cairo tanker inferno kills 31',
     'Fuel tanker overturns and explodes on the Ring Road in Giza at rush hour; over 20 hurt, more than 20 cars burned.',
     31.2, 30.1),
    (4, 'science', 'CHINA · PAKISTAN · SPACE', 'Shenzhou-24 docks with a Pakistani aboard',
     'Muhammad Zeeshan Ali becomes the first Pakistani in orbit and first foreign astronaut on Tiangong.',
     100.3, 40.9),
]

GRID = [
    (5, 'business', 'USA · MARKETS', 'Nasdaq plunges 4%+, then recovers',
     'AI sell-off, tariffs and hot core inflation (3.3%); index closes only 0.6% down.', -74, 40.7),
    (6, 'conflict', 'IRAN · HORMUZ', 'Iran says 2 tankers hit mines',
     'IRGC claim, not independently verified: ships on an "unauthorised route" caught fire.', 56.3, 26.5),
    (7, 'politics', 'USA · NATO · RUSSIA', 'Trump, Rutte warn Russia',
     'Joint statement after Mar-a-Lago talks: Moscow must not widen the Ukraine war.', -80, 26.7),
    (8, 'conflict', 'RUSSIA · UKRAINE', 'Leak: 490,334+ Russian troops dead',
     'BBC: at least that many killed since 2022, per hacked Rosstat records; Rosstat denies leak.', 37.6, 55.8),
    (9, 'conflict', 'LIBYA · UKRAINE', 'Haftar\'s army vows revenge on Kyiv',
     '2 Libyan officers die after Ukraine\'s sea-drone strike on a Russian warship at Benghazi.', 20.1, 32.1),
    (10, 'politics', 'RUSSIA', 'Murmansk governor jailed',
     'Court holds Andrei Chibis over 1bn-rouble embezzlement case; Putin removes him.', 33.1, 68.9),
    (11, 'conflict', 'GAZA', 'Strike kills Hamas officer, family',
     'Israeli strike in Beach refugee camp kills him, his wife and 2 children.', 34.45, 31.5),
    (12, 'politics', 'IRAQ', 'Court backs Baghdad over Kurd oil',
     'Top court: federal troops may secure Kurdistan borders; oil ministry can audit fields.', 44, 36.2),
    (13, 'conflict', 'SUDAN', 'RSF drones kill 19 in Blue Nile',
     'Overnight strikes on Damazin and Roseires kill civilians, incl. 6 women.', 34.4, 11.8),
    (14, 'politics', 'SOUTH AFRICA', 'Court voids Phala Phala report',
     'Ramaphosa win: impeachment steps set aside; opposition parties plan appeal.', 18.4, -33.9),
    (15, 'business', 'BANGLADESH', 'Garment pay up 36% to Tk17,000',
     'Wage board votes 4-2; some unions reject it, factories shut amid protests.', 90.4, 23.8),
    (16, 'society', 'GREECE', 'General strike over cost of living',
     'Ferries halted, 15 airports idle, metro cut; thousands march in Athens.', 23.7, 38),
    (17, 'business', 'EU · UK', 'Fragrance cartel fined €472m',
     'Givaudan, Firmenich, IFF fined by EU; UK adds about £85m.', 4.4, 50.8),
    (18, 'politics', 'SOLOMON IS. · AUSTRALIA', 'Australia new security partner',
     'Solomon Islands signs treaty, letting 2022 China pact lapse.', 160, -9.4),
    (19, 'politics', 'CAMBODIA · CHINA', 'Biggest Golden Dragon drills',
     'About 2,900 troops, incl. 1,300 Chinese, at Ream naval base till Dec 9.', 103.5, 10.6),
    (20, 'politics', 'USA · MEDIA', 'Judge shields ABC from FCC',
     'Blocks early licence review of 8 Disney stations: "This is not a close case."', -77, 38.9),
    (21, 'society', 'USA · SPAIN', 'Abrego Garcia lands in Spain',
     'Wrongly deported Salvadoran leaves US after 2-year fight against removal.', -3.7, 40.4),
    (22, 'society', 'USA · WEATHER', 'Macy\'s parade moved to Saturday',
     'First weather delay in its history: coastal storm, states of emergency in NY, NJ.', -74, 40.7),
    (23, 'society', 'PERU', 'Swells keep ~95 ports shut',
     'Navy blames El Niño-linked waves; warning extended to Nov 29.', -77, -12),
    (24, 'sport', 'FOOTBALL · EUROPE', 'Roma end PSG\'s perfect run',
     'Champions League: PSG 2-2 Roma, Lille 2-1 Bayern, Brugge 0-3 Liverpool.', 2.35, 48.86),
]

NUMBERS = [
    ('31', 'killed in Cairo tanker fire'),
    ('20%', 'proposed new US tariff on China'),
    ('Tk17,000', 'new Bangladesh garment wage'),
    ('490,334+', 'Russian war dead, BBC leak'),
    ('€472m', 'EU fragrance cartel fines'),
]

# ---------------------------------------------------------------- header
rect(0, 0, W, 98, fill=NAVY)
rect(0, 98, W, 103, fill=GOLD)
text(24, 15, 'WORLD NEWS IN ONE PAGE  ·  24 STORIES ACROSS 6 CONTINENTS', sans('Bold', 15), GOLD)
text(22, 36, 'WEDNESDAY 25 NOVEMBER 2026', serif(48), '#ffffff')
text(W - 24, 22, 'One day, as reported', sans('Bold', 19), GOLD, 'ra')
text(W - 24, 50, 'Events that happened or were first', sans('Regular', 14), '#d8deea', 'ra')
text(W - 24, 68, 'reported on 25 Nov 2026', sans('Regular', 14), '#d8deea', 'ra')


# ---------------------------------------------------------------- hero art
def art_tariff(x, y, w, h):
    rect(x, y, x + w, y + h, fill='#dfe6ef')
    rect(x, y + 92, x + w, y + h, fill='#2b5797')
    for i, (lab, pct, col) in enumerate([('CHINA', '20%', '#c0392b'), ('EU', '15%', '#1f4fa0'),
                                         ('VIETNAM', '35%', '#d35400')]):
        bx = x + 10 + i * 76
        rect(bx, y + 22, bx + 70, y + 90, fill=col, outline='#ffffff', width=1.5, r=2)
        for k in range(1, 5):
            line([(bx + k * 14, y + 26), (bx + k * 14, y + 86)], '#ffffff40', 1)
        text(bx + 35, y + 46, pct, sans('Black', 24), '#ffffff', 'mm')
        text(bx + 35, y + 74, lab, sans('Bold', 11), '#ffffff', 'mm')
    text(x + 12, y + 3, 'PROPOSED US TARIFFS', sans('Black', 13), '#2b5797')
    text(x + w / 2, y + 105, '14 TRADE PARTNERS IN ALL', sans('Bold', 12), '#ffffff', 'mm')


def art_refinery(x, y, w, h):
    rect(x, y, x + w, y + h, fill='#f6c47a')
    rect(x, y + 96, x + w, y + h, fill='#8a6d45')
    for i, (bx, bh) in enumerate([(20, 50), (60, 70), (150, 60)]):
        rect(x + bx, y + 96 - bh, x + bx + 10, y + 96, fill='#3a3a3a')
    for bx in (90, 180):
        rect(x + bx, y + 70, x + bx + 40, y + 96, fill='#5a5a5a', r=4)
    for dx, dy, r in [(0, 0, 16), (16, -16, 20), (34, -36, 24), (60, -50, 22)]:
        circle(x + 110 + dx, y + 60 + dy, r, fill='#2b2b2bcc')
    circle(x + 110, y + 66, 11, fill='#ff7b1a')
    circle(x + 110, y + 68, 5, fill='#ffe27a')
    for i, dx in enumerate((26, 70, 200)):
        line([(x + dx - 8, y + 18 + i * 6), (x + dx + 8, y + 22 + i * 6)], '#1a1a1a', 3)


def art_highway(x, y, w, h):
    rect(x, y, x + w, y + h, fill='#3b2a2a')
    poly([(x, y + h), (x + w, y + h), (x + w, y + 72), (x, y + 88)], '#555555')
    line([(x, y + 104), (x + w, y + 94)], '#f2d03b', 2)
    poly([(x + 70, y + 84), (x + 170, y + 78), (x + 176, y + 98), (x + 74, y + 104)], '#c9c9c9')
    rect(x + 176, y + 74, x + 200, y + 96, fill='#9a9a9a')
    for dx, dy, r in [(-30, 0, 22), (0, -10, 28), (30, 0, 22), (0, -36, 26)]:
        circle(x + 120 + dx, y + 60 + dy, r, fill='#ff7b1acc')
    for dx, dy, r in [(-14, 0, 12), (14, 2, 12), (0, -18, 14)]:
        circle(x + 120 + dx, y + 66 + dy, r, fill='#ffd24acc')
    text(x + 12, y + 8, 'RING ROAD, GIZA', sans('Black', 13), '#ffffff')


def art_dock(x, y, w, h):
    rect(x, y, x + w, y + h, fill='#0b1730')
    for sx, sy in [(14, 14), (60, 98), (200, 20), (226, 96), (150, 108), (90, 10)]:
        circle(x + sx, y + sy, 1.5, fill='#ffffff')
    rect(x + 20, y + 52, x + 120, y + 68, fill='#d9d9d9')          # station core
    for px in (30, 82):
        rect(x + px, y + 16, x + px + 28, y + 50, fill='#2b5797', outline='#9db4d6')
        rect(x + px, y + 70, x + px + 28, y + 104, fill='#2b5797', outline='#9db4d6')
    rect(x + 120, y + 55, x + 132, y + 65, fill='#bfbfbf')
    poly([(x + 132, y + 52), (x + 172, y + 52), (x + 186, y + 60), (x + 172, y + 68), (x + 132, y + 68)], '#eeeeee')
    rect(x + 186, y + 46, x + 214, y + 74, fill='#2b5797')
    text(x + w - 10, y + 104, 'TIANGONG', sans('Black', 13), '#ffffff', 'rm')
    rect(x + 110, y + 10, x + 188, y + 32, fill='#01411c', r=2)
    text(x + 149, y + 21, 'PAKISTAN', sans('Black', 11), '#ffffff', 'mm')


ART = [art_tariff, art_refinery, art_highway, art_dock]

# ---------------------------------------------------------------- hero cards
CW, GAP, X0, HY = 241, 10, 12, 113
for i, (n, tag, kick, head, deck, _, _) in enumerate(HEROES):
    x = X0 + i * (CW + GAP)
    rect(x, HY, x + CW, 392, fill=CARD, outline='#d6cfbf')
    ART[i](x + 1, HY + 1, CW - 2, 118)
    rect(x + 1, HY + 119, x + CW - 1, HY + 123, fill=TAG[tag])
    circle(x + CW - 17, HY + 17, 12, fill=INK)
    text(x + CW - 17, HY + 17, str(n), sans('Black', 14), '#ffffff', 'mm')
    text(x + 12, HY + 132, kick, sans('Bold', 12.5), TAG[tag])
    yb = block(x + 12, HY + 151, head, 'ExtraBold', 23, CW - 24, 2, INK, 1.12)
    block(x + 12, yb + 6, deck, 'Regular', 13.5, CW - 24, 4, GREY, 1.22)

# ---------------------------------------------------------------- world map
MX0, MY0, MX1, MY1 = 12, 402, 660, 606
rect(MX0, MY0, MX1, MY1, fill='#d6e6f0', outline='#b8cbd8')


def proj(lon, lat):
    # equirectangular crop: lon -125..165, lat 70..-38
    return (MX0 + (lon + 125) / 290 * (MX1 - MX0), MY0 + (70 - min(lat, 65)) / 108 * (MY1 - MY0))


LAND = [  # rough hand-drawn continent outlines (lon, lat)
    [(-125, 49), (-123, 60), (-110, 68), (-85, 68), (-78, 62), (-65, 60), (-55, 50), (-70, 43),
     (-76, 35), (-81, 25), (-90, 29), (-97, 26), (-97, 19), (-88, 15), (-83, 9), (-79, 8),
     (-92, 15), (-105, 20), (-112, 29), (-117, 33), (-124, 41)],
    [(-79, 8), (-72, 12), (-62, 10), (-50, 0), (-35, -5), (-38, -15), (-48, -26), (-57, -36),
     (-65, -38), (-73, -38), (-71, -20), (-81, -5), (-78, 2)],
    [(-10, 36), (-9, 43), (-2, 44), (-5, 48), (3, 51), (8, 54), (5, 58), (12, 64), (22, 68),
     (40, 68), (60, 68), (80, 68), (110, 68), (140, 66), (150, 60), (142, 52), (135, 43),
     (128, 35), (122, 30), (121, 24), (110, 20), (106, 10), (100, 13), (98, 8), (103, 1),
     (98, 16), (92, 22), (88, 21), (80, 15), (77, 8), (72, 20), (66, 25), (57, 25), (52, 27),
     (48, 30), (50, 26), (56, 24), (59, 22), (52, 16), (44, 12), (42, 16), (35, 28), (34, 31),
     (36, 36), (30, 36), (26, 40), (23, 37), (20, 40), (16, 38), (12, 44), (8, 44), (3, 42), (0, 38)],
    [(-17, 15), (-16, 22), (-10, 30), (-6, 35), (10, 37), (20, 31), (32, 31), (35, 28), (43, 12),
     (51, 11), (40, -5), (40, -15), (35, -25), (27, -34), (19, -34), (12, -18), (13, -5), (9, 4),
     (-8, 4), (-15, 10)],
    [(114, -22), (122, -18), (131, -12), (137, -12), (142, -11), (146, -19), (153, -26),
     (150, -37), (140, -38), (129, -32), (115, -34)],
    [(95, 5), (105, -6), (115, -8), (118, -3), (110, 2), (104, 0)],
    [(130, 33), (135, 35), (141, 41), (142, 45), (140, 36), (133, 33)],
    [(-5, 50), (2, 52), (-3, 58), (-6, 56)],
]
for shape in LAND:
    poly([proj(*p) for p in shape], '#e2d3b3', '#b39f74')

rect(MX0 + 8, MY0 + 8, MX0 + 152, MY0 + 30, fill=NAVY, r=3)
text(MX0 + 16, MY0 + 12, 'WHERE IT HAPPENED', sans('Bold', 14), '#ffffff')

placed = []
for n, tag, *_, lon, lat in HEROES + GRID:
    px, py = proj(lon, lat)
    # nudge pins that share a spot so every number stays readable
    step = 0
    while any(abs(px - qx) < 15 and abs(py - qy) < 15 for qx, qy in placed):
        px += 16 if step % 2 == 0 else -32  # alternate right / left of the true spot
        step += 1
        if step % 2 == 0:
            px += 16
            py += 15
    placed.append((px, py))
    circle(px, py, 8, fill=TAG[tag], outline='#ffffff', width=1.5)
    text(px, py, str(n), sans('Bold', 9 if n > 9 else 10), '#ffffff', 'mm')

lx, ly = MX0 + 10, MY1 - 88
rect(lx, ly, lx + 82, MY1 - 8, fill='#ffffffd9', r=3)
for i, tag in enumerate(TAG):
    circle(lx + 10, ly + 9 + i * 12.5, 4.5, fill=TAG[tag])
    text(lx + 19, ly + 9 + i * 12.5, tag.capitalize(), sans('SemiBold', 11), INK, 'lm')

# ---------------------------------------------------------------- numbers box
NX0, NX1 = 670, W - 12
rect(NX0, MY0, NX1, MY1, fill=NAVY)
text(NX0 + 14, MY0 + 10, 'THE DAY IN NUMBERS', sans('Bold', 15), GOLD)
for i, (big, small) in enumerate(NUMBERS):
    yy = MY0 + 34 + i * 34
    if i:
        line([(NX0 + 14, yy - 3), (NX1 - 14, yy - 3)], '#ffffff30', 1)
    text(NX0 + 14, yy + 15, big, sans('Black', 23), GOLD, 'lm')
    text(NX0 + 128, yy + 15, small, sans('Medium', 13.5), '#ffffff', 'lm')

# ---------------------------------------------------------------- grid
GY0, ROWH, COLW = 613, 76, 245
for k, (n, tag, kick, head, deck, _, _) in enumerate(GRID):
    col, row = k % 4, k // 4
    x, y = X0 + col * (COLW + 4), GY0 + row * (ROWH + 2)
    rect(x, y, x + COLW, y + ROWH, fill=CARD, outline='#ddd6c6')
    rect(x, y, x + 4, y + ROWH, fill=TAG[tag])
    text(x + 12, y + 6, f'{n}  {kick}', sans('Bold', 11), TAG[tag])
    yb = block(x + 12, y + 20, head, 'ExtraBold', 17, COLW - 20, 1, INK)
    block(x + 12, yb + 2, deck, 'Regular', 12.5, COLW - 20, 2, GREY, 1.15)

text(W / 2, H - 9, 'Sources: Reuters · AP · AFP · Al Jazeera · NBC · BBC · Washington Post · Just Security · '
     'Daily Star · News24 · Dawn · UEFA  —  full list in README', sans('Medium', 11), GREY, 'mm')

img.resize((W, H), Image.LANCZOS).save('entry.png', optimize=True)
print('wrote entry.png')
