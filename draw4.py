#!/usr/bin/env python3
"""Draw entry.png for news-image-20261204. Deterministic: fixed seed, no network."""
import json, random
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
M = 22
PAPER = (248, 243, 230)
INK = (25, 25, 25)
RED = (168, 35, 26)
BLUE = (30, 77, 122)
MUTED = (107, 98, 87)
LINE = (200, 190, 170)
CARD_BG = (255, 252, 244)

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FS = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def badge(draw, x, y, text, right=None):
    f = font(FB, 9)
    tw = draw.textlength(text, font=f) + 10
    if right is not None:
        x = right - tw
    draw.rounded_rectangle([x, y, x + tw, y + 13], radius=2, fill=BLUE)
    draw.text((x + 5, y + 2), text, font=f, fill=(255, 255, 255))
    return x + tw


def draw_art(draw, kind, box):
    x0, y0, x1, y1 = box
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    if kind == "medal":
        draw.ellipse([cx - 42, cy - 42, cx + 42, cy + 42], outline=RED, width=4)
        draw.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], outline=RED, width=2)
        draw.line([cx - 22, cy + 5, cx - 6, cy + 22, cx + 26, cy - 18], fill=RED, width=6)
        draw.text((cx - 8, cy - 52), "★", font=font(FB, 18), fill=RED)
    elif kind == "bars":
        base = y1 - 18
        hs = [26, 40, 58, 82]
        for i, h in enumerate(hs):
            bx = x0 + 30 + i * 62
            draw.rectangle([bx, base - h, bx + 42, base], fill=BLUE if i < 3 else RED)
        draw.line([x0 + 20, base, x1 - 20, base], fill=INK, width=2)
        draw.line([x0 + 20, y0 + 22, x1 - 20, y0 + 22], fill=LINE, width=1)
    elif kind == "sun":
        draw.ellipse([cx - 30, cy - 34, cx + 30, cy + 26], fill=(232, 150, 40))
        for a in range(0, 360, 30):
            import math
            r1, r2 = 38, 52
            x_a = cx + int(r1 * math.cos(math.radians(a)))
            y_a = cy - 4 + int(r1 * math.sin(math.radians(a)))
            x_b = cx + int(r2 * math.cos(math.radians(a)))
            y_b = cy - 4 + int(r2 * math.sin(math.radians(a)))
            draw.line([x_a, y_a, x_b, y_b], fill=(232, 150, 40), width=4)
        for wx in range(x0 + 16, x1 - 16, 34):
            draw.arc([wx, y1 - 26, wx + 30, y1 - 8], 180, 360, fill=BLUE, width=3)
    elif kind == "train":
        draw.rectangle([x0 + 14, y0 + 30, x1 - 14, y0 + 62], fill=RED)
        for i in range(4):
            wx = x0 + 26 + i * 42
            draw.rectangle([wx, y0 + 38, wx + 28, y0 + 52], fill=(255, 255, 255))
        draw.line([x0 + 10, y0 + 70, x1 - 10, y0 + 70], fill=INK, width=3)
    elif kind == "ballot":
        draw.rectangle([x0 + 30, y0 + 34, x1 - 30, y0 + 66], outline=INK, width=3)
        draw.line([x0 + 40, y0 + 26, x0 + 70, y0 + 26], fill=INK, width=3)
        draw.text((x0 + 44, y0 + 38), "✓", font=font(FB, 22), fill=RED)
    elif kind == "coin":
        draw.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], outline=RED, width=4)
        draw.text((cx - 8, cy - 16), "B", font=font(FB, 30), fill=RED)
        draw.line([cx - 14, cy - 16, cx - 14, cy + 16], fill=RED, width=2)
        draw.line([cx - 10, cy - 16, cx - 10, cy + 16], fill=RED, width=2)
        draw.line([x0 + 20, y0 + 66, cx, y0 + 52, x1 - 20, y0 + 60], fill=BLUE, width=3)
    elif kind == "shield":
        draw.polygon([(cx, y0 + 16), (cx + 26, y0 + 26), (cx + 26, y0 + 54),
                      (cx, y0 + 70), (cx - 26, y0 + 54), (cx - 26, y0 + 26)],
                     outline=BLUE, width=3)
        draw.text((cx - 8, y0 + 32), "!", font=font(FB, 24), fill=RED)
    elif kind == "dome":
        draw.arc([cx - 28, y0 + 26, cx + 28, y0 + 66], 180, 360, fill=INK, width=3)
        draw.rectangle([cx - 28, y0 + 46, cx + 28, y0 + 66], outline=INK, width=3)
        draw.line([cx, y0 + 14, cx, y0 + 26], fill=INK, width=3)
    elif kind == "plane":
        draw.polygon([(x0 + 18, cy + 6), (x1 - 30, cy - 12), (x1 - 18, cy - 2),
                      (x1 - 30, cy + 2), (x0 + 30, cy + 14)], fill=BLUE)
        draw.polygon([(cx - 6, cy - 16), (cx + 8, cy - 16), (cx + 2, cy + 2)], fill=BLUE)
    elif kind == "bank":
        for i in range(4):
            bx = x0 + 22 + i * 40
            draw.line([bx, y0 + 34, bx, y0 + 60], fill=INK, width=4)
        draw.polygon([(x0 + 12, y0 + 30), (cx, y0 + 12), (x1 - 12, y0 + 30)], fill=INK)
        draw.line([x0 + 12, y0 + 64, x1 - 12, y0 + 64], fill=INK, width=3)
    elif kind == "mountain":
        draw.polygon([(x0 + 14, y0 + 66), (cx - 8, y0 + 20), (cx + 12, y0 + 42),
                      (cx + 26, y0 + 24), (x1 - 14, y0 + 66)], outline=INK, width=3)
        draw.polygon([(cx - 8, y0 + 20), (cx - 2, y0 + 30), (cx - 14, y0 + 30)], fill=(255, 255, 255))
    elif kind == "atom":
        draw.ellipse([cx - 26, cy - 12, cx + 26, cy + 12], outline=BLUE, width=3)
        draw.ellipse([cx - 12, cy - 26, cx + 12, cy + 26], outline=BLUE, width=3)
        draw.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=RED)
    elif kind == "ball":
        draw.ellipse([cx - 24, cy - 24, cx + 24, cy + 24], outline=INK, width=3)
        draw.polygon([(cx, cy - 8), (cx + 8, cy), (cx, cy + 8), (cx - 8, cy)], fill=INK)


def draw_mini(draw, kind, cx, cy):
    WHT = (255, 255, 255)
    if kind == "train":
        draw.rectangle([cx - 11, cy - 7, cx + 11, cy + 7], outline=WHT, width=2)
        draw.line([cx - 6, cy - 7, cx - 6, cy + 7], fill=WHT, width=1)
        draw.line([cx + 6, cy - 7, cx + 6, cy + 7], fill=WHT, width=1)
    elif kind == "ballot":
        draw.rectangle([cx - 9, cy - 7, cx + 9, cy + 7], outline=WHT, width=2)
        draw.line([cx - 5, cy, cx - 1, cy + 4, cx + 6, cy - 5], fill=WHT, width=2)
    elif kind == "coin":
        draw.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], outline=WHT, width=2)
        draw.text((cx - 4, cy - 7), "B", font=font(FB, 12), fill=WHT)
    elif kind == "shield":
        draw.polygon([(cx, cy - 9), (cx + 8, cy - 5), (cx + 8, cy + 4),
                      (cx, cy + 10), (cx - 8, cy + 4), (cx - 8, cy - 5)],
                     outline=WHT, width=2)
    elif kind == "dome":
        draw.arc([cx - 9, cy - 4, cx + 9, cy + 10], 180, 360, fill=WHT, width=2)
        draw.line([cx - 9, cy + 8, cx + 9, cy + 8], fill=WHT, width=2)
    elif kind == "plane":
        draw.polygon([(cx - 10, cy + 2), (cx + 10, cy - 5), (cx + 6, cy + 1),
                      (cx + 10, cy + 4), (cx - 6, cy + 6)], fill=WHT)
    elif kind == "bank":
        draw.line([cx - 8, cy - 8, cx + 8, cy - 8], fill=WHT, width=2)
        for bx in (cx - 6, cx - 2, cx + 2, cx + 6):
            draw.line([bx, cy - 6, bx, cy + 6], fill=WHT, width=2)
        draw.line([cx - 9, cy + 8, cx + 9, cy + 8], fill=WHT, width=2)
    elif kind == "mountain":
        draw.polygon([(cx - 10, cy + 8), (cx - 2, cy - 8), (cx + 3, cy + 1),
                      (cx + 6, cy - 4), (cx + 10, cy + 8)], outline=WHT, width=2)
    elif kind == "atom":
        draw.ellipse([cx - 9, cy - 4, cx + 9, cy + 4], outline=WHT, width=2)
        draw.ellipse([cx - 4, cy - 9, cx + 4, cy + 9], outline=WHT, width=2)
        draw.ellipse([cx - 1, cy - 1, cx + 1, cy + 1], fill=WHT)
    elif kind == "ball":
        draw.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], outline=WHT, width=2)
        draw.polygon([(cx, cy - 3), (cx + 3, cy), (cx, cy + 3), (cx - 3, cy)], fill=WHT)


def main():
    with open("stories.json") as f:
        S = json.load(f)
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- header ----
    d.text((M, 24), "THE WORLD IN ONE IMAGE", font=font(FS, 36), fill=INK)
    d.text((M, 72), "FRIDAY  ·  THE DAY'S NEWS IN ONE PICTURE", font=font(FB, 14), fill=MUTED)
    d.rectangle([800, 22, 1002, 76], outline=RED, width=2)
    d.text((812, 28), "DATE CHECK", font=font(FB, 11), fill=RED)
    d.text((812, 44), "4 DEC 2026", font=font(FB, 20), fill=RED)
    d.line([M, 108, 1002, 108], fill=INK, width=2)

    # ---- headlines ----
    colw, gap = 318, 13
    for i, h in enumerate(S["headlines"]):
        x = M + i * (colw + gap)
        d.rectangle([x, 122, x + colw, 244], outline=LINE, width=1, fill=(255, 255, 255))
        draw_art(d, h["art"], (x, 122, x + colw, 244))
        d.text((x, 252), h["kicker"], font=font(FB, 11), fill=RED)
        badge(d, 0, 252, h["source"], right=x + colw)
        title_lines = wrap(d, h["title"], font(FB, 23), colw)[:2]
        y = 270
        for ln in title_lines:
            d.text((x, y), ln, font=font(FB, 23), fill=INK)
            y += 26
        deck_lines = wrap(d, h["deck"], font(FR, 13), colw)[:3]
        y = 324
        for ln in deck_lines:
            d.text((x, y), ln, font=font(FR, 13), fill=(60, 60, 60))
            y += 16
    d.line([M, 376, 1002, 376], fill=LINE, width=1)

    # ---- numbers bar ----
    cellw = 980 / 6
    for i, n in enumerate(S["numbers"]):
        x = M + i * cellw
        d.text((x + 8, 386), n["value"], font=font(FB, 22), fill=RED)
        d.text((x + 8, 412), n["label"], font=font(FR, 10), fill=MUTED)
        if i:
            d.line([x, 384, x, 426], fill=LINE, width=1)
    d.line([M, 432, 1002, 432], fill=INK, width=2)

    # ---- cards: 2 rows x 5 ----
    cw, ch, cgap = 188, 100, 10
    for i, c in enumerate(S["cards"]):
        r, col = divmod(i, 5)
        x = M + col * (cw + cgap)
        y = 442 + r * (ch + 8)
        d.rectangle([x, y, x + cw, y + ch], outline=LINE, width=1, fill=CARD_BG)
        d.rectangle([x, y, x + cw, y + 24], fill=BLUE)
        draw_mini(d, c["art"], x + cw - 18, y + 12)
        d.text((x + 6, y + 5), c["region"], font=font(FB, 9), fill=(255, 255, 255))
        tl = wrap(d, c["title"], font(FB, 13), cw - 12)[:2]
        yy = y + 29
        for ln in tl:
            d.text((x + 6, yy), ln, font=font(FB, 13), fill=INK)
            yy += 15
        dl = wrap(d, c["deck"], font(FR, 10), cw - 12)[:2]
        yy = y + 61
        for ln in dl:
            d.text((x + 6, yy), ln, font=font(FR, 10), fill=(60, 60, 60))
            yy += 12
        badge(d, x + 6, y + ch - 15, c["source"])
    d.line([M, 650, 1002, 650], fill=INK, width=2)

    # ---- briefs: 2 columns x 16 ----
    briefs = S["briefs"]
    for col in range(2):
        x = M + col * 496
        for row in range(16):
            b = briefs[col * 16 + row]
            y = 658 + row * 13
            f = font(FB, 11)
            tw = d.textlength(b["title"], font=f)
            d.text((x, y), "•", font=f, fill=RED)
            d.text((x + 12, y), b["title"], font=f, fill=INK)
            badge(d, 0, y + 1, b["source"], right=x + 484)
    d.line([M, 872, 1002, 872], fill=INK, width=2)

    # ---- bottom: map + stats/timeline ----
    d.text((M, 880), "WHERE IT HAPPENED", font=font(FB, 11), fill=RED)
    map_box = (M, 894, 498, 972)
    draw_map(d, S["map"], map_box)
    kf = font(FR, 8)
    d.text((M, 976), "1 OSLO · 2 LONDON · 3 ROME · 4 RIYADH · 5 TEHRAN · 6 ISLAMABAD · 7 KATHMANDU", font=kf, fill=INK)
    d.text((M, 989), "8 NEW DELHI · 9 TOKYO · 10 CANBERRA · 11 WASHINGTON · 12 CARACAS · 13 MEXICO CITY", font=kf, fill=INK)
    d.text((512, 880), "BY REGION", font=font(FB, 11), fill=RED)
    stats = [("ASIA", 15), ("AMERICAS", 12), ("EUROPE", 7),
             ("M. EAST", 7), ("OCEANIA", 3), ("AFRICA", 1)]
    sx = 512
    for name, n in stats:
        txt = f"{name} {n}"
        w = d.textlength(txt, font=font(FB, 11)) + 14
        d.rounded_rectangle([sx, 896, sx + w, 916], radius=3, outline=BLUE, width=1)
        d.text((sx + 7, 899), txt, font=font(FB, 11), fill=BLUE)
        sx += w + 6
    d.text((512, 924), "THROUGH THE DAY · UTC", font=font(FB, 11), fill=RED)
    tl = [("00:30", "WMO warns El Niño lasts into 2027"),
          ("01:50", "Monash IVF reports data breach"),
          ("02:28", "UN: 150 ships hit in Mideast in 2026"),
          ("03:05", "White House meets AI accord signers"),
          ("04:18", "Senate Dems move to block Saudi deal"),
          ("14:30", "Bolton sentencing hearing in Maryland"),
          ("20:00", "Kim ends state visit to China")]
    yy = 938
    for t, txt in tl:
        d.text((512, yy), t, font=font(FB, 9), fill=RED)
        d.text((556, yy), txt, font=font(FR, 9), fill=INK)
        yy += 9

    # ---- deterministic paper grain ----
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    rnd = random.Random(20261204)
    for _ in range(150000):
        x = rnd.randrange(W)
        y = rnd.randrange(H)
        v = rnd.choice([0, 0, 0, 255, 255, 255])
        od.point((x, y), fill=(v, v, v, 14))
    img = Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")
    img.save("entry.png", optimize=True)


NA = [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 80), (-80, 73),
      (-65, 60), (-55, 52), (-60, 46), (-70, 42), (-75, 35), (-80, 32), (-85, 30),
      (-90, 21), (-95, 19), (-100, 17), (-105, 20), (-110, 23), (-115, 28), (-120, 34),
      (-125, 40), (-125, 49), (-135, 58), (-150, 60), (-165, 60)]
SA = [(-80, 9), (-75, 11), (-70, 12), (-60, 8), (-52, 5), (-50, 0), (-45, -3),
      (-35, -8), (-40, -20), (-48, -28), (-55, -35), (-65, -40), (-70, -52),
      (-73, -50), (-73, -40), (-72, -20), (-78, -5), (-81, 0), (-80, 6)]
AF = [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (30, 31), (35, 28),
      (40, 15), (48, 11), (51, 12), (44, 0), (40, -10), (35, -18), (32, -26),
      (28, -33), (20, -35), (15, -27), (12, -18), (9, -2), (9, 4), (-8, 4),
      (-13, 8), (-17, 12)]
EU = [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (10, 59),
      (18, 56), (21, 55), (24, 58), (28, 60), (30, 62), (25, 65), (20, 70),
      (15, 70), (10, 64), (5, 60), (5, 58), (-5, 50), (-9, 43)]
AS = [(30, 36), (35, 36), (40, 38), (45, 40), (50, 42), (55, 45), (60, 45),
      (65, 50), (70, 55), (75, 60), (80, 68), (90, 72), (100, 75), (110, 76),
      (130, 72), (150, 70), (170, 66), (178, 65), (170, 60), (160, 58),
      (158, 52), (150, 45), (140, 40), (135, 35), (130, 33), (127, 35),
      (122, 38), (120, 32), (118, 25), (110, 20), (105, 10), (100, 8),
      (98, 12), (95, 16), (90, 22), (85, 20), (80, 15), (77, 8), (75, 12),
      (72, 20), (68, 23), (62, 25), (58, 26), (54, 27), (50, 29), (48, 30),
      (44, 29), (40, 32), (35, 36)]
AU = [(113, -22), (114, -30), (115, -35), (120, -34), (125, -32), (130, -32),
      (135, -35), (140, -38), (145, -38), (150, -37), (153, -32), (150, -27),
      (146, -19), (142, -15), (142, -11), (137, -12), (135, -15), (132, -12),
      (130, -13), (126, -14), (122, -17), (118, -20), (114, -22)]
GL = [(-58, 64), (-45, 60), (-40, 70), (-30, 76), (-55, 80), (-65, 76), (-60, 70)]


def draw_map(d, dots, box):
    x0, y0, x1, y1 = box
    lon0, lon1, lat0, lat1 = -170, 190, -55, 82

    def px(lon, lat):
        return (x0 + (lon - lon0) / (lon1 - lon0) * (x1 - x0),
                y0 + (lat1 - lat) / (lat1 - lat0) * (y1 - y0))

    for poly in (NA, SA, AF, EU, AS, AU, GL):
        pts = [px(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=(214, 226, 232), outline=(120, 130, 140))
    f = font(FB, 9)
    for dot in dots:
        lonlat = {"OSLO": (10.7, 59.9), "LONDON": (-0.1, 51.5), "ROME": (12.5, 41.9),
                  "RIYADH": (46.7, 24.7), "TEHRAN": (51.4, 35.7),
                  "ISLAMABAD": (73.1, 33.7), "KATHMANDU": (85.3, 27.7),
                  "NEW DELHI": (77.2, 28.6), "TOKYO": (139.7, 35.7),
                  "CANBERRA": (149.1, -35.3), "WASHINGTON": (-77.0, 38.9),
                  "CARACAS": (-66.9, 10.5), "MEXICO CITY": (-99.1, 19.4)}[dot["name"]]
        cx, cy = px(*lonlat)
        d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=RED, outline=(255, 255, 255))
        d.text((cx + 5, cy - 5), str(dot["n"]), font=font(FB, 8), fill=RED)


if __name__ == "__main__":
    main()
