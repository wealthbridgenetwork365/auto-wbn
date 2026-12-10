from pathlib import Path
import sys, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FONT = '/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
POP = '/usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf'
D = str(Path(__file__).resolve().parent) + '/'
LINES = [("BRAND DEALS", 170, 9), ("IN CHINA", 262, 12)]
TOP, GAP = 150, 30

im = cv2.imread(D + 'shanghai-clean.png')
orig = cv2.imread(str(Path(__file__).resolve().parents[2] / 'assets/photos/shanghai-pudong-rain.jpg'))
v = cv2.cvtColor(orig, cv2.COLOR_BGR2HSV)[..., 2].astype(int)

# solid tower mask: per row, fill between leftmost/rightmost dark px inside each tower's column box
tm = np.zeros(v.shape, np.uint8)
for x0, x1, y0, thr, fillrow in [(340, 395, 200, 120, True), (552, 596, 330, 120, True),
                                 (444, 492, 430, 115, False), (495, 522, 465, 115, True)]:
    for y in range(y0, 600):
        xs = np.where(v[y, x0:x1] < thr)[0]
        if len(xs) == 0:
            continue
        if fillrow:
            tm[y, x0 + xs.min():x0 + xs.max() + 1] = 1
        else:
            tm[y, x0 + xs] = 1
tm = cv2.morphologyEx(tm, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))

Y0 = 100
big = cv2.resize(im[Y0:Y0 + 920], (1080, 1350), interpolation=cv2.INTER_LANCZOS4)
tmb = cv2.resize(tm[Y0:Y0 + 920].astype(np.float32), (1080, 1350), interpolation=cv2.INTER_LINEAR)
tmb = np.clip(cv2.GaussianBlur(tmb, (3, 3), 0), 0, 1)
base = Image.fromarray(cv2.cvtColor(big, cv2.COLOR_BGR2RGB)).convert('RGBA')

layer = Image.new('RGBA', (1080, 1350), (0, 0, 0, 0))
d = ImageDraw.Draw(layer)
y = TOP
for txt, size, tr in LINES:
    f = ImageFont.truetype(FONT, size)
    ws = [f.getlength(c) for c in txt]
    top, bot = f.getbbox("B")[1], f.getbbox("B")[3]
    x = (1080 - (sum(ws) + tr * (len(txt) - 1))) / 2
    print(txt, int(x), int(sum(ws) + tr * (len(txt) - 1)))
    for c, w in zip(txt, ws):
        d.text((x, y - top), c, font=f, fill=(255, 255, 255, 235))
        x += w + tr
    y += bot - top + GAP
print("text bottom", y)
a = np.array(layer)
a[..., 3] = (a[..., 3] * (1 - tmb)).astype(np.uint8)
layer = Image.fromarray(a)
sh = layer.split()[3].filter(ImageFilter.GaussianBlur(14)).point(lambda p: p * 0.35)
shadow = Image.new('RGBA', layer.size, (0, 20, 30, 0))
shadow.putalpha(sh)
out = Image.alpha_composite(Image.alpha_composite(base, shadow), layer)

# bottom fade + brand footer, as on other WBN slides
g = np.clip((np.arange(1350) - 1080) / 270, 0, 1) * 150
dark = Image.new('RGBA', (1080, 1350), (0, 0, 0, 255))
dark.putalpha(Image.fromarray(np.tile(g.astype(np.uint8)[:, None], (1, 1080))))
out = Image.alpha_composite(out, dark)
d = ImageDraw.Draw(out)
fp = ImageFont.truetype(POP, 30)
t, trk = "WEALTH BRIDGE NETWORK", 10.2
x = (1080 - (sum(fp.getlength(c) for c in t) + trk * (len(t) - 1))) / 2
for c in t:
    d.text((x, 1268), c, font=fp, fill=(255, 255, 255, 255))
    x += fp.getlength(c) + trk
out.convert('RGB').save(D + 'brand-deals-in-china.jpg', quality=93)
