"""Motor 2D (Skia) do canal de histórias de empresas.
Primitivas de desenho, câmera com paralaxe, personagem (poses e rosto falando),
legendas automáticas a partir de words.json, tomadas (Shot) e o quadro final
em 16:9 (1920x1080) ou 9:16 (1080x1920) para shorts."""
import math, random, os, json, subprocess
import numpy as np
import skia
from PIL import Image

KIT = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(KIT)
ASSETS = os.environ.get('DINHEIRO_ASSETS', os.path.join(ROOT, 'assets'))
PERS = os.path.join(ASSETS, 'personagem')
FONTES = os.path.join(ASSETS, 'fontes')

W, H, FPS = 1920, 1080, 30
VW, VH = 1080, 1920

TF_ANTON = skia.Typeface.MakeFromFile(os.path.join(FONTES, 'Anton-Regular.ttf'))
TF_TYPE = skia.Typeface.MakeFromFile(os.path.join(FONTES, 'AnonymousPro-Bold.ttf'))
TF_HAND = skia.Typeface.MakeFromFile(os.path.join(FONTES, 'ComicRelief-Bold.ttf'))

INK = (32, 28, 24)
PAPER = (234, 223, 198)
RED = (193, 39, 45)
NAVY = (29, 53, 87)
YEL = (255, 210, 63)
GREEN = (46, 140, 87)
WHITE = (255, 255, 255)


# ------------------------------------------------------------------ pintura
def col(c, a=255):
    return skia.Color(int(c[0]), int(c[1]), int(c[2]), int(a))


def P(c=None, a=255, stroke=0, shader=None, blur=0, blend=None, cap_round=True):
    p = skia.Paint(AntiAlias=True)
    if c is not None:
        p.setColor(col(c, a))
    if stroke:
        p.setStyle(skia.Paint.kStroke_Style)
        p.setStrokeWidth(stroke)
        if cap_round:
            p.setStrokeCap(skia.Paint.kRound_Cap)
            p.setStrokeJoin(skia.Paint.kRound_Join)
    if shader is not None:
        p.setShader(shader)
        p.setAlphaf(a / 255)
    if blur:
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    if blend is not None:
        p.setBlendMode(blend)
    return p


def _c(c):
    return col(c[:3], c[3] if len(c) > 3 else 255)


def lin(x0, y0, x1, y1, cols, pos=None):
    return skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x1, y1)], [_c(c) for c in cols], pos)


def rad(x, y, r, cols, pos=None):
    return skia.GradientShader.MakeRadial(skia.Point(x, y), r, [_c(c) for c in cols], pos)


def poly(pts, close=True):
    p = skia.Path()
    p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    if close:
        p.close()
    return p


def smooth(pts, close=False):
    p = skia.Path()
    p.moveTo(*pts[0])
    for i in range(1, len(pts) - 1):
        mx, my = (pts[i][0] + pts[i + 1][0]) / 2, (pts[i][1] + pts[i + 1][1]) / 2
        p.quadTo(pts[i][0], pts[i][1], mx, my)
    p.lineTo(*pts[-1])
    if close:
        p.close()
    return p


def fillstroke(cv, path, fill, sw=5, a=255, ink=INK):
    cv.drawPath(path, P(shader=fill, a=a) if isinstance(fill, skia.Shader) else P(fill, a))
    if sw:
        cv.drawPath(path, P(ink, 255, stroke=sw))


def rect(cv, l, t, r, b, fill, sw=4, rr=0):
    if rr:
        R = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(l, t, r, b), rr, rr)
        cv.drawRRect(R, P(shader=fill) if isinstance(fill, skia.Shader) else P(fill))
        if sw:
            cv.drawRRect(R, P(INK, stroke=sw))
    else:
        R = skia.Rect.MakeLTRB(l, t, r, b)
        cv.drawRect(R, P(shader=fill) if isinstance(fill, skia.Shader) else P(fill))
        if sw:
            cv.drawRect(R, P(INK, stroke=sw))


def shade(c, d):
    return tuple(max(0, min(255, v + d)) for v in c[:3])


def drop(cv, path, sigma=10, a=110, off=(8, 12)):
    cv.save(); cv.translate(*off); cv.drawPath(path, P((0, 0, 0), a, blur=sigma)); cv.restore()


# ------------------------------------------------------------------ easing
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease_out(x):
    x = clamp(x); return 1 - (1 - x) ** 3


def ease_back(x):
    x = clamp(x); c = 1.9
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2


def ease_io(x):
    x = clamp(x); return x * x * (3 - 2 * x)


def lerp(a, b, u):
    return a + (b - a) * u


# ------------------------------------------------------------------ texto
def font(tf, size):
    f = skia.Font(tf, max(1, size))
    f.setEdging(skia.Font.Edging.kAntiAlias)
    return f


def text(cv, s, x, y, tf=None, size=60, fill=INK, stroke=0, ink=INK, align='c', a=255):
    tf = tf or TF_ANTON
    f = font(tf, size)
    w = f.measureText(s)
    if align == 'c':
        x -= w / 2
    elif align == 'r':
        x -= w
    if stroke:
        cv.drawString(s, x, y, f, P(ink, a, stroke=stroke))
    cv.drawString(s, x, y, f, P(fill, a))
    return w


def text_width(s, size, tf=None):
    return font(tf or TF_ANTON, size).measureText(s)


def fit_size(s, maxw, size, tf=None):
    w = text_width(s, size, tf)
    return size if w <= maxw else size * maxw / w


def pop_text(cv, s, x, y, lt, t0, size=120, fill=WHITE, stroke=12, tf=None, slam=False):
    """texto que entra com 'pop' (ou batida, slam=True) no tempo local t0"""
    if lt < t0:
        return
    q = ease_out((lt - t0) / 0.16) if slam else ease_back((lt - t0) / 0.25)
    sz = size * (2 - q) if slam else size * max(q, 0.02)
    text(cv, s, x, y, tf, sz, fill, stroke=stroke)


# ------------------------------------------------------------------ imagens
def np_img(arr):
    return skia.Image.fromarray(np.ascontiguousarray(arr), colorType=skia.kRGBA_8888_ColorType)


SAMP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
_TEX = {}


def texture(base, amp=7, scale=4, seed=1, fine=3, spots=0.0):
    k = (tuple(base), amp, scale, seed, fine, spots)
    if k in _TEX:
        return _TEX[k]
    r = np.random.default_rng(seed)
    n = r.normal(0, amp, (H // scale, W // scale)).astype(np.float32)
    n = np.array(Image.fromarray(n).resize((W, H), Image.BICUBIC))
    a = np.empty((H, W, 4), np.float32)
    a[..., :3] = np.array(base, np.float32) + n[..., None]
    if fine:
        a[..., :3] += r.normal(0, fine, (H, W)).astype(np.float32)[..., None]
    if spots:
        sp = r.random((H, W)) < spots
        a[sp, :3] -= 45
    a[..., 3] = 255
    _TEX[k] = np_img(np.clip(a, 0, 255).astype(np.uint8))
    return _TEX[k]


def paper_bg(cv, base=PAPER, margin=200, seed=1):
    cv.drawImageRect(texture(base, seed=seed), skia.Rect.MakeLTRB(-margin, -margin, W + margin, H + margin), SAMP)


_CH = {}


def charimg(name):
    if name not in _CH:
        path = os.path.join(PERS, name + '.png')
        if not os.path.exists(path):
            raise FileNotFoundError(f'asset do personagem não encontrado: {path}')
        _CH[name] = np_img(np.asarray(Image.open(path).convert('RGBA')))
    return _CH[name]


def poses():
    return sorted(f[:-4] for f in os.listdir(PERS) if f.endswith('.png'))


def put_char(cv, name, x, feet, height, lt, t0=0.0, flip=False, shadow=True, pop=True):
    """personagem de corpo inteiro: pop de entrada, respiração e balanço.
    x = centro, feet = y dos pés, lt = tempo local da tomada, t0 = quando entra"""
    if lt < t0 - 1e-6 or CTX.get('sem_pers'):
        return
    im = charimg(name)
    p = ease_back((lt - t0) / 0.28) if pop else 1
    h = height * (0.55 + 0.45 * p) if p < 1 else height
    br = math.sin((lt - t0) * 2 * math.pi * 1.3)
    hh = h * (1 + 0.012 * br)
    ww = im.width() * h / im.height() * (1 - 0.008 * br)
    sway = math.sin((lt - t0) * 2 * math.pi * 0.6) * 6
    if shadow:
        cv.drawOval(skia.Rect.MakeXYWH(x - ww * 0.4 + sway, feet - 16, ww * 0.8, 34), P((0, 0, 0), 70, blur=8))
    cv.save()
    if flip:
        cv.translate(x + sway, 0); cv.scale(-1, 1); cv.translate(-(x + sway), 0)
    cv.drawImageRect(im, skia.Rect.MakeXYWH(x - ww / 2 + sway, feet - hh, ww, hh), SAMP)
    cv.restore()


# ------------------------------------------------------------------ boca sincronizada
CTX = {'mouth': None, 'T': 0.0}


def mouth_open(T):
    m = CTX.get('mouth')
    if m is None:
        return (int(T * 8) % 2) == 0
    i = int(T * FPS)
    return 0 <= i < len(m) and m[i] > 0


def talking_face(T, humor='neutro'):
    """escolhe o PNG do rosto falando: pisca a cada ~3,3 s; boca segue a narração"""
    if (T % 3.3) < 0.12:
        return 'rosto_olhos_fechados'
    if humor == 'feliz':
        return 'rosto_sorriso_aberto' if mouth_open(T) else 'rosto_feliz'
    return 'rosto_boca_aberta' if mouth_open(T) else 'rosto_falando_fechada'


def face_circle(cv, cx, cy, r, lt, t0=0.0, name=None, T=None, humor='neutro', bg=(255, 214, 120), ring=INK):
    """rosto num círculo. name=None -> rosto falando sincronizado com a narração"""
    p = ease_back((lt - t0) / 0.25)
    rr = r * p
    if rr < 4:
        return
    nm = name or talking_face(CTX['T'] if T is None else T, humor)
    cv.drawCircle(cx + 6, cy + 10, rr, P((0, 0, 0), 100, blur=8))
    cv.drawCircle(cx, cy, rr, P(shader=rad(cx, cy - rr * 0.3, rr * 1.3, [shade(bg, 25), shade(bg, -25)])))
    cv.save()
    clip = skia.Path(); clip.addCircle(cx, cy, rr)
    cv.clipPath(clip, skia.ClipOp.kIntersect, True)
    im = charimg(nm)
    ww = rr * 2.05
    hh = im.height() * ww / im.width()
    bob = math.sin(lt * 5) * rr * 0.015
    cv.drawImageRect(im, skia.Rect.MakeXYWH(cx - ww / 2, cy - rr * 0.82 + bob, ww, hh), SAMP)
    cv.restore()
    cv.drawCircle(cx, cy, rr, P(ring, stroke=max(4, rr * 0.055)))


def face_big(cv, cx, top, width, lt, t0=0.0, name=None, humor='neutro'):
    """busto grande do personagem falando (sem círculo)"""
    p = ease_back((lt - t0) / 0.28)
    if p <= 0.02:
        return
    nm = name or talking_face(CTX['T'], humor)
    im = charimg(nm)
    ww = width * (0.6 + 0.4 * p)
    hh = im.height() * ww / im.width()
    bob = math.sin(lt * 4.5) * 6
    cv.drawImageRect(im, skia.Rect.MakeXYWH(cx - ww / 2, top + (1 - p) * 120 + bob, ww, hh), SAMP)


def mouth_envelope(wav, n_frames=None):
    """1 = boca aberta no quadro i (30 fps), a partir da energia da narração"""
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', wav, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'])
    x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    hop = 16000 // FPS
    n = len(x) // hop
    rms = np.array([np.sqrt(np.mean(x[i * hop:(i + 1) * hop] ** 2) + 1e-12) for i in range(n)])
    thr = np.percentile(rms, 90) * 0.32
    m = (rms > thr).astype(np.int8)
    for i in range(1, n - 1):
        if m[i] and m[i - 1] and m[i + 1] and i % 4 == 0:
            m[i] = 0
    return m


# ------------------------------------------------------------------ partículas e efeitos
def particles(cv, lt, n=36, seed=3, c=(255, 246, 225), a=140, rmin=2, rmax=5, vx=(20, 60), area=(0, 0, W, H)):
    r = random.Random(seed)
    x0a, y0a, x1a, y1a = area
    for i in range(n):
        x0, y0, sp, rr = r.uniform(x0a, x1a), r.uniform(y0a, y1a), r.uniform(*vx), r.uniform(rmin, rmax)
        x = x0a + (x0 - x0a + lt * sp) % (x1a - x0a)
        y = y0a + (y0 - y0a - lt * sp * 0.4 + math.sin(lt * 2 + i) * 10) % (y1a - y0a)
        tw = 0.5 + 0.5 * math.sin(lt * 3 + i * 1.7)
        cv.drawCircle(x, y, rr, P(c, int(a * tw), blur=rr * 0.4))


def sparks(cv, x, y, lt, t0, n=24, seed=1, c=YEL, dur=0.6):
    if not (0 <= lt - t0 < dur):
        return
    r = random.Random(seed)
    u = (lt - t0) / dur
    for k in range(n):
        a = r.uniform(0, 2 * math.pi); sp = r.uniform(300, 700)
        px, py = x + math.cos(a) * sp * u, y + math.sin(a) * sp * u + 300 * u * u
        cv.drawCircle(px, py, 7 * (1 - u) + 1, P(c, int(255 * (1 - u))))


def question_marks(cv, lt, spots, t0=0.15, size=110, c=RED):
    for i, (qx, qy, s) in enumerate(spots):
        q = ease_back((lt - t0 - 0.15 * i) / 0.25)
        if q > 0.02:
            text(cv, s, qx, qy + math.sin(lt * 6 + i) * 10, TF_ANTON, size * q, c, stroke=12)


def pin(cv, x, y, c=RED):
    cv.drawCircle(x + 4, y + 6, 14, P((0, 0, 0), 90, blur=4))
    cv.drawCircle(x, y, 14, P(shader=rad(x - 4, y - 4, 16, [shade(c, 80), c])))
    cv.drawCircle(x, y, 14, P(INK, stroke=3))


def stamp(cv, cx, cy, txt, lt, t0, ang=-12, c=RED, size=130):
    if lt < t0:
        return
    p = ease_out((lt - t0) / 0.16)
    sc = 2.6 - 1.6 * p
    a = int(235 * min(1, p * 1.5))
    w = text_width(txt, size) / 2 + 60
    cv.save(); cv.translate(cx, cy); cv.rotate(ang); cv.scale(sc, sc)
    cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-w, -100, w, 100), 18, 18), P(c, a, stroke=13))
    cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-w + 20, -82, w - 20, 82), 12, 12), P(c, a, stroke=4))
    text(cv, txt, 0, size * 0.36, TF_ANTON, size, c, a=a)
    cv.restore()


def red_string(cv, a, b, lt, t0=0.3, dur=0.5, sag=70, shake_from=None):
    k = ease_io((lt - t0) / dur)
    if k <= 0:
        return
    pts = []
    for i in range(31):
        u = i / 30 * k
        x = a[0] + (b[0] - a[0]) * u
        y = a[1] + (b[1] - a[1]) * u + math.sin(u * math.pi) * sag
        if shake_from is not None and lt > shake_from:
            y += random.Random(int(lt * 30) * 100 + i).uniform(-9, 9)
        pts.append((x, y))
    cv.save(); cv.translate(5, 8); cv.drawPath(smooth(pts), P((0, 0, 0), 80, stroke=6, blur=3)); cv.restore()
    cv.drawPath(smooth(pts), P(RED, stroke=7))


def arrow(cv, x0, y0, x1, y1, lt, t0=0.0, c=RED, w=22):
    k = ease_out((lt - t0) / 0.3)
    if k <= 0:
        return
    xe, ye = x0 + (x1 - x0) * k, y0 + (y1 - y0) * k
    ang = math.atan2(ye - y0, xe - x0)
    cv.drawLine(x0, y0, xe, ye, P(INK, stroke=w + 10))
    cv.drawLine(x0, y0, xe, ye, P(c, stroke=w))
    hd = [(xe + 60 * math.cos(ang), ye + 60 * math.sin(ang)),
          (xe + 45 * math.cos(ang + 2.3), ye + 45 * math.sin(ang + 2.3)),
          (xe + 45 * math.cos(ang - 2.3), ye + 45 * math.sin(ang - 2.3))]
    fillstroke(cv, poly(hd), c, 6)


# ------------------------------------------------------------------ câmera
class Cam:
    """câmera com paralaxe: cam.layer(p) antes de desenhar cada camada
    (p=0 fundo parado, 1 = plano da ação, >1 primeiro plano)"""
    def __init__(self, cv, z, cx, cy, dx, dy):
        self.cv, self.z, self.cx, self.cy, self.dx, self.dy = cv, z, cx, cy, dx, dy
        self.cv.save()

    def layer(self, p):
        cv = self.cv
        cv.restore(); cv.save()
        zz = 1 + (self.z - 1) * p
        cv.translate(W / 2 + self.dx, H / 2 + self.dy)
        cv.scale(zz, zz)
        cv.translate(-(W / 2 + (self.cx - W / 2) * p), -(H / 2 + (self.cy - H / 2) * p))

    def done(self):
        self.cv.restore()


# ------------------------------------------------------------------ tomadas
class Shot:
    """uma tomada: de a até b segundos (absolutos), desenhada por `cena`.
    z=(zoom inicial, final), c=((cx,cy) inicial, final) em coordenadas 1920x1080,
    fx = centro horizontal usado no corte vertical dos shorts (padrão: centro da câmera),
    impacto=True -> tremor forte + flash vermelho + estrondo no início.
    zv = zoom extra só no vertical (ex.: 0.75 para afastar a câmera no short)"""
    def __init__(self, a, b, cena, z=(1.0, 1.06), c=None, fx=None, impacto=False, flash=None, curva='io', zv=1.0, fy=None):
        self.a, self.b, self.cena = a, b, cena
        self.z = z
        self.c = c or ((960, 540), (960, 540))
        self.fx = fx
        self.impacto = impacto
        self.flash = flash if flash is not None else ((255, 60, 60) if impacto else None)
        self.curva = curva
        self.zv = zv
        self.fy = fy

    def cam(self, T):
        d = max(0.01, self.b - self.a)
        u = (T - self.a) / d
        u = ease_out(u) if self.curva == 'out' else ease_io(u)
        z = lerp(self.z[0], self.z[1], u)
        cx = lerp(self.c[0][0], self.c[1][0], u)
        cy = lerp(self.c[0][1], self.c[1][1], u)
        return z, cx, cy


# ------------------------------------------------------------------ legendas
def load_words(path):
    return json.load(open(path))


def build_caps(words, hl_yel=(), hl_red=(), maxw=4, maxc=22):
    """agrupa palavras em blocos curtos (até 4 palavras / 22 letras),
    quebrando em pontuação e pausas. Retorna [(início, fim, [(PALAVRA, cor)])]"""
    def key(w):
        return w.lower().strip('.,;:!?…"“”()').replace('…', '')
    Y = {key(x) for x in hl_yel}
    R = {key(x) for x in hl_red}
    caps, cur = [], []

    def flush(end):
        if cur:
            caps.append([cur[0][1], end, [(w, c) for w, _, c in cur]])
    for i, x in enumerate(words):
        w = x['w']
        k = key(w)
        c = 2 if k in R else 1 if (k in Y or any(ch.isdigit() for ch in k)) else 0
        cur.append((w.upper().rstrip('.,;:'), x['s'], c))
        nxt = words[i + 1] if i + 1 < len(words) else None
        length = sum(len(a) for a, _, _ in cur)
        brk = (w[-1] in '.,;:!?…' or nxt is None or (nxt['s'] - x['e']) > 0.25 or len(cur) >= maxw
               or length + (len(nxt['w']) if nxt else 0) > maxc)
        if brk:
            flush(nxt['s'] if nxt else x['e'] + 0.6)
            cur = []
    for i in range(len(caps) - 1):
        caps[i][1] = caps[i + 1][0]
    return caps


HL = {0: WHITE, 1: YEL, 2: (255, 92, 92)}


def draw_caps(cv, caps, T, vertical=False):
    for a, b, words in caps:
        if a <= T < b:
            p = ease_back((T - a) / 0.18)
            if not vertical:
                size = 98 * (0.8 + 0.2 * p)
                lines = [words]
                y0, maxw = 1005, 1700
            else:
                size = 112 * (0.8 + 0.2 * p)
                lines, cur, cw = [], [], 0
                for w, c in words:
                    ww = text_width(w + ' ', size)
                    if cur and cw + ww > 960:
                        lines.append(cur); cur, cw = [], 0
                    cur.append((w, c)); cw += ww
                if cur:
                    lines.append(cur)
                y0, maxw = 1480 - (len(lines) - 1) * size * 0.55, 1000
            for li, line in enumerate(lines):
                f = font(TF_ANTON, size)
                sp = size * 0.28
                ws = [f.measureText(w) for w, _ in line]
                tot = sum(ws) + sp * (len(line) - 1)
                s = min(1.0, maxw / tot) if tot > 0 else 1
                f = font(TF_ANTON, size * s)
                ws = [f.measureText(w) for w, _ in line]
                cxm = (VW if vertical else W) / 2
                x = cxm - (sum(ws) + sp * s * (len(line) - 1)) / 2
                y = y0 + li * size * 1.1
                for (w, c), wd in zip(line, ws):
                    cv.drawString(w, x + 5, y + 7, f, P((0, 0, 0), 120, blur=4))
                    cv.drawString(w, x, y, f, P(INK, stroke=16 * s + 2))
                    cv.drawString(w, x, y, f, P(HL[c]))
                    x += wd + sp * s
            return


# ------------------------------------------------------------------ vídeo
class Video:
    def __init__(self, shots, words=None, narracao=None, hl_yel=(), hl_red=(), dur=None, caps=None, impactos=()):
        self.shots = sorted(shots, key=lambda s: s.a)
        self.words = load_words(words) if isinstance(words, str) else (words or [])
        self.caps = caps if caps is not None else build_caps(self.words, hl_yel, hl_red)
        self.dur = dur or (self.shots[-1].b if self.shots else 10)
        self.narracao = narracao
        self.impactos = list(impactos)
        self.mouth = None
        if narracao and os.path.exists(narracao):
            mp = os.path.splitext(narracao)[0] + '.mouth.npy'
            if os.path.exists(mp):
                self.mouth = np.load(mp)
            else:
                self.mouth = mouth_envelope(narracao)
                np.save(mp, self.mouth)
        self.vig = {False: rad(W / 2, H / 2, 1250, [(0, 0, 0, 0), (0, 0, 0, 0), (20, 10, 0, 150)], [0, 0.55, 1]),
                    True: rad(VW / 2, VH / 2, 1250, [(0, 0, 0, 0), (0, 0, 0, 0), (20, 10, 0, 150)], [0, 0.55, 1])}

    def shot_at(self, T):
        for s in self.shots:
            if s.a <= T < s.b:
                return s
        return self.shots[-1]

    def hits(self):
        out = []
        for s in self.shots:
            out.append((s.a, s.impacto, s.flash))
        for t in self.impactos:
            out.append((t, True, (255, 60, 60)))
        return out

    def frame(self, T, vertical=False, captions=True, overlay=None, sem_pers=False):
        ow, oh = (VW, VH) if vertical else (W, H)
        surf = skia.Surface(ow, oh)
        cv = surf.getCanvas()
        cv.clear(col(PAPER))
        CTX['mouth'] = self.mouth
        CTX['T'] = T
        CTX['sem_pers'] = sem_pers
        s = self.shot_at(T)
        z, cx, cy = s.cam(T)
        sh = 0
        for (h, imp, _) in self.hits():
            if 0 <= T - h < 0.3:
                sh = max(sh, (1 - (T - h) / 0.3) * (24 if imp else 7))
        punch = 1 + 0.035 * (1 - ease_out((T - s.a) / 0.18))
        r = random.Random(int(T * FPS) * 7)
        cv.save()
        if vertical:
            k = VH / H
            cv.translate(VW / 2 - (W / 2) * k, 0)
            cv.scale(k, k)
        if vertical:
            z = z * s.zv
            cx = clamp(s.fx if s.fx is not None else cx, VW / (VH / H) / 2, W - VW / (VH / H) / 2)
            if s.fy is not None:
                cy = s.fy
        cam = Cam(cv, z * punch, cx, cy, r.uniform(-sh, sh), r.uniform(-sh, sh))
        s.cena(cv, cam, T - s.a, s.b - s.a, T)
        cam.done()
        cv.restore()
        cv.drawRect(skia.Rect.MakeWH(ow, oh), P(shader=self.vig[vertical]))
        for (h, imp, fl) in self.hits():
            if 0 <= T - h < 0.14 and (imp or fl):
                al = int(200 * (1 - (T - h) / 0.14))
                cv.drawRect(skia.Rect.MakeWH(ow, oh), P(fl or WHITE, al))
        if overlay:
            overlay(cv, T, vertical)
        if captions:
            draw_caps(cv, self.caps, T, vertical)
        img = surf.makeImageSnapshot()
        return Image.fromarray(img.toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3])
