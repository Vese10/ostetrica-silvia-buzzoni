"""Genera le SVG tradotte del Regolo Ostetrico Digitale (ruota esterna + disco interno).
Geometria coerente con regolo-digitale.js: giorno dell'anno d -> angolo d*360/365 (0 = in alto, senso orario).
Testi convertiti in tracciati (Open Sans) per resa identica su ogni dispositivo.

Uso (dalla root del progetto):
    pip install fonttools pillow
    python tools/regolo-svg/genera_svg.py

Per modificare le traduzioni: dizionario LANGS in fondo al file.
'colors' (opzionale): palette DARK/PINK/STRONG/STRONG_TEXT, default colori Silvia Buzzoni.
'center_logo' (opzionale): logo in assets/img/ da mettere al centro del disco al posto dell'illustrazione.
Per aggiungere una lingua: nuova voce in LANGS + voce in include/regolo-i18n.php.
Output: assets/img/regolo-i18n/regolo-{outside,inside}-<lingua>.svg
Il font Open Sans viene scaricato automaticamente al primo avvio (non versionato).
"""
import base64, io, math, os, sys, urllib.request
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = sys.argv[1] if len(sys.argv) > 1 else os.path.abspath(os.path.join(HERE, '..', '..'))
OUT = os.path.join(SITE, 'assets', 'img', 'regolo-i18n')
os.makedirs(OUT, exist_ok=True)

DARK = '#5d5852'
PINK = '#e9cac5'
STRONG = '#ef7887'
STRONG_TEXT = DARK   # colore del numero dentro il cerchio della 40a settimana
DEG_DAY = 360 / 365

FONT_PATH = os.path.join(HERE, 'OpenSans.ttf')
FONT_URL = 'https://github.com/google/fonts/raw/main/ofl/opensans/OpenSans%5Bwdth%2Cwght%5D.ttf'
if not os.path.exists(FONT_PATH):
    print('Scarico il font Open Sans...')
    urllib.request.urlretrieve(FONT_URL, FONT_PATH)


class Font:
    def __init__(self, wght):
        f = TTFont(FONT_PATH)
        f = instantiateVariableFont(f, {'wght': wght, 'wdth': 100})
        self.gs = f.getGlyphSet()
        self.cmap = f.getBestCmap()
        self.upm = f['head'].unitsPerEm
        self.hmtx = f['hmtx']
        self.cap = f['OS/2'].sCapHeight / self.upm

    def glyph(self, ch, size, ox=0.0, oy=0.0):
        """Path del glifo con origine baseline in (ox, oy); ritorna (d, advance)."""
        name = self.cmap.get(ord(ch))
        s = size / self.upm
        pen = SVGPathPen(self.gs, ntos=lambda v: (f"{v:.1f}".rstrip("0").rstrip(".") or "0"))
        self.gs[name].draw(TransformPen(pen, (s, 0, 0, -s, ox, oy)))
        return pen.getCommands(), self.hmtx[name][0] * s

    def width(self, text, size, spacing=0.0):
        return sum(self.hmtx[self.cmap[ord(c)]][0] for c in text) * size / self.upm + spacing * (len(text) - 1)

    def line(self, text, size, spacing=0.0):
        """Testo orizzontale centrato in x=0, baseline y=0."""
        x = -self.width(text, size, spacing) / 2
        ds = []
        for c in text:
            d, adv = self.glyph(c, size, x, 0)
            ds.append(d)
            x += adv + spacing
        return ' '.join(d for d in ds if d)


BOLD = Font(700)
SEMI = Font(600)


def polar(cx, cy, r, a):
    t = math.radians(a)
    return cx + r * math.sin(t), cy - r * math.cos(t)


def f(v):
    return f'{v:.2f}'.rstrip('0').rstrip('.')


def arc_text(font, text, size, cx, cy, r_base, a_center, spacing=0.0, attrs=''):
    """Testo curvato lungo la circonferenza (baseline al raggio r_base), sommità verso l'esterno."""
    total = font.width(text, size, spacing)
    s = -total / 2
    out = []
    for c in text:
        d, adv = font.glyph(c, size, -font.hmtx[font.cmap[ord(c)]][0] * size / font.upm / 2, 0)
        mid = s + adv / 2
        a = a_center + math.degrees(mid / r_base)
        if d:
            out.append(f'<path d="{d}" transform="translate({f(cx)} {f(cy)}) rotate({f(a)}) translate(0 {f(-r_base)})"/>')
        s += adv + spacing
    return f'<g {attrs}>' + ''.join(out) + '</g>'


def arc_span_deg(font, text, size, r, spacing=0.0):
    return math.degrees(font.width(text, size, spacing) / r)


def arc_path(cx, cy, r, a1, a2):
    x1, y1 = polar(cx, cy, r, a1)
    x2, y2 = polar(cx, cy, r, a2)
    large = 1 if abs(a2 - a1) > 180 else 0
    sweep = 1 if a2 > a1 else 0
    return f'M{f(x1)} {f(y1)} A{f(r)} {f(r)} 0 {large} {sweep} {f(x2)} {f(y2)}'


# ---------------------------------------------------------------- ruota esterna
MONTH_DAYS = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]


def outer_svg(months):
    C = 300
    p = []
    p.append('<defs><filter id="sh" x="-10%" y="-10%" width="120%" height="140%">'
             '<feDropShadow dx="0.6" dy="1.4" stdDeviation="0.9" flood-color="#000" flood-opacity="0.35"/></filter></defs>')
    p.append(f'<circle cx="{C}" cy="{C}" r="298.5" fill="{PINK}" stroke="{DARK}" stroke-width="3"/>')
    p.append(f'<circle cx="{C}" cy="{C}" r="259" fill="none" stroke="{DARK}" stroke-width="3"/>')
    p.append(f'<circle cx="{C}" cy="{C}" r="218.5" fill="#fff" stroke="{DARK}" stroke-width="3"/>')

    ticks, nums, lines = [], [], []
    doy = 0
    starts = []
    for m, nd in enumerate(MONTH_DAYS):
        starts.append(doy)
        for dom in range(1, nd + 1):
            a = doy * DEG_DAY
            if dom == 1:
                x1, y1 = polar(C, C, 220, a); x2, y2 = polar(C, C, 297.5, a)
                lines.append(f'M{f(x1)} {f(y1)}L{f(x2)} {f(y2)}')
            else:
                r2 = 242 if dom % 5 == 0 else 235
                x1, y1 = polar(C, C, 220, a); x2, y2 = polar(C, C, r2, a)
                ticks.append(f'M{f(x1)} {f(y1)}L{f(x2)} {f(y2)}')
                if dom % 5 == 0:
                    d = SEMI.line(str(dom), 7.2)
                    nums.append(f'<path d="{d}" transform="translate({C} {C}) rotate({f(a)}) translate(0 {f(-246)})"/>')
            doy += 1
    p.append(f'<path d="{" ".join(ticks)}" stroke="{DARK}" stroke-width="0.8" fill="none"/>')
    p.append(f'<path d="{" ".join(lines)}" stroke="{DARK}" stroke-width="2.5" fill="none"/>')
    p.append(f'<g fill="{DARK}">' + ''.join(nums) + '</g>')

    labels = []
    for m, name in enumerate(months):
        a1 = starts[m] * DEG_DAY
        a2 = (starts[m] + MONTH_DAYS[m]) * DEG_DAY
        size, sp = 18.5, 0.6
        rb = 278.75 - BOLD.cap * size / 2
        max_deg = (a2 - a1) * 0.86
        while arc_span_deg(BOLD, name, size, rb, sp) > max_deg:
            size -= 0.25
            rb = 278.75 - BOLD.cap * size / 2
        labels.append(arc_text(BOLD, name, size, C, C, rb, (a1 + a2) / 2, sp))
    p.append(f'<g fill="{DARK}" filter="url(#sh)">' + ''.join(labels) + '</g>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 600" width="600" height="600">'
            + ''.join(p) + '</svg>')


# ---------------------------------------------------------------- disco interno
def illustration_b64():
    src = Image.open(os.path.join(SITE, 'assets', 'img', 'regolo-ostetrico-inside.webp')).convert('RGBA')
    cx, cy, R = 219.5, 221.5, 121
    box = (round(cx - R), round(cy - R), round(cx + R), round(cy + R))
    crop = src.crop(box)
    big = crop.resize((crop.width * 4, crop.height * 4), Image.LANCZOS)
    mask = Image.new('L', big.size, 0)
    ImageDraw.Draw(mask).ellipse((0, 0, big.width - 1, big.height - 1), fill=255)
    mask = mask.resize(crop.size, Image.LANCZOS)
    crop.putalpha(mask)
    buf = io.BytesIO()
    crop.save(buf, 'WEBP', quality=92, method=6)
    return base64.b64encode(buf.getvalue()).decode(), box, R


def logo_b64(filename, R):
    """Logo ritagliato sul contenuto e ridimensionato per stare inscritto nel cerchio di raggio R."""
    src = Image.open(os.path.join(SITE, 'assets', 'img', filename))
    if src.mode == 'RGBA':                       # logo con sfondo trasparente
        bbox = src.getchannel('A').point(lambda v: 255 if v > 8 else 0).getbbox()
    else:                                        # logo su sfondo bianco
        src = src.convert('RGB')
        bg = Image.new('RGB', src.size, (255, 255, 255))
        from PIL import ImageChops
        bbox = ImageChops.difference(src, bg).convert('L').point(lambda v: 255 if v > 20 else 0).getbbox()
    crop = src.crop(bbox)
    ratio = crop.width / crop.height
    w = 2 * R / math.sqrt(1 + 1 / ratio ** 2)   # rettangolo inscritto nel cerchio
    h = w / ratio
    px_w = round(w * 4)                          # 4x per nitidezza su schermi HiDPI
    img = crop.resize((px_w, round(px_w / ratio)), Image.LANCZOS)
    buf = io.BytesIO()
    img.save(buf, 'WEBP', quality=90, method=6)
    return base64.b64encode(buf.getvalue()).decode(), w, h


def week_angle(w):
    return w * 7 * DEG_DAY


def inner_svg(L):
    C = 220
    p = []
    p.append(f'<circle cx="{C}" cy="{C}" r="218.5" fill="#fff" stroke="{DARK}" stroke-width="3"/>')
    if L.get('center_logo'):
        b64, w, h = logo_b64(L['center_logo'], 112)
        p.append(f'<image href="data:image/webp;base64,{b64}" x="{f(C - w / 2)}" y="{f(C - h / 2)}" width="{f(w)}" height="{f(h)}"/>')
    else:
        b64, box, R = illustration_b64()
        p.append(f'<image href="data:image/webp;base64,{b64}" x="{C - R}" y="{C - R}" width="{2 * R}" height="{2 * R}"/>')
    p.append(f'<circle cx="{C}" cy="{C}" r="123.5" fill="none" stroke="{DARK}" stroke-width="3"/>')

    HL = {13: PINK, 19: PINK, 22: PINK, 32: PINK, 37: PINK, 40: STRONG}
    RN = 192.5  # raggio dei numeri
    ticks, nums, circles = [], [], []
    for w in range(1, 43):
        a = week_angle(w)
        r1 = 204 if w in HL else 203
        x1, y1 = polar(C, C, r1, a); x2, y2 = polar(C, C, 217, a)
        ticks.append(f'M{f(x1)} {f(y1)}L{f(x2)} {f(y2)}')
        if w in HL:
            x, y = polar(C, C, RN, a)
            circles.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="11.5" fill="{HL[w]}" stroke="{DARK}" stroke-width="0.9"/>')
        d = SEMI.line(str(w), 10.5)
        fill = f' fill="{STRONG_TEXT}"' if HL.get(w) == STRONG and STRONG_TEXT != DARK else ''
        nums.append(f'<path d="{d}"{fill} transform="translate({C} {C}) rotate({f(a)}) translate(0 {f(-RN + SEMI.cap * 10.5 / 2)})"/>')
    p.append(f'<path d="{" ".join(ticks)}" stroke="{DARK}" stroke-width="1.2" fill="none"/>')
    p.append(''.join(circles))
    p.append(f'<g fill="{DARK}">' + ''.join(nums) + '</g>')

    FS = 9.6
    LH = 11.5
    conn = []   # tracciati connettori
    heads = []  # punte di freccia
    texts = []

    def arrowhead(x, y, ang_dir, size=4.2):
        # punta a chevron orientata nella direzione ang_dir (gradi, 0 = su, orario)
        t = math.radians(ang_dir)
        dx, dy = math.sin(t), -math.cos(t)
        px, py = -dy, dx
        a = (x - dx * size + px * size * 0.75, y - dy * size + py * size * 0.75)
        b = (x - dx * size - px * size * 0.75, y - dy * size - py * size * 0.75)
        heads.append(f'M{f(a[0])} {f(a[1])}L{f(x)} {f(y)}L{f(b[0])} {f(b[1])}')

    def tangent_label(lines, a_center, r_mid):
        """Righe di testo tangenziali centrate su a_center; la prima riga è la più esterna."""
        n = len(lines)
        span = 0
        for i, t in enumerate(lines):
            rb = r_mid + (n - 1) / 2 * LH - i * LH - SEMI.cap * FS / 2
            texts.append(arc_text(SEMI, t, FS, C, C, rb, a_center))
            span = max(span, arc_span_deg(SEMI, t, FS, rb))
        return span

    # 1) freccia del primo giorno dell'ultima mestruazione (a 0°)
    conn.append(f'M{C} {C - 125}L{C} {C - 216}')
    arrowhead(C, C - 216.5, 0, 6)
    l1, l2 = L['lmp']
    rot_len = 82  # lunghezza disponibile lungo la freccia
    for i, t in enumerate((l1, l2)):
        size = FS
        while SEMI.width(t, size) > rot_len:
            size -= 0.2
        d = SEMI.line(t, size)
        if i == 0:
            texts.append(f'<path d="{d}" transform="translate({C - 4.5} {C - 170}) rotate(-90)"/>')
        else:
            texts.append(f'<path d="{d}" transform="translate({f(C + 4.5 + SEMI.cap * size)} {C - 170}) rotate(-90)"/>')

    # 2) "settimana" con freccia ad arco
    wk = L['week']
    a_wk = 19
    texts.append(arc_text(SEMI, wk, FS, C, C, 163, a_wk))
    half = arc_span_deg(SEMI, wk, FS, 163) / 2
    conn.append(arc_path(C, C, 157, a_wk - half - 1, a_wk + half + 3))
    arrowhead(*polar(C, C, 157, a_wk + half + 3), a_wk + half + 3 + 90, 3.6)

    # 3) callout con connettore: settimana -> etichetta (direzione +1 orario, -1 antiorario)
    def callout(w, lines, direction, r_mid=161, gap_deg=2.0):
        # connettore: dal cerchio della settimana verso il centro, poi lungo l'arco
        # fino al bordo dell'etichetta, con punta di freccia rivolta al testo
        a = week_angle(w)
        span = max(arc_span_deg(SEMI, t, FS, r_mid - LH) for t in lines)
        a_lab = a + direction * (span / 2 + 9)
        tangent_label(lines, a_lab, r_mid)
        end = a_lab - direction * (span / 2 + gap_deg)
        x1, y1 = polar(C, C, 181, a)
        x2, y2 = polar(C, C, r_mid, a)
        x3, y3 = polar(C, C, r_mid, end)
        sweep = 1 if direction > 0 else 0
        conn.append(f'M{f(x1)} {f(y1)}L{f(x2)} {f(y2)}A{r_mid} {r_mid} 0 0 {sweep} {f(x3)} {f(y3)}')
        arrowhead(x3, y3, end + direction * 90, 3.6)

    callout(13, L['scan1'], -1)
    callout(32, L['fetal'], +1)
    callout(40, L['due'], +1)

    # 4) parentesi morfologica 19-22
    a19, a22 = week_angle(19), week_angle(22)
    rb = 172
    x1, y1 = polar(C, C, 181, a19); x2, y2 = polar(C, C, rb, a19)
    x3, y3 = polar(C, C, rb, a22); x4, y4 = polar(C, C, 181, a22)
    conn.append(f'M{f(x1)} {f(y1)}L{f(x2)} {f(y2)}A{rb} {rb} 0 0 1 {f(x3)} {f(y3)}L{f(x4)} {f(y4)}')
    tangent_label(L['morpho'], (a19 + a22) / 2, 160 - (len(L['morpho']) - 1) * LH / 2)

    p.append(f'<path d="{" ".join(conn)}" stroke="{DARK}" stroke-width="1" fill="none" stroke-linejoin="round"/>')
    p.append(f'<path d="{" ".join(heads)}" stroke="{DARK}" stroke-width="1" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    p.append(f'<g fill="{DARK}">' + ''.join(texts) + '</g>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 440 440" width="440" height="440">'
            + ''.join(p) + '</svg>')


# Palette Bahai Arugaan Ni Maria (versioni EN / FIL)
BAM_COLORS = {'DARK': '#211D1E', 'PINK': '#976BA4', 'STRONG': '#722A82', 'STRONG_TEXT': '#ffffff'}
DEFAULT_COLORS = {'DARK': DARK, 'PINK': PINK, 'STRONG': STRONG, 'STRONG_TEXT': STRONG_TEXT}

LANGS = {
    'it': {
        'months': ['GENNAIO', 'FEBBRAIO', 'MARZO', 'APRILE', 'MAGGIO', 'GIUGNO', 'LUGLIO',
                   'AGOSTO', 'SETTEMBRE', 'OTTOBRE', 'NOVEMBRE', 'DICEMBRE'],
        'lmp': ('1° giorno ultima', 'mestruazione'),
        'week': 'settimana',
        'scan1': ['eco 1°', 'trimestre'],
        'morpho': ['morfologica'],
        'fetal': ['controllo pres.', 'fetale'],
        'due': ['data presunta', 'del parto'],
    },
    'en': {
        'months': ['JANUARY', 'FEBRUARY', 'MARCH', 'APRIL', 'MAY', 'JUNE', 'JULY',
                   'AUGUST', 'SEPTEMBER', 'OCTOBER', 'NOVEMBER', 'DECEMBER'],
        'lmp': ('1st day of last', 'menstrual period'),
        'week': 'week',
        'scan1': ['1st trimester', 'scan'],
        'morpho': ['anatomy scan'],
        'fetal': ['fetal presentation', 'check'],
        'due': ['estimated', 'due date'],
        'center_logo': 'bam-logo-hd.png',
        'colors': BAM_COLORS,
    },
    'fil': {
        'months': ['ENERO', 'PEBRERO', 'MARSO', 'ABRIL', 'MAYO', 'HUNYO', 'HULYO',
                   'AGOSTO', 'SETYEMBRE', 'OKTUBRE', 'NOBYEMBRE', 'DISYEMBRE'],
        'lmp': ('unang araw ng', 'huling regla'),
        'week': 'linggo',
        'scan1': ['ultrasound sa', 'unang trimester'],
        'morpho': ['anatomy scan'],
        'fetal': ['pagsusuri sa posisyon', 'ng sanggol'],
        'due': ['tinatayang petsa', 'ng panganganak'],
        'center_logo': 'bam-logo-hd.png',
        'colors': BAM_COLORS,
    },
}

for code, L in LANGS.items():
    globals().update(L.get('colors', DEFAULT_COLORS))
    for kind, svg in (('outside', outer_svg(L['months'])), ('inside', inner_svg(L))):
        path = os.path.join(OUT, f'regolo-{kind}-{code}.svg')
        with open(path, 'w', encoding='utf-8') as fh:
            fh.write(svg)
        print(path, len(svg) // 1024, 'KB')
