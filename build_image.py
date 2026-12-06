#!/usr/bin/env python3
"""Draw the 6 December 2026 world-news front page (1024x1024 PNG).

Written fresh in this session. Layout: masthead, one lead story (the
Fort Hood execution, carried out on Saturday), four middle panels
(China tunnel fire, Reko Diq siege ends, Riyadh targeted again, F-16
down near Hormuz), a wide Bitcoin strip at the bottom, an "also
today" line and a source footer. Every panel draws its words first
and only then fills the space left below (lead: to the right of) the
text with its picture, so words and art can never overlap.
Deterministic: no randomness, no timestamps, fixed fonts, fixed
geometry.
"""
import math

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (249, 245, 235)
PANEL = (255, 253, 247)
INK = (24, 24, 24)
BODY = (54, 51, 46)
MUTED = (98, 94, 88)
RULE = (152, 146, 134)
NAVY = (25, 34, 62)
NAVY_B = (50, 66, 110)
GOLD = (198, 155, 30)
CRIMSON = (178, 32, 32)
SKY = (233, 197, 141)
SKY_LOW = (213, 159, 109)
SUN = (242, 201, 92)
FLAG_R = (178, 34, 52)
FLAG_B = (60, 59, 110)
TUNNEL_DARK = (28, 26, 30)
FIRE = (238, 128, 34)
FIRE_HOT = (252, 190, 60)
EMBER = (200, 70, 26)
DESERT = (238, 224, 196)
DUNE = (214, 186, 140)
DUNE_D = (188, 152, 104)
PITWALL = (122, 90, 62)
PITFLOOR = (146, 104, 72)
NIGHTSKY = (28, 36, 64)
NIGHTLOW = (50, 60, 94)
BLAST = (240, 140, 40)
SMOKE = (112, 112, 116)
COIN = (247, 147, 26)
PALE = (238, 232, 220)
CREAM_SQ = (232, 220, 196)
WOOD = (96, 74, 52)
SEA = (98, 140, 170)
SEA_D = (66, 110, 142)
WAVE = (182, 212, 230)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def load_font(path, size):
    return ImageFont.truetype(path, size)


def fit_lines(d, text, fnt, width):
    """Greedy wrap of `text` to lines no wider than `width` pixels."""
    out = []
    for para in text.split("\n"):
        words = para.split()
        if not words:
            out.append("")
            continue
        cur = words[0]
        for word in words[1:]:
            trial = cur + " " + word
            if d.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                out.append(cur)
                cur = word
        out.append(cur)
    return out


def put_lines(d, x, y, lines, fnt, fill=INK):
    """Draw lines downward; return the y just under the last one."""
    step = int(fnt.size * 1.26)
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=fill)
        y += step
    return y


def blurb(d, x, y, w, kicker, head, body, head_size=25, body_size=17):
    """Kicker + headline + body in width w; returns y under the body."""
    kf = load_font(SANS_B, 14)
    hf = load_font(SERIF_B, head_size)
    bf = load_font(SANS, body_size)
    y = put_lines(d, x, y, [kicker], kf, fill=CRIMSON)
    y += 2
    y = put_lines(d, x, y, fit_lines(d, head, hf, w), hf)
    y += 3
    y = put_lines(d, x, y, fit_lines(d, body, bf, w), bf, fill=BODY)
    return y


def art_forthood(d, x, y, w, h):
    """Dawn over the base: low sun, flag at half-staff, barracks."""
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.rectangle([x, y + int(h * 0.60), x + w, y + h], fill=SKY_LOW)
    # low sun on the left, clear of the flagpole
    d.ellipse([x + int(w * 0.06), y + int(h * 0.08),
               x + int(w * 0.06) + int(w * 0.22),
               y + int(h * 0.08) + int(w * 0.22)], fill=SUN)
    # barracks blocks along the bottom edge
    for bx, bw, bh in ((0.02, 0.24, 0.30), (0.30, 0.18, 0.38), (0.54, 0.22, 0.28)):
        d.rectangle([x + w * bx, y + h - h * bh, x + w * (bx + bw), y + h],
                    fill=NAVY_B)
        for row in range(2):
            d.rectangle([x + w * (bx + 0.04), y + h - h * bh + 6 + row * 13,
                         x + w * (bx + 0.04) + 9,
                         y + h - h * bh + 14 + row * 13],
                        fill=(240, 210, 110))
    # flagpole; the flag flies at half-staff
    px = x + w * 0.72
    d.line([px, y + 6, px, y + int(h * 0.68)], fill=NAVY, width=4)
    fw, fh = w * 0.20, 44
    top = y + int(h * 0.30)
    for i in range(7):
        col = FLAG_R if i % 2 == 0 else (255, 255, 255)
        d.rectangle([px + 3, top + i * fh / 7, px + 3 + fw,
                     top + (i + 1) * fh / 7], fill=col)
    d.rectangle([px + 3, top, px + 3 + fw * 0.42, top + fh * 4 / 7], fill=FLAG_B)
    for r in range(2):
        for c in range(3):
            d.ellipse([px + 6 + c * 8, top + 4 + r * 8, px + 10 + c * 8,
                       top + 8 + r * 8], fill=(255, 255, 255))


def art_tunnel(d, x, y, w, h):
    """A tunnel mouth at night: fire glow inside, smoke above, road."""
    d.rectangle([x, y, x + w, y + h], fill=(58, 52, 48))
    # the tunnel opening, a pale arch cut into the hillside
    d.rectangle([x + w * 0.12, y + h * 0.42, x + w * 0.88, y + h], fill=(14, 12, 16))
    d.pieslice([x + w * 0.12, y + h * 0.10, x + w * 0.88, y + h * 0.74],
               180, 360, fill=(14, 12, 16))
    # fire glow and tall flames inside the mouth
    cx, cy = x + w * 0.50, y + h * 0.66
    for r, col in ((h * 0.34, (238, 128, 34)), (h * 0.23, (252, 190, 60)),
                   (h * 0.13, (255, 226, 130))):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
    for fx, fh in ((0.28, 0.42), (0.43, 0.55), (0.57, 0.46), (0.70, 0.34)):
        d.polygon([(x + w * fx, y + h * 0.98),
                   (x + w * (fx + 0.05), y + h * (0.98 - fh)),
                   (x + w * (fx + 0.10), y + h * 0.98)], fill=FIRE_HOT)
    # two smoke puffs drifting up out of the mouth
    for r, xx, yy in ((h * 0.14, 0.44, 0.06), (h * 0.10, 0.58, 0.00)):
        d.ellipse([x + w * xx - r, y + h * yy, x + w * xx + r,
                   y + h * yy + 2 * r], fill=SMOKE)
    # road with two car silhouettes stopped short of the mouth
    d.rectangle([x, y + h * 0.92, x + w, y + h], fill=(52, 50, 54))
    for tx in (0.14, 0.68):
        d.rectangle([x + w * tx, y + h * 0.84, x + w * (tx + 0.14), y + h * 0.92],
                    fill=(18, 18, 20))
        d.rectangle([x + w * (tx + 0.03), y + h * 0.78,
                     x + w * (tx + 0.10), y + h * 0.84], fill=(18, 18, 20))


def art_reko(d, x, y, w, h):
    """Desert ridges over a terraced open pit, rescue helicopter above."""
    d.rectangle([x, y, x + w, y + h], fill=DESERT)
    d.polygon([(x, y + h), (x + w * 0.24, y + h * 0.30), (x + w * 0.52, y + h)],
              fill=DUNE_D)
    d.polygon([(x + w * 0.46, y + h), (x + w * 0.74, y + h * 0.18),
               (x + w, y + h)], fill=DUNE)
    # terraced pit
    d.polygon([(x + w * 0.08, y + h * 0.62), (x + w * 0.92, y + h * 0.62),
               (x + w * 0.82, y + h), (x + w * 0.18, y + h)], fill=PITWALL)
    for i in range(3):
        yy = y + h * (0.70 + i * 0.10)
        d.line([x + w * (0.12 + i * 0.05), yy, x + w * (0.88 - i * 0.05), yy],
               fill=PITFLOOR, width=3)
    # haul truck on the pit floor, kept inside the scene
    tx, ty = x + w * 0.56, y + h * 0.60
    d.rectangle([tx, ty, tx + 26, ty + 9], fill=(240, 200, 60))
    d.rectangle([tx + 26, ty + 3, tx + 36, ty + 9], fill=(60, 60, 60))
    for wx in (tx + 5, tx + 19, tx + 30):
        d.ellipse([wx, ty + 9, wx + 6, ty + 15], fill=(30, 30, 30))
    # rescue helicopter crossing the upper sky, clear of the ridges
    hx, hy = x + w * 0.06, y + h * 0.05
    d.ellipse([hx, hy, hx + 34, hy + 11], fill=(40, 40, 44))
    d.rectangle([hx + 31, hy + 3, hx + 48, hy + 7], fill=(40, 40, 44))
    d.line([hx + 5, hy - 5, hx + 29, hy - 5], fill=(40, 40, 44), width=3)
    d.line([hx + 17, hy - 11, hx + 17, hy - 5], fill=(40, 40, 44), width=2)


def art_riyadh(d, x, y, w, h):
    """Night skyline: towers, an intercept flash, two missile streaks."""
    d.rectangle([x, y, x + w, y + h], fill=NIGHTSKY)
    d.rectangle([x, y + h * 0.58, x + w, y + h], fill=NIGHTLOW)
    base = y + h
    for bx, bw, bh in ((0.03, 0.15, 0.42), (0.21, 0.12, 0.58), (0.36, 0.16, 0.48),
                       (0.55, 0.13, 0.66), (0.71, 0.11, 0.50), (0.85, 0.12, 0.40)):
        top = base - h * bh
        d.rectangle([x + w * bx, top, x + w * (bx + bw), base], fill=NAVY)
        nwin = max(0, int((h * bh - 12) / 13))
        for wy in range(nwin):
            d.rectangle([x + w * (bx + 0.03), top + 6 + wy * 13,
                         x + w * (bx + 0.03) + 8, top + 14 + wy * 13],
                        fill=(240, 210, 110))
    # intercept flash high above the middle tower
    bx, by = x + w * 0.47, y + h * 0.22
    for r, col in ((h * 0.30, (240, 140, 40)), (h * 0.20, (250, 180, 60)),
                   (h * 0.10, (255, 220, 120))):
        d.ellipse([bx - r, by - r, bx + r, by + r], fill=col)
    # two streaks rising diagonally toward the flash
    d.line([x + w * 0.08, y + h * 0.88, bx - 10, by + 8], fill=(255, 220, 120),
           width=4)
    d.line([x + w * 0.92, y + h * 0.88, bx + 10, by + 8], fill=(255, 220, 120),
           width=4)
    # thin smoke trail from the flash
    for r, yy in ((h * 0.12, 0.30), (h * 0.08, 0.38)):
        d.ellipse([bx - r, y + h * yy, bx + r, y + h * yy + 2 * r], fill=SMOKE)


def art_f16(d, x, y, w, h):
    """Open sea: a banking jet, a parachute canopy, a drone boat below."""
    d.rectangle([x, y, x + w, y + h], fill=SEA)
    d.rectangle([x, y + h * 0.68, x + w, y + h], fill=SEA_D)
    for i, yy in enumerate((0.72, 0.82, 0.92)):
        d.arc([x + 8 + i * 14, y + h * yy, x + w - 8 - i * 10,
               y + h * (yy + 0.07)], 200, 340, fill=WAVE, width=3)
    # jet silhouette banking across the upper sky
    jx, jy = x + w * 0.22, y + h * 0.18
    d.polygon([(jx, jy + 4), (jx + 72, jy - 2), (jx + 86, jy + 6),
               (jx + 12, jy + 14)], fill=(30, 30, 34))
    d.polygon([(jx + 36, jy + 2), (jx + 54, jy - 18), (jx + 64, jy + 2)],
              fill=(30, 30, 34))
    d.polygon([(jx + 10, jy + 12), (jx + 24, jy + 28), (jx + 34, jy + 12)],
              fill=(30, 30, 34))
    # parachute canopy drifting down toward the water
    px, py = x + w * 0.70, y + h * 0.22
    d.pieslice([px - 24, py - 20, px + 24, py + 20], 180, 360, fill=(240, 240, 235))
    d.line([px - 22, py + 4, px - 4, py + 28], fill=(60, 60, 60), width=2)
    d.line([px + 22, py + 4, px + 4, py + 28], fill=(60, 60, 60), width=2)
    d.ellipse([px - 5, py + 28, px + 5, py + 38], fill=(40, 40, 44))
    # uncrewed rescue boat on the water, kept inside the scene
    bx, by = x + w * 0.58, y + h * 0.74
    d.rectangle([bx, by, bx + 56, by + 10], fill=(200, 60, 40))
    d.rectangle([bx + 22, by - 8, bx + 30, by], fill=(40, 40, 44))
    d.line([bx + 26, by - 18, bx + 26, by - 8], fill=(40, 40, 44), width=2)


def art_bitcoin(d, x, y, w, h):
    """Falling red bars, a big orange coin, and the Sunday price."""
    d.rectangle([x, y, x + w, y + h], fill=PALE)
    d.line([x + 8, y + h - 8, x + w - 8, y + h - 8], fill=RULE, width=2)
    bars = (0.68, 0.54, 0.40, 0.24)
    bw = w * 0.09
    for i, frac in enumerate(bars):
        bx = x + w * (0.06 + i * 0.15)
        bh = (h - 16) * frac
        col = CRIMSON if i == len(bars) - 1 else (150, 90, 70)
        d.rectangle([bx, y + h - 8 - bh, bx + bw, y + h - 8], fill=col)
    # the coin, a bold B (DejaVu has no Bitcoin glyph)
    cx, cy, r = x + w * 0.78, y + h * 0.40, h * 0.30
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=COIN)
    bf = load_font(SANS_B, max(12, int(r * 1.1)))
    d.text((cx - d.textlength("B", font=bf) / 2, cy - r * 0.55), "B",
           font=bf, fill=(255, 255, 255))
    # red down arrow at the left
    ax = x + w * 0.03
    d.line([ax, y + 4, ax, y + h * 0.45], fill=CRIMSON, width=5)
    d.polygon([(ax - 8, y + h * 0.45), (ax + 8, y + h * 0.45),
               (ax, y + h * 0.45 + 11)], fill=CRIMSON)
    # the Sunday price, under the coin, kept inside the scene
    pf = load_font(SANS_B, 18)
    price = "$43,230"
    d.text((cx - d.textlength(price, font=pf) / 2, cy + r + 3), price,
           font=pf, fill=NAVY)


def card(d, x, y, w, h, kicker, head, body, scene):
    """A panel: words first, then the scene in whatever space is left."""
    d.rectangle([x, y, x + w, y + h], fill=PANEL, outline=RULE, width=1)
    pad = 12
    ty = blurb(d, x + pad, y + 10, w - 2 * pad, kicker, head, body,
               head_size=24, body_size=15)
    sy = ty + 6
    if sy + 30 < y + h - 8:
        scene(d, x + pad, sy, w - 2 * pad, y + h - 8 - sy)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 28
    # ---- masthead ----
    title = "THE WORLD IN ONE DAY"
    tf = load_font(SERIF_B, 56)
    d.text(((W - d.textlength(title, font=tf)) / 2, 14), title, font=tf, fill=NAVY)
    dat = "SUNDAY 6 DECEMBER 2026"
    df = load_font(SANS_B, 25)
    d.text(((W - d.textlength(dat, font=df)) / 2, 84), dat, font=df, fill=GOLD)
    d.line([M, 118, W - M, 118], fill=GOLD, width=3)
    d.line([M, 123, W - M, 123], fill=NAVY, width=1)

    # ---- lead: Fort Hood, execution carried out ----
    ly, lh = 134, 258
    d.rectangle([M, ly, W - M, ly + lh], fill=PANEL, outline=RULE, width=1)
    lx, lw = M + 14, 580
    blurb(
        d, lx, ly + 12, lw, "USA  •  FORT HOOD",
        "Execution carried out: first US military execution in 65 years",
        "Nidal Hasan, 56, was executed by firing squad at 1.17 p.m. local "
        "time on Saturday at Fort Hood, Texas, for killing 13 soldiers in "
        "2009. The Army said the sentence was carried out as ordered. It "
        "is the US military's first execution since 1961 — and its first "
        "by firing squad since 1945.",
        head_size=32, body_size=18)
    art_forthood(d, lx + lw + 12, ly + 12, W - M - 14 - (lx + lw + 12), lh - 24)

    # ---- middle rows: tunnel / Reko Diq, Riyadh / F-16 ----
    gap = 10
    pw = (W - 2 * M - gap) // 2
    rows = [
        (404, [
            ("CHINA  •  FUJIAN",
             "Tunnel fire kills 26 in China",
             "A truck fire inside the Jikeng Tunnel on the "
             "Shenyang–Haikou Expressway late on Friday killed 26 people "
             "and injured 25. Twenty-two died at the scene; four more died "
             "in hospital. Forty-seven vehicles were involved.",
             art_tunnel),
            ("PAKISTAN  •  BALOCHISTAN",
             "Eight hostages killed as troops end mine siege",
             "Eight captives — one Australian, two South Africans and five "
             "Pakistanis — were killed after militants stormed Barrick's "
             "Reko Diq camp on Friday. Troops killed all seven attackers "
             "and evacuated more than 1,000 workers.",
             art_reko),
        ]),
        (632, [
            ("SAUDI ARABIA  •  RIYADH",
             "Riyadh targeted for a third straight night",
             "Saudi-led forces intercepted a ballistic missile aimed at "
             "the Riyadh region early on Saturday, the third night in a "
             "row the capital has been targeted. A separate strike hit a "
             "Red Sea port pier; nobody was hurt.",
             art_riyadh),
            ("GULF  •  HORMUZ",
             "F-16 down near Hormuz; pilot rescued by drone boat",
             "A US F-16 went down near the Strait of Hormuz on Friday. "
             "The pilot ejected near Oman and was picked up by an uncrewed "
             "drone boat, in good condition. What brought the jet down is "
             "under investigation.",
             art_f16),
        ]),
    ]
    for y, pair in rows:
        for i, (kick, head, body, scene) in enumerate(pair):
            card(d, M + i * (pw + gap), y, pw, 216, kick, head, body, scene)

    # ---- bottom: Bitcoin, wide ----
    fy, fh = 856, 104
    d.rectangle([M, fy, W - M, fy + fh], fill=PANEL, outline=RULE, width=1)
    blurb(
        d, M + 14, fy + 6, 640, "MARKETS  •  BITCOIN",
        "Bitcoin sinks to $43,230",
        "Bitcoin fell below $50,000 on Friday for the first time since "
        "August 2024, down more than 60% from its $126,000 peak. A US "
        "quantum warning set off the rout.",
        head_size=21, body_size=15)
    art_bitcoin(d, M + 668, fy + 8, W - M - 14 - (M + 668), fh - 16)

    # ---- also today + footer ----
    ay = 968
    af = load_font(SANS, 13)
    also = ("Also today: Chess — Game 10 today in Geneva, Sindarov leads "
            "Gukesh 5.5–3.5  •  Doha Forum, day two in Doha")
    d.text((M, ay), also, font=af, fill=MUTED)
    d.line([M, 1000, W - M, 1000], fill=RULE, width=1)
    ff = load_font(SANS, 13)
    foot = ("Sources: US Army, Reuters, AP, Xinhua, AFP, Chess.com, "
            "Finnhub — 6 December 2026")
    d.text((M, 1006), foot, font=ff, fill=MUTED)

    img.save("entry.png", format="PNG", optimize=False)
    print("wrote entry.png")


if __name__ == "__main__":
    main()
