"""Cenas-modelo. Cada função devolve uma cena: f(cv, cam, lt, d, T)
lt = tempo local da tomada, d = duração, T = tempo absoluto.
Parâmetros de personagem: pers=[(t_local, 'pose_x'), ...] troca de pose com 'pop'
(use None como pose para esconder). Tempos de eventos são locais à tomada."""
import math, random
import skia
from engine import *


# ================================================================ utilidades
def char_track(cv, lt, track, x, feet, h, flip=False):
    if not track:
        return
    cur, t0 = None, 0.0
    for tt, name in track:
        if lt >= tt:
            cur, t0 = name, tt
    if cur:
        put_char(cv, cur, x, feet, h, lt, t0, flip=flip)


def _pers(pers, default):
    if pers is None:
        return [(0.0, default)] if default else []
    if isinstance(pers, str):
        return [(0.0, pers)]
    return pers


# ================================================================ objetos (sem logotipos!)
def obj_tenis(cv, cx, cy, s, ang=0.0, c1=(168, 104, 58), c2=(128, 72, 38), travas=True):
    cv.save(); cv.translate(cx, cy); cv.rotate(math.degrees(ang)); cv.scale(s, s)
    if travas:
        for i in range(6):
            x = -220 + i * 60
            fillstroke(cv, poly([(x - 10, 40), (x + 10, 40), (x, 75)]), (120, 120, 128), 3)
    sole = smooth([(-300, 10), (-305, 35), (-280, 48), (280, 48), (320, 30), (325, 0)]); sole.lineTo(-300, 10); sole.close()
    fillstroke(cv, sole, lin(0, 0, 0, 48, [(70, 50, 38), (40, 30, 24)]), 6)
    up = smooth([(-290, 10), (-298, -80), (-280, -170), (-215, -195), (-140, -182), (-90, -140), (20, -112),
                 (150, -90), (250, -62), (318, -25), (325, 5)]); up.close()
    fillstroke(cv, up, lin(-300, -200, 300, 0, [c1, c2]), 7)
    cv.save(); cv.clipPath(up, skia.ClipOp.kIntersect, True)
    band = smooth([(-300, -95), (-200, -80), (-120, -60), (20, -40), (330, -20)])
    cv.drawPath(band, P((240, 230, 210), stroke=26)); cv.drawPath(band, P(INK, stroke=3))
    cv.restore()
    st = P((245, 225, 180), 230, stroke=3); st.setPathEffect(skia.DashPathEffect.Make([12, 9], 0))
    cv.drawPath(smooth([(-280, -5), (0, -5), (310, -8)]), st)
    tongue = smooth([(-160, -180), (-140, -250), (-100, -262), (-70, -240), (-75, -140)]); tongue.close()
    fillstroke(cv, tongue, shade(c1, -18), 6)
    cv.drawPath(poly([(-275, -170), (-215, -190), (-150, -180), (-215, -160)]), P((40, 28, 20)))
    for i in range(5):
        a, b = (-130 + i * 38, -175 + i * 13), (-90 + i * 38, -130 + i * 11)
        cv.drawLine(*a, *b, P((240, 234, 220), stroke=6)); cv.drawLine(a[0] + 40, a[1], b[0] - 40, b[1], P((240, 234, 220), stroke=6))
    cv.restore()


def obj_garrafa(cv, cx, cy, s, ang=0.0, liq=(120, 50, 30), vidro=(150, 200, 190), rotulo=(193, 39, 45), txt=''):
    cv.save(); cv.translate(cx, cy); cv.rotate(math.degrees(ang)); cv.scale(s, s)
    body = smooth([(-20, -300), (-22, -230), (-70, -160), (-80, -60), (-80, 220), (-60, 250), (60, 250), (80, 220),
                   (80, -60), (70, -160), (22, -230), (20, -300)]); body.close()
    fillstroke(cv, body, lin(-80, 0, 80, 0, [shade(vidro, -30), vidro, shade(vidro, -40)]), 7)
    cv.save(); cv.clipPath(body, skia.ClipOp.kIntersect, True)
    cv.drawRect(skia.Rect.MakeLTRB(-90, -120, 90, 260), P(shader=lin(-80, 0, 80, 0, [shade(liq, -20), liq, shade(liq, -30)])))
    cv.restore()
    cv.drawPath(body, P(INK, stroke=7))
    rect(cv, -82, -20, 82, 120, rotulo, 5)
    if txt:
        text(cv, txt, 0, 70, TF_ANTON, fit_size(txt, 140, 60), WHITE, stroke=6)
    rect(cv, -26, -330, 26, -295, (200, 60, 50), 5, 6)
    cv.drawLine(-50, -140, -55, 200, P(WHITE, 120, stroke=10))
    cv.restore()


def obj_caixa(cv, cx, cy, s, ang=0.0, c=(214, 170, 110), txt=''):
    cv.save(); cv.translate(cx, cy); cv.rotate(math.degrees(ang)); cv.scale(s, s)
    fillstroke(cv, poly([(-150, -60), (150, -60), (150, 160), (-150, 160)]), c, 7)
    fillstroke(cv, poly([(-150, -60), (-90, -130), (210, -130), (150, -60)]), shade(c, 25), 7)
    fillstroke(cv, poly([(150, -60), (210, -130), (210, 90), (150, 160)]), shade(c, -30), 7)
    cv.drawLine(-20, -60, -20, 160, P(shade(c, -50), stroke=16, cap_round=False))
    if txt:
        text(cv, txt, 0, 60, TF_ANTON, fit_size(txt, 260, 70), INK)
    cv.restore()


def obj_carro(cv, cx, cy, s, lt=0.0, c=(193, 39, 45), rodas_girando=True):
    cv.save(); cv.translate(cx, cy); cv.scale(s, s)
    body = smooth([(-300, 40), (-305, -20), (-260, -50), (-150, -70), (-90, -140), (90, -140), (170, -70),
                   (290, -50), (310, 0), (305, 40)]); body.close()
    fillstroke(cv, body, lin(0, -140, 0, 40, [shade(c, 40), c, shade(c, -40)]), 7)
    fillstroke(cv, poly([(-75, -125), (-10, -125), (-10, -72), (-135, -72)]), (170, 210, 230), 5)
    fillstroke(cv, poly([(10, -125), (80, -125), (145, -72), (10, -72)]), (170, 210, 230), 5)
    for wx in (-180, 180):
        cv.drawCircle(wx, 45, 55, P((40, 40, 44))); cv.drawCircle(wx, 45, 55, P(INK, stroke=6))
        cv.drawCircle(wx, 45, 24, P((190, 190, 196)))
        a = lt * 12 if rodas_girando else 0
        for k in range(4):
            cv.drawLine(wx, 45, wx + 22 * math.cos(a + k * 1.57), 45 + 22 * math.sin(a + k * 1.57), P(INK, stroke=4))
    cv.drawCircle(285, -20, 14, P((255, 230, 150)))
    cv.restore()


def obj_biscoito(cv, cx, cy, s, ang=0.0, c=(60, 40, 32), recheio=(245, 240, 230)):
    cv.save(); cv.translate(cx, cy); cv.rotate(math.degrees(ang)); cv.scale(s, s)
    for dy, cc in ((40, c), (0, recheio), (-40, c)):
        e = skia.Rect.MakeLTRB(-170, dy - 45 if cc != recheio else -22, 170, dy + 45 if cc != recheio else 22)
        cv.drawOval(e, P(shade(cc, -15) if cc != recheio else cc)); cv.drawOval(e, P(INK, stroke=6))
    for k in range(10):
        a = k * math.pi / 5
        cv.drawCircle(110 * math.cos(a), -40 + 25 * math.sin(a), 7, P(shade(c, 30)))
    cv.restore()


def obj_predio(cv, x, base, w, h, c=(200, 196, 186), janelas=True, nome='', lt=0.0):
    fillstroke(cv, poly([(x, base - h), (x + w, base - h), (x + w, base), (x, base)]), lin(x, 0, x + w, 0, [shade(c, 15), shade(c, -20)]), 5)
    if janelas:
        r = random.Random(int(x))
        for yy in range(int(base - h + 30), int(base - 50), 60):
            for xx in range(int(x + 22), int(x + w - 40), 54):
                lit = r.random() < 0.45
                rect(cv, xx, yy, xx + 30, yy + 36, (255, 220, 140) if lit else (90, 110, 140), 3)
    if nome:
        rect(cv, x + 10, base - h - 70, x + w - 10, base - h - 10, (246, 238, 216), 4, 8)
        text(cv, nome, x + w / 2, base - h - 25, TF_ANTON, fit_size(nome, w - 40, 44), INK)


def obj_fabrica(cv, x, base, w, h, lt, c=(176, 92, 70)):
    for i in range(3):
        sx = x + w * (0.15 + 0.3 * i)
        rect(cv, sx, base - h - 140, sx + 40, base - h + 10, (120, 110, 104), 5)
        for k in range(5):
            ph = (lt * 0.35 + k / 5 + i * 0.2) % 1
            cv.drawCircle(sx + 20 + ph * 60, base - h - 160 - ph * 240, 18 + ph * 40, P((235, 232, 226), int(170 * (1 - ph)), blur=6))
    teeth = [(x, base - h)]
    n = 5
    for i in range(n):
        x0 = x + w * i / n
        teeth += [(x0, base - h), (x0 + w / n, base - h - 70), (x0 + w / n, base - h)]
    teeth += [(x + w, base), (x, base)]
    fillstroke(cv, poly(teeth), lin(0, base - h, 0, base, [shade(c, 20), shade(c, -25)]), 5)
    for i in range(6):
        wx = x + 30 + i * (w - 60) / 6
        rect(cv, wx, base - h * 0.6, wx + 50, base - h * 0.3, (255, 214, 130), 4)
    rect(cv, x + w * 0.42, base - h * 0.28, x + w * 0.58, base, (90, 70, 56), 4)


OBJETOS = {'tenis': obj_tenis, 'garrafa': obj_garrafa, 'caixa': obj_caixa, 'biscoito': obj_biscoito}


# ================================================================ 1. VILA / RUA ANTIGA
def _cloud(cv, x, y, s, a=255):
    pth = skia.Path()
    for dx, dy, r in [(0, 0, 50), (55, -20, 62), (120, 0, 52), (60, 18, 48), (-40, 14, 38), (165, 16, 36)]:
        pth.addCircle(x + dx * s, y + dy * s, r * s)
    simp = skia.Simplify(pth) or pth
    cv.drawPath(simp, P((255, 247, 230), a)); cv.drawPath(simp, P(INK, int(a * 0.55), stroke=3))


def _tree(cv, x, base, s, c1=(104, 132, 84), c2=(84, 112, 70)):
    cv.drawRect(skia.Rect.MakeLTRB(x - 5 * s, base - 30 * s, x + 5 * s, base), P((95, 70, 50)))
    fillstroke(cv, poly([(x - 30 * s, base - 25 * s), (x, base - 110 * s), (x + 30 * s, base - 25 * s)]), c1, 3)
    fillstroke(cv, poly([(x - 24 * s, base - 55 * s), (x, base - 125 * s), (x + 24 * s, base - 55 * s)]), c2, 3)


def _house(cv, x, base, w, h, wall, roof, seed, lt):
    r = random.Random(seed)
    chx = x + w * (0.25 if seed % 2 else 0.7)
    roof_top = base - h - w * 0.62
    chy = base - h - w * 0.62 * 0.55
    fillstroke(cv, poly([(chx, chy + 30), (chx, chy - 50), (chx + 34, chy - 50), (chx + 34, chy + 40)]), (150, 84, 62), 4)
    rect(cv, chx - 5, chy - 62, chx + 39, chy - 48, (120, 64, 48), 4)
    for k in range(5):
        ph = ((lt * 0.35 + k / 5 + seed * 0.13) % 1)
        cv.drawCircle(chx + 17 + math.sin(ph * 6 + seed) * 18 + ph * 60, chy - 70 - ph * 220, 14 + ph * 34, P((245, 240, 230), int(160 * (1 - ph)), blur=6))
    fillstroke(cv, poly([(x, base - h), (x + w, base - h), (x + w, base), (x, base)]), lin(x, base - h, x + w, base, [wall, shade(wall, -22)]), 5)
    rp = poly([(x - 20, base - h), (x + w / 2, roof_top), (x + w + 20, base - h)])
    fillstroke(cv, rp, lin(x, roof_top, x, base - h, [shade(roof, 25), roof]), 5)
    cv.save(); cv.clipPath(rp, skia.ClipOp.kIntersect, True)
    for i in range(1, 7):
        yy = roof_top + (base - h - roof_top) * i / 7
        for xx in range(int(x - 40), int(x + w + 40), 26):
            cv.drawArc(skia.Rect.MakeXYWH(xx + (13 if i % 2 else 0), yy - 9, 26, 18), 0, 180, False, P(shade(roof, -45), 200, stroke=2.5))
    cv.restore()
    cv.drawPath(rp, P(INK, stroke=5))
    tb = (92, 60, 40)
    for yy in (base - h * 0.5, base - h + 8):
        cv.drawLine(x, yy, x + w, yy, P(tb, stroke=8, cap_round=False))
    for xx in (x + 8, x + w * 0.5, x + w - 8):
        cv.drawLine(xx, base - h, xx, base, P(tb, stroke=8, cap_round=False))
    for i in range(2):
        wx, wy = x + w * (0.13 + 0.5 * i), base - h * 0.44
        ww_, wh = w * 0.24, h * 0.2
        lit = r.random() < 0.5
        rect(cv, wx, wy, wx + ww_, wy + wh, lin(wx, wy, wx, wy + wh, [(255, 226, 150) if lit else (110, 140, 170), (200, 150, 80) if lit else (60, 80, 105)]), 4)
        for sx in (wx - ww_ * 0.32, wx + ww_):
            rect(cv, sx, wy, sx + ww_ * 0.32, wy + wh, (70, 110, 80), 3)
        rect(cv, wx - 6, wy + wh, wx + ww_ + 6, wy + wh + 14, (120, 80, 50), 3)
        for k in range(5):
            cv.drawCircle(wx + k * ww_ / 4, wy + wh - 4 + math.sin(lt * 3 + k) * 1.5, 7, P((214, 60, 70) if k % 2 else (255, 200, 80)))
    rect(cv, x + w * 0.38, base - h * 0.24, x + w * 0.62, base + 2, (110, 70, 45), 4, 18)


def _townsperson(cv, x, base, s, coat, hat, look, lt, ph):
    nod = math.sin(lt * 3 + ph) * 0.5 + 0.5
    rect(cv, x - 40 * s, base - 160 * s, x + 40 * s, base - 20 * s, coat, 4, 30 * s)
    for lx in (-18, 12):
        cv.drawRect(skia.Rect.MakeLTRB(x + lx * s, base - 30 * s, x + (lx + 8) * s, base), P((50, 44, 40)))
    hx, hy = x + look * 10 * s, base - 185 * s + nod * 14 * s
    cv.drawCircle(hx, hy, 30 * s, P((236, 222, 206))); cv.drawCircle(hx, hy, 30 * s, P(INK, stroke=4))
    cv.drawCircle(hx + look * 14 * s, hy + 6 * s + nod * 6 * s, 3.5 * s, P(INK))
    cv.drawRect(skia.Rect.MakeLTRB(hx - 34 * s, hy - 26 * s, hx + 34 * s, hy - 18 * s), P(hat))
    rect(cv, hx - 24 * s, hy - 52 * s, hx + 24 * s, hy - 20 * s, hat, 3, 6)


def vila(placa='LOJA', pers=None, pers_x=1550, pessoas=True, interrog=True, ceu=((244, 205, 150), (250, 233, 200)), relogio=True):
    """rua de cidade antiga (Europa/Brasil anos 1900-1970): céu, colinas, casas, torre, rua de pedra"""
    track = _pers(pers, 'pose_explicando')

    def f(cv, cam, lt, d, T):
        cam.layer(0.05)
        cv.drawRect(skia.Rect.MakeLTRB(-300, -300, W + 300, H + 300), P(shader=lin(0, 0, 0, 700, [ceu[0], ceu[1], (246, 236, 214)])))
        cv.drawCircle(1500, 230, 260, P(shader=rad(1500, 230, 260, [(255, 236, 180, 220), (255, 236, 180, 0)])))
        cv.drawCircle(1500, 230, 70, P((255, 240, 200)))
        cv.save(); cv.translate(1500, 230); cv.rotate(lt * 6)
        for k in range(12):
            cv.rotate(30); cv.drawPath(poly([(0, 0), (900, -40), (900, 40)]), P((255, 240, 200), 28))
        cv.restore()
        cam.layer(0.15)
        for i, (cx_, cy_, s) in enumerate([(200, 170, 1.0), (760, 120, 0.8), (1250, 200, 1.1), (1750, 140, 0.9)]):
            _cloud(cv, (cx_ + T * 18 * (1 + i * 0.2)) % (W + 300) - 150, cy_, s)
        for i in range(5):
            x = (300 + i * 90 + T * 70) % (W + 200) - 100
            y = 160 + math.sin(i * 2.3) * 40 + math.sin(T * 2 + i) * 8
            fl = math.sin(T * 14 + i) * 10
            pth = skia.Path(); pth.moveTo(x - 16, y - fl); pth.quadTo(x - 8, y - 6, x, y); pth.quadTo(x + 8, y - 6, x + 16, y - fl)
            cv.drawPath(pth, P(INK, stroke=3))
        cam.layer(0.3)
        hill = smooth([(-300, 620), (200, 520), (520, 560), (820, 480), (1150, 540), (1480, 470), (1800, 530), (2300, 500)])
        hill.lineTo(2300, 1300); hill.lineTo(-300, 1300); hill.close()
        fillstroke(cv, hill, lin(0, 470, 0, 760, [(183, 196, 150), (160, 176, 128)]), 4)
        for i in range(24):
            _tree(cv, -120 + i * 95, 590 - 40 * math.sin(i * 0.9) ** 2, 0.55, (130, 152, 108), (112, 136, 94))
        cam.layer(0.55)
        hill2 = smooth([(-300, 700), (300, 640), (700, 680), (1100, 620), (1500, 670), (2300, 640)])
        hill2.lineTo(2300, 1300); hill2.lineTo(-300, 1300); hill2.close()
        fillstroke(cv, hill2, lin(0, 620, 0, 800, [(150, 168, 118), (128, 148, 100)]), 4)
        cam.layer(0.75)
        tx = 1150
        if relogio:
            fillstroke(cv, poly([(tx, 260), (tx + 150, 260), (tx + 150, 770), (tx, 770)]), lin(tx, 0, tx + 150, 0, [(236, 226, 200), (206, 192, 162)]), 5)
            fillstroke(cv, poly([(tx - 18, 262), (tx + 75, 80), (tx + 168, 262)]), lin(0, 80, 0, 262, [(110, 140, 118), (74, 104, 86)]), 5)
            cv.drawCircle(tx + 75, 330, 40, P((250, 246, 235))); cv.drawCircle(tx + 75, 330, 40, P(INK, stroke=5))
            cv.drawLine(tx + 75, 330, tx + 75 + 26 * math.cos(T * 2), 330 + 26 * math.sin(T * 2), P(INK, stroke=4))
            cv.drawLine(tx + 75, 330, tx + 75 + 16 * math.cos(T * 0.3), 330 + 16 * math.sin(T * 0.3), P(INK, stroke=5))
        specs = [(-180, 200, 280, (232, 214, 180), (120, 58, 42)), (40, 220, 300, (244, 235, 214), (168, 67, 47)), (280, 190, 240, (238, 220, 190), (140, 60, 40)),
                 (490, 230, 330, (244, 235, 214), (176, 82, 52)), (760, 200, 270, (232, 214, 180), (120, 58, 42)),
                 (1330, 220, 290, (244, 235, 214), (168, 67, 47)), (1580, 210, 320, (238, 220, 190), (140, 60, 40)),
                 (1810, 200, 260, (232, 214, 180), (120, 58, 42))]
        for i, (x, w, h, wall, roof) in enumerate(specs):
            _house(cv, x, 770, w, h, wall, roof, i, T)
        if placa:
            sx, sy = 800, 560
            cv.drawLine(sx, sy - 40, sx + 120, sy - 40, P(INK, stroke=6))
            cv.save(); cv.translate(sx + 60, sy - 40); cv.rotate(math.sin(T * 2.2) * 3)
            cv.drawLine(-45, 0, -45, 22, P(INK, stroke=3)); cv.drawLine(45, 0, 45, 22, P(INK, stroke=3))
            rect(cv, -95, 22, 95, 80, (230, 196, 120), 4, 8)
            text(cv, placa, 0, 63, TF_ANTON, fit_size(placa, 170, 34), INK)
            cv.restore()
        cam.layer(0.9)
        cv.drawPath(poly([(-300, 770), (2300, 770), (2300, 1400), (-300, 1400)]), P(shader=lin(0, 770, 0, 1080, [(196, 178, 140), (170, 150, 112)])))
        cv.drawLine(-300, 770, 2300, 770, P(INK, stroke=5))
        r = random.Random(4)
        yy, row = 785, 0
        while yy < 1300:
            hgt = 16 + row * 6
            xx = -300 + (row % 2) * 30
            while xx < 2300:
                wdt = r.uniform(50, 80) * (1 + row * 0.25)
                sh_ = r.randint(-12, 12)
                R = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(xx, yy, wdt - 6, hgt - 5), 8, 8)
                cv.drawRRect(R, P((188 + sh_, 170 + sh_, 134 + sh_))); cv.drawRRect(R, P((120, 104, 80), 200, stroke=2))
                xx += wdt
            yy += hgt; row += 1
        if pessoas:
            _townsperson(cv, 420, 1010, 1.9, (96, 104, 120), (50, 46, 44), 1, T, 0)
            _townsperson(cv, 790, 1015, 1.9, (140, 100, 78), (70, 50, 40), -1, T, 1.5)
        if interrog:
            question_marks(cv, lt, [(605, 520, '?!'), (400, 480, '?'), (800, 490, '?')])
        char_track(cv, lt, track, pers_x, 1040, 720)
        cam.layer(1.3)
        for i in range(5):
            x = -60 + i * 60
            rect(cv, x, 880 + (i % 2) * 20, x + 34, 1120, (140, 100, 66), 4, 6)
        for k in range(6):
            cv.drawCircle(1850 + k * 30 - 60, 1060 - (k % 3) * 30, 70, P((92, 120, 74), 255, blur=5))
        particles(cv, T, 40, 3)
    return f


# ================================================================ 2. OFICINA / FÁBRICA ARTESANAL
def oficina(objeto='tenis', quadro='1924', pers=None, pers_x=1470, obj_kw=None, interrog=True):
    """oficina de madeira com janela, prateleiras, luminária e o produto na bancada"""
    track = _pers(pers, 'pose_lupa')
    obj_kw = obj_kw or {}

    def f(cv, cam, lt, d, T):
        cam.layer(0.3)
        cv.drawRect(skia.Rect.MakeLTRB(-300, -300, W + 300, H + 300), P((120, 86, 56)))
        r = random.Random(8)
        for i in range(-4, 27):
            x = i * 90
            cv.drawRect(skia.Rect.MakeXYWH(x, -300, 90, 1700), P(shader=lin(x, 0, x + 90, 0, [(136, 98, 64), (118, 84, 54)])))
            cv.drawLine(x, -300, x, 1400, P((70, 50, 34), stroke=4))
            for k in range(4):
                gy = r.uniform(-100, 1100)
                cv.drawPath(smooth([(x + 20, gy), (x + 35, gy + 60), (x + 25, gy + 140)]), P((100, 70, 46), 160, stroke=2))
        wx, wy = 220, 120
        rect(cv, wx, wy, wx + 300, wy + 240, lin(0, wy, 0, wy + 240, [(255, 240, 200), (250, 214, 150)]), 8)
        cv.drawLine(wx + 150, wy, wx + 150, wy + 240, P(INK, stroke=6)); cv.drawLine(wx, wy + 120, wx + 300, wy + 120, P(INK, stroke=6))
        rect(cv, 1000, 250, 1900, 275, (92, 62, 40), 4)
        for i in range(8):
            x = 1040 + i * 105
            pth = smooth([(x, 250), (x, 190), (x + 20, 170), (x + 50, 168), (x + 60, 200), (x + 85, 225), (x + 88, 250)]); pth.close()
            fillstroke(cv, pth, (200, 160, 110) if i % 2 else (176, 134, 88), 3)
        rect(cv, 1000, 420, 1900, 445, (92, 62, 40), 4)
        for i in range(5):
            x = 1050 + i * 170
            fillstroke(cv, smooth([(x, 420), (x, 370), (x + 40, 355), (x + 80, 375), (x + 130, 395), (x + 135, 420)], True), (90 + i * 10, 60, 40), 3)
        if quadro:
            rect(cv, 700, 140, 920, 300, (242, 232, 206), 10)
            text(cv, quadro, 810, 240, TF_ANTON, fit_size(quadro, 180, 70), INK)
        cam.layer(0.45)
        cv.drawPath(poly([(wx + 10, wy + 10), (wx + 300, wy + 10), (1300, 1080), (500, 1080)]), P((255, 236, 180), 50, blur=20))
        particles(cv, T, 50, 5, (255, 240, 200), 170, 1.5, 4, (10, 30), area=(300, 150, 1250, 1050))
        cam.layer(0.8)
        cv.save(); cv.translate(980, -40); cv.rotate(math.sin(T * 2.4) * 6)
        cv.drawLine(0, 0, 0, 200, P(INK, stroke=4))
        fillstroke(cv, poly([(-60, 260), (60, 260), (28, 200), (-28, 200)]), (60, 90, 80), 4)
        cv.drawPath(poly([(-60, 262), (60, 262), (420, 1300), (-420, 1300)]), P((255, 230, 160), 40, blur=30))
        cv.drawCircle(0, 262, 22, P((255, 240, 190)))
        cv.restore()
        cv.drawPath(poly([(-300, 700), (2300, 700), (2300, 760), (-300, 760)]), P(shader=lin(0, 700, 0, 760, [(176, 124, 76), (150, 100, 60)])))
        cv.drawRect(skia.Rect.MakeLTRB(-300, 760, 2300, 1400), P(shader=lin(0, 760, 0, 1080, [(120, 80, 48), (80, 54, 34)])))
        cv.drawLine(-300, 700, 2300, 700, P(INK, stroke=5)); cv.drawLine(-300, 760, 2300, 760, P(INK, stroke=5))
        cv.save(); cv.translate(170, 690); cv.rotate(-12)
        rect(cv, 0, -12, 200, 12, (150, 104, 60), 4, 8); rect(cv, 190, -40, 240, 40, (110, 110, 118), 4)
        cv.restore()
        cv.drawCircle(1180, 668, 34, P((214, 80, 70))); cv.drawCircle(1180, 668, 34, P(INK, stroke=4))
        p = ease_back(lt / 0.3)
        cv.drawOval(skia.Rect.MakeLTRB(400, 690, 1020, 730), P((0, 0, 0), 80, blur=12))
        fn = OBJETOS.get(objeto, obj_tenis)
        y = {'tenis': 600, 'garrafa': 440, 'caixa': 560, 'biscoito': 640}.get(objeto, 600)
        fn(cv, 720, y - (1 - p) * 120, (0.6 + 0.4 * p) * {'garrafa': 0.85}.get(objeto, 1.0), -0.06 + math.sin(T * 5) * 0.02, **obj_kw)
        if interrog:
            question_marks(cv, lt, [(400, 500, '?'), (1060, 380, '?'), (700, 300, '?')], t0=0.25, size=130)
        char_track(cv, lt, track, pers_x, 1050, 780)
    return f


# ================================================================ 3. DOSSIÊ (mural de investigação)
def _photo(cv, cx, cy, ang, label, lt, t0, sil=(64, 50, 38), tom=((176, 152, 116), (130, 108, 80))):
    p = ease_back((lt - t0) / 0.3)
    if p <= 0.01:
        return
    cv.save(); cv.translate(cx, cy); cv.rotate(ang); cv.scale(p, p)
    drop(cv, poly([(-190, -230), (190, -230), (190, 230), (-190, 230)]))
    cv.drawRect(skia.Rect.MakeLTRB(-190, -230, 190, 230), P((248, 244, 234)))
    inner = skia.Rect.MakeLTRB(-166, -206, 166, 130)
    cv.drawRect(inner, P(shader=lin(0, -206, 0, 130, list(tom))))
    cv.save(); cv.clipRect(inner)
    cv.drawCircle(0, -100, 62, P(sil))
    cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-110, -30, 110, 150), 70, 70), P(sil))
    cv.restore()
    cv.drawRect(inner, P((90, 70, 50), 160, stroke=2))
    text(cv, label, 0, 200, TF_TYPE, fit_size(label, 330, 46, TF_TYPE), INK)
    for sx, rot in ((-120, -20), (120, 18)):
        cv.save(); cv.translate(sx, -230); cv.rotate(rot)
        cv.drawRect(skia.Rect.MakeLTRB(-50, -16, 50, 16), P((240, 228, 190), 190)); cv.restore()
    cv.restore()


def _clipping(cv, cx, cy, ang, head, lines=5, w=420, h=300):
    cv.save(); cv.translate(cx, cy); cv.rotate(ang)
    r = random.Random(int(cx) + len(head))
    e = [(-w / 2 + w * i / 20, -h / 2 + r.uniform(-4, 4)) for i in range(21)]
    e += [(w / 2 + r.uniform(-4, 4), -h / 2 + h * i / 20) for i in range(21)]
    e += [(w / 2 - w * i / 20, h / 2 + r.uniform(-4, 4)) for i in range(21)]
    e += [(-w / 2 + r.uniform(-4, 4), h / 2 - h * i / 20) for i in range(21)]
    pth = poly(e)
    drop(cv, pth, 8, 90)
    cv.drawPath(pth, P((236, 230, 212)))
    text(cv, head, 0, -h / 2 + 62, TF_ANTON, fit_size(head, w - 40, 50), (40, 36, 32))
    cv.drawLine(-w / 2 + 20, -h / 2 + 80, w / 2 - 20, -h / 2 + 80, P((40, 36, 32), stroke=3))
    for c in range(2):
        for k in range(lines):
            x0 = -w / 2 + 22 + c * (w / 2 - 10)
            ln = (w / 2 - 44) * (0.6 + 0.4 * ((k * 7 + c) % 5) / 4)
            cv.drawLine(x0, -h / 2 + 105 + k * 20, x0 + ln, -h / 2 + 105 + k * 20, P((120, 114, 104), stroke=7, cap_round=False))
    cv.restore()


def _sticky(cv, cx, cy, ang, txt, c=(255, 226, 110)):
    cv.save(); cv.translate(cx, cy); cv.rotate(ang)
    pth = poly([(-95, -95), (95, -95), (95, 95), (-95, 95)])
    drop(cv, pth, 8, 80)
    cv.drawPath(pth, P(shader=lin(0, -95, 0, 95, [c, shade(c, -25)])))
    for i, line in enumerate(txt.split('\n')):
        text(cv, line, 0, -10 + i * 50, TF_HAND, fit_size(line, 170, 44, TF_HAND), (40, 40, 90))
    cv.restore()


_CORK = {}


def _cork():
    if 'c' not in _CORK:
        _CORK['c'] = texture((176, 130, 84), amp=10, scale=3, seed=5, fine=4, spots=0.012)
    return _CORK['c']


def dossie(titulo='ARQUIVO Nº 01', fotos=('PESSOA A', 'PESSOA B'), carimbo=None, t_carimbo=0.8, fio=True,
           recortes=(('MANCHETE!', 330, 830, 3), ('NOTÍCIA', 1620, 820, -4)), bilhetes=(('quem?', 230, 260, -6),),
           rosto=('rosto_desconfiado', 'rosto_bravo'), rosto_t=None, pers=None, pers_x=None):
    """mural de cortiça com fotos (silhuetas, rótulo), fio vermelho, recortes, bilhetes, carimbo e rosto do narrador.
    fotos: 1 a 3 rótulos. rosto: (antes, depois do carimbo) ou None. rosto=('falando',) usa o rosto sincronizado."""
    track = _pers(pers, None)

    def f(cv, cam, lt, d, T):
        cam.layer(0.6)
        cv.drawImageRect(_cork(), skia.Rect.MakeLTRB(-200, -200, W + 200, H + 200), SAMP)
        cv.drawRect(skia.Rect.MakeLTRB(-200, -200, W + 200, H + 200), P(shader=rad(700, 300, 1500, [(255, 230, 170, 60), (0, 0, 0, 0), (0, 0, 0, 120)], [0, 0.5, 1])))
        fr = 40
        for (a_, b_, c_, d_) in [(-200, -200, W + 200, fr), (-200, H - fr, W + 200, H + 200), (-200, -200, fr, H + 200), (W - fr, -200, W + 200, H + 200)]:
            cv.drawRect(skia.Rect.MakeLTRB(a_, b_, c_, d_), P(shader=lin(0, 0, 40, 40, [(120, 80, 46), (92, 60, 34)])))
        cv.drawRect(skia.Rect.MakeLTRB(fr, fr, W - fr, H - fr), P(INK, stroke=6))
        cam.layer(0.8)
        for head, x, y, ang in recortes:
            _clipping(cv, x, y, ang, head)
        for i, (txt, x, y, ang) in enumerate(bilhetes):
            _sticky(cv, x, y, ang, txt, [(255, 226, 110), (170, 225, 245), (250, 180, 200)][i % 3])
        card = poly([(560, 70), (1360, 70), (1360, 150), (560, 150)])
        drop(cv, card, 6, 80)
        cv.drawPath(card, P((246, 240, 226)))
        text(cv, titulo, 960, 124, TF_TYPE, fit_size(titulo, 760, 40, TF_TYPE), INK)
        pin(cv, 960, 78, (60, 110, 160))
        cam.layer(1.0)
        n = len(fotos)
        xs = {1: [960], 2: [620, 1300], 3: [440, 960, 1480]}[min(3, max(1, n))]
        angs = [4, -5, 3]
        tops = []
        for i, (lab, x) in enumerate(zip(fotos, xs)):
            _photo(cv, x, 470, angs[i], lab, lt, 0.15 * i)
            tops.append((x + (-10 if i == 0 else 10), 250 - (2 if i else 0)))
        if fio and n >= 2:
            for i in range(n - 1):
                red_string(cv, tops[i], tops[i + 1], lt, 0.3 + 0.2 * i, 0.5, 70, carimbo and t_carimbo)
        for p_ in tops:
            pin(cv, *p_)
        if carimbo:
            stamp(cv, 960, 590, carimbo, lt, t_carimbo)
        if rosto:
            if rosto[0] == 'falando':
                face_circle(cv, 1560, 300, 135, lt, 0.2)
            else:
                rt = t_carimbo if rosto_t is None else rosto_t
                nm = rosto[1] if (len(rosto) > 1 and lt >= rt) else rosto[0]
                face_circle(cv, 1560, 300, 135, lt, rt if (len(rosto) > 1 and lt >= rt) else 0.2, name=nm)
        char_track(cv, lt, track, pers_x or 1600, 1070, 640)
        cv.drawRect(skia.Rect.MakeLTRB(-200, -200, W + 200, H + 200), P(shader=lin(0, 0, W, H, [(255, 220, 150, 40), (0, 0, 0, 0)])))
    return f


# ================================================================ 4. MAPA
def mapa(nome='CIDADE', dividir_em=None, lados=('LADO A', 'LADO B'), rio=True, pers=None, pers_x=1580, marcadores=(), seed=21):
    """mapa ilustrado antigo. dividir_em = tempo local em que a cidade racha ao meio (pontes quebram).
    marcadores: [(x, y, 'rótulo', t)] alfinetes que caem no mapa."""
    track = _pers(pers, 'pose_pensando')
    rnd = random.Random(seed)
    houses, trees_, fields = [], [], []
    for side in (0, 1):
        x0, x1 = (-160, 820) if side == 0 else (1110, 2080)
        for gx in range(x0, x1, 105):
            for gy in range(120, 1000, 100):
                v = rnd.random()
                if v < 0.6:
                    houses.append((side, gx + rnd.uniform(-8, 8), gy + rnd.uniform(-8, 8), rnd.randint(55, 80), rnd.randint(42, 62),
                                   rnd.choice([(168, 67, 47), (140, 60, 40), (120, 80, 60)])))
                elif v < 0.8:
                    for k in range(3):
                        trees_.append((side, gx + 20 + rnd.uniform(-20, 40), gy + 20 + rnd.uniform(-20, 30), rnd.uniform(16, 24)))
                else:
                    fields.append((side, gx, gy, rnd.choice([(196, 200, 140), (210, 190, 130)])))

    def rx(y):
        return 900 + math.sin(y / 150) * 45

    def side_draw(cv, side, tint):
        for s, gx, gy, c in fields:
            if s != side:
                continue
            R = skia.Rect.MakeXYWH(gx, gy, 90, 80)
            cv.drawRect(R, P(c)); cv.save(); cv.clipRect(R)
            for k in range(-6, 12):
                cv.drawLine(gx + k * 12, gy, gx + k * 12 + 60, gy + 80, P(shade(c, -30), stroke=3))
            cv.restore(); cv.drawRect(R, P(INK, stroke=3))
        for y in (140, 360, 580, 800):
            x0, x1 = (-200, 860) if side == 0 else (1060, 2120)
            cv.drawLine(x0, y, x1, y, P((214, 196, 156), stroke=16)); cv.drawLine(x0, y, x1, y, P((150, 130, 100), stroke=2))
        for s, gx, gy, w, h, c in houses:
            if s != side:
                continue
            cv.drawRect(skia.Rect.MakeXYWH(gx + 6, gy + 8, w, h), P((0, 0, 0), 60, blur=4))
            cv.drawRect(skia.Rect.MakeXYWH(gx, gy, w, h / 2), P(shade(c, 20)))
            cv.drawRect(skia.Rect.MakeXYWH(gx, gy + h / 2, w, h / 2), P(shade(c, -35)))
            cv.drawLine(gx, gy + h / 2, gx + w, gy + h / 2, P(INK, stroke=3))
            cv.drawRect(skia.Rect.MakeXYWH(gx, gy, w, h), P(INK, stroke=3))
        for s, x, y, rr in trees_:
            if s != side:
                continue
            cv.drawCircle(x + 4, y + 6, rr, P((0, 0, 0), 60, blur=3))
            cv.drawCircle(x, y, rr, P(shader=rad(x - 5, y - 5, rr * 1.3, [(140, 170, 110), (90, 120, 74)])))
            cv.drawCircle(x, y, rr, P(INK, stroke=2.5))
        if tint > 0:
            c = NAVY if side == 0 else RED
            x0, x1 = (-300, 900) if side == 0 else (1020, 2300)
            cv.drawRect(skia.Rect.MakeLTRB(x0, -300, x1, 1400), P(c, int(80 * tint)))

    def f(cv, cam, lt, d, T):
        cam.layer(0.7)
        cv.drawImageRect(texture(PAPER, seed=2), skia.Rect.MakeLTRB(-250, -250, W + 250, H + 250), SAMP)
        cv.drawRect(skia.Rect.MakeLTRB(-250, -250, W + 250, H + 250), P(shader=rad(960, 540, 1300, [(0, 0, 0, 0), (120, 90, 40, 90)], [0.5, 1])))
        cam.layer(1.0)
        split = ease_out((lt - dividir_em) / 0.35) if (dividir_em is not None and lt >= dividir_em) else 0
        gap = 100 * split
        lp = [(rx(y), y) for y in range(-300, 1400, 25)]
        rp = [(x + 140, y) for x, y in lp]
        if rio:
            cv.drawPath(poly(lp + rp[::-1]), P(shader=lin(880, 0, 1060, 0, [(110, 150, 190), (150, 190, 220), (110, 150, 190)])))
            for i in range(16):
                yy = (i * 95 + T * 90) % 1500 - 200
                xx = rx(yy) + 30 + (i % 3) * 30
                cv.drawLine(xx, yy, xx + 26, yy, P((235, 245, 252), 200, stroke=4))
        for side in (0, 1):
            cv.save()
            clip = poly([(-400, -400)] + lp + [(-400, 1500)]) if side == 0 else poly([(2400, -400)] + rp + [(2400, 1500)])
            cv.translate(-gap if side == 0 else gap, 0)
            cv.clipPath(clip, skia.ClipOp.kIntersect, True)
            side_draw(cv, side, split)
            cv.restore()
            edge = [(x - gap, y) for x, y in lp] if side == 0 else [(x + gap, y) for x, y in rp]
            if split > 0:
                cv.drawPath(poly([(x + random.Random(i * 3 + side).uniform(-14, 14), y) for i, (x, y) in enumerate(edge)], False), P(INK, stroke=9))
            else:
                cv.drawPath(poly(edge, False), P(INK, stroke=5))
        for by in (360, 800):
            bx = rx(by)
            if split <= 0:
                rect(cv, bx - 30, by - 22, bx + 170, by + 22, (180, 150, 110), 4)
                for k in range(8):
                    cv.drawLine(bx - 20 + k * 25, by - 22, bx - 20 + k * 25, by + 22, P((120, 96, 70), stroke=3))
            else:
                for half, sg in ((0, -1), (1, 1)):
                    cv.save()
                    px = bx - 30 + gap * sg if half == 0 else bx + 170 + gap * sg
                    cv.translate(px, by); cv.rotate(-25 * split if half == 0 else 25 * split)
                    if half == 0:
                        rect(cv, 0, -22, 90, 22, (180, 150, 110), 4)
                    else:
                        rect(cv, -90, -22, 0, 22, (180, 150, 110), 4)
                    cv.restore()
        if split > 0:
            r = random.Random(int(T * 30))
            u = (lt - dividir_em) * 2
            for i in range(30):
                y = (i * 37) % 1080
                x = rx(y) + 70 + r.uniform(-80, 80) * (1 + u * 3)
                cv.drawRect(skia.Rect.MakeXYWH(x, y + u * 200, 10, 10), P((130, 110, 80), int(255 * max(0, 1 - u))))
        for (mx, my, lab, mt) in marcadores:
            if lt >= mt:
                q = ease_out((lt - mt) / 0.25)
                yy = my - (1 - q) * 300
                cv.drawCircle(mx, my + 8, 16 * q, P((0, 0, 0), 80, blur=4))
                fillstroke(cv, smooth([(mx, yy), (mx - 30, yy - 50), (mx - 28, yy - 80), (mx, yy - 98), (mx + 28, yy - 80), (mx + 30, yy - 50), (mx, yy)], True), RED, 5)
                cv.drawCircle(mx, yy - 68, 12, P(WHITE))
                if q >= 1:
                    w = text_width(lab, 40) + 30
                    rect(cv, mx - w / 2, yy - 170, mx + w / 2, yy - 115, (246, 238, 216), 4, 10)
                    text(cv, lab, mx, yy - 128, TF_ANTON, 40, INK)
        cam.layer(0.85)
        cv.drawCircle(170, 200, 80, P((246, 238, 216))); cv.drawCircle(170, 200, 80, P(INK, stroke=4))
        cv.save(); cv.translate(170, 200); cv.rotate(math.sin(T * 1.5) * 4)
        for k in range(4):
            cv.drawPath(poly([(0, -76), (13, 0), (0, 13), (-13, 0)]), P(RED if k == 0 else INK)); cv.rotate(90)
        cv.restore()
        text(cv, 'N', 170, 108, TF_ANTON, 40, INK)
        rect(cv, 60, 850, 600, 950, (246, 238, 216), 5, 14)
        text(cv, nome, 330, 918, TF_ANTON, fit_size(nome, 500, 56), INK)
        if split > 0:
            q = ease_back((lt - dividir_em - 0.1) / 0.25)
            if q > 0.02:
                for lab, x, c in ((lados[0], 470 - gap, NAVY), (lados[1], 1450 + gap, RED)):
                    sz = fit_size(lab, 520, 64) * q
                    w = text_width(lab, sz)
                    rect(cv, x - w / 2 - 24, 40, x + w / 2 + 24, 40 + 90 * q, c, 5, 16)
                    text(cv, lab, x, 40 + 70 * q, TF_ANTON, sz, WHITE)
        cam.layer(1.0)
        char_track(cv, lt, track, pers_x, 1060, 660)
    return f


# ================================================================ 5. VERSUS
def versus(a='EMPRESA A', b='EMPRESA B', t_a=0.3, t_b=1.0, cores=(NAVY, RED), pers=None, pers_x=960, centro='VS'):
    """tela dividida com raios, retícula e os dois nomes entrando com batida"""
    track = _pers(pers, None) or [(0.0, 'pose_explicando'), (t_a, 'pose_apontando_esq'), (t_b, 'pose_apontando_dir')]

    def f(cv, cam, lt, d, T):
        off = 60 * math.sin(T * 1.5)
        cam.layer(0.4)
        c1, c2 = cores
        cv.drawRect(skia.Rect.MakeLTRB(-300, -300, W + 300, H + 300), P(shader=lin(0, 0, 0, H, [shade(c1, 8), shade(c1, -12)])))
        cv.drawPath(poly([(1040 + off, -300), (W + 300, -300), (W + 300, H + 300), (850 + off, H + 300)]), P(shader=lin(0, 0, 0, H, [shade(c2, 20), shade(c2, -40)])))
        cx, cy = 960 + off * 0.5, 300
        cv.save(); cv.translate(cx, cy); cv.rotate(T * 10)
        for k in range(16):
            cv.drawPath(poly([(0, 0), (1700, -110), (1700, 110)]), P(WHITE, 22)); cv.rotate(22.5)
        cv.restore()
        for i in range(-2, 36):
            for j in range(-2, 21):
                x, y = i * 60 + (j % 2) * 30, j * 60
                cv.drawCircle(x, y, 2 + 9 * math.hypot(x - cx, y - cy) / 1100, P((0, 0, 0), 40))
        cam.layer(0.8)
        edge = poly([(1040 + off, -300), (1056 + off, -300), (866 + off, H + 300), (850 + off, H + 300)])
        cv.drawPath(edge, P((255, 230, 150), blur=6)); cv.drawPath(edge, P((255, 250, 230)))
        for i in range(14):
            y = (i * 83 + T * 900) % (H + 200) - 100
            x = (i * 211) % W
            cv.drawLine(x, y, x - 120, y + 240, P(WHITE, 50, stroke=4))
        cam.layer(1.0)
        star = [(cx + (200 if i % 2 == 0 else 130) * math.cos(T * 0.8 + i * math.pi / 14), cy + (200 if i % 2 == 0 else 130) * math.sin(T * 0.8 + i * math.pi / 14)) for i in range(28)]
        sp = poly(star)
        drop(cv, sp, 8, 110)
        fillstroke(cv, sp, rad(cx, cy, 200, [(255, 240, 150), (255, 196, 40)]), 7)
        text(cv, centro, cx, cy + 50, TF_ANTON, fit_size(centro, 220, 140), WHITE, stroke=14)
        for nm, x, t1 in ((a, 470, t_a), (b, 1460, t_b)):
            if lt >= t1:
                q = ease_out((lt - t1) / 0.16)
                s = fit_size(nm, 760, 210) * (2 - q)
                text(cv, nm, x + 10, 394, TF_ANTON, s, (0, 0, 0), a=120)
                text(cv, nm, x, 380, TF_ANTON, s, WHITE, stroke=16)
                sparks(cv, x, 300, lt, t1, seed=int(x))
        char_track(cv, lt, track, pers_x, 1110, 620)
        particles(cv, T, 30, 9, WHITE, 120)
    return f


# ================================================================ 6. NÚMERO GIGANTE + GRÁFICO
def numero(valor=1000000, prefixo='R$ ', sufixo='', legenda='', tendencia='cai', fundo=(20, 36, 62), dur_contagem=1.0,
           formato='{:,.0f}', pers=None, pers_x=1600, t_impacto=None, decimais=0):
    """contador animado gigante (dinheiro, ano, %), linha de gráfico subindo/caindo, moedas e grade.
    tendencia: 'sobe', 'cai' ou None."""
    track = _pers(pers, 'pose_dinheiro' if tendencia == 'sobe' else 'pose_chocado')

    def fmt(v):
        s = formato.format(v)
        return s.replace(',', 'X').replace('.', ',').replace('X', '.')

    def f(cv, cam, lt, d, T):
        cam.layer(0.3)
        cv.drawRect(skia.Rect.MakeLTRB(-300, -300, W + 300, H + 300), P(shader=lin(0, 0, 0, H, [shade(fundo, 15), shade(fundo, -15)])))
        for x in range(-300, W + 300, 80):
            cv.drawLine(x, -300, x, H + 300, P(WHITE, 18, stroke=2))
        for y in range(-300, H + 300, 80):
            cv.drawLine(-300, y, W + 300, y, P(WHITE, 18, stroke=2))
        cam.layer(0.6)
        if tendencia:
            pts = []
            r = random.Random(3)
            k = ease_io(lt / max(0.6, d * 0.8))
            n = 24
            for i in range(int(n * k) + 1):
                x = 120 + i * (W - 240) / n
                base = 820 - i * 22 if tendencia == 'sobe' else 300 + i * 22
                pts.append((x, base + r.uniform(-50, 50)))
            if len(pts) > 1:
                c = GREEN if tendencia == 'sobe' else RED
                area = poly(pts + [(pts[-1][0], 1100), (pts[0][0], 1100)])
                cv.drawPath(area, P(c, 50))
                cv.drawPath(poly(pts, False), P(c, stroke=10))
                cv.drawCircle(*pts[-1], 14, P(c)); cv.drawCircle(*pts[-1], 14, P(WHITE, stroke=4))
        cam.layer(1.0)
        u = ease_out(lt / dur_contagem)
        v = valor * u
        s = prefixo + fmt(round(v, decimais) if decimais else v) + sufixo
        size = fit_size(prefixo + fmt(valor) + sufixo, 1500, 230)
        p = ease_back(lt / 0.25)
        rect(cv, 960 - 820, 420 - 175, 960 + 820, 420 + 95, shade(fundo, -25), 0, 30)
        text(cv, s, 966, 488, TF_ANTON, size * p, (0, 0, 0), a=120)
        text(cv, s, 960, 480, TF_ANTON, size * p, YEL if tendencia != 'cai' else WHITE, stroke=16)
        if legenda:
            pop_text(cv, legenda, 960, 640, lt, 0.25, fit_size(legenda, 1400, 76), WHITE, 8)
        if t_impacto is not None:
            sparks(cv, 960, 420, lt, t_impacto, 30)
        if tendencia == 'sobe':
            for i in range(10):
                ph = (T * 0.6 + i / 10) % 1
                x = 100 + (i * 197) % 1700
                cv.drawCircle(x, -60 + ph * 1300, 26, P((255, 205, 60))); cv.drawCircle(x, -60 + ph * 1300, 26, P(INK, stroke=4))
                text(cv, '$', x, -60 + ph * 1300 + 12, TF_ANTON, 34, (150, 100, 20))
        char_track(cv, lt, track, pers_x, 1070, 600)
    return f


# ================================================================ 7. LINHA DO TEMPO
def linha_tempo(marcos=(('1924', 'Fundação'), ('1948', 'A briga'), ('1950', 'Duas marcas')), t_passo=0.6, pers='', pers_x=None, destaque=None):
    """linha do tempo horizontal; cada marco aparece a cada t_passo s. destaque = índice com carimbo vermelho"""
    track = _pers(pers or None, None) if pers != '' else []
    n = len(marcos)

    def f(cv, cam, lt, d, T):
        cam.layer(0.5)
        paper_bg(cv, seed=3)
        cam.layer(1.0)
        x0, x1, y = 160, 1760, 560
        k = ease_io(lt / (t_passo * n + 0.3))
        cv.drawLine(x0, y, x0 + (x1 - x0) * k, y, P(INK, stroke=14))
        for i, (ano, txt) in enumerate(marcos):
            x = x0 + (x1 - x0) * (i + 0.5) / n
            t0 = 0.2 + i * t_passo
            if lt < t0:
                continue
            q = ease_back((lt - t0) / 0.25)
            c = RED if destaque == i else NAVY
            cv.drawCircle(x, y, 30 * q, P(c)); cv.drawCircle(x, y, 30 * q, P(INK, stroke=6))
            up = i % 2 == 0
            yy = y - 170 if up else y + 270
            text(cv, ano, x, yy, TF_ANTON, 110 * q, c, stroke=10)
            cardw = max(260, text_width(txt, 44, TF_TYPE) + 40)
            cy = y - 120 if up else y + 70
            if q > 0.6:
                rect(cv, x - cardw / 2, cy if not up else cy - 0, x + cardw / 2, (cy + 70) if not up else cy + 70, (248, 242, 228), 4, 10)
                text(cv, txt, x, cy + 48, TF_TYPE, fit_size(txt, cardw - 30, 40, TF_TYPE), INK)
        if destaque is not None:
            x = x0 + (x1 - x0) * (destaque + 0.5) / n
            stamp(cv, x, 300 if destaque % 2 else 200, '!!!', lt, 0.2 + destaque * t_passo + 0.3, size=70)
        char_track(cv, lt, track, pers_x or 1700, 1090, 520)
    return f


# ================================================================ 8. ESCRITÓRIO / SALA DE REUNIÃO
def escritorio(quadro='LUCRO', grafico='sobe', pers=None, pers_x=1500, executivos=4, noite=False, ano=''):
    """sala de diretoria: janela com prédios, mesa longa, executivos (silhuetas), quadro com gráfico"""
    track = _pers(pers, 'pose_bracos_cruzados')

    def f(cv, cam, lt, d, T):
        cam.layer(0.2)
        sky = [(30, 40, 80), (60, 70, 120)] if noite else [(150, 200, 235), (220, 236, 245)]
        cv.drawRect(skia.Rect.MakeLTRB(-300, -300, W + 300, 700), P(shader=lin(0, 0, 0, 700, sky)))
        r = random.Random(6)
        for i in range(14):
            bw = r.randint(110, 190); bh = r.randint(250, 560)
            obj_predio(cv, -200 + i * 170, 700, bw, bh, (120, 130, 150) if noite else (180, 186, 196))
        cam.layer(0.6)
        cv.drawRect(skia.Rect.MakeLTRB(-300, -300, W + 300, 120), P((230, 222, 206)))
        for x in range(-300, W + 300, 420):
            cv.drawRect(skia.Rect.MakeLTRB(x, 120, x + 40, 700), P((70, 62, 56)))
        cv.drawRect(skia.Rect.MakeLTRB(-300, 100, W + 300, 130), P((70, 62, 56)))
        cv.drawRect(skia.Rect.MakeLTRB(-300, 700, W + 300, H + 300), P(shader=lin(0, 700, 0, 1080, [(120, 90, 66), (90, 64, 46)])))
        rect(cv, 150, 180, 620, 520, (250, 250, 246), 8, 10)
        text(cv, quadro, 385, 250, TF_ANTON, fit_size(quadro, 420, 56), INK)
        k = ease_io(lt / max(0.6, d * 0.7))
        pts = [(190 + i * 40, (470 - i * 20 if grafico == 'sobe' else 300 + i * 18) + (i % 2) * 18) for i in range(int(10 * k) + 1)]
        if len(pts) > 1:
            cv.drawPath(poly(pts, False), P(GREEN if grafico == 'sobe' else RED, stroke=8))
        if ano:
            text(cv, ano, 1750, 230, TF_ANTON, 90, WHITE, stroke=10)
        cam.layer(0.9)
        table = poly([(150, 760), (1500, 760), (1700, 900), (-50, 900)])
        drop(cv, table, 14, 90)
        fillstroke(cv, table, lin(0, 760, 0, 900, [(150, 100, 64), (110, 72, 44)]), 6)
        for i in range(executivos):
            x = 300 + i * 300
            nod = math.sin(T * 2 + i) * 6
            rect(cv, x - 75, 610 + nod, x + 75, 790, (50, 54, 66), 5, 40)
            cv.drawCircle(x, 560 + nod, 52, P((70, 66, 64))); cv.drawCircle(x, 560 + nod, 52, P(INK, stroke=5))
            cv.drawPath(poly([(x - 12, 640 + nod), (x + 12, 640 + nod), (x, 720 + nod)]), P(RED))
            rect(cv, x - 60, 770, x + 30, 790, (245, 240, 230), 3)
        char_track(cv, lt, track, pers_x, 1070, 700)
    return f


# ================================================================ 9. APRESENTADOR (rosto falando + cartões)
def apresentador(cartoes=(), humor='neutro', fundo=(246, 236, 214), lado='esq', listras=True):
    """busto grande do narrador falando (boca sincronizada) + cartões de texto que entram.
    cartoes: [(t_local, 'texto', cor)]"""
    def f(cv, cam, lt, d, T):
        cam.layer(0.3)
        cv.drawRect(skia.Rect.MakeLTRB(-300, -300, W + 300, H + 300), P(shader=rad(960, 540, 1300, [fundo, shade(fundo, -40)])))
        if listras:
            cv.save(); cv.translate(960, 540); cv.rotate(T * 4)
            for k in range(18):
                cv.drawPath(poly([(0, 0), (1600, -90), (1600, 90)]), P(WHITE, 60)); cv.rotate(20)
            cv.restore()
        cam.layer(1.0)
        cx = 560 if lado == 'esq' else 1360
        cv.drawCircle(cx, 640, 420, P(shader=rad(cx, 500, 520, [YEL, (240, 170, 60)])))
        cv.drawCircle(cx, 640, 420, P(INK, stroke=10))
        cv.save()
        clip = skia.Path(); clip.addCircle(cx, 640, 420)
        clip2 = skia.Path(); clip2.addRect(skia.Rect.MakeLTRB(cx - 600, -200, cx + 600, 640))
        u = skia.Op(clip, clip2, skia.PathOp.kUnion_PathOp)
        cv.clipPath(u, skia.ClipOp.kIntersect, True)
        face_big(cv, cx, 260, 760, lt, 0.0, humor=humor)
        cv.restore()
        tx = 1360 if lado == 'esq' else 560
        for i, c in enumerate(cartoes):
            t0, txt = c[0], c[1]
            cc = c[2] if len(c) > 2 else WHITE
            if lt < t0:
                continue
            q = ease_back((lt - t0) / 0.25)
            y = 260 + i * 170
            w = 760
            cv.save(); cv.translate(tx, y); cv.rotate((i % 2 * 2 - 1) * 2); cv.scale(q, q)
            pth = poly([(-w / 2, -60), (w / 2, -60), (w / 2, 60), (-w / 2, 60)])
            drop(cv, pth, 8, 90)
            fillstroke(cv, pth, cc, 6)
            text(cv, txt, 0, 26, TF_ANTON, fit_size(txt, w - 60, 72), INK if cc != RED and cc != NAVY else WHITE)
            cv.restore()
        particles(cv, T, 24, 11, WHITE, 120)
    return f


# ================================================================ 10. JORNAL (manchete girando)
def jornal(manchete='MANCHETE', data='1950', nome_jornal='O DIÁRIO', foto=True, pers=None, pers_x=1600, girar=True):
    """jornal que entra girando com manchete grande"""
    track = _pers(pers, None)

    def f(cv, cam, lt, d, T):
        cam.layer(0.3)
        cv.drawRect(skia.Rect.MakeLTRB(-300, -300, W + 300, H + 300), P(shader=rad(960, 540, 1200, [(70, 60, 54), (26, 22, 20)])))
        cv.save(); cv.translate(960, 540); cv.rotate(T * 8)
        for k in range(12):
            cv.drawPath(poly([(0, 0), (1600, -100), (1600, 100)]), P(WHITE, 14)); cv.rotate(30)
        cv.restore()
        cam.layer(1.0)
        p = ease_out(lt / 0.45)
        ang = (1 - p) * 720 if girar else 0
        sc = 0.2 + 0.8 * p
        cv.save(); cv.translate(900, 540); cv.rotate(ang - 4); cv.scale(sc, sc)
        pg = poly([(-560, -400), (560, -400), (560, 400), (-560, 400)])
        drop(cv, pg, 16, 140, (14, 20))
        cv.drawPath(pg, P(shader=lin(0, -400, 0, 400, [(244, 238, 222), (226, 218, 198)])))
        text(cv, nome_jornal, 0, -315, TF_ANTON, fit_size(nome_jornal, 900, 90), INK)
        cv.drawLine(-520, -290, 520, -290, P(INK, stroke=5)); cv.drawLine(-520, -275, 520, -275, P(INK, stroke=2))
        text(cv, data, -500, -245, TF_TYPE, 30, INK, align='l')
        text(cv, manchete, 0, -130, TF_ANTON, fit_size(manchete, 1020, 140), INK)
        if foto:
            cv.drawRect(skia.Rect.MakeLTRB(-520, -60, -40, 340), P(shader=lin(0, -60, 0, 340, [(150, 140, 128), (110, 100, 90)])))
            cv.drawCircle(-280, 80, 60, P((70, 64, 58))); rect(cv, -380, 150, -180, 340, (70, 64, 58), 0, 60)
        for k in range(12):
            x0 = 0 if foto else -520
            cv.drawLine(x0, -40 + k * 30, 520 - (k % 3) * 40, -40 + k * 30, P((120, 114, 104), stroke=9, cap_round=False))
        cv.restore()
        char_track(cv, lt, track, pers_x, 1070, 640)
    return f


# ================================================================ 11. PRODUTO EM DESTAQUE
def produto(objeto='garrafa', nome='', pedestal=True, fundo=(193, 39, 45), pers=None, pers_x=1550, obj_kw=None):
    """produto girando/flutuando sobre pedestal com raios (sem logotipo real)"""
    track = _pers(pers, None)
    obj_kw = obj_kw or {}

    def f(cv, cam, lt, d, T):
        cam.layer(0.3)
        cv.drawRect(skia.Rect.MakeLTRB(-300, -300, W + 300, H + 300), P(shader=rad(860, 480, 1200, [shade(fundo, 40), shade(fundo, -50)])))
        cv.save(); cv.translate(860, 480); cv.rotate(T * 12)
        for k in range(16):
            cv.drawPath(poly([(0, 0), (1600, -90), (1600, 90)]), P(WHITE, 26)); cv.rotate(22.5)
        cv.restore()
        cam.layer(1.0)
        if pedestal:
            cv.drawOval(skia.Rect.MakeLTRB(560, 780, 1160, 860), P((0, 0, 0), 90, blur=10))
            fillstroke(cv, poly([(600, 740), (1120, 740), (1080, 840), (640, 840)]), lin(0, 740, 0, 840, [(240, 236, 228), (190, 184, 174)]), 6)
            cv.drawOval(skia.Rect.MakeLTRB(600, 715, 1120, 765), P((250, 248, 242))); cv.drawOval(skia.Rect.MakeLTRB(600, 715, 1120, 765), P(INK, stroke=6))
        p = ease_back(lt / 0.35)
        fl = math.sin(T * 2.5) * 14
        fn = {'tenis': obj_tenis, 'garrafa': obj_garrafa, 'caixa': obj_caixa, 'biscoito': obj_biscoito}.get(objeto)
        ys = {'tenis': 640, 'garrafa': 470, 'caixa': 580, 'biscoito': 640}
        if fn:
            fn(cv, 860, ys.get(objeto, 560) + fl - (1 - p) * 200, (0.5 + 0.5 * p) * {'tenis': 0.9, 'garrafa': 1.0}.get(objeto, 1.1), math.sin(T * 1.5) * 0.05, **obj_kw)
        elif objeto == 'carro':
            obj_carro(cv, 860, 640 + fl, 1.3 * (0.5 + 0.5 * p), T, **obj_kw)
        if nome:
            pop_text(cv, nome, 860, 170, lt, 0.3, fit_size(nome, 1100, 120), WHITE, 12)
        particles(cv, T, 40, 13, (255, 240, 200), 160)
        char_track(cv, lt, track, pers_x, 1080, 640)
    return f


# ================================================================ 12. CIDADE MODERNA / SEDE DA EMPRESA
def sede(nome='SEDE', fabrica=False, noite=False, pers=None, pers_x=1550, dinheiro=False):
    """skyline moderna com o prédio (ou fábrica) da empresa em destaque"""
    track = _pers(pers, 'pose_apontando_esq')

    def f(cv, cam, lt, d, T):
        cam.layer(0.1)
        sky = [(24, 30, 66), (70, 60, 110)] if noite else [(120, 180, 230), (230, 236, 240)]
        cv.drawRect(skia.Rect.MakeLTRB(-300, -300, W + 300, H + 300), P(shader=lin(0, 0, 0, 800, sky)))
        if noite:
            r = random.Random(1)
            for i in range(80):
                cv.drawCircle(r.uniform(-300, 2200), r.uniform(-200, 500), r.uniform(1, 3), P(WHITE, int(150 + 100 * math.sin(T * 3 + i))))
        else:
            for i, (cx_, cy_, s) in enumerate([(200, 170, 1.0), (900, 120, 0.8), (1650, 180, 1.0)]):
                _cloud(cv, (cx_ + T * 20) % (W + 300) - 150, cy_, s)
        cam.layer(0.35)
        r = random.Random(9)
        for i in range(18):
            obj_predio(cv, -260 + i * 140, 820, r.randint(100, 150), r.randint(200, 480), (110, 120, 145) if noite else (170, 180, 196))
        cam.layer(0.8)
        if fabrica:
            obj_fabrica(cv, 520, 860, 700, 300, T)
            rect(cv, 640, 470, 1100, 540, (246, 238, 216), 5, 12)
            text(cv, nome, 870, 525, TF_ANTON, fit_size(nome, 420, 56), INK)
        else:
            obj_predio(cv, 700, 860, 300, 620, (220, 214, 200), nome=nome)
        cv.drawRect(skia.Rect.MakeLTRB(-300, 860, W + 300, H + 300), P(shader=lin(0, 860, 0, 1080, [(90, 96, 104), (60, 64, 70)])))
        for i in range(-3, 30):
            x = (i * 120 - T * 300) % 2400 - 300
            cv.drawLine(x, 960, x + 60, 960, P((240, 220, 120), stroke=8))
        obj_carro(cv, (T * 380) % 2600 - 400, 940, 0.55, T, (60, 110, 170))
        if dinheiro:
            for i in range(14):
                ph = (T * 0.5 + i / 14) % 1
                x = 100 + (i * 157) % 1800
                cv.save(); cv.translate(x + math.sin(T * 3 + i) * 30, -80 + ph * 1300); cv.rotate(math.sin(T * 4 + i) * 30)
                rect(cv, -60, -30, 60, 30, (120, 190, 120), 3, 4); text(cv, '$', 0, 14, TF_ANTON, 40, (40, 100, 40))
                cv.restore()
        char_track(cv, lt, track, pers_x, 1070, 680)
    return f
