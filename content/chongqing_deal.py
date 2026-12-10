# Chongqing UGC brand deal - 8-slide carousel: photo hook, deal checklist (empty boxes), then 1/4-4/4 check-off slides
# (stay, meals photo, tour photo, videos), 10 creators wanted, apply CTA.
# Render: python3 scripts/render_doodle.py content/chongqing_deal.py $PWD/posts/
# Photos: supplied by the user (assets/photos/chongqing-night.jpg, chongqing-chef.jpg, chongqing-monorail.jpg, creator-desk.jpg, chongqing-hotel.jpg).
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from doodle import *  # noqa
from doodle import _p, _c, _t, INK
from five_ways import grid
G = "#139A52"

MINT = "#2FE08A"
HOTEL = str(Path(__file__).resolve().parent.parent / "assets" / "photos" / "chongqing-hotel.jpg")
DESK = str(Path(__file__).resolve().parent.parent / "assets" / "photos" / "creator-desk.jpg")
TRAIN = str(Path(__file__).resolve().parent.parent / "assets" / "photos" / "chongqing-monorail.jpg")
CHEF = str(Path(__file__).resolve().parent.parent / "assets" / "photos" / "chongqing-chef.jpg")
PHOTO = str(Path(__file__).resolve().parent.parent / "assets" / "photos" / "chongqing-night.jpg")


def bed(x, y, s=1.0):
    """Simple bed with pillow. (x, y) = bottom-centre."""
    w, h = 220 * s, 60 * s
    l = x - w / 2
    return (_p(f"M{l},{y} L{l},{y-h*2.2} M{l+w},{y} L{l+w},{y-h*1.4}", 9)
            + _p(f"M{l},{y-h*0.6} L{l+w},{y-h*0.6} L{l+w},{y-h*1.4} L{l},{y-h*1.4} Z", 8, fill="#fff")
            + _p(f"M{l+14*s},{y-h*1.4} Q{l+14*s},{y-h*2.1} {l+70*s},{y-h*2.0} Q{l+80*s},{y-h*1.4} {l+14*s},{y-h*1.4} Z", 7, fill=MINT))


def reel(x, y, s=1.0):
    """Phone showing a play button with '4 x 1 MIN' under it. (x, y) = bottom-centre."""
    w, h = 130 * s, 230 * s
    b = _p(f"M{x-w/2},{y} L{x-w/2},{y-h} L{x+w/2},{y-h} L{x+w/2},{y} Z", 10, fill="#fff")
    cy = y - h * 0.55
    b += _c(x, cy, 40 * s, 8, fill=MINT)
    b += _p(f"M{x-12*s},{cy-20*s} L{x+22*s},{cy} L{x-12*s},{cy+20*s} Z", 6, fill=INK)
    return b


def checklist(rows):
    """rows: 4 x (icon_fn(cx, base_y), title, subline). Empty tick boxes on the left, icon on the right. vh=880."""
    b = ""
    for k, (icon, title, sub) in enumerate(rows):
        y0 = k * 220
        if k:
            b += _p(f"M20,{y0} L880,{y0}", 6, color="#CCCCCC")
        b += _p(f"M30,{y0+55} L140,{y0+55} L140,{y0+165} L30,{y0+165} Z", 10, fill="#fff")
        b += _t(190, y0 + 102, title, 56, 800, G, anchor="start")
        b += _t(190, y0 + 158, sub, 38, 600, anchor="start")
        b += icon(790, y0 + 185)
    return b


POSTS = [
dict(id="59-chongqing-ugc", pillar="Brand deals", title="Chongqing UGC brand deal: 10 creators",
 caption="Building Bridges | Creating Access",
 slides=[
 dict(hook="2 *free*\nnights in\nChongqing.", hs=136, swipe=True, photo=PHOTO,
      kick="A *UGC brand deal for 10 creators.*", cls="redkick", vh=10),
 dict(head="The *deal*", hd=88, vh=880, ah=800,
      after="Let's *check off the list* together.\nSlide right →",
      scene=checklist([
          (lambda x, y: bed(x, y - 20, 0.62), "2 nights free", "Your stay, covered"),
          (lambda x, y: noodles(x, y - 10, 0.55), "Meals included", "Breakfast & dinner"),
          (lambda x, y: skyline(x, y - 10, 0.36) + pin(x + 80, y - 120, 0.36, fill=MINT), "Free city tour", "See Chongqing"),
          (lambda x, y: reel(x, y - 5, 0.68), "Your part", "4 videos, 1 min each"),
      ])),
 dict(step="1/4", hook="2 nights,\n*covered.*", hs=136, photo=HOTEL, pos="center 40%",
      kick="Your stay in *Chongqing* is on us.", vh=10),
 dict(step="2/4", hook="Breakfast\n& dinner,\n*on us.*", hs=136, photo=CHEF, pos="center 62%",
      kick="Eat your way through *Chongqing*, the home of *hotpot.*", vh=10),
 dict(step="3/4", hook="A *free*\ncity tour.", hs=136, photo=TRAIN, pos="center",
      kick="See the city where *trains run through buildings.*", vh=10),
 dict(step="4/4", hook="Your part:\n*4 videos.*", hs=136, photo=DESK, pos="center",
      kick="*1 minute each*, filmed during your stay.", vh=10),
 dict(hook="We need\n*10*\n*creators.*", hs=150,
      kick="*UGC creators* who can film, edit and tell a city's story.",
      scene=ground(40, 860, 330) + crowd(450, 330, 1.3, n=5, mood="flat") + camera(450, 150, 0.55), vh=350),
 dict(hook="Spots are\n*limited.*", hs=150,
      kick="Only *10 spots.* *Apply as a creator* and join *Silver* or *Gold* membership. Link in bio.",
      scene=ground(60, 840, 500) + figure(230, 500, 1.05, "point", "grin") + phone(600, 500, 1.25, "APPLY"), vh=520),
]),
]
