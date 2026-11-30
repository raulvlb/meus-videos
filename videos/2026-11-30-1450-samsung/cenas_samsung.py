"""Cenas novas do vídeo da Samsung (mesmo estilo do kit: contorno preto, gradientes, paralaxe, nada parado).
Sem logotipos: nomes só escritos na fonte do canal."""
import math, random
import skia
from engine import *
from cenas import char_track, _pers, obj_fabrica, obj_predio, _cloud, obj_caixa

BG = (-300, -300, W + 300, H + 300)


def _bg(cv, cols, y1=H):
    cv.drawRect(skia.Rect.MakeLTRB(*BG), P(shader=lin(0, 0, 0, y1, cols)))


# ---------------------------------------------------------------- objetos
def obj_celular90(cv, cx, cy, s, ang=0.0, quebrado=False, tela=(150, 190, 130), lt=0.0):
    """celular 'tijolão' dos anos 90 (genérico)"""
    cv.save(); cv.translate(cx, cy); cv.rotate(ang * 57.3); cv.scale(s, s)
    rect(cv, 20, -150, 34, -95, (40, 40, 44), 4, 6)
    body = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-48, -110, 48, 120), 22, 22)
    cv.drawRRect(body, P(shader=lin(-48, 0, 48, 0, [(84, 88, 96), (44, 46, 52)])))
    cv.drawRRect(body, P(INK, stroke=6))
    rect(cv, -34, -88, 34, -30, tela, 4, 6)
    if quebrado:
        cv.drawPath(poly([(-30, -84), (-6, -60), (-18, -44), (10, -34)], False), P(INK, stroke=3))
        cv.drawPath(poly([(30, -86), (8, -62), (24, -40)], False), P(INK, stroke=3))
    for r_ in range(4):
        for c_ in range(3):
            cv.drawRoundRect(skia.Rect.MakeXYWH(-30 + c_ * 22, -14 + r_ * 26, 16, 16), 4, 4, P((200, 200, 196)))
    cv.restore()


def obj_smart(cv, cx, cy, s, ang=0.0, lt=0.0):
    """smartphone moderno genérico (tela com ícones coloridos inventados)"""
    cv.save(); cv.translate(cx, cy); cv.rotate(ang * 57.3); cv.scale(s, s)
    body = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-90, -180, 90, 180), 28, 28)
    drop(cv, skia.Path().addRRect(body), 10, 110)
    cv.drawRRect(body, P((30, 32, 38))); cv.drawRRect(body, P(INK, stroke=6))
    scr = skia.Rect.MakeLTRB(-78, -166, 78, 166)
    cv.drawRoundRect(scr, 20, 20, P(shader=lin(0, -166, 0, 166, [(80, 140, 230), (150, 90, 200)])))
    cols = [(255, 210, 63), (46, 200, 120), (240, 90, 90), (255, 255, 255), (90, 200, 240), (255, 150, 60)]
    for i in range(12):
        x = -54 + (i % 3) * 54; y = -120 + (i // 3) * 62
        q = 0.85 + 0.15 * math.sin(lt * 4 + i)
        cv.drawRoundRect(skia.Rect.MakeXYWH(x - 18 * q, y - 18 * q, 36 * q, 36 * q), 9, 9, P(cols[i % 6]))
    cv.drawCircle(0, -150, 5, P(INK))
    cv.restore()


def obj_peixe(cv, x, y, s, ang=0.0, c=(196, 160, 104)):
    cv.save(); cv.translate(x, y); cv.rotate(ang); cv.scale(s, s)
    body = smooth([(-70, 0), (-30, -26), (30, -22), (60, 0), (30, 22), (-30, 26), (-70, 0)], True)
    fillstroke(cv, body, lin(0, -26, 0, 26, [shade(c, 30), shade(c, -30)]), 4)
    fillstroke(cv, poly([(55, 0), (90, -26), (84, 0), (90, 26)]), shade(c, -15), 4)
    cv.drawCircle(-46, -6, 6, P(INK))
    for k in range(3):
        cv.drawLine(-14 + k * 18, -16, -6 + k * 18, 16, P(shade(c, -50), stroke=3))
    cv.restore()


def obj_tv_pb(cv, cx, cy, s, lt, ligada=True):
    """televisor antigo de válvula, imagem preto e branco com chiado"""
    cv.save(); cv.translate(cx, cy); cv.scale(s, s)
    for lx in (-120, 120):
        cv.drawLine(lx, 190, lx * 1.25, 300, P(INK, stroke=12))
    cv.drawLine(-30, -200, -110, -330, P(INK, stroke=6)); cv.drawLine(30, -200, 110, -330, P(INK, stroke=6))
    cv.drawCircle(-110, -330, 9, P(INK)); cv.drawCircle(110, -330, 9, P(INK))
    rect(cv, -260, -200, 260, 200, lin(0, -200, 0, 200, [(150, 104, 66), (104, 70, 42)]), 8, 26)
    scr = skia.Rect.MakeLTRB(-215, -160, 125, 160)
    cv.drawRoundRect(scr, 40, 40, P((40, 40, 40)))
    cv.save(); cv.clipRRect(skia.RRect.MakeRectXY(scr, 40, 40), skia.ClipOp.kIntersect, True)
    if ligada:
        cv.drawRect(scr, P(shader=rad(-45, 0, 260, [(225, 225, 220), (120, 120, 118)])))
        r = random.Random(int(lt * 15))
        for k in range(160):
            x = r.uniform(-215, 125); y = r.uniform(-160, 160)
            g = r.randint(40, 255)
            cv.drawRect(skia.Rect.MakeXYWH(x, y, 6, 3), P((g, g, g), 150))
        yb = -160 + (lt * 260) % 320
        cv.drawRect(skia.Rect.MakeLTRB(-215, yb, 125, yb + 18), P(WHITE, 60))
    cv.restore()
    cv.drawRoundRect(scr, 40, 40, P(INK, stroke=8))
    for k, yy in enumerate((-90, 0)):
        cv.drawCircle(190, yy, 30, P((220, 210, 190))); cv.drawCircle(190, yy, 30, P(INK, stroke=5))
        cv.save(); cv.translate(190, yy); cv.rotate(lt * 40 * (1 if k else -1)); cv.drawLine(0, 0, 0, -24, P(INK, stroke=5)); cv.restore()
    for k in range(5):
        cv.drawLine(160, 70 + k * 20, 220, 70 + k * 20, P(INK, stroke=4))
    cv.restore()


def _chamas(cv, cx, base, w, h, T, n=9, seed=4):
    """fogo animado: línguas de chama sobrepostas + brasas"""
    r = random.Random(seed)
    for layer, (c0, c1, k) in enumerate([((255, 90, 30), (200, 30, 20), 1.0), ((255, 170, 40), (255, 90, 30), 0.72), ((255, 240, 150), (255, 190, 60), 0.45)]):
        for i in range(n):
            x = cx - w / 2 + w * (i + 0.5) / n + r.uniform(-20, 20)
            fl = math.sin(T * (7 + i) + i * 1.7) * 0.18 + math.sin(T * 13 + i) * 0.08
            hh = h * k * (0.55 + 0.45 * abs(math.sin(i * 2.1 + 0.3))) * (1 + fl)
            ww = w / n * 1.5 * k
            top = (x + math.sin(T * 5 + i) * 30 * k, base - hh)
            pth = skia.Path()
            pth.moveTo(x - ww / 2, base)
            pth.cubicTo(x - ww / 2, base - hh * 0.5, top[0] - ww * 0.2, top[1] + hh * 0.3, top[0], top[1])
            pth.cubicTo(top[0] + ww * 0.2, top[1] + hh * 0.3, x + ww / 2, base - hh * 0.5, x + ww / 2, base)
            pth.close()
            cv.drawPath(pth, P(shader=lin(0, base, 0, base - hh, [c1, c0]), a=235))
    for i in range(40):
        ph = (T * (0.5 + (i % 5) * 0.12) + i / 40) % 1
        x = cx + math.sin(i * 7.3) * w * 0.5 + math.sin(T * 2 + i) * 40
        cv.drawCircle(x, base - ph * h * 1.6, 5 * (1 - ph) + 1.5, P((255, 200, 80), int(255 * (1 - ph))))


def _fumaca(cv, cx, base, w, T, n=10, c=(70, 66, 64), a=150):
    for i in range(n):
        ph = (T * 0.18 + i / n) % 1
        x = cx + math.sin(i * 3.1) * w * 0.3 + ph * 200
        cv.drawCircle(x, base - ph * 900, 60 + ph * 170, P(c, int(a * (1 - ph)), blur=18))


def _operario(cv, x, base, s, lt, ph, faixa=True, marreta=False, cor=(64, 78, 104)):
    """operário de costas/frente (silhueta simples) com faixa na cabeça"""
    sw = math.sin(lt * 9 + ph) if marreta else 0
    rect(cv, x - 34 * s, base - 150 * s, x + 34 * s, base - 20 * s, cor, 4, 24 * s)
    for lx in (-18, 8):
        cv.drawRect(skia.Rect.MakeLTRB(x + lx * s, base - 30 * s, x + (lx + 10) * s, base), P((40, 40, 46)))
    hy = base - 176 * s
    cv.drawCircle(x, hy, 28 * s, P((232, 206, 176))); cv.drawCircle(x, hy, 28 * s, P(INK, stroke=4))
    cv.drawPath(smooth([(x - 28 * s, hy - 6 * s), (x - 20 * s, hy - 30 * s), (x + 20 * s, hy - 30 * s), (x + 28 * s, hy - 6 * s)]), P((30, 26, 24), stroke=10 * s))
    if faixa:
        cv.drawRect(skia.Rect.MakeLTRB(x - 29 * s, hy - 14 * s, x + 29 * s, hy - 2 * s), P(WHITE))
        cv.drawRect(skia.Rect.MakeLTRB(x - 8 * s, hy - 13 * s, x + 8 * s, hy - 3 * s), P(RED))
        cv.drawRect(skia.Rect.MakeLTRB(x - 29 * s, hy - 14 * s, x + 29 * s, hy - 2 * s), P(INK, stroke=2))
    if marreta:
        ang = -60 + 80 * (0.5 + 0.5 * sw)
        cv.save(); cv.translate(x + 26 * s, base - 120 * s); cv.rotate(ang)
        cv.drawLine(0, 0, 0, -110 * s, P((140, 100, 60), stroke=9 * s))
        rect(cv, -24 * s, -134 * s, 24 * s, -102 * s, (90, 92, 100), 3, 4)
        cv.restore()


# ---------------------------------------------------------------- cenas
def fogueira(fase='pilha', placa='GUMI · 1995', pers=None, pers_x=1640, noite=False, texto='', t_texto=0.3):
    """pátio da fábrica de Gumi: fileiras de operários com faixa, pilha de aparelhos.
    fase: 'pilha' (só a montanha), 'marreta' (marretadas e faíscas), 'fogo' (chamas e fumaça)"""
    track = _pers(pers, None)

    def f(cv, cam, lt, d, T):
        cam.layer(0.15)
        fogo = fase == 'fogo'
        sky = [(40, 30, 50), (150, 70, 50)] if fogo else ([(30, 36, 70), (90, 90, 130)] if noite else [(150, 190, 225), (235, 225, 205)])
        _bg(cv, sky, 760)
        if not fogo and not noite:
            for i, (x, y, s) in enumerate([(240, 160, 0.9), (1100, 110, 0.7), (1700, 190, 1.0)]):
                _cloud(cv, (x + T * 15) % (W + 300) - 150, y, s)
        cam.layer(0.4)
        obj_fabrica(cv, 260, 700, 1400, 300, T, (150, 150, 158))
        rect(cv, 720, 330, 1200, 400, (246, 238, 216), 5, 10)
        text(cv, placa, 960, 385, TF_ANTON, fit_size(placa, 440, 54), INK)
        cv.drawRect(skia.Rect.MakeLTRB(-300, 700, W + 300, H + 300), P(shader=lin(0, 700, 0, 1080, [(150, 146, 138), (110, 106, 100)])))
        # faixa vermelha "QUALIDADE EM PRIMEIRO LUGAR"
        rect(cv, 300, 560, 1620, 640, RED, 5, 4)
        text(cv, 'QUALIDADE EM PRIMEIRO LUGAR', 960, 620, TF_ANTON, 58, WHITE)
        for i in range(2):
            cv.drawLine(300 + i * 1320, 560, 300 + i * 1320, 700, P(INK, stroke=8))
        cam.layer(0.75)
        for row in range(2):
            for i in range(13):
                x = 60 + i * 150 + row * 75
                if 560 < x < 1360:
                    continue
                _operario(cv, x, 860 + row * 70, 0.8 + row * 0.12, T, i * 1.3 + row, True, fase == 'marreta' and (i + row) % 2 == 0,
                          (64, 78, 104) if (i + row) % 3 else (80, 90, 110))
        cam.layer(1.0)
        # pilha de aparelhos
        r = random.Random(11)
        pile = []
        for k in range(230):
            u = r.random(); hgt = (1 - abs(u - 0.5) * 2) ** 0.7
            x = 600 + u * 720
            y = 1010 - r.random() * 420 * hgt
            pile.append((y, x, r.uniform(-0.9, 0.9), r.random()))
        pile.sort()
        for y, x, a, kind in pile:
            if kind < 0.7:
                obj_celular90(cv, x, y, 0.5, a, quebrado=fase != 'pilha')
            else:
                rect(cv, x - 50, y - 32, x + 50, y + 32, (226, 222, 210), 4, 6)
        if fase == 'marreta':
            for k in range(3):
                tt = (lt * 1.6 + k / 3) % 1
                sparks(cv, 820 + k * 140, 720 - k * 40, tt, 0.0, 18, seed=k + int(lt * 1.6))
        if fogo:
            _fumaca(cv, 960, 600, 500, T, 10)
            k = ease_out(lt / 0.6)
            _chamas(cv, 960, 1000, 760 * k + 80, 680 * k + 60, T, 11)
            cv.drawRect(skia.Rect.MakeLTRB(*BG), P(shader=rad(960, 760, 1100, [(255, 140, 40, 90), (0, 0, 0, 0)])))
        if texto:
            pop_text(cv, texto, 960, 190, lt, t_texto, fit_size(texto, 1400, 120), YEL, 12)
        char_track(cv, lt, track, pers_x, 1075, 600)
    return f


def banca(placa='SAMSUNG SANGHOE', ano='1938', pers=None, pers_x=1560, dinheiro=None):
    """vendinha de 1938 em Daegu: peixe seco pendurado, caixotes de frutas e macarrão"""
    track = _pers(pers, None)

    def f(cv, cam, lt, d, T):
        cam.layer(0.15)
        _bg(cv, [(240, 200, 150), (250, 232, 200)], 700)
        for i, (x, y, s) in enumerate([(200, 150, 0.8), (1300, 110, 1.0)]):
            _cloud(cv, (x + T * 12) % (W + 300) - 150, y, s)
        cam.layer(0.35)
        for i in range(-1, 9):
            x = i * 260
            h = 220 + (i * 53) % 90
            fillstroke(cv, poly([(x, 700), (x, 700 - h), (x + 220, 700 - h), (x + 220, 700)]), lin(0, 700 - h, 0, 700, [(196, 176, 146), (160, 140, 112)]), 4)
            roof = poly([(x - 30, 700 - h), (x + 110, 700 - h - 70), (x + 250, 700 - h)])
            fillstroke(cv, roof, (70, 66, 70), 4)
        cv.drawRect(skia.Rect.MakeLTRB(-300, 700, W + 300, H + 300), P(shader=lin(0, 700, 0, 1080, [(186, 160, 120), (150, 126, 92)])))
        cam.layer(1.0)
        # barraca
        for px in (380, 1240):
            cv.drawRect(skia.Rect.MakeLTRB(px - 14, 260, px + 14, 900), P((120, 80, 50))); cv.drawRect(skia.Rect.MakeLTRB(px - 14, 260, px + 14, 900), P(INK, stroke=4))
        aw = poly([(320, 300), (1300, 300), (1360, 200), (260, 200)])
        fillstroke(cv, aw, (193, 39, 45), 6)
        for k in range(8):
            x0 = 260 + k * 137
            cv.drawPath(poly([(x0 + 20, 200), (x0 + 88, 200), (x0 + 78, 300), (x0 + 12, 300)]), P((246, 238, 216), 220))
        rect(cv, 460, 110, 1160, 195, (246, 238, 216), 6, 10)
        text(cv, placa, 810, 172, TF_ANTON, fit_size(placa, 640, 64), INK)
        cv.drawLine(380, 340, 1240, 340, P(INK, stroke=5))
        for k in range(7):
            x = 450 + k * 120
            sw = math.sin(T * 2 + k) * 0.15
            cv.drawLine(x, 340, x + sw * 40, 390, P(INK, stroke=3))
            obj_peixe(cv, x + sw * 60, 440, 0.8, 90 + sw * 40)
        # balcão
        rect(cv, 340, 700, 1280, 900, lin(0, 700, 0, 900, [(150, 104, 66), (110, 74, 44)]), 6, 8)
        for k in range(3):
            bx = 420 + k * 300
            rect(cv, bx, 600, bx + 240, 700, (176, 130, 84), 5, 4)
            cc = [(240, 120, 60), (230, 210, 120), (120, 170, 80)][k]
            for j in range(6):
                cv.drawCircle(bx + 30 + j * 36, 600 - (j % 2) * 16, 24, P(cc)); cv.drawCircle(bx + 30 + j * 36, 600 - (j % 2) * 16, 24, P(INK, stroke=3))
        text(cv, ano, 1640, 200, TF_ANTON, 120, YEL, stroke=12)
        if dinheiro:
            pop_text(cv, dinheiro, 1640, 330, lt, 0.3, 80, WHITE, 10)
        particles(cv, T, 26, 5, (255, 246, 225), 120)
        char_track(cv, lt, track, pers_x, 1075, 620)
    return f


def guerra(texto='', carimbo=None, t_carimbo=0.6, pers=None, pers_x=1600):
    """cidade em chamas à noite (sem gente ferida): prédios escuros, céu vermelho, fumaça"""
    track = _pers(pers, None)

    def f(cv, cam, lt, d, T):
        cam.layer(0.1)
        _bg(cv, [(30, 16, 26), (170, 50, 30)], 760)
        cam.layer(0.35)
        _fumaca(cv, 500, 700, 700, T, 8, (40, 30, 32), 170)
        _fumaca(cv, 1500, 700, 600, T + 2, 8, (40, 30, 32), 170)
        r = random.Random(5)
        for i in range(16):
            x = -260 + i * 150; h = r.randint(160, 420)
            fillstroke(cv, poly([(x, 760), (x, 760 - h), (x + 40, 760 - h - 20), (x + 90, 760 - h + 10), (x + 130, 760 - h), (x + 130, 760)]), (36, 28, 30), 3)
            for k in range(3):
                if r.random() < 0.5:
                    cv.drawRect(skia.Rect.MakeXYWH(x + 20 + k * 34, 760 - h + 40, 18, 24), P((255, 140, 50), int(160 + 90 * math.sin(T * 6 + i + k))))
        cam.layer(0.7)
        for x in (300, 1000, 1600):
            _chamas(cv, x, 780, 260, 260, T + x, 6, int(x))
        cv.drawRect(skia.Rect.MakeLTRB(-300, 770, W + 300, H + 300), P(shader=lin(0, 770, 0, 1080, [(60, 40, 36), (30, 22, 22)])))
        cam.layer(1.0)
        # armazém saqueado: caixas abertas e espalhadas
        rect(cv, 560, 520, 1360, 900, lin(0, 520, 0, 900, [(120, 96, 74), (80, 62, 48)]), 6, 4)
        fillstroke(cv, poly([(520, 530), (960, 400), (1400, 530)]), (90, 70, 56), 6)
        rect(cv, 820, 650, 1100, 900, (20, 16, 16), 5)
        for k, (x, y, a) in enumerate([(640, 930, -12), (1240, 950, 18), (980, 990, 6), (480, 1000, 30)]):
            obj_caixa(cv, x, y, 0.8, a / 57.3, txt='')
        if texto:
            pop_text(cv, texto, 960, 250, lt, 0.2, fit_size(texto, 1300, 130), WHITE, 12, slam=True)
        if carimbo:
            stamp(cv, 960, 640, carimbo, lt, t_carimbo, size=130)
        particles(cv, T, 50, 7, (255, 170, 80), 200, 2, 5, (30, 90))
        char_track(cv, lt, track, pers_x, 1075, 620)
    return f


def estrada(fase='vai', texto='', pers=None, pers_x=1640):
    """caminhonete antiga na estrada de terra para Busan com duas caixas de madeira.
    fase 'vai' = carro passa; 'some' = carro some na poeira e fica um ponto de interrogação"""
    track = _pers(pers, None)

    def f(cv, cam, lt, d, T):
        cam.layer(0.1)
        _bg(cv, [(200, 160, 120), (245, 220, 180)], 600)
        cam.layer(0.3)
        for i in range(-1, 6):
            x = i * 420 - (T * 20) % 420
            cv.drawPath(smooth([(x - 200, 640), (x, 430), (x + 200, 400), (x + 420, 640)], True), P((150, 140, 110)))
        cam.layer(0.6)
        cv.drawRect(skia.Rect.MakeLTRB(-300, 620, W + 300, H + 300), P(shader=lin(0, 620, 0, 1080, [(190, 160, 110), (150, 120, 80)])))
        rp = poly([(860, 620), (1060, 620), (1900, 1100), (20, 1100)])
        cv.drawPath(rp, P((176, 140, 96)))
        for k in range(10):
            y = 640 + ((k * 50 + T * 160) % 460)
            u = (y - 620) / 480
            cv.drawLine(960, y, 960, y + 20 + u * 30, P((235, 220, 190), stroke=4 + u * 12))
        text(cv, 'BUSAN →', 1560, 560, TF_ANTON, 60, WHITE, stroke=8)
        cv.drawLine(1500, 580, 1500, 680, P(INK, stroke=8))
        cam.layer(1.0)
        if fase == 'vai':
            x = -200 + ((lt / max(d, 1)) * 1600)
        else:
            x = 960 + lt * 260
        a_car = 255 if fase == 'vai' else int(255 * clamp(1 - lt / 1.0))
        if a_car > 10:
            lay = cv.saveLayerAlpha(None, a_car)
            y = 860
            rect(cv, x - 180, y - 110, x + 40, y + 10, (70, 100, 80), 5, 12)
            rect(cv, x + 40, y - 70, x + 190, y + 10, (70, 100, 80), 5, 12)
            rect(cv, x + 70, y - 60, x + 150, y - 20, (180, 210, 230), 4, 6)
            for k in range(2):
                obj_caixa(cv, x - 120 + k * 110, y - 150, 0.55, 0, txt='')
            cv.drawRect(skia.Rect.MakeLTRB(x - 175, y - 170, x + 30, y - 140), P((236, 230, 210)))
            for wx in (x - 120, x + 130):
                cv.save(); cv.translate(wx, y + 14); cv.rotate(T * 600)
                cv.drawCircle(0, 0, 40, P((40, 40, 40))); cv.drawCircle(0, 0, 18, P((170, 170, 170))); cv.drawLine(0, -18, 0, 18, P(INK, stroke=4))
                cv.restore()
            cv.restore()
        for k in range(10):
            ph = (T * 1.5 + k / 10) % 1
            cv.drawCircle(x - 200 - ph * 260, 880 - ph * 80, 30 + ph * 60, P((220, 200, 160), int(160 * (1 - ph)), blur=10))
        if fase == 'some':
            for k in range(14):
                ph = (lt * 0.8 + k / 14) % 1
                cv.drawCircle(960 + math.sin(k) * 300, 820 - ph * 200, 80 + ph * 80, P((220, 200, 160), int(150 * (1 - ph)), blur=14))
            question_marks(cv, lt, [(960, 620, '?')], 0.8, 220)
        if texto:
            pop_text(cv, texto, 960, 200, lt, 0.2, fit_size(texto, 1300, 120), WHITE, 12)
        char_track(cv, lt, track, pers_x, 1075, 600)
    return f


def cinzas(fase='cinzas', texto='', pers=None, pers_x=1620):
    """ruínas do moinho de arroz queimado. fase: 'fogo' (moinho queimando), 'cinzas' (caixas no meio das cinzas),
    'abre' (caixa abre e o dinheiro aparece intacto)"""
    track = _pers(pers, None)

    def f(cv, cam, lt, d, T):
        cam.layer(0.1)
        sky = [(40, 26, 30), (160, 70, 40)] if fase == 'fogo' else [(110, 110, 118), (190, 180, 170)]
        _bg(cv, sky, 700)
        cam.layer(0.4)
        cv.drawRect(skia.Rect.MakeLTRB(-300, 680, W + 300, H + 300), P(shader=lin(0, 680, 0, 1080, [(80, 74, 70), (50, 46, 44)])))
        # moinho (estrutura de vigas)
        for k, (x0, y0, x1, y1) in enumerate([(500, 700, 560, 340), (1420, 700, 1360, 360), (520, 420, 1400, 400), (600, 700, 900, 300), (1300, 700, 1050, 330)]):
            cv.drawLine(x0, y0, x1, y1, P((30, 24, 22), stroke=26))
        if fase != 'fogo':
            cv.drawLine(900, 300, 1000, 260, P((30, 24, 22), stroke=20))
        else:
            fillstroke(cv, poly([(460, 420), (960, 220), (1460, 420)]), (90, 70, 50), 6)
        cam.layer(0.8)
        if fase == 'fogo':
            _chamas(cv, 960, 720, 1000, 520, T, 11)
            _fumaca(cv, 960, 400, 800, T, 10, (40, 34, 34), 170)
        else:
            for k in range(8):
                ph = (T * 0.1 + k / 8) % 1
                cv.drawCircle(400 + k * 160, 640 - ph * 500, 50 + ph * 90, P((150, 146, 140), int(80 * (1 - ph)), blur=16))
        cam.layer(1.0)
        # monte de cinzas
        ash = smooth([(260, 960), (500, 820), (800, 780), (1120, 790), (1460, 840), (1700, 960)], False)
        pth = skia.Path(ash); pth.lineTo(1700, 1100); pth.lineTo(260, 1100); pth.close()
        fillstroke(cv, pth, lin(0, 780, 0, 1080, [(120, 114, 110), (70, 66, 64)]), 5)
        for k in range(30):
            x = 320 + (k * 53) % 1340; y = 840 + (k * 37) % 180
            cv.drawCircle(x, y, 4 + k % 4, P((255, 120, 40), int(120 + 120 * math.sin(T * 4 + k))))
        if fase in ('cinzas', 'abre'):
            glow = 0.5 + 0.5 * math.sin(T * 3)
            cv.drawCircle(960, 760, 330, P(shader=rad(960, 760, 330, [(255, 230, 150, int(130 * glow)), (0, 0, 0, 0)])))
            for k in range(2):
                bx = 830 + k * 260
                lid = -0.6 * ease_back((lt - 0.5) / 0.4) if (fase == 'abre' and k == 0) else 0
                obj_caixa(cv, bx, 760, 1.25, 0, txt='')
                for j in range(3):
                    cv.drawCircle(bx - 60 + j * 60, 720 + (j % 2) * 20, 10, P((40, 36, 34), 160))
            if fase == 'abre' and lt > 0.5:
                for k in range(16):
                    ph = ((lt - 0.5) * 0.9 + k / 16) % 1
                    x = 830 + math.sin(k * 2.3) * 220 * ph
                    y = 660 - ph * 520 + ph * ph * 300
                    cv.save(); cv.translate(x, y); cv.rotate(math.sin(T * 3 + k) * 40)
                    rect(cv, -56, -28, 56, 28, (150, 190, 140), 3, 4); text(cv, '₩', 0, 14, TF_ANTON, 40, (50, 100, 50))
                    cv.restore()
                pop_text(cv, 'INTACTO!', 960, 240, lt, 0.7, 150, YEL, 14, slam=True)
        if texto:
            pop_text(cv, texto, 960, 200 if fase != 'abre' else 380, lt, 0.2, fit_size(texto, 1300, 110), WHITE, 12)
        char_track(cv, lt, track, pers_x, 1075, 600)
    return f


def chip(texto='64K', legenda='', t_txt=0.3, fundo=(18, 40, 42), pers=None, pers_x=1640):
    """chip de memória gigante com trilhas acendendo"""
    track = _pers(pers, None)

    def f(cv, cam, lt, d, T):
        cam.layer(0.2)
        _bg(cv, [shade(fundo, 12), shade(fundo, -12)])
        r = random.Random(3)
        for i in range(40):
            y = r.randint(-100, 1180); x0 = r.randint(-300, 2200); L = r.randint(200, 700)
            cv.drawLine(x0, y, x0 + L, y, P((40, 140, 120), 120, stroke=4))
            cv.drawLine(x0 + L, y, x0 + L + 60, y - 60, P((40, 140, 120), 120, stroke=4))
            ph = (T * 0.6 + i / 40) % 1
            cv.drawCircle(x0 + L * ph, y, 7, P((120, 255, 210), int(220 * math.sin(ph * math.pi))))
        cam.layer(1.0)
        p = ease_back(lt / 0.35)
        cv.save(); cv.translate(860, 540); cv.scale(p * 0.85, p * 0.85); cv.rotate(math.sin(T) * 2)
        for k in range(10):
            for sgn in (-1, 1):
                rect(cv, -300 + k * 62, sgn * 300 - 26, -270 + k * 62, sgn * 300 + 26, (210, 200, 160), 4, 3)
                rect(cv, sgn * 300 - 26, -300 + k * 62, sgn * 300 + 26, -270 + k * 62, (210, 200, 160), 4, 3)
        body = poly([(-290, -290), (290, -290), (290, 290), (-290, 290)])
        drop(cv, body, 18, 140, (16, 22))
        fillstroke(cv, body, lin(-290, -290, 290, 290, [(70, 74, 80), (30, 32, 36)]), 8)
        cv.drawRect(skia.Rect.MakeLTRB(-200, -200, 200, 200), P((50, 54, 60)))
        cv.drawRect(skia.Rect.MakeLTRB(-200, -200, 200, 200), P((120, 255, 210), int(80 + 60 * math.sin(T * 4)), stroke=4))
        cv.drawCircle(-240, -240, 16, P((20, 20, 22)))
        if lt >= t_txt:
            q = ease_out((lt - t_txt) / 0.2)
            text(cv, texto, 0, 60, TF_ANTON, fit_size(texto, 360, 190) * (2 - q), YEL, stroke=12)
        cv.restore()
        if legenda:
            pop_text(cv, legenda, 860, 130, lt, t_txt + 0.3, fit_size(legenda, 1400, 80), WHITE, 9)
        particles(cv, T, 30, 8, (150, 255, 220), 140)
        char_track(cv, lt, track, pers_x, 1075, 620)
    return f


def tv_pb(ano='1970', texto='', pers=None, pers_x=1560, fundo=(206, 190, 160)):
    """sala dos anos 70 com o primeiro televisor preto e branco"""
    track = _pers(pers, None)

    def f(cv, cam, lt, d, T):
        cam.layer(0.2)
        _bg(cv, [fundo, shade(fundo, -30)])
        for x in range(-300, W + 300, 90):
            cv.drawRect(skia.Rect.MakeLTRB(x, -300, x + 45, 760), P(shade(fundo, -12)))
        cam.layer(0.5)
        rect(cv, 1450, 220, 1750, 470, (250, 246, 236), 6, 4)
        text(cv, ano, 1600, 380, TF_ANTON, 120, RED)
        cv.drawRect(skia.Rect.MakeLTRB(-300, 760, W + 300, H + 300), P(shader=lin(0, 760, 0, 1080, [(140, 96, 62), (100, 66, 40)])))
        cam.layer(1.0)
        p = ease_back(lt / 0.35)
        obj_tv_pb(cv, 820, 560, 1.05 * (0.6 + 0.4 * p), T)
        if texto:
            pop_text(cv, texto, 820, 175, lt, 0.3, fit_size(texto, 1200, 100), WHITE, 12)
        char_track(cv, lt, track, pers_x, 1075, 600)
    return f


def loja(t_poeira=0.4, pers=None, pers_x=1620, texto='', destaque='SAMSUNG'):
    """loja de eletrônicos americana: TVs brilhando na vitrine, a caixa da Samsung empoeirada no canto"""
    track = _pers(pers, None)

    def f(cv, cam, lt, d, T):
        cam.layer(0.2)
        _bg(cv, [(236, 238, 244), (200, 204, 214)])
        cam.layer(0.5)
        for row, y in enumerate((260, 560)):
            rect(cv, 80, y + 170, 1500, y + 200, (150, 120, 90), 5)
            for k in range(4):
                x = 140 + k * 340
                rect(cv, x, y, x + 280, y + 170, (30, 30, 34), 6, 10)
                cv.drawRect(skia.Rect.MakeLTRB(x + 18, y + 16, x + 262, y + 152), P(shader=lin(x, y, x + 280, y + 170, [(80 + 60 * math.sin(T * 2 + k + row), 160, 230), (230, 120 + 60 * math.sin(T * 3 + k), 160)])))
                cv.drawCircle(x + 140 + math.sin(T * 2 + k) * 60, y + 84, 26, P(WHITE, 120))
                text(cv, ['SONY', 'PHILIPS', 'GE', 'JAPÃO'][k % 4] if False else '', x + 140, y + 100, TF_ANTON, 40, WHITE)
        for k in range(6):
            sx = 200 + k * 260
            cv.drawPath(poly([(sx, -300), (sx + 80, -300), (sx + 200, 900), (sx - 120, 900)]), P((255, 250, 220), 30))
        cv.drawRect(skia.Rect.MakeLTRB(-300, 900, W + 300, H + 300), P((120, 110, 104)))
        cam.layer(1.0)
        # canto escuro com a caixa empoeirada
        cv.drawRect(skia.Rect.MakeLTRB(1520, -300, W + 300, H + 300), P(shader=lin(1520, 0, 1920, 0, [(90, 84, 80), (50, 46, 44)])))
        obj_caixa(cv, 1720, 860, 1.3, -0.05, txt='')
        text(cv, destaque, 1720, 870, TF_ANTON, 44, INK)
        for k in range(30):
            x = 1600 + (k * 37) % 260; y = 760 + (k * 29) % 160
            cv.drawCircle(x, y, 3 + k % 3, P((210, 200, 180), 200))
        if lt > t_poeira:
            for k in range(12):
                ph = ((lt - t_poeira) * 0.4 + k / 12) % 1
                cv.drawCircle(1640 + (k * 23) % 180 + math.sin(T + k) * 20, 700 - ph * 400, 4, P((230, 220, 200), int(200 * (1 - ph))))
            web = [(1540, 640), (1650, 700), (1540, 760)]
            cv.drawPath(poly(web, False), P(WHITE, 150, stroke=2))
            cv.drawLine(1540, 640, 1640, 760, P(WHITE, 120, stroke=2))
            arrow(cv, 1300, 500, 1600, 760, lt, t_poeira, RED, 20)
        if texto:
            pop_text(cv, texto, 760, 175, lt, 0.3, fit_size(texto, 1200, 100), RED, 12)
        char_track(cv, lt, track, pers_x, 1075, 600)
    return f


def presente(fase='abre', pers=None, pers_x=1600, texto=''):
    """caixa de presente de Ano-Novo abre e sai o celular; fase 'defeito' = fumaça, tela piscando e X vermelho"""
    track = _pers(pers, None)

    def f(cv, cam, lt, d, T):
        cam.layer(0.2)
        _bg(cv, [(40, 50, 90), (90, 70, 130)])
        r = random.Random(2)
        for i in range(40):
            x = r.uniform(-300, 2200); y = r.uniform(-200, 900)
            cv.drawCircle(x, (y + T * 40) % 1300 - 200, r.uniform(3, 8), P([(255, 210, 63), (255, 120, 120), (140, 220, 255)][i % 3], 200))
        cam.layer(1.0)
        cv.drawOval(skia.Rect.MakeLTRB(560, 900, 1160, 960), P((0, 0, 0), 90, blur=10))
        rect(cv, 610, 650, 1110, 930, RED, 6, 10)
        cv.drawRect(skia.Rect.MakeLTRB(830, 650, 890, 930), P(YEL)); cv.drawRect(skia.Rect.MakeLTRB(830, 650, 890, 930), P(INK, stroke=4))
        k = ease_back((lt - 0.2) / 0.35) if fase == 'abre' else 1
        cv.save(); cv.translate(860 + 420 * k, 650 + 230 * k); cv.rotate(28 * k)
        rect(cv, -270, -70, 270, 0, shade(RED, 20), 6, 10)
        cv.drawRect(skia.Rect.MakeLTRB(-30, -70, 30, 0), P(YEL))
        cv.restore()
        rise = ease_out((lt - 0.35) / 0.4) if fase == 'abre' else 1
        if rise > 0:
            glitch = fase == 'defeito' and int(T * 10) % 3 == 0
            tela = (40, 40, 40) if glitch else (150, 190, 130)
            sh = random.Random(int(T * 20)).uniform(-6, 6) if fase == 'defeito' else 0
            obj_celular90(cv, 860 + sh, 760 - 320 * rise, 1.6, math.sin(T * 2) * 0.06, quebrado=fase == 'defeito', tela=tela)
        if fase == 'defeito':
            _fumaca(cv, 860, 380, 200, T, 6, (90, 90, 96), 150)
            q = ease_out((lt - 0.4) / 0.2)
            if lt > 0.4:
                cv.save(); cv.translate(860, 440); cv.scale(q * 1.0, q * 1.0)
                cv.drawLine(-180, -180, 180, 180, P(INK, stroke=60)); cv.drawLine(180, -180, -180, 180, P(INK, stroke=60))
                cv.drawLine(-180, -180, 180, 180, P(RED, stroke=40)); cv.drawLine(180, -180, -180, 180, P(RED, stroke=40))
                cv.restore()
        else:
            sparks(cv, 860, 520, lt, 0.5, 30)
        if texto:
            pop_text(cv, texto, 860, 150, lt, 0.3, fit_size(texto, 1300, 110), WHITE, 12)
        char_track(cv, lt, track, pers_x, 1075, 620)
    return f


def hotel(cartaz='MUDEM TUDO', sub='MENOS A ESPOSA E OS FILHOS', t_cartaz=0.3, pers=None, pers_x=1620, executivos=True):
    """salão de hotel em Frankfurt: palco, púlpito, plateia de executivos de costas, telão com a frase"""
    track = _pers(pers, None)

    def f(cv, cam, lt, d, T):
        cam.layer(0.2)
        _bg(cv, [(70, 40, 40), (40, 24, 26)])
        for x in range(-300, W + 300, 160):
            cv.drawRect(skia.Rect.MakeLTRB(x, -300, x + 80, 700), P((90, 50, 50), 160))
        for x in (200, 960, 1720):
            cv.drawCircle(x, 60, 40, P((255, 230, 160), int(200 + 50 * math.sin(T * 2 + x))))
            cv.drawCircle(x, 60, 90, P((255, 230, 160), 60, blur=20))
        cam.layer(0.5)
        rect(cv, 420, 90, 1500, 470, (20, 24, 34), 8, 10)
        if lt >= t_cartaz:
            q = ease_out((lt - t_cartaz) / 0.18)
            text(cv, cartaz, 960, 290, TF_ANTON, fit_size(cartaz, 980, 170) * (2 - q), YEL, stroke=10)
        if sub and lt >= t_cartaz + 0.5:
            pop_text(cv, sub, 960, 410, lt, t_cartaz + 0.5, fit_size(sub, 980, 70), WHITE, 6)
        rect(cv, -300, 600, W + 300, 700, (110, 70, 50), 6)
        cv.drawCircle(960, 530, 34, P((232, 206, 176))); cv.drawCircle(960, 530, 34, P(INK, stroke=4))
        cv.drawPath(smooth([(926, 522), (934, 492), (986, 492), (994, 522)]), P((30, 26, 24), stroke=12))
        rect(cv, 910, 560, 1010, 640, (40, 40, 48), 4, 20)
        rect(cv, 880, 590, 1040, 700, (130, 86, 56), 6, 6)
        cv.drawRect(skia.Rect.MakeLTRB(-300, 700, W + 300, H + 300), P(shader=lin(0, 700, 0, 1080, [(80, 40, 40), (50, 26, 26)])))
        cam.layer(1.0)
        if executivos:
            for row in range(2):
                for i in range(12):
                    x = 60 + i * 170 + row * 85
                    y = 900 + row * 110
                    nod = math.sin(T * 1.5 + i * 0.7 + row) * 5
                    rect(cv, x - 70, y - 60 + nod, x + 70, y + 100, (40, 44, 56), 5, 40)
                    cv.drawCircle(x, y - 90 + nod, 46, P((40, 34, 30))); cv.drawCircle(x, y - 90 + nod, 46, P(INK, stroke=4))
        char_track(cv, lt, track, pers_x, 1075, 620)
    return f


def ranking(itens=(('SAMSUNG', 1), ('NOKIA', 2)), titulo='CELULARES · 2012', t_passo=0.4, fundo=(29, 53, 87), pers=None, pers_x=1660):
    """pódio/ranking: barras subindo, o primeiro ganha coroa"""
    track = _pers(pers, None)

    def f(cv, cam, lt, d, T):
        cam.layer(0.3)
        _bg(cv, [shade(fundo, 15), shade(fundo, -20)])
        cv.save(); cv.translate(800, 380); cv.rotate(T * 6)
        for k in range(16):
            cv.drawPath(poly([(0, 0), (1600, -80), (1600, 80)]), P(WHITE, 18)); cv.rotate(22.5)
        cv.restore()
        cam.layer(1.0)
        text(cv, titulo, 800, 150, TF_ANTON, fit_size(titulo, 1200, 100), WHITE, stroke=10)
        n = len(itens)
        for i, (nm, pos) in enumerate(itens):
            t0 = 0.2 + i * t_passo
            k = ease_out((lt - t0) / 0.5)
            if k <= 0:
                continue
            x = 800 + (i - (n - 1) / 2) * 420
            hgt = (500 if pos == 1 else 320 if pos == 2 else 220) * k
            c = YEL if pos == 1 else (200, 204, 214)
            rect(cv, x - 150, 960 - hgt, x + 150, 960, lin(0, 960 - hgt, 0, 960, [shade(c, 20), shade(c, -40)]), 7, 8)
            text(cv, f'{pos}º', x, 960 - hgt + 110, TF_ANTON, 110, INK)
            text(cv, nm, x, 960 - hgt - 30, TF_ANTON, fit_size(nm, 380, 80), WHITE, stroke=9)
            if pos == 1 and k > 0.95:
                cy = 960 - hgt - 170 + math.sin(T * 3) * 8
                crown = poly([(x - 90, cy + 40), (x - 90, cy - 30), (x - 45, cy + 5), (x, cy - 55), (x + 45, cy + 5), (x + 90, cy - 30), (x + 90, cy + 40)])
                fillstroke(cv, crown, lin(0, cy - 55, 0, cy + 40, [(255, 236, 120), (230, 170, 30)]), 6)
                sparks(cv, x, cy, lt, t0 + 0.5, 26)
        particles(cv, T, 30, 4, WHITE, 120)
        char_track(cv, lt, track, pers_x, 1075, 620)
    return f


def celular_hoje(texto='', sub='', pers=None, pers_x=1600, fundo=(46, 140, 87)):
    """smartphone moderno flutuando + texto"""
    track = _pers(pers, None)

    def f(cv, cam, lt, d, T):
        cam.layer(0.3)
        _bg(cv, [shade(fundo, 30), shade(fundo, -40)])
        cv.save(); cv.translate(760, 520); cv.rotate(T * 10)
        for k in range(16):
            cv.drawPath(poly([(0, 0), (1600, -90), (1600, 90)]), P(WHITE, 24)); cv.rotate(22.5)
        cv.restore()
        cam.layer(1.0)
        p = ease_back(lt / 0.35)
        obj_smart(cv, 760, 610 + math.sin(T * 2.4) * 16, 1.55 * (0.5 + 0.5 * p), math.sin(T * 1.3) * 0.06, T)
        if texto:
            pop_text(cv, texto, 760, 150, lt, 0.25, fit_size(texto, 1300, 120), WHITE, 12)
        if sub:
            pop_text(cv, sub, 760, 250, lt, 0.5, fit_size(sub, 1300, 70), YEL, 8)
        particles(cv, T, 40, 13, (255, 240, 200), 150)
        char_track(cv, lt, track, pers_x, 1075, 620)
    return f
