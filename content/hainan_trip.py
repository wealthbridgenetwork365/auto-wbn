# Free 3-day Hainan medical tourism trip - 3-slide doodle carousel, middle slide split into 4 sections (2x2 grid).
# Render: python3 scripts/render_doodle.py content/hainan_trip.py $PWD/posts/
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from doodle import *  # noqa
from doodle import _p, _c, _t, INK
from five_ways import grid

MINT = "#2FE08A"


def medcross(x, y, s=1.0):
    """Medical cross in a circle. (x, y) = bottom-centre."""
    r = 70 * s
    cy = y - r
    a, b = 18 * s, 46 * s
    d = (f"M{x-a},{cy-b} L{x+a},{cy-b} L{x+a},{cy-a} L{x+b},{cy-a} L{x+b},{cy+a} L{x+a},{cy+a} "
         f"L{x+a},{cy+b} L{x-a},{cy+b} L{x-a},{cy+a} L{x-b},{cy+a} L{x-b},{cy-a} L{x-a},{cy-a} Z")
    return _c(x, cy, r, 8) + _p(d, 7, fill=MINT)


def bed(x, y, s=1.0):
    """Simple bed with pillow. (x, y) = bottom-centre."""
    w, h = 220 * s, 60 * s
    l = x - w / 2
    return (_p(f"M{l},{y} L{l},{y-h*2.2} M{l+w},{y} L{l+w},{y-h*1.4}", 9)
            + _p(f"M{l},{y-h*0.6} L{l+w},{y-h*0.6} L{l+w},{y-h*1.4} L{l},{y-h*1.4} Z", 8, fill="#fff")
            + _p(f"M{l+14*s},{y-h*1.4} Q{l+14*s},{y-h*2.1} {l+70*s},{y-h*2.0} Q{l+80*s},{y-h*1.4} {l+14*s},{y-h*1.4} Z", 7, fill=MINT))


def palm(x, y, s=1.0):
    """Palm tree. (x, y) = bottom of trunk."""
    tx, ty = x + 30 * s, y - 260 * s
    trunk = _p(f"M{x},{y} Q{x+10*s},{y-140*s} {tx},{ty}", 12)
    leaves = "".join(_p(f"M{tx},{ty} Q{tx+dx*0.5},{ty+dy-50*s} {tx+dx},{ty+dy}", 9)
                     for dx, dy in [(-120 * s, 40 * s), (-90 * s, -40 * s), (110 * s, 30 * s), (90 * s, -45 * s), (10 * s, -80 * s)])
    return trunk + leaves


def sun(x, y, s=1.0):
    rays = "".join(_p(f"M{x+dx*55*s},{y+dy*55*s} L{x+dx*80*s},{y+dy*80*s}", 7)
                   for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1), (.7, .7), (-.7, .7), (.7, -.7), (-.7, -.7)])
    return _c(x, y, 38 * s, 7, fill=MINT) + rays


POSTS = [
dict(id="57-hainan-trip", pillar="Traveling to China", title="Free 3-day Hainan medical tourism trip",
 caption="Building Bridges | Creating Access 🌴",
 slides=[
 dict(hook="A *free*\n3\u2011day trip\nto Hainan.", hs=128, swipe=True,
      kick="Explore one of the *biggest hubs for medical tourism*. 3 nights on us.",
      scene=ground(40, 860, 330) + sun(810, 70) + palm(130, 330, 1.0) + figure(420, 330, 0.75, "up", "grin")
      + plane(690, 215, 0.72), vh=350),
 dict(head="What's *included*", hd=88, vh=900, ah=960,
      scene=grid([
          (lambda x, y: bed(x, y, 1.0), "3 nights free", ["Hotel near", "the beach"]),
          (lambda x, y: noodles(x, y, 0.8), "Food included", ["Meals during", "your trip"]),
          (lambda x, y: plane(x, y - 50, 0.8), "Airport pick-up", ["We meet you", "when you land"]),
          (lambda x, y: medcross(x, y, 1.0), "Free check-up", ["A health check-up", "at the hospital"]),
      ]),
      src="Full details and how to apply go live on our website Dec 20."),
 dict(hook="The hospital\nis *looking*\nfor you.", hs=120,
      kick="Seeking *travel influencers* and *health & wellness influencers*.",
      scene=ground(40, 860, 500) + tower(160, 500, 0.62) + medcross(160, 175, 0.55)
      + figure(430, 500, 0.85, "up", "grin") + camera(430, 175, 0.6)
      + figure(700, 500, 0.85, "up", "grin") + dumbbell(700, 175, 0.6), vh=520),
 dict(hook="Live\n*Dec 20.*", hs=170,
      kick="We post this trip on our website December 20. *Apply as a creator* and *create your account* now to be first in line. Link in bio.",
      scene=ground(60, 840, 500) + figure(230, 500, 1.05, "point", "grin") + phone(600, 500, 1.25) + _t(600, 372, "APPLY", 32, 800), vh=520),
]),
]
