# "What being a creator unlocks" - 4-slide doodle carousel, slide 3 split into 4 sections (2x2 grid).
# Render: python3 scripts/render_doodle.py content/creator_opps.py $PWD/posts/
# Stats: Influencer Marketing Hub (Mar 3, 2026; Benchmark Report May 4, 2026) - see drafts/content-creation-sources.md
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from doodle import *  # noqa
from doodle import _t, INK
from five_ways import grid

MINT = "#2FE08A"


def stat(cx, y, big, line1, line2):
    return (_t(cx, y, big, 100, 900, ACC_G) + _t(cx, y + 64, line1, 38, 700) + _t(cx, y + 110, line2, 34, 500))


ACC_G = "#139A52"

POSTS = [
dict(id="58-creator-opps", pillar="Brand deals", title="What being a creator unlocks",
 caption="Building Bridges | Creating Access",
 slides=[
 dict(hook="Being a\n*creator*\nopens doors.", hs=136, swipe=True,
      kick="4 opportunities that come with *making content.*",
      scene=ground(40, 860, 330) + figure(300, 330, 0.85, "point", "grin") + camera(110, 330, 0.6)
      + door(640, 330, 0.62, open_=True), vh=350),
 dict(head="Brands are spending *more* on creators", hd=80, vh=760, ah=820,
      scene=stat(210, 170, "$32.55B", "Influencer marketing", "global market, 2025")
      + stat(690, 170, "87.5%", "of brands", "plan to raise budgets")
      + ground(60, 840, 700) + figure(170, 700, 0.8, "up", "grin") + phone(400, 700, 0.75, "POST")
      + arrow(480, 560, 620, 560, -50) + moneybag(740, 700, 1.0),
      src="Sources: Influencer Marketing Hub, Mar 3, 2026 and Benchmark Report, May 4, 2026"),
 dict(head="4 *opportunities* for creators", hd=88, vh=900, ah=960,
      scene=grid([
          (lambda x, y: plane(x, y - 50, 0.8), "Hosted trips", ["Free stays & travel", "for your content"]),
          (lambda x, y: moneybag(x, y, 0.85), "Paid brand deals", ["A flat fee per", "video or post"]),
          (lambda x, y: tag(x, y - 20, 1.1, "%"), "Affiliate income", ["Commission on sales", "via your code or link"]),
          (lambda x, y: trophy(x, y, 0.8), "Ambassador roles", ["Longer deals with", "one brand over months"]),
      ]),
      src="Terms depend on audience, niche and usage rights. No deal is guaranteed."),
 dict(hook="Creators:\nlet's get you\n*paid.*", hs=124,
      kick="We connect *UGC creators, vloggers and athletes* with brands in China. *DM us your media kit* or tap the link in bio.",
      scene=ground(60, 840, 500) + figure(230, 500, 1.05, "point", "grin") + phone(600, 500, 1.25, "DM US"), vh=520),
]),
]
