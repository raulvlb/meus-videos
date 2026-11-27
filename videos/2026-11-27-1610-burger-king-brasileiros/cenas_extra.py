"""Cenas extras deste vídeo (Burger King e os brasileiros da 3G). Mesmo estilo do kit:
contorno preto, gradientes, camadas com paralaxe, algo sempre se mexendo. Nada de logotipo real."""
import math, random
import skia
from cenas import *


# ------------------------------------------------------------------ objetos
def obj_burger(cv, cx, cy, s, ang=0.0, coroa=None):
    """hambúrguer genérico. coroa = deslocamento vertical da coroa (None = sem coroa)"""
    cv.save(); cv.translate(cx, cy); cv.rotate(math.degrees(ang)); cv.scale(s, s)
    # pão de baixo
    fillstroke(cv, smooth([(-230, 60), (-225, 110), (-180, 140), (180, 140), (225, 110), (230, 60)], True),
               lin(0, 60, 0, 140, [(232, 168, 84), (196, 128, 56)]), 7)
    # carne
    fillstroke(cv, smooth([(-250, 0), (-245, 55), (-200, 75), (200, 75), (245, 55), (250, 0), (200, -18), (-200, -18)], True),
               lin(0, -18, 0, 75, [(120, 66, 40), (80, 42, 26)]), 7)
    for k in range(9):
        x = -190 + k * 47
        cv.drawLine(x, 10, x + 22, 30, P((150, 92, 60), stroke=5))
    # queijo
    fillstroke(cv, poly([(-240, -22), (240, -22), (215, 10), (150, -10), (90, 40), (40, -10), (-60, 30), (-120, -8), (-210, 18)]),
               (255, 196, 40), 6)
    # alface
    pts = [(-260 + i * 26, -40 + (12 if i % 2 else -6)) for i in range(21)]
    fillstroke(cv, poly(pts + [(260, -60), (-260, -60)]), (110, 180, 70), 6)
    # tomate
    rect(cv, -200, -78, 200, -50, (214, 60, 52), 6, 12)
    # pão de cima
    top = smooth([(-240, -70), (-230, -150), (-150, -220), (0, -245), (150, -220), (230, -150), (240, -70)]); top.close()
    fillstroke(cv, top, lin(0, -245, 0, -70, [(244, 186, 96), (210, 140, 60)]), 7)
    r = random.Random(4)
    for k in range(14):
        x, y = r.uniform(-170, 170), r.uniform(-215, -110)
        cv.save(); cv.translate(x, y); cv.rotate(r.uniform(-40, 40))
        cv.drawOval(skia.Rect.MakeLTRB(-9, -4, 9, 4), P((255, 244, 214))); cv.restore()
    cv.drawPath(smooth([(-150, -200), (-60, -228), (0, -232)]), P(WHITE, 140, stroke=10))
    if coroa is not None:
        obj_coroa(cv, 0, -300 + coroa, 1.0)
    cv.restore()


def obj_coroa(cv, cx, cy, s, ang=0.0):
    cv.save(); cv.translate(cx, cy); cv.rotate(ang); cv.scale(s, s)
    pth = poly([(-120, 40), (-130, -60), (-70, -10), (0, -90), (70, -10), (130, -60), (120, 40)])
    fillstroke(cv, pth, lin(0, -90, 0, 40, [(255, 226, 90), (220, 160, 30)]), 7)
    for x, y in ((-130, -60), (0, -90), (130, -60)):
        cv.drawCircle(x, y, 16, P((214, 60, 52))); cv.drawCircle(x, y, 16, P(INK, stroke=4))
    rect(cv, -122, 18, 122, 46, (230, 170, 40), 5, 6)
    cv.restore()


def obj_ketchup(cv, cx, cy, s, ang=0.0, txt='KETCHUP'):
    obj_garrafa(cv, cx, cy, s, ang, liq=(200, 30, 30), vidro=(220, 120, 110), rotulo=(246, 238, 216), txt='')
    cv.save(); cv.translate(cx, cy); cv.rotate(math.degrees(ang)); cv.scale(s, s)
    text(cv, txt, 0, 70, TF_ANTON, fit_size(txt, 140, 50), RED, stroke=0)
    cv.restore()


def obj_cerveja(cv, cx, cy, s, ang=0.0, txt='CERVEJA'):
    obj_garrafa(cv, cx, cy, s, ang, liq=(214, 150, 40), vidro=(140, 90, 40), rotulo=(193, 39, 45), txt=txt)


def obj_cafe(cv, cx, cy, s, ang=0.0, txt='CAFÉ', lt=0.0):
    cv.save(); cv.translate(cx, cy); cv.rotate(math.degrees(ang)); cv.scale(s, s)
    for k in range(3):
        ph = (lt * 0.6 + k / 3) % 1
        cv.drawPath(smooth([(-40 + k * 40, -170 - ph * 120), (-20 + k * 40, -210 - ph * 120), (-40 + k * 40, -250 - ph * 120)]),
                    P(WHITE, int(200 * (1 - ph)), stroke=10))
    fillstroke(cv, poly([(-130, -150), (130, -150), (100, 180), (-100, 180)]), lin(-130, 0, 130, 0, [(250, 246, 236), (214, 206, 190)]), 7)
    rect(cv, -145, -180, 145, -140, (193, 39, 45), 6, 10)
    rect(cv, -118, -20, 118, 70, (193, 39, 45), 5)
    text(cv, txt, 0, 45, TF_ANTON, fit_size(txt, 210, 56), WHITE)
    cv.restore()


def obj_jato(cv, cx, cy, s, lt=0.0):
    cv.save(); cv.translate(cx, cy); cv.scale(s, s)
    fillstroke(cv, poly([(-80, -20), (60, -20), (-120, -230), (-200, -230)]), (200, 206, 214), 6)  # asa de cima
    body = smooth([(-460, -10), (-420, -60), (-200, -80), (300, -78), (420, -50), (470, -10), (420, 30), (300, 50), (-200, 50), (-430, 30)]); body.close()
    fillstroke(cv, body, lin(0, -80, 0, 50, [(250, 250, 252), (196, 202, 212)]), 7)
    fillstroke(cv, poly([(-420, -50), (-470, -200), (-400, -200), (-330, -70)]), (193, 39, 45), 6)  # cauda
    for i in range(8):
        cv.drawCircle(-220 + i * 70, -30, 15, P((90, 130, 170))); cv.drawCircle(-220 + i * 70, -30, 15, P(INK, stroke=3))
    fillstroke(cv, poly([(360, -60), (430, -40), (440, -20), (360, -22)]), (60, 90, 130), 4)
    fillstroke(cv, poly([(-60, 10), (90, 10), (-160, 200), (-230, 200)]), (176, 184, 196), 6)  # asa de baixo
    cv.drawLine(-200, 20, 300, 20, P(RED, stroke=10, cap_round=False))
    cv.restore()


# ------------------------------------------------------------------ cenas
def lanchonete(nome='BURGER KING', pers=None, pers_x=1500, triste=False, placa=None, interrog=False, chuva=False):
    """restaurante de fast food genérico (nome escrito na fonte do canal, sem logotipo)"""
    track = pers if isinstance(pers, list) else ([(0.0, pers)] if pers else [])

    def f(cv, cam, lt, d, T):
        cam.layer(0.1)
        sky = [(120, 140, 170), (170, 180, 196)] if triste else [(110, 180, 235), (225, 238, 246)]
        cv.drawRect(skia.Rect.MakeLTRB(-300, -300, W + 300, H + 300), P(shader=lin(0, 0, 0, 800, sky)))
        for i, (cx_, cy_, s) in enumerate([(200, 150, 1.0), (900, 110, 0.8), (1650, 170, 1.1)]):
            from cenas import _cloud
            _cloud(cv, (cx_ + T * 22) % (W + 300) - 150, cy_, s)
        cam.layer(0.35)
        r = random.Random(3)
        for i in range(16):
            obj_predio(cv, -260 + i * 150, 760, r.randint(110, 150), r.randint(160, 380), (170, 176, 190))
        # palmeiras de Miami
        for px in (120, 1780):
            cv.drawPath(smooth([(px, 780), (px + 20, 600), (px + 10, 420)]), P((120, 90, 60), stroke=22))
            for k in range(6):
                a = k * math.pi / 3 + math.sin(T * 1.5 + k) * 0.08
                cv.drawPath(smooth([(px + 10, 420), (px + 10 + 90 * math.cos(a), 400 + 40 * math.sin(a) - 30),
                                    (px + 10 + 170 * math.cos(a), 430 + 90 * abs(math.sin(a)))]), P((70, 140, 70), stroke=18))
        cam.layer(0.8)
        # prédio do restaurante
        x0, x1, base = 520, 1400, 860
        fillstroke(cv, poly([(x0, 470), (x1, 470), (x1, base), (x0, base)]), lin(x0, 0, x1, 0, [(246, 232, 206), (220, 200, 170)]), 7)
        fillstroke(cv, poly([(x0 - 40, 470), (x1 + 40, 470), (x1 + 10, 400), (x0 - 10, 400)]), lin(0, 400, 0, 470, [(214, 60, 52), (170, 40, 36)]), 7)
        for i in range(5):
            wx = x0 + 40 + i * 140
            if i == 2:
                rect(cv, wx, 600, wx + 120, base, (90, 70, 56), 5)
                cv.drawLine(wx + 60, 600, wx + 60, base, P(INK, stroke=4))
                continue
            lit = (255, 230, 150) if not triste else (150, 160, 170)
            rect(cv, wx, 560, wx + 120, 760, lin(0, 560, 0, 760, [lit, shade(lit, -40)]), 5)
            cv.drawLine(wx, 600, wx + 120, 600, P(INK, stroke=3))
        # placa no telhado
        sw = max(560, text_width(nome, 92) + 280)
        sx = (x0 + x1) / 2
        bob = math.sin(T * 2) * 4
        cv.drawLine(sx - sw / 3, 400, sx - sw / 3, 330, P(INK, stroke=10)); cv.drawLine(sx + sw / 3, 400, sx + sw / 3, 330, P(INK, stroke=10))
        rect(cv, sx - sw / 2, 190 + bob, sx + sw / 2, 340 + bob, lin(0, 190, 0, 340, [(255, 220, 120), (240, 176, 50)]), 8, 40)
        obj_burger(cv, sx - sw / 2 + 80, 290 + bob, 0.28)
        flick = 1 if not triste else (1 if (int(T * 7) % 5) else 0.3)
        text(cv, nome, sx + 70, 300 + bob, TF_ANTON, fit_size(nome, sw - 260, 92), RED, stroke=8, a=int(255 * flick))
        if placa:
            rect(cv, x0 + 30, 480, x0 + 360, 540, WHITE, 4, 8)
            text(cv, placa, x0 + 195, 528, TF_ANTON, fit_size(placa, 300, 44), RED)
        cv.drawRect(skia.Rect.MakeLTRB(-300, base, W + 300, H + 300), P(shader=lin(0, base, 0, 1080, [(150, 150, 150), (110, 110, 112)])))
        cv.drawLine(-300, base, W + 300, base, P(INK, stroke=6))
        for i in range(-3, 30):
            x = (i * 140 - T * 260) % 2600 - 300
            cv.drawLine(x, 975, x + 70, 975, P((250, 230, 120), stroke=9))
        obj_carro(cv, (T * 420) % 2700 - 400, 960, 0.5, T, (60, 110, 170))
        if interrog:
            question_marks(cv, lt, [(700, 160, '?'), (1240, 140, '?')], t0=0.2, size=120)
        if chuva or triste:
            rr = random.Random(int(T * 30))
            for k in range(70):
                x, y = rr.uniform(-200, 2100), rr.uniform(-100, 1100)
                cv.drawLine(x, y, x - 14, y + 44, P((210, 220, 235), 150, stroke=3))
        char_track(cv, lt, track, pers_x, 1070, 700)
    return f


def sede_alerta(nome='BURGER KING', texto='MIAMI · 2010', pers=None, pers_x=1600):
    """sede com carros de polícia e ambulância, luzes piscando"""
    base = sede(nome=nome, pers=[(0.0, None)])
    track = pers if isinstance(pers, list) else ([(0.0, pers)] if pers else [])

    def f(cv, cam, lt, d, T):
        base(cv, cam, lt, d, T)
        cam.layer(0.8)
        on = int(T * 6) % 2
        for i, x in enumerate((240, 1260, 1520)):
            amb = i == 2
            c = (250, 250, 250) if amb else (40, 50, 70)
            body = smooth([(x - 150, 930), (x - 150, 880), (x - 100, 850), (x + 90, 850), (x + 150, 880), (x + 150, 930)], True)
            fillstroke(cv, body, c, 6)
            if amb:
                cv.drawLine(x - 40, 890, x + 40, 890, P(RED, stroke=14)); cv.drawLine(x, 860, x, 920, P(RED, stroke=14))
            else:
                text(cv, 'POLÍCIA', x, 905, TF_ANTON, 34, WHITE)
            for k in (0, 1):
                cc = RED if (k ^ on ^ (i % 2)) else (40, 110, 255)
                cv.drawCircle(x - 20 + k * 40, 840, 14, P(cc)); cv.drawCircle(x - 20 + k * 40, 840, 14, P(INK, stroke=3))
                cv.drawCircle(x - 20 + k * 40, 840, 90, P(cc, 60, blur=30))
            for wx in (x - 90, x + 90):
                cv.drawCircle(wx, 935, 30, P((40, 40, 44))); cv.drawCircle(wx, 935, 30, P(INK, stroke=5))
        cam.layer(1.0)
        col_ = RED if on else (40, 110, 255)
        cv.drawRect(skia.Rect.MakeLTRB(-300, -300, W + 300, H + 300), P(col_, 34))
        if texto:
            q = ease_back(lt / 0.3)
            w = text_width(texto, 70) + 60
            rect(cv, 90, 70, 90 + w * q, 170, INK, 0, 14)
            if q > 0.6:
                text(cv, texto, 120, 145, TF_ANTON, 70, YEL, align='l')
        char_track(cv, lt, track, pers_x, 1070, 640)
    return f


def quadra(texto='COPA DAVIS', dinheiro=False, pers=None, pers_x=1500):
    """quadra de tênis em perspectiva; dinheiro=True troca a bola por moedas caindo"""
    track = pers if isinstance(pers, list) else ([(0.0, pers)] if pers else [])

    def f(cv, cam, lt, d, T):
        cam.layer(0.1)
        cv.drawRect(skia.Rect.MakeLTRB(-300, -300, W + 300, H + 300), P(shader=lin(0, 0, 0, 500, [(120, 190, 240), (230, 240, 246)])))
        cam.layer(0.3)
        # arquibancada
        for row in range(5):
            y = 300 + row * 40
            cv.drawRect(skia.Rect.MakeLTRB(-300, y, W + 300, y + 40), P((90 + row * 12, 70, 60)))
            r = random.Random(row)
            for k in range(60):
                x = -280 + k * 40 + (row % 2) * 20
                hop = math.sin(T * 6 + k + row) * 3 if (k + row) % 3 == 0 else 0
                cv.drawCircle(x, y + 10 + hop, 13, P(r.choice([(236, 200, 170), (180, 130, 100), (120, 80, 60)])))
        cv.drawRect(skia.Rect.MakeLTRB(-300, 500, W + 300, 540), P((40, 90, 60)))
        cam.layer(0.8)
        cv.drawRect(skia.Rect.MakeLTRB(-300, 540, W + 300, H + 300), P(shader=lin(0, 540, 0, 1080, [(200, 110, 70), (176, 90, 56)])))
        court = poly([(560, 560), (1360, 560), (1720, 1080), (200, 1080)])
        cv.drawPath(court, P((196, 104, 66)))
        cv.drawPath(court, P(WHITE, stroke=9))
        cv.drawLine(960, 560, 960, 1080, P(WHITE, stroke=7))
        cv.drawLine(470, 700, 1450, 700, P(WHITE, stroke=7))
        # rede
        cv.drawRect(skia.Rect.MakeLTRB(330, 640, 1590, 760), P(WHITE, 60))
        for x in range(330, 1590, 22):
            cv.drawLine(x, 650, x, 760, P(INK, 140, stroke=2))
        for y in range(650, 760, 20):
            cv.drawLine(330, y, 1590, y, P(INK, 140, stroke=2))
        rect(cv, 320, 636, 1600, 652, WHITE, 4)
        rect(cv, 300, 630, 330, 780, (60, 60, 64), 4); rect(cv, 1590, 630, 1620, 780, (60, 60, 64), 4)
        cam.layer(1.0)
        if not dinheiro:
            u = (T * 0.8) % 1
            bx = 400 + 1100 * u if int(T * 0.8) % 2 == 0 else 1500 - 1100 * u
            by = 820 - 380 * math.sin(math.pi * u)
            cv.drawOval(skia.Rect.MakeXYWH(bx - 20, 940, 40, 12), P((0, 0, 0), 60, blur=4))
            cv.drawCircle(bx, by, 22, P((220, 240, 60))); cv.drawCircle(bx, by, 22, P(INK, stroke=4))
        else:
            for i in range(14):
                ph = (T * 0.7 + i / 14) % 1
                x = 120 + (i * 137) % 1700
                cv.drawCircle(x, -60 + ph * 1250, 30, P((255, 205, 60))); cv.drawCircle(x, -60 + ph * 1250, 30, P(INK, stroke=4))
                text(cv, '$', x, -60 + ph * 1250 + 14, TF_ANTON, 40, (150, 100, 20))
        # raquete
        cv.save(); cv.translate(420, 900); cv.rotate(-30 + math.sin(T * 3) * 8)
        cv.drawOval(skia.Rect.MakeLTRB(-70, -220, 70, -40), P((250, 250, 250), 80))
        cv.drawOval(skia.Rect.MakeLTRB(-70, -220, 70, -40), P(RED if not dinheiro else (120, 120, 120), stroke=12))
        for k in range(-3, 4):
            cv.drawLine(k * 18, -215, k * 18, -45, P(INK, 120, stroke=2))
        rect(cv, -12, -45, 12, 90, (60, 40, 30), 4, 6)
        cv.restore()
        if texto:
            pop_text(cv, texto, 960, 200, lt, 0.2, fit_size(texto, 1200, 120), WHITE, 12)
        char_track(cv, lt, track, pers_x, 1070, 640)
    return f


def jatinho(carimbo='VENDIDO', t_carimbo=1.0, pers=None, pers_x=1600):
    track = pers if isinstance(pers, list) else ([(0.0, pers)] if pers else [])

    def f(cv, cam, lt, d, T):
        cam.layer(0.1)
        cv.drawRect(skia.Rect.MakeLTRB(-300, -300, W + 300, H + 300), P(shader=lin(0, 0, 0, 800, [(255, 196, 140), (255, 236, 200)])))
        cv.drawCircle(1500, 300, 120, P((255, 240, 200)))
        cam.layer(0.4)
        for i in range(6):
            from cenas import _cloud
            _cloud(cv, (i * 380 - T * 60) % 2400 - 300, 200 + (i % 3) * 70, 0.9)
        cam.layer(0.7)
        cv.drawRect(skia.Rect.MakeLTRB(-300, 760, W + 300, H + 300), P(shader=lin(0, 760, 0, 1080, [(90, 96, 104), (60, 64, 70)])))
        for i in range(-3, 30):
            x = (i * 160) % 2600 - 300
            cv.drawLine(x, 900, x + 90, 900, P(WHITE, stroke=10))
        rect(cv, 1400, 520, 1800, 770, (220, 214, 200), 6)
        text(cv, 'HANGAR', 1600, 600, TF_ANTON, 60, INK)
        cam.layer(1.0)
        obj_jato(cv, 860, 760 + math.sin(T * 2) * 3, 1.25, T)
        cv.drawCircle(700, 860, 26, P((40, 40, 44))); cv.drawCircle(1100, 860, 26, P((40, 40, 44)))
        stamp(cv, 860, 560, carimbo, lt, t_carimbo, size=150)
        pop_text(cv, 'JATINHOS DA DIRETORIA', 860, 170, lt, 0.15, 100, WHITE, 12)
        char_track(cv, lt, track, pers_x, 1070, 600)
    return f


def frigobar(t_off=1.0, pers=None, pers_x=1500, rotulo='FRIGOBAR DA SALA'):
    track = pers if isinstance(pers, list) else ([(0.0, pers)] if pers else [])

    def f(cv, cam, lt, d, T):
        off = lt >= t_off
        cam.layer(0.3)
        cv.drawRect(skia.Rect.MakeLTRB(-300, -300, W + 300, H + 300), P(shader=lin(0, 0, 0, 1080, [(214, 204, 186), (180, 168, 150)])))
        for x in range(-300, W + 300, 120):
            cv.drawLine(x, -300, x, 760, P((196, 186, 168), stroke=3))
        rect(cv, 1300, 160, 1700, 460, (250, 250, 246), 8, 10)
        text(cv, 'EXECUTIVO', 1500, 330, TF_ANTON, 70, INK)
        cam.layer(0.7)
        cv.drawRect(skia.Rect.MakeLTRB(-300, 760, W + 300, H + 300), P(shader=lin(0, 760, 0, 1080, [(130, 96, 70), (96, 68, 48)])))
        cam.layer(1.0)
        x0, y0, x1, y1 = 600, 360, 1060, 900
        fillstroke(cv, poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]), lin(x0, 0, x1, 0, [(236, 238, 242), (190, 194, 202)]), 8)
        inner = (x0 + 30, y0 + 30, x1 - 30, y1 - 30)
        light = (255, 250, 220) if not off else (60, 66, 80)
        rect(cv, *inner, light, 5)
        if not off:
            cv.drawRect(skia.Rect.MakeLTRB(*inner), P((255, 250, 200), 80, blur=20))
        for k, yy in enumerate((560, 740)):
            cv.drawLine(inner[0], yy, inner[2], yy, P((150, 160, 170), stroke=6))
            for j in range(4):
                bx = inner[0] + 50 + j * 95
                rect(cv, bx, yy - 120, bx + 60, yy, [(193, 39, 45), (46, 140, 87), (255, 196, 40), (60, 120, 200)][(j + k) % 4], 4, 10)
        # tomada e fio
        cv.drawPath(smooth([(x1, 820), (1200, 860), (1300, 820), (1380, 840)]), P(INK, stroke=8))
        rect(cv, 1400, 790, 1480, 890, WHITE, 5, 10)
        if off:
            u = ease_out((lt - t_off) / 0.3)
            px = 1380 - 80 * u
            rect(cv, px - 50, 815 - 30 * u, px, 865 - 30 * u, (60, 60, 64), 4, 6)
            sparks(cv, 1400, 840, lt, t_off, 16, c=YEL)
            stamp(cv, 830, 260, 'DESLIGADO', lt, t_off + 0.1, size=120)
        else:
            rect(cv, 1380, 815, 1430, 865, (60, 60, 64), 4, 6)
        pop_text(cv, rotulo, 830, 150, lt, 0.1, 80, WHITE, 10)
        char_track(cv, lt, track, pers_x, 1070, 640)
    return f


def impressora(rotulos=('SÓ PRETO E BRANCO', 'FRENTE E VERSO'), t2=1.2, pers=None, pers_x=1550):
    track = pers if isinstance(pers, list) else ([(0.0, pers)] if pers else [])

    def f(cv, cam, lt, d, T):
        cam.layer(0.3)
        paper_bg(cv, base=(60, 70, 90), seed=7)
        cam.layer(1.0)
        # folha que vira
        ang = math.sin(min(1, max(0, (lt - t2) / 0.5)) * math.pi / 2)
        sx = math.cos(ang * math.pi)
        cv.save(); cv.translate(820, 560); cv.scale(max(0.05, abs(sx)), 1); cv.rotate(-3)
        pg = poly([(-300, -400), (300, -400), (300, 400), (-300, 400)])
        drop(cv, pg, 12, 120)
        cv.drawPath(pg, P((250, 250, 248))); cv.drawPath(pg, P(INK, stroke=6))
        for k in range(16):
            ln = 480 * (0.55 + 0.45 * ((k * 7) % 5) / 4)
            cv.drawLine(-240, -330 + k * 42, -240 + ln, -330 + k * 42, P((120, 120, 120) if k else (30, 30, 30), stroke=12 if k else 22, cap_round=False))
        cv.restore()
        for i, rot in enumerate(rotulos):
            t0 = 0.15 if i == 0 else t2 + 0.3
            if lt >= t0:
                q = ease_back((lt - t0) / 0.25)
                cv.save(); cv.translate(1420, 380 + i * 220); cv.rotate(-4 + i * 6); cv.scale(q, q)
                w = text_width(rot, 70) + 60
                fillstroke(cv, poly([(-w / 2, -60), (w / 2, -60), (w / 2, 60), (-w / 2, 60)]), YEL if i else WHITE, 6)
                text(cv, rot, 0, 26, TF_ANTON, 70, INK)
                cv.restore()
        char_track(cv, lt, track, pers_x, 1070, 600)
    return f


def trono(carimbo='APOSENTADO', t_carimbo=1.0, pers=None, pers_x=1550, texto='O REI'):
    track = pers if isinstance(pers, list) else ([(0.0, pers)] if pers else [])

    def f(cv, cam, lt, d, T):
        cam.layer(0.3)
        cv.drawRect(skia.Rect.MakeLTRB(-300, -300, W + 300, H + 300), P(shader=rad(860, 400, 1300, [(150, 40, 50), (60, 14, 20)])))
        for x in range(-300, W + 300, 160):
            cv.drawRect(skia.Rect.MakeLTRB(x, -300, x + 60, 820), P((120, 30, 40)))
        cam.layer(0.8)
        cv.drawRect(skia.Rect.MakeLTRB(-300, 820, W + 300, H + 300), P(shader=lin(0, 820, 0, 1080, [(90, 60, 40), (60, 40, 26)])))
        fillstroke(cv, poly([(640, 820), (1080, 820), (1160, 1100), (560, 1100)]), (170, 30, 40), 6)
        cam.layer(1.0)
        fillstroke(cv, smooth([(640, 820), (640, 300), (700, 220), (860, 180), (1020, 220), (1080, 300), (1080, 820)], True),
                   lin(640, 0, 1080, 0, [(255, 210, 80), (200, 140, 30)]), 8)
        rect(cv, 700, 330, 1020, 700, (193, 39, 45), 6, 30)
        rect(cv, 620, 620, 1100, 700, (230, 170, 40), 6, 12)
        cr = 0 if lt < t_carimbo else ease_out((lt - t_carimbo) / 0.4)
        obj_coroa(cv, 860 + 200 * cr, 560 + 380 * cr, 1.2, ang=50 * cr)
        stamp(cv, 860, 420, carimbo, lt, t_carimbo, c=WHITE, size=130)
        if texto:
            pop_text(cv, texto, 860, 150, lt, 0.15, 120, YEL, 12)
        char_track(cv, lt, track, pers_x, 1070, 640)
    return f


def trio(carimbo=None, t_carimbo=1.0, xis=False, texto='', pers=None, pers_x=1650):
    """hambúrguer + ketchup + cerveja num balcão"""
    track = pers if isinstance(pers, list) else ([(0.0, pers)] if pers else [])

    def f(cv, cam, lt, d, T):
        cam.layer(0.3)
        cv.drawRect(skia.Rect.MakeLTRB(-300, -300, W + 300, H + 300), P(shader=rad(860, 480, 1300, [(60, 110, 70), (20, 50, 30)])))
        cv.save(); cv.translate(860, 480); cv.rotate(T * 10)
        for k in range(16):
            cv.drawPath(poly([(0, 0), (1700, -90), (1700, 90)]), P(YEL, 30)); cv.rotate(22.5)
        cv.restore()
        cam.layer(0.8)
        fillstroke(cv, poly([(-300, 800), (2300, 800), (2300, 1400), (-300, 1400)]), lin(0, 800, 0, 1080, [(160, 110, 70), (110, 74, 46)]), 6)
        cam.layer(1.0)
        items = [(480, 0.0), (900, 0.15), (1300, 0.3)]
        for i, (x, t0) in enumerate(items):
            p = ease_back((lt - t0) / 0.3)
            if p <= 0.02:
                continue
            fl = math.sin(T * 2.5 + i) * 10
            if i == 0:
                obj_burger(cv, x, 700 + fl, 0.85 * p)
            elif i == 1:
                obj_ketchup(cv, x, 520 + fl, 0.85 * p)
            else:
                obj_cerveja(cv, x, 520 + fl, 0.85 * p)
            if xis and lt > 0.6 + i * 0.25:
                q = ease_out((lt - 0.6 - i * 0.25) / 0.2)
                s = 170 * q
                cv.drawLine(x - s, 560 - s, x + s, 560 + s, P(RED, stroke=30)); cv.drawLine(x + s, 560 - s, x - s, 560 + s, P(RED, stroke=30))
        if texto:
            pop_text(cv, texto, 900, 170, lt, 0.2, fit_size(texto, 1300, 110), WHITE, 12)
        if carimbo:
            stamp(cv, 900, 560, carimbo, lt, t_carimbo, size=150)
        char_track(cv, lt, track, pers_x, 1070, 620)
    return f


def destaque(objeto='burger', nome='', coroa=None, t_coroa=None, fundo=(193, 39, 45), pers=None, pers_x=1550, txt='', carimbo=None, t_carimbo=1.0):
    """produto em destaque com objetos novos (burger, ketchup, cerveja, cafe, livro)"""
    track = pers if isinstance(pers, list) else ([(0.0, pers)] if pers else [])

    def f(cv, cam, lt, d, T):
        cam.layer(0.3)
        cv.drawRect(skia.Rect.MakeLTRB(-300, -300, W + 300, H + 300), P(shader=rad(860, 480, 1200, [shade(fundo, 40), shade(fundo, -50)])))
        cv.save(); cv.translate(860, 480); cv.rotate(T * 12)
        for k in range(16):
            cv.drawPath(poly([(0, 0), (1600, -90), (1600, 90)]), P(WHITE, 26)); cv.rotate(22.5)
        cv.restore()
        cam.layer(1.0)
        cv.drawOval(skia.Rect.MakeLTRB(560, 780, 1160, 860), P((0, 0, 0), 90, blur=10))
        fillstroke(cv, poly([(600, 740), (1120, 740), (1080, 840), (640, 840)]), lin(0, 740, 0, 840, [(240, 236, 228), (190, 184, 174)]), 6)
        cv.drawOval(skia.Rect.MakeLTRB(600, 715, 1120, 765), P((250, 248, 242))); cv.drawOval(skia.Rect.MakeLTRB(600, 715, 1120, 765), P(INK, stroke=6))
        p = ease_back(lt / 0.35)
        fl = math.sin(T * 2.5) * 14
        sc = 0.5 + 0.5 * p
        if objeto == 'burger':
            cy_off = None
            if coroa is not None:
                cy_off = coroa
                if t_coroa is not None and lt >= t_coroa:
                    u = ease_out((lt - t_coroa) / 0.5)
                    cy_off = coroa + 900 * u * u
            obj_burger(cv, 860, 600 + fl - (1 - p) * 200, 1.1 * sc, math.sin(T * 1.5) * 0.04, coroa=cy_off)
        elif objeto == 'ketchup':
            obj_ketchup(cv, 860, 430 + fl, 1.0 * sc, math.sin(T * 1.5) * 0.04, txt=txt or 'KETCHUP')
        elif objeto == 'cerveja':
            obj_cerveja(cv, 860, 430 + fl, 1.0 * sc, math.sin(T * 1.5) * 0.04, txt=txt or 'CERVEJA')
        elif objeto == 'cafe':
            obj_cafe(cv, 860, 540 + fl, 1.2 * sc, 0, txt=txt or 'CAFÉ', lt=T)
        elif objeto == 'livro':
            cv.save(); cv.translate(860, 470 + fl); cv.rotate(-6 + math.sin(T) * 2); cv.scale(sc, sc)
            fillstroke(cv, poly([(-220, -280), (220, -280), (220, 280), (-220, 280)]), lin(-220, 0, 220, 0, [(40, 70, 130), (20, 40, 90)]), 8)
            rect(cv, -220, -280, -180, 280, (14, 28, 70), 5)
            text(cv, 'SONHO', 20, -40, TF_ANTON, 110, YEL, stroke=8)
            text(cv, 'GRANDE', 20, 90, TF_ANTON, 110, YEL, stroke=8)
            cv.restore()
        elif objeto == 'tenis':
            obj_tenis(cv, 860, 640 + fl, 0.9 * sc, math.sin(T * 1.5) * 0.05, c1=(240, 240, 244), c2=(180, 184, 196), travas=False)
        if nome:
            pop_text(cv, nome, 860, 170, lt, 0.3, fit_size(nome, 1100, 120), WHITE, 12)
        if carimbo:
            stamp(cv, 860, 520, carimbo, lt, t_carimbo, size=130)
        particles(cv, T, 40, 13, (255, 240, 200), 160)
        char_track(cv, lt, track, pers_x, 1080, 640)
    return f
