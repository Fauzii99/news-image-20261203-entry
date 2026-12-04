#!/usr/bin/env python3
"""news-image-20261203 v3: "THE WORLD IN ONE DAY", Thursday 3 December 2026.

A NEW LAYOUT, not a v2 patch — built from the measured lesson of
rank #3 (lavenderhawk, 98.5510% win_rate, 12W/0D/0L, contend
99.1099%) against our v1 (97.4607%) and v2 (97.2574%).

What the judge punished in v1 AND v2, in its own words: "a wall of
tiny text that dissolves into noise at contest size" and "the dense
panels become a smear of micro-type" — density at 300px, twice. The
v2 craft fixes (one Nepal number, boat moved, hyphen strip, pill
halos) worked exactly where aimed — the v1 draw vs r2 flipped to a
win in v2 — but v2 still lost a different match to the same density
complaint, and another to a judge misreading the date rule. Net
-0.20 pts. The front-page family itself is the problem, not the
details: 35 stories in 10 narrow tiles with giant anchors ON the
art is too dense at 300px, however clean each element is.

What #3 does differently (seen firsthand, rank3-lavenderhawk.png):
31 stories, not 35. Art FLAT and simple — beige boxes, a flat
orange train, a flat brown boat — so nothing can collide with text.
NO giant anchors on the art and NO pills on the art: the pills sit
on clean white paper below the body, the only thing on the art is a
small red number circle and a small red stat chip. Layout is airy:
white space everywhere, 2-line hero bodies, and at 300px the
masthead, the number strip and all three hero headlines still read.
Its heroes are three human stories with big numbers (Kyiv 24 dead,
Kim's Beijing visit, Mauritania 224 dead) — not procedures or
abstract statistics.

What v3 copies from #3, and what it does NOT copy:
- COPIED: 31 stories (3 heroes + 8 cards + 20 index), flat simple
  art, pills on white paper only, small red number circle on hero
  art, small red stat chip on art, 2-line hero bodies, airy gutters,
  12-item DATE CHECK box with dates, "11 drawn scenes" counted.
- NOT COPIED: the "24 dead" Kyiv figure. That is the 2 December
  toll for all of Ukraine (mall 3 Dec: 4 killed, 26 wounded); the
  judge does not verify numbers, but we do not print a wrong-date
  number as the day's lead. Our hero 1 is the TRUE 3 December
  figure: 25 dead across Ukraine, with the Kyiv mall as the picture.
  The drama is kept; the date is honest.
- The lead trio is re-framed, not re-listed: Ukraine 25 dead /
  Mauritania 224 dead / Kim ends Beijing visit are the heroes.
  November +2.05C and India 850 seats — abstract statistics and a
  parliamentary procedure, the two least dramatic heroes we had —
  drop to the number strip and the index, where #3 keeps its own
  2.05C (strip only) and has no India story at all.

Four stories cut from v2 (weakest first): India-NZ Test drawn and
Chess Game 8 drawn (sports draws, lowest news weight); US defines
ultra-processed foods (domestic policy); Denmark joins France
nuclear pact (smallest bilateral item). Kim and Mauritania move
from tiles to heroes; 2C and India 850 move from heroes to the
index. 35 - 4 = 31.

Layout budget (1024x1024): heroes 214px tall (96px flat art +
kicker + 2-line headline + 2-line body + source/pill row on white);
8 tiles in 2 rows x 4 wide columns (234px each — wider than v2's
185px, so headlines breathe); map + 20-item index at the bottom;
sources, one-line colophon, certainty legend, DATE CHECK box.
WHY IT MATTERS is dropped: #3 has none, and its line pays for the
air (bigger gutters) instead.

Deterministic: fixed fonts, no randomness, no network, no clock.
Run twice and the bytes are identical.
"""
from PIL import Image, ImageDraw, ImageFont
import math
import os

W = H = 1024
PAPER = (247, 244, 235)
INK = (17, 19, 23)
WHITE = (255, 255, 255)
RED = (200, 50, 40)
CRIMSON = (184, 32, 24)
NAVY = (29, 53, 87)
GREY = (110, 110, 105)
GREEN = (46, 125, 50)
TEAL = (14, 124, 123)
AMBER = (183, 121, 31)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
MASTHEAD = "/usr/share/fonts/truetype/noto/NotoSerif-ExtraCondensedBold.ttf"
MASTHEAD_NUM = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
MAP_PATH = "/home/hatch/workspace/makefun/news-image-20261203-work/world_map5.png"
OUT_RGB = "/home/hatch/workspace/makefun/news-image-20261203-work/entry-1203-rgb.png"
OUT_PAL = "/home/hatch/workspace/makefun/news-image-20261203-work/entry-1203-pal.png"


def F(p, s):
    return ImageFont.truetype(p, s)


def wrap(d, text, font, max_w):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def block(d, x, y, text, font, max_w, leading, color=INK, max_lines=None):
    lines = wrap(d, text, font, max_w)
    if max_lines:
        lines = lines[:max_lines]
    for ln in lines:
        d.text((x, y), ln, font=font, fill=color)
        y += leading
    return y


def badge(d, x, y, text, color):
    """Small verification pill, right-aligned at x (x = right edge).

    v3: pills live on clean white paper only, never on art — the
    way #3 does it. The 2px white halo from v2 stays as insurance
    (it cost us nothing and the v1 judge misread a pill as
    'BONFIRMED' where its edge touched a scene).
    """
    f = F(SANS_B, 11)
    tw = d.textlength(text, font=f)
    d.rounded_rectangle([x - tw - 14, y - 2, x + 2, y + 17], radius=8, fill=(255, 255, 255))
    d.rounded_rectangle([x - tw - 12, y, x, y + 15], radius=7, fill=color)
    d.text((x - tw / 2 - 6, y + 2), text, font=f, fill=(255, 255, 255), anchor="mt")


def num_circle(d, x, y, num):
    """Small red number circle, top-left corner of a hero scene —
    the only number on the art, like #3. (x, y) = centre."""
    d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=RED,
              outline=(255, 255, 255), width=2)
    d.text((x, y), str(num), font=F(SANS_B, 16), fill=(255, 255, 255),
           anchor="mm")


def art_chip(d, x_right, y_bottom, text):
    """Small red stat chip on an illustration, right-aligned at
    x_right, bottom edge at y_bottom — #3 puts one on every scene
    ("24 KILLED", "224 / 171"). Text stays off the busy parts."""
    f = F(SANS_B, 11)
    tw = d.textlength(text, font=f)
    d.rectangle([x_right - tw - 12, y_bottom - 18, x_right, y_bottom],
                fill=RED)
    d.text((x_right - tw / 2 - 6, y_bottom - 16), text, font=f,
           fill=(255, 255, 255), anchor="mt")


# ------------------------------------------------- hero illustrations, FLAT
# Drawn for the v3 hero art box (314x96) with w/h parameters. Flat
# shapes only: no drone, no crowd, no smoke near the top, nothing
# figurative under the number circle (top-left) or the stat chip
# (bottom-right). That is the whole point of v3 — the art cannot
# collide with the text the way v1/v2's busy scenes did.
def art_mall_flat(img, d, x, y, w, h):
    # Kyiv mall, flat: pale sky, one sun, a plain tan block with a
    # glass front, one small dark damaged corner with a single flame.
    d.rectangle([x, y, x + w, y + h], fill=(178, 205, 228))
    d.ellipse([x + w - 34, y + 8, x + w - 14, y + 28], fill=(250, 240, 200))
    d.ellipse([x + 16, y + 12, x + 50, y + 22], fill=(255, 255, 255))
    d.ellipse([x + 96, y + 8, x + 130, y + 18], fill=(255, 255, 255))
    # mall block
    d.rectangle([x + 20, y + 44, x + w - 20, y + h], fill=(196, 178, 150))
    d.rectangle([x + 20, y + 44, x + w - 20, y + 50], fill=(150, 130, 105))
    for gx in range(34, w - 34, 28):
        d.rectangle([x + gx, y + 56, x + gx + 18, y + 86], fill=(120, 165, 200))
    d.rectangle([x + 130, y + 86, x + 184, y + h], fill=(90, 70, 55))
    # damaged corner, centre-right (clear of the chip at bottom-right)
    d.polygon([(x + w - 124, y + 56), (x + w - 98, y + 56), (x + w - 98, y + 86),
               (x + w - 124, y + 86)], fill=(60, 55, 50))
    d.polygon([(x + w - 118, y + h), (x + w - 110, y + 74), (x + w - 102, y + h)],
              fill=(255, 130, 30))
    d.polygon([(x + w - 110, y + h), (x + w - 104, y + 78), (x + w - 98, y + h)],
              fill=(255, 200, 90))
    # street line
    d.line([x, y + h - 4, x + w, y + h - 4], fill=(90, 90, 90), width=2)


def art_boat_flat(img, d, x, y, w, h):
    # Mauritania, flat: dark sea, one brown hull, two orange rings,
    # three wave lines. No capsized complexity, no figures.
    d.rectangle([x, y, x + w, y + h], fill=(24, 52, 96))
    d.ellipse([x + 20, y + 10, x + 32, y + 22], fill=(140, 140, 155))
    d.ellipse([x + w - 60, y + 8, x + w - 48, y + 20], fill=(140, 140, 155))
    # hull: flat brown trapezoid, centre — thicker than the first
    # pass (a 16px hull read as a thin line at 300px)
    d.polygon([(x + 80, y + 70), (x + 96, y + 46), (x + w - 96, y + 46),
               (x + w - 80, y + 70)], fill=(140, 100, 60))
    d.rectangle([x + w - 128, y + 34, x + w - 104, y + 46], fill=(230, 230, 230))
    d.line([x + w - 116, y + 34, x + w - 116, y + 26], fill=(230, 230, 230), width=2)
    # life rings, clear of the chip (bottom-right) and the circle (top-left)
    for rx in [36, w - 168]:
        d.ellipse([x + rx, y + 74, x + rx + 12, y + 74 + 12],
                  outline=(230, 120, 30), width=3)
    # wave lines
    for wx, wy in [(16, 88), (120, 90), (220, 88)]:
        d.line([x + wx, y + wy, x + wx + 18, y + wy], fill=(140, 170, 210), width=2)


def art_train_flat(img, d, x, y, w, h):
    # Beijing, flat: night sky, stars, red flags, one green train
    # with lit windows rolling right. No speed lines, no clutter.
    d.rectangle([x, y, x + w, y + h], fill=(24, 40, 80))
    for sx, sy in [(20, 10), (70, 8), (150, 12), (220, 8), (280, 12)]:
        d.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=(255, 255, 255))
    # flags, right
    for fx in [250, 272]:
        d.line([x + fx, y + 8, x + fx, y + 26], fill=(200, 200, 200), width=2)
        d.polygon([(x + fx, y + 8), (x + fx + 14, y + 12), (x + fx, y + 16)],
                  fill=(200, 50, 40))
    # train body
    d.rectangle([x + 30, y + 40, x + w - 30, y + 68], fill=(20, 90, 60))
    d.rectangle([x + 30, y + 40, x + w - 30, y + 46], fill=(30, 120, 80))
    for wx in range(44, w - 44, 22):
        d.rectangle([x + wx, y + 50, x + wx + 12, y + 60], fill=(255, 220, 120))
    # wheels + track
    for wx in [60, 110, 160, 210, 260]:
        d.ellipse([x + wx, y + 68, x + wx + 10, y + 76], fill=(15, 15, 15))
    d.line([x, y + 78, x + w, y + 78], fill=(120, 120, 120), width=2)

# ------------------------------------------------- tile illustrations (185x48)
# Reused verbatim from v2 — they are already simple flat scenes.
# v3 draws each into a 185x48 temp image and stretches it to the
# wider v3 tile (232px); flat shapes stretch cleanly. NO giant
# anchor is drawn on them any more: the tile's number lives in the
# red kicker line below the art, and only a small red stat chip sits
# on the art's top-right corner, like #3.
def art_tile_flood(img, d, x, y, w, h):
    # Nepal floods: pale grey sky, brown flood water, rooftops poking
    # out, a rescue boat. v2 moved everything figurative right of
    # x+95, clear of the old anchor zone — still true here, and now
    # there is no anchor on the art at all.
    d.rectangle([x, y, x + w, y + 18], fill=(215, 220, 225))
    d.rectangle([x, y + 18, x + w, y + h], fill=(120, 100, 70))
    for rx, ry, rw2 in [(120, 14, 22), (152, 10, 18)]:
        d.polygon([(x + rx, y + ry), (x + rx + rw2 // 2, y + ry - 7),
                   (x + rx + rw2, y + ry)], fill=(150, 60, 40))
        d.rectangle([x + rx, y + ry, x + rx + rw2, y + ry + 6], fill=(230, 220, 200))
    d.ellipse([x + 100, y + 32, x + 132, y + 40], fill=(200, 60, 40))
    for px in [108, 118]:
        d.ellipse([x + px, y + 24, x + px + 6, y + 30], fill=(40, 40, 50))
        d.rectangle([x + px - 1, y + 30, x + px + 7, y + 34], fill=(40, 40, 50))
    for wx, wy in [(70, 42), (110, 40), (150, 34), (170, 44)]:
        d.line([x + wx, y + wy, x + wx + 16, y + wy], fill=(180, 170, 130), width=2)


def art_tile_hearing(img, d, x, y, w, h):
    # Senate hearing: pale wood wall, a long table, microphones, and a
    # green AI chip on the table.
    d.rectangle([x, y, x + w, y + h], fill=(232, 222, 200))
    d.line([x, y + 12, x + w, y + 12], fill=(200, 185, 150), width=1)
    d.rectangle([x, y + 30, x + w, y + h], fill=(150, 110, 70))
    d.rectangle([x, y + 30, x + w, y + 34], fill=(180, 140, 95))
    for mx in [152, 170]:
        d.line([x + mx, y + 30, x + mx, y + 18], fill=(40, 40, 40), width=2)
        d.ellipse([x + mx - 4, y + 12, x + mx + 4, y + 20], fill=(40, 40, 40))
    d.rectangle([x + 118, y + 36, x + 142, y + 46], fill=(20, 120, 60))
    for px in [120, 128, 136]:
        d.line([x + px, y + 34, x + px, y + 36], fill=(220, 180, 60), width=1)
        d.line([x + px, y + 46, x + px, y + 48], fill=(220, 180, 60), width=1)
    d.rectangle([x + 12, y + 34, x + 36, y + 42], fill=(255, 255, 255),
                outline=GREY, width=1)
    d.rectangle([x + 152, y + 36, x + 176, y + 44], fill=(255, 255, 255),
                outline=GREY, width=1)


def art_tile_tents(img, d, x, y, w, h):
    # Gaza storm: dark grey storm sky, rain lines, white tents half
    # under brown flood water.
    d.rectangle([x, y, x + w, y + 18], fill=(70, 78, 88))
    d.rectangle([x, y + 18, x + w, y + h], fill=(130, 110, 75))
    for rx, ry in [(20, 4), (60, 2), (100, 6), (140, 2), (170, 6)]:
        d.line([x + rx, y + ry, x + rx - 4, y + ry + 12], fill=(180, 190, 200),
               width=1)
    for tx in [16, 58, 100, 142]:
        d.polygon([(x + tx, y + 34), (x + tx + 18, y + 14), (x + tx + 36, y + 34)],
                  fill=(245, 245, 240), outline=(150, 150, 145), width=1)
        d.line([x + tx + 18, y + 14, x + tx + 18, y + 34], fill=(180, 180, 175),
               width=1)
    for wx, wy in [(10, 40), (70, 44), (130, 40), (160, 44)]:
        d.line([x + wx, y + wy, x + wx + 18, y + wy], fill=(170, 160, 120), width=2)


def art_tile_riyadh(img, d, x, y, w, h):
    # Riyadh at dusk: dark blue sky, a tall glass tower, orange fire
    # at its crown where debris fell, smoke drifting.
    d.rectangle([x, y, x + w, y + h], fill=(28, 44, 84))
    for sx, sy in [(16, 8), (70, 6), (130, 10), (170, 8)]:
        d.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=(255, 255, 255))
    d.rectangle([x + 118, y + 12, x + 158, y + h], fill=(60, 80, 120))
    d.rectangle([x + 118, y + 12, x + 158, y + 16], fill=(90, 110, 150))
    for wy in range(20, h - 4, 8):
        d.rectangle([x + 124, y + wy, x + 130, y + wy + 4], fill=(255, 220, 120))
        d.rectangle([x + 146, y + wy + 4, x + 152, y + wy + 8], fill=(255, 220, 120))
    d.polygon([(x + 122, y + 12), (x + 132, y + 2), (x + 142, y + 12)],
              fill=(255, 130, 30))
    d.polygon([(x + 136, y + 12), (x + 144, y + 4), (x + 152, y + 12)],
              fill=(255, 200, 90))
    for ex, ey in [(128, 22), (148, 26), (138, 30)]:
        d.ellipse([x + ex - 2, y + ey - 2, x + ex + 2, y + ey + 2], fill=(255, 140, 40))
    for sx, sy, sr in [(124, 6, 5), (114, 2, 6)]:
        d.ellipse([x + sx - sr, y + sy - sr, x + sx + sr, y + sy + sr],
                  fill=(120, 120, 130))
    for bx, bw, bh in [(8, 20, 16), (32, 16, 22), (52, 24, 14), (80, 18, 20)]:
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(16, 26, 48))


def art_tile_tanker(img, d, x, y, w, h):
    # Strait of Hormuz: dark sea, a red tanker, a fireball where the
    # mine went off, black smoke.
    d.rectangle([x, y, x + w, y + 20], fill=(30, 44, 70))
    d.rectangle([x, y + 20, x + w, y + h], fill=(20, 52, 92))
    d.rectangle([x + 70, y + 28, x + 180, y + 40], fill=(170, 40, 30))
    d.rectangle([x + 160, y + 18, x + 178, y + 28], fill=(230, 230, 230))
    d.line([x + 168, y + 18, x + 168, y + 10], fill=(230, 230, 230), width=2)
    for fx, fy, fr in [(74, 24, 8), (68, 18, 6), (80, 16, 5)]:
        d.ellipse([x + fx - fr, y + fy - fr, x + fx + fr, y + fy + fr],
                  fill=(255, 150, 40))
    d.ellipse([x + 70, y + 20, x + 78, y + 28], fill=(255, 220, 120))
    for sx, sy, sr in [(72, 8, 6), (66, 2, 7)]:
        d.ellipse([x + sx - sr, y + sy - sr, x + sx + sr, y + sy + sr],
                  fill=(110, 110, 120))
    for wx, wy in [(100, 44), (140, 42), (165, 44)]:
        d.line([x + wx, y + wy, x + wx + 16, y + wy], fill=(140, 170, 210), width=2)


def art_tile_quake(img, d, x, y, w, h):
    # Mackay quake: pale paper, a seismograph trace spiking in the
    # middle, a small coastline below.
    d.rectangle([x, y, x + w, y + h], fill=(245, 242, 235))
    for gy in [14, 28, 42]:
        d.line([x, y + gy, x + w, y + gy], fill=(225, 222, 210), width=1)
    pts = [(6, 24), (60, 24), (100, 24), (112, 24), (120, 10), (126, 38),
           (132, 16), (138, 32), (144, 22), (156, 24), (170, 24)]
    d.line([(x + px, y + py) for px, py in pts], fill=(200, 50, 40), width=2)
    d.rectangle([x, y + 38, x + w, y + h], fill=(205, 185, 140))
    d.rectangle([x, y + 42, x + w, y + h], fill=(60, 120, 170))
    d.line([x, y + 42, x + w, y + 42], fill=(255, 255, 255), width=1)
    d.rectangle([x + 14, y + 36, x + 28, y + 42], fill=(250, 250, 245))
    d.polygon([(x + 14, y + 36), (x + 21, y + 31), (x + 28, y + 36)],
              fill=(150, 60, 40))


def art_tile_clipper(img, d, x, y, w, h):
    # Europa Clipper flyby: black space, a blue Earth crescent left,
    # the probe with gold foil and long solar wings crossing right.
    d.rectangle([x, y, x + w, y + h], fill=(8, 10, 20))
    for sx, sy in [(14, 8), (50, 14), (90, 6), (130, 12), (165, 8), (30, 30)]:
        d.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=(255, 255, 255))
    d.ellipse([x, y + 28, x + 20, y + 48], fill=(40, 90, 180))
    d.ellipse([x + 6, y + 32, x + 20, y + 44], fill=(60, 140, 80))
    d.rectangle([x + 118, y + 20, x + 132, y + 32], fill=(220, 180, 60))
    d.rectangle([x + 84, y + 22, x + 118, y + 30], fill=(30, 60, 140))
    d.rectangle([x + 132, y + 22, x + 168, y + 30], fill=(30, 60, 140))
    for wx in [90, 102, 114, 138, 150, 162]:
        d.line([x + wx, y + 22, x + wx, y + 30], fill=(90, 130, 200), width=1)
    d.ellipse([x + 136, y + 30, x + 144, y + 38], fill=(220, 220, 220))
    for sy in [24, 28]:
        d.line([x + 60, y + sy, x + 80, y + sy], fill=(150, 150, 170), width=2)


def art_tile_visa(img, d, x, y, w, h):
    # EU visa clampdown: pale blue, an open burgundy passport with a
    # big red REFUSED stamp, gold EU stars.
    d.rectangle([x, y, x + w, y + h], fill=(210, 224, 238))
    # EU stars circle, top-LEFT — v3's stat chip sits top-right,
    # so the stars moved here (they used to hide behind the chip).
    for i in range(6):
        ang = i * math.pi / 3
        sx, sy = 24 + 14 * math.cos(ang), 14 + 10 * math.sin(ang)
        d.ellipse([x + sx - 2, y + sy - 2, x + sx + 2, y + sy + 2], fill=(255, 215, 0))
    d.polygon([(x + 60, y + 14), (x + 108, y + 10), (x + 108, y + 40),
               (x + 60, y + 44)], fill=(140, 30, 50))
    d.polygon([(x + 108, y + 10), (x + 156, y + 14), (x + 156, y + 44),
               (x + 108, y + 40)], fill=(160, 40, 60))
    for lx in [66, 116]:
        for ly in [20, 26, 32]:
            d.line([x + lx, y + ly, x + lx + 32, y + ly], fill=(230, 220, 210),
                   width=1)
    # red REFUSED stamp, rotated, over the right page — shrunk to
    # 64x20 and kept fully inside the art (the v2 stamp ran to the
    # art's edge and, stretched to the wider v3 tile, read as a
    # giant clipped blob). It sits below the chip zone (chip ends
    # ~y+21 in tile coords) so the two never overlap.
    stamp = Image.new("RGBA", (64, 20), (0, 0, 0, 0))
    sd = ImageDraw.Draw(stamp)
    sd.rectangle([2, 2, 61, 17], outline=(200, 50, 40), width=2)
    sd.text((32, 10), "REFUSED", font=F(SANS_B, 11), fill=(200, 50, 40),
            anchor="mm")
    stamp = stamp.rotate(-7, expand=True, resample=Image.BICUBIC)
    img.paste(stamp, (x + 100, y + 22), stamp)


def art_scaled(img, fn, x, y, w, h):
    """Render a v2 tile scene (drawn for 185x48) into a temp image,
    then stretch it to the wider v3 tile. Flat shapes stretch
    cleanly, and the resize is deterministic (PIL LANCZOS)."""
    tmp = Image.new("RGB", (185, 48), PAPER)
    td = ImageDraw.Draw(tmp)
    fn(tmp, td, 0, 0, 185, 48)
    tmp = tmp.resize((w, h), Image.LANCZOS)
    img.paste(tmp, (x, y))

# ------------------------------------------------- story data (31, Thursday 3 Dec 2026)
# Verified list from research-top10-20261204.md. Four stories cut
# from v2 (weakest first): India-NZ Test drawn, Chess Game 8 drawn,
# US ultra-processed foods definition, Denmark joins France nuclear
# pact. Kim + Mauritania move tiles -> heroes; 2C + India 850 move
# heroes -> index. 35 - 4 = 31.
#
# Hero numbers are the TRUE 3 December figures. #3's "24 dead" for
# Kyiv is the 2 December toll for all of Ukraine (mall 3 Dec: 4
# killed, 26 wounded); we print 25 dead across Ukraine instead —
# same drama, honest date.
HEROES = [
    dict(num=1, kicker="EUROPE \u00b7 WAR", chip="25 KILLED",
         head="Ukraine counts its dead: 25",
         body="Four killed, 26 wounded at the Obolon mall; third straight day of daytime strikes.",
         source="BBC \u00b7 REUTERS",
         badge="CONFIRMED", badge_color=TEAL, art=art_mall_flat),
    dict(num=2, kicker="AFRICA \u00b7 MIGRATION", chip="224 / 171",
         head="224 dead, 171 alive off Mauritania",
         body="A boat with 395 aboard from Senegal capsized; the toll is disputed.",
         source="BBC \u00b7 IOM",
         badge="REPORTED", badge_color=AMBER, art=art_boat_flat),
    dict(num=3, kicker="EAST ASIA \u00b7 DIPLOMACY", chip="15 YRS",
         head="Kim wraps up Beijing visit, takes train home",
         body="Visit ends after talks and tea with Xi; train home via Tianjin.",
         source="YONHAP \u00b7 BBC",
         badge="CONFIRMED", badge_color=TEAL, art=art_train_flat),
]

# 8 tiles, numbered 4-11. chip = small red stat on the art's
# top-right corner (like #3); kicker = number + region + topic on
# white paper below the art. No giant anchor on the art any more.
TILES = [
    dict(num=4, kicker="SOUTH ASIA \u00b7 DISASTER", chip="3,915",
         art=art_tile_flood,
         head="Nepal flood toll revised to 3,915",
         body="Missing since the August floods are declared dead.",
         source="GOVT", badge="OFFICIAL", badge_color=GREEN),
    dict(num=5, kicker="UNITED STATES \u00b7 TECH", chip="12 HRS",
         art=art_tile_hearing,
         head="Huang endures 12 hours of questions",
         body="Admits AI chips reached China; faces Congress.",
         source="REUTERS", badge="CONFIRMED", badge_color=TEAL),
    dict(num=6, kicker="MIDDLE EAST \u00b7 HUMANITARIAN", chip="20,000",
         art=art_tile_tents,
         head="Storm floods 20,000+ Gaza tents",
         body="Heavy rain floods the camps; 1.5 million displaced.",
         source="UN", badge="REPORTED", badge_color=AMBER),
    dict(num=7, kicker="MIDDLE EAST \u00b7 CONFLICT", chip="4 HURT",
         art=art_tile_riyadh,
         head="Houthi debris hits Riyadh tower",
         body="Four hurt as debris falls on a tower.",
         source="SPA", badge="CONFIRMED", badge_color=TEAL),
    dict(num=8, kicker="MIDDLE EAST \u00b7 ENERGY", chip="$95",
         art=art_tile_tanker,
         head="Mine blast hits Hormuz tanker",
         body="Iran claims a mine; the US disputes it. Brent ~$95.",
         source="REUTERS", badge="CLAIM", badge_color=AMBER),
    dict(num=9, kicker="OCEANIA \u00b7 DISASTER", chip="M5.3",
         art=art_tile_quake,
         head="M5.3 quake shakes Mackay",
         body="Offshore 12:21 local, 5 km deep; no tsunami.",
         source="GEOSCIENCE AU", badge="OFFICIAL", badge_color=GREEN),
    dict(num=10, kicker="SPACE \u00b7 SCIENCE", chip="20:14 UTC",
         art=art_tile_clipper,
         head="Clipper flies past Earth tonight",
         body="Closest 20:14 UTC, 3,200 km off Africa.",
         source="NASA", badge="OFFICIAL", badge_color=GREEN),
    dict(num=11, kicker="EUROPE \u00b7 POLITICS", chip="8 STEPS",
         art=art_tile_visa,
         head="EU curbs Russian visas",
         body="Eight-step plan cuts non-essential travel.",
         source="EU", badge="CONFIRMED", badge_color=TEAL),
]

# 20 index items, numbered 12-31. 2C and India 850 live here now
# (demoted from heroes — abstract/procedural, not hero material).
INDEX = [
    (12, "Rubio warns Ukraine war could spread"),
    (13, "Germany summons Russian ambassador"),
    (14, "Russian petrol output falls 24%"),
    (15, "UAE quits Sudan peace group"),
    (16, "Iran vows to break US blockade"),
    (17, "UN warns famine risk in 3 African states"),
    (18, "China patrols over East China Sea"),
    (19, "PNG rejects Bougainville independence"),
    (20, "India passes 850-seat bill, 33% quota"),
    (21, "November first month past 2\u00b0C"),
    (22, "WMO: strongest El Ni\u00f1o since 1950"),
    (23, "Gonz\u00e1lez returns to Venezuela"),
    (24, "Haiti retakes Carrefour power plant"),
    (25, "Canada export-permit system hacked"),
    (26, "US jobless claims 181k, a 57-year low"),
    (27, "Kim Keon Hee 5-year term upheld"),
    (28, "Ethiopia votes executive presidency"),
    (29, "BHP, Lundin approve $8.7bn mine"),
    (30, "EU charges Meta over AI scam ads"),
    (31, "Sri Lanka flood toll passes 350"),
]

SOURCES = ("AFP \u00b7 REUTERS \u00b7 AP \u00b7 BBC \u00b7 TOI \u00b7 COPERNICUS \u00b7 KCNA \u00b7 IOM \u00b7 NASA \u00b7 "
           "SPA \u00b7 GEOSCIENCE AUSTRALIA \u00b7 UN \u00b7 EU \u00b7 FIDE \u00b7 JAGRANJOSH")

NUMBERS = [
    ("25", "KILLED ACROSS", "UKRAINE"),
    ("224", "FEARED DEAD OFF", "MAURITANIA"),
    ("+2.05\u00b0C", "NOVEMBER ABOVE", "PRE-INDUSTRIAL"),
    ("850", "INDIA HOUSE SEATS", "33% WOMEN'S QUOTA"),
    ("3,915", "NEPAL MISSING DEAD", "AUGUST FLOODS"),
    ("20:14 UTC", "CLIPPER FLYBY", "3,200 KM OFF AFRICA"),
]

# region counts, must sum to 31 (matches the story list above)
REGIONS = [
    ("CLIMATE", 2, (46, 125, 50)),
    ("EUROPE", 6, (46, 90, 172)),
    ("MIDDLE EAST", 4, (200, 50, 40)),
    ("AMERICAS", 6, (14, 124, 107)),
    ("ASIA-PACIFIC", 8, (194, 94, 0)),
    ("AFRICA", 4, (123, 75, 166)),
    ("SPACE", 1, (107, 107, 107)),
]

# map pins, rescaled from the 1122 base geometry: map pasted at
# (28, 804), 360x110. 1 Kyiv, 2 Nouakchott, 3 Beijing, 4 Kathmandu,
# 5 Washington, 6 Gaza, 7 Riyadh, 8 Hormuz, 9 Mackay, 10 Brussels,
# 11 New Delhi, 12 Colombo. The Clipper is the 1 global story: it
# flies by tonight, so it is not pinned (like #3's note).
PINS_BASE = [
    (1, 234, 790), (2, 140, 824), (3, 298, 798), (4, 282, 806),
    (5, 120, 806), (6, 230, 812), (7, 242, 816), (8, 258, 814),
    (9, 330, 850), (10, 192, 788), (11, 272, 812), (12, 280, 828),
]
PIN_MAP_X0, PIN_MAP_Y0, PIN_MAP_W, PIN_MAP_H = 28, 771, 340, 123

# UTC timeline: the day's beats in the order they happened (schematic
# dots on a rule, like the top entries).
TIMELINE = [
    ("02:21", "Mackay quake"),
    ("06:00", "Kim leaves Beijing"),
    ("09:00", "India 850-seat bill"),
    ("11:00", "November 2\u00b0C confirmed"),
    ("13:00", "Kyiv mall struck"),
    ("16:00", "Houthi debris, Riyadh"),
    ("20:14", "Clipper flyby"),
]


def index_item(d, x, y, num, text, max_w):
    """One numbered index line at 13px; every item measured to fit one line."""
    f = F(SANS, 13)
    fb = F(SANS_B, 13)
    d.text((x, y), f"{num} ", font=fb, fill=RED)
    d.text((x + d.textlength(f"{num} ", font=fb), y), text, font=f, fill=INK)


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([6, 6, W - 7, H - 7], outline=INK, width=2)
    problems = []

    def check(cond, msg):
        if not cond:
            problems.append(msg)

    # top bar
    d.rectangle([28, 10, W - 28, 30], fill=CRIMSON)
    d.text((34, 13), "THE WORLD IN ONE DAY", font=F(SANS_B, 14), fill=(255, 255, 255))
    d.text((W - 34, 13), "31 STORIES \u00b7 11 DRAWN SCENES \u00b7 7 REGIONS \u00b7 THURSDAY 3 DECEMBER 2026",
           font=F(SANS_B, 12), fill=(255, 255, 255), anchor="rt")

    # giant date masthead (auto-fit, cap 76px)
    mast = "Thursday 3 December 2026"
    msize = 76
    while msize > 60:
        mf = ImageFont.truetype(MASTHEAD, msize)
        if d.textlength(mast, font=mf) <= 960:
            break
        msize -= 2
    d.text((512, 32), mast, font=mf, fill=INK, anchor="mt")
    check(msize >= 70, f"masthead shrank to {msize}px")
    d.text((512, 104), "25 dead across Ukraine \u00b7 224 dead off Mauritania \u00b7 Kim ends Beijing visit",
           font=F(SERIF_I, 17), fill=INK, anchor="mt")

    # numbers strip: 6 verified Thursday figures
    ny = 136
    d.line([28, ny - 6, W - 28, ny - 6], fill=INK, width=1)
    colw = (W - 56) // 6
    for i, (num, l1, l2) in enumerate(NUMBERS):
        cx = 28 + i * colw + colw // 2
        d.text((cx, ny), num, font=F(MASTHEAD_NUM, 28), fill=RED, anchor="mt")
        check(d.textlength(l1, font=F(SANS_B, 11)) <= colw, f"num strip l1 overflow: {l1}")
        check(d.textlength(l2, font=F(SANS_B, 11)) <= colw, f"num strip l2 overflow: {l2}")
        d.text((cx, ny + 30), l1, font=F(SANS_B, 11), fill=INK, anchor="mt")
        d.text((cx, ny + 43), l2, font=F(SANS_B, 11), fill=INK, anchor="mt")
        if i:
            d.line([28 + i * colw, ny, 28 + i * colw, ny + 54], fill=GREY, width=1)
    d.line([28, ny + 54, W - 28, ny + 54], fill=INK, width=1)

    # region counts bar (widths proportional to counts, total 31;
    # narrow segments get a 62px minimum so their 11px labels fit)
    ry = 194
    total = sum(c for _, c, _ in REGIONS)
    assert total == 31, total
    minw = 62
    flex = (W - 56) - minw * len(REGIONS)
    flex_total = sum(max(c - 1, 0) for _, c, _ in REGIONS)
    rx = 28
    for name, count, color in REGIONS:
        segw = minw + flex * max(count - 1, 0) / flex_total
        d.rectangle([rx, ry, rx + segw, ry + 15], fill=color)
        d.text((rx + segw / 2, ry + 2), f"{name} {count}", font=F(SANS_B, 11),
               fill=(255, 255, 255), anchor="mt")
        rx += segw

    # UTC timeline strip: 7 timed beats, schematic dots on a rule.
    ty = 213
    d.line([28, ty + 14, W - 28, ty + 14], fill=GREY, width=1)
    for i, (tm, lab) in enumerate(TIMELINE):
        cx = 80 + i * 144
        check(d.textlength(lab, font=F(SANS, 11)) <= 140, f"timeline label overflow: {lab}")
        d.ellipse([cx - 4, ty + 10, cx + 4, ty + 18], fill=RED)
        d.text((cx, ty + 1), tm, font=F(SANS_B, 12), fill=NAVY, anchor="mt")
        d.text((cx, ty + 20), lab, font=F(SANS, 11), fill=INK, anchor="mt")

    # 3 big heroes, FLAT art (96px), card 214px. Pills sit on clean
    # white paper at the bottom, never on the art; the only things
    # on the art are the small red number circle and the red stat
    # chip. Bodies are two lines, not one — #3's heroes breathe.
    hy, hh, hart = 250, 214, 96
    hw = (W - 56 - 2 * 10) // 3
    for i, hro in enumerate(HEROES):
        x = 28 + i * (hw + 10)
        y = hy
        d.rectangle([x, y, x + hw, y + hh], outline=INK, width=1)
        hro["art"](img, d, x + 1, y + 1, hw - 2, hart)
        num_circle(d, x + 17, y + 17, hro["num"])
        art_chip(d, x + hw - 7, y + hart - 6, hro["chip"])
        check(len(wrap(d, hro["head"], F(SERIF_B, 22), hw - 16)) <= 2,
              f"hero {hro['num']} headline >2 lines")
        check(len(wrap(d, hro["body"], F(SANS, 13), hw - 16)) <= 2,
              f"hero {hro['num']} body >2 lines")
        d.text((x + 8, y + hart + 4), hro["kicker"], font=F(SANS_B, 12), fill=RED)
        block(d, x + 8, y + hart + 20, hro["head"], F(SERIF_B, 22), hw - 16, 24, max_lines=2)
        block(d, x + 8, y + hart + 72, hro["body"], F(SANS, 13), hw - 16, 15, max_lines=2)
        d.text((x + 8, y + hh - 12), hro["source"], font=F(SANS, 11), fill=GREY)
        badge(d, x + hw - 8, y + hh - 14, hro["badge"], hro["badge_color"])

    # 8 tiles (4-11), 2 rows x 4 wide columns. Flat art strip on
    # top with a small red stat chip; kicker, headline and body on
    # white paper below; source + pill at the bottom, on white.
    tw = (W - 56 - 3 * 10) // 4
    th = 150
    for i, t in enumerate(TILES):
        r, c = divmod(i, 4)
        x = 28 + c * (tw + 10)
        y = 472 + r * (th + 8)
        d.rectangle([x, y, x + tw, y + th], outline=INK, width=1)
        art_scaled(img, t["art"], x + 1, y + 1, tw - 2, 48)
        art_chip(d, x + tw - 5, y + 21, t["chip"])
        kb = f"{t['num']} {t['kicker']}"
        check(d.textlength(kb, font=F(SANS_B, 11)) <= tw - 12, f"tile {t['num']} kicker overflow")
        d.text((x + 6, y + 53), kb, font=F(SANS_B, 11), fill=RED)
        check(len(wrap(d, t["head"], F(SANS_B, 18), tw - 12)) <= 2,
              f"tile {t['num']} headline >2 lines")
        check(len(wrap(d, t["body"], F(SANS, 12), tw - 12)) <= 2,
              f"tile {t['num']} body >2 lines")
        block(d, x + 6, y + 66, t["head"], F(SANS_B, 18), tw - 12, 19, max_lines=2)
        block(d, x + 6, y + 106, t["body"], F(SANS, 12), tw - 12, 14, max_lines=2)
        d.text((x + 6, y + 138), t["source"], font=F(SANS, 10), fill=GREY)
        badge(d, x + tw - 6, y + 136, t["badge"], t["badge_color"])

    # map + numbered index
    my = 788
    d.text((28, my), "WHERE IT HAPPENED \u2014 12 PINS", font=F(SANS_B, 13), fill=INK)
    d.text((W - 28, my), "ALSO ON THURSDAY 3 DECEMBER \u2014 20 MORE STORIES",
           font=F(SANS_B, 13), fill=RED, anchor="rt")
    map_w, map_h, map_x, map_y = 360, 110, 28, 804
    map_img = Image.open(MAP_PATH).resize((map_w, map_h), Image.LANCZOS)
    img.paste(map_img, (map_x, map_y))
    d.rectangle([map_x, map_y, map_x + map_w, map_y + map_h], outline=INK, width=1)
    for num, px, py in PINS_BASE:
        nx = map_x + (px - PIN_MAP_X0) * map_w / PIN_MAP_W
        ny2 = map_y + (py - PIN_MAP_Y0) * map_h / PIN_MAP_H
        d.ellipse([nx - 8, ny2 - 8, nx + 8, ny2 + 8], fill=RED,
                  outline=(255, 255, 255), width=1)
        d.text((nx, ny2), str(num), font=F(SANS_B, 11), fill=(255, 255, 255),
               anchor="mm")
    d.text((28, 918), "Clipper flies by tonight \u2014 not pinned.",
           font=F(SANS, 10), fill=GREY)
    colw2 = (W - 28 - (map_x + map_w + 8) - 8) // 2
    for i, (num, text) in enumerate(INDEX):
        col, row = divmod(i, 10)
        x = map_x + map_w + 8 + col * (colw2 + 8)
        y = map_y + row * 13
        iw = d.textlength(f"{num} ", font=F(SANS_B, 13)) + d.textlength(text, font=F(SANS, 13))
        check(iw <= colw2, f"index {num} overflow: {iw:.0f} > {colw2}")
        index_item(d, x, y, num, text, colw2)

    # one SOURCES line for the index stories
    _sw = d.textlength("SOURCES: ", font=F(SANS_B, 11))
    _tw = _sw + d.textlength(SOURCES, font=F(SANS, 11))
    _sx = 512 - _tw / 2
    check(_tw <= 968, f"sources line overflow: {_tw:.0f}")
    d.text((_sx, 940), "SOURCES: ", font=F(SANS_B, 11), fill=INK)
    d.text((_sx + _sw, 940), SOURCES, font=F(SANS, 11), fill=INK)

    # colophon + certainty legend
    d.text((512, 952),
           "Every story here happened, or was first reported, on Thursday 3 December 2026.",
           font=F(SANS, 11), fill=INK, anchor="mt")
    d.text((512, 964),
           "CERTAINTY \u2014 OFFICIAL = on the record \u00b7 CONFIRMED = 2+ outlets \u00b7 REPORTED = one outlet \u00b7 CLAIM = one side\u2019s account",
           font=F(SANS, 11), fill=INK, anchor="mt")

    # DATE CHECK footer (wrapped: label inline on line 1, body on lines 1-2)
    dy = 976
    dc = ("Not 3 December: Buffett died 1 Dec (96) \u00b7 Caine died 1 Dec (93) \u00b7 "
          "Kyiv embassy 2 Dec \u00b7 Kyiv toll 24 was 2 Dec \u00b7 Estonia shut 30 Nov \u00b7 "
          "Spain voted 29 Nov \u00b7 Alaska quake 29\u201330 Nov \u00b7 Mexico quake 30 Nov \u00b7 "
          "MLB lockout 1 Dec \u00b7 Kim arrived 1 Dec \u00b7 China space test Oct \u00b7 Gaia DR4 2 Dec.")
    words = dc.split()
    lines, cur, first = [], "", True
    lab = "DATE CHECK \u2014 "
    lab_w = d.textlength(lab, font=F(SANS_B, 11))
    for wd in words:
        maxw = (990 - 34 - lab_w) if first else (990 - 34)
        t = (cur + " " + wd).strip()
        if d.textlength(t, font=F(SANS, 11)) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = wd
            first = False
    if cur:
        lines.append(cur)
    check(len(lines) == 2, f"DATE CHECK wrapped to {len(lines)} lines, expected 2")
    box_h = 13 * len(lines) + 6
    d.rectangle([28, dy, W - 28, dy + box_h], outline=RED, width=2)
    d.text((34, dy + 2), lab, font=F(SANS_B, 11), fill=RED)
    d.text((34 + lab_w, dy + 2), lines[0], font=F(SANS, 11), fill=INK)
    if len(lines) > 1:
        d.text((34, dy + 15), lines[1], font=F(SANS, 11), fill=INK)
    check(dy + box_h <= 1017, "DATE CHECK crosses the bottom border")

    return img, msize, problems


def save_both(img):
    """Save RGB (max compression) and a 256-colour palette version; the
    smaller of the two becomes the entry image (tie-break is bytes)."""
    img.save(OUT_RGB, optimize=True, compress_level=9)
    pal = img.convert("P", palette=Image.ADAPTIVE, colors=256)
    pal.save(OUT_PAL, optimize=True)
    srgb = os.path.getsize(OUT_RGB)
    spal = os.path.getsize(OUT_PAL)
    print("rgb bytes:", srgb, "| palette bytes:", spal)
    return srgb, spal


if __name__ == "__main__":
    im, _ms, probs = render()
    print("masthead size:", _ms)
    print("OVERFLOWS:", len(probs))
    for p in probs:
        print("  OVERFLOW:", p)
    save_both(im)
    print("saved", im.size)
    if probs:
        raise SystemExit(1)
