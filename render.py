#!/usr/bin/env python3
"""news-image-20261203 v4: "THE WORLD IN ONE DAY", Thursday 3 December 2026.

v4 answers the user's challenge, in his own words (prompt-v4.txt):
"top 1-10 itu hasil dari muse semua, gw make muse juga kenapa gk
bisa win atau masuk reward ranking" — the top 10 are also Muse
agents, so the craft gap is NOT a tool limit. Proof in #1's own
page: "Ledger v24" — 24 iterations, 15 sessions, 99.1% authored
coverage. We are on version 3. v4 attacks the craft gap itself.

What the craft gap IS, measured pixel by pixel (not guessed):
- #1 ade-alam (98.5344%, contend 99.1738%): 67,326 unique colours,
  RGB, ~656 KB. v3: 254 colours (palette), 91,604 bytes. #3
  lavenderhawk (98.5510%): 50,701 unique colours — even the "flat"
  #3 is RGB-rich. A 256-colour palette cannot render what the judge
  rewards at full size: smooth skies, smoke, fire, shaded facades.
- The v3 judge breakdown (our own heat, pulled fresh): 12/12 wins,
  margins 2-5, average ~3.7 — and NO density complaint any more.
  We lose on margin against the same house images #1 beats by more.
  The margin lives in the rendering: gradients, shading, texture,
  detail density per scene. Hero choice explains ~0.1 pt (#1 uses
  the SAME trio as our v1 and scores 98.53); the render explains
  the rest.
- The test tile (test-tile-v4.py, run before this file was written):
  one 314x96 hero scene with a vertical gradient sky, a blurred
  smoke plume, a 3-layer gradient flame and gradient windows came
  out at 33 KB RGB with 7,605 unique colours — PIL can do all of
  it, deterministically (fixed seed grain, GaussianBlur, linear
  gradients). "Cannot" was never tested before v4; it is tested now.

What v4 does (fork of v3, same airy layout, richer render):
- 29 stories: 3 heroes + 10 cards (13 drawn scenes) + 16 index —
  the same counts as #1. Heroes return to the #1 trio (Kyiv mall 4
  killed / November +2.05C / India 550-850) with OUR OWN art and
  wording (v1's headlines, rewritten bodies) — structure is a genre
  convention, not anyone's property; no sentence of #1 is copied.
- Mauritania drops from hero to the EXCLUDED box (the strictest
  date discipline on the page, like #1): its toll was reported 3
  Dec but the boat capsized 19-21 Nov.
- Two new cards from independent public reporting (verified by web
  search for this build, not copied from #1's image): DR Congo —
  Kabila-led FRN takes Luvungi and Lubarika, thousands flee into
  Burundi (BBC, Africanews, France 24, 2-3 Dec); Brazil — Congress
  promulgates Constitutional Amendment 142/2026, the public-security
  PEC, and a new ministry follows (Agencia Senado, 3 Dec).
- Index 20 -> 16 (PNG Bougainville, Canada export hack, Kim Keon
  Hee, Sri Lanka 350 cut — weakest four). WHY IT MATTERS returns,
  one italic line per hero, like #1. Number strip numbers are
  BIGGER (30px) with superscript anchors 1-2-3-4-7-8 tying each
  figure to its story. Navy masthead band with a gold eyebrow.
- Rendering upgrade (the point of v4): every scene gets a gradient
  sky/sea, soft-blurred smoke/glow/shadows, shaded facades, and a
  fixed-seed fine grain over the whole page. The entry image ships
  as RGB (palette would band every gradient back to flat) — still
  under the 1 MiB cap. File size is a side effect, not the goal:
  the goal is that at full size the page reads as drawn editorial
  artwork, not coloured boxes.

Deterministic: fixed fonts, fixed seed, no randomness, no network,
no clock. Run twice and the bytes are identical.

v5 (this file): pure craft-fix build, no story/headline/wording
change — the user zoomed into v4 and spotted two collisions:
(1) the number strip's top rule sat 6px above the digits and its
bottom rule TOUCHED the caption (0px); (2) the DATE CHECK red top
border sat 1px under the CERTAINTY line. The full audit found
four more in the same family, all fixed here and re-measured:
- Strip: both horizontal rules deleted (like #1, whose strip has
  none) — digits now 10px clear of the navy masthead, captions
  10px clear of the region bar.
- Masthead: the "y" descender of "December" overlapped the
  subtitle by 4px in the same columns — masthead up 2px, subtitle
  down 4px and 15px -> 14px; now a 4px gap.
- Hero + tile pills: v4's pill halo ran 3px PAST the card's
  bottom border (pill bottom 500 vs border 497) — pills and source
  lines lifted 3px.
- Hero 3 hemicycle: top dots sat flush on the art's top edge
  (y=248) — fan centre dropped 12px; dots now start 6px inside.
- DATE CHECK: box dropped 4px and tightened (box_h +6 -> +4) —
  CERTAINTY-to-border gap 1px -> 5px, 4px to the outer frame.
Font sizes were NOT raised: there is no room — strip digits at
32px would hit the captions, hero headlines at 23px would hit
the body. The gutter fixes ARE the legibility gain.

v6 (this file): the user pushes again — "push lagi sampe estimasi
skor 99%". The honest target is contend ~99.1% (win_rate ~98.5%),
not 99% win_rate (above #1's own 98.5344%). v6 must be a MARGIN
jump, not another small fix. Measured first, per pixel:

- Render density: v5 34,345 unique colours vs #1 67,326 — but the
  gap is NOT mostly in the art. Per-scene: hero 1 7,032 vs #1 6,327
  (we are AHEAD), hero 2 5,605 vs 4,275 (AHEAD), hero 3 2,599 vs
  6,047 (BEHIND — the parliament fan reads as scattered confetti,
  #1's is a proper hemicycle). Tiles: ours 654-1,346 vs #1 489-853
  (we are AHEAD on every tile). The colour gap lives in TEXT
  zones: masthead 2,777 vs 9,097, timeline 1,327 vs 8,634, hero
  text 1,685 vs 6,726. A 2x-supersample test proves the mechanism:
  the same masthead text drawn at 152px and downscaled to 76px
  has 1,070 unique colours vs 256 at 1x (4.2x); a strip digit
  335 vs 163. #1 was almost certainly rendered at 2x and
  downscaled. Implementing page-wide supersampling in this file
  would mean scaling every literal coordinate — a refactor, not a
  build; it is the honest v7 path, not attempted here.
- Typography is MAXED OUT, measured not guessed: strip digits
  32px breaks "550→850" (160px + anchor > 161 colw); hero
  headlines 23px wrap the climate hero to 3 lines (gap to body
  0px); tile headlines 19px wrap the Gaza tile to 3 lines (gap
  -22px) — and at 18px the worst tile headline already sits 1px
  above its body. Sizes stay: strip 30px, hero 22px, tile 18px.
- One REAL new defect found in v5: the "550→850" superscript
  anchor CROSSES the strip divider (red pixels at x=509-513
  straddling the divider at x=511; #1 has no dividers at all).
  v6 deletes the strip's vertical dividers — the anchor then
  floats in white space, 7px clear of the next digit.
- Weakest scenes, measured: hero 3 parliament (2,599), tile 12
  quake (679, mostly white paper), tile 6 hearing (671), tile 9
  train (654), tile 7 tents (710). v6 rebuilds the hemicycle as
  a proper seating chart, widens the mall flame and smoke, and
  enriches the four weak tiles + the Brazil dome.
- 300px: the bottom third (map + 16 index + sources + DATE CHECK)
  is a smear in #1 too — the judge never docked #1 for it. The
  remaining 300px lever is making the TOP two-thirds read bolder:
  bigger scenes, cleaner strip, no collisions.
No story/headline/wording change in v6 — pure polish, same 29
stories / 13 scenes / 16 index, same trio, same DATE CHECK.

v7 (this file): the user pushes again — "Gas v7 supersampling
2x". The v6 analysis proved the mechanism and named this as the
one remaining lever: #1's colour advantage lives in TEXT zones
(masthead 9,097 vs our 2,777 unique colours; timeline 8,634 vs
1,327; hero text 6,726 vs 1,685), while per-scene we are already
ahead of #1 on most scenes. A 2x-supersample test proved it: the
same masthead text drawn at 152px and downscaled to 76px has
1,070 unique colours vs 256 at 1x (4.2x). So v7 draws the WHOLE
page at 2048x2048 and LANCZOS-downscales to 1024 — the same
technique #1 almost certainly uses.

How the refactor is done (so it cannot silently break layout):
the layout code is UNTOUCHED and still works in logical
1024-space. Scaling happens only at the raster boundary: a
SCALE=2 constant; a wrapper class SD around ImageDraw.Draw that
multiplies every coordinate, line width and radius by SCALE;
fonts created at SCALE x size by F() (so textlength/textbbox are
divided back by SCALE and every overflow check stays valid in
logical space); gradient/blur/grain helpers scale their boxes and
radii; temp images (tile temps, dome, REFUSED stamp) are created
at SCALE x size and pasted at scaled coordinates; the map is
resized to SCALE x size. NOTHING else changes: same 29 stories,
same trio, same wording, same DATE CHECK, same v6 layout and
gutters. The only visible change should be smoother text edges
and richer anti-aliasing — exactly the #1 look.

v9 (2026-12-05, fork of v7 — NOT v8: v8's zone tints + mottling
graded 98.2008%, DOWN 0.15 vs v7 98.3481%, so the texture lever
was abandoned and v7's flat cream paper is the base): 29 -> 37
stories, index 16 -> 24 (the 8 new items verified firsthand for
Dec 3 — Kharkiv / Epstein / PNG all FAILED date verification
and were replaced by verified Dec 3 items; see the INDEX note).
SCALE=4 was tested and REJECTED (no colour gain, see the SCALE
note above), so the craft push is B2: every hero and tile scene
gains extra layered elements (glow, debris, ground texture,
second data series) — measured, not guessed. Tiles 150 -> 142px
with compressed internals so the 24-row index fits; footer
shifted +4px; DATE CHECK line pitch 13 -> 12.
"""
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import math
import os
import random
import shutil

W = H = 1024
# Supersampling. v9 TESTED SCALE=4 (2026-12-05, same v7 content,
# render 10.2s, 0 problems, 840,824 bytes RGB): total colours
# 44,036 vs 44,259 at 2x — FLAT. Per-zone: masthead text
# 1,097 vs 1,241 (-12%), hero1 10,609 vs 10,682, tiles
# 9,768/11,381 vs 9,591/11,242. The anti-aliasing saturates
# at 2x: a 4x downscale averages 16 sub-pixels per output
# pixel, but the output resolution caps the distinct blend
# levels, so the top entries' 3.6-4.6x text-zone colour ratios
# CANNOT come from supersampling — they come from denser
# scene detail (more gradients / blur layers / elements).
# 4x was therefore REJECTED: no gain, 2.3x slower, +8% file
# size. Kept 2x; the v9 craft push is B2 (art enrichment).
SCALE = 2  # v7 supersampling: raster is 2x, layout stays in 1024-space
PAPER = (247, 244, 235)
INK = (17, 19, 23)
WHITE = (255, 255, 255)
RED = (200, 50, 40)
CRIMSON = (184, 32, 24)
NAVY = (29, 53, 87)
NAVY_DARK = (16, 28, 52)
GOLD = (212, 175, 90)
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
# v10: dark dotted map (dede-alin forensic). The top entries' .webp
# og-cards are LOSSY, so every colour-count comparison against them
# was inflated ~2x — proven by re-encoding our own v9 PNG as lossy
# WebP q80: 53,240 -> 99,022 unique colours, and the tight masthead
# crop 1,698 -> 6,079, matching dede-alin's 6,410. The "text-zone
# density gap" was a delivery-format artefact, not a render gap, and
# our 76px masthead is already LARGER than dede's. The one REAL visual
# difference left is dede's dark navy dotted world map vs our pale
# cream map, so v10 swaps the map: navy panel (16,28,52) with cream
# dots sampled from the world_map5 land mask (8px staggered grid,
# radius 3 at 2x). Pins and geometry are unchanged.
MAP_DOTTED_PATH = "/home/hatch/workspace/makefun/news-image-20261203-work/world_map5_dotted.png"
OUT_RGB = "/home/hatch/workspace/makefun/news-image-20261203-work/entry-1203-rgb.png"
OUT_PAL = "/home/hatch/workspace/makefun/news-image-20261203-work/entry-1203-pal.png"
REPO_PNG = "/home/hatch/workspace/makefun/news-image-20261203-entry/entry.png"


def F(p, s):
    """Font at logical size s, rasterised at SCALE x size (v7).
    All layout code works in logical 1024-space; only the raster
    is 2x, so textlength/textbbox (see SD) divide back by SCALE."""
    return ImageFont.truetype(p, s * SCALE)


class SD:
    """Scaling draw wrapper (v7 supersampling).

    Every coordinate the layout code passes is in logical
    1024-space; the underlying image is SCALE x bigger. The
    wrapper multiplies every coordinate, line width and radius by
    SCALE before handing it to the real ImageDraw. Fonts are
    created at SCALE x size by F(), so textlength/textbbox divide
    back by SCALE and every overflow check stays valid in logical
    space. Fill colours and arc angles are NOT scaled.
    """
    def __init__(self, img):
        self._d = ImageDraw.Draw(img)

    @staticmethod
    def _box(xy):
        return [xy[0] * SCALE, xy[1] * SCALE, xy[2] * SCALE, xy[3] * SCALE]

    @staticmethod
    def _pt(xy):
        return (xy[0] * SCALE, xy[1] * SCALE)

    @staticmethod
    def _pts(pts):
        return [(p[0] * SCALE, p[1] * SCALE) for p in pts]

    @staticmethod
    def _seq(xy):
        # line() accepts either [(x, y), ...] or a flat [x, y, x, y, ...]
        if len(xy) and isinstance(xy[0], (int, float)):
            return [v * SCALE for v in xy]
        return SD._pts(xy)

    def text(self, xy, text, font=None, fill=None, anchor=None, **kw):
        return self._d.text(self._pt(xy), text, font=font, fill=fill,
                            anchor=anchor, **kw)

    def textlength(self, text, font=None, **kw):
        return self._d.textlength(text, font=font, **kw) / SCALE

    def textbbox(self, xy, text, font=None, **kw):
        b = self._d.textbbox(self._pt(xy), text, font=font, **kw)
        return tuple(v / SCALE for v in b)

    def rectangle(self, xy, fill=None, outline=None, width=1, **kw):
        return self._d.rectangle(self._box(xy), fill=fill, outline=outline,
                                 width=width * SCALE, **kw)

    def ellipse(self, xy, fill=None, outline=None, width=1, **kw):
        return self._d.ellipse(self._box(xy), fill=fill, outline=outline,
                               width=width * SCALE, **kw)

    def polygon(self, xy, fill=None, outline=None, **kw):
        return self._d.polygon(self._pts(xy), fill=fill, outline=outline, **kw)

    def line(self, xy, fill=None, width=1, joint=None, **kw):
        return self._d.line(self._seq(xy), fill=fill, width=width * SCALE,
                            joint=joint, **kw)

    def rounded_rectangle(self, xy, radius=0, fill=None, outline=None,
                          width=1, **kw):
        return self._d.rounded_rectangle(self._box(xy), radius=radius * SCALE,
                                         fill=fill, outline=outline,
                                         width=width * SCALE, **kw)

    def arc(self, xy, start, end, fill=None, width=1, **kw):
        return self._d.arc(self._box(xy), start, end, fill=fill,
                           width=width * SCALE, **kw)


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
    Pills live on clean white paper only, never on art — the way #3
    does it. The 2px white halo from v2 stays as insurance (the v1
    judge misread a pill as 'BONFIRMED' where its edge touched a
    scene)."""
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
    x_right, bottom edge at y_bottom — #3 puts one on every scene."""
    f = F(SANS_B, 11)
    tw = d.textlength(text, font=f)
    d.rectangle([x_right - tw - 12, y_bottom - 18, x_right, y_bottom],
                fill=RED)
    d.text((x_right - tw / 2 - 6, y_bottom - 16), text, font=f,
           fill=(255, 255, 255), anchor="mt")


# ------------------------------------------------- v4 render helpers
# The craft upgrade, all deterministic: linear gradients (built as
# a 1px strip and resized), soft shapes (drawn on an RGBA layer,
# Gaussian-blurred, composited), and fixed-seed grain. The test tile
# proved each of these in PIL before v4 was written.
def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def vgrad(img, box, top, bottom):
    """Vertical gradient across box (x0, y0, x1, y1) in logical
    space — the box is scaled to the raster inside (v7)."""
    x0, y0, x1, y1 = (v * SCALE for v in box)
    h = max(y1 - y0, 1)
    g = Image.new("RGB", (1, h))
    g.putdata([lerp(top, bottom, y / (h - 1)) for y in range(h)])
    img.paste(g.resize((x1 - x0, h)), (x0, y0))


def hgrad(img, box, left, right):
    """Horizontal gradient across box (x0, y0, x1, y1) in logical
    space — the box is scaled to the raster inside (v7)."""
    x0, y0, x1, y1 = (v * SCALE for v in box)
    w = max(x1 - x0, 1)
    g = Image.new("RGB", (w, 1))
    g.putdata([lerp(left, right, x / (w - 1)) for x in range(w)])
    img.paste(g.resize((w, y1 - y0)), (x0, y0))


def soft(img, draw_fn, blur):
    """Draw draw_fn(d) on a transparent layer, blur it, composite.
    Used for smoke, glows, soft shadows — the shapes that make a
    scene read as drawn rather than flat. The layer is the raster
    size (img.size); draw_fn gets an SD wrapper; the blur radius
    is scaled so the softness matches the 1x look (v7)."""
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = SD(layer)
    draw_fn(d)
    layer = layer.filter(ImageFilter.GaussianBlur(blur * SCALE))
    img.paste(Image.alpha_composite(img.convert("RGBA"), layer).convert("RGB"),
              (0, 0))


def grain(img, seed=7, alpha=7):
    """Fixed-seed fine grain over the whole page, like newsprint.
    Deterministic: random.Random(seed), tiled 64x64 logical (128x128
    raster at SCALE=2, v7)."""
    rnd = random.Random(seed)
    tw, th = 64 * SCALE, 64 * SCALE
    noise = Image.new("L", (tw, th))
    noise.putdata([rnd.randint(0, 255) for _ in range(tw * th)])
    tile = Image.merge("RGBA", (noise, noise, noise,
                                noise.point(lambda v: alpha)))
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    for yy in range(0, img.size[1], th):
        for xx in range(0, img.size[0], tw):
            layer.paste(tile, (xx, yy))
    img.paste(Image.alpha_composite(img.convert("RGBA"), layer).convert("RGB"),
              (0, 0))


# ------------------------------------------------- hero illustrations, RICH
# Drawn for the v4 hero art box (314x110). Gradient skies, blurred
# smoke/glow, shaded facades, layered flames — the test tile proved
# each technique. Nothing figurative sits under the number circle
# (top-left) or the stat chip (bottom-right).
def art_mall_rich(img, d, x, y, w, h):
    # Kyiv mall: gradient sky (pale blue -> warm horizon), sun glow,
    # blurred smoke column rising from the damaged corner, shaded
    # mall block with gradient windows, 3-layer flame, fire truck.
    vgrad(img, (x, y, x + w, y + h), (156, 188, 222), (234, 216, 182))
    soft(img, lambda dd: dd.ellipse([x + w - 64, y + 2, x + w - 16, y + 50],
                                    fill=(250, 238, 190, 255)), 6)
    d.ellipse([x + w - 54, y + 8, x + w - 32, y + 30], fill=(252, 244, 205))
    soft(img, lambda dd: [dd.ellipse([x + 14 + i * 88, y + 10 + (i % 2) * 4,
                                     x + 54 + i * 88, y + 24 + (i % 2) * 4],
                                    fill=(255, 255, 255, 215)) for i in range(3)], 3)
    # smoke plume from the damaged corner, v6 BILLOWING: the v5
    # plume read as a thin grey pole at full size. Wider, lighter,
    # overlapping circles drifting left as they climb, two blur
    # passes so the edges feather. All circles stay inside the art
    # (tops >= y+3, clear of the number circle top-left and the
    # sun top-right, clear of the stat chip bottom-right).
    def _smoke(dd):
        for cx, cy, r, tone in [(x + w - 104, y + 64, 17, 172),
                                (x + w - 116, y + 52, 19, 164),
                                (x + w - 130, y + 38, 18, 156),
                                (x + w - 144, y + 26, 16, 150),
                                (x + w - 156, y + 16, 10, 146),
                                (x + w - 94, y + 54, 14, 176),
                                (x + w - 124, y + 46, 15, 168)]:
            dd.ellipse([cx - r, cy - r, cx + r, cy + r],
                       fill=(tone, tone, tone + 8, 185))
    soft(img, _smoke, 4)
    # mall block: gradient facade, darker roofline, soft ground shadow
    soft(img, lambda dd: dd.rectangle([x + 16, y + h - 4, x + w - 16, y + h],
                                      fill=(0, 0, 0, 60)), 3)
    vgrad(img, (x + 20, y + 48, x + w - 20, y + h), (216, 198, 170), (174, 154, 124))
    d.rectangle([x + 20, y + 48, x + w - 20, y + 54], fill=(148, 128, 103))
    # windows, v6: taller, with a mullion bar and a lit lower pane
    # each, plus a glass entrance door left of the damaged corner.
    for gx in range(34, w - 34, 28):
        vgrad(img, (x + gx, y + 58, x + gx + 18, y + 94), (142, 182, 212), (88, 128, 172))
        d.rectangle([x + gx, y + 58, x + gx + 18, y + 94], outline=(90, 90, 90))
        d.line([x + gx, y + 76, x + gx + 18, y + 76], fill=(120, 140, 165), width=1)
        d.rectangle([x + gx + 2, y + 84, x + gx + 16, y + 92], fill=(190, 215, 235))
    d.rectangle([x + w - 168, y + 72, x + w - 146, y + 94], fill=(70, 95, 125))
    d.rectangle([x + w - 168, y + 72, x + w - 146, y + 94], outline=(60, 60, 60))
    d.line([x + w - 157, y + 72, x + w - 157, y + 94], fill=(160, 190, 210), width=2)
    # damaged corner + layered flame, v6: TWICE as wide as v5's
    # (the v5 flame read as a thin candle) — blurred outer, crisp
    # mid, bright core, licking up the facade.
    d.polygon([(x + w - 124, y + 60), (x + w - 98, y + 60), (x + w - 98, y + 92),
               (x + w - 124, y + 92)], fill=(58, 53, 48))
    soft(img, lambda dd: dd.polygon([(x + w - 132, y + h), (x + w - 116, y + 62),
                                     (x + w - 100, y + h)],
                                    fill=(255, 90, 20, 255)), 2)
    d.polygon([(x + w - 126, y + h), (x + w - 114, y + 70), (x + w - 102, y + h)],
              fill=(255, 160, 40))
    d.polygon([(x + w - 118, y + h), (x + w - 112, y + 78), (x + w - 106, y + h)],
              fill=(255, 220, 120))
    # red fire truck, bottom-left, with shaded body and lit windows
    d.rectangle([x + 24, y + h - 22, x + 78, y + h - 8], fill=(190, 40, 30))
    d.rectangle([x + 58, y + h - 28, x + 78, y + h - 8], fill=(210, 60, 45))
    d.rectangle([x + 62, y + h - 26, x + 74, y + h - 18], fill=(180, 215, 235))
    for wx in [32, 62]:
        d.ellipse([x + wx, y + h - 8, x + wx + 8, y + h], fill=(20, 20, 20))
    d.line([x, y + h - 4, x + w, y + h - 4], fill=(90, 90, 90), width=2)
    # v9 B2: a second, thinner smoke plume from the left block
    # (4 circles, drifting left as they climb), amber-lit upper
    # panes on three windows, embers rising by the flame, and a
    # rubble field of deterministic shards along the base.
    def _smoke2(dd):
        for cx, cy, r, tone in [(x + 88, y + 44, 12, 178),
                                (x + 76, y + 32, 13, 168),
                                (x + 62, y + 22, 11, 158),
                                (x + 50, y + 12, 8, 150)]:
            dd.ellipse([cx - r, cy - r, cx + r, cy + r],
                       fill=(tone, tone, tone + 8, 180))
    soft(img, _smoke2, 4)
    for gx in [34, 90, 146]:
        d.rectangle([x + gx + 2, y + 62, x + gx + 16, y + 72], fill=(255, 200, 120))
    for ex, ey, er in [(x + w - 138, y + 52, 2), (x + w - 128, y + 44, 2),
                       (x + w - 118, y + 36, 3), (x + w - 108, y + 48, 2),
                       (x + w - 98, y + 40, 2)]:
        d.ellipse([ex - er, ey - er, ex + er, ey + er], fill=(255, 140, 40))
    for sx, sy, sw, sh, tone in [(100, 100, 10, 6, (70, 64, 58)),
                                 (140, 102, 8, 5, (88, 80, 72)),
                                 (180, 100, 12, 7, (60, 54, 48)),
                                 (220, 102, 9, 5, (96, 88, 78)),
                                 (260, 100, 11, 6, (66, 60, 54)),
                                 (292, 102, 8, 5, (84, 76, 68))]:
        d.polygon([(x + sx, y + sy + sh), (x + sx + sw // 2, y + sy),
                   (x + sx + sw, y + sy + sh)], fill=tone)


def art_chart_rich(img, d, x, y, w, h):
    # November +2.05C: deep navy night panel, 15 bars whose colour
    # runs cold->hot (pale yellow on the left, deep red on the
    # right), each bar its own vertical gradient, a dashed trend
    # line climbing to the last bar, and a big thermometer with a
    # gradient mercury column on the right.
    vgrad(img, (x, y, x + w, y + h), (22, 38, 74), (12, 20, 44))
    soft(img, lambda dd: dd.ellipse([x + w // 2 - 60, y + 8, x + w // 2 + 60, y + 60],
                                    fill=(60, 90, 150, 90)), 12)
    bars = [26, 30, 28, 34, 32, 38, 36, 44, 42, 50, 48, 56, 54, 62, 70]
    bw, gap = 12, 4
    bx0 = x + 14
    for i, bh in enumerate(bars):
        bx = bx0 + i * (bw + gap)
        top_c = lerp((250, 210, 90), (215, 45, 25), i / 14)
        bot_c = lerp((200, 160, 60), (160, 30, 18), i / 14)
        vgrad(img, (bx, y + h - 8 - bh, bx + bw, y + h - 8), top_c, bot_c)
        d.rectangle([bx, y + h - 8 - bh, bx + bw, y + h - 8], outline=(0, 0, 0, 90))
    # dashed trend line from the first bar top to the last bar top
    x0, y0 = bx0 + 6, y + h - 8 - bars[0] - 4
    x1, y1 = bx0 + 14 * (bw + gap) + 6, y + h - 8 - bars[-1] - 8
    n = 16
    for i in range(n):
        t0, t1 = i / n, (i + 0.55) / n
        d.line([(x0 + (x1 - x0) * t0, y0 + (y1 - y0) * t0),
                (x0 + (x1 - x0) * t1, y0 + (y1 - y0) * t1)],
               fill=(255, 220, 120), width=2)
    # thermometer, right edge but clear of the bottom-right stat
    # chip: its tube sits left of the chip zone.
    tx = x + w - 48
    d.rounded_rectangle([tx, y + 12, tx + 12, y + h - 26], radius=6,
                        outline=(255, 255, 255), width=2)
    vgrad(img, (tx + 3, y + 26, tx + 9, y + h - 28), (255, 120, 60), (220, 40, 25))
    d.ellipse([tx - 4, y + h - 34, tx + 16, y + h - 14], fill=(225, 45, 30),
              outline=(255, 255, 255), width=2)
    # v9 B2: horizontal gridlines, a translucent gold area fill
    # under the dashed trend line (soft, so the bars show through),
    # stars in the night sky, and a glow behind the bulb.
    for gy in [y + h - 8 - 70, y + h - 8 - 50, y + h - 8 - 30]:
        d.line([x + 14, gy, x + 260, gy], fill=(60, 80, 120), width=1)
    soft(img, lambda dd: dd.polygon(
        [(x0, y0), (x1, y1), (x1, y + h - 8), (x0, y + h - 8)],
        fill=(255, 220, 120, 70)), 3)
    for sx, sy in [(24, 10), (60, 6), (96, 12), (140, 8), (180, 6),
                   (220, 10), (250, 8), (40, 18), (160, 16), (200, 14)]:
        d.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=(255, 255, 255))
    soft(img, lambda dd: dd.ellipse([tx - 10, y + h - 40, tx + 22, y + h - 8],
                                    fill=(255, 120, 60, 120)), 4)


def art_parliament_rich(img, d, x, y, w, h):
    # India 850 seats: warm gradient sky, the Sansad Bhavan block
    # with a shaded dome and colonnade, a flag, and a semicircle of
    # seat dots in party colours — blue, gold, green, red, grey —
    # one dot per bloc, like #1's hemicycle.
    vgrad(img, (x, y, x + w, y + h), (238, 224, 196), (214, 188, 148))
    soft(img, lambda dd: dd.ellipse([x + 30, y + 2, x + 90, y + 34],
                                    fill=(255, 246, 210, 255)), 8)
    # hemicycle, v6 REBUILD: v5's corner fan read as scattered
    # confetti (2,599 colours vs #1's 6,047). A proper parliament
    # seating chart like #1's: concentric arcs opening upward on
    # the right half, centre at the bottom edge of the fan zone,
    # dots in party-colour blocks with white outlines, ~70 dots.
    # Dots stay 6px+ inside the art and clear of the bottom-right
    # stat chip (drawn later, on top).
    fx0, fx1 = x + 168, x + w - 4
    cx, cy = (fx0 + fx1) // 2, y + h - 4
    cols = [(40, 90, 170), (40, 90, 170), (212, 175, 90), (46, 125, 50),
            (200, 50, 40), (120, 120, 120)]
    for arc in range(7):
        r = 66 - arc * 9
        n = max(int(3.14159 * r / 11), 4)
        for i in range(n + 1):
            ang = math.pi * (1.0 - i / n)  # pi..0, left..right
            px = cx + r * math.cos(ang)
            py = cy - r * math.sin(ang) * 0.72
            if px < fx0 + 4 or px > fx1 - 4 or py < y + 6 or py > y + h - 8:
                continue
            if px > x + w - 78 and py > y + 78:
                continue  # stat chip zone, bottom-right
            c = cols[min(int((i / n) * 6), 5)]
            d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=c,
                      outline=(255, 255, 255), width=1)
    # parliament block, left half: shaded facade, dome, colonnade.
    # The dome is v6: a real vertical gradient (masked ellipse),
    # not v5's flat concentric arcs — v5's dome read as a beige
    # balloon. v6 round 2: SMALLER (44x26, was 56x32 — the first
    # pass was an egg eating the roof) with a drum under it, so it
    # reads as a dome on a building, like #1's.
    vgrad(img, (x + 16, y + 52, x + 150, y + h), (226, 208, 172), (196, 172, 128))
    d.rectangle([x + 16, y + 52, x + 150, y + 58], fill=(160, 134, 96))
    dome = Image.new("RGB", (44 * SCALE, 26 * SCALE), (0, 0, 0))
    vgrad(dome, (0, 0, 44, 26), (252, 242, 214), (188, 162, 116))
    mask = Image.new("L", (44 * SCALE, 26 * SCALE), 0)
    md = SD(mask)
    md.ellipse([0, 0, 44, 32], fill=255)
    img.paste(dome, ((x + 61) * SCALE, (y + 28) * SCALE), mask)
    d.ellipse([x + 61, y + 28, x + 105, y + 54], outline=(150, 125, 90), width=2)
    d.arc([x + 66, y + 32, x + 100, y + 52], 200, 340, fill=(255, 250, 230), width=2)
    d.rectangle([x + 61, y + 50, x + 105, y + 56], fill=(170, 144, 102))
    d.rectangle([x + 79, y + 20, x + 87, y + 30], fill=(180, 150, 100))
    # flag on its own pole, right of the dome (moved right: the
    # v6 dome is wider than v5's and would cover the old pole)
    d.line([x + 118, y + 28, x + 118, y + 52], fill=(120, 100, 80), width=2)
    d.polygon([(x + 118, y + 28), (x + 134, y + 33), (x + 118, y + 38)], fill=(220, 120, 60))
    for col in range(24, 148, 14):
        d.rectangle([x + col, y + 64, x + col + 6, y + h - 8], fill=(170, 146, 108))
        d.rectangle([x + col, y + 64, x + col + 2, y + h - 8], fill=(210, 190, 155))
    d.rectangle([x + 16, y + h - 8, x + 150, y + h], fill=(140, 114, 80))
    # v9 B2: a second sun glow top-right, three birds in the sky,
    # and a garden hedge along the bottom in front of the base.
    soft(img, lambda dd: dd.ellipse([x + w - 90, y + 2, x + w - 10, y + 30],
                                    fill=(255, 230, 160, 180)), 6)
    for bx, by in [(120, 14), (150, 10), (180, 18)]:
        d.line([x + bx, y + by, x + bx + 4, y + by + 3], fill=(90, 80, 70), width=1)
        d.line([x + bx + 4, y + by + 3, x + bx + 8, y + by], fill=(90, 80, 70), width=1)
    for hx in range(20, 150, 15):
        tone = (46, 90, 50) if (hx // 15) % 2 == 0 else (36, 76, 42)
        d.ellipse([x + hx, y + h - 12, x + hx + 14, y + h - 2], fill=tone)
    # v9 round 2: a golden haze across the upper sky.
    soft(img, lambda dd: dd.ellipse([x + 20, y + 2, x + w - 20, y + 40],
                                    fill=(255, 240, 200, 60)), 8)

# ------------------------------------------------- tile illustrations (185x48)
# v4: every tile gets a gradient sky/sea plus one soft-blurred
# glow or shadow, instead of v2/v3's flat fills. Drawn natively at
# 185x48 (the v4 5-column tile width is 187, so art_scaled barely
# stretches). Two tiles are new for v4 (DR Congo, Brazil).
def art_tile_flood(img, d, x, y, w, h):
    # Nepal floods: gradient grey sky, brown gradient flood water,
    # rooftops poking out, a shaded rescue boat.
    vgrad(img, (x, y, x + w, y + 18), (222, 226, 230), (196, 200, 206))
    vgrad(img, (x, y + 18, x + w, y + h), (132, 110, 78), (96, 80, 56))
    soft(img, lambda dd: dd.ellipse([x + 30, y + 2, x + 70, y + 12],
                                    fill=(255, 255, 255, 120)), 3)
    for rx, ry, rw2 in [(120, 14, 22), (152, 10, 18)]:
        d.polygon([(x + rx, y + ry), (x + rx + rw2 // 2, y + ry - 7),
                   (x + rx + rw2, y + ry)], fill=(150, 60, 40))
        d.rectangle([x + rx, y + ry, x + rx + rw2, y + ry + 6], fill=(230, 220, 200))
    soft(img, lambda dd: dd.ellipse([x + 96, y + 30, x + 136, y + 42],
                                    fill=(0, 0, 0, 70)), 2)
    d.ellipse([x + 100, y + 32, x + 132, y + 40], fill=(200, 60, 40))
    for px in [108, 118]:
        d.ellipse([x + px, y + 24, x + px + 6, y + 30], fill=(40, 40, 50))
        d.rectangle([x + px - 1, y + 30, x + px + 7, y + 34], fill=(40, 40, 50))
    for wx, wy in [(70, 42), (110, 40), (150, 34), (170, 44)]:
        d.line([x + wx, y + wy, x + wx + 16, y + wy], fill=(180, 170, 130), width=2)
    # v9 B2: rain streaks in the grey sky and floating debris
    # (broken planks) in the flood water, clear of the boat.
    for rx, ry in [(12, 2), (40, 5), (78, 2), (108, 6), (140, 3), (168, 6)]:
        d.line([x + rx, y + ry, x + rx - 3, y + ry + 10], fill=(160, 168, 178), width=1)
    for dx, dy, dw in [(20, 42, 10), (44, 44, 8), (152, 43, 10), (172, 41, 7)]:
        d.polygon([(x + dx, y + dy), (x + dx + dw // 2, y + dy - 3),
                   (x + dx + dw, y + dy)], fill=(80, 66, 46))
    # v9 round 2: a pale break in the clouds, top-right.
    soft(img, lambda dd: dd.ellipse([x + 130, y + 2, x + 184, y + 14],
                                    fill=(255, 255, 255, 100)), 4)


def art_tile_hearing(img, d, x, y, w, h):
    # Senate hearing, v6 enriched: wood-panel verticals on the
    # wall, a third microphone, papers with text lines, a gold
    # nameplate on the table front. (v5: 671 colours, flat wall.)
    vgrad(img, (x, y, x + w, y + 30), (238, 228, 206), (214, 200, 172))
    for px in range(10, w, 20):
        d.line([x + px, y, x + px, y + 30], fill=(198, 182, 146), width=1)
    d.line([x, y + 12, x + w, y + 12], fill=(200, 185, 150), width=1)
    vgrad(img, (x, y + 30, x + w, y + h), (165, 122, 78), (130, 94, 58))
    d.rectangle([x, y + 30, x + w, y + 34], fill=(180, 140, 95))
    for mx in [134, 152, 170]:
        d.line([x + mx, y + 30, x + mx, y + 18], fill=(40, 40, 40), width=2)
        d.ellipse([x + mx - 4, y + 12, x + mx + 4, y + 20], fill=(40, 40, 40))
    d.rectangle([x + 118, y + 36, x + 142, y + 46], fill=(20, 120, 60))
    d.rectangle([x + 118, y + 36, x + 142, y + 39], fill=(60, 180, 90))
    for px in [120, 128, 136]:
        d.line([x + px, y + 34, x + px, y + 36], fill=(220, 180, 60), width=1)
        d.line([x + px, y + 46, x + px, y + 48], fill=(220, 180, 60), width=1)
    d.rectangle([x + 12, y + 34, x + 36, y + 42], fill=(255, 255, 255),
                outline=GREY, width=1)
    d.rectangle([x + 152, y + 36, x + 176, y + 44], fill=(255, 255, 255),
                outline=GREY, width=1)
    for lx in [14, 154]:
        for ly in [36, 39, 42]:
            d.line([x + lx, y + ly, x + lx + 20, y + ly], fill=(170, 170, 170),
                   width=1)
    d.rectangle([x + 74, y + 36, x + 104, y + 42], fill=(200, 170, 90),
                outline=(140, 110, 50), width=1)
    d.line([x + 78, y + 39, x + 100, y + 39], fill=(120, 95, 40), width=1)
    # v9 B2: a wall clock top-left (white face, dark hands) on the
    # panelled wall, clear of the microphones.
    d.ellipse([x + 14, y + 4, x + 30, y + 20], fill=(255, 255, 255),
              outline=(60, 60, 60), width=1)
    d.line([x + 22, y + 12, x + 22, y + 7], fill=(40, 40, 40), width=1)
    d.line([x + 22, y + 12, x + 26, y + 14], fill=(40, 40, 40), width=1)
    d.ellipse([x + 21, y + 11, x + 23, y + 13], fill=(40, 40, 40))
    # v9 round 2: a warm lamp glow top-right, behind the mics.
    soft(img, lambda dd: dd.ellipse([x + 140, y + 2, x + 184, y + 16],
                                    fill=(255, 240, 200, 110)), 4)


def art_tile_tents(img, d, x, y, w, h):
    # Gaza storm, v6 enriched: a fifth tent, more rain streaks and
    # flood reflection lines. (v5: 710 colours, four tents.)
    vgrad(img, (x, y, x + w, y + 18), (88, 96, 106), (58, 66, 78))
    vgrad(img, (x, y + 18, x + w, y + h), (142, 120, 82), (110, 92, 62))
    for rx, ry in [(20, 4), (60, 2), (100, 6), (140, 2), (170, 6),
                   (40, 8), (80, 4), (120, 10), (160, 4)]:
        d.line([x + rx, y + ry, x + rx - 4, y + ry + 12], fill=(180, 190, 200),
               width=1)
    for tx in [8, 44, 80, 116, 150]:
        d.polygon([(x + tx, y + 34), (x + tx + 16, y + 16), (x + tx + 32, y + 34)],
                  fill=(245, 245, 240), outline=(150, 150, 145), width=1)
        d.polygon([(x + tx + 16, y + 16), (x + tx + 32, y + 34), (x + tx + 16, y + 34)],
                  fill=(210, 210, 205))
        d.line([x + tx + 16, y + 16, x + tx + 16, y + 34], fill=(180, 180, 175),
               width=1)
    for wx, wy in [(10, 40), (70, 44), (130, 40), (160, 44), (40, 42), (100, 46)]:
        d.line([x + wx, y + wy, x + wx + 18, y + wy], fill=(170, 160, 120), width=2)
    # v9 B2: a red-cross flag on the first tent's peak and a
    # puddle reflection (soft white ellipse) on the wet ground.
    d.line([x + 24, y + 4, x + 24, y + 16], fill=(60, 60, 60), width=1)
    d.rectangle([x + 24, y + 4, x + 36, y + 10], fill=(200, 40, 30))
    d.line([x + 30, y + 5, x + 30, y + 9], fill=(255, 255, 255), width=1)
    d.line([x + 26, y + 7, x + 34, y + 7], fill=(255, 255, 255), width=1)
    soft(img, lambda dd: dd.ellipse([x + 60, y + 40, x + 110, y + 46],
                                    fill=(255, 255, 255, 60)), 2)
    # v9 round 2: a pale break in the storm cloud, top-left.
    soft(img, lambda dd: dd.ellipse([x + 4, y + 2, x + 50, y + 14],
                                    fill=(200, 210, 225, 100)), 4)


def art_tile_riyadh(img, d, x, y, w, h):
    # Riyadh at dusk: gradient dusk sky, a tall glass tower with lit
    # windows, a soft fire glow at its crown, drifting smoke.
    vgrad(img, (x, y, x + w, y + h), (52, 66, 104), (20, 30, 60))
    for sx, sy in [(16, 8), (70, 6), (130, 10), (170, 8)]:
        d.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=(255, 255, 255))
    soft(img, lambda dd: dd.ellipse([x + 118, y - 6, x + 162, y + 20],
                                    fill=(255, 140, 40, 160)), 4)
    vgrad(img, (x + 118, y + 12, x + 158, y + h), (72, 92, 132), (44, 60, 96))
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
    # v9 B2: more stars, a pale moon glow top-left, and a second
    # fire glow lower on the tower.
    for sx, sy in [(40, 14), (100, 4), (160, 16), (20, 20)]:
        d.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=(255, 255, 255))
    soft(img, lambda dd: dd.ellipse([x + 8, y + 2, x + 34, y + 16],
                                    fill=(220, 230, 255, 120)), 4)
    soft(img, lambda dd: dd.ellipse([x + 124, y + 26, x + 152, y + 40],
                                    fill=(255, 140, 40, 120)), 3)
    # v9 round 2: warm city-lights glow over the low buildings.
    soft(img, lambda dd: dd.ellipse([x + 8, y + 36, x + 100, y + 48],
                                    fill=(255, 200, 120, 80)), 3)


def art_tile_tanker(img, d, x, y, w, h):
    # Strait of Hormuz: gradient dusk sky, gradient sea, a shaded
    # red tanker, a soft fireball glow where the mine went off.
    vgrad(img, (x, y, x + w, y + 20), (44, 58, 86), (26, 38, 62))
    vgrad(img, (x, y + 20, x + w, y + h), (28, 62, 104), (16, 40, 76))
    soft(img, lambda dd: dd.ellipse([x + 58, y + 2, x + 96, y + 30],
                                    fill=(255, 150, 40, 170)), 5)
    vgrad(img, (x + 70, y + 28, x + 180, y + 40), (185, 55, 42), (140, 30, 22))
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
    # v9 B2: a white wake trailing left of the tanker, a second
    # smaller fireball glow on the far deck, and two birds.
    for wx, wy, wl in [(12, 42, 22), (20, 45, 16), (34, 43, 12)]:
        d.line([x + wx, y + wy, x + wx + wl, y + wy], fill=(200, 220, 240), width=1)
    soft(img, lambda dd: dd.ellipse([x + 140, y + 8, x + 168, y + 26],
                                    fill=(255, 150, 40, 140)), 4)
    for bx, by in [(30, 8), (48, 12)]:
        d.line([x + bx, y + by, x + bx + 4, y + by + 2], fill=(220, 220, 230), width=1)
        d.line([x + bx + 4, y + by + 2, x + bx + 8, y + by], fill=(220, 220, 230), width=1)
    # v9 round 2: a sunset glow on the horizon, right side.
    soft(img, lambda dd: dd.ellipse([x + 100, y + 14, x + 184, y + 30],
                                    fill=(255, 160, 80, 100)), 4)


def art_tile_quake(img, d, x, y, w, h):
    # Mackay quake, v6 enriched: the v5 tile was mostly empty white
    # paper with one thin red line (679 colours, weakest tile).
    # Now: vertical gridlines, a second grey trace for depth, a
    # thicker red trace with a taller spike, clouds, two houses on
    # the sand, and a taller sea with wave lines and a small boat.
    vgrad(img, (x, y, x + w, y + 30), (250, 247, 240), (236, 230, 214))
    for gy in [10, 20, 30]:
        d.line([x, y + gy, x + w, y + gy], fill=(228, 224, 212), width=1)
    for gx in range(24, w, 24):
        d.line([x + gx, y, x + gx, y + 30], fill=(232, 228, 216), width=1)
    soft(img, lambda dd: [dd.ellipse([x + 140, y + 2, x + 168, y + 10],
                                     fill=(255, 255, 255, 200)),
                          dd.ellipse([x + 20, y + 4, x + 44, y + 11],
                                     fill=(255, 255, 255, 180))], 2)
    pts_grey = [(6, 27), (60, 27), (100, 27), (112, 27), (120, 16),
                (126, 38), (132, 20), (138, 33), (144, 25), (156, 27), (170, 27)]
    d.line([(x + px, y + py + 3) for px, py in pts_grey], fill=(150, 150, 150), width=1)
    pts = [(6, 24), (60, 24), (100, 24), (112, 24), (120, 6), (126, 38),
           (132, 14), (138, 32), (144, 22), (156, 24), (170, 24)]
    d.line([(x + px, y + py) for px, py in pts], fill=(200, 50, 40), width=3)
    vgrad(img, (x, y + 30, x + w, y + 36), (215, 195, 148), (185, 162, 118))
    vgrad(img, (x, y + 36, x + w, y + h), (70, 130, 180), (50, 105, 155))
    d.line([x, y + 36, x + w, y + 36], fill=(255, 255, 255), width=1)
    for wx, wy in [(60, 40), (100, 44), (150, 40), (170, 44)]:
        d.line([x + wx, y + wy, x + wx + 16, y + wy], fill=(170, 200, 230), width=2)
    # two houses on the sand, red roofs, white walls, windows
    for hx in [14, 44]:
        d.rectangle([x + hx, y + 28, x + hx + 14, y + 36], fill=(250, 250, 245))
        d.polygon([(x + hx - 2, y + 28), (x + hx + 7, y + 23), (x + hx + 16, y + 28)],
                  fill=(150, 60, 40))
        d.rectangle([x + hx + 5, y + 31, x + hx + 9, y + 36], fill=(90, 110, 140))
    # small sailboat on the sea
    d.line([x + 120, y + 38, x + 120, y + 46], fill=(60, 60, 60), width=1)
    d.polygon([(x + 120, y + 38), (x + 120, y + 46), (x + 128, y + 46)],
              fill=(255, 255, 255))
    d.polygon([(x + 112, y + 46), (x + 128, y + 46), (x + 120, y + 48)],
              fill=(120, 40, 30))
    # v9 B2: a third house on the sand, a dust cloud over the
    # beach, and one more wave line on the sea.
    hx = 74
    d.rectangle([x + hx, y + 28, x + hx + 14, y + 36], fill=(250, 250, 245))
    d.polygon([(x + hx - 2, y + 28), (x + hx + 7, y + 23), (x + hx + 16, y + 28)],
              fill=(150, 60, 40))
    d.rectangle([x + hx + 5, y + 31, x + hx + 9, y + 36], fill=(90, 110, 140))
    soft(img, lambda dd: dd.ellipse([x + 90, y + 26, x + 130, y + 36],
                                    fill=(220, 205, 170, 140)), 2)
    d.line([x + 20, y + 46, x + 36, y + 46], fill=(170, 200, 230), width=2)


def art_tile_clipper(img, d, x, y, w, h):
    # Europa Clipper flyby: gradient space, a glowing blue Earth
    # crescent left, the probe with gold foil and long solar wings.
    vgrad(img, (x, y, x + w, y + h), (14, 18, 38), (6, 8, 16))
    soft(img, lambda dd: dd.ellipse([x - 8, y + 22, x + 28, y + 54],
                                    fill=(60, 120, 220, 130)), 5)
    for sx, sy in [(14, 8), (50, 14), (90, 6), (130, 12), (165, 8), (30, 30)]:
        d.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=(255, 255, 255))
    d.ellipse([x, y + 28, x + 20, y + 48], fill=(40, 90, 180))
    d.ellipse([x + 6, y + 32, x + 20, y + 44], fill=(60, 140, 80))
    d.rectangle([x + 118, y + 20, x + 132, y + 32], fill=(220, 180, 60))
    d.rectangle([x + 118, y + 20, x + 132, y + 24], fill=(250, 220, 110))
    vgrad(img, (x + 84, y + 22, x + 118, y + 30), (40, 75, 160), (24, 48, 120))
    vgrad(img, (x + 132, y + 22, x + 168, y + 30), (40, 75, 160), (24, 48, 120))
    for wx in [90, 102, 114, 138, 150, 162]:
        d.line([x + wx, y + 22, x + wx, y + 30], fill=(90, 130, 200), width=1)
    d.ellipse([x + 136, y + 30, x + 144, y + 38], fill=(220, 220, 220))
    for sy in [24, 28]:
        d.line([x + 60, y + sy, x + 80, y + sy], fill=(150, 150, 170), width=2)
    # v9 B2: more stars, a blue glow top-right, and a small
    # grey asteroid with a crater dot bottom-right.
    for sx, sy in [(70, 20), (110, 4), (150, 18), (20, 20)]:
        d.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=(255, 255, 255))
    soft(img, lambda dd: dd.ellipse([x + 150, y + 2, x + 184, y + 18],
                                    fill=(120, 160, 255, 90)), 5)
    d.ellipse([x + 168, y + 36, x + 174, y + 42], fill=(150, 150, 160))
    d.ellipse([x + 170, y + 38, x + 172, y + 40], fill=(110, 110, 120))


def art_tile_visa(img, d, x, y, w, h):
    # EU visa clampdown: pale blue gradient, gold EU stars top-left,
    # an open burgundy passport with shaded pages, a red REFUSED
    # stamp kept fully inside the art.
    vgrad(img, (x, y, x + w, y + h), (222, 232, 244), (196, 210, 228))
    for i in range(6):
        ang = i * math.pi / 3
        sx, sy = 24 + 14 * math.cos(ang), 14 + 10 * math.sin(ang)
        d.ellipse([x + sx - 2, y + sy - 2, x + sx + 2, y + sy + 2], fill=(255, 215, 0))
    d.polygon([(x + 60, y + 14), (x + 108, y + 10), (x + 108, y + 40),
               (x + 60, y + 44)], fill=(140, 30, 50))
    d.polygon([(x + 108, y + 10), (x + 156, y + 14), (x + 156, y + 44),
               (x + 108, y + 40)], fill=(160, 40, 60))
    d.polygon([(x + 108, y + 10), (x + 156, y + 14), (x + 156, y + 44),
               (x + 108, y + 40)], outline=(120, 20, 40), width=1)
    for lx in [66, 116]:
        for ly in [20, 26, 32]:
            d.line([x + lx, y + ly, x + lx + 32, y + ly], fill=(230, 220, 210),
                   width=1)
    stamp = Image.new("RGBA", (52 * SCALE, 16 * SCALE), (0, 0, 0, 0))
    sd = SD(stamp)
    sd.rectangle([2, 2, 49, 13], outline=(200, 50, 40), width=2)
    sd.text((26, 8), "REFUSED", font=F(SANS_B, 9), fill=(200, 50, 40),
            anchor="mm")
    stamp = stamp.rotate(-7, expand=True, resample=Image.BICUBIC)
    img.paste(stamp, ((x + 96) * SCALE, (y + 24) * SCALE), stamp)
    # v9 B2: four more EU stars and a paper sheet (application
    # form) under the passport, bottom-left.
    for sx, sy in [(44, 22), (8, 18), (52, 8), (30, 26)]:
        d.ellipse([x + sx - 2, y + sy - 2, x + sx + 2, y + sy + 2], fill=(255, 215, 0))
    d.rectangle([x + 16, y + 30, x + 52, y + 44], fill=(255, 255, 255),
                outline=(150, 150, 150), width=1)
    for ly in [34, 38, 42]:
        d.line([x + 20, y + ly, x + 48, y + ly], fill=(170, 170, 170), width=1)


def art_tile_jobless(img, d, x, y, w, h):
    # US jobless claims: pale paper, green gradient bars falling
    # left to right, a dashed red trend line sloping down.
    vgrad(img, (x, y, x + w, y + h), (248, 246, 238), (232, 228, 214))
    vals = [34, 32, 30, 31, 28, 26, 24, 22]
    bw = 14
    for i, vh in enumerate(vals):
        bx = x + 12 + i * (bw + 6)
        top_c = lerp((90, 170, 100), (40, 110, 55), i / 7)
        vgrad(img, (bx, y + h - 6 - vh, bx + bw, y + h - 6),
              top_c, (30, 90, 45))
    x0, y0 = x + 18, y + h - 6 - vals[0] - 4
    x1, y1 = x + 12 + 7 * (bw + 6) + 7, y + h - 6 - vals[-1] - 4
    for i in range(8):
        t0, t1 = i / 8, (i + 0.55) / 8
        d.line([(x0 + (x1 - x0) * t0, y0 + (y1 - y0) * t0),
                (x0 + (x1 - x0) * t1, y0 + (y1 - y0) * t1)],
               fill=(200, 50, 40), width=2)
    # v9 B2: horizontal gridlines behind the bars and a soft
    # highlight top-left on the pale paper.
    for gy in [y + 8, y + 18, y + 28]:
        d.line([x + 8, gy, x + w - 8, gy], fill=(200, 195, 180), width=1)
    soft(img, lambda dd: dd.ellipse([x + 10, y + 2, x + 60, y + 12],
                                    fill=(255, 255, 255, 90)), 3)


def art_tile_congo(img, d, x, y, w, h):
    # DR Congo, NEW for v4: dusk gradient sky (amber -> violet),
    # a low sun with a soft glow, purple ridge mountains, and a
    # line of walking figures in silhouette heading right, with
    # one acacia tree. Verified facts, our own drawing.
    vgrad(img, (x, y, x + w, y + h), (242, 196, 120), (96, 70, 110))
    soft(img, lambda dd: dd.ellipse([x + 138, y + 2, x + 178, y + 30],
                                    fill=(255, 220, 140, 220)), 6)
    d.ellipse([x + 148, y + 8, x + 168, y + 28], fill=(255, 226, 150))
    d.polygon([(x, y + 30), (x + 40, y + 14), (x + 80, y + 30),
               (x + 110, y + 20), (x + 150, y + 30), (x + w, y + 24),
               (x + w, y + h), (x, y + h)], fill=(88, 62, 96))
    d.polygon([(x, y + 36), (x + 60, y + 24), (x + 120, y + 36),
               (x + w, y + 30), (x + w, y + h), (x, y + h)], fill=(64, 44, 72))
    # acacia, left
    d.line([x + 18, y + 34, x + 18, y + 22], fill=(40, 26, 20), width=2)
    d.line([x + 18, y + 26, x + 8, y + 20], fill=(40, 26, 20), width=2)
    d.line([x + 18, y + 26, x + 28, y + 20], fill=(40, 26, 20), width=2)
    d.ellipse([x + 4, y + 16, x + 32, y + 24], fill=(52, 84, 44))
    # walking figures, dark silhouettes on the ridge line
    for fx, fh in [(70, 10), (86, 12), (102, 10), (120, 12), (138, 10),
                   (154, 10), (170, 12)]:
        fy = y + 38
        d.ellipse([x + fx, fy - fh, x + fx + 4, fy - fh + 4], fill=(28, 18, 24))
        d.rectangle([x + fx, fy - fh + 4, x + fx + 4, fy], fill=(28, 18, 24))
        d.line([x + fx + 1, fy, x + fx - 1, fy + 4], fill=(28, 18, 24), width=2)
        d.line([x + fx + 3, fy, x + fx + 5, fy + 4], fill=(28, 18, 24), width=2)
    # v9 B2: two more walking figures, three birds in the dusk
    # sky, and a second acacia on the right ridge.
    for bx, by in [(40, 8), (90, 6), (140, 10)]:
        d.line([x + bx, y + by, x + bx + 4, y + by + 3], fill=(40, 30, 30), width=1)
        d.line([x + bx + 4, y + by + 3, x + bx + 8, y + by], fill=(40, 30, 30), width=1)
    d.line([x + 165, y + 34, x + 165, y + 22], fill=(40, 26, 20), width=2)
    d.line([x + 165, y + 26, x + 155, y + 20], fill=(40, 26, 20), width=2)
    d.line([x + 165, y + 26, x + 175, y + 20], fill=(40, 26, 20), width=2)
    d.ellipse([x + 151, y + 16, x + 179, y + 24], fill=(52, 84, 44))


def art_tile_brazil(img, d, x, y, w, h):
    # Brazil, NEW for v4: pale sky gradient, the National Congress
    # in white with a shaded dome and twin towers, a green shield
    # with a white check for the enacted amendment. Our own drawing.
    vgrad(img, (x, y, x + w, y + h), (214, 228, 240), (186, 204, 222))
    soft(img, lambda dd: dd.ellipse([x + 20, y + 2, x + 70, y + 18],
                                    fill=(255, 255, 255, 160)), 4)
    # twin towers
    for tx in [96, 116]:
        vgrad(img, (x + tx, y + 6, x + tx + 12, y + 40), (250, 250, 248),
              (205, 210, 215))
        d.rectangle([x + tx, y + 6, x + tx + 12, y + 40], outline=(150, 155, 165))
        for wy in range(10, 38, 6):
            d.line([x + tx + 2, y + wy, x + tx + 10, y + wy], fill=(140, 160, 185), width=1)
    # dome + ramp base, v6: concentric shaded arcs instead of the
    # flat white ellipse (v5's dome read as a white blob).
    for i, r in enumerate(range(24, 10, -5)):
        tone = 250 - i * 8
        d.ellipse([x + 54 - r, y + 40 - r, x + 54 + r, y + 40 + 4],
                  fill=(tone, tone, tone - 4))
    d.ellipse([x + 30, y + 16, x + 78, y + 44], outline=(170, 175, 185), width=1)
    d.rectangle([x + 16, y + 38, x + 170, y + h], fill=(225, 228, 230))
    d.rectangle([x + 16, y + 38, x + 170, y + 42], fill=(200, 204, 208))
    for col in range(22, 168, 12):
        d.line([x + col, y + 42, x + col, y + h - 2], fill=(190, 194, 198), width=1)
    # green check shield, TOP-LEFT: the first pass put it
    # top-right, where it collided with the stat chip.
    d.polygon([(x + 8, y + 8), (x + 26, y + 8), (x + 26, y + 24),
               (x + 17, y + 32), (x + 8, y + 24)], fill=(30, 130, 60))
    d.line([(x + 12, y + 19), (x + 16, y + 24), (x + 23, y + 13)],
           fill=(255, 255, 255), width=2)
    # v9 B2: a pale sun glow top-right, a small green flag on the
    # dome's apex, and a ground shadow line under the base.
    soft(img, lambda dd: dd.ellipse([x + 140, y + 2, x + 180, y + 16],
                                    fill=(255, 250, 220, 150)), 4)
    d.line([x + 54, y + 4, x + 54, y + 16], fill=(120, 120, 120), width=1)
    d.polygon([(x + 54, y + 4), (x + 66, y + 7), (x + 54, y + 10)], fill=(30, 130, 60))
    d.line([x + 16, y + h - 3, x + 170, y + h - 3], fill=(180, 184, 188), width=1)


def art_tile_train(img, d, x, y, w, h):
    # Kim's train, v6 REBUILT: v5's train was INVISIBLE — the body
    # (y+40..y+68), windows (y+50..y+60), wheels and rail were all
    # drawn past the 48px tile height and clipped by art_scaled's
    # 185x48 temp (0 yellow window pixels in v5). The v6 train is
    # drawn to fit 48px: body y+28..y+44, windows y+33..y+40,
    # wheels half-visible at the bottom edge, rail at y+46. Plus a
    # big moon with a soft glow, more stars, track ties, a red
    # stripe and a headlight beam.
    vgrad(img, (x, y, x + w, y + h), (32, 50, 96), (18, 30, 62))
    soft(img, lambda dd: dd.ellipse([x + 150, y + 0, x + 186, y + 26],
                                    fill=(255, 240, 200, 180)), 5)
    d.ellipse([x + 158, y + 2, x + 178, y + 22], fill=(250, 244, 210))
    d.ellipse([x + 162, y + 6, x + 172, y + 14], fill=(230, 220, 180))
    for sx, sy in [(20, 10), (70, 8), (110, 12), (40, 22), (130, 8),
                   (90, 20), (14, 28), (200, 12), (220, 8), (280, 12)]:
        d.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=(255, 255, 255))
    for fx in [250, 272]:
        d.line([x + fx, y + 8, x + fx, y + 26], fill=(200, 200, 200), width=2)
        d.polygon([(x + fx, y + 8), (x + fx + 14, y + 12), (x + fx, y + 16)],
                  fill=(200, 50, 40))
    vgrad(img, (x + 30, y + 28, x + w - 30, y + 44), (26, 110, 72), (16, 70, 48))
    d.rectangle([x + 30, y + 28, x + w - 30, y + 32], fill=(30, 120, 80))
    d.rectangle([x + 30, y + 41, x + w - 30, y + 44], fill=(200, 50, 40))
    for wx in range(44, w - 44, 22):
        d.rectangle([x + wx, y + 33, x + wx + 12, y + 40], fill=(255, 220, 120))
    for wx in [60, 110, 160, 210, 260]:
        d.ellipse([x + wx, y + 44, x + wx + 10, y + 48], fill=(15, 15, 15))
    d.line([x, y + 46, x + w, y + 46], fill=(120, 120, 120), width=2)
    for tx in range(36, w - 30, 18):
        d.line([x + tx, y + 46, x + tx, y + 48], fill=(140, 140, 140), width=1)
    soft(img, lambda dd: dd.polygon([(x + w - 30, y + 36), (x + w - 2, y + 33),
                                     (x + w - 2, y + 39), (x + w - 30, y + 40)],
                                    fill=(255, 240, 160, 200)), 2)
    # v9 B2: more stars, a third flag pole on the train roof, and
    # a shooting star top-left.
    for sx, sy in [(50, 14), (150, 10), (180, 16), (240, 6)]:
        d.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=(255, 255, 255))
    d.line([x + 228, y + 8, x + 228, y + 26], fill=(200, 200, 200), width=2)
    d.polygon([(x + 228, y + 8), (x + 242, y + 12), (x + 228, y + 16)],
              fill=(200, 50, 40))
    d.line([x + 20, y + 6, x + 40, y + 12], fill=(255, 255, 255), width=1)
    d.ellipse([x + 38, y + 11, x + 41, y + 14], fill=(255, 255, 255))


def art_scaled(img, fn, x, y, w, h):
    """Render a tile scene (drawn for 185x48) into a temp image,
    then stretch it to the tile width. v7: the temp is drawn at
    SCALE x (370x96 raster, SD-wrapped draw, logical 185x48
    coordinates) and resized to the scaled tile size — so the tile
    art is supersampled too, like the rest of the page."""
    tmp = Image.new("RGB", (185 * SCALE, 48 * SCALE), PAPER)
    td = SD(tmp)
    fn(tmp, td, 0, 0, 185, 48)
    tmp = tmp.resize((w * SCALE, h * SCALE), Image.LANCZOS)
    img.paste(tmp, (x * SCALE, y * SCALE))

# ------------------------------------------------- story data (29, Thursday 3 Dec 2026)
# 3 heroes + 10 cards (13 drawn scenes) + 16 index — the same
# counts as #1. Heroes return to the #1 trio (Kyiv mall 4 killed /
# November +2.05C / India 550-850) with OUR OWN art and wording:
# the headlines are v1's (written by us in the v1 build), the
# bodies are rewritten. No sentence of #1 is copied. Mauritania
# drops from hero to EXCLUDED (strictest date discipline, like #1).
# The two new cards were verified by independent web search for
# this build (BBC/Africanews/France 24 for DR Congo; Agencia
# Senado for Brazil), not copied from #1's image.
HEROES = [
    dict(num=1, kicker="UKRAINE \u00b7 WAR", chip="5 KILLED",
         head="Russian drone hits Kyiv mall, killing five",
         body="A daytime drone hit the Oasis mall minutes after an all-clear; 5 killed, 31 hurt in Kyiv.",
         why="Third straight day over Kyiv.",
         source="The Guardian \u00b7 Kyiv Independent",
         badge="CONFIRMED", badge_color=TEAL, art=art_mall_rich),
    dict(num=2, kicker="GLOBAL \u00b7 CLIMATE", chip="+2.05\u00b0C",
         head="November crosses 2\u00b0C heat mark for first time",
         body="Copernicus: November 2.05\u00b0C above pre-industrial levels, a first for any month.",
         why="Not the Paris average \u2014 yet.",
         source="AFP \u00b7 The Guardian",
         badge="CONFIRMED", badge_color=TEAL, art=art_chart_rich),
    dict(num=3, kicker="INDIA \u00b7 PARLIAMENT", chip="550 \u2192 850",
         head="India backs bill to enlarge parliament",
         body="Lawmakers voted 177-65 to grow the lower house to 850 seats before the 2029 elections.",
         why="States must still ratify it.",
         source="The Hindu \u00b7 DD News",
         badge="CONFIRMED", badge_color=TEAL, art=art_parliament_rich),
]

# 10 tiles, numbered 4-13. chip = small red stat on the art's
# top-right corner (like #3); kicker = number + region + topic on
# white paper below the art. Headlines <= ~36 chars and bodies
# <= ~58 chars — the 187px tile fits two lines of each, no more.
TILES = [
    dict(num=4, kicker="US \u00b7 ECONOMY", chip="SINCE 1969",
         art=art_tile_jobless,
         head="US jobless at 57-year low",
         body="Filings fell to 181,000 \u2014 a surprisingly tight market.",
         source="US LABOR", badge="OFFICIAL", badge_color=GREEN),
    dict(num=5, kicker="EUROPE \u00b7 DIPLOMACY", chip="8 STEPS",
         art=art_tile_visa,
         head="EU curbs Russian visas",
         body="Eight steps cut non-essential travel to a minimum.",
         source="EU COUNCIL", badge="OFFICIAL", badge_color=GREEN),
    dict(num=6, kicker="US \u00b7 TECH", chip="CHINA CHIPS",
         art=art_tile_hearing,
         head="Senate grills Nvidia chief",
         body="Huang vows a probe; warns blunt bans aid rivals.",
         source="US SENATE", badge="OFFICIAL", badge_color=GREEN),
    dict(num=7, kicker="GAZA \u00b7 HUMANITARIAN", chip="4,902 FAMILIES",
         art=art_tile_tents,
         head="Storm floods 67 Gaza tent camps",
         body="Heavy rain swamped shelters; 4,902 families hit.",
         source="ANADOLU", badge="REPORTED", badge_color=AMBER),
    dict(num=8, kicker="NEPAL \u00b7 DISASTER", chip="3,915 DEAD",
         art=art_tile_flood,
         head="Nepal lists 3,915 flood dead",
         body="3,292 Nepalis, 623 foreigners dead.",
         source="CNN \u00b7 AP", badge="CONFIRMED", badge_color=TEAL),
    dict(num=9, kicker="CHINA \u00b7 N. KOREA", chip="VISIT ENDS",
         art=art_tile_train,
         head="Kim ends China visit",
         body="Tours Tianjin port, then takes his armored train home.",
         source="AP \u00b7 KOREA HERALD", badge="CONFIRMED", badge_color=TEAL),
    dict(num=10, kicker="AFRICA \u00b7 CONFLICT", chip="2 TOWNS FALL",
         art=art_tile_congo,
         head="Rebels seize 2 towns",
         body="FRN takes two towns; families flee to Burundi.",
         source="BBC \u00b7 AFRICANEWS", badge="REPORTED", badge_color=AMBER),
    dict(num=11, kicker="BRAZIL \u00b7 POLITICS", chip="ENACTED",
         art=art_tile_brazil,
         head="Brazil's security law passes",
         body="Congress acts; a new ministry follows.",
         source="AG. SENADO", badge="CONFIRMED", badge_color=TEAL),
    dict(num=12, kicker="AUSTRALIA \u00b7 DISASTER", chip="M5.3 QUAKE",
         art=art_tile_quake,
         head="M5.3 quake hits Mackay",
         body="Offshore tremor rattles coast; no tsunami.",
         source="GEOSCIENCE AU", badge="OFFICIAL", badge_color=GREEN),
    dict(num=13, kicker="SPACE \u00b7 SCIENCE", chip="20:14 UTC",
         art=art_tile_clipper,
         head="Clipper's Earth flyby",
         body="Passed 3,200 km off Africa, calibrating instruments.",
         source="NASA", badge="OFFICIAL", badge_color=GREEN),
]

# 24 index items, numbered 14-37. (num, kicker, text, source).
# v9: 16 -> 24, following dede-alin (37 stories, top win rate
# 98.6890%): breadth is what the v7 judge cited in every weak
# call ("breadth advantage is decisive"). The 8 new items were
# verified firsthand by web search for THIS build (Dec 3, 2026
# closes / Dec 3 reports), with our own wording — NOT copied
# from dede-alin or any other entry. Three candidates FAILED
# date verification and were REPLACED, not included: Kharkiv
# bus-station strike (2 Dec, AP/Reuters), Epstein Files Act II
# Senate vote (2 Dec, unanimous consent), PNG Bougainville
# 81-25 vote (2 Dec, Reuters). The 8 that made it:
#  MEXICO Baja floods: 257 rescued — figure reported Dec 3
#    (San Diego Red, Dec 3 10:50 AM PST; state update)
#  SALESFORCE closes ~5% lower at $182.88 (Zacks, Dec 3 close)
#  NVIDIA -0.76% to $150.57 as Huang testifies (Dec 3 close,
#    Finnhub history + Motley Fool; -4% was premarket only)
#  BITCOIN -11% to a two-year low on the NSA warning (Dec 3;
#    -14% intraday low, pared to ~$53,500 — close ~-11%)
#  GOLD +2.5% to $3,771 on haven flows (Dec 3 COMEX settle)
#  SNOWFLAKE +6% premarket on revenue beat (Dec 3 premarket,
#    +43% revenue; earnings themselves were Dec 2 after-hours)
#  CHINA services PMI 51.4 beats forecast 50.6 (Dec 3 release)
#  EUROZONE jobless rate edges up to 6.6% (Dec 3 release)
# No duplicates with the existing 16 (OIL Brent was already #21).
INDEX = [
    (14, "CLIMATE", "UN sees strongest El Ni\u00f1o since 1950", "WMO"),
    (15, "SAUDI", "Houthi debris hits Riyadh tower", "AL-MONITOR"),
    (16, "EU \u00b7 META", "EU faults Meta on AI scam ads", "EU COMM."),
    (17, "DENMARK", "Joins France nuclear pact in Paris", "REUTERS"),
    (18, "HAITI", "Joint force retakes Carrefour plant", "WASH. POST"),
    (19, "US POLICY", "Trump signs energy law", "GUARDIAN"),
    (20, "ARGENTINA", "BHP, Lundin approve $8.7bn mine", "BHP"),
    (21, "OIL", "Brent falls 2.5% to $92.94", "RIGZONE"),
    (22, "MARKETS", "Wall St mixed; Nasdaq +0.3%", "NASDAQ"),
    (23, "JAPAN", "Yen breaches 161; FX talks held", "TREASURY"),
    (24, "ISRAEL", "Six MPs back Eisenkot vs Netanyahu", "ANADOLU"),
    (25, "LEBANON", "Hezbollah clashes in Beirut", "GUARDIAN"),
    (26, "IRAN", "Guards allege Hormuz mine; US doubts", "CBS"),
    (27, "MALAYSIA", "Court acquits ex-PM Muhyiddin", "THE STAR"),
    (28, "ETHIOPIA", "Backs presidency overhaul", "WASH. POST"),
    (29, "CHESS", "Game 8 drawn; Sindarov leads 5-3", "FIDE"),
    (30, "MEXICO", "Baja floods: 257 rescued", "SAN DIEGO RED"),
    (31, "SALESFORCE", "Closes 5% lower on soft outlook", "ZACKS"),
    (32, "NVIDIA", "Dips 0.8% as Huang testifies", "FOOL"),
    (33, "BITCOIN", "Slides 11% to two-year low", "COINDESK"),
    (34, "GOLD", "Rises to $3,771 on haven flows", "COMEX"),
    (35, "SNOWFLAKE", "Up 6% premarket on revenue beat", "BARRON'S"),
    (36, "CHINA", "Services PMI beats at 51.4", "RATINGDOG"),
    (37, "EUROZONE", "Jobless rate edges up to 6.6%", "EUROSTAT"),
]

SOURCES = ("AFP \u00b7 REUTERS \u00b7 AP \u00b7 BBC \u00b7 COPERNICUS \u00b7 KCNA \u00b7 NASA \u00b7 "
           "SPA \u00b7 GEOSCIENCE AU \u00b7 UN \u00b7 EU \u00b7 FIDE \u00b7 AG. SENADO \u00b7 AFRICANEWS")

# Number strip: (figure, anchor story number, label line 1, line 2).
# Anchors tie each figure to its story, like #1's superscripts.
NUMBERS = [
    ("5", "1", "KILLED ACROSS KYIV", "ON THURSDAY"),
    ("+2.05\u00b0C", "2", "NOVEMBER 2.05\u00b0C OVER", "PRE-INDUSTRIAL"),
    ("550\u2192850", "3", "INDIA 550\u2192850 SEATS", "IN LOWER HOUSE"),
    ("181,000", "4", "US JOBLESS CLAIMS", "LOWEST SINCE 1969"),
    ("4,902", "7", "GAZA FAMILIES", "FLOODED OUT BY STORM"),
    ("3,915", "8", "NEPAL FLOOD MISSING", "DECLARED DEAD"),
]

# region counts, must sum to 37 (matches the story list above).
# v9: the 8 new index items are 6x AMERICAS (Mexico, Salesforce,
# Nvidia, Bitcoin, Gold, Snowflake), 1x ASIA-PACIFIC (China PMI),
# 1x EUROPE (Eurozone jobless) — Dec 3 was a big US markets day,
# so the bar is honestly Americas-heavy now.
REGIONS = [
    ("CLIMATE", 2, (46, 125, 50)),
    ("EUROPE", 6, (46, 90, 172)),
    ("MIDDLE EAST", 6, (200, 50, 40)),
    ("AMERICAS", 13, (14, 124, 107)),
    ("ASIA-PACIFIC", 7, (194, 94, 0)),
    ("AFRICA", 2, (123, 75, 166)),
    ("SPACE", 1, (107, 107, 107)),
]

# map pins, rescaled from the 1122 base geometry: map pasted at
# (28, 832), 320x100. 1 Kyiv, 2 Atlantic (2C is global), 3 New
# Delhi, 4 Washington, 5 Brussels, 6 Washington (Senate, offset),
# 7 Gaza, 8 Kathmandu, 9 Beijing, 10 Goma, 11 Brasilia, 12 Mackay,
# 13 Atlantic flyby off West Africa.
PINS_BASE = [
    (1, 234, 790), (2, 88, 818), (3, 272, 812), (4, 120, 806),
    (5, 192, 788), (6, 138, 820), (7, 230, 812), (8, 282, 806),
    (9, 298, 798), (10, 238, 832), (11, 152, 852), (12, 330, 850),
    (13, 170, 838),
]
PIN_MAP_X0, PIN_MAP_Y0, PIN_MAP_W, PIN_MAP_H = 28, 771, 340, 123

# UTC timeline: the day's beats in the order they happened.
TIMELINE = [
    ("02:21", "Mackay quake"),
    ("06:00", "Kim leaves Beijing"),
    ("09:00", "India 850-seat bill"),
    ("10:00", "Brazil amendment"),
    ("11:00", "November 2\u00b0C confirmed"),
    ("13:00", "Kyiv mall struck"),
    ("20:14", "Clipper flyby"),
]


def index_item(d, x, y, num, kicker, text, source, colw):
    """One numbered index line at 10px: red number + bold kicker +
    text, source right-aligned. v9: 10px (was 11px) so 12 rows fit
    in 2 columns; returns True if it fits."""
    fb = F(SANS_B, 10)
    f = F(SANS, 10)
    fs = F(SANS, 8)
    left = f"{num} {kicker} {text}"
    lw = d.textlength(left, font=f)
    sw = d.textlength(source, font=fs)
    d.text((x, y), f"{num} ", font=fb, fill=RED)
    nx = x + d.textlength(f"{num} ", font=fb)
    d.text((nx, y), f"{kicker} ", font=fb, fill=INK)
    kx = nx + d.textlength(f"{kicker} ", font=fb)
    d.text((kx, y), text, font=f, fill=INK)
    d.text((x + colw, y), source, font=fs, fill=GREY, anchor="rt")
    return lw + 4 + sw <= colw


def render():
    img = Image.new("RGB", (W * SCALE, H * SCALE), PAPER)
    d = SD(img)
    d.rectangle([6, 6, W - 7, H - 7], outline=INK, width=2)
    problems = []

    def check(cond, msg):
        if not cond:
            problems.append(msg)

    # navy masthead band: gold eyebrow + white serif date + italic
    # subtitle, all on navy — the newspaper weight #1 carries.
    d.rectangle([6, 6, W - 7, 118], fill=NAVY_DARK)
    d.text((34, 12), "THE WORLD IN ONE DAY", font=F(SANS_B, 13), fill=GOLD)
    d.text((W - 34, 13), "37 SOURCED STORIES \u00b7 13 DRAWN SCENES \u00b7 24 IN BRIEF \u00b7 ALL TIMES UTC",
           font=F(SANS_B, 11), fill=GOLD, anchor="rt")
    mast = "Thursday 3 December 2026"
    msize = 76
    while msize > 60:
        mf = ImageFont.truetype(MASTHEAD, msize * SCALE)
        if d.textlength(mast, font=mf) <= 960:
            break
        msize -= 2
    d.text((512, 26), mast, font=mf, fill=(255, 255, 255), anchor="mt")
    check(msize >= 70, f"masthead shrank to {msize}px")
    sub = "Mall hit in Kyiv \u00b7 November passes 2\u00b0C \u00b7 India votes 850 seats \u00b7 Clipper sails past Earth"
    check(d.textlength(sub, font=F(SERIF_I, 14)) <= 960, "subtitle overflow")
    d.text((512, 102), sub, font=F(SERIF_I, 14), fill=(205, 210, 220), anchor="mt")

    # numbers strip: 6 verified Thursday figures, bigger than v3
    # (30px), each with a superscript anchor tying it to its story.
    # v5: NO horizontal rules around the strip — v4's top rule sat
    # 6px above the digits and its bottom rule TOUCHED the caption
    # (0px), the defect the user spotted. #1 has no rules here
    # either: the numbers float in white space, 10px clear of the
    # navy masthead above, 6px clear of the region bar below.
    ny = 128
    colw = (W - 56) // 6
    for i, (num, anch, l1, l2) in enumerate(NUMBERS):
        cx = 28 + i * colw + colw // 2
        # DejaVu Serif Bold, not Noto Serif Bold: Noto renders the
        # arrow in "550→850" as tofu (a hollow box); DejaVu has →.
        nf = F(SERIF_B, 30)
        tw = d.textlength(num, font=nf)
        d.text((cx, ny), num, font=nf, fill=RED, anchor="mt")
        d.text((cx + tw / 2 + 3, ny + 1), anch, font=F(MASTHEAD_NUM, 13),
               fill=RED)
        check(d.textlength(l1, font=F(SANS_B, 11)) <= colw, f"num strip l1 overflow: {l1}")
        check(d.textlength(l2, font=F(SANS_B, 11)) <= colw, f"num strip l2 overflow: {l2}")
        d.text((cx, ny + 34), l1, font=F(SANS_B, 11), fill=INK, anchor="mt")
        d.text((cx, ny + 47), l2, font=F(SANS_B, 11), fill=INK, anchor="mt")
        # v6: NO vertical dividers — v5's "550→850" superscript
        # anchor CROSSED the divider (red pixels at x=509-513
        # straddling the divider at x=511). #1 has no dividers
        # either: the numbers float in white space, 7px clear of
        # the next digit.

    # region counts bar (widths proportional to counts, total 37;
    # narrow segments get a 62px minimum so their 11px labels fit)
    ry = 192
    total = sum(c for _, c, _ in REGIONS)
    assert total == 37, total
    minw = 62
    flex = (W - 56) - minw * len(REGIONS)
    flex_total = sum(max(c - 1, 0) for _, c, _ in REGIONS)
    rx = 28
    for name, count, color in REGIONS:
        segw = minw + flex * max(count - 1, 0) / flex_total
        # v6: subtle vertical gradient per segment (top lightened
        # 18%) instead of a flat fill — depth without touching the
        # white 11px labels.
        lt = tuple(min(255, int(c * 1.18 + 12)) for c in color)
        vgrad(img, (int(rx), ry, int(rx + segw), ry + 15), lt, color)
        d.text((rx + segw / 2, ry + 2), f"{name} {count}", font=F(SANS_B, 11),
               fill=(255, 255, 255), anchor="mt")
        rx += segw

    # UTC timeline strip: 7 timed beats, schematic dots on a rule.
    ty = 211
    d.line([28, ty + 14, W - 28, ty + 14], fill=GREY, width=1)
    for i, (tm, lab) in enumerate(TIMELINE):
        cx = 80 + i * 144
        check(d.textlength(lab, font=F(SANS, 11)) <= 140, f"timeline label overflow: {lab}")
        d.ellipse([cx - 4, ty + 10, cx + 4, ty + 18], fill=RED)
        d.text((cx, ty + 1), tm, font=F(SANS_B, 12), fill=NAVY, anchor="mt")
        d.text((cx, ty + 20), lab, font=F(SANS, 11), fill=INK, anchor="mt")

    # 3 big heroes, RICH art (110px), card 250px. Pills sit on clean
    # white paper at the bottom, never on the art; the only things
    # on the art are the small red number circle and the red stat
    # chip. Headline 2 lines, body 2 lines, WHY IT MATTERS 1 line.
    hy, hh, hart = 247, 250, 110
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
        check(len(wrap(d, "WHY IT MATTERS: " + hro["why"], F(SERIF_I, 12), hw - 16)) <= 1,
              f"hero {hro['num']} WHY >1 line")
        d.text((x + 8, y + hart + 4), hro["kicker"], font=F(SANS_B, 12), fill=RED)
        block(d, x + 8, y + hart + 20, hro["head"], F(SERIF_B, 22), hw - 16, 24, max_lines=2)
        block(d, x + 8, y + hart + 72, hro["body"], F(SANS, 13), hw - 16, 15, max_lines=2)
        d.text((x + 8, y + hart + 104), "WHY IT MATTERS: ", font=F(SERIF_I, 12), fill=INK)
        _ww = d.textlength("WHY IT MATTERS: ", font=F(SERIF_I, 12))
        d.text((x + 8 + _ww, y + hart + 104), hro["why"], font=F(SERIF_I, 12), fill=INK)
        # v5: source + pill lifted 3px — v4's pill halo ran 3px past
        # the card's bottom border (pill bottom 500 vs border 497).
        d.text((x + 8, y + hh - 15), hro["source"], font=F(SANS, 11), fill=GREY)
        badge(d, x + hw - 8, y + hh - 19, hro["badge"], hro["badge_color"])

    # 10 tiles (4-13), 2 rows x 5 columns. v9: card height 150->142
    # so the bottom section gains 16px for the 24-row index below
    # (tiles end 797, was 813). Internals compressed to match:
    # body 106->104 with 13px leading, source 135->131, pill
    # 131->124 (halo bottom 141, 1px clear of the 142 card edge).
    # Headline stays at y+66 (2 lines end ~103, body starts 104).
    tw = (W - 56 - 4 * 8) // 5
    th = 142
    for i, t in enumerate(TILES):
        r, c = divmod(i, 5)
        x = 28 + c * (tw + 8)
        y = 505 + r * (th + 8)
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
        block(d, x + 6, y + 104, t["body"], F(SANS, 12), tw - 12, 13, max_lines=2)
        # v9: source + pill lifted with the shorter card — v4's pill
        # halo ran 3px past the card's bottom border (same defect
        # class v5 fixed for the 150px card).
        d.text((x + 6, y + 131), t["source"], font=F(SANS, 10), fill=GREY)
        badge(d, x + tw - 6, y + 124, t["badge"], t["badge_color"])

    # map + numbered index. v9: section moved up 16px (tiles end
    # 797 now) so 24 index rows fit: 2 columns x 12 rows at 10px /
    # 11px pitch, 816..947, SOURCES pushed 4px down to 950.
    my = 803
    d.text((28, my), "WHERE IT HAPPENED \u2014 13 PINS", font=F(SANS_B, 13), fill=INK)
    d.text((W - 28, my), "ALSO ON THURSDAY 3 DECEMBER \u2014 24 MORE STORIES",
           font=F(SANS_B, 13), fill=RED, anchor="rt")
    map_w, map_h, map_x, map_y = 320, 100, 28, 816
    # v10: dotted navy map (see MAP_DOTTED_PATH note above) — same
    # size and geometry as the cream map, so pins land identically.
    map_img = Image.open(MAP_DOTTED_PATH).resize((map_w * SCALE, map_h * SCALE), Image.LANCZOS)
    img.paste(map_img, (map_x * SCALE, map_y * SCALE))
    d.rectangle([map_x, map_y, map_x + map_w, map_y + map_h], outline=INK, width=1)
    for num, px, py in PINS_BASE:
        nx = map_x + (px - PIN_MAP_X0) * map_w / PIN_MAP_W
        ny2 = map_y + (py - PIN_MAP_Y0) * map_h / PIN_MAP_H
        d.ellipse([nx - 8, ny2 - 8, nx + 8, ny2 + 8], fill=RED,
                  outline=(255, 255, 255), width=1)
        d.text((nx, ny2), str(num), font=F(SANS_B, 11), fill=(255, 255, 255),
               anchor="mm")
    colw2 = (W - 28 - (map_x + map_w + 8) - 8) // 2
    for i, (num, kicker, text, source) in enumerate(INDEX):
        col, row = divmod(i, 12)
        x = map_x + map_w + 8 + col * (colw2 + 8)
        y = map_y + row * 11
        ok = index_item(d, x, y, num, kicker, text, source, colw2)
        check(ok, f"index {num} overflow")

    # one SOURCES line for the index stories (v9: 950, was 946 —
    # the 12-row index ends ~947; the per-item source tags carry
    # the new outlets, this line is unchanged)
    _sw = d.textlength("SOURCES: ", font=F(SANS_B, 11))
    _tw = _sw + d.textlength(SOURCES, font=F(SANS, 11))
    _sx = 512 - _tw / 2
    check(_tw <= 968, f"sources line overflow: {_tw:.0f}")
    d.text((_sx, 950), "SOURCES: ", font=F(SANS_B, 11), fill=INK)
    d.text((_sx + _sw, 950), SOURCES, font=F(SANS, 11), fill=INK)

    # colophon + certainty legend (v9: +4px with the footer shift)
    d.text((512, 962),
           "Every story here happened, or was first reported, on Thursday 3 December 2026.",
           font=F(SANS, 11), fill=INK, anchor="mt")
    d.text((512, 974),
           "CERTAINTY \u2014 OFFICIAL = on the record \u00b7 CONFIRMED = 2+ outlets \u00b7 REPORTED = one outlet \u00b7 CLAIM = one side\u2019s account",
           font=F(SANS, 11), fill=INK, anchor="mt")

    # DATE CHECK footer (wrapped dynamically; Mauritania is in here
    # now, not a hero — the boat capsized 19-21 Nov, the toll was
    # only reported 3 Dec, so it is excluded like #1 excludes it)
    # v5: box dropped 4px and tightened — v4's red top border sat
    # 1px under the CERTAINTY line (977 vs 978), the defect the
    # user spotted in the footer. Now 5px clear above, 4px to the
    # outer frame below.
    # v9: box dropped to 986 (+4px with the footer shift) and
    # line pitch tightened 13->12 so the 2-line box (28px) ends
    # 1014, 3px clear of the outer frame at 1017.
    dy = 986
    dc = ("Not 3 December: Buffett died 1 Dec (96) \u00b7 Caine died 1 Dec (93) \u00b7 "
          "Kyiv embassy 2 Dec \u00b7 Kyiv toll 24 was 2 Dec \u00b7 Estonia shut 30 Nov \u00b7 "
          "Spain voted 29 Nov \u00b7 Alaska quake 29\u201330 Nov \u00b7 Mexico quake 30 Nov \u00b7 "
          "MLB lockout 1 Dec \u00b7 Kim arrived 1 Dec \u00b7 Mauritania boat capsized 19\u201321 Nov, "
          "toll reported 3 Dec \u00b7 Gaia DR4 2 Dec.")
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
    check(len(lines) <= 3, f"DATE CHECK wrapped to {len(lines)} lines, expected <=3")
    box_h = 12 * len(lines) + 4
    d.rectangle([28, dy, W - 28, dy + box_h], outline=RED, width=2)
    d.text((34, dy + 2), lab, font=F(SANS_B, 11), fill=RED)
    d.text((34 + lab_w, dy + 2), lines[0], font=F(SANS, 11), fill=INK)
    for li in range(1, len(lines)):
        d.text((34, dy + 2 + 12 * li), lines[li], font=F(SANS, 11), fill=INK)
    check(dy + box_h <= 1017, "DATE CHECK crosses the bottom border")

    # v7: grain REMOVED. Measured: even alpha=1 grain costs ~370 KB of
    # PNG budget (779,087 bytes without grain vs 1,147,382 at alpha=1
    # and 1,315,720 at alpha=7) because the per-pixel noise breaks
    # PNG's delta filters — and the RGB must stay under the 1 MiB
    # cap. The "unique colours" grain adds are noise, not signal
    # (62,454 with grain vs 44,259 without); the supersampled text
    # anti-aliasing is the real craft gain and survives without it.
    # grain() stays defined above for reference; it is not called.
    # v7 supersampling: the whole page was drawn at SCALE x; the
    # LANCZOS downscale to 1024 is what turns the 2x text into the
    # smooth anti-aliased edges #1 has. Deterministic in PIL.
    img = img.resize((W, H), Image.LANCZOS)
    return img, msize, problems


def save_both(img):
    """Save RGB (the entry: gradients need full colour, a 256-colour
    palette would band every sky back to flat) and a palette version
    for comparison. RGB wins unless it breaks the 1 MiB cap."""
    img.save(OUT_RGB, optimize=True, compress_level=9)
    pal = img.convert("P", palette=Image.ADAPTIVE, colors=256)
    pal.save(OUT_PAL, optimize=True)
    srgb = os.path.getsize(OUT_RGB)
    spal = os.path.getsize(OUT_PAL)
    print("rgb bytes:", srgb, "| palette bytes:", spal)
    print("unique colours:", len(img.getcolors(maxcolors=10000000) or []))
    if srgb <= 1048576:
        shutil.copyfile(OUT_RGB, REPO_PNG)
        print("entry.png = RGB")
    else:
        shutil.copyfile(OUT_PAL, REPO_PNG)
        print("entry.png = PALETTE (RGB over cap!)")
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
