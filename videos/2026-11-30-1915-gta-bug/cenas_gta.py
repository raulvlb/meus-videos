"""Cenas novas do vídeo do GTA (mesmo estilo do kit: contorno preto, gradientes, paralaxe, nada parado).
Sem logotipos e sem personagens de jogos reais: só nomes escritos na fonte do canal e objetos genéricos."""
import math, random
import skia
from engine import *
from cenas import char_track, _pers, obj_fabrica, obj_predio, _cloud, obj_caixa, obj_carro

BG = (-300, -300, W + 300, H + 300)


def _bg(cv, cols, y1=H, y0=0):
    cv.drawRect(skia.Rect.MakeLTRB(*BG), P(shader=lin(0, y0, 0, y1, cols)))


def _chuva(cv, T, n=90, a=110, seed=3):
    r = random.Random(seed)
    for k in range(n):
        x0 = r.uniform(-200, W + 200); sp = r.uniform(900, 1400); ph = r.random()
        y = ((T * sp / H + ph) % 1) * (H + 300) - 150
        x = x0 - (y * 0.18)
        cv.drawLine(x, y, x - 10, y + 46, P((200, 215, 235), a, stroke=3))


# ---------------------------------------------------------------- carros vistos de cima
def carro_top(cv, x, y, ang, c=(255, 200, 40), policia=False, T=0.0, s=1.7):
    cv.save(); cv.translate(x, y); cv.rotate(math.degrees(ang)); cv.scale(s, s)
    cv.drawRoundRect(skia.Rect.MakeLTRB(-34, -18, 38, 22), 10, 10, P((0, 0, 0), 90, blur=4))
    body = c if not policia else (240, 240, 244)
    rect(cv, -36, -20, 36, 20, body, 4, 9)
    rect(cv, -14, -15, 14, 15, shade(body, -40), 3, 5)          # teto
    rect(cv, 16, -15, 26, 15, (120, 170, 210), 3, 3)             # para-brisa
    if policia:
        rect(cv, -36, -20, -12, 20, (30, 40, 80), 4, 6)
        on = int(T * 8) % 2
        cv.drawRect(skia.Rect.MakeLTRB(-6, -14, 4, -1), P((230, 40, 40) if on else (90, 20, 20)))
        cv.drawRect(skia.Rect.MakeLTRB(-6, 1, 4, 14), P((60, 110, 255) if not on else (20, 30, 90)))
        cv.drawCircle(0, 0, 70, P((230, 40, 40) if on else (60, 110, 255), 50, blur=18))
    cv.restore()


def _cidade_top(cv, x0, y0, x1, y1, seed=5, ox=0.0, oy=0.0):
    """cidade pixelada vista de cima (quadras, ruas, telhados). ox/oy = rolagem"""
    cv.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), P((70, 74, 80)))
    r = random.Random(seed)
    bw, bh, rw = 300, 230, 90
    sx = -((ox % (bw + rw)))
    sy = -((oy % (bh + rw)))
    i0 = int(ox // (bw + rw)); j0 = int(oy // (bh + rw))
    for j in range(-1, 7):
        for i in range(-1, 8):
            bx = x0 + sx + i * (bw + rw) + rw
            by = y0 + sy + j * (bh + rw) + rw
            rr = random.Random((i + i0) * 7919 + (j + j0) * 104729 + seed)
            kind = rr.random()
            cv.drawRect(skia.Rect.MakeXYWH(bx - 8, by - 8, bw + 16, bh + 16), P((150, 150, 146)))   # calçada
            if kind < 0.18:
                cv.drawRect(skia.Rect.MakeXYWH(bx, by, bw, bh), P((84, 150, 80)))                    # praça
                for k in range(5):
                    cv.drawCircle(bx + rr.uniform(30, bw - 30), by + rr.uniform(30, bh - 30), 26, P((52, 112, 56)))
                    cv.drawCircle(bx + rr.uniform(30, bw - 30), by + rr.uniform(30, bh - 30), 26, P(INK, stroke=3))
            else:
                for k in range(2):
                    for m in range(2):
                        col = rr.choice([(180, 92, 70), (110, 120, 140), (200, 170, 110), (90, 100, 110), (150, 70, 90)])
                        l = bx + k * bw / 2 + 6; t = by + m * bh / 2 + 6
                        rect(cv, l, t, l + bw / 2 - 12, t + bh / 2 - 12, col, 4, 3)
                        cv.drawRect(skia.Rect.MakeLTRB(l + 12, t + 12, l + 40, t + 34), P(shade(col, -35)))
    # faixas das ruas
    for j in range(-1, 7):
        yy = y0 + sy + j * (bh + rw) + rw / 2
        for k in range(30):
            xx = x0 + ((k * 80 - ox * 0.0) % (x1 - x0 + 80)) - 40
            cv.drawRect(skia.Rect.MakeXYWH(xx, yy - 3, 40, 6), P((240, 220, 120), 200))


def tela(fase='calmo', texto='', t_texto=0.25, pers=None, pers_x=1700, sub=''):
    """monitor de tubo (CRT) com o jogo visto de cima.
    fase: 'calmo' (viatura segue educada), 'bug' (viaturas enlouquecem e batem),
    'crash' (tela trava, glitch e janela de erro), 'fuga' (o jogador vira o fugitivo)"""
    track = _pers(pers, None)

    def f(cv, cam, lt, d, T):
        cam.layer(0.2)
        _bg(cv, [(36, 44, 70), (18, 20, 32)])
        for k in range(9):
            cv.drawRect(skia.Rect.MakeXYWH(-300 + k * 280, -300, 140, H + 600), P(WHITE, 8))
        cam.layer(0.6)
        # gabinete do monitor
        L, Tp, R, B = 300, 70, 1620, 990
        cv.drawRoundRect(skia.Rect.MakeLTRB(L - 20, Tp - 10, R + 40, B + 50), 50, 50, P((0, 0, 0), 120, blur=20))
        rect(cv, L, Tp, R, B, (214, 204, 180), 7, 46)
        rect(cv, L + 40, Tp + 40, R - 40, B - 90, (30, 30, 30), 6, 34)
        cv.drawCircle(R - 90, B - 45, 14, P((80, 220, 90) if int(T * 2) % 2 else (40, 120, 50)))
        for k in range(6):
            cv.drawLine(L + 80 + k * 26, B - 60, L + 80 + k * 26, B - 30, P(shade((214, 204, 180), -40), stroke=6))
        sl, st, sr, sb = L + 70, Tp + 70, R - 70, B - 120
        cv.save()
        cv.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(sl, st, sr, sb), 26, 26), True)
        shake = 0
        if fase == 'bug':
            shake = math.sin(lt * 50) * 9
        cv.translate(shake, shake * 0.6)
        frozen = fase == 'crash'
        tt = 0.6 if frozen else lt
        spd = 330 if fase in ('fuga', 'bug') else 170
        ox = tt * spd
        _cidade_top(cv, sl - 40, st - 40, sr + 40, sb + 40, seed=7, ox=ox, oy=60)
        cy = st + 45 + 90 + 230 + 45 - 60 + (60 % 320)
        cy = (st + sb) / 2 + 10
        # a rua principal passa no meio: forçamos uma faixa de asfalto
        cv.drawRect(skia.Rect.MakeLTRB(sl - 40, cy - 48, sr + 40, cy + 48), P((70, 74, 80)))
        for k in range(26):
            xx = sl + ((k * 90 - ox) % (sr - sl + 90)) - 45
            cv.drawRect(skia.Rect.MakeXYWH(xx, cy - 4, 46, 8), P((240, 220, 120)))
        px = (sl + sr) / 2 + 120
        cor_jog = (255, 200, 40) if fase != 'fuga' else (214, 50, 50)
        if fase == 'calmo':
            carro_top(cv, px + 260, cy + 22, 0, (90, 140, 90), T=T)               # criminoso à frente
            carro_top(cv, px - 60, cy - 22, 0, cor_jog, policia=True, T=T)        # jogador = policial
            carro_top(cv, px - 380 - math.sin(lt * 2) * 14, cy - 22, 0, (120, 120, 200), T=T)
        elif fase in ('bug', 'crash'):
            carro_top(cv, px, cy, 0.08 * math.sin(lt * 9), cor_jog, T=T)
            for k, (a0, dist) in enumerate([(math.pi, 300), (0.6, 270), (-0.9, 280), (2.3, 300), (-2.4, 260)]):
                ph = (lt * 2.4 + k * 0.37) % 1 if not frozen else 0.5
                ram = 1 - abs(math.sin(ph * math.pi)) * 0.72
                ang = a0 + (math.sin(lt * 3 + k) * 0.25 if not frozen else 0)
                x = px + math.cos(ang) * dist * ram
                y = cy + math.sin(ang) * dist * ram * 0.8
                carro_top(cv, x, y, ang + math.pi + math.sin(lt * 7 + k) * 0.3, policia=True, T=T if not frozen else 0.2)
                if not frozen and ram < 0.42:
                    sparks(cv, (x + px) / 2, (y + cy) / 2, (ph * 3) % 1, 0.0, 14, seed=k + int(lt * 3))
        elif fase == 'fuga':
            wob = math.sin(lt * 4) * 26
            carro_top(cv, px + 60, cy + wob * 0.5, math.sin(lt * 4) * 0.12, cor_jog, T=T)
            for k in range(3):
                carro_top(cv, px - 240 - k * 200, cy + math.sin(lt * 4 - (k + 1) * 0.9) * 30, math.sin(lt * 4 - k) * 0.15,
                          policia=True, T=T + k * 0.1)
        # efeitos de tubo
        for y in range(int(st), int(sb), 6):
            cv.drawRect(skia.Rect.MakeLTRB(sl, y, sr, y + 2), P((0, 0, 0), 45))
        if frozen:
            r = random.Random(int(lt * 12))
            for k in range(7):
                yy = r.uniform(st, sb); hh = r.uniform(8, 60)
                cv.drawRect(skia.Rect.MakeLTRB(sl, yy, sr, yy + hh), P(r.choice([(255, 0, 80), (0, 255, 200), (255, 255, 255)]), 70))
            if lt > 0.25:
                q = ease_back((lt - 0.25) / 0.25)
                cv.save(); cv.translate((sl + sr) / 2, (st + sb) / 2); cv.scale(q, q)
                rect(cv, -380, -150, 380, 150, (200, 200, 200), 6, 4)
                cv.drawRect(skia.Rect.MakeLTRB(-380, -150, 380, -95), P((20, 30, 140)))
                text(cv, 'ERRO', -360, -110, TF_TYPE, 40, WHITE, align='l')
                text(cv, 'O PROGRAMA PAROU', 0, -10, TF_TYPE, 52, INK)
                text(cv, 'DE RESPONDER', 0, 50, TF_TYPE, 52, INK)
                rect(cv, -80, 82, 80, 130, (220, 220, 220), 4, 4)
                text(cv, 'OK', 0, 122, TF_TYPE, 36, INK)
                cv.restore()
        cv.drawRect(skia.Rect.MakeLTRB(sl, st, sr, sb), P(shader=rad((sl + sr) / 2, (st + sb) / 2, 900, [(0, 0, 0, 0), (0, 0, 0, 0), (0, 0, 0, 150)], [0, 0.6, 1])))
        cv.restore()
        cv.drawPath(smooth([(sl + 60, st + 40), (sl + 380, st + 30), (sl + 600, st + 60)]), P(WHITE, 60, stroke=18))
        cam.layer(1.0)
        if texto:
            pop_text(cv, texto, 960, 200, lt, t_texto, fit_size(texto, 1400, 120), YEL, 12)
        if sub:
            pop_text(cv, sub, 960, 1040, lt, t_texto + 0.3, fit_size(sub, 1400, 64), WHITE, 9)
        char_track(cv, lt, track, pers_x, 1075, 560)
    return f


# ---------------------------------------------------------------- estúdio dos anos 90
def _dev(cv, x, base, s, lt, ph, cor=(60, 74, 110)):
    """programador de costas na cadeira, digitando"""
    cv.save(); cv.translate(x, base); cv.scale(s, s)
    rect(cv, -70, -40, 70, 0, (50, 50, 56), 5, 10)                  # assento
    rect(cv, -60, -210, 60, -40, (40, 40, 46), 5, 18)              # encosto
    body = smooth([(-75, -40), (-80, -170), (-50, -230), (50, -230), (80, -170), (75, -40)], True)
    fillstroke(cv, body, cor, 5)
    cv.drawCircle(0, -275, 52, P((70, 50, 40))); cv.drawCircle(0, -275, 52, P(INK, stroke=5))
    k = math.sin((lt + ph) * 18) * 6
    cv.drawLine(-60, -150, -90, -230 + k, P(cor, stroke=26)); cv.drawLine(60, -150, 90, -230 - k, P(cor, stroke=26))
    cv.restore()


def _crt_mini(cv, cx, cy, s, lt, modo='jogo', seed=1):
    cv.save(); cv.translate(cx, cy); cv.scale(s, s)
    rect(cv, -150, -120, 150, 120, (214, 204, 180), 6, 18)
    rect(cv, -60, 120, 60, 150, (190, 180, 158), 5, 4)
    scr = skia.Rect.MakeLTRB(-120, -92, 120, 86)
    if modo == 'erro':
        cv.drawRect(scr, P((20, 30, 140)))
        text(cv, 'ERRO', 0, 10, TF_TYPE, 46, WHITE)
    elif modo == 'codigo':
        cv.drawRect(scr, P((10, 20, 14)))
        r = random.Random(seed)
        for k in range(8):
            w = r.uniform(60, 200)
            if (lt * 4 + k) % 9 > 1:
                cv.drawRect(skia.Rect.MakeXYWH(-108, -80 + k * 20, w, 8), P((90, 230, 120)))
    else:
        cv.save(); cv.clipRect(scr)
        cv.drawRect(scr, P((70, 74, 80)))
        for k in range(4):
            cv.drawRect(skia.Rect.MakeXYWH(-110 + k * 62, -80, 46, 60), P((180, 92, 70)))
            cv.drawRect(skia.Rect.MakeXYWH(-110 + k * 62, 20, 46, 60), P((110, 120, 140)))
        x = -120 + ((lt * 80 + seed * 40) % 240)
        cv.drawRect(skia.Rect.MakeXYWH(x, -10, 18, 10), P((255, 200, 40)))
        cv.drawRect(skia.Rect.MakeXYWH(x - 40, -10, 18, 10), P(WHITE))
        cv.restore()
    for y in range(-92, 86, 6):
        cv.drawRect(skia.Rect.MakeLTRB(-120, y, 120, y + 2), P((0, 0, 0), 50))
    cv.drawRect(scr, P(INK, stroke=5))
    cv.restore()


def estudio(texto='', t_texto=0.25, placa='DUNDEE · 1995', modo='jogo', pers=None, pers_x=1650, noite=True, sub=''):
    """escritório apertado de estúdio de games dos anos 90: janela com chuva da Escócia,
    mesas com monitores de tubo, caixas de pizza, programadores de costas"""
    track = _pers(pers, None)

    def f(cv, cam, lt, d, T):
        cam.layer(0.1)
        _bg(cv, [(70, 62, 70), (46, 40, 48)])
        cam.layer(0.25)
        # janela com chuva
        rect(cv, 140, 90, 760, 520, (40, 50, 70) if noite else (150, 165, 185), 10, 6)
        cv.save(); cv.clipRect(skia.Rect.MakeLTRB(150, 100, 750, 510))
        for k in range(7):
            obj_predio(cv, 120 + k * 95, 520, 80, 120 + (k * 53) % 180, (60, 66, 84) if noite else (120, 126, 140), True, '', T)
        _chuva(cv, T, 40, 140)
        cv.restore()
        cv.drawLine(450, 90, 450, 520, P(INK, stroke=10)); cv.drawLine(140, 305, 760, 305, P(INK, stroke=10))
        # mural de papéis
        rect(cv, 900, 120, 1780, 470, (176, 140, 96), 7, 6)
        r = random.Random(4)
        for k in range(9):
            x = 940 + (k % 5) * 168; y = 150 + (k // 5) * 160
            cv.save(); cv.translate(x + 60, y + 60); cv.rotate(r.uniform(-6, 6))
            rect(cv, -60, -60, 60, 60, r.choice([(255, 236, 140), (250, 250, 240), (200, 230, 255)]), 3, 2)
            for m in range(3):
                cv.drawLine(-44, -30 + m * 24, r.uniform(0, 44), -30 + m * 24, P(INK, 160, stroke=4))
            cv.restore()
            cv.drawCircle(x + 60, y + 8, 7, P(RED))
        text(cv, placa, 1340, 455, TF_ANTON, fit_size(placa, 800, 50), WHITE, stroke=6)
        cam.layer(0.6)
        cv.drawRect(skia.Rect.MakeLTRB(-300, 700, W + 300, 760), P((120, 84, 52)))
        cv.drawRect(skia.Rect.MakeLTRB(-300, 760, W + 300, H + 300), P(shader=lin(0, 760, 0, H, [(84, 80, 92), (60, 56, 66)])))
        for i, x in enumerate([260, 700, 1140, 1580]):
            m = modo if (modo != 'misto') else ['jogo', 'codigo', 'erro', 'jogo'][i]
            _crt_mini(cv, x, 560, 0.9, T, m, seed=i)
        rect(cv, 1760, 640, 1960, 700, (230, 200, 150), 5, 4)   # caixas de pizza
        rect(cv, 1770, 600, 1950, 640, (230, 200, 150), 5, 4)
        cam.layer(0.95)
        for i, x in enumerate([260, 700, 1140, 1580]):
            if i == 3 and track:
                continue
            _dev(cv, x, 1030, 0.95, T, i * 0.7, [(60, 74, 110), (120, 60, 60), (70, 110, 80), (110, 90, 60)][i])
        cam.layer(1.0)
        if texto:
            pop_text(cv, texto, 960, 200, lt, t_texto, fit_size(texto, 1400, 120), YEL, 12)
        if sub:
            pop_text(cv, sub, 960, 1040, lt, t_texto + 0.3, fit_size(sub, 1400, 64), WHITE, 9)
        char_track(cv, lt, track, pers_x, 1075, 600)
    return f


# ---------------------------------------------------------------- fábrica da Timex
def fabrica_relogio(fase='aberta', placa='TIMEX · DUNDEE', pers=None, pers_x=1600, texto='', t_texto=0.3):
    """fábrica de relógios e computadores na chuva. fase 'aberta' (chaminés, operários entrando)
    ou 'fechada' (portão com corrente e placa DEMISSÕES)"""
    track = _pers(pers, None)

    def f(cv, cam, lt, d, T):
        cam.layer(0.15)
        _bg(cv, [(110, 120, 135), (170, 175, 180)], 700)
        for x, y, s in [(200, 150, 1.0), (900, 100, 0.8), (1600, 170, 1.1)]:
            _cloud(cv, (x + T * 10) % (W + 300) - 150, y, s, 230)
        cam.layer(0.4)
        obj_fabrica(cv, 260, 760, 1400, 340, T, (150, 110, 96))
        # relógio gigante na fachada
        cx, cy = 960, 520
        cv.drawCircle(cx, cy, 90, P((246, 240, 225))); cv.drawCircle(cx, cy, 90, P(INK, stroke=8))
        for k in range(12):
            a = k * math.pi / 6
            cv.drawLine(cx + math.cos(a) * 70, cy + math.sin(a) * 70, cx + math.cos(a) * 82, cy + math.sin(a) * 82, P(INK, stroke=5))
        a1 = T * 1.2; a2 = T * 0.1
        cv.drawLine(cx, cy, cx + math.sin(a1) * 70, cy - math.cos(a1) * 70, P(INK, stroke=6))
        cv.drawLine(cx, cy, cx + math.sin(a2) * 46, cy - math.cos(a2) * 46, P(RED, stroke=8))
        rect(cv, 720, 630, 1200, 700, (246, 238, 216), 5, 8)
        text(cv, placa, 960, 683, TF_ANTON, fit_size(placa, 440, 50), INK)
        cv.drawRect(skia.Rect.MakeLTRB(-300, 760, W + 300, H + 300), P(shader=lin(0, 760, 0, H, [(110, 112, 118), (80, 82, 88)])))
        cam.layer(0.8)
        # portão
        for k in range(14):
            x = 560 + k * 60
            cv.drawLine(x, 760, x, 980, P((60, 62, 70), stroke=10))
        cv.drawLine(540, 790, 1400, 790, P((60, 62, 70), stroke=12)); cv.drawLine(540, 960, 1400, 960, P((60, 62, 70), stroke=12))
        if fase == 'fechada':
            cv.drawPath(smooth([(900, 820), (960, 880), (1020, 820)]), P((150, 150, 160), stroke=14))
            rect(cv, 935, 860, 985, 920, (200, 170, 60), 5, 6)
            q = ease_back((lt - 0.2) / 0.3) if lt > 0.2 else 0
            if q > 0:
                cv.save(); cv.translate(960, 640); cv.rotate(-6); cv.scale(q, q)
                rect(cv, -260, -70, 260, 50, RED, 6, 8)
                text(cv, 'DEMISSÕES', 0, 20, TF_ANTON, 80, WHITE)
                cv.restore()
        else:
            for k in range(6):
                x = 300 + ((T * 90 + k * 260) % 1400)
                cv.save(); cv.translate(x, 1010)
                rect(cv, -24, -110, 24, -20, (60, 70, 100), 4, 10)
                cv.drawCircle(0, -135, 24, P((220, 180, 150))); cv.drawCircle(0, -135, 24, P(INK, stroke=4))
                cv.drawLine(-10, -20, -14 + math.sin(T * 8 + k) * 10, 20, P(INK, stroke=10))
                cv.drawLine(10, -20, 14 - math.sin(T * 8 + k) * 10, 20, P(INK, stroke=10))
                cv.restore()
        cam.layer(1.0)
        _chuva(cv, T, 70, 120)
        if texto:
            pop_text(cv, texto, 960, 200, lt, t_texto, fit_size(texto, 1400, 120), YEL, 12)
        char_track(cv, lt, track, pers_x, 1075, 600)
    return f


# ---------------------------------------------------------------- computador caseiro + bichinhos
def _bichinho(cv, x, y, s, lt, ph, cor=(255, 150, 60)):
    """bonequinho de pixel genérico (inventado): cabeça redonda laranja, corpo branco"""
    step = int((lt * 8 + ph) % 2)
    cv.drawRect(skia.Rect.MakeXYWH(x - 3 * s, y - 9 * s, 6 * s, 6 * s), P(cor))
    cv.drawRect(skia.Rect.MakeXYWH(x - 2 * s, y - 3 * s, 4 * s, 4 * s), P(WHITE))
    cv.drawRect(skia.Rect.MakeXYWH(x - (2 if step else 1) * s, y + 1 * s, 1.5 * s, 2 * s), P(WHITE))
    cv.drawRect(skia.Rect.MakeXYWH(x + (1 if step else 0) * s, y + 1 * s, 1.5 * s, 2 * s), P(WHITE))


def computador(texto='', t_texto=0.3, modo='bichinhos', pers=None, pers_x=1640, ano='1987', disquetes=True, sub=''):
    """mesa em casa com um computador caseiro bege genérico, disquetes e caneca.
    modo: 'bichinhos' (bonequinhos marchando para o abismo), 'codigo', 'titulo' (escreve DMA DESIGN)"""
    track = _pers(pers, None)

    def f(cv, cam, lt, d, T):
        cam.layer(0.1)
        _bg(cv, [(216, 180, 130), (176, 136, 96)])
        cam.layer(0.3)
        # pôster e calendário
        rect(cv, 160, 120, 520, 520, (30, 40, 80), 6, 4)
        for k in range(30):
            r = random.Random(k)
            cv.drawCircle(160 + r.uniform(10, 350), 120 + r.uniform(10, 390), r.uniform(2, 5), P(WHITE, 200))
        text(cv, 'ESPAÇO', 340, 480, TF_ANTON, 60, YEL)
        rect(cv, 1500, 140, 1780, 460, (250, 248, 240), 5, 4)
        rect(cv, 1500, 140, 1780, 220, RED, 5, 4)
        text(cv, ano, 1640, 200, TF_ANTON, 60, WHITE)
        for k in range(20):
            x = 1525 + (k % 5) * 52; y = 260 + (k // 5) * 48
            cv.drawRect(skia.Rect.MakeXYWH(x, y, 36, 30), P((200, 200, 200)))
        cam.layer(0.6)
        cv.drawRect(skia.Rect.MakeLTRB(-300, 760, W + 300, H + 300), P(shader=lin(0, 760, 0, H, [(150, 100, 60), (110, 70, 40)])))
        cv.drawLine(-300, 760, W + 300, 760, P(INK, stroke=6))
        # computador
        rect(cv, 620, 160, 1300, 700, (222, 214, 192), 7, 30)
        scr = skia.Rect.MakeLTRB(680, 220, 1240, 620)
        cv.drawRect(scr, P((24, 26, 60)))
        cv.save(); cv.clipRect(scr)
        if modo == 'bichinhos':
            cv.drawRect(skia.Rect.MakeLTRB(680, 500, 1100, 620), P((90, 170, 80)))
            cv.drawRect(skia.Rect.MakeLTRB(680, 500, 1100, 515), P((60, 130, 50)))
            cv.drawRect(skia.Rect.MakeLTRB(1100, 520, 1240, 620), P((10, 10, 30)))
            for k in range(9):
                x = 690 + ((lt * 70 + k * 52) % 470)
                if x < 1100:
                    _bichinho(cv, x, 488, 4, lt, k)
                else:
                    _bichinho(cv, x, 488 + (x - 1100) ** 1.4 * 0.5, 4, lt, k)
        elif modo == 'codigo':
            r = random.Random(3)
            n = int(lt * 10) + 3
            for k in range(min(n, 18)):
                cv.drawRect(skia.Rect.MakeXYWH(700, 236 + k * 20, r.uniform(80, 460), 9), P((120, 240, 140)))
        else:
            s = 'DMA DESIGN'
            n = int(clamp(lt / 1.2) * len(s))
            text(cv, s[:n] + ('_' if int(T * 3) % 2 else ''), 960, 450, TF_TYPE, 72, (120, 240, 140))
        for y in range(220, 620, 5):
            cv.drawRect(skia.Rect.MakeLTRB(680, y, 1240, y + 2), P((0, 0, 0), 50))
        cv.restore()
        cv.drawRect(scr, P(INK, stroke=6))
        rect(cv, 560, 700, 1360, 790, (222, 214, 192), 7, 10)            # gabinete/teclado
        for k in range(14):
            for m in range(2):
                cv.drawRect(skia.Rect.MakeXYWH(600 + k * 52, 715 + m * 34, 42, 26), P((190, 182, 160)))
        if disquetes:
            for k in range(4):
                cv.save(); cv.translate(260 + k * 40, 840 - k * 12); cv.rotate(-8 + k * 5)
                rect(cv, -70, -70, 70, 70, [(40, 40, 46), (30, 60, 120), (150, 40, 40), (40, 40, 46)][k], 5, 4)
                cv.drawRect(skia.Rect.MakeXYWH(-40, -70, 80, 40), P((180, 180, 186)))
                rect(cv, -50, 10, 50, 60, (240, 240, 230), 3, 2)
                cv.restore()
        # caneca com vapor
        rect(cv, 1440, 740, 1540, 860, (230, 230, 236), 6, 12)
        cv.drawCircle(1556, 790, 28, P(INK, stroke=8))
        for k in range(3):
            yy = 720 - ((T * 60 + k * 30) % 90)
            cv.drawPath(smooth([(1470 + k * 20, yy + 30), (1480 + k * 20 + math.sin(T * 3 + k) * 10, yy + 10), (1470 + k * 20, yy - 10)]), P(WHITE, 120, stroke=6))
        cam.layer(1.0)
        if texto:
            pop_text(cv, texto, 960, 150, lt, t_texto, fit_size(texto, 1300, 90), YEL, 11)
        if sub:
            pop_text(cv, sub, 960, 110, lt, t_texto + 0.3, fit_size(sub, 1400, 64), WHITE, 9)
        char_track(cv, lt, track, pers_x, 1075, 600)
    return f


# ---------------------------------------------------------------- Parlamento
def parlamento(texto='', t_texto=0.3, placas=('PROÍBAM!', 'VIOLENTO', 'ESCÂNDALO'), pers=None, pers_x=1650):
    """câmara do Parlamento: bancos vermelhos, painéis dourados, políticos (silhuetas) erguendo papéis"""
    track = _pers(pers, None)

    def f(cv, cam, lt, d, T):
        cam.layer(0.15)
        _bg(cv, [(110, 70, 40), (70, 44, 28)])
        for k in range(10):
            x = -100 + k * 220
            rect(cv, x, 60, x + 180, 520, (180, 140, 70), 5, 6)
            rect(cv, x + 20, 90, x + 160, 300, (200, 160, 80), 4, 60)
            cv.drawCircle(x + 90, 200, 30, P((240, 200, 110)))
        cv.drawRect(skia.Rect.MakeLTRB(-300, 0, W + 300, 60), P((60, 36, 20)))
        cam.layer(0.45)
        # trono / púlpito central
        rect(cv, 820, 250, 1100, 640, (150, 30, 36), 7, 20)
        rect(cv, 860, 180, 1060, 270, (220, 180, 80), 6, 40)
        cam.layer(0.7)
        for row in range(3):
            y = 640 + row * 130
            for side in (0, 1):
                l, r = (-200, 780) if side == 0 else (1140, 2120)
                rect(cv, l, y, r, y + 70, (176, 40, 44), 6, 10)
                n = 6
                for k in range(n):
                    x = l + 70 + k * (r - l - 140) / (n - 1)
                    ph = (k * 0.7 + row + side) % 3
                    up = math.sin(T * 4 + ph * 2) > 0.3
                    cv.save(); cv.translate(x, y + 10)
                    fillstroke(cv, smooth([(-38, 0), (-40, -70), (-20, -96), (20, -96), (40, -70), (38, 0)], True), (40, 40, 48), 4)
                    cv.drawCircle(0, -120, 28, P((210, 180, 150))); cv.drawCircle(0, -120, 28, P(INK, stroke=4))
                    cv.drawRect(skia.Rect.MakeXYWH(-28, -150, 56, 18), P((240, 240, 240)))   # peruca
                    if up:
                        cv.drawLine(30, -80, 50, -170, P((40, 40, 48), stroke=14))
                        cv.save(); cv.translate(50, -190); cv.rotate(math.sin(T * 6 + ph) * 10)
                        rect(cv, -30, -24, 30, 24, (250, 250, 240), 3, 2)
                        cv.restore()
                    cv.restore()
        cam.layer(1.0)
        for i, ptxt in enumerate(placas):
            t0 = 0.2 + i * 0.35
            if lt > t0:
                q = ease_back((lt - t0) / 0.3)
                x = [380, 960, 1540][i % 3]; y = [380, 330, 400][i % 3]
                cv.save(); cv.translate(x, y + math.sin(T * 5 + i) * 8); cv.rotate([-7, 4, 8][i % 3]); cv.scale(q, q)
                rect(cv, -190, -60, 190, 50, (250, 248, 236), 6, 6)
                text(cv, ptxt, 0, 22, TF_ANTON, fit_size(ptxt, 340, 70), RED)
                cv.restore()
        if texto:
            pop_text(cv, texto, 960, 160, lt, t_texto, fit_size(texto, 1400, 110), YEL, 12)
        char_track(cv, lt, track, pers_x, 1075, 600)
    return f


# ---------------------------------------------------------------- lançamento 2026
def lancamento(texto='', t_texto=0.3, letreiro='MEIA-NOITE', caixa='GTA VI', pers=None, pers_x=1650, numero=''):
    """loja de games à noite: neon, fila de gente na calçada, pilha de caixas do jogo (nome escrito, sem arte)"""
    track = _pers(pers, None)

    def f(cv, cam, lt, d, T):
        cam.layer(0.1)
        _bg(cv, [(20, 14, 50), (90, 30, 90)], 700)
        r = random.Random(2)
        for k in range(60):
            cv.drawCircle(r.uniform(-200, W + 200), r.uniform(-200, 400), r.uniform(1, 3), P(WHITE, int(120 + 100 * math.sin(T * 3 + k))))
        cam.layer(0.3)
        for k in range(8):
            obj_predio(cv, -200 + k * 300, 700, 240, 260 + (k * 97) % 260, (40, 30, 70), True, '', T)
        cam.layer(0.6)
        rect(cv, 300, 260, 1620, 820, (50, 44, 60), 7, 6)
        # vitrine com caixas
        rect(cv, 380, 420, 1100, 800, (30, 26, 40), 6, 4)
        cv.drawRect(skia.Rect.MakeLTRB(380, 420, 1100, 800), P(shader=rad(740, 610, 520, [(255, 120, 200, 110), (0, 0, 0, 0)])))
        for row in range(3):
            for k in range(5 - row):
                x = 470 + row * 60 + k * 120; y = 790 - row * 130
                cv.save(); cv.translate(x, y - 60)
                rect(cv, -52, -64, 52, 64, [(240, 90, 150), (255, 160, 60), (90, 170, 255)][(k + row) % 3], 5, 4)
                cv.drawRect(skia.Rect.MakeLTRB(-52, -64, 52, -38), P((20, 20, 24)))
                text(cv, caixa, 0, -44, TF_ANTON, fit_size(caixa, 96, 22), WHITE)
                cv.restore()
        rect(cv, 1180, 420, 1520, 820, (70, 60, 80), 6, 4)       # porta
        cv.drawRect(skia.Rect.MakeLTRB(1200, 440, 1500, 800), P((255, 230, 160), 150))
        # neon
        on = 0.75 + 0.25 * math.sin(T * 20) if int(T * 3) % 7 else 0.3
        cv.drawRoundRect(skia.Rect.MakeLTRB(560, 290, 1360, 400), 30, 30, P((255, 60, 180), int(160 * on), blur=24))
        rect(cv, 560, 290, 1360, 400, (40, 20, 50), 6, 30)
        text(cv, letreiro, 960, 375, TF_ANTON, fit_size(letreiro, 740, 90), (255, 140, 220), a=int(255 * on))
        cv.drawRect(skia.Rect.MakeLTRB(-300, 820, W + 300, H + 300), P(shader=lin(0, 820, 0, H, [(70, 66, 80), (40, 38, 46)])))
        cam.layer(0.95)
        for k in range(12):
            x = 1500 - k * 150 + math.sin(T * 2 + k) * 4
            if x < -100:
                continue
            cv.save(); cv.translate(x, 1050)
            col = [(220, 70, 70), (60, 120, 200), (80, 160, 90), (230, 170, 50), (140, 80, 160)][k % 5]
            fillstroke(cv, smooth([(-44, 0), (-48, -120), (-26, -170), (26, -170), (48, -120), (44, 0)], True), col, 5)
            cv.drawCircle(0, -200, 36, P((60, 40, 30) if k % 2 else (230, 190, 150))); cv.drawCircle(0, -200, 36, P(INK, stroke=5))
            if k % 3 == 0:
                rect(cv, 30, -150, 70, -80, (40, 40, 50), 4, 6)
                cv.drawRect(skia.Rect.MakeLTRB(36, -144, 64, -100), P((150, 200, 255), int(150 + 100 * math.sin(T * 5 + k))))
            cv.restore()
        cam.layer(1.0)
        if numero:
            pop_text(cv, numero, 960, 210, lt, t_texto, fit_size(numero, 1400, 150), YEL, 14, slam=True)
        if texto:
            pop_text(cv, texto, 960, 1040 if numero else 200, lt, t_texto + (0.35 if numero else 0), fit_size(texto, 1400, 100 if numero else 120),
                     WHITE if numero else YEL, 11)
        char_track(cv, lt, track, pers_x, 1075, 560)
    return f


# ---------------------------------------------------------------- votação dos 7 jogos
def votacao(t_passo=0.22, destaque=6, carimbo='MENOS CHANCE', t_carimbo=None, pers=None, pers_x=1700):
    """quadro branco com 7 projetos do estúdio; o último (destacado) leva carimbo"""
    track = _pers(pers, None)
    nomes = ['PROJETO A', 'PROJETO B', 'PROJETO C', 'PROJETO D', 'PROJETO E', 'PROJETO F', 'RACE AND CHASE']

    def f(cv, cam, lt, d, T):
        cam.layer(0.15)
        _bg(cv, [(200, 196, 186), (160, 156, 146)])
        cam.layer(0.6)
        rect(cv, 160, 70, 1500, 880, (250, 250, 248), 9, 14)
        text(cv, 'O QUE VAI DAR CERTO?', 830, 165, TF_HAND, 70, NAVY)
        for k, n in enumerate(nomes):
            t0 = 0.1 + k * t_passo
            if lt < t0:
                continue
            q = ease_back((lt - t0) / 0.22)
            y = 240 + k * 86
            cv.save(); cv.translate(230, y)
            cv.scale(q, q)
            text(cv, f'{k + 1}.', 0, 40, TF_HAND, 56, INK, align='l')
            text(cv, n, 80, 40, TF_HAND, 56, RED if k == destaque else INK, align='l')
            votos = max(0, 6 - k) if k != destaque else 0
            for v in range(votos):
                cv.drawLine(700 + v * 30, 0, 700 + v * 30, 50, P(GREEN, stroke=8))
            cv.restore()
        tc = t_carimbo if t_carimbo is not None else 0.1 + 7 * t_passo + 0.2
        if carimbo:
            stamp(cv, 1080, 240 + destaque * 86 + 20, carimbo, lt, tc, ang=-8, size=78)
        cam.layer(1.0)
        char_track(cv, lt, track, pers_x, 1075, 620)
    return f


# ---------------------------------------------------------------- perseguição vista de lado
def _viatura(cv, x, y, s, lt, T):
    obj_carro(cv, x, y, s, lt, (236, 236, 240))
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    cv.drawRect(skia.Rect.MakeLTRB(-150, -40, 150, -5), P((30, 40, 80)))
    on = int(T * 8) % 2
    rect(cv, -60, -170, -5, -140, (230, 40, 40) if on else (90, 20, 20), 4, 6)
    rect(cv, 5, -170, 60, -140, (60, 110, 255) if not on else (20, 30, 90), 4, 6)
    cv.drawCircle(0, -150, 160, P((230, 40, 40) if on else (60, 110, 255), 60, blur=40))
    cv.restore()


def perseguicao(fase='bug', texto='', t_texto=0.25, pers=None, pers_x=1650, noite=True):
    """rua de cidade vista de lado, à noite, com prédios em paralaxe.
    fase: 'corrida' (carro sozinho rebolando na pista), 'bug' (viaturas batendo no carro, faíscas), 'fuga' (carro vermelho fugindo)"""
    track = _pers(pers, None)

    def f(cv, cam, lt, d, T):
        cam.layer(0.1)
        _bg(cv, [(16, 18, 44), (70, 40, 80)] if noite else [(140, 180, 220), (230, 220, 200)], 640)
        for k in range(40):
            r = random.Random(k)
            cv.drawCircle(r.uniform(-200, W + 200), r.uniform(-200, 400), r.uniform(1, 3), P(WHITE, 160))
        spd = 900 if fase != 'corrida' else 600
        cam.layer(0.3)
        for k in range(12):
            x = ((k * 260 - T * spd * 0.15) % (12 * 260)) - 400
            obj_predio(cv, x, 640, 220, 260 + (k * 89) % 240, (40, 36, 70) if noite else (150, 150, 170), True, '', T)
        cam.layer(0.6)
        for k in range(10):
            x = ((k * 340 - T * spd * 0.5) % (10 * 340)) - 300
            cv.drawLine(x, 650, x, 420, P((50, 50, 56), stroke=12))
            cv.drawCircle(x + 30, 420, 20, P((255, 230, 150)))
            cv.drawCircle(x + 30, 460, 120, P((255, 220, 140), 40, blur=30))
        cv.drawRect(skia.Rect.MakeLTRB(-300, 640, W + 300, H + 300), P(shader=lin(0, 640, 0, H, [(60, 62, 70), (36, 38, 44)])))
        for k in range(14):
            x = ((k * 220 - T * spd) % (14 * 220)) - 220
            cv.drawRect(skia.Rect.MakeXYWH(x, 800, 120, 14), P((240, 220, 120)))
        cam.layer(1.0)
        y = 770
        if fase == 'corrida':
            wob = math.sin(lt * 7) * 0.08
            cv.save(); cv.translate(960, y); cv.rotate(math.degrees(wob)); obj_carro(cv, 0, 0, 0.8, T, (255, 190, 40)); cv.restore()
            for k in range(4):
                cv.drawCircle(700 - k * 70 - (lt * 300) % 70, y + 50, 30 + k * 10, P((200, 200, 200), 90 - k * 18))
        elif fase == 'fuga':
            obj_carro(cv, 1250 + math.sin(lt * 3) * 30, y, 0.75, T, (214, 50, 50))
            for k in range(2):
                _viatura(cv, 640 - k * 520 + math.sin(lt * 3 - k) * 40, y + 10, 0.7, T, T + k * 0.1)
        else:
            px = 1000 + math.sin(lt * 9) * 14
            obj_carro(cv, px, y, 0.75, T, (255, 190, 40))
            ph = (lt * 2.2) % 1
            hit = 1 - abs(math.sin(ph * math.pi))
            _viatura(cv, px - 470 + hit * 60, y + 10, 0.7, T, T)
            _viatura(cv, px + 470 - ((lt * 2.2 + 0.5) % 1) * 0 - hit * 50, y + 10, 0.7, T, T + 0.1)
            if hit > 0.8:
                sparks(cv, px - 230, y - 20, (lt * 2.2) % 1, 0.0, 18, seed=int(lt * 2.2))
                sparks(cv, px + 230, y - 20, (lt * 2.2) % 1, 0.0, 18, seed=int(lt * 2.2) + 7)
            cv.save(); cv.translate(math.sin(lt * 40) * 6, 0); cv.restore()
        if texto:
            pop_text(cv, texto, 960, 200, lt, t_texto, fit_size(texto, 1400, 120), YEL, 12)
        char_track(cv, lt, track, pers_x, 1075, 560)
    return f


# ---------------------------------------------------------------- entrevista
def entrevista(nome='NOME', cargo='', texto='', t_texto=1.0, rosto=True):
    """estúdio de entrevista: cadeira com silhueta (pessoa real nunca desenhada), microfone, luzes, câmera e tarja com nome"""
    def f(cv, cam, lt, d, T):
        cam.layer(0.1)
        _bg(cv, [(30, 34, 52), (14, 16, 26)])
        for k in range(14):
            x = 100 + k * 130
            cv.drawCircle(x, 300 + (k % 3) * 60, 30 + (k % 4) * 8, P((120, 160, 255), 50 + 20 * math.sin(T * 2 + k), blur=14))
        cam.layer(0.45)
        # holofotes
        for x in (300, 1620):
            cv.drawPath(poly([(x - 30, 60), (x + 30, 60), (x + 260 * (1 if x < 960 else -1) + 140, 900), (x + 260 * (1 if x < 960 else -1) - 140, 900)]),
                        P((255, 240, 200), 28))
            rect(cv, x - 50, 20, x + 50, 90, (50, 50, 56), 5, 8)
        cam.layer(0.7)
        # cadeira e silhueta
        rect(cv, 760, 540, 1160, 900, (120, 40, 44), 7, 30)
        cv.drawRect(skia.Rect.MakeLTRB(-300, 900, W + 300, H + 300), P((40, 36, 44)))
        sil = smooth([(820, 900), (800, 700), (860, 600), (1060, 600), (1120, 700), (1100, 900)], True)
        fillstroke(cv, sil, (24, 24, 30), 6)
        cv.drawCircle(960, 520, 78, P((24, 24, 30))); cv.drawCircle(960, 520, 78, P(INK, stroke=6))
        text(cv, '?', 960, 560, TF_ANTON, 110, (80, 80, 96))
        # microfone de lapela/pedestal
        cv.drawLine(1240, 980, 1240, 640, P((60, 60, 66), stroke=12))
        cv.drawLine(1240, 640, 1100, 600, P((60, 60, 66), stroke=10))
        rect(cv, 1060, 570, 1120, 630, (40, 40, 44), 5, 26)
        cam.layer(0.95)
        # câmera de TV
        rect(cv, 120, 640, 420, 820, (50, 52, 60), 7, 14)
        rect(cv, 420, 680, 500, 780, (30, 30, 34), 6, 10)
        cv.drawCircle(160, 670, 12, P((230, 40, 40) if int(T * 2) % 2 else (90, 20, 20)))
        cv.drawLine(270, 820, 200, 1080, P((40, 40, 44), stroke=12)); cv.drawLine(270, 820, 340, 1080, P((40, 40, 44), stroke=12))
        cam.layer(1.0)
        q = ease_out(lt / 0.35)
        x0 = -900 + q * 1000
        rect(cv, x0, 720, x0 + 900, 800, RED, 6, 6)
        text(cv, nome, x0 + 30, 782, TF_ANTON, fit_size(nome, 840, 62), WHITE, align='l')
        if cargo:
            rect(cv, x0, 800, x0 + 900, 852, (250, 248, 240), 6, 6)
            text(cv, cargo, x0 + 30, 840, TF_ANTON, fit_size(cargo, 840, 38), INK, align='l')
        if rosto:
            face_circle(cv, 1640, 300, 150, lt, 0.2, T=T)
        if texto:
            pop_text(cv, texto, 960, 200, lt, t_texto, fit_size(texto, 1200, 110), YEL, 12)
    return f
