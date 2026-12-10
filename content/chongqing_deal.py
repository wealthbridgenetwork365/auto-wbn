# Chongqing UGC brand deal - 4-slide carousel: photo hook, 2x2 deal grid, 10 creators wanted, apply CTA.
# Render: python3 scripts/render_doodle.py content/chongqing_deal.py $PWD/posts/
# Photo: supplied by the user (assets/photos/chongqing-night.jpg).
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from doodle import *  # noqa
from doodle import _p, _c, _t, INK
from five_ways import grid

MINT = "#2FE08A"
FOOD = Path(__file__).resolve().parent.parent / "assets" / "photos" / "chongqing-food.jpg"
PHOTO = str(Path(__file__).resolve().parent.parent / "assets" / "photos" / "chongqing-night.jpg")


def bed(x, y, s=1.0):
    """Simple bed with pillow. (x, y) = bottom-centre."""
    w, h = 220 * s, 60 * s
    l = x - w / 2
    return (_p(f"M{l},{y} L{l},{y-h*2.2} M{l+w},{y} L{l+w},{y-h*1.4}", 9)
            + _p(f"M{l},{y-h*0.6} L{l+w},{y-h*0.6} L{l+w},{y-h*1.4} L{l},{y-h*1.4} Z", 8, fill="#fff")
            + _p(f"M{l+14*s},{y-h*1.4} Q{l+14*s},{y-h*2.1} {l+70*s},{y-h*2.0} Q{l+80*s},{y-h*1.4} {l+14*s},{y-h*1.4} Z", 7, fill=MINT))


def photo_box(x, y, w, h, path, r=22):
    """Photo in a rounded frame with an ink outline. (x, y) = bottom-centre. Unwobbled: pass via slide 'raw'."""
    import base64
    b64 = base64.b64encode(Path(path).read_bytes()).decode()
    l, t = x - w / 2, y - h
    return (f'<defs><clipPath id="pb{int(x)}{int(y)}"><rect x="{l}" y="{t}" width="{w}" height="{h}" rx="{r}"/></clipPath></defs>'
            f'<image href="data:image/jpeg;base64,{b64}" x="{l}" y="{t}" width="{w}" height="{h}" '
            f'preserveAspectRatio="xMidYMid slice" clip-path="url(#pb{int(x)}{int(y)})"/>'
            f'<rect x="{l}" y="{t}" width="{w}" height="{h}" rx="{r}" fill="none" stroke="{INK}" stroke-width="8"/>')


def reel(x, y, s=1.0):
    """Phone showing a play button with '4 x 1 MIN' under it. (x, y) = bottom-centre."""
    w, h = 130 * s, 230 * s
    b = _p(f"M{x-w/2},{y} L{x-w/2},{y-h} L{x+w/2},{y-h} L{x+w/2},{y} Z", 10, fill="#fff")
    cy = y - h * 0.55
    b += _c(x, cy, 40 * s, 8, fill=MINT)
    b += _p(f"M{x-12*s},{cy-20*s} L{x+22*s},{cy} L{x-12*s},{cy+20*s} Z", 6, fill=INK)
    return b


POSTS = [
dict(id="59-chongqing-ugc", pillar="Brand deals", title="Chongqing UGC brand deal: 10 creators",
 caption="Building Bridges | Creating Access",
 slides=[
 dict(hook="2 *free*\nnights in\nChongqing.", hs=136, swipe=True, photo=PHOTO,
      kick="A *UGC brand deal* for *10 creators.*", vh=10),
 dict(head="The *deal*", hd=88, vh=900, ah=960,
      scene=grid([
          (lambda x, y: bed(x, y, 1.0), "2 nights free", ["Your stay in", "Chongqing, covered"]),
          (lambda x, y: "", "Meals included", ["Breakfast and", "dinner every day"]),
          (lambda x, y: skyline(x, y, 0.42) + pin(x + 95, y - 150, 0.45, fill=MINT), "Free city tour", ["See Chongqing", "with a guide"]),
          (lambda x, y: reel(x, y, 1.0), "Your part", ["Create 4 videos,", "1 minute each"]),
      ]),
      raw=photo_box(675, 200, 330, 205, FOOD)),
 dict(hook="We need\n*10*\n*creators.*", hs=150,
      kick="*UGC creators* who can film, edit and tell a city's story.",
      scene=ground(40, 860, 330) + crowd(450, 330, 1.3, n=5, mood="flat") + camera(450, 150, 0.55), vh=350),
 dict(hook="Spots are\n*limited.*", hs=150,
      kick="Only *10 spots.* *Apply as a creator* through the link in bio.",
      scene=ground(60, 840, 500) + figure(230, 500, 1.05, "point", "grin") + phone(600, 500, 1.25, "APPLY"), vh=520),
]),
]
