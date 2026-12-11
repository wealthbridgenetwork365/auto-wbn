"""'N things China has to offer' carousel: money-photo cover, N numbered photo slides (big Anton word, subline band,
WBN footer). The last item is the Shanghai 'Brand deals in China' image made by compose.py (run that first).
Usage: python3 drafts/brand-deals-in-china/compose.py && python3 drafts/brand-deals-in-china/places.py
  -> writes slide-01.jpg (cover) ... slide-NN.jpg next to this file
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
    ("china-hotpot.jpg", (0, 300, 736, 1220), ["FOOD"], "*Hotpot* nights under red lanterns."),
    ("china-tea.jpg", (0, 80, 736, 1000), ["TEA"], "Tea ceremonies, a tradition *thousands of years old.*"),
    ("china-spa.jpg", (0, 30, 736, 950), ["SPAS"], "Luxury *spa days* to recharge."),
]
BRAND_SUB = "We connect *creators* with brands in China."
INCLUDE_BRAND = False  # Shanghai "Brand deals in China" slide as the last item (removed at user request)


def word_line(d, y, txt, maxw=930, size=300, track=14, colors=None):
    f = ImageFont.truetype(ANTON, size)
    ws = [f.getlength(c) for c in txt]
    w = sum(ws) + track * (len(txt) - 1)
    if w > maxw:  # shrink to fit
        k = maxw / w
        return word_line(d, y, txt, maxw, int(size * k), track * k, colors)
    top, bot = f.getbbox("B")[1], f.getbbox("B")[3]
    x = (1080 - w) / 2
    for i, (c, cw) in enumerate(zip(txt, ws)):
        col = colors[i] if colors and colors[i] else (255, 255, 255, 240)
        d.text((x, y - top), c, font=f, fill=col)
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


def badge(im, num, total=None):
    """Ticked mint box + 'n/total' label, top centre (same check-off look as the Chongqing post)."""
    total = total or len(SLIDES)
    f = ImageFont.truetype(ANTON, 54)
    t = f"{num}/{total}"
    box, gap = 64, 18
    w = box + gap + f.getlength(t)
    x0, y0 = 540 - w / 2, 34
    d = ImageDraw.Draw(im)
    # soft shadow behind the group for contrast on bright photos
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((x0 - 18, y0 - 10, x0 + w + 18, y0 + box + 10), 20, fill=(0, 0, 0, 110))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((x0, y0, x0 + box, y0 + box), 13, fill=MINT + (255,), outline=(17, 17, 17), width=6)
    d.line([(x0 + 15, y0 + 34), (x0 + 28, y0 + 47), (x0 + 50, y0 + 18)], fill=(17, 17, 17), width=8, joint="curve")
    top, bot = f.getbbox("0")[1], f.getbbox("0")[3]
    d.text((x0 + box + gap, y0 + box / 2 - (bot - top) / 2 - top), t, font=f, fill=(255, 255, 255))
    return im


def heading(im, lines, y=150):
    layer = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    size = 300 if len(lines) == 1 else 190
    for ln in lines:
        txt, fill = (ln if isinstance(ln, tuple) else (ln, None))
        y = word_line(d, y, txt, size=size if fill is None else fill) + 28
    sh = layer.split()[3].filter(ImageFilter.GaussianBlur(16)).point(lambda p: p * 0.45)
    shadow = Image.new("RGBA", im.size, (0, 0, 0, 0)); shadow.putalpha(sh)
    return Image.alpha_composite(Image.alpha_composite(im, shadow), layer)


def slide(src, box, lines, sub, out, num=None, im=None, total=None):
    if im is None:
        im = Image.open(PHOTOS / src).convert("RGB").crop(box).resize((1080, 1350), Image.LANCZOS)
        im = Image.alpha_composite(im.convert("RGBA"), grad(150, 170))
        im = heading(im, lines)
    if num:
        im = badge(im, num, total)
    finish(im, sub, out)


def finish(im, sub, out):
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


def cover(out, n=None, part=None, parts=None):
    im = Image.open(PHOTOS / "china-yuan.jpg").convert("RGB").crop((0, 0, 736, 920)).resize((1080, 1350), Image.LANCZOS)
    im = Image.alpha_composite(im.convert("RGBA"), grad(190, 170))
    layer = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    m = MINT + (255,)
    n = str(n or len(SLIDES) + (1 if INCLUDE_BRAND else 0))
    t = f"{n} THINGS"
    y = word_line(d, 90, t, size=300, colors=[m] * len(n) + [None] * (len(t) - len(n))) + 30
    y = word_line(d, y, "CHINA HAS TO OFFER", size=200)
    sh = layer.split()[3].filter(ImageFilter.GaussianBlur(16)).point(lambda p: p * 0.5)
    shadow = Image.new("RGBA", im.size, (0, 0, 0, 0)); shadow.putalpha(sh)
    im = Image.alpha_composite(Image.alpha_composite(im, shadow), layer)
    if part:  # mint "PART 1 OF 2" pill under the title
        f = ImageFont.truetype(ANTON, 58)
        lab = f"PART {part} OF {parts}"
        tr = 6
        w = sum(f.getlength(c) for c in lab) + tr * (len(lab) - 1)
        x0, y0 = 540 - w / 2, y + 40
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((x0 - 30, y0, x0 + w + 30, y0 + 84), 42, fill=MINT + (255,))
        top, bot = f.getbbox("P")[1], f.getbbox("P")[3]
        x = x0
        for c in lab:
            d.text((x, y0 + 42 - (bot - top) / 2 - top), c, font=f, fill=(17, 17, 17)); x += f.getlength(c) + tr
    finish(im, f"*Swipe* to see all {n}.", out)


CLOSE_ROWS = []  # middle rows removed at user request
CLOSE_CTA = "Want access to *opportunities?* Join our network as a *Silver* or *Gold* member. New opportunities *every month.* Link in bio."


def closing(out):
    """Closing slide: white background, black Anton headline with mint highlight, membership line, link-in-bio pill."""
    INK = (17, 17, 17)
    im = Image.new("RGBA", (1080, 1350), (255, 255, 255, 255))
    d = ImageDraw.Draw(im)
    HEAD = [("WANT", False), ("ACCESS TO", False), ("OPPORTUNITIES?", True)]
    # size the Anton headline so the longest line (plus highlight padding) fits inside the 96px margins
    ref = ImageFont.truetype(ANTON, 100)
    longest = max(ref.getlength(ln) + 6 * (len(ln) - 1) for ln, _ in HEAD)
    f = ImageFont.truetype(ANTON, int(100 * (1080 - 2 * 96 - 32) / longest))
    top, bot = f.getbbox("B")[1], f.getbbox("B")[3]
    capH = bot - top
    y = 235
    for ln, hi in HEAD:
        w = f.getlength(ln) + 6 * (len(ln) - 1)
        x = 96
        if hi:  # mint highlighter bar behind the word
            d.rectangle((x - 16, y - 20, x + w + 16, y + capH + 20), fill=MINT + (255,))
        for c in ln:
            d.text((x, y - top), c, font=f, fill=INK); x += f.getlength(c) + 6
        y += capH + 54
    y += 30
    fb = ImageFont.truetype(POPB, 50)
    for ln in ["Join our network as a", "Silver or Gold member."]:
        x = 96
        for word in ln.split(" "):
            col = (19, 154, 82) if word.strip(".") in ("Silver", "Gold") else INK
            d.text((x, y), word, font=fb, fill=col); x += fb.getlength(word + " ")
        y += 68
    y += 26
    fm = ImageFont.truetype(POPM, 44)
    x = 96
    for word in "New opportunities every month.".split(" "):
        col = (19, 154, 82) if word in ("every", "month.") else (68, 68, 68)
        d.text((x, y), word, font=fm, fill=col); x += fm.getlength(word + " ")
    y += 120
    # link-in-bio pill
    fp = ImageFont.truetype(POPB, 42)
    t = "LINK IN BIO"
    tw = sum(fp.getlength(c) + 4 for c in t) - 4
    d.rounded_rectangle((96, y, 96 + tw + 80, y + 92), 46, fill=INK)
    x = 136
    for c in t:
        d.text((x, y + 20), c, font=fp, fill=(255, 255, 255)); x += fp.getlength(c) + 4
    # footer
    fo = ImageFont.truetype(POPM, 30)
    t, trk = "WEALTH BRIDGE NETWORK", 10.2
    x = (1080 - (sum(fo.getlength(c) for c in t) + trk * (len(t) - 1))) / 2
    for c in t:
        d.text((x, 1268), c, font=fo, fill=INK); x += fo.getlength(c) + trk
    im.convert("RGB").save(out, quality=93)


PARTS = 2  # carousel split in two (posting tool takes at most 10 images per carousel)


if __name__ == "__main__":
    per = len(SLIDES) // PARTS
    for k in range(PARTS):
        items = SLIDES[k * per:(k + 1) * per]
        out = HERE / f"part{k + 1}"
        out.mkdir(exist_ok=True)
        cover(out / "slide-01.jpg", n=len(items), part=k + 1, parts=PARTS)
        for i, (src, box, lines, sub) in enumerate(items, 1):
            slide(src, box, lines, sub, out / f"slide-{i + 1:02d}.jpg", num=i, total=len(items))
        closing(out / f"slide-{len(items) + 2:02d}.jpg")
        print(f"part {k + 1}:", [l for _, _, l, _ in items], "->", len(items) + 2, "slides")
