#!/usr/bin/env python3
"""Draw entry.png for news-image-20261204: a one-page newspaper front page
summing up Friday, 4 December 2026. All artwork is drawn from basic shapes
with Pillow; no photos, no logos, no copied art. Deterministic output."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

NAVY = (20, 33, 61)
NAVY_DARK = (13, 22, 42)
GOLD = (212, 175, 55)
PAPER = (247, 243, 232)
INK = (24, 24, 24)
RED = (178, 34, 34)
GREY = (90, 90, 90)
CARD_BG = (255, 255, 255)
LINE = (200, 192, 172)


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_TITLE = font("DejaVuSans-Bold.ttf", 62)
F_DATE = font("DejaVuSans-Bold.ttf", 38)
F_LEAD = font("DejaVuSans-Bold.ttf", 54)
F_LEAD_SUB = font("DejaVuSans.ttf", 25)
F_CARD_H = font("DejaVuSans-Bold.ttf", 22)
F_CARD_B = font("DejaVuSans.ttf", 18)
F_LABEL = font("DejaVuSans-Bold.ttf", 22)
F_FOOT = font("DejaVuSans.ttf", 18)
F_FOOT_B = font("DejaVuSans-Bold.ttf", 18)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill, spacing=6):
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


def draw_candle_scene(d, x0, y0, x1, y1):
    """Kyiv mourning pictogram: night skyline, lit windows, one tall candle."""
    d.rectangle([x0, y0, x1, y1], fill=NAVY_DARK)
    # stars
    for sx, sy in [(x0 + 30, y0 + 22), (x0 + 90, y0 + 40), (x0 + 160, y0 + 18),
                   (x0 + 230, y0 + 36), (x0 + 300, y0 + 24), (x0 + 350, y0 + 44)]:
        d.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=GOLD)
    # skyline silhouettes
    base = y1 - 18
    buildings = [(0, 150, 96), (66, 120, 70), (140, 170, 104), (220, 130, 76),
                 (300, 160, 92)]
    for bx, bh, bw in buildings:
        d.rectangle([x0 + bx, base - bh, x0 + bx + bw, base], fill=(8, 14, 30))
        # lit windows
        for wy in range(base - bh + 14, base - 12, 26):
            for wx in range(x0 + bx + 12, x0 + bx + bw - 10, 22):
                if (wx + wy) % 3 == 0:
                    d.rectangle([wx, wy, wx + 6, wy + 8], fill=(255, 214, 90))
    # candle
    cx = x0 + (x1 - x0) // 2
    d.rectangle([cx - 26, base - 120, cx + 26, base], fill=(240, 235, 220))
    d.rectangle([cx - 26, base - 120, cx + 26, base - 104], fill=(210, 200, 180))
    d.line([cx, base - 132, cx, base - 120], fill=INK, width=3)
    d.ellipse([cx - 16, base - 168, cx + 16, base - 128], fill=(255, 180, 40))
    d.ellipse([cx - 8, base - 156, cx + 8, base - 132], fill=(255, 236, 150))
    # glow
    d.ellipse([cx - 46, base - 190, cx + 46, base - 106],
              outline=(255, 200, 80), width=2)


def icon_train(d, x, y, s, col):
    d.rectangle([x, y, x + s, y + s], fill=col)
    d.rectangle([x + 10, y + 12, x + s - 10, y + s - 22], fill=(255, 255, 255))
    d.rectangle([x + 16, y + 18, x + s // 2 - 4, y + 34], fill=NAVY)
    d.rectangle([x + s // 2 + 4, y + 18, x + s - 16, y + 34], fill=NAVY)
    d.ellipse([x + 12, y + s - 18, x + 24, y + s - 6], fill=INK)
    d.ellipse([x + s - 24, y + s - 18, x + s - 12, y + s - 6], fill=INK)


def icon_chip(d, x, y, s, col):
    d.rectangle([x, y, x + s, y + s], fill=col)
    for i in range(3):
        px = x + 12 + i * 20
        d.rectangle([px, y + 4, px + 8, y + 12], fill=INK)
        d.rectangle([px, y + s - 12, px + 8, y + s - 4], fill=INK)
        py = y + 12 + i * 20
        d.rectangle([x + 4, py, x + 12, py + 8], fill=INK)
        d.rectangle([x + s - 12, py, x + s - 4, py + 8], fill=INK)
    d.rectangle([x + 14, y + 14, x + s - 14, y + s - 14], fill=(255, 255, 255))
    d.rectangle([x + 24, y + 24, x + s - 24, y + s - 24], fill=NAVY)


def icon_coin(d, x, y, s, col):
    d.rectangle([x, y, x + s, y + s], fill=col)
    d.ellipse([x + 8, y + 8, x + s - 8, y + s - 8], fill=(255, 200, 40))
    d.text((x + s // 2 - 9, y + 12), "B", font=font("DejaVuSans-Bold.ttf", 34),
           fill=NAVY)
    d.line([x + 8, y + s - 12, x + 24, y + s - 26, x + 38, y + s - 16,
            x + s - 8, y + s - 30], fill=RED, width=4)


def icon_ship(d, x, y, s, col):
    d.rectangle([x, y, x + s, y + s], fill=col)
    d.polygon([(x + 8, y + 40), (x + s - 8, y + 40), (x + s - 18, y + 54),
               (x + 18, y + 54)], fill=NAVY)
    d.rectangle([x + 14, y + 22, x + 26, y + 40], fill=RED)
    d.rectangle([x + 28, y + 26, x + 40, y + 40], fill=(255, 255, 255))
    d.rectangle([x + 42, y + 22, x + s - 8, y + 40], fill=GOLD)
    for wy in (y + 58, y + 62):
        d.line([x + 8, wy, x + s - 8, wy], fill=(120, 170, 220), width=2)


def icon_flag(d, x, y, s, col):
    d.rectangle([x, y, x + s, y + s], fill=col)
    d.line([x + 14, y + 10, x + 14, y + s - 10], fill=INK, width=4)
    d.polygon([(x + 14, y + 10), (x + s - 12, y + 20), (x + 14, y + 32)],
              fill=RED)
    d.rectangle([x + 12, y + s - 12, x + s - 12, y + s - 8], fill=INK)


def card(d, x, y, w, h, icon_fn, accent, headline, body):
    d.rectangle([x, y, x + w, y + h], fill=CARD_BG, outline=LINE, width=2)
    d.rectangle([x, y, x + w, y + 6], fill=accent)
    icon_fn(d, x + 14, y + 20, 56, accent)
    hl = wrap(d, headline, F_CARD_H, w - 86)
    text_block(d, x + 72, y + 18, hl[:2], F_CARD_H, INK, spacing=2)
    bl = wrap(d, body, F_CARD_B, w - 28)
    text_block(d, x + 14, y + 88, bl[:3], F_CARD_B, (60, 60, 60), spacing=3)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([0, 0, W, 152], fill=NAVY)
    d.rectangle([0, 152, W, 158], fill=GOLD)
    title = "THE WORLD TODAY"
    tw = d.textlength(title, font=F_TITLE)
    d.text(((W - tw) / 2, 18), title, font=F_TITLE, fill=(255, 255, 255))
    date = "FRIDAY, 4 DECEMBER 2026"
    dw = d.textlength(date, font=F_DATE)
    d.text(((W - dw) / 2, 96), date, font=F_DATE, fill=GOLD)

    # ---- lead story: Kyiv mourns ----
    d.rectangle([28, 176, 996, 452], fill=CARD_BG, outline=LINE, width=2)
    d.rectangle([28, 176, 996, 182], fill=RED)
    draw_candle_scene(d, 44, 192, 420, 436)
    d.text((448, 196), "KYIV MOURNS", font=F_LEAD, fill=RED)
    lead_sub = ("Kyiv holds a day of mourning for the 13 killed in "
                "three days of Russian missile and drone strikes. "
                "A shopping mall was hit; the National Opera and the "
                "German embassy damaged.")
    sub = wrap(d, lead_sub, F_LEAD_SUB, 996 - 448 - 24)
    text_block(d, 448, 264, sub, F_LEAD_SUB, INK, spacing=4)
    d.text((448, 424), "UKRAINE  —  33+ KILLED NATIONWIDE",
           font=F_LABEL, fill=GREY)

    # ---- also today ----
    d.text((28, 470), "ALSO TODAY", font=F_LABEL, fill=NAVY)
    d.line([170, 484, 996, 484], fill=LINE, width=2)

    cards = [
        (icon_train, NAVY, "Kim ends first China state visit",
         "After meeting Xi in Beijing and touring Tianjin port, Kim heads home by train."),
        (icon_chip, (40, 90, 140), "Nvidia chief grilled by Senate",
         "CEO Jensen Huang admits under oath some Nvidia chips were smuggled to China."),
        (icon_coin, (120, 90, 30), "Bitcoin tumbles on quantum fears",
         "Bitcoin falls to about $52,500 as US firms urge a faster shift to post-quantum encryption."),
        (icon_ship, (30, 110, 130), "More tankers hit mines in Hormuz",
         "Iran says more tankers struck sea mines as the US blockade continues."),
        (icon_flag, (140, 60, 60), "UAE quits the Quad on Sudan",
         "The UAE withdraws from the international grouping on the Sudan conflict."),
    ]
    cw, ch, gap = 312, 176, 16
    for i, (fn, ac, hl, bd) in enumerate(cards):
        row, col = divmod(i, 3)
        x = 28 + col * (cw + gap)
        y = 500 + row * (ch + gap)
        card(d, x, y, cw, ch, fn, ac, hl, bd)

    # markets mini-panel in the empty slot (row 2, col 3)
    mx, my = 28 + 2 * (cw + gap), 500 + (ch + gap)
    d.rectangle([mx, my, mx + cw, my + ch], fill=NAVY, outline=LINE, width=2)
    d.text((mx + 16, my + 14), "MARKETS", font=F_LABEL, fill=GOLD)
    d.text((mx + 16, my + 52), "Bitcoin  $52,500  ▼ 8–12%",
           font=F_CARD_B, fill=(255, 255, 255))
    d.text((mx + 16, my + 82), "Gold jumps as crypto slides",
           font=F_CARD_B, fill=(255, 255, 255))
    d.text((mx + 16, my + 112), "Crypto market down ~8%",
           font=F_CARD_B, fill=(255, 255, 255))
    d.text((mx + 16, my + 142), "FRIDAY, 4 DECEMBER 2026",
           font=F_FOOT_B, fill=GOLD)

    # ---- footer headlines ----
    fy = 880
    d.line([28, fy, 996, fy], fill=LINE, width=2)
    d.text((28, fy + 8), "MORE TODAY", font=F_LABEL, fill=NAVY)
    foot = [
        "India passes women's reservation bill, 177–65 in the Rajya Sabha",
        "UN seeks $2.8 billion to fight hunger in Africa",
        "Magnitude 5.5 earthquake hits Turkey's Çorum province",
        "Gukesh draws Game 7, World Chess Championship 2026",
    ]
    y = fy + 40
    for line in foot:
        d.text((28, y), "•  " + line, font=F_FOOT, fill=INK)
        y += 24

    out = os.environ.get("OUT", "entry.png")
    img.save(out, "PNG", optimize=True)


if __name__ == "__main__":
    main()
