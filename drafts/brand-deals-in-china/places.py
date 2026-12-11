"""Photo slides for the 'Brand deals in China' carousel: big Anton word, short subline on a dark band, WBN footer.
Usage: python3 drafts/brand-deals-in-china/places.py  -> writes slide-02.jpg ... slide-08.jpg next to this file
"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = Path(__file__).resolve().parent
PHOTOS = HERE.parents[1] / "assets" / "photos"
ANTON = "/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"
POPB = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
POPM = "/usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf"
MINT = (47, 224, 138)

# (file, crop box in source px (x0, y0, x1, y1) at 4:5, headline lines, subline with *mint* words)
SLIDES = [
    ("china-beach.jpg", (0, 110, 736, 1030), ["BEACHES"], "Palm trees and white sand on China's *tropical south coast.*"),
    ("china-snow.jpg", (20, 0, 708, 860), ["SNOW"], "*Harbin's ice city*, built fresh every winter."),
    ("china-shopping.jpg", (0, 40, 533, 706), ["SHOPPING"], "Malls with *indoor gardens* and *waterfalls.*"),
    ("china-river.jpg", (0, 40, 736, 960), ["RIVERS"], "Canal towns like *Zhouzhuang*, with stone bridges and koi."),
    ("china-mountains.jpg", (0, 60, 576, 780), ["MOUNTAINS"], "Peaks above the clouds, with *temples on the ridges.*"),
    ("china-modern.jpg", (0, 280, 736, 1200), ["MODERN", "LIFESTYLE"], "Rooftop views over *Shanghai's skyline.*"),
    ("china-ev.jpg", (55, 0, 644, 736), ["EV CARS"], "Electric supercars like the *BYD U9.*"),
]


def word_line(d, y, txt, maxw=930, size=300, track=14):
    f = ImageFont.truetype(ANTON, size)
    ws = [f.getlength(c) for c in txt]
    w = sum(ws) + track * (len(txt) - 1)
    if w > maxw:  # shrink to fit
        k = maxw / w
        return word_line(d, y, txt, maxw, int(size * k), track * k)
    top, bot = f.getbbox("B")[1], f.getbbox("B")[3]
    x = (1080 - w) / 2
    for c, cw in zip(txt, ws):
        d.text((x, y - top), c, font=f, fill=(255, 255, 255, 240))
        x += cw + track
    return y + bot - top


def rich(d, x, y, text, f, maxw):
    """Draw text with *mint* spans, wrapping at maxw. Returns height used."""
    # words = lists of (segment, mint) glued together; punctuation right after a span sticks to it
    words = []
    on = False
    for part in text.split("*"):
        toks = part.split(" ")
        for k, w in enumerate(toks):
            if not w:
                continue
            if k == 0 and words and w[0] in ",.!?;:":
                words[-1].append((w, on))
            else:
                words.append([(w, on)])
        on = not on
    wlen = lambda wd: sum(f.getlength(s) for s, _ in wd)
    lines, cur, cw = [], [], 0
    sp = f.getlength(" ")
    for wd in words:
        wl = wlen(wd)
        if cur and cw + sp + wl > maxw:
            lines.append(cur); cur, cw = [], 0
        cw += (sp if cur else 0) + wl
        cur.append(wd)
    lines.append(cur)
    lh = int(f.size * 1.3)
    for i, ln in enumerate(lines):
        xx = x
        for wd in ln:
            for s, m in wd:
                d.text((xx, y + i * lh), s, font=f, fill=MINT if m else (255, 255, 255))
                xx += f.getlength(s)
            xx += sp
    return lh * len(lines), max(sum(wlen(wd) for wd in ln) + sp * (len(ln) - 1) for ln in lines)


def grad(alpha_top, alpha_bot):
    y = np.arange(1350)
    a = np.clip(alpha_top * (1 - y / 520), 0, None) + np.clip(alpha_bot * (y - 900) / 450, 0, None)
    a = np.tile(np.clip(a, 0, 255).astype(np.uint8)[:, None], (1, 1080))
    g = Image.new("RGBA", (1080, 1350), (0, 0, 0, 255))
    g.putalpha(Image.fromarray(a))
    return g


def slide(src, box, lines, sub, out):
    im = Image.open(PHOTOS / src).convert("RGB").crop(box).resize((1080, 1350), Image.LANCZOS)
    im = Image.alpha_composite(im.convert("RGBA"), grad(150, 170))
    layer = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    y = 120
    size = 300 if len(lines) == 1 else 190
    for ln in lines:
        y = word_line(d, y, ln, size=size) + 28
    sh = layer.split()[3].filter(ImageFilter.GaussianBlur(16)).point(lambda p: p * 0.45)
    shadow = Image.new("RGBA", im.size, (0, 0, 0, 0)); shadow.putalpha(sh)
    im = Image.alpha_composite(Image.alpha_composite(im, shadow), layer)
    # subline on a dark rounded band
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(POPB, 40)
    probe = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    h, w = rich(probe, 0, 0, sub, f, 840)
    bx, by = 96, 1180 - h - 30
    band = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(band).rounded_rectangle((bx, by, bx + w + 48, by + h + 24), 16, fill=(0, 0, 0, 155))
    im = Image.alpha_composite(im, band)
    d = ImageDraw.Draw(im)
    rich(d, bx + 24, by + 10, sub, f, 840)
    # footer
    fp = ImageFont.truetype(POPM, 30)
    t, trk = "WEALTH BRIDGE NETWORK", 10.2
    x = (1080 - (sum(fp.getlength(c) for c in t) + trk * (len(t) - 1))) / 2
    for c in t:
        d.text((x, 1268), c, font=fp, fill=(255, 255, 255)); x += fp.getlength(c) + trk
    im.convert("RGB").save(out, quality=93)


if __name__ == "__main__":
    for i, (src, box, lines, sub) in enumerate(SLIDES, 2):
        slide(src, box, lines, sub, HERE / f"slide-{i:02d}.jpg")
        print("slide", i, lines)
