"""Ricostruisce in alta risoluzione il logo Bahai Arugaan Ni Maria con il payoff
"A BUMI SEHAT BIRTHING MANGER" (l'originale assets/img/bam-logo.jpeg è solo 640 px e sfocato).

- cuore, "BAHAI ARUGAAN" e "NI MARIA": presi da assets/img/BAM-logo.png (2048 px),
  identici al jpeg ma a risoluzione ~2,3x
- payoff: riscritto con Alegreya Sans (stesso carattere del logo), nella posizione del jpeg
- colori riportati esattamente alla palette BAM, sfondo trasparente

Uso (dalla root del progetto):
    pip install pillow numpy
    python tools/regolo-svg/bam_logo_hd.py
Output: assets/img/bam-logo-hd.png e assets/img/bam-logo-hd.webp
"""
import os, urllib.request
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.abspath(os.path.join(HERE, '..', '..'))
IMG = os.path.join(SITE, 'assets', 'img')

TEXT = (0x21, 0x1D, 0x1E)
PALETTE = [TEXT, (0x72, 0x2A, 0x82), (0x97, 0x6B, 0xA4)]
TAGLINE = 'A BUMI SEHAT BIRTHING MANGER'

FONTS = {}
for w in ('Regular', 'Medium'):
    path = os.path.join(HERE, f'AlegreyaSans-{w}.ttf')
    if not os.path.exists(path):
        print(f'Scarico Alegreya Sans {w}...')
        urllib.request.urlretrieve(f'https://github.com/google/fonts/raw/main/ofl/alegreyasans/AlegreyaSans-{w}.ttf', path)
    FONTS[w] = path

# --- geometria: coordinate del PNG grande; il jpeg ne è una scala k (titolo 1468 px -> 640 px)
X0, X1 = 290, 1758            # estensione orizzontale del titolo nel PNG
k = 640 / (X1 - X0)
TOP_JPG = 184                  # riga superiore del titolo nel jpeg = riga 706 nel PNG
def jx(x): return X0 + x / k
def jy(y): return 706 + (y - TOP_JPG) / k

SCALE = 2                      # supersampling per il payoff
src = Image.open(os.path.join(IMG, 'BAM-logo.png')).convert('RGB')
top, bottom = 270, int(jy(335))
canvas = src.crop((X0 - 20, top, X1 + 20, bottom)).resize(((X1 - X0 + 40) * SCALE, (bottom - top) * SCALE), Image.LANCZOS)
d = ImageDraw.Draw(canvas)
ox, oy = (X0 - 20), top
def cx(x): return (x - ox) * SCALE
def cy(y): return (y - oy) * SCALE

# cancella il vecchio payoff ("NURTURING MOTHER & BABY")
d.rectangle((0, cy(975), canvas.width, canvas.height), fill='white')

# payoff nel jpeg: testo x 78..558, maiuscole y 313..329, filetti y 321 (x 7..71 e 568..633)
cap_h = (329 - 313 + 1) / k * SCALE
tx0, tx1 = cx(jx(78)), cx(jx(559))
mid_y = cy(jy(321.5))

font_path = FONTS['Regular']
size = 100
f = ImageFont.truetype(font_path, size)
hb = f.getbbox('H')
size = size * cap_h / (hb[3] - hb[1])
f = ImageFont.truetype(font_path, round(size))
hb = f.getbbox('H')
glyph_w = sum(f.getlength(c) for c in TAGLINE)
first, last = f.getbbox(TAGLINE[0]), f.getbbox(TAGLINE[-1])
ink_w = glyph_w - first[0] - (f.getlength(TAGLINE[-1]) - last[2])
spacing = ((tx1 - tx0) - ink_w) / (len(TAGLINE) - 1)
x = tx0 - first[0]
y = mid_y - (hb[1] + hb[3]) / 2
for c in TAGLINE:
    # stroke sottile: spessore intermedio tra Regular e Medium, come nell'originale
    d.text((x, y), c, font=f, fill=TEXT, stroke_width=1, stroke_fill=TEXT)
    x += f.getlength(c) + spacing

lw = max(2, round(1.25 / k * SCALE / 2))
for a, b in ((7, 72), (568, 634)):
    d.rectangle((cx(jx(a)), mid_y - lw / 2, cx(jx(b)), mid_y + lw / 2), fill=TEXT)

# --- colori esatti + trasparenza: ogni pixel = colore di palette più vicino con alpha proporzionale
rgb = np.asarray(canvas).astype(np.float32)
dv = 255 - rgb                                   # distanza dal bianco
P = np.array(PALETTE, np.float32)
pv = 255 - P
cos = (dv @ pv.T) / (np.linalg.norm(dv, axis=-1, keepdims=True) * np.linalg.norm(pv, axis=-1) + 1e-6)
idx = cos.argmax(-1)
alpha = np.clip(np.linalg.norm(dv, axis=-1) / np.linalg.norm(pv[idx], axis=-1), 0, 1)
alpha[np.linalg.norm(dv, axis=-1) < 6] = 0
out = np.dstack([P[idx], alpha * 255]).astype(np.uint8)
img = Image.fromarray(out, 'RGBA')
img = img.crop(img.getchannel('A').point(lambda v: 255 if v > 8 else 0).getbbox())
img = img.resize((img.width // SCALE * 1, img.height // SCALE * 1), Image.LANCZOS)

img.save(os.path.join(IMG, 'bam-logo-hd.png'), optimize=True)
img.save(os.path.join(IMG, 'bam-logo-hd.webp'), quality=92, method=6)
print('bam-logo-hd:', img.size)
