"""Cenas extras do kit (v2): lanchonete, sede_alerta, quadra, jatinho, frigobar, impressora, trono, trio, destaque,
cozinha, tribunal, painel, banco70, esteira, cheque, saida e o filtro de época tom(). Importe com: from cenas_extra import *"""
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


# ================================================================== v2: cenas novas para variar o fundo
def _trk(pers):
    return pers if isinstance(pers, list) else ([(0.0, pers)] if pers else [])


def tom(cena, estilo='sepia'):
    """paleta por época: 'sepia' (anos 70/80), 'frio' (crise), 'quente' (sucesso)"""
    cores = {'sepia': ((255, 226, 178), (120, 84, 40), 70), 'frio': ((200, 215, 240), (40, 60, 110), 50),
             'quente': ((255, 240, 215), (200, 120, 40), 35)}
    mul, cor, a = cores[estilo]

    def f(cv, cam, lt, d, T):
        cena(cv, cam, lt, d, T)
        cam.layer(0.0)
        R = skia.Rect.MakeLTRB(-600, -600, W + 600, H + 600)
        p = skia.Paint(Color=skia.Color(*mul)); p.setBlendMode(skia.BlendMode.kMultiply); cv.drawRect(R, p)
        p2 = skia.Paint(Color=skia.Color(*cor, a)); p2.setBlendMode(skia.BlendMode.kColor); cv.drawRect(R, p2)
    f.__qualname__ = getattr(cena, '__qualname__', 'tom')
    return f


def cozinha(texto='', pers=None, pers_x=1600, pedido='PEDIDO #2010'):
    """cozinha de fast food: chapa com carnes chiando, fritadeira, tela de pedidos, janela do drive-thru"""
    track = _trk(pers)

    def f(cv, cam, lt, d, T):
        cam.layer(0.3)
        cv.drawRect(skia.Rect.MakeLTRB(-300, -300, W + 300, H + 300), P((236, 232, 222)))
        for y in range(-300, 700, 70):
            for x in range(-300, W + 300, 70):
                rect(cv, x + (35 if (y // 70) % 2 else 0), y, x + 66 + (35 if (y // 70) % 2 else 0), y + 66, (246, 244, 238), 2)
        # janela do drive-thru com carros passando
        rect(cv, 1380, 150, 1840, 500, lin(0, 150, 0, 500, [(150, 200, 235), (210, 230, 240)]), 8)
        cv.save(); cv.clipRect(skia.Rect.MakeLTRB(1384, 154, 1836, 496))
        obj_carro(cv, 1300 + (T * 260) % 800, 430, 0.45, T, (193, 39, 45))
        cv.restore()
        text(cv, 'DRIVE-THRU', 1610, 135, TF_ANTON, 50, RED, stroke=6)
        # tela de pedidos
        rect(cv, 120, 220, 620, 500, (30, 34, 44), 8, 12)
        text(cv, pedido, 370, 290, TF_ANTON, 44, YEL)
        for k in range(4):
            on = int(T * 2 + k) % 4 != 0
            text(cv, ['1x WHOPPER', '2x BATATA', '1x DUPLO', '3x REFRI'][k], 160, 350 + k * 40, TF_TYPE, 32, (120, 230, 140) if on else (90, 110, 100), align='l')
        cam.layer(0.7)
        # coifa
        fillstroke(cv, poly([(300, 300), (1300, 300), (1200, 430), (400, 430)]), lin(0, 300, 0, 430, [(200, 204, 212), (160, 164, 172)]), 6)
        cam.layer(1.0)
        # bancada / chapa
        fillstroke(cv, poly([(-300, 640), (2300, 640), (2300, 1400), (-300, 1400)]), lin(0, 640, 0, 1080, [(150, 156, 166), (100, 104, 112)]), 6)
        fillstroke(cv, poly([(380, 600), (1220, 600), (1260, 690), (340, 690)]), lin(0, 600, 0, 690, [(70, 70, 74), (40, 40, 44)]), 6)
        for i in range(6):
            x = 450 + (i % 3) * 230 + (60 if i >= 3 else 0)
            y = 620 + (40 if i >= 3 else 0)
            cv.drawOval(skia.Rect.MakeLTRB(x - 80, y - 22, x + 80, y + 22), P((100, 56, 34)))
            cv.drawOval(skia.Rect.MakeLTRB(x - 80, y - 22, x + 80, y + 22), P(INK, stroke=4))
            for k in range(3):
                ph = (T * 0.8 + k / 3 + i * 0.17) % 1
                cv.drawCircle(x - 30 + k * 30 + math.sin(ph * 7 + i) * 12, y - 40 - ph * 260, 12 + ph * 30, P((245, 245, 245), int(150 * (1 - ph)), blur=6))
        # fritadeira
        rect(cv, 1340, 560, 1700, 900, (180, 184, 192), 6, 10)
        rect(cv, 1370, 590, 1670, 660, (230, 190, 70), 4, 6)
        for k in range(10):
            bx = 1385 + k * 28
            rect(cv, bx, 560 - (k % 3) * 18 + math.sin(T * 8 + k) * 3, bx + 16, 640, (250, 210, 90), 3, 4)
        cv.drawLine(1520, 520, 1520, 470, P(INK, stroke=10))
        if texto:
            pop_text(cv, texto, 960, 130, lt, 0.2, fit_size(texto, 1100, 100), WHITE, 12)
        char_track(cv, lt, track, pers_x, 1070, 640)
    return f


def tribunal(texto='', t_martelo=1.0, placas=('PREJUÍZO', 'US$ 1?', 'INJUSTO'), carimbo=None, pers=None, pers_x=1650):
    """tribunal: juiz, martelo batendo, franqueados com placas"""
    track = _trk(pers)

    def f(cv, cam, lt, d, T):
        cam.layer(0.3)
        cv.drawRect(skia.Rect.MakeLTRB(-300, -300, W + 300, H + 300), P(shader=lin(0, 0, 0, 1080, [(120, 78, 48), (80, 50, 30)])))
        for x in range(-300, W + 300, 140):
            rect(cv, x + 10, -300, x + 130, 640, (134, 90, 56), 3)
        # brasão
        cv.drawCircle(1650, 200, 90, P((230, 190, 90))); cv.drawCircle(1650, 200, 90, P(INK, stroke=6))
        cv.drawLine(1650, 140, 1650, 260, P(INK, stroke=6)); cv.drawLine(1580, 170, 1720, 170, P(INK, stroke=6))
        for sx in (1585, 1715):
            cv.drawArc(skia.Rect.MakeLTRB(sx - 30, 170, sx + 30, 220), 0, 180, False, P(INK, stroke=5))
        cam.layer(0.7)
        # bancada do juiz
        fillstroke(cv, poly([(560, 380), (1360, 380), (1360, 640), (560, 640)]), lin(0, 380, 0, 640, [(150, 100, 60), (110, 72, 42)]), 7)
        cv.drawCircle(960, 300, 70, P((60, 54, 50))); cv.drawCircle(960, 300, 70, P(INK, stroke=5))
        fillstroke(cv, smooth([(860, 380), (870, 330), (960, 360), (1050, 330), (1060, 380)], True), (30, 30, 34), 5)
        # martelo
        hit = lt >= t_martelo
        u = ease_out((lt - t_martelo) / 0.12) if hit else 0
        ang = -40 + 40 * u if hit else -40 + math.sin(T * 3) * 4
        cv.save(); cv.translate(1180, 370); cv.rotate(ang)
        rect(cv, -10, -10, 150, 10, (110, 70, 40), 4, 4); rect(cv, 130, -34, 190, 34, (130, 84, 48), 5, 8)
        cv.restore()
        if hit:
            sparks(cv, 1340, 380, lt, t_martelo, 14, c=YEL)
        cam.layer(1.0)
        cv.drawRect(skia.Rect.MakeLTRB(-300, 760, W + 300, H + 300), P(shader=lin(0, 760, 0, 1080, [(96, 64, 40), (70, 46, 28)])))
        for i, x in enumerate((240, 620, 1000, 1380)):
            nod = math.sin(T * 3 + i) * 6
            rect(cv, x - 80, 790 + nod, x + 80, 1100, (70 + i * 10, 76, 90), 5, 40)
            cv.drawCircle(x, 740 + nod, 56, P((90, 80, 76))); cv.drawCircle(x, 740 + nod, 56, P(INK, stroke=5))
            if i < len(placas):
                py = 560 + nod + math.sin(T * 4 + i) * 10
                cv.drawLine(x + 100, py + 60, x + 100, 820, P((110, 80, 50), stroke=10))
                cv.save(); cv.translate(x + 100, py); cv.rotate(math.sin(T * 3 + i) * 4)
                rect(cv, -130, -60, 130, 60, WHITE, 5, 6)
                text(cv, placas[i], 0, 20, TF_ANTON, fit_size(placas[i], 230, 60), RED)
                cv.restore()
        if texto:
            pop_text(cv, texto, 960, 1000 - 900, lt, 0.15, fit_size(texto, 1300, 90), WHITE, 10)
        if carimbo:
            stamp(cv, 960, 520, carimbo, lt, t_martelo + 0.05, size=120)
        char_track(cv, lt, track, pers_x, 1070, 620)
    return f


def painel(valor='', legenda='', tendencia='sobe', t_valor=0.15, nome='', pers=None, pers_x=1650, linhas=('BKW +4,2%', 'MCD -0,8%', 'KHC +1,1%', 'BUD +2,3%')):
    """pregão da bolsa: telão de LED com cotações, gráfico e um valor gigante"""
    track = _trk(pers)
    c = (60, 230, 110) if tendencia == 'sobe' else (240, 60, 60)

    def f(cv, cam, lt, d, T):
        cam.layer(0.2)
        cv.drawRect(skia.Rect.MakeLTRB(-300, -300, W + 300, H + 300), P(shader=lin(0, 0, 0, 1080, [(14, 18, 30), (34, 40, 60)])))
        # telão
        rect(cv, 80, 60, 1840, 700, (6, 8, 14), 10, 16)
        for y in range(70, 700, 12):
            cv.drawLine(90, y, 1830, y, P((30, 36, 50), 120, stroke=2))
        # ticker
        cv.save(); cv.clipRect(skia.Rect.MakeLTRB(90, 610, 1830, 690))
        tick = '   '.join(linhas) + '   '
        w = text_width(tick, 56, TF_TYPE)
        x0 = 90 - (T * 220) % w
        for k in range(3):
            xx = x0 + k * w
            for item in linhas:
                up = '+' in item
                ww = text(cv, item, xx, 670, TF_TYPE, 56, (60, 230, 110) if up else (240, 60, 60), align='l')
                xx += ww + text_width('   ', 56, TF_TYPE)
        cv.restore()
        # gráfico no telão
        r = random.Random(7)
        k = ease_io(lt / max(0.6, d * 0.8))
        pts = []
        for i in range(int(30 * k) + 1):
            x = 140 + i * 56
            base = 560 - i * 12 if tendencia == 'sobe' else 200 + i * 12
            pts.append((x, base + r.uniform(-40, 40)))
        if len(pts) > 1:
            cv.drawPath(poly(pts, False), P(c, 70, stroke=26, blur=10))
            cv.drawPath(poly(pts, False), P(c, stroke=8))
        if nome:
            text(cv, nome, 140, 140, TF_ANTON, 64, WHITE, align='l')
        if valor and lt >= t_valor:
            q = ease_back((lt - t_valor) / 0.25)
            s = fit_size(valor, 1500, 230) * q
            text(cv, valor, 966, 448, TF_ANTON, s, c, a=90)
            text(cv, valor, 960, 440, TF_ANTON, s, c, stroke=10, ink=(0, 0, 0))
        if legenda:
            pop_text(cv, legenda, 960, 560, lt, t_valor + 0.2, fit_size(legenda, 1300, 64), WHITE, 6)
        cam.layer(1.0)
        # operadores
        for i in range(7):
            x = 100 + i * 290
            up = math.sin(T * 4 + i * 1.3)
            rect(cv, x - 90, 860, x + 90, 1200, [(40, 50, 80), (60, 40, 40), (40, 60, 50)][i % 3], 5, 40)
            cv.drawCircle(x, 810, 62, P((70, 60, 56))); cv.drawCircle(x, 810, 62, P(INK, stroke=5))
            if i % 2 == 0:
                cv.drawLine(x + 60, 880, x + 110, 760 - 40 * up, P((40, 50, 80), stroke=34))
                rect(cv, x + 90, 690 - 40 * up, x + 160, 760 - 40 * up, WHITE, 4, 4)
        char_track(cv, lt, track, pers_x, 1070, 620)
    return f


def banco70(texto='', ano='1971', pers=None, pers_x=1600, placa='CORRETORA GARANTIA'):
    """escritório de corretora dos anos 70 no Rio: máquinas de escrever, telefone de disco, ventilador, Pão de Açúcar na janela"""
    track = _trk(pers)

    def f(cv, cam, lt, d, T):
        cam.layer(0.15)
        cv.drawRect(skia.Rect.MakeLTRB(-300, -300, W + 300, H + 300), P(shader=lin(0, 0, 0, 700, [(140, 190, 220), (230, 220, 190)])))
        # Pão de Açúcar e mar
        fillstroke(cv, smooth([(900, 520), (1000, 330), (1080, 300), (1140, 380), (1180, 520)], True), (90, 120, 80), 5)
        fillstroke(cv, smooth([(1180, 520), (1260, 400), (1330, 380), (1400, 520)], True), (100, 132, 88), 5)
        cv.drawLine(1080, 300, 1330, 380, P(INK, stroke=3))
        bx = 1080 + (1330 - 1080) * ((T * 0.15) % 1)
        rect(cv, bx - 14, 300 + (bx - 1080) * 0.32, bx + 14, 330 + (bx - 1080) * 0.32, RED, 3)
        cv.drawRect(skia.Rect.MakeLTRB(-300, 520, W + 300, 700), P((90, 140, 180)))
        cam.layer(0.5)
        # parede com janela
        wall = (204, 170, 120)
        cv.save(); cv.clipRect(skia.Rect.MakeLTRB(860, 120, 1460, 560), skia.ClipOp.kDifference)
        cv.drawRect(skia.Rect.MakeLTRB(-300, -300, W + 300, 760), P(wall))
        for x in range(-300, W + 300, 60):
            cv.drawLine(x, -300, x, 760, P(shade(wall, -14), stroke=4))
        cv.restore()
        cv.drawRect(skia.Rect.MakeLTRB(860, 120, 1460, 560), P(INK, stroke=10))
        cv.drawLine(1160, 120, 1160, 560, P(INK, stroke=8))
        # calendário e placa
        rect(cv, 200, 160, 420, 400, (246, 240, 226), 6, 6)
        rect(cv, 200, 160, 420, 220, RED, 6, 6)
        text(cv, ano, 310, 340, TF_ANTON, 110, INK)
        rect(cv, 1540, 200, 1880, 300, (60, 44, 30), 6, 8)
        text(cv, placa, 1710, 268, TF_ANTON, fit_size(placa, 300, 50), (240, 210, 140))
        # ventilador de teto
        cv.drawLine(960, -100, 960, 40, P(INK, stroke=8))
        cv.save(); cv.translate(960, 50)
        cv.scale(1, 0.25)
        for k in range(3):
            a = T * 600 + k * 120
            cv.save(); cv.rotate(a); cv.drawOval(skia.Rect.MakeLTRB(20, -26, 300, 26), P((120, 84, 50))); cv.drawOval(skia.Rect.MakeLTRB(20, -26, 300, 26), P(INK, stroke=5)); cv.restore()
        cv.restore()
        cam.layer(0.9)
        cv.drawRect(skia.Rect.MakeLTRB(-300, 760, W + 300, H + 300), P(shader=lin(0, 760, 0, 1080, [(150, 110, 70), (110, 76, 46)])))
        for i, x in enumerate((420, 1100)):
            fillstroke(cv, poly([(x - 260, 700), (x + 260, 700), (x + 300, 790), (x - 300, 790)]), (120, 80, 48), 6)
            rect(cv, x - 280, 790, x - 240, 1000, (90, 60, 36), 4); rect(cv, x + 240, 790, x + 280, 1000, (90, 60, 36), 4)
            # máquina de escrever
            fillstroke(cv, poly([(x - 140, 700), (x + 140, 700), (x + 110, 610), (x - 110, 610)]), (60, 70, 66), 5)
            rect(cv, x - 120, 560, x + 120, 590, (40, 40, 40), 4, 10)
            ph = (T * 1.4 + i * 0.5) % 1
            rect(cv, x - 80, 470 - ph * 20, x + 80, 570, (250, 248, 240), 4)
            for k in range(4):
                cv.drawLine(x - 60, 500 + k * 16 - ph * 20, x - 60 + 120 * ((k * 3 + i) % 4 + 1) / 4, 500 + k * 16 - ph * 20, P((60, 60, 60), stroke=4))
            for k in range(8):
                kx = x - 105 + k * 30
                hop = 4 if int(T * 12 + k * 3 + i) % 5 == 0 else 0
                cv.drawCircle(kx, 670 + hop, 11, P((30, 30, 30))); cv.drawCircle(kx, 670 + hop, 11, P(INK, stroke=3))
        # telefone de disco
        fillstroke(cv, smooth([(700, 700), (705, 650), (760, 630), (820, 650), (825, 700)], True), (30, 30, 30), 5)
        cv.drawCircle(762, 668, 22, P((220, 220, 220)))
        if texto:
            pop_text(cv, texto, 960, 1000 - 880, lt, 0.2, fit_size(texto, 1200, 100), WHITE, 12)
        char_track(cv, lt, track, pers_x, 1070, 660)
    return f


def esteira(tipo='ketchup', texto='', pers=None, pers_x=1650, carimbo=None, t_carimbo=1.0):
    """fábrica: esteira levando garrafas (ketchup ou cerveja), tanques e engrenagens"""
    track = _trk(pers)

    def f(cv, cam, lt, d, T):
        cam.layer(0.3)
        cv.drawRect(skia.Rect.MakeLTRB(-300, -300, W + 300, H + 300), P(shader=lin(0, 0, 0, 1080, [(70, 80, 96), (40, 46, 58)])))
        for i, x in enumerate((140, 520, 1500)):
            fillstroke(cv, smooth([(x, 620), (x, 220), (x + 40, 160), (x + 180, 160), (x + 220, 220), (x + 220, 620)], True),
                       lin(x, 0, x + 220, 0, [(190, 196, 206), (130, 136, 148)]), 6)
            rect(cv, x + 40, 300, x + 180, 340, RED if tipo == 'ketchup' else (214, 150, 40), 4)
        cv.drawPath(smooth([(360, 250), (440, 250), (440, 120), (1640, 120), (1640, 160)]), P((150, 156, 168), stroke=30))
        for gx, gy, rr, sp in ((900, 300, 90, 1), (1060, 380, 60, -1.5)):
            cv.save(); cv.translate(gx, gy); cv.rotate(T * 60 * sp)
            for k in range(10):
                cv.rotate(36); rect(cv, -16, -rr - 22, 16, -rr + 4, (160, 166, 176), 4)
            cv.drawCircle(0, 0, rr, P((170, 176, 186))); cv.drawCircle(0, 0, rr, P(INK, stroke=6)); cv.drawCircle(0, 0, rr * 0.3, P(INK))
            cv.restore()
        cam.layer(1.0)
        rect(cv, -300, 820, W + 300, 880, (50, 52, 58), 6)
        for k in range(-2, 40):
            x = (k * 70 - T * 180) % 2700 - 400
            cv.drawCircle(x, 850, 22, P((110, 114, 122))); cv.drawCircle(x, 850, 22, P(INK, stroke=4))
        for k in range(-1, 9):
            x = (k * 280 + T * 180) % 2800 - 400
            if tipo == 'ketchup':
                obj_ketchup(cv, x, 640, 0.6)
            else:
                obj_cerveja(cv, x, 640, 0.6, txt='')
        cv.drawRect(skia.Rect.MakeLTRB(-300, 880, W + 300, H + 300), P((34, 36, 42)))
        if texto:
            pop_text(cv, texto, 960, 1000 - 880, lt, 0.2, fit_size(texto, 1300, 110), WHITE, 12)
        if carimbo:
            stamp(cv, 960, 480, carimbo, lt, t_carimbo, size=140)
        char_track(cv, lt, track, pers_x, 1070, 620)
    return f


def cheque(valor='US$ 4.000.000.000', para='BURGER KING', t_assina=0.6, carimbo='APROVADO', t_carimbo=None, nota='', banco='BANCO 3G'):
    """cheque gigante sobre a mesa sendo assinado"""
    def f(cv, cam, lt, d, T):
        cam.layer(0.4)
        cv.drawRect(skia.Rect.MakeLTRB(-300, -300, W + 300, H + 300), P(shader=lin(0, 0, W, H, [(110, 72, 44), (70, 44, 26)])))
        r = random.Random(2)
        for k in range(30):
            y = r.uniform(-200, 1300)
            cv.drawPath(smooth([(-300, y), (600, y + r.uniform(-30, 30)), (1300, y + r.uniform(-30, 30)), (2300, y)]), P((90, 58, 34), 150, stroke=3))
        # notas espalhadas
        for k in range(6):
            cv.save(); cv.translate(r.uniform(-100, 2000), r.uniform(-50, 1100)); cv.rotate(r.uniform(-40, 40))
            rect(cv, -120, -60, 120, 60, (120, 180, 120), 4, 6); text(cv, '$', 0, 22, TF_ANTON, 60, (40, 100, 40)); cv.restore()
        cam.layer(1.0)
        p = ease_back(lt / 0.3)
        cv.save(); cv.translate(960, 520); cv.rotate(-4); cv.scale(p, p)
        pg = poly([(-780, -300), (780, -300), (780, 300), (-780, 300)])
        drop(cv, pg, 16, 140)
        cv.drawPath(pg, P(shader=lin(0, -300, 0, 300, [(230, 246, 232), (196, 226, 204)])))
        for k in range(10):
            cv.drawLine(-780, -300 + k * 60, 780, -300 + k * 60, P((170, 210, 180), 120, stroke=2))
        cv.drawPath(pg, P(INK, stroke=7))
        text(cv, banco, -740, -220, TF_ANTON, 60, (30, 90, 60), align='l')
        text(cv, 'PAGUE A:', -740, -100, TF_TYPE, 40, INK, align='l')
        text(cv, para, -480, -100, TF_ANTON, 64, INK, align='l')
        cv.drawLine(-480, -80, 400, -80, P(INK, stroke=3))
        rect(cv, -740, -40, 740, 90, WHITE, 5, 10)
        text(cv, valor, 0, 55, TF_ANTON, fit_size(valor, 1400, 110), (30, 90, 60))
        if nota:
            text(cv, nota, -740, 180, TF_TYPE, 36, INK, align='l')
        cv.drawLine(150, 230, 700, 230, P(INK, stroke=3))
        k = clamp((lt - t_assina) / 0.9)
        if k > 0:
            pts = [(160 + i * 9, 200 + math.sin(i * 0.7) * 30 * (1 if i % 7 else -1) + math.cos(i * 0.31) * 12) for i in range(int(60 * k) + 1)]
            if len(pts) > 1:
                cv.drawPath(smooth(pts), P((20, 40, 120), stroke=6))
            if k < 1:
                px, py = pts[-1]
                cv.save(); cv.translate(px, py); cv.rotate(35)
                rect(cv, -10, -200, 10, 0, (30, 30, 30), 3, 6); cv.drawPath(poly([(-10, 0), (10, 0), (0, 30)]), P((200, 170, 60)))
                cv.restore()
        cv.restore()
        if carimbo:
            stamp(cv, 1350, 300, carimbo, lt, t_carimbo if t_carimbo is not None else t_assina + 1.0, c=GREEN, size=100)
    return f


def saida(texto='', contador=None, t_cont=0.3, pers=None, pers_x=1650):
    """porta do prédio: funcionários saindo com caixas de papelão; contador sobe"""
    track = _trk(pers)

    def f(cv, cam, lt, d, T):
        cam.layer(0.2)
        cv.drawRect(skia.Rect.MakeLTRB(-300, -300, W + 300, H + 300), P(shader=lin(0, 0, 0, 800, [(150, 170, 200), (220, 226, 232)])))
        cam.layer(0.6)
        fillstroke(cv, poly([(300, 80), (1620, 80), (1620, 780), (300, 780)]), lin(300, 0, 1620, 0, [(214, 210, 200), (180, 176, 166)]), 7)
        for y in range(120, 460, 110):
            for x in range(340, 1580, 130):
                rect(cv, x, y, x + 90, y + 80, (110, 140, 170), 4)
        rect(cv, 760, 500, 1160, 780, (60, 80, 100), 6)
        cv.drawLine(960, 500, 960, 780, P(INK, stroke=6))
        rect(cv, 700, 440, 1220, 500, (246, 238, 216), 5, 10)
        text(cv, 'SEDE · MIAMI', 960, 485, TF_ANTON, 46, INK)
        cam.layer(1.0)
        cv.drawRect(skia.Rect.MakeLTRB(-300, 780, W + 300, H + 300), P(shader=lin(0, 780, 0, 1080, [(170, 170, 170), (130, 130, 132)])))
        for i in range(9):
            ph = (T * 0.22 + i / 9) % 1
            side = -1 if i % 2 else 1
            x = 960 + side * ph * 1300
            s = 0.8 + ph * 0.7
            y = 800 + ph * 230
            bob = abs(math.sin(T * 7 + i)) * 8
            cv.save(); cv.translate(x, y - bob); cv.scale(s, s)
            rect(cv, -45, -170, 45, 0, [(80, 90, 120), (120, 80, 70), (70, 110, 90)][i % 3], 4, 24)
            cv.drawCircle(0, -205, 34, P((236, 214, 190))); cv.drawCircle(0, -205, 34, P(INK, stroke=4))
            cv.drawCircle(side * 12, -200, 4, P(INK))
            fillstroke(cv, poly([(-60, -140), (60, -140), (60, -60), (-60, -60)]), (200, 160, 110), 4)
            cv.drawLine(-60, -120, 60, -120, P((150, 110, 70), stroke=4))
            cv.restore()
        if contador is not None and lt >= t_cont:
            v = int(contador * ease_out((lt - t_cont) / 1.2))
            q = ease_back((lt - t_cont) / 0.25)
            rect(cv, 60, 60, 60 + 520 * q, 220, INK, 0, 20)
            if q > 0.6:
                text(cv, f'+{v}', 320, 185, TF_ANTON, 130, YEL)
        if texto:
            pop_text(cv, texto, 1300, 170, lt, 0.4, fit_size(texto, 900, 80), WHITE, 10)
        char_track(cv, lt, track, pers_x, 1070, 620)
    return f
