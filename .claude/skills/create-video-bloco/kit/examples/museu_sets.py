import math, random
import skia
from engine import *

NIGHT = '#0A0F2A'
RED = '#FF2A2A'
WARM = '#FFD98A'
FONT = skia.Typeface.MakeFromFile(FONT_B)


def cam(c, z=1.0, cx=W / 2, cy=H / 2, shake=0.0, t=0.0, rot=0.0):
    sx = math.sin(t * 61) * shake + math.sin(t * 37) * shake * 0.5
    sy = math.cos(t * 53) * shake
    c.translate(W / 2 + sx, H / 2 + sy)
    c.scale(z, z)
    if rot:
        c.rotate(rot)
    c.translate(-cx, -cy)


def vignette(c, a=0.75):
    c.drawPaint(P('#ffffff', shader=skia.GradientShader.MakeRadial(
        skia.Point(W / 2, H / 2), H * 0.62, [C('#000000', 0), C('#000000', 0), C('#000000', a)], [0, 0.55, 1.0])))


def flash(c, t, t0, dur=0.35, col='#FFFFFF', a=0.8):
    if t0 <= t < t0 + dur:
        c.drawPaint(P(col, alpha=a * (1 - (t - t0) / dur)))


def light(x, y, r, col, a):
    return (radial(x, y, r, col, col, 1, 0), a)


def emerg(t):
    """emergency red blink 0..1"""
    return 0.5 + 0.5 * math.sin(t * 7)


def text(c, s, x, y, size, col, center=True):
    f = skia.Font(FONT, size)
    w = f.measureText(s)
    c.drawString(s, x - w / 2 if center else x, y, f, P(col))


# ---------- gallery ----------
PAINT_COLS = [('#3E7CB1', '#F2C14E', '#5FAD56'), ('#D1495B', '#EDAE49', '#00798C'), ('#2E4057', '#66A182', '#CAFFB9')]


def painting(c, x, y, w, h, k):
    box(c, x - 22, y - 22, w + 44, h + 44, '#C9A227', r=6, sw=6, shd=False)
    c.drawRect(skia.Rect.MakeXYWH(x - 10, y - 10, w + 20, h + 20), P('#8A6D12'))
    a, b, cc = PAINT_COLS[k % 3]
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), P(a))
    c.drawCircle(x + w * 0.7, y + h * 0.3, h * 0.15, P(b))
    poly(c, [(x, y + h), (x + w * 0.4, y + h * 0.45), (x + w * 0.7, y + h), ], cc, sw=0)
    poly(c, [(x + w * 0.35, y + h), (x + w * 0.75, y + h * 0.55), (x + w, y + h)], shade(cc, 0.75), sw=0)
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), P(OUT, 'stroke', 5))


def gallery(c, t, lit_amt=1.0):
    c.drawRect(skia.Rect.MakeLTRB(-600, -300, 1700, 1520), P('#7A2E3A'))
    c.drawRect(skia.Rect.MakeLTRB(-600, 1250, 1700, 1520), P('#5E2230'))
    c.drawRect(skia.Rect.MakeLTRB(-600, 1240, 1700, 1256), P('#C9A227'))
    c.drawRect(skia.Rect.MakeLTRB(-600, 1520, 1700, 2500), P('#6B4428'))
    for k in range(-10, 30):
        line(c, -600 + k * 120, 1520, -600 + k * 120 - 140, 2500, '#553420', 4)
    painting(c, 290, 520, 500, 380, 0)
    painting(c, -380, 600, 300, 260, 1)
    painting(c, 1170, 600, 300, 260, 2)
    box(c, 260, 1660, 560, 60, '#7A4E2C', r=8, sw=6)
    for lx in (300, 760):
        box(c, lx, 1720, 30, 110, '#5A3A20', r=4, sw=5)
    if lit_amt > 0:
        def spots(cc):
            for sx in (540, -230, 1320):
                poly(cc, [(sx - 30, -40), (sx + 30, -40), (sx + 330, 1250), (sx - 330, 1250)], WARM, sw=0,
                     alpha=0.13 * lit_amt)
                glow(cc, sx, -30, 180, WARM, 0.8 * lit_amt)
        emit(c, spots)
    for sx in (540, -230, 1320):
        box(c, sx - 40, -120, 80, 90, '#2A2A2A', r=10, sw=5)


# ---------- hall ----------
def hall(c, t, doors=0.0, red=True, dark=0.0):
    """doors: 0 open .. 1 closed. Flat front view, doors center."""
    c.drawRect(skia.Rect.MakeLTRB(-900, -400, 2000, 1400), P('#D8CFC0'))
    for cx_ in (60, 1020, -380, 1460):
        box(c, cx_ - 70, -400, 140, 1800, '#E8E1D4', r=4, sw=6, shd=True)
        box(c, cx_ - 95, 1290, 190, 110, '#BFB5A4', r=4, sw=6, shd=False)
        box(c, cx_ - 95, -60, 190, 80, '#BFB5A4', r=4, sw=6, shd=False)
    # doorway
    dx0, dx1, dy0, dy1 = 250, 830, 560, 1400
    box(c, dx0 - 30, dy0 - 30, dx1 - dx0 + 60, dy1 - dy0 + 30, '#3A2414', r=4, sw=6, shd=False)
    c.drawRect(skia.Rect.MakeLTRB(dx0, dy0, dx1, dy1), P('#16224A'))
    for i in range(8):
        rnd = random.Random(i)
        c.drawCircle(rnd.uniform(dx0, dx1), rnd.uniform(dy0, dy0 + 300), 2.5, P('#FFFFFF', alpha=0.8))
    half = (dx1 - dx0) / 2
    o = 1 - doors
    for side in (-1, 1):
        w = half * (1 - 0.82 * o)
        x = dx0 if side == -1 else dx1 - w
        box(c, x, dy0, w, dy1 - dy0, '#3E2614', r=2, sw=6, shd=False)
        gw = w * 0.6
        c.drawRect(skia.Rect.MakeXYWH(x + (w - gw) / 2, dy0 + 60, gw, 360), P('#7FA0D8', alpha=0.55))
        c.drawRect(skia.Rect.MakeXYWH(x + (w - gw) / 2, dy0 + 60, gw, 360), P(OUT, 'stroke', 5))
    # exit sign
    def sign(cc):
        glow(cc, 540, 440, 260, '#2BFF6A', 0.35)
        box(cc, 400, 390, 280, 100, '#0E8A3A', r=8, sw=6, shd=False)
        text(cc, 'SAÍDA', 540, 462, 66, '#E8FFE8')
    emit(c, sign)
    # checker floor in perspective
    c.drawRect(skia.Rect.MakeLTRB(-900, 1400, 2000, 2600), P('#111111'))
    rows = 9
    for r in range(rows):
        y0 = 1400 + (r ** 1.6) * 34
        y1 = 1400 + ((r + 1) ** 1.6) * 34
        k0, k1 = 1 + r * 0.22, 1 + (r + 1) * 0.22
        for i in range(-12, 14):
            if (i + r) % 2:
                continue
            xa0, xa1 = 540 + (i * 120 - 60) * k0, 540 + (i * 120 + 60) * k0
            xb0, xb1 = 540 + (i * 120 - 60) * k1, 540 + (i * 120 + 60) * k1
            poly(c, [(xa0, y0), (xa1, y0), (xb1, y1), (xb0, y1)], '#EDEDED', sw=0)
    # emergency lights
    if red:
        e = emerg(t)
        def reds(cc):
            for lx in (-160, 1240):
                box(cc, lx - 40, 300, 80, 50, '#550000', r=8, sw=5, shd=False)
                cc.drawRect(skia.Rect.MakeXYWH(lx - 30, 308, 60, 34), P(RED, alpha=0.3 + 0.7 * e))
                glow(cc, lx, 325, 500, RED, 0.45 * e)
        emit(c, reds)


def counter(c, x, y, has_light=True):
    box(c, x - 200, y - 230, 400, 230, '#6B4428', r=6, sw=6)
    box(c, x - 220, y - 250, 440, 34, '#8A5A34', r=6, sw=6, shd=False)
    if has_light:
        c.save(); c.translate(x + 60, y - 262); c.rotate(90)
        box(c, -15, -40, 30, 64, '#F2C230', r=6, sw=4.5, shd=False)
        box(c, -18, 20, 36, 16, '#2A2A2A', r=4, sw=4, shd=False)
        c.restore()


# ---------- dinosaur hall ----------
def bone(c, x0, y0, x1, y1, w=26, col='#E6D8B4'):
    line(c, x0, y0, x1, y1, OUT, w + 10)
    line(c, x0, y0, x1, y1, col, w)


def trex(c, x, y, s=1.0, col='#E6D8B4', shadow=False):
    c.save(); c.translate(x, y); c.scale(s, s)
    sw = 0 if shadow else 1
    oc = col

    def B(a, b, cc_, d, w=26):
        if shadow:
            line(c, a, b, cc_, d, col, w + 10)
        else:
            bone(c, a, b, cc_, d, w, oc)
    # legs
    B(-60, -380, -110, -180); B(-110, -180, -60, 0); B(40, -380, 80, -180); B(80, -180, 30, 0)
    # spine & tail
    pts = [(-420, -430), (-300, -470), (-160, -470), (0, -480), (140, -540), (230, -620)]
    for a, b in zip(pts, pts[1:]):
        B(a[0], a[1], b[0], b[1], 30)
    # ribs
    for i in range(6):
        xx = -140 + i * 45
        B(xx, -470, xx - 10, -330, 14)
    # neck/head
    hx, hy = 230, -640
    if shadow:
        poly(c, [(hx - 20, hy - 60), (hx + 230, hy - 40), (hx + 240, hy + 30), (hx + 40, hy + 70), (hx - 30, hy + 30)],
             col, sw=0)
    else:
        poly(c, [(hx - 20, hy - 60), (hx + 230, hy - 40), (hx + 240, hy + 10), (hx + 40, hy + 30), (hx - 30, hy + 30)],
             oc, sw=6)
        poly(c, [(hx + 30, hy + 36), (hx + 220, hy + 20), (hx + 200, hy + 70), (hx + 40, hy + 76)], oc, sw=6)
        c.drawCircle(hx + 60, hy - 20, 18, P('#2A2A2A'))
        for k in range(6):
            poly(c, [(hx + 60 + k * 26, hy + 30), (hx + 70 + k * 26, hy + 48), (hx + 80 + k * 26, hy + 30)],
                 '#FFFFFF', sw=3)
    B(80, -500, 140, -400, 16); B(140, -400, 170, -380, 12)
    c.restore()


def dino_hall(c, t, beam_x=None):
    c.drawRect(skia.Rect.MakeLTRB(-1200, -800, 2400, 1560), P('#5A6070'))
    for wx in (-700, -150, 400, 950, 1500):
        def win(cc, wx=wx):
            cc.drawRect(skia.Rect.MakeXYWH(wx, -500, 240, 700), P('#2A3A70'))
            glow(cc, wx + 120, -150, 360, '#7F9BE0', 0.25)
            cc.drawRect(skia.Rect.MakeXYWH(wx, -500, 240, 700), P(OUT, 'stroke', 8))
            line(cc, wx + 120, -500, wx + 120, 200, OUT, 6)
        emit(c, win)
    c.drawRect(skia.Rect.MakeLTRB(-1200, 1560, 2400, 2600), P('#3A3F4A'))
    # big shadow of trex on wall (offset by flashlight)
    if beam_x is not None:
        off = (540 - beam_x) * 0.6
        c.saveLayerAlpha(None, 150)
        trex(c, 520 + off, 1300, 1.9, col='#151821', shadow=True)
        c.restore()
    box(c, 140, 1380, 760, 180, '#7D828C', r=8, sw=7)
    trex(c, 520, 1390, 1.15)


def vitrine(c, x, y, w, h, kind=0, lit_amt=1.0):
    box(c, x, y + h, w, 160, '#4A3A2A', r=4, sw=6, shd=False)
    def g(cc):
        cc.drawRect(skia.Rect.MakeXYWH(x, y, w, h), P('#A8D8E8', alpha=0.18 + 0.25 * lit_amt))
        if lit_amt > 0:
            glow(cc, x + w / 2, y + h / 2, w * 0.8, '#FFF2C8', 0.25 * lit_amt)
    emit(c, g)
    cx, cy = x + w / 2, y + h
    if kind == 0:   # vase
        poly(c, [(cx - 40, cy), (cx + 40, cy), (cx + 60, cy - 90), (cx + 30, cy - 150), (cx - 30, cy - 150),
                 (cx - 60, cy - 90)], '#C2703D', sw=5)
        line(c, cx - 50, cy - 90, cx + 50, cy - 90, '#7A3A1A', 6)
    elif kind == 1:  # mask
        box(c, cx - 60, cy - 190, 120, 160, '#C9A227', r=40, sw=5)
        c.drawOval(skia.Rect.MakeXYWH(cx - 40, cy - 140, 26, 18), P('#2A1A0A'))
        c.drawOval(skia.Rect.MakeXYWH(cx + 14, cy - 140, 26, 18), P('#2A1A0A'))
        line(c, cx - 20, cy - 80, cx + 20, cy - 80, '#2A1A0A', 6)
    else:            # fossil
        c.drawCircle(cx, cy - 90, 70, P('#B8AE98')); c.drawCircle(cx, cy - 90, 70, P(OUT, 'stroke', 5))
        p = skia.Path(); p.moveTo(cx, cy - 90)
        for k in range(40):
            a = k * 0.35; r = 3 + k * 1.6
            p.lineTo(cx + math.cos(a) * r, cy - 90 + math.sin(a) * r)
        c.drawPath(p, P('#6E6656', 'stroke', 5))
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), P('#DDEEFF', 'stroke', 6, alpha=0.8))
    line(c, x + 20, y + 20, x + 70, y + 120, '#FFFFFF', 5, alpha=0.4)


def vitrine_room(c, t):
    c.drawRect(skia.Rect.MakeLTRB(-1200, -600, 2400, 1560), P('#4A3A44'))
    c.drawRect(skia.Rect.MakeLTRB(-1200, 1560, 2400, 2600), P('#3A2E26'))
    for i, x in enumerate(range(-900, 2200, 420)):
        vitrine(c, x, 1040, 280, 360, i % 3)


# ---------- perspective corridor with vitrines ----------
FX0, FX1, FY0, FY1 = -300, 1380, -295, 2015
BX0, BX1, BY0, BY1 = 400, 680, 700, 1080


def wpt(side, z, h):
    x = lerp(FX0, BX0, z) if side == 'L' else lerp(FX1, BX1, z)
    return (x, lerp(lerp(FY1, BY1, z), lerp(FY0, BY0, z), h))


def fpt(u, z):
    return (lerp(lerp(FX0, BX0, z), lerp(FX1, BX1, z), u), lerp(FY1, BY1, z))


def zscale(z):
    return lerp(FX1 - FX0, BX1 - BX0, z) / (FX1 - FX0)


VZ = [(0.08, 0.22), (0.30, 0.42), (0.50, 0.60), (0.66, 0.74), (0.79, 0.85), (0.89, 0.93)]


def corridor(c, t, dark_z=1.1, lit=None):
    """dark_z: depth beyond which darkness has swallowed (1.1 = none). lit: per-vitrine light 0..1"""
    poly(c, [(FX0, FY0), (FX1, FY0), (BX1, BY0), (BX0, BY0)], '#3A3540', sw=0)
    for side in 'LR':
        poly(c, [wpt(side, 0, 0), wpt(side, 1, 0), wpt(side, 1, 1), wpt(side, 0, 1)], '#5A4A50', sw=0)
    poly(c, [(FX0, FY1), (FX1, FY1), (BX1, BY1), (BX0, BY1)], '#3A2E26', sw=0)
    for k in range(1, 16):
        z = 1 - (1 - k / 16) ** 1.4
        a, b = fpt(0, z), fpt(1, z)
        line(c, a[0], a[1], b[0], b[1], '#2A201A', 3)
    c.drawRect(skia.Rect.MakeLTRB(BX0, BY0, BX1, BY1), P('#2A2430'))
    for side in 'LR':
        for i, (z0, z1) in enumerate(VZ):
            la = 1.0 if lit is None else lit[i]
            q = [wpt(side, z0, 0.25), wpt(side, z1, 0.25), wpt(side, z1, 0.62), wpt(side, z0, 0.62)]
            base = [wpt(side, z0, 0.0), wpt(side, z1, 0.0), wpt(side, z1, 0.25), wpt(side, z0, 0.25)]
            poly(c, base, '#4A3A2A', sw=4)
            def g(cc, q=q, la=la, z0=z0):
                poly(cc, q, '#FFF2C8' if la > 0 else '#1A2030', sw=0, alpha=0.15 + 0.45 * la)
                if la > 0:
                    mx = sum(p[0] for p in q) / 4; my = sum(p[1] for p in q) / 4
                    glow(cc, mx, my, 260 * zscale(z0) + 40, '#FFF2C8', 0.35 * la)
                cc.drawPath(poly(cc, q, None, '#DDEEFF', 5 * zscale(z0) + 2), P('#DDEEFF', 'stroke', 0.1))
            emit(c, g)
    # darkness mass
    if dark_z < 1.05:
        def dk(cc):
            z = max(0.0, dark_z)
            x0, y0 = wpt('L', z, 1.0)
            x1, y1 = wpt('R', z, 0.0)
            rnd = random.Random(2)
            cc.drawRect(skia.Rect.MakeLTRB(BX0 - 5, BY0 - 5, BX1 + 5, BY1 + 5), P('#000000'))
            p = skia.Path()
            p.addPoly([wpt('L', z, 0), wpt('L', 1, 0), wpt('L', 1, 1), wpt('L', z, 1)], True)
            p.addPoly([wpt('R', z, 0), wpt('R', 1, 0), wpt('R', 1, 1), wpt('R', z, 1)], True)
            p.addPoly([fpt(0, z), fpt(1, z), fpt(1, 1), fpt(0, 1)], True)
            p.addPoly([wpt('L', z, 1), wpt('R', z, 1), (BX1, BY0), (BX0, BY0)], True)
            cc.drawPath(p, P('#000000'))
            # wispy front edge
            for i in range(60):
                edge = i % 4
                u = rnd.random(); hgt = rnd.random()
                if edge == 0: hgt = rnd.uniform(0, 0.08)
                elif edge == 1: hgt = rnd.uniform(0.92, 1.0)
                elif edge == 2: u = rnd.uniform(0, 0.06)
                else: u = rnd.uniform(0.94, 1.0)
                px = lerp(x0, x1, u)
                py = lerp(y1, y0, hgt)
                r = rnd.uniform(40, 120) * zscale(z) * 1.6 * (1 + 0.15 * math.sin(t * 3 + i))
                cc.drawCircle(px, py, r, P('#000000', blur=r * 0.35))
            # giant silhouette inside
            sx, sy = (BX0 + BX1) / 2, lerp(FY1, BY1, (z + 1) / 2)
            hs = zscale((z + 1) / 2) * 3.2
            sp = skia.Path()
            sp.moveTo(sx - 220 * hs, sy); sp.cubicTo(sx - 260 * hs, sy - 300 * hs, sx - 120 * hs, sy - 520 * hs,
                                                    sx, sy - 540 * hs)
            sp.cubicTo(sx + 120 * hs, sy - 520 * hs, sx + 260 * hs, sy - 300 * hs, sx + 220 * hs, sy)
            sp.close()
            cc.save(); cc.translate(math.sin(t * 1.3) * 10 * hs, 0)
            cc.drawPath(sp, P('#232838', 'stroke', 6 * hs, alpha=0.8, blur=4))
            cc.restore()
        emit(c, dk)


# ---------- shadow hand ----------
def shadow_hand(c, x, y, ang, reach, t, s=1.0, grab=0.0):
    """Long thin black hand starting at (x,y) pointing ang degrees, reach length px."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    for i in range(10):
        c.drawCircle(-20 - i * 30, math.sin(t * 4 + i) * 10, 70 - i * 3, P('#000000', blur=24, alpha=0.9))
    p = skia.Path(); p.moveTo(-60, -22); p.lineTo(reach, -14); p.lineTo(reach, 14); p.lineTo(-60, 22); p.close()
    c.drawPath(p, P('#050505'))
    c.drawPath(p, P('#000000', 'stroke', 10, blur=6))
    hx = reach
    for k in range(5):
        a = math.radians((k - 2) * 16 * (1 - 0.7 * grab))
        L = 150 + (k % 2) * 30
        bend = math.radians(40 * grab)
        mx, my = hx + math.cos(a) * L * 0.55, math.sin(a) * L * 0.55
        ex, ey = mx + math.cos(a + bend * (1 if k < 2 else -1 if k > 2 else 0.6)) * L * 0.5, \
            my + math.sin(a + bend * (1 if k < 2 else -1 if k > 2 else 0.6)) * L * 0.5
        fp = skia.Path(); fp.moveTo(hx, 0); fp.lineTo(mx, my); fp.lineTo(ex, ey)
        c.drawPath(fp, P('#000000', 'stroke', 14, blur=3))
        c.drawPath(fp, P('#050505', 'stroke', 9))
    c.restore()


# ---------- exterior ----------
LAMPS = [(-140, 1720, 1.1), (300, 1560, 0.85), (700, 1470, 0.7), (1040, 1420, 0.6)]


def exterior(c, t, lamps_on=(1, 1, 1, 1), shadows=0.0):
    c.drawPaint(P('#ffffff', shader=lingrad(0, -400, 0, 1300, [('#05081C', 1), ('#1C2650', 1)])))
    rnd = random.Random(3)
    for i in range(80):
        c.drawCircle(rnd.uniform(-400, 1500), rnd.uniform(-400, 700), rnd.uniform(1.5, 3.5),
                     P('#FFFFFF', alpha=0.4 + 0.5 * abs(math.sin(t * 2 + i))))
    # facade
    c.drawRect(skia.Rect.MakeLTRB(-200, 380, 1280, 1300), P('#B9B2A2'))
    poly(c, [(-260, 400), (1340, 400), (540, 120)], '#A8A090', sw=7)
    poly(c, [(-120, 380), (1200, 380), (540, 190)], '#BFB8A8', sw=5)
    for cx_ in (-80, 180, 900, 1160):
        box(c, cx_ - 50, 420, 100, 760, '#D6D0C2', r=4, sw=6)
    box(c, 360, 760, 360, 420, '#3E2614', r=4, sw=6, shd=False)
    line(c, 540, 760, 540, 1180, OUT, 6)
    for k in range(5):
        y = 1180 + k * 50
        box(c, -260 + k * 0, y, 1600, 50, '#9E978A', r=0, sw=5, shd=False)
    c.drawRect(skia.Rect.MakeLTRB(-400, 1430, 1500, 2600), P('#4A4A50'))
    line(c, -400, 1430, 1500, 1430, '#2A2A2E', 8)
    for k in range(-4, 16):
        line(c, k * 140, 1430, k * 140 - 300, 2600, '#3A3A40', 4)
    for i, (lx, ly, s) in enumerate(LAMPS):
        on = lamps_on[i]
        c.save(); c.translate(lx, ly); c.scale(s, s)
        box(c, -12, -760, 24, 760, '#2A2A30', r=4, sw=5, shd=False)
        box(c, -50, -800, 100, 60, '#3A3A42', r=10, sw=5, shd=False)
        if on > 0:
            def lg(cc, on=on):
                cc.drawRect(skia.Rect.MakeXYWH(-38, -752, 76, 22), P(WARM, alpha=on))
                poly(cc, [(-40, -740), (40, -740), (300, 0), (-300, 0)], WARM, sw=0, alpha=0.14 * on)
                glow(cc, 0, -740, 220, WARM, 0.6 * on)
                cc.drawOval(skia.Rect.MakeXYWH(-330, -50, 660, 100), P(WARM, alpha=0.25 * on))
            emit(c, lg)
        c.restore()


def ground_shadow(c, x, y, length, width, ang, kind='tall', alpha=0.85, t=0.0):
    """Elongated silhouette shadow lying on ground from feet (x,y)."""
    c.save(); c.translate(x, y); c.rotate(ang)
    pa = P('#000000', alpha=alpha, blur=3)
    if kind in ('tall', 'small'):
        c.drawRect(skia.Rect.MakeXYWH(-width / 2, 0, width, length * 0.62), pa)
        c.drawRect(skia.Rect.MakeXYWH(-width * 0.62, length * 0.3, width * 1.24, length * 0.34), pa)
        c.drawRoundRect(skia.Rect.MakeXYWH(-width * 0.42, length * 0.64, width * 0.84, length * 0.3), 12, 12, pa)
    elif kind == 'thin':
        L = length
        p = skia.Path(); p.moveTo(-width * 0.12, 0); p.lineTo(-width * 0.2, L * 0.72); p.lineTo(width * 0.2, L * 0.72)
        p.lineTo(width * 0.12, 0); p.close()
        c.drawPath(p, pa)
        c.drawOval(skia.Rect.MakeXYWH(-width * 0.28, L * 0.70, width * 0.56, L * 0.13), pa)
        for sgn in (-1, 1):
            ax, ay = sgn * width * 0.18, L * 0.62
            bx, by = sgn * width * 1.4, L * 0.30 + math.sin(t * 2 + sgn) * 20
            c.drawLine(ax, ay, bx, by, P('#000000', 'stroke', 24, alpha=alpha))
            for k in range(4):
                a = math.radians(-60 + k * 30 + math.sin(t * 4 + k) * 8)
                c.drawLine(bx, by, bx + sgn * math.cos(a) * 170, by - math.sin(a) * 170,
                           P('#000000', 'stroke', 13, alpha=alpha))
    else:
        p = skia.Path(); p.moveTo(-width * 0.25, 0); p.lineTo(-width * 0.15, length * 0.85)
        p.lineTo(width * 0.15, length * 0.85); p.lineTo(width * 0.25, 0); p.close()
        c.drawPath(p, pa)
        c.drawOval(skia.Rect.MakeXYWH(-width * 0.3, length * 0.78, width * 0.6, length * 0.16), pa)
        for k in range(5):
            a = math.radians(-50 + k * 25 + math.sin(t * 3 + k) * 6)
            L = length * 0.32
            sx_, sy_ = 0, length * 0.9
            c.drawLine(sx_, sy_, sx_ + math.sin(a) * L, sy_ + math.cos(a) * L, P('#000000', 'stroke', 16, alpha=alpha))
    c.restore()
