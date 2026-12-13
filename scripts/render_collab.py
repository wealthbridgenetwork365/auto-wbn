"""Single-image co-brand post: WBN x DO A LAND V Hotel Chongqing, built on the hotel's lobby photo only.

Usage: python3 scripts/render_collab.py posts/62-wbn-x-doaland/
Photo: assets/photos/chongqing-doaland-lobby.jpg (cropped from the user's Trip.com screenshot).
Layout (1080x1350): blurred, darkened lobby photo full-bleed; the sharp photo edge-to-edge in the middle;
white top band with logo lockup (original WBN hexagon logo, from the WBN Company Proposal PDF  x  DO A LAND V wordmark) above, CHONGQING below.
"""
import base64, sys
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
PHOTO = ROOT / "assets" / "photos" / "chongqing-doaland-lobby.jpg"
FONTS = ROOT / "fonts"
W, H = 1080, 1350

BADGE = """<svg viewBox="0 0 92 92" width="150" height="150"><circle cx="46" cy="46" r="45" fill="#111" stroke="#2FE08A" stroke-width="1.5"/>
<path d="M14,58 L78,58 M20,58 Q46,22 72,58" stroke="#2FE08A" stroke-width="5" fill="none" stroke-linecap="round"/>
<path d="M33,58 L33,44 M46,58 L46,38 M59,58 L59,44" stroke="#2FE08A" stroke-width="3.5" stroke-linecap="round"/>
<text x="46" y="78" font-family="Poppins" font-weight="700" font-size="14" fill="#fff" text-anchor="middle" letter-spacing="2">WBN</text></svg>"""


def f64(name):
    return base64.b64encode((FONTS / name).read_bytes()).decode()


def page():
    b64 = base64.b64encode(PHOTO.read_bytes()).decode()
    img = f"data:image/jpeg;base64,{b64}"
    wbn = base64.b64encode((ROOT / "assets" / "logos" / "wbn-black.png").read_bytes()).decode()
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Cormorant;src:url('data:font/ttf;base64,{f64("CormorantGaramond.ttf")}')}}
@font-face{{font-family:Manrope;src:url('data:font/ttf;base64,{f64("Manrope.ttf")}')}}
*{{margin:0;box-sizing:border-box}}
body{{width:{W}px;height:{H}px;overflow:hidden;background:#0d0b09;color:#f3ece2;font-family:Manrope,sans-serif}}
.bg{{position:absolute;inset:-60px;background:url('{img}') center/cover;filter:blur(38px) brightness(.42) saturate(1.1)}}
.wrap{{position:relative;height:100%;display:flex;flex-direction:column;align-items:center}}
.top{{width:{W}px;height:440px;background:#fff;color:#111;display:flex;flex-direction:column;align-items:center;justify-content:center;padding-top:10px}}
.bot{{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;padding-bottom:90px}}
.lock{{display:flex;align-items:center;gap:44px}}
.wbn{{height:190px;width:auto}}
.x{{font-family:Cormorant;font-weight:300;font-size:92px;color:#9a7a4f;line-height:1}}
.hotel{{text-align:center;line-height:1}}
.hotel .n{{font-family:Cormorant;font-weight:500;font-size:74px;letter-spacing:.06em}}
.hotel .s{{font-size:20px;font-weight:600;letter-spacing:.5em;color:#9a7a4f;margin-top:14px;padding-left:.5em}}
.rule{{width:120px;height:2px;background:#9a7a4f;margin:52px 0 0}}
.photo{{width:{W}px;height:541px;background:url('{img}') center/cover;
  border-top:2px solid rgba(201,167,122,.6);border-bottom:2px solid rgba(201,167,122,.6)}}
.city{{font-family:Cormorant;font-style:italic;font-size:58px;letter-spacing:.04em}}
.cn{{margin-top:14px;font-size:30px;font-weight:600;letter-spacing:.6em;color:#c9a77a;padding-left:.6em}}
.brand{{position:absolute;bottom:62px;font-size:22px;font-weight:600;letter-spacing:.42em;color:#bdb3a6;padding-left:.42em}}
</style></head><body><div class="bg"></div><div class="wrap">
<div class="top"><div class="lock"><img class="wbn" src="data:image/png;base64,{wbn}"><div class="x">&times;</div>
<div class="hotel"><div class="n">DO A LAND V</div><div class="s">HOTEL · CHONGQING</div></div></div>
<div class="rule"></div></div>
<div class="photo"></div>
<div class="bot"><div class="city">New Hotel Partnership</div><div class="cn">2027</div></div>
<div class="brand">WEALTH BRIDGE NETWORK</div>
</div></body></html>"""


def main():
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": W, "height": H})
        pg.set_content(page())
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(300)
        pg.screenshot(path=str(out / "slide-01.jpg"), type="jpeg", quality=93)
        b.close()
    print(out / "slide-01.jpg")


if __name__ == "__main__":
    main()
