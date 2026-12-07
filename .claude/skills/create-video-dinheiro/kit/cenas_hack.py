"""Cenas novas para histórias de ataque hacker / cripto (mesmo estilo do kit: contorno preto, gradientes, camadas).
servidores, cofre, computador, chamada, relogio, encapuzado, rede."""
import math, random
import skia
from cenas import *
from cenas_extra import _trk

GLOW = (70, 255, 150)
CRYPTO = {'BTC': (247, 147, 26), 'ETH': (120, 130, 220), 'XRP': (70, 80, 90), 'SOL': (150, 90, 230),
          'USDT': (40, 160, 120), 'USDC': (50, 110, 200), 'BNB': (240, 185, 11), 'OP': (230, 50, 60)}


def _bg(cv, c1, c2):
    cv.drawRect(skia.Rect.MakeLTRB(-400, -400, W + 400, H + 400), P(shader=lin(0, 0, 0, H, [c1, c2])))


def coin(cv, x, y, r, lab, ang=0.0):
    c = CRYPTO.get(lab, YEL)
    cv.save(); cv.translate(x, y); cv.rotate(ang)
    sq = 0.55 + 0.45 * abs(math.cos(math.radians(ang * 3)))
    cv.scale(sq, 1)
    cv.drawCircle(4, 6, r, P((0, 0, 0), 90, blur=4))
    cv.drawCircle(0, 0, r, P(shader=rad(-r * 0.3, -r * 0.4, r * 1.6, [shade(c, 50), shade(c, -30)])))
    cv.drawCircle(0, 0, r * 0.78, P(shade(c, 25), stroke=max(2, r * 0.07)))
    cv.drawCircle(0, 0, r, P(INK, stroke=max(3, r * 0.09)))
    text(cv, lab, 0, r * 0.22, TF_ANTON, fit_size(lab, r * 1.4, r * 0.62), WHITE, stroke=max(2, r * 0.06))
    cv.restore()


def skull(cv, x, y, s, c=(240, 60, 60)):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    head = skia.Path(); head.addCircle(0, -20, 90)
    jaw = poly([(-52, 40), (52, 40), (46, 105), (-46, 105)])
    u = skia.Op(head, jaw, skia.PathOp.kUnion_PathOp)
    cv.drawPath(u, P(c)); cv.drawPath(u, P(INK, stroke=8))
    for ex in (-34, 34):
        cv.drawOval(skia.Rect.MakeXYWH(ex - 24, -40, 48, 56), P(INK))
    cv.drawPath(poly([(0, 18), (-14, 42), (14, 42)]), P(INK))
    for k in range(-2, 3):
        cv.drawLine(k * 18, 62, k * 18, 104, P(INK, stroke=6))
    cv.restore()


def siren(cv, lt, x=960, y=-40, a=140):
    ang = lt * 420
    cv.save(); cv.translate(x, y); cv.rotate(ang)
    cv.drawPath(poly([(0, 0), (2400, -260), (2400, 260)]), P((255, 40, 40), a, blur=30))
    cv.restore()


# ================================================================ 1. SALA DE SERVIDORES
def servidores(alerta_t=None, texto='', pers=None, pers_x=1600, noite=True):
    """data center em perspectiva com racks piscando; alerta_t = começa a sirene vermelha"""
    track = _trk(pers)

    def f(cv, cam, lt, d, T):
        al = alerta_t is not None and lt >= alerta_t
        cam.layer(0.2)
        _bg(cv, (10, 18, 34), (26, 40, 70))
        cv.drawRect(skia.Rect.MakeLTRB(-400, 820, W + 400, H + 400), P(shader=lin(0, 820, 0, 1080, [(40, 52, 80), (20, 26, 44)])))
        for k in range(-10, 20):
            cv.drawLine(960, 520, 960 + k * 260, 1400, P((90, 120, 170), 60, stroke=3))
        for depth, (p, sc, n) in enumerate(((0.45, 0.45, 9), (0.7, 0.7, 7), (1.0, 1.0, 5))):
            cam.layer(p)
            r = random.Random(depth + 4)
            gap = 400 * sc
            w_, h_ = 300 * sc, 700 * sc
            base = 560 + 300 * sc
            for i in range(-1, n + 1):
                x = -150 + i * gap + (depth % 2) * gap / 2
                fillstroke(cv, poly([(x, base - h_), (x + w_, base - h_), (x + w_, base), (x, base)]),
                           lin(x, 0, x + w_, 0, [(44, 52, 70), (28, 34, 48)]), 4 + 2 * sc)
                for j in range(int(12)):
                    yy = base - h_ + 30 * sc + j * 54 * sc
                    rect(cv, x + 16 * sc, yy, x + w_ - 16 * sc, yy + 40 * sc, (18, 22, 32), 2, 4)
                    for q in range(4):
                        on = (math.sin(T * (3 + r.random() * 9) + r.random() * 7) > 0.2)
                        c = (255, 60, 60) if (al and q == 0) else (GLOW if q % 2 else (90, 200, 255))
                        if on:
                            cv.drawCircle(x + w_ - (30 + q * 22) * sc, yy + 20 * sc, 6 * sc, P(c, blur=2))
        cam.layer(1.0)
        if al:
            u = lt - alerta_t
            pulse = 0.5 + 0.5 * math.sin(u * 14)
            cv.drawRect(skia.Rect.MakeLTRB(-400, -400, W + 400, H + 400), P((255, 30, 30), int(40 + 70 * pulse)))
            siren(cv, u, 400, -60); siren(cv, u + 0.4, 1520, -60)
            q = ease_back(u / 0.25)
            cv.save(); cv.translate(960, 300); cv.scale(q, q); cv.rotate(-3)
            rect(cv, -420, -110, 420, 90, (200, 20, 30), 8, 20)
            text(cv, 'ALERTA', 0, 50, TF_ANTON, 170, WHITE, stroke=10)
            cv.restore()
        if texto:
            pop_text(cv, texto, 960, 170 if not al else 620, lt, 0.3, fit_size(texto, 1400, 90), YEL if not al else WHITE, 10)
        char_track(cv, lt, track, pers_x, 1070, 640)
        particles(cv, T, 26, 5, (120, 200, 255), 90)
    return f


# ================================================================ 2. COFRE DIGITAL
def cofre(fluxo=True, rotulos=('BTC', 'ETH', 'XRP', 'SOL'), texto='', t_fluxo=0.2, porta_t=0.0, pers=None, pers_x=1650, legenda=''):
    """cofre redondo gigante; porta abre e moedas cripto voam para um buraco escuro à direita"""
    track = _trk(pers)

    def f(cv, cam, lt, d, T):
        cam.layer(0.25)
        _bg(cv, (30, 36, 52), (12, 14, 22))
        for i in range(-2, 24):
            cv.drawLine(i * 100 - 200, -400, i * 100 - 200, 1500, P(WHITE, 10, stroke=3))
        cam.layer(0.7)
        # parede de aço
        rect(cv, -200, 120, 1100, 1000, (90, 98, 112), 8, 30)
        for x in range(-150, 1100, 160):
            for y in range(170, 1000, 160):
                cv.drawCircle(x, y, 9, P((60, 66, 78)))
        cam.layer(1.0)
        cx, cy, R = 470, 560, 360
        cv.drawCircle(cx, cy, R + 40, P((20, 20, 26)))
        cv.drawCircle(cx, cy, R + 40, P(INK, stroke=8))
        # interior com ouro/moedas
        cv.drawCircle(cx, cy, R, P(shader=rad(cx, cy, R, [(255, 214, 90), (170, 110, 20)])))
        r = random.Random(7)
        for k in range(26):
            a = r.uniform(0, 6.28); rr = r.uniform(0, R * 0.8)
            coin(cv, cx + math.cos(a) * rr, cy + math.sin(a) * rr, r.uniform(34, 54), rotulos[k % len(rotulos)], r.uniform(-20, 20))
        # porta abrindo (elipse achatada à esquerda)
        op = ease_io((lt - porta_t) / 0.6) if fluxo else 0.0
        dw = R * (1 - 0.82 * op)
        door_cx = cx - (R - dw) - 20 * op
        door = skia.Path(); door.addOval(skia.Rect.MakeLTRB(door_cx - dw, cy - R, door_cx + dw, cy + R))
        drop(cv, door, 12, 120)
        cv.drawPath(door, P(shader=lin(door_cx - dw, 0, door_cx + dw, 0, [(170, 178, 190), (110, 118, 132)])))
        cv.drawPath(door, P(INK, stroke=8))
        if dw > 80:
            cv.save(); cv.translate(door_cx, cy); cv.scale(dw / R, 1); cv.rotate(T * 40)
            cv.drawCircle(0, 0, 110, P((80, 86, 98), stroke=18))
            for k in range(6):
                cv.drawLine(0, 0, 0, -140, P(INK, stroke=14)); cv.rotate(60)
            cv.drawCircle(0, 0, 34, P((60, 64, 74))); cv.drawCircle(0, 0, 34, P(INK, stroke=6))
            cv.restore()
        # buraco escuro
        hx, hy = 1560, 520
        for k in range(6):
            cv.drawCircle(hx, hy, 260 - k * 36, P((40 + k * 8, 0, 40 + k * 14) if k % 2 else (10, 4, 20)))
        cv.save(); cv.translate(hx, hy); cv.rotate(-T * 160)
        for k in range(5):
            cv.drawPath(smooth([(0, 0), (90, -40), (190, 20), (250, 130)]), P((170, 60, 255), 160, stroke=8)); cv.rotate(72)
        cv.restore()
        cv.drawCircle(hx, hy, 262, P(INK, stroke=8))
        if fluxo and lt >= t_fluxo:
            for i in range(22):
                ph = ((lt - t_fluxo) * 0.9 + i / 22) % 1
                x0, y0 = cx + 120, cy + ((i * 53) % 300) - 150
                x = lerp(x0, hx, ph); y = lerp(y0, hy, ph) - math.sin(ph * math.pi) * 260
                s = 46 * (1 - 0.8 * ph ** 2)
                coin(cv, x, y, s, rotulos[i % len(rotulos)], T * 200 + i * 40)
        if texto:
            pop_text(cv, texto, 960, 150, lt, 0.2, fit_size(texto, 1500, 120), YEL, 12)
        if legenda:
            pop_text(cv, legenda, 1560, 820, lt, 0.5, fit_size(legenda, 640, 70), WHITE, 8)
        char_track(cv, lt, track, pers_x, 1090, 600)
    return f


# ================================================================ 3. COMPUTADOR
_CODE = ['$ brew install ai-coder', 'fetching packages...', 'import wallet_sign as ws', 'def sweep(addr):', '  for k in keys:',
         '    sign(k, addr)', 'token = env["DEPLOY"]', 'curl -s 10.0.4.12/ctl', 'chmod +x run.sh', './run.sh --silent',
         'pyenv local 3.12', 'git clone tarefa_final', 'node build.js', 'ssh wallet-ops-03']


def computador(modo='codigo', titulo='', t_evento=1.0, pers=None, pers_x=1650, arquivo='tarefa.zip', mesa=True):
    """monitor grande numa mesa. modos: 'codigo' (terminal digitando), 'instalar' (barra de progresso),
    'virus' (tela vira caveira vermelha em t_evento), 'tarefa' (arquivo abre e libera vírus em t_evento), 'login' (credencial)"""
    track = _trk(pers)

    def f(cv, cam, lt, d, T):
        cam.layer(0.2)
        _bg(cv, (40, 44, 60), (20, 22, 32))
        r = random.Random(3)
        for i in range(30):
            cv.drawCircle(r.uniform(-300, 2200), r.uniform(-300, 700), r.uniform(40, 140), P((90, 110, 160), 18, blur=20))
        cam.layer(0.6)
        if mesa:
            cv.drawPath(poly([(-400, 860), (W + 400, 860), (W + 400, H + 400), (-400, H + 400)]), P(shader=lin(0, 860, 0, 1080, [(120, 84, 56), (80, 54, 34)])))
            cv.drawLine(-400, 860, W + 400, 860, P(INK, stroke=6))
            # caneca e papéis
            rect(cv, 1500, 760, 1600, 880, (230, 230, 236), 5, 10)
            cv.drawPath(smooth([(1600, 790), (1640, 800), (1640, 850), (1600, 860)]), P(INK, stroke=6))
            for k in range(3):
                y = 720 - ((T * 60 + k * 40) % 120)
                cv.drawPath(smooth([(1530 + k * 20, y + 40), (1520 + k * 20, y + 20), (1540 + k * 20, y)]), P(WHITE, 90, stroke=4))
        cam.layer(1.0)
        rect(cv, 900, 770, 1020, 870, (60, 64, 76), 5, 6)
        rect(cv, 760, 860, 1160, 890, (60, 64, 76), 5, 8)
        mx0, my0, mx1, my1 = 330, 110, 1590, 800
        rect(cv, mx0 - 26, my0 - 26, mx1 + 26, my1 + 26, (40, 42, 52), 8, 26)
        virus = modo in ('virus', 'tarefa') and lt >= t_evento
        scr = (40, 4, 8) if virus else (8, 16, 22)
        rect(cv, mx0, my0, mx1, my1, scr, 4, 8)
        cv.save(); cv.clipRect(skia.Rect.MakeLTRB(mx0, my0, mx1, my1))
        if modo == 'codigo' or (modo == 'login'):
            n = int(lt * 7) + 3
            for i in range(min(n, 11)):
                ln = _CODE[(i + int(T * 0.5)) % len(_CODE)]
                cut = len(ln) if i < n - 1 else int((lt * 40) % (len(ln) + 1))
                text(cv, ln[:cut], mx0 + 40, my0 + 70 + i * 56, TF_TYPE, 40, GLOW, align='l')
            if modo == 'login' and lt >= t_evento:
                q = ease_back((lt - t_evento) / 0.25)
                cv.save(); cv.translate(960, 460); cv.scale(q, q)
                rect(cv, -380, -120, 380, 120, (250, 210, 60), 6, 16)
                text(cv, 'ACESSO LIBERADO', 0, 25, TF_ANTON, 80, INK)
                cv.restore()
        elif modo == 'instalar':
            text(cv, titulo or 'INSTALANDO FERRAMENTA DE IA...', 960, 330, TF_ANTON, 64, WHITE)
            k = clamp(lt / max(0.8, d * 0.7))
            rect(cv, 470, 420, 1450, 500, (30, 40, 50), 5, 14)
            rect(cv, 478, 428, 478 + (964 * k), 492, (60, 200, 120), 0, 10)
            text(cv, f'{int(k * 100)}%', 960, 600, TF_ANTON, 90, GLOW)
            if lt > t_evento:
                for i in range(5):
                    y = my0 + ((T * 400 + i * 160) % (my1 - my0))
                    cv.drawRect(skia.Rect.MakeLTRB(mx0, y, mx1, y + 14), P((255, 60, 60), 120))
                pop_text(cv, 'ADULTERADA', 960, 740, lt, t_evento, 90, (255, 80, 80), 10)
        elif modo == 'tarefa' and not virus:
            q = ease_back(lt / 0.3)
            cv.save(); cv.translate(960, 420); cv.scale(q, q)
            fillstroke(cv, poly([(-120, -160), (60, -160), (120, -100), (120, 160), (-120, 160)]), (240, 230, 190), 6)
            cv.drawPath(poly([(60, -160), (60, -100), (120, -100)]), P(INK, stroke=6))
            for k in range(4):
                cv.drawLine(-80, -60 + k * 50, 80, -60 + k * 50, P((140, 130, 100), stroke=10))
            cv.restore()
            text(cv, arquivo, 960, 680, TF_TYPE, 60, WHITE)
            # cursor clicando
            cx_ = lerp(1400, 1000, ease_io(lt / 0.8)); cy_ = lerp(700, 470, ease_io(lt / 0.8))
            cv.drawPath(poly([(cx_, cy_), (cx_, cy_ + 70), (cx_ + 18, cy_ + 54), (cx_ + 34, cy_ + 86), (cx_ + 46, cy_ + 80), (cx_ + 30, cy_ + 48), (cx_ + 52, cy_ + 48)]), P(WHITE))
        elif modo == 'virus' and not virus:
            text(cv, titulo or 'OK', 960, 480, TF_ANTON, 120, GLOW)
        if virus:
            u = lt - t_evento
            for i in range(14):
                rr = random.Random(int(T * 20) + i)
                y = rr.uniform(my0, my1)
                cv.drawRect(skia.Rect.MakeLTRB(mx0, y, mx1, y + rr.uniform(6, 30)), P((255, 60, 60), rr.randint(40, 160)))
            skull(cv, 960, 400, 1.6 * ease_back(u / 0.3) + 0.06 * math.sin(T * 20))
            if titulo:
                text(cv, titulo, 960, 730, TF_ANTON, fit_size(titulo, 1100, 84), WHITE, stroke=8)
        cv.restore()
        # reflexo
        cv.drawPath(poly([(mx0, my0), (mx0 + 380, my0), (mx0 + 120, my1), (mx0, my1)]), P(WHITE, 14))
        char_track(cv, lt, track, pers_x, 1090, 600)
    return f


# ================================================================ 4. CHAMADA DE VÍDEO
def chamada(nome='RECRUTADORA · RH', t_falso=None, falas=(), sorriso=True, carimbo='FALSO', pers=None, pers_x=1660, rede_social=False):
    """notebook com videochamada: avatar genérico + crachá de nome + balões de chat; em t_falso a imagem falha e leva carimbo"""
    track = _trk(pers)

    def f(cv, cam, lt, d, T):
        cam.layer(0.25)
        _bg(cv, (236, 226, 206), (200, 186, 160))
        r = random.Random(5)
        for i in range(10):
            rect(cv, r.uniform(-200, 1900), r.uniform(-200, 300), r.uniform(-200, 1900) + 200, r.uniform(-200, 300) + 140, (220, 206, 180), 0, 10)
        cam.layer(0.6)
        cv.drawPath(poly([(-400, 880), (W + 400, 880), (W + 400, H + 400), (-400, H + 400)]), P(shader=lin(0, 880, 0, 1080, [(150, 110, 76), (110, 78, 50)])))
        cam.layer(1.0)
        # notebook
        fillstroke(cv, poly([(260, 900), (1660, 900), (1780, 980), (140, 980)]), lin(0, 900, 0, 980, [(170, 174, 184), (120, 124, 134)]), 6)
        lx0, ly0, lx1, ly1 = 330, 90, 1590, 880
        rect(cv, lx0 - 24, ly0 - 24, lx1 + 24, ly1 + 10, (44, 46, 56), 7, 22)
        fake = t_falso is not None and lt >= t_falso
        rect(cv, lx0, ly0, lx1, ly1, (40, 70, 110) if not fake else (90, 20, 26), 3, 6)
        cv.save(); cv.clipRect(skia.Rect.MakeLTRB(lx0, ly0, lx1, ly1))
        # cenário da chamada
        cv.drawRect(skia.Rect.MakeLTRB(lx0, ly0, lx1, ly1), P(shader=lin(0, ly0, 0, ly1, [(130, 170, 210), (70, 110, 150)])))
        rect(cv, 420, 150, 760, 420, (230, 220, 200), 4, 6)
        cv.drawPath(poly([(440, 400), (560, 260), (640, 340), (700, 290), (740, 400)]), P((110, 150, 100)))
        jit = (random.Random(int(T * 24)).uniform(-30, 30) if fake else 0)
        px = 960 + jit
        bob = math.sin(T * 2.2) * 6
        # pessoa genérica (sem rosto real)
        body = poly([(px - 260, ly1), (px - 220, 640 + bob), (px - 120, 590 + bob), (px + 120, 590 + bob), (px + 220, 640 + bob), (px + 260, ly1)])
        fillstroke(cv, body, (60, 70, 110), 6)
        cv.drawPath(poly([(px - 40, 590 + bob), (px + 40, 590 + bob), (px, 660 + bob)]), P(WHITE))
        cv.drawCircle(px, 470 + bob, 120, P((236, 200, 170))); cv.drawCircle(px, 470 + bob, 120, P(INK, stroke=6))
        cv.drawPath(smooth([(px - 125, 470 + bob), (px - 110, 360 + bob), (px, 330 + bob), (px + 110, 360 + bob), (px + 125, 470 + bob)]), P((70, 50, 40), stroke=40))
        for ex in (-42, 42):
            cv.drawCircle(px + ex, 460 + bob, 11, P(INK))
        if sorriso and not fake:
            cv.drawPath(smooth([(px - 46, 520 + bob), (px, 552 + bob), (px + 46, 520 + bob)]), P(INK, stroke=7))
        else:
            cv.drawLine(px - 40, 532 + bob, px + 40, 532 + bob, P(INK, stroke=7))
        if fake:
            for i in range(12):
                rr = random.Random(int(T * 18) + i)
                y = rr.uniform(ly0, ly1); h_ = rr.uniform(10, 40)
                cv.drawRect(skia.Rect.MakeLTRB(lx0, y, lx1, y + h_), P(rr.choice([(255, 0, 80), (0, 255, 200), (255, 255, 255)]), rr.randint(60, 150)))
        # barra de chamada
        rect(cv, lx0, ly1 - 90, lx1, ly1, (20, 22, 30), 0, 0)
        for k, c in enumerate(((220, 50, 50), (80, 86, 100), (80, 86, 100))):
            cv.drawCircle(960 + (k - 1) * 110, ly1 - 45, 32, P(c))
        cv.drawCircle(lx0 + 50, ly0 + 46, 14, P((255, 40, 40), int(150 + 100 * math.sin(T * 6))))
        text(cv, 'AO VIVO', lx0 + 130, ly0 + 60, TF_ANTON, 40, WHITE, align='c')
        cv.restore()
        # crachá
        q = ease_back(lt / 0.3)
        cv.save(); cv.translate(960, 760); cv.scale(q, q)
        w_ = text_width(nome, 52) + 80
        rect(cv, -w_ / 2, -50, w_ / 2, 40, (250, 246, 236), 5, 12)
        text(cv, nome, 0, 14, TF_ANTON, 52, INK)
        cv.restore()
        if rede_social:
            # painel lateral de fotos
            for i in range(6):
                t0 = 0.3 + i * 0.12
                if lt < t0:
                    continue
                qq = ease_back((lt - t0) / 0.25)
                x = 1700 + (i % 2) * 170; y = 160 + (i // 2) * 200
                cv.save(); cv.translate(x, y); cv.scale(qq, qq); cv.rotate((i % 3 - 1) * 5)
                rect(cv, -75, -85, 75, 85, WHITE, 5, 8)
                cv.drawRect(skia.Rect.MakeLTRB(-62, -72, 62, 50), P([(240, 180, 120), (140, 200, 230), (180, 220, 150)][i % 3]))
                cv.drawCircle(0, -20, 26, P((236, 200, 170)))
                cv.drawPath(poly([(-45, 50), (-30, 10), (30, 10), (45, 50)]), P((200, 80, 80)))
                text(cv, '♥', 0, 78, TF_ANTON, 24, RED)
                cv.restore()
        for i, (t0, txt, lado) in enumerate(falas):
            if lt < t0:
                continue
            qq = ease_back((lt - t0) / 0.25)
            x = 220 if lado == 'esq' else 1700
            y = 230 + i * 150
            w_ = min(560, text_width(txt, 46, TF_HAND) + 70)
            cv.save(); cv.translate(x, y); cv.scale(qq, qq)
            fillstroke(cv, poly([(-w_ / 2, -55), (w_ / 2, -55), (w_ / 2, 45), (20, 45), (0, 80), (-10, 45), (-w_ / 2, 45)]), (255, 255, 255) if lado == 'esq' else (200, 240, 200), 5)
            text(cv, txt, 0, 10, TF_HAND, fit_size(txt, w_ - 40, 46, TF_HAND), INK)
            cv.restore()
        if fake and carimbo:
            stamp(cv, 960, 480, carimbo, lt, t_falso + 0.1, size=160)
        char_track(cv, lt, track, pers_x, 1090, 600)
    return f


# ================================================================ 5. RELÓGIO DIGITAL
def relogio(hora='17:05', legenda='', data='', alarme=False, seg0=0, pers=None, pers_x=1650, fundo=(16, 18, 26)):
    """relógio digital gigante com segundos correndo; alarme pisca vermelho"""
    track = _trk(pers)

    def f(cv, cam, lt, d, T):
        cam.layer(0.3)
        _bg(cv, shade(fundo, 10), shade(fundo, -10))
        cv.save(); cv.translate(960, 500); cv.rotate(T * 6)
        for k in range(16):
            cv.drawPath(poly([(0, 0), (1700, -80), (1700, 80)]), P(WHITE, 10)); cv.rotate(22.5)
        cv.restore()
        cam.layer(1.0)
        q = ease_back(lt / 0.3)
        cv.save(); cv.translate(960, 470); cv.scale(q, q)
        rect(cv, -720, -230, 720, 230, (30, 32, 40), 10, 40)
        rect(cv, -690, -200, 690, 200, (8, 8, 10), 4, 26)
        on = (not alarme) or (math.sin(lt * 12) > -0.85)
        c = (255, 60, 60) if alarme else (255, 196, 60)
        s = int(seg0 + lt) % 60
        disp = f'{hora}:{s:02d}'
        if on:
            text(cv, disp, 6, 86, TF_ANTON, 300, c, a=60)
            text(cv, disp, 0, 80, TF_ANTON, 300, c)
        cv.restore()
        if data:
            pop_text(cv, data, 960, 160, lt, 0.15, fit_size(data, 1200, 90), WHITE, 10)
        if legenda:
            pop_text(cv, legenda, 960, 820, lt, 0.4, fit_size(legenda, 1500, 90), YEL, 10)
        if alarme:
            siren(cv, lt, 960, -80, 90)
        char_track(cv, lt, track, pers_x, 1090, 560)
    return f


# ================================================================ 6. INVASOR ENCAPUZADO (de costas, sem rosto)
def encapuzado(texto='', alerta=False, t_texto=0.3, pers=None, pers_x=1650):
    """quarto escuro, figura encapuzada de costas diante de 3 monitores com código verde"""
    track = _trk(pers)

    def f(cv, cam, lt, d, T):
        cam.layer(0.2)
        _bg(cv, (6, 10, 12), (14, 22, 20))
        r = random.Random(11)
        for i in range(60):
            x = r.uniform(-300, 2200)
            y = (r.uniform(-300, 1300) + T * r.uniform(60, 200)) % 1600 - 300
            text(cv, r.choice('01アイウ$#'), x, y, TF_TYPE, r.uniform(20, 44), GLOW, a=r.randint(20, 70))
        cam.layer(0.6)
        for k, (x0, y0, w_, h_, ang) in enumerate(((180, 200, 520, 360, 0), (700, 120, 560, 400, 0), (1280, 200, 520, 360, 0))):
            rect(cv, x0 - 14, y0 - 14, x0 + w_ + 14, y0 + h_ + 14, (30, 34, 38), 6, 12)
            col_ = (255, 60, 60) if (alerta and k == 1) else GLOW
            cv.drawRect(skia.Rect.MakeLTRB(x0, y0, x0 + w_, y0 + h_), P((4, 20, 10)))
            cv.save(); cv.clipRect(skia.Rect.MakeLTRB(x0, y0, x0 + w_, y0 + h_))
            for i in range(9):
                ln = _CODE[(i + k * 3 + int(T * 3)) % len(_CODE)]
                text(cv, ln, x0 + 20, y0 + 40 + i * 40 - (T * 40) % 40, TF_TYPE, 28, col_, align='l')
            cv.restore()
            cv.drawCircle(x0 + w_ / 2, y0 + h_ / 2, 360, P(col_, 26, blur=60))
        cv.drawPath(poly([(-400, 760), (W + 400, 760), (W + 400, H + 400), (-400, H + 400)]), P((16, 18, 20)))
        cv.drawLine(-400, 760, W + 400, 760, P(INK, stroke=6))
        cam.layer(1.0)
        # figura encapuzada de costas
        sw = math.sin(T * 1.6) * 6
        hood = smooth([(760 + sw, 1100), (740 + sw, 820), (800 + sw, 640), (880 + sw, 560), (960 + sw, 540), (1040 + sw, 560), (1120 + sw, 640), (1180 + sw, 820), (1160 + sw, 1100)], True)
        cv.drawPath(hood, P(shader=lin(0, 540, 0, 1100, [(70, 78, 92), (30, 34, 42)])))
        cv.drawPath(hood, P(GLOW, 140, stroke=16, blur=10))
        cv.drawPath(hood, P(INK, stroke=6))
        sh_ = smooth([(560, 1200), (600, 900), (760 + sw, 820), (1160 + sw, 820), (1320, 900), (1360, 1200)], True)
        cv.drawPath(sh_, P((50, 56, 66))); cv.drawPath(sh_, P(INK, stroke=6))
        # mãos digitando
        for k, hx in enumerate((700, 1220)):
            hy = 800 + abs(math.sin(T * 14 + k * 1.7)) * 14
            cv.drawOval(skia.Rect.MakeXYWH(hx - 50, hy - 24, 100, 48), P((40, 42, 46))); cv.drawOval(skia.Rect.MakeXYWH(hx - 50, hy - 24, 100, 48), P(INK, stroke=5))
        rect(cv, 620, 820, 1300, 860, (40, 44, 50), 5, 8)
        if texto:
            pop_text(cv, texto, 960, 160, lt, t_texto, fit_size(texto, 1500, 100), (255, 80, 80) if alerta else YEL, 12)
        char_track(cv, lt, track, pers_x, 1090, 560)
    return f


# ================================================================ 7. REDE INFECTADA
def rede(nos=(('ENG. 2', 400, 500), ('ENG. 1', 960, 300), ('ENG. 3', 1520, 500), ('CARTEIRAS', 960, 740)),
         ligacoes=((0, 1), (0, 2), (1, 3), (2, 3)), infecta=(0.0, 0.6, 1.0, 1.6), texto='', pers=None, pers_x=1700):
    """computadores ligados por cabos; a infecção vermelha corre de um nó para outro nos tempos de infecta"""
    track = _trk(pers)

    def f(cv, cam, lt, d, T):
        cam.layer(0.3)
        _bg(cv, (14, 24, 40), (8, 12, 22))
        for i in range(-4, 30):
            cv.drawLine(i * 90 - 300, -400, i * 90 - 300, 1500, P((60, 100, 160), 26, stroke=2))
            cv.drawLine(-400, i * 90 - 300, 2400, i * 90 - 300, P((60, 100, 160), 26, stroke=2))
        cam.layer(1.0)
        for a_, b_ in ligacoes:
            (_, x0, y0), (_, x1, y1) = nos[a_], nos[b_]
            cv.drawLine(x0, y0, x1, y1, P((90, 140, 200), stroke=8))
            ta, tb = infecta[a_], infecta[b_]
            if lt >= ta and tb > ta:
                k = clamp((lt - ta) / max(0.05, tb - ta))
                cv.drawLine(x0, y0, lerp(x0, x1, k), lerp(y0, y1, k), P((255, 50, 50), stroke=12))
                if k < 1:
                    cv.drawCircle(lerp(x0, x1, k), lerp(y0, y1, k), 18, P((255, 120, 120), blur=4))
        for i, (lab, x, y) in enumerate(nos):
            inf = lt >= infecta[i]
            q = ease_back((lt - infecta[i]) / 0.25) if inf else 1
            c = (230, 50, 50) if inf else (70, 110, 170)
            cv.save(); cv.translate(x, y); s = 1 + (0.15 * math.sin(lt * 10) if inf else 0); cv.scale(s, s)
            rect(cv, -130, -100, 130, 70, (30, 34, 44), 6, 12)
            rect(cv, -112, -84, 112, 54, c, 3, 6)
            if inf:
                skull(cv, 0, -20, 0.42 * q)
            rect(cv, -40, 70, 40, 100, (60, 64, 76), 4, 4)
            cv.restore()
            text(cv, lab, x + 230 * (1 if x >= 960 else -1) if y > 600 else x, y + (20 if y > 600 else 160), TF_ANTON, 52, WHITE, stroke=8)
        if texto:
            pop_text(cv, texto, 960, 130, lt, 0.2, fit_size(texto, 1500, 96), YEL, 12)
        char_track(cv, lt, track, pers_x, 1090, 560)
    return f
