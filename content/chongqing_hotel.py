# Chongqing hotel - 7-slide carousel on DO A LAND V Hotel (Chongqing): lobby photo hook, rating, breakfast & drinks,
# amenities, arrival, then creator CTA. WBN logo badge on every slide (logo=True).
# Render: python3 scripts/render_doodle.py content/chongqing_hotel.py $PWD/posts/
# Photo: lobby, cropped from the user's Trip.com screenshot (assets/photos/chongqing-doaland-lobby.jpg).
# Facts from the hotel's Trip.com page (Dec 2026): 9.3 "Very Good", 2,994 reviews; amenities list; review summary
# "complimentary breakfast and 24-hour free-flowing drinks".
import base64
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from doodle import *  # noqa
from doodle import _p, _c, _t, _g, INK
from five_ways import grid6, grid

G = "#139A52"
MINT = "#2FE08A"
LOBBY = Path(__file__).resolve().parent.parent / "assets" / "photos" / "chongqing-doaland-lobby.jpg"
SRC = "Source: DO A LAND V Hotel listing on Trip.com, Dec 2026. Amenities and inclusions can vary by room and rate"


def framed(path, y=0, w=900, h=451):
    """Photo in a rounded, ink-outlined frame inside the 900-wide scene box."""
    b64 = base64.b64encode(Path(path).read_bytes()).decode()
    return (f'<defs><clipPath id="fr"><rect x="0" y="{y}" width="{w}" height="{h}" rx="28"/></clipPath></defs>'
            f'<image href="data:image/jpeg;base64,{b64}" x="0" y="{y}" width="{w}" height="{h}" '
            f'preserveAspectRatio="xMidYMid slice" clip-path="url(#fr)"/>'
            f'<rect x="0" y="{y}" width="{w}" height="{h}" rx="28" fill="none" stroke="{INK}" stroke-width="10"/>')


def star(cx, cy, r=46, fill=MINT):
    import math
    pts = []
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5
        rr = r if k % 2 == 0 else r * 0.45
        pts.append(f"{cx + rr*math.cos(a):.1f},{cy + rr*math.sin(a):.1f}")
    return _p("M" + " L".join(pts) + " Z", 8, fill=fill)


def teacup(x, y, s=1.0):
    b = _p("M-80,-110 L80,-110 Q76,-10 0,-10 Q-76,-10 -80,-110 Z", 10, fill="#fff")
    b += _p("M78,-90 Q130,-90 120,-55 Q110,-30 70,-40", 9)
    b += _p("M-110,0 L110,0", 10)
    b += _p("M-30,-130 q-14,-22 0,-44 q14,-22 0,-44 M20,-136 q-14,-22 0,-44 q14,-22 0,-44", 7)
    return _g(x, y, s, b)


def books(x, y, s=1.0):
    b = ""
    for i, (w, h, f) in enumerate([(46, 180, "#fff"), (40, 150, MINT), (50, 196, "#fff")]):
        l = -80 + i * 54
        b += _p(f"M{l},0 L{l},-{h} L{l+w},-{h} L{l+w},0 Z", 9, fill=f)
    b += _p("M84,0 L120,-170 L160,-160 L124,4 Z", 9, fill="#fff")
    b += _p("M-110,0 L180,0", 10)
    return _g(x, y, s, b)


def steam_room(x, y, s=1.0):
    b = _p("M-120,0 L-120,-60 L120,-60 L120,0", 10, fill="#fff")
    b += _p("M-140,-60 L140,-60", 10)
    b += _p("M-70,-90 q-16,-24 0,-48 q16,-24 0,-48 M0,-90 q-16,-24 0,-48 q16,-24 0,-48 M70,-90 q-16,-24 0,-48 q16,-24 0,-48", 8)
    return _g(x, y, s, b)


def lotus(x, y, s=1.0):
    b = _p("M0,-20 Q-50,-90 0,-170 Q50,-90 0,-20 Z", 9, fill=MINT)
    b += _p("M-10,-24 Q-100,-60 -110,-130 Q-40,-120 -6,-40", 9, fill="#fff")
    b += _p("M10,-24 Q100,-60 110,-130 Q40,-120 6,-40", 9, fill="#fff")
    b += _p("M-130,-10 Q0,30 130,-10", 9)
    return _g(x, y, s, b)


def glass(x, y, s=1.0):
    b = _p("M-50,-170 L50,-170 L40,-10 L-40,-10 Z", 10, fill="#fff")
    b += _p("M-46,-110 L46,-110 L40,-10 L-40,-10 Z", 0, fill=MINT) + _p("M-50,-170 L50,-170 L40,-10 L-40,-10 Z", 10)
    b += _p("M20,-160 L60,-230", 9)
    return _g(x, y, s, b)


def suitcase(x, y, s=1.0):
    b = _p("M-90,0 L-90,-150 L90,-150 L90,0 Z", 10, fill="#fff")
    b += _p("M-36,-150 L-36,-190 L36,-190 L36,-150", 10)
    b += _p("M-40,-150 L-40,0 M40,-150 L40,0", 7)
    return _g(x, y, s, b)


def parking(x, y, s=1.0):
    b = _p("M-80,0 L-80,-170 L80,-170 L80,0 Z", 10, fill="#fff")
    b += _t(0, -40, "P", 120, 900)
    return _g(x, y, s, b)


def hill(x, y, s=1.0):
    b = _p("M-150,0 L-60,-150 L-10,-80 L50,-180 L150,0 Z", 10, fill="#fff")
    b += _p("M50,-180 L50,-240 L100,-222 L50,-206", 8, fill=MINT)
    return _g(x, y, s, b)


rating = (star(300, 80) + star(390, 80) + star(480, 80) + star(570, 80) + star(660, 80, fill="#fff")
          + _t(450, 320, "9.3", 250, 900)
          + _t(450, 410, "Very Good", 60, 800, G)
          + _t(450, 470, "from 2,994 guest reviews", 40, 600))

POSTS = [
dict(id="61-chongqing-hotel", pillar="Traveling to China", title="Inside a 9.3-rated Chongqing hotel",
 caption="Building Bridges | Creating Access",
 slides=[
 dict(hook="Inside a\n*9.3-rated*\nChongqing\nhotel.", hs=120, logo=True,
      scene=" ", raw=framed(LOBBY), vh=451, ah=451,
      kick="The lobby at *DO A LAND V Hotel*, Chongqing."),
 dict(head="What *guests* say", hd=88, logo=True, scene=rating, vh=500, ah=600, src=SRC),
 dict(head="Breakfast & drinks, *included*", hd=80, logo=True,
      text=["Guests rave about *complimentary breakfast* and *24-hour free-flowing drinks.*"], fs=50,
      scene=ground(60, 840, 300) + noodles(280, 300, 0.95) + glass(600, 300, 1.05) + clock(760, 140, 0.55),
      vh=310, src=SRC),
 dict(head="Unwind *inside*", hd=88, logo=True, vh=1050, ah=940,
      scene=grid6([
          (lambda x, y: lotus(x, y, 0.75), "Spa", ["Treatments"]),
          (lambda x, y: steam_room(x, y, 0.8), "Sauna", ["Steam & heat"]),
          (lambda x, y: teacup(x, y, 0.8), "Tea room", ["Chinese tea"]),
          (lambda x, y: books(x, y, 0.75), "Library", ["Quiet reading"]),
          (lambda x, y: dumbbell(x, y - 20, 0.8), "Gym", ["Stay on routine"]),
          (lambda x, y: sofa(x, y, 0.65), "Exec lounge", ["Work & relax"]),
      ])),
 dict(head="Arriving is *easy*", hd=88, logo=True, vh=900, ah=900,
      scene=grid([
          (lambda x, y: plane(x, y - 40, 0.7), "Airport pick-up", ["From the plane", "to the lobby"]),
          (lambda x, y: suitcase(x, y, 0.85), "Luggage storage", ["Drop bags early", "or after checkout"]),
          (lambda x, y: parking(x, y, 0.85), "Public parking", ["If you drive"]),
          (lambda x, y: hill(x, y, 0.85), "Hiking", ["Get out into", "the hills"]),
      ])),
 dict(hook="This is\n*Chongqing.*", hs=150, logo=True,
      kick="Mountain city, *hotpot* capital, and *trains through buildings.*",
      scene=ground(40, 860, 360) + skyline(450, 360, 0.9) + pin(700, 170, 0.6, fill=MINT), vh=380),
 dict(hook="Want a stay\nlike *this?*", hs=140, logo=True,
      kick="*Apply as a creator* and join *Silver* or *Gold* membership. Link in bio.",
      scene=ground(60, 840, 500) + figure(230, 500, 1.05, "point", "grin") + phone(600, 500, 1.25, "APPLY"), vh=520),
]),
]
