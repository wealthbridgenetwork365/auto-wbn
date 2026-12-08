# "What being a creator unlocks" - 3-slide doodle carousel, slide 2 split into 6 sections (2 cols x 3 rows).
# Render: python3 scripts/render_doodle.py content/creator_opps.py $PWD/posts/
# Stats: Influencer Marketing Hub (Mar 3, 2026; Benchmark Report May 4, 2026) - see drafts/content-creation-sources.md
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from doodle import *  # noqa
from doodle import _t, _p, INK
from five_ways import grid6

MINT = "#2FE08A"


def rays(x, y, s=1.0):
    """Short light rays fanning up from the top of a door. (x, y) = top-centre of the door."""
    import math
    out = ""
    for a in range(-160, -10, 25):
        r = math.radians(a)
        out += _p(f"M{x+math.cos(r)*60*s:.0f},{y+math.sin(r)*60*s:.0f} L{x+math.cos(r)*125*s:.0f},{y+math.sin(r)*125*s:.0f}", 9)
    return out


POSTS = [
dict(id="58-creator-opps", pillar="Brand deals", title="What being a creator unlocks",
 caption="Building Bridges | Creating Access",
 slides=[
 dict(hook="Being a\n*creator*\nopens\ndoors.", hs=150, swipe=True, theme="mint",
      kick="6 opportunities that come with *making content.*",
      scene=ground(40, 860, 470) + rays(660, 470 - 300 * 1.25) + door(660, 470, 1.25, open_=True)
      + figure(370, 470, 1.15, "point", "grin") + camera(150, 470, 0.85), vh=540),
 dict(head="6 *opportunities* for creators", hd=80, vh=1050, ah=1000,
      scene=grid6([
          (lambda x, y: plane(x, y - 40, 0.62), "Hosted trips", ["Free stays & travel", "for your content"]),
          (lambda x, y: moneybag(x, y, 0.62), "Paid brand deals", ["A flat fee per", "video or post"]),
          (lambda x, y: tag(x, y - 10, 0.8, "%"), "Affiliate income", ["Commission on sales", "via your code or link"]),
          (lambda x, y: trophy(x, y - 5, 0.55), "Ambassador roles", ["Longer deals with", "one brand over months"]),
          (lambda x, y: camera(x, y - 20, 0.75), "UGC for brands", ["Videos brands use", "in their own ads"]),
          (lambda x, y: board(x, y - 8, 0.4, "VIP"), "Events & launches", ["Invites to openings", "and product launches"]),
      ]),
      src="Terms depend on audience, niche and usage rights. No deal is guaranteed."),
 dict(hook="Creators:\nlet's get you\n*paid.*", hs=124,
      kick="We connect *UGC creators, vloggers and athletes* with brands in China. *Apply* through the link in bio.",
      scene=ground(60, 840, 500) + figure(230, 500, 1.05, "point", "grin") + phone(600, 500, 1.25, "APPLY"), vh=520),
]),
]
