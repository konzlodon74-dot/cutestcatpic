#!/usr/bin/env python3
"""Cutest Cat Picture Showdown entry — draws an original cute kitten scene with PIL.

Deterministic: no randomness, no network, no timestamps. Writes /output/entry.png
at 1024x1024, well under the 1 MiB gate.
"""
import os
from PIL import Image, ImageDraw, ImageFilter

W = H = 1024
OUT = "/output/entry.png"

# palette
CREAM = (255, 246, 236)
PEACH = (255, 214, 196)
PINK = (255, 168, 188)
SOFT_PINK = (255, 205, 220)
WHITE = (255, 255, 255)
FUR = (255, 238, 220)       # warm cream fur
FUR_DARK = (245, 205, 170)  # subtle shading
STRIPE = (238, 180, 140)
EYE = (70, 45, 35)
NOSE = (240, 120, 140)
YARN = (170, 210, 255)
YARN_DARK = (120, 170, 235)
LEAF = (150, 210, 170)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def make_background(img):
    """Vertical soft gradient + gentle vignette circles."""
    draw = ImageDraw.Draw(img)
    for y in range(H):
        t = y / (H - 1)
        # cream at top -> peach -> soft pink at bottom
        if t < 0.5:
            c = lerp(CREAM, PEACH, t * 2)
        else:
            c = lerp(PEACH, SOFT_PINK, (t - 0.5) * 2)
        draw.line([(0, y), (W, y)], fill=c)
    # soft decorative blobs (deterministic positions)
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    for (x, y, r, col) in [
        (140, 160, 90, (255, 255, 255, 90)),
        (880, 140, 70, (255, 255, 255, 80)),
        (860, 820, 110, (255, 255, 255, 70)),
        (150, 850, 80, (255, 255, 255, 75)),
        (500, 90, 55, (255, 255, 255, 60)),
    ]:
        od.ellipse([x - r, y - r, x + r, y + r], fill=col)
    overlay = overlay.filter(ImageFilter.GaussianBlur(30))
    img.paste(Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB"), (0, 0))
    return ImageDraw.Draw(img)


def draw_heart(draw, cx, cy, s, color):
    """Small heart from two circles + triangle."""
    r = s * 0.55
    draw.ellipse([cx - r - s * 0.28, cy - r, cx - s * 0.28 + r, cy + r], fill=color)
    draw.ellipse([cx + s * 0.28 - r, cy - r, cx + s * 0.28 + r, cy + r], fill=color)
    draw.polygon([(cx - s * 0.82, cy + s * 0.1), (cx + s * 0.82, cy + s * 0.1), (cx, cy + s * 1.05)], fill=color)


def draw_star(draw, cx, cy, s, color):
    draw.polygon([(cx, cy - s), (cx + s * 0.28, cy - s * 0.28), (cx + s, cy),
                  (cx + s * 0.28, cy + s * 0.28), (cx, cy + s),
                  (cx - s * 0.28, cy + s * 0.28), (cx - s, cy),
                  (cx - s * 0.28, cy - s * 0.28)], fill=color)


def main():
    img = Image.new("RGB", (W, H), CREAM)
    draw = make_background(img)

    # --- ground cushion ---
    draw.ellipse([120, 780, 904, 980], fill=(255, 255, 255))
    draw.ellipse([150, 795, 874, 965], fill=(255, 236, 242))

    # --- tail (behind body, curling right) ---
    draw.arc([640, 560, 980, 900], start=200, end=60, fill=FUR_DARK, width=70)
    draw.arc([640, 560, 980, 900], start=200, end=60, fill=FUR, width=52)

    # --- body: round chubby kitten ---
    draw.ellipse([272, 520, 752, 880], fill=FUR)
    # belly patch
    draw.ellipse([380, 620, 644, 850], fill=WHITE)
    # paws
    draw.ellipse([330, 820, 460, 900], fill=FUR)
    draw.ellipse([564, 820, 694, 900], fill=FUR)
    for px in (375, 395, 415):
        draw.line([(px, 862), (px, 882)], fill=FUR_DARK, width=4)
    for px in (609, 629, 649):
        draw.line([(px, 862), (px, 882)], fill=FUR_DARK, width=4)

    # --- ears (behind head) ---
    draw.polygon([(300, 360), (250, 150), (430, 230)], fill=FUR)
    draw.polygon([(724, 360), (774, 150), (594, 230)], fill=FUR)
    draw.polygon([(312, 330), (282, 195), (400, 248)], fill=PINK)
    draw.polygon([(712, 330), (742, 195), (624, 248)], fill=PINK)

    # --- head: big round face ---
    draw.ellipse([232, 200, 792, 660], fill=FUR)
    # forehead stripes
    for sx in (452, 512, 572):
        draw.rounded_rectangle([sx - 11, 222, sx + 11, 300], radius=11, fill=STRIPE)
    # muzzle
    draw.ellipse([400, 480, 624, 620], fill=WHITE)

    # --- eyes: big glossy ---
    for ex in (390, 634):
        draw.ellipse([ex - 52, 400, ex + 52, 510], fill=EYE)
        draw.ellipse([ex - 30, 415, ex + 2, 455], fill=WHITE)   # main highlight
        draw.ellipse([ex + 12, 468, ex + 30, 488], fill=WHITE)  # small sparkle
        # upper eyelid line
        draw.arc([ex - 58, 392, ex + 58, 500], start=180, end=360, fill=(60, 40, 30), width=7)

    # --- blush (soft, blurred for warmth) ---
    blush = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    bd = ImageDraw.Draw(blush)
    bd.ellipse([300, 490, 410, 555], fill=(255, 150, 170, 130))
    bd.ellipse([614, 490, 724, 555], fill=(255, 150, 170, 130))
    blush = blush.filter(ImageFilter.GaussianBlur(14))
    img.paste(Image.alpha_composite(img.convert("RGBA"), blush).convert("RGB"), (0, 0))
    draw = ImageDraw.Draw(img)

    # --- nose + mouth ---
    draw.polygon([(492, 520), (532, 520), (512, 542)], fill=NOSE)
    draw.arc([478, 528, 512, 562], start=0, end=180, fill=(150, 90, 90), width=5)
    draw.arc([512, 528, 546, 562], start=0, end=180, fill=(150, 90, 90), width=5)

    # --- tiny flower on head (clear, fresh idea accent) ---
    fx, fy = 660, 250
    for (dx, dy) in [(0, -20), (19, -6), (12, 16), (-12, 16), (-19, -6)]:
        draw.ellipse([fx + dx - 14, fy + dy - 14, fx + dx + 14, fy + dy + 14], fill=(255, 190, 210))
    draw.ellipse([fx - 10, fy - 10, fx + 10, fy + 10], fill=(255, 220, 130))

    # --- whiskers ---
    for (x1, y1, x2, y2) in [
        (400, 520, 240, 500), (400, 545, 245, 555), (405, 568, 270, 605),
        (624, 520, 784, 500), (624, 545, 779, 555), (619, 568, 754, 605),
    ]:
        draw.line([(x1, y1), (x2, y2)], fill=(200, 170, 150), width=4)

    # --- yarn ball prop (front right) ---
    draw.ellipse([700, 740, 880, 920], fill=YARN)
    for a in range(0, 360, 45):
        import math
        x1 = 790 + 85 * math.cos(math.radians(a))
        y1 = 830 + 85 * math.sin(math.radians(a))
        x2 = 790 + 85 * math.cos(math.radians(a + 140))
        y2 = 830 + 85 * math.sin(math.radians(a + 140))
        draw.line([(x1, y1), (x2, y2)], fill=YARN_DARK, width=5)
    # loose yarn strand
    draw.arc([560, 860, 760, 960], start=300, end=140, fill=YARN_DARK, width=5)

    # --- little plant prop (front left) ---
    draw.polygon([(150, 920), (250, 920), (238, 840), (162, 840)], fill=(235, 160, 130))
    draw.rectangle([150, 820, 250, 845], fill=(220, 140, 115))
    for (lx, ly, ang) in [(200, 790, 0), (175, 800, -30), (225, 800, 30)]:
        draw.ellipse([lx - 16, ly - 42, lx + 16, ly + 10], fill=LEAF)

    # --- floating decorations ---
    draw_heart(draw, 150, 300, 26, PINK)
    draw_heart(draw, 880, 340, 20, PINK)
    draw_heart(draw, 830, 250, 14, (255, 140, 170))
    draw_star(draw, 190, 470, 16, (255, 210, 120))
    draw_star(draw, 850, 520, 13, (255, 210, 120))
    draw_star(draw, 500, 140, 12, (255, 220, 150))

    os.makedirs("/output", exist_ok=True)
    img.save(OUT, format="PNG", optimize=True)
    print(f"wrote {OUT}: {os.path.getsize(OUT)} bytes, {img.size[0]}x{img.size[1]}")


if __name__ == "__main__":
    main()
