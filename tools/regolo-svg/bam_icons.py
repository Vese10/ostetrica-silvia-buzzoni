"""Icone app (schermata home), favicon e immagine di condivisione link per il regolo EN / FIL
(Bahai Arugaan Ni Maria). La versione italiana non usa questi file.

Sorgente: assets/img/bam-logo-hd.png (generato da bam_logo_hd.py)
Uso (dalla root del progetto):
    python tools/regolo-svg/bam_icons.py
Output in assets/img/bam/:
    icon-180.png            apple-touch-icon (iPhone / iPad)
    icon-192.png, icon-512.png       icone del manifest (Android)
    icon-maskable-512.png   icona Android adattiva (logo dentro la zona sicura)
    favicon-32.png, favicon-48.png   scheda del browser
    og-image.jpg            1200x630, anteprima nella condivisione dei link
"""
import os
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.abspath(os.path.join(HERE, '..', '..'))
OUT = os.path.join(SITE, 'assets', 'img', 'bam')
os.makedirs(OUT, exist_ok=True)

logo = Image.open(os.path.join(SITE, 'assets', 'img', 'bam-logo-hd.png')).convert('RGBA')

# il cuore è il primo blocco di righe non trasparenti (sopra la scritta)
alpha = np.asarray(logo.getchannel('A')) > 8
rows = alpha.any(1)
end = int(np.argmax(~rows[np.argmax(rows):])) + int(np.argmax(rows))
heart = logo.crop((0, 0, logo.width, end))
heart = heart.crop(heart.getchannel('A').point(lambda v: 255 if v > 8 else 0).getbbox())


def square(mark, size, fill_ratio, bg=(255, 255, 255, 255)):
    """Marchio centrato su un quadrato: fill_ratio = quota del lato occupata dal lato lungo del marchio."""
    canvas = Image.new('RGBA', (size, size), bg)
    scale = size * fill_ratio / max(mark.size)
    m = mark.resize((round(mark.width * scale), round(mark.height * scale)), Image.LANCZOS)
    canvas.alpha_composite(m, ((size - m.width) // 2, (size - m.height) // 2))
    return canvas


def save_png(img, name):
    img.convert('RGB').save(os.path.join(OUT, name), optimize=True)
    print(name, img.size)


# icone app: il cuore da solo (la scritta non sarebbe leggibile a queste dimensioni)
save_png(square(heart, 180, 0.72), 'icon-180.png')
save_png(square(heart, 192, 0.72), 'icon-192.png')
save_png(square(heart, 512, 0.72), 'icon-512.png')
save_png(square(heart, 512, 0.56), 'icon-maskable-512.png')   # zona sicura = cerchio dell'80%

# favicon: cuore quasi a tutto quadrato, sfondo trasparente
for s in (32, 48):
    square(heart, s, 0.94, bg=(0, 0, 0, 0)).save(os.path.join(OUT, f'favicon-{s}.png'), optimize=True)
    print(f'favicon-{s}.png', (s, s))

# immagine condivisione: logo completo su sfondo bianco, 1200x630
W, H = 1200, 630
og = Image.new('RGBA', (W, H), (255, 255, 255, 255))
scale = min(W * 0.62 / logo.width, H * 0.76 / logo.height)
m = logo.resize((round(logo.width * scale), round(logo.height * scale)), Image.LANCZOS)
og.alpha_composite(m, ((W - m.width) // 2, (H - m.height) // 2))
og.convert('RGB').save(os.path.join(OUT, 'og-image.jpg'), quality=90, optimize=True, progressive=True)
print('og-image.jpg', (W, H))
