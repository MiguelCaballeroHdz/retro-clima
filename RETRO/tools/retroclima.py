"""Retro Clima: public retro-digital faces for Honor/Huawei Band 6-10.

One script renders the layers, writes the previews and packs the .hwt.  The
art is drawn from scratch (no external images), so the whole folder can be
published and rebuilt.

    python retroclima.py --variant all
    python retroclima.py --variant verde

Output: ../ESFERAS/<variant>/<variant>.hwt + previews.
"""
import argparse
import datetime
import io
import math
import random
import struct
import zipfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

import pixelfont as PF
import hwtpack as H

HERE = Path(__file__).resolve().parent
OUT_ROOT = HERE.parent / "ESFERAS"
W, HGT = 194, 368
S = 4

# ------------------------------------------------------------------ geometry
WINDOW = (12, 12, 182, 146)
WIN_RADIUS = 16
FRAME = (6, 6, 188, 362)
FRAME_RADIUS = 26

CLOCK_TOP = 152
CLOCK_CELL = (36, 62)
CLOCK_GLYPH = (30, 54)
CLOCK_X = [16, 54, 104, 142]
COLON = (97, 182)

SEC_TOP = 216
SEC_CELL = (12, 16)
SEC_RIGHT = 178

DATE_TOP = 236
DATE_CELL = (12, 14)

TEMP_RECT = (24, 252, 56, 34)
COND_XY = (84, 262)

BLOCK_LABEL_TOP = 292
BLOCK_VALUE_TOP = 310
STEPS_ICON = (20, 293)
STEPS_LABEL_X = 34
STEPS_RIGHT = 98
RULE_X = 106
BAT_ICON = (116, 295)
BAT_LABEL_X = 130
BAT_RIGHT = 166
PCT_X = 168
FOOTER_Y = 344

LABEL_SCALE = 2
FOOTER_SCALE = 1

WEEKDAYS = ["LUN", "MAR", "MIE", "JUE", "VIE", "SAB", "DOM"]
MONTHS = ["ENE", "FEB", "MAR", "ABR", "MAY", "JUN",
          "JUL", "AGO", "SEP", "OCT", "NOV", "DIC"]

DATE_WD_X = (W - (34 + 7 + DATE_CELL[0] * 2 + 7 + 34)) // 2
DATE_DHI_X = DATE_WD_X + 34 + 7
DATE_DLO_X = DATE_DHI_X + DATE_CELL[0]
DATE_MON_X = DATE_DLO_X + DATE_CELL[0] + 7

# 0 unknown, 1 clear day, 2 clear night, 3 sun+cloud, 4 cloud, 5 rain,
# 6 storm, 7 snow, 8 haze, 9 fog, 10 overcast.
STATES = ["sun", "clouds", "rain", "moon", "moonclouds", "snow", "storm"]
WEATHER_MAP = [0, 0, 3, 1, 1, 2, 6, 5, 1, 1, 1]

STATE_LABEL = {"sun": "DIA", "moon": "NOCHE", "moonclouds": "NOCHE"}
STATE_COND = {"sun": "SOLEADO", "clouds": "NUBLADO", "rain": "LLUVIA",
              "moon": "CLARO", "moonclouds": "NUBLADO", "snow": "NIEVE",
              "storm": "TORMENTA"}

# resources
BG = "003"
STATE_RES = ["%03d" % n for n in range(4, 4 + len(STATES))]
N_STATE = 4 + len(STATES)
CLOCK = ["%03d" % n for n in range(N_STATE, N_STATE + 10)]
SEC = ["%03d" % n for n in range(N_STATE + 10, N_STATE + 20)]
WD = ["%03d" % n for n in range(N_STATE + 20, N_STATE + 27)]
MON = ["%03d" % n for n in range(N_STATE + 27, N_STATE + 39)]
DAYHI = ["%03d" % n for n in range(N_STATE + 39, N_STATE + 43)]
DAYLO = ["%03d" % n for n in range(N_STATE + 43, N_STATE + 53)]
STEPS = ["%03d" % n for n in range(N_STATE + 53, N_STATE + 63)]
BAT = ["%03d" % n for n in range(N_STATE + 63, N_STATE + 73)]
COUNT = N_STATE + 72

SEGS = {
    "0": "ABCDEF", "1": "BC", "2": "ABGED", "3": "ABGCD", "4": "FGBC",
    "5": "AFGCD", "6": "AFGEDC", "7": "ABC", "8": "ABCDEFG", "9": "ABCDFG",
}

# ------------------------------------------------------------------ palettes
def rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def mix(a, b, t):
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))


def lighten(c, f=0.28):
    return tuple(min(255, int(v + (255 - v) * f)) for v in c)


NEON = [
    ("01-VERDE", "Verde", "#39FF88", "#C8FFDE", "#2FE878"),
    ("02-AZUL", "Azul", "#3DA9FF", "#C4E6FF", "#2F8BF0"),
    ("03-ROJO", "Rojo", "#FF4D5E", "#FFC6CC", "#EF3548"),
    ("04-ROSA", "Rosa", "#FF6FD8", "#FFD0F1", "#F04FC4"),
    ("05-MORADO", "Morado", "#B36BFF", "#E4CCFF", "#9B4DF0"),
    ("06-CYAN", "Cyan", "#38F5FF", "#C6FBFF", "#1FDDE8"),
    ("07-AMARILLO", "Amarillo", "#FFE24A", "#FFF7B8", "#F0C92E"),
]

LCD = ("08-LCD", "LCD", "#1B2118", "#1B2118", "#1B2118")

# LCD palette
LCD_BG_TOP = (196, 208, 182)
LCD_BG_BOT = (166, 181, 153)
LCD_PANEL_DAY = (158, 174, 145)
LCD_PANEL_NIGHT = (140, 157, 127)
LCD_INK = (27, 33, 24)
LCD_MUTED = (76, 88, 72)
LCD_FRAME = (43, 52, 40)


def variant(key, name, accent, digit_top, digit_bot):
    lcd = key == "08-LCD"
    v = dict(key=key, name=name, accent=accent, digit_top=digit_top,
             digit_bot=digit_bot, lcd=lcd)
    if lcd:
        v.update(
            bg=LCD_BG_TOP, panel_day=LCD_PANEL_DAY,
            panel_night=LCD_PANEL_NIGHT, ink=LCD_INK, muted=LCD_MUTED,
            frame=LCD_FRAME, brand=LCD_INK, label=LCD_INK,
            cond=LCD_INK, white=LCD_INK, stars=LCD_INK,
        )
    else:
        a = rgb(accent)
        v.update(
            bg=(4, 5, 6), panel_day=mix((4, 5, 6), a, 0.16),
            panel_night=mix((4, 5, 6), a, 0.08), ink=a, muted=(140, 145, 156),
            frame=a, brand=a, label=(232, 236, 244), cond=a,
            white=(232, 236, 244), stars=(255, 255, 255),
        )
    return v


VARIANTS = [variant(*n) for n in NEON] + [variant(*LCD)]

# ------------------------------------------------------------------ utilities
def rounded_mask(size, box, radius):
    m = Image.new("L", size, 0)
    ImageDraw.Draw(m).rounded_rectangle(box, radius=radius, fill=255)
    return m


def text_sprite(text, color, scale=1, glow=False, alpha=255):
    sprite = PF.text_image(text, color + (255,), scale=scale)
    if alpha < 255:
        sprite.putalpha(sprite.getchannel("A").point(lambda a: a * alpha // 255))
    if not glow:
        return sprite
    g = sprite.filter(ImageFilter.GaussianBlur(1.6))
    g.putalpha(g.getchannel("A").point(lambda a: a * 150 // 255))
    out = Image.new("RGBA", sprite.size, (0, 0, 0, 0))
    out.alpha_composite(g)
    out.alpha_composite(sprite)
    return out


def draw_text(im, xy, text, color, scale=1, anchor=None, glow=False, alpha=255):
    sprite = text_sprite(text, color, scale, glow, alpha)
    x, y = xy
    if anchor and anchor[0] == "m":
        x -= sprite.width / 2
    elif anchor and anchor[0] == "r":
        x -= sprite.width
    if anchor and anchor[1] == "m":
        y -= sprite.height / 2
    elif anchor and anchor[1] == "b":
        y -= sprite.height
    im.alpha_composite(sprite, (int(round(x)), int(round(y))))


def gradient_image(size, top, bot):
    w, h = size
    im = Image.new("RGBA", (w, h), top + (255,))
    d = ImageDraw.Draw(im)
    for y in range(h):
        t = y / max(1, h - 1)
        d.line([(0, y), (w, y)], fill=mix(top, bot, t) + (255,))
    return im


# ------------------------------------------------------------------ digits
def seven_seg(ch, cell, glyph, top, bot, glow=True, ghost=1.0):
    cs = S
    im = Image.new("RGBA", (cell[0] * cs, cell[1] * cs), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    gw, gh = glyph
    ox = (cell[0] - gw) * cs // 2
    oy = (cell[1] - gh) * cs // 2
    th = 6.4 * cs
    m = 3.2 * cs
    w, h = gw * cs, gh * cs

    def cap(p0, p1):
        d.line([(ox + p0[0], oy + p0[1]), (ox + p1[0], oy + p1[1])],
               fill=(255, 255, 255, 255), width=int(th))
        r = th / 2.0
        for x, y in (p0, p1):
            d.ellipse([ox + x - r, oy + y - r, ox + x + r, oy + y + r],
                      fill=(255, 255, 255, 255))

    segs = {
        "A": ((m + th / 2, th / 2), (w - m - th / 2, th / 2)),
        "B": ((w - th / 2, m + th / 2), (w - th / 2, h / 2 - th / 2)),
        "C": ((w - th / 2, h / 2 + th / 2), (w - th / 2, h - m - th / 2)),
        "D": ((m + th / 2, h - th / 2), (w - m - th / 2, h - th / 2)),
        "E": ((th / 2, h / 2 + th / 2), (th / 2, h - m - th / 2)),
        "F": ((th / 2, m + th / 2), (th / 2, h / 2 - th / 2)),
        "G": ((m + th / 2, h / 2), (w - m - th / 2, h / 2)),
    }
    for s in SEGS[ch]:
        cap(*segs[s])

    mask = im.getchannel("A")
    grad = gradient_image(im.size, top, bot)
    grad.putalpha(mask)
    if glow:
        g = grad.filter(ImageFilter.GaussianBlur(3.4 * cs))
        g.putalpha(g.getchannel("A").point(lambda a: a * 210 // 255))
        out = Image.new("RGBA", im.size, (0, 0, 0, 0))
        out.alpha_composite(g)
        out.alpha_composite(grad)
    else:
        out = grad
    out = out.resize(cell, Image.LANCZOS)
    if ghost != 1.0:
        out.putalpha(out.getchannel("A").point(lambda a: int(a * ghost)))
    return out


def colon_image(top, bot, glow=True, alpha=255):
    w, h = 12, 56
    cs = S
    im = Image.new("RGBA", (w * cs, h * cs), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for cy in (16, 40):
        r = 3.4 * cs
        cx = (w * cs) / 2
        d.ellipse([cx - r, cy * cs - r, cx + r, cy * cs + r],
                  fill=(255, 255, 255, 255))
    mask = im.getchannel("A")
    grad = gradient_image(im.size, top, bot)
    grad.putalpha(mask)
    if glow:
        g = grad.filter(ImageFilter.GaussianBlur(2.2 * cs))
        g.putalpha(g.getchannel("A").point(lambda a: a * 200 // 255))
        out = Image.new("RGBA", im.size, (0, 0, 0, 0))
        out.alpha_composite(g)
        out.alpha_composite(grad)
    else:
        out = grad
    out = out.resize((w, h), Image.LANCZOS)
    if alpha < 255:
        out.putalpha(out.getchannel("A").point(lambda a: a * alpha // 255))
    return out


def digit_cell(ch, w, h, col, scale=2):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    PF.draw_text(im, (w / 2, h / 2), ch, col + (255,), scale=scale, anchor="mm")
    return im


# ------------------------------------------------------------------ sky art
def draw_sun(d, cx, cy, r, disc, ray):
    for k in range(8):
        a = k * math.pi / 4.0 + math.pi / 8
        d.line([(cx + math.cos(a) * (r + 4 * S), cy + math.sin(a) * (r + 4 * S)),
                (cx + math.cos(a) * (r + 11 * S), cy + math.sin(a) * (r + 11 * S))],
               fill=ray + (230,), width=int(1.9 * S))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=disc + (255,))


def draw_moon(d, cx, cy, r, disc, hole):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=disc + (255,))
    d.ellipse([cx - r + r * 0.60, cy - r - r * 0.12,
               cx + r + r * 0.60, cy + r - r * 0.12], fill=hole + (255,))


def draw_cloud(d, cx, cy, w, fill, shade, edge=None):
    h = w * 0.44
    for dx, dy, rw, rh in ((-0.24, 0.04, 0.44, 0.40), (0.0, -0.10, 0.50, 0.50),
                           (0.24, 0.05, 0.42, 0.38)):
        box = [cx + dx * w - rw * w / 2, cy + dy * h - rh * w / 2,
               cx + dx * w + rw * w / 2, cy + dy * h + rh * w / 2]
        d.ellipse(box, fill=fill + (255,), outline=edge)
    d.rounded_rectangle([cx - w / 2, cy + h * 0.10, cx + w / 2, cy + h * 0.50],
                        radius=h * 0.22, fill=fill + (255,), outline=edge)
    d.arc([cx - w * 0.40, cy + h * 0.02, cx + w * 0.40, cy + h * 0.60],
          20, 160, fill=shade + (255,), width=int(1.4 * S))


def draw_drops(d, cx, cy, w, col, seed=5):
    rng = random.Random(seed)
    h = w * 0.44
    for _ in range(9):
        x = cx + rng.uniform(-w * 0.38, w * 0.38)
        y = cy + h * 0.62 + rng.uniform(0, h * 0.55)
        d.line([(x, y), (x - 1.6 * S, y + 4.0 * S)], fill=col + (230,),
               width=int(1.4 * S))


def draw_snow(d, cx, cy, w, col, seed=7):
    rng = random.Random(seed)
    h = w * 0.44
    for _ in range(8):
        x = cx + rng.uniform(-w * 0.40, w * 0.40)
        y = cy + h * 0.60 + rng.uniform(0, h * 0.55)
        r = 2.0 * S
        d.line([(x - r, y), (x + r, y)], fill=col + (235,), width=int(0.9 * S))
        d.line([(x, y - r), (x, y + r)], fill=col + (235,), width=int(0.9 * S))
        d.line([(x - r * 0.7, y - r * 0.7), (x + r * 0.7, y + r * 0.7)],
               fill=col + (235,), width=int(0.7 * S))
        d.line([(x - r * 0.7, y + r * 0.7), (x + r * 0.7, y - r * 0.7)],
               fill=col + (235,), width=int(0.7 * S))


def draw_bolt(d, cx, cy, col):
    pts = [(cx - 2 * S, cy), (cx + 7 * S, cy), (cx - 1 * S, cy + 12 * S),
           (cx + 4 * S, cy + 12 * S), (cx - 7 * S, cy + 28 * S),
           (cx - 2 * S, cy + 15 * S), (cx - 8 * S, cy + 15 * S)]
    d.polygon(pts, fill=col + (255,))


def draw_stars(d, win, n, seed, col):
    rng = random.Random(seed)
    for _ in range(n):
        x = rng.uniform(win[0] + 8 * S, win[2] - 8 * S)
        y = rng.uniform(win[1] + 7 * S, win[3] - 42 * S)
        r = rng.choice((0.45, 0.65, 0.9)) * S
        a = rng.randint(55, 175)
        d.ellipse([x - r, y - r, x + r, y + r], fill=col + (a,))


def sky_state(v, idx):
    art = STATES[idx]
    night = art in ("moon", "moonclouds")
    panel = v["panel_night"] if night else v["panel_day"]
    win = [n * S for n in WINDOW]
    lcd = v["lcd"]

    if lcd:
        g1 = mix(panel, (30, 38, 28), 0.42)
        g2 = mix(panel, (30, 38, 28), 0.28)
        g3 = mix(panel, (30, 38, 28), 0.58)
        star_col = (36, 44, 34)
        sun_disc, sun_ray = (76, 78, 38), (52, 56, 30)
        cloud_fill, cloud_shade = (64, 78, 58), (44, 54, 40)
        moon_disc = (34, 42, 32)
        rain_col = (38, 48, 36)
        snow_col = (38, 48, 36)
        bolt_col = (38, 48, 36)
        cloud_edge = (38, 46, 34)
    else:
        a = rgb(v["accent"])
        g1 = mix(panel, a, 0.30)
        g2 = mix(panel, a, 0.18)
        g3 = mix(panel, a, 0.46)
        star_col = (255, 255, 255)
        sun_disc, sun_ray = (255, 227, 154), (255, 198, 86)
        cloud_fill = mix(a, (255, 255, 255), 0.74)
        cloud_shade = mix(a, (40, 44, 56), 0.42)
        moon_disc = (244, 237, 214)
        rain_col = mix(a, (255, 255, 255), 0.48)
        snow_col = (232, 246, 255)
        bolt_col = (255, 226, 74)
        cloud_edge = None

    art_im = Image.new("RGBA", (W * S, HGT * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(art_im)
    d.rounded_rectangle(win, radius=WIN_RADIUS * S, fill=panel + (255,))

    # stars
    if night:
        draw_stars(d, win, 24 if art == "moon" else 10, idx + 3, star_col)

    # ground: two soft hills plus a lit ridge
    base = win[3] + 4 * S
    d.ellipse([win[0] - 36 * S, base - 38 * S, win[0] + 92 * S, base + 16 * S],
              fill=g2 + (255,))
    d.ellipse([win[0] + 62 * S, base - 28 * S, win[2] + 34 * S, base + 18 * S],
              fill=g1 + (255,))
    d.rectangle([win[0], base - 10 * S, win[2], base], fill=g1 + (255,))
    d.arc([win[0] + 62 * S, base - 28 * S, win[2] + 34 * S, base + 18 * S],
          190, 350, fill=g3 + (200,), width=int(0.9 * S))

    # weather
    cx, cy, r = 137 * S, 52 * S, 17 * S
    if art == "sun":
        draw_sun(d, cx, cy, r, sun_disc, sun_ray)
    elif art == "moon":
        draw_moon(d, cx, cy, r + 1 * S, moon_disc, panel)
    elif art == "moonclouds":
        draw_moon(d, 145 * S, 45 * S, 12 * S, moon_disc, panel)
        draw_cloud(d, 92 * S, 82 * S, 76 * S, cloud_fill, cloud_shade, cloud_edge)
    elif art == "clouds":
        draw_cloud(d, 98 * S, 74 * S, 88 * S, cloud_fill, cloud_shade, cloud_edge)
        draw_cloud(d, 146 * S, 92 * S, 52 * S, mix(cloud_fill, panel, 0.18),
                   cloud_shade, cloud_edge)
    elif art == "rain":
        draw_cloud(d, 98 * S, 62 * S, 88 * S, cloud_fill, cloud_shade, cloud_edge)
        draw_drops(d, 98 * S, 62 * S, 88 * S, rain_col)
    elif art == "snow":
        draw_cloud(d, 98 * S, 64 * S, 86 * S, cloud_fill, cloud_shade, cloud_edge)
        draw_snow(d, 98 * S, 64 * S, 86 * S, snow_col)
    elif art == "storm":
        draw_cloud(d, 98 * S, 60 * S, 90 * S, mix(cloud_fill, panel, 0.35),
                   cloud_shade, cloud_edge)
        draw_bolt(d, 100 * S, 78 * S, bolt_col)

    mask = rounded_mask(art_im.size, win, WIN_RADIUS * S)
    art_im.putalpha(Image.composite(art_im.getchannel("A"),
                                    Image.new("L", art_im.size, 0), mask))
    layer = art_im.resize((W, HGT), Image.LANCZOS)

    # text on top (1x, crisp)
    draw_text(layer, (22, 19), "RETRO CLIMA", v["brand"], scale=1,
              glow=not lcd, alpha=190)
    label = STATE_LABEL.get(art)
    if label:
        draw_text(layer, (172, 19), label, v["label"], scale=2, anchor="ra",
                  glow=not lcd)
    draw_text(layer, COND_XY, STATE_COND[art], v["cond"], scale=LABEL_SCALE,
              glow=not lcd)
    draw_text(layer, (W / 2, FOOTER_Y), "RETRO CLIMA", v["brand"],
              scale=FOOTER_SCALE, anchor="ma", glow=False, alpha=120)

    # window hairline
    edge = v["ink"] if lcd else rgb(v["accent"])
    dd = ImageDraw.Draw(layer)
    dd.rounded_rectangle([WINDOW[0], WINDOW[1], WINDOW[2], WINDOW[3]],
                         radius=WIN_RADIUS, outline=edge + (70,), width=1)
    return layer


# ------------------------------------------------------------------ background
WALK_ICON = (
    "...#...", "..###..", "...#...", "..###..",
    ".#.#.#.", "...#...", "..#.#..", ".#...#.",
)


def steps_icon(im, x, y, col):
    d = ImageDraw.Draw(im)
    for ry, row in enumerate(WALK_ICON):
        for rx, bit in enumerate(row):
            if bit == "#":
                d.rectangle([x + rx, y + ry, x + rx, y + ry], fill=col + (230,))


def battery_icon(im, x, y, col):
    d = ImageDraw.Draw(im)
    d.rectangle([x, y, x + 8, y + 6], outline=col + (225,), width=1)
    d.rectangle([x + 9, y + 2, x + 10, y + 4], fill=col + (225,))
    d.rectangle([x + 2, y + 2, x + 5, y + 4], fill=col + (225,))


def background(v):
    lcd = v["lcd"]
    if lcd:
        im = gradient_image((W, HGT), LCD_BG_TOP, LCD_BG_BOT)
        # black resin bezel around the green LCD module
        hole = rounded_mask((W, HGT), (7, 7, 187, 361), 24)
        im = Image.composite(im, Image.new("RGBA", (W, HGT), (9, 11, 9, 255)),
                             hole)
    else:
        im = Image.new("RGBA", (W, HGT), v["bg"] + (255,))

    accent = v["frame"]
    layer = Image.new("RGBA", (W * S, HGT * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    box = [n * S for n in FRAME]
    d.rounded_rectangle(box, radius=FRAME_RADIUS * S,
                        outline=accent + (255,), width=int(2.6 * S))
    if not lcd:
        g = layer.filter(ImageFilter.GaussianBlur(5 * S))
        g.putalpha(g.getchannel("A").point(lambda a: a * 220 // 255))
        im.alpha_composite(g.resize((W, HGT), Image.LANCZOS))
        im.alpha_composite(layer.filter(ImageFilter.GaussianBlur(1.6 * S))
                           .resize((W, HGT), Image.LANCZOS))

    sharp = Image.new("RGBA", (W * S, HGT * S), (0, 0, 0, 0))
    ds = ImageDraw.Draw(sharp)
    ds.rounded_rectangle(box, radius=FRAME_RADIUS * S,
                         outline=lighten(accent, 0.18 if lcd else 0.25) + (255,),
                         width=int(2.2 * S))
    ds.rounded_rectangle([box[0] + 3 * S, box[1] + 3 * S,
                          box[2] - 3 * S, box[3] - 3 * S],
                         radius=(FRAME_RADIUS - 3) * S,
                         outline=tuple(int(c * 0.45) for c in accent) + (220,),
                         width=int(0.9 * S))
    im.alpha_composite(sharp.resize((W, HGT), Image.LANCZOS))

    # ghost segments: the classic LCD "all segments" backdrop
    if lcd:
        ghost = mix(LCD_BG_BOT, LCD_INK, 0.10)
        ghost_alpha = 0.24
        for x in CLOCK_X:
            g = seven_seg("8", CLOCK_CELL, CLOCK_GLYPH, ghost, ghost,
                          glow=False, ghost=ghost_alpha)
            im.alpha_composite(g, (x, CLOCK_TOP))
        cg = colon_image(ghost, ghost, glow=False, alpha=70)
        im.alpha_composite(cg, (COLON[0] - 6, CLOCK_TOP + 4))
        for i, n in enumerate("88"):
            sp = PF.text_image(n, ghost + (255,), scale=2)
            sp.putalpha(sp.getchannel("A").point(lambda a: a * 42 // 255))
            im.alpha_composite(sp, (SEC_RIGHT - 2 * SEC_CELL[0] + i * SEC_CELL[0] + 1,
                                    SEC_TOP + 1))

    # colon of the live clock
    top = rgb(v["digit_top"])
    bot = rgb(v["digit_bot"])
    im.alpha_composite(colon_image(top, bot, glow=not lcd),
                       (COLON[0] - 6, CLOCK_TOP + 4))

    # dotted rule under the sky
    rule = Image.new("RGBA", (W, 1), (0, 0, 0, 0))
    for x in range(WINDOW[0] + 2, WINDOW[2] - 1, 4):
        rule.putpixel((x, 0), accent + (110,))
    im.alpha_composite(rule, (0, WINDOW[3] + 2))

    # labels, icons and guides
    muted = v["muted"]
    draw_text(im, (STEPS_LABEL_X, BLOCK_LABEL_TOP), "PASOS", muted, scale=2)
    draw_text(im, (BAT_LABEL_X, BLOCK_LABEL_TOP), "BAT", muted, scale=2)
    draw_text(im, (PCT_X, BLOCK_VALUE_TOP), "%", muted, scale=2)
    steps_icon(im, STEPS_ICON[0], STEPS_ICON[1], accent)
    battery_icon(im, BAT_ICON[0], BAT_ICON[1], accent)

    col = Image.new("RGBA", (1, 36), (0, 0, 0, 0))
    for y in range(36):
        col.putpixel((0, y), accent + (70,))
    im.alpha_composite(col, (RULE_X, 290))

    sep = Image.new("RGBA", (W, 1), (0, 0, 0, 0))
    for x in range(18, W - 18):
        sep.putpixel((x, 0), accent + (45,))
    im.alpha_composite(sep, (0, 286))
    return im


# ------------------------------------------------------------------ glyphs
def glyph_images(v):
    top, bot = rgb(v["digit_top"]), rgb(v["digit_bot"])
    out = {}
    out["clock"] = [seven_seg(str(n), CLOCK_CELL, CLOCK_GLYPH, top, bot,
                              glow=not v["lcd"]) for n in range(10)]
    out["sec"] = []
    for n in range(10):
        im = Image.new("RGBA", SEC_CELL, (0, 0, 0, 0))
        draw_text(im, (SEC_CELL[0] / 2, SEC_CELL[1] / 2), str(n), top,
                  scale=2, anchor="mm", glow=not v["lcd"])
        out["sec"].append(im)

    cw, ch = DATE_CELL
    text_col = v["white"]
    out["wd"] = []
    for name in WEEKDAYS:
        im = Image.new("RGBA", (34, ch), (0, 0, 0, 0))
        PF.draw_text(im, (17, ch / 2), name, text_col + (255,),
                     scale=2, anchor="mm")
        out["wd"].append(im)
    out["mon"] = []
    for name in MONTHS:
        im = Image.new("RGBA", (34, ch), (0, 0, 0, 0))
        PF.draw_text(im, (17, ch / 2), name, text_col + (255,),
                     scale=2, anchor="mm")
        out["mon"].append(im)
    out["dayhi"] = [digit_cell(str(n), cw, ch, text_col) for n in range(4)]
    out["daylo"] = [digit_cell(str(n), cw, ch, text_col) for n in range(10)]
    out["steps"] = [digit_cell(str(n), cw, ch, top) for n in range(10)]
    out["bat"] = [digit_cell(str(n), cw, ch, top) for n in range(10)]
    return out


# ------------------------------------------------------------------ preview
def day_wd(y, m, d):
    return datetime.date(y, m, d).weekday()


def compose(v, layers, state_idx, clock=(10, 10, 30), day=5, month=12,
            steps="8432", battery=85):
    im = layers["bg"].copy()
    im.alpha_composite(layers["states"][state_idx])
    hh, mm, ss = clock
    for x, n in zip(CLOCK_X, (hh // 10, hh % 10, mm // 10, mm % 10)):
        im.alpha_composite(layers["clock"][n], (x, CLOCK_TOP))
    sx = SEC_RIGHT - 2 * SEC_CELL[0]
    im.alpha_composite(layers["sec"][ss // 10], (sx, SEC_TOP))
    im.alpha_composite(layers["sec"][ss % 10], (sx + SEC_CELL[0], SEC_TOP))

    im.alpha_composite(layers["wd"][day_wd(2026, month, day)],
                       (DATE_WD_X, DATE_TOP))
    im.alpha_composite(layers["dayhi"][day // 10], (DATE_DHI_X, DATE_TOP))
    im.alpha_composite(layers["daylo"][day % 10], (DATE_DLO_X, DATE_TOP))
    im.alpha_composite(layers["mon"][month - 1], (DATE_MON_X, DATE_TOP))

    right = STEPS_RIGHT
    for ch in reversed(steps.zfill(4)):
        right -= DATE_CELL[0]
        im.alpha_composite(layers["steps"][int(ch)], (right, BLOCK_VALUE_TOP))
    right = BAT_RIGHT
    for ch in reversed(str(battery)):
        right -= DATE_CELL[0]
        im.alpha_composite(layers["bat"][int(ch)], (right, BLOCK_VALUE_TOP))
    return im


def temp_font(size):
    for p in (r"C:\Windows\Fonts\segoeuib.ttf",
              r"C:\Windows\Fonts\arialbd.ttf"):
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def simulate_temp(im, v, temp="24"):
    col = rgb(v["digit_top"]) if v["lcd"] else rgb(v["accent"])
    d = ImageDraw.Draw(im)
    f = temp_font(26)
    x0, y0, w, h = TEMP_RECT
    d.text((x0 + w / 2, y0 + h / 2 - 1), temp + "\u00b0", font=f,
           fill=col + (255,), anchor="mm")
    return im


# ------------------------------------------------------------------ resources
def build_layers(v):
    bg = background(v)
    states = [sky_state(v, i) for i in range(len(STATES))]
    glyphs = glyph_images(v)
    layers = dict(bg=bg, states=states, **glyphs)
    return layers


def resource_images(v, layers, preview):
    imgs = [preview.convert("RGB").resize((126, 238), Image.LANCZOS),       # 001
            Image.new("RGBA", (1, 1), (0, 0, 0, 0))]                       # 002
    imgs.append(layers["bg"])                                              # 003
    imgs += layers["states"]
    imgs += layers["clock"] + layers["sec"]
    imgs += layers["wd"] + layers["mon"]
    imgs += layers["dayhi"] + layers["daylo"]
    imgs += layers["steps"] + layers["bat"]
    assert len(imgs) == COUNT, "resource count %d != %d" % (len(imgs), COUNT)
    return imgs


def build_proto(v):
    accent = rgb(v["accent"]) if not v["lcd"] else LCD_INK
    weather_names = [STATE_RES[i] for i in WEATHER_MAP]
    sx = SEC_RIGHT - 2 * SEC_CELL[0]
    time = H.element(1, layers=[
        H.layer_selected(0, H.VALUE_WEATHER, weather_names, 0, 0),
        *[H.layer_selected(1 + i, vt, CLOCK, CLOCK_X[i], CLOCK_TOP)
          for i, vt in enumerate((59, 60, 61, 62))],
        H.layer_selected(5, 63, SEC, sx, SEC_TOP),
        H.layer_selected(6, 64, SEC, sx + SEC_CELL[0], SEC_TOP),
    ])

    wd_names = [WD[0], WD[0]] + WD[1:]
    date = H.element(2, layers=[
        H.layer_selected(0, H.VALUE_WEEKDAY, wd_names, DATE_WD_X, DATE_TOP),
        H.layer_selected(1, H.VALUE_DAY_TENS, DAYHI, DATE_DHI_X, DATE_TOP),
        H.layer_selected(2, H.VALUE_DAY_UNITS, DAYLO, DATE_DLO_X, DATE_TOP),
        H.layer_selected(3, H.VALUE_MONTH, MON, DATE_MON_X, DATE_TOP),
    ])

    data = H.element(3, layers=[
        H.layer_text(0, 164, accent, TEMP_RECT, align=1),
    ], containers=[
        H.container(0, 10, [H.layer_combined(0, H.VALUE_STEPS, STEPS, "002",
                                             STEPS_RIGHT, BLOCK_VALUE_TOP)]),
        H.container(1, 17, [H.layer_combined(0, H.VALUE_BATTERY, BAT, "002",
                                             BAT_RIGHT, BLOCK_VALUE_TOP)]),
    ])

    bg = H.element(0, layers=[H.layer_single(0, BG, 0, 0)])
    title = "Retro Clima " + v["name"]
    return b"".join(H.fb(1, e) for e in (bg, time, date, data)) \
        + H.fb(2, title) + H.fb(3, title)


# ------------------------------------------------------------------ package
DESCRIPTION = """<?xml version="1.0" encoding="UTF-8"?>
<HwTheme>
  <title>{title}</title>
  <title-cn>{title}</title-cn>
  <author>Miguel Caballero</author>
  <designer>Miguel Caballero</designer>
  <screen>HWHD07</screen>
  <version>{version}</version>
  <font>Default</font>
  <font-cn>Default</font-cn>
  <briefinfo>{{"es_ES":"{brief}","en_US":"{brief}"}}</briefinfo>
</HwTheme>
"""


def write_zip(path, blob, description, preview):
    when = (2026, 12, 5, 0, 0, 0)
    buf = io.BytesIO()
    preview.convert("RGB").resize((506, 960), Image.LANCZOS).save(
        buf, "JPEG", quality=93)
    cover = buf.getvalue()
    buf = io.BytesIO()
    preview.convert("RGB").resize((206, 390), Image.LANCZOS).save(
        buf, "JPEG", quality=92)
    icon = buf.getvalue()
    with zipfile.ZipFile(path, "w") as zf:
        def add(name, data):
            info = zipfile.ZipInfo(name, date_time=when)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            zf.writestr(info, data)

        add("com.huawei.watchface", blob)
        add("description.xml", description.encode("utf-8"))
        info = zipfile.ZipInfo("preview/", date_time=when)
        info.external_attr = (0o40755 << 16) | 0x10
        zf.writestr(info, b"")
        add("preview/cover.jpg", cover)
        add("preview/icon_small.jpg", icon)


VARIANT_NOTE = """RETRO CLIMA - {name}
Version {version}

Reloj digital retro con cielo que cambia segun el clima.
Formato .hwt HWHD07, 194x368, v2.1. Sin AOD ni animacion.
El AOD v2.2 solo aplica a Band 8/9/10; esta esfera no lo usa.

Compatible: Honor Band 6/7/8/9/10, Huawei Band 6/7/8/9/10 y
Watch Fit mini.
NO compatible: Honor/Huawei Band 11 (286x482), Xiaomi, Amazfit ni
Samsung (usan otro formato).

Estados: sol, nubes, lluvia, luna, luna con nubes, nieve y tormenta.
El telefono solo envia unos pocos codigos: luna con nubes y algunos
extras pueden no aparecer nunca en la practica. La esfera no se mueve.

Instalacion: abre el .hwt con Gadgetbridge (Instalador de FW/App) y
pulsa Instalar. Manten la band despierta y cerca.

Diseno y codigo: Miguel Caballero.
"""


def write_variant(v, version="2.1.0"):
    out = OUT_ROOT / v["key"]
    out.mkdir(parents=True, exist_ok=True)
    layers = build_layers(v)

    sun_i = STATES.index("sun")
    moon_i = STATES.index("moon")
    rain_i = STATES.index("rain")
    views = {
        "VISTA_DIA.png": compose(v, layers, sun_i),
        "VISTA_NOCHE.png": compose(v, layers, moon_i),
        "VISTA_LLUVIA.png": compose(v, layers, rain_i),
    }
    for name, im in views.items():
        simulate_temp(im, v)
        im.convert("RGB").save(out / name)

    preview = views["VISTA_DIA.png"]
    images = resource_images(v, layers, preview)
    proto = build_proto(v)
    fat, body = H.pack_resources(images)
    blob = H.assemble(proto, fat, body)
    n = H.selftest(blob, images)

    title = "Retro Clima " + v["name"]
    brief = ("Reloj digital retro con cielo climatico. Honor/Huawei Band "
             "6-10 y Watch Fit mini. NO Band 11, Xiaomi, Amazfit ni Samsung.")
    path = out / (v["key"] + ".hwt")
    write_zip(path, blob,
              DESCRIPTION.format(title=title, version=version, brief=brief),
              preview)
    (out / "LEEME.txt").write_text(
        VARIANT_NOTE.format(name=v["name"], version=version),
        encoding="utf-8")
    print("%-10s images=%2d proto=%4dB payload=%7dB hwt=%7dB" % (
        v["key"], n, len(proto), len(blob), path.stat().st_size))
    return out


def palette_sheet(version="2.1.0"):
    cells = []
    for v in VARIANTS:
        p = OUT_ROOT / v["key"] / "VISTA_DIA.png"
        if p.exists():
            cells.append((v["name"], Image.open(p).convert("RGB")))
    if not cells:
        return None
    pad, top = 10, 42
    cw, ch = W, HGT
    sheet = Image.new("RGB", (len(cells) * (cw + pad) + pad, ch + top + pad),
                      (12, 13, 15))
    d = ImageDraw.Draw(sheet)
    f = temp_font(18)
    for i, (name, im) in enumerate(cells):
        x = pad + i * (cw + pad)
        sheet.paste(im, (x, top))
        d.text((x + cw / 2, 20), name, font=f, fill=(225, 228, 235),
               anchor="mm")
    p = OUT_ROOT / "00-PALETA.png"
    sheet.save(p)
    print("sheet", p)
    return p


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--variant", default="all",
                    help="all or a key prefix: verde, azul, lcd...")
    ap.add_argument("--version", default="2.1.0")
    args = ap.parse_args()

    if args.variant == "all":
        todo = VARIANTS
    else:
        q = args.variant.lower()
        todo = [v for v in VARIANTS
                if q in v["key"].lower() or q in v["name"].lower()]
        if not todo:
            raise SystemExit("no variant matches %r" % args.variant)

    for v in todo:
        write_variant(v, args.version)
    palette_sheet(args.version)


if __name__ == "__main__":
    main()
