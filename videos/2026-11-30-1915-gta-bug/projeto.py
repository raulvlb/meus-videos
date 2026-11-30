# GTA: o bug que salvou o jogo. Tempos absolutos de words.json.
import sys, os, math, json
_AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, '/home/claude/meus-videos/.claude/skills/create-video-dinheiro/kit')
sys.path.insert(0, _AQUI)
from cenas import *
from cenas_extra import tom, painel
from cenas_gta import *

NARRACAO = 'narracao.wav'
WORDS = 'words.json'
HL_YEL = {'escócia', 'gta', 'race', 'chase', 'grand', 'theft', 'auto', 'dundee', 'timex', 'david', 'jones', 'amiga', 'dma', 'design',
          'lemmings', 'gary', 'penn', 'bmg', 'interactive', 'max', 'clifford', 'lordes', 'brasil', 'sam', 'houser', 'dan',
          'take-two', 'rockstar', 'games', 'north', 'nova', 'york', 'vice', 'city', 'san', 'andreas', 'bug', 'milhões', 'bilhões',
          'mil', 'dezoito', 'sete', 'treze', 'dezenove'}
HL_RED = {'cancelado', 'trava', 'horrível', 'maluca', 'erro', 'lixo', 'demite', 'abismo', 'sofrimento', 'péssimo', 'quebrado',
          'cancelar', 'fim', 'enlouquece', 'batem', 'empurram', 'quebrou', 'grotesco', 'criminoso', 'feio', 'proibição', 'proibido',
          'gritaria', 'polêmica', 'virada', 'abandonado', 'explode', 'travava', 'ninguém', 'apagado', 'coragem', 'desistir'}
IMPACTOS = [4.2, 17.7, 48.6, 139.7, 164.8, 171.5, 186.5, 219.6, 268.8, 284.9, 293.9, 337.7]
SFX = [(14.0, 'whoosh'), (74.7, 'tick'), (81.5, 'tick'), (163.4, 'click'), (277.7, 'tick'), (327.3, 'tick'), (338.6, 'tick')]
FIM = 376.4

P = 'pose_'
CAMS = [  # (z0, z1, c0, c1)
    (1.00, 1.08, (960, 540), (960, 540)),
    (1.12, 1.04, (860, 540), (1060, 540)),
    (1.04, 1.16, (1000, 520), (900, 500)),
    (1.18, 1.08, (1060, 560), (880, 540)),
    (1.02, 1.12, (900, 580), (1020, 520)),
    (1.10, 1.00, (960, 500), (960, 560)),
]
AP = {'fx': 560, 'zv': 0.62, 'fy': 760}
NU = {'zv': 0.42}

SEG = [
    # ------------------------------------------------ abertura
    (0.00, estudio(texto='ESCÓCIA · 1995', modo='misto'), {}),
    (2.60, tela('calmo', texto='UM JOGO DE CORRIDA'), {}),
    (4.20, dossie(titulo='PROJETO EM RISCO', fotos=('O JOGO',), carimbo='CANCELAR?', t_carimbo=0.1,
                  bilhetes=(('trava\ntudo!', 240, 270, -6),), rosto=('rosto_desconfiado', 'rosto_chocado')), {}),
    (5.10, tela('crash'), {'cam': 2}),
    (7.80, tela('calmo', texto='HORRÍVEL DE DIRIGIR', pers=[(0.2, P + 'bravo')]), {'cam': 3}),
    (10.00, escritorio(quadro='DESISTIR?', grafico='cai', ano='1995', pers=[(0.3, P + 'chocado')]), {}),
    (14.00, perseguicao('bug', texto='ATÉ QUE…'), {}),
    (18.80, versus('UM ERRO', 'BILHÕES', t_a=0.3, t_b=1.6, centro='→', cores=((120, 120, 130), GREEN)), {}),
    (22.50, lancamento(texto='GTA 6 · 2026', caixa='GTA VI'), {}),
    (24.90, tela('crash', texto='QUASE FOI PRO LIXO', t_texto=1.6), {'cam': 1}),
    (27.50, produto(objeto='caixa', nome='RACE AND CHASE', fundo=NAVY, obj_kw={'txt': 'RACE AND CHASE'}, pers=[(0.3, P + 'duvida')]), {}),
    (28.90, versus('RACE AND CHASE', 'GRAND THEFT AUTO', t_a=0.0, t_b=1.6, centro='→', cores=(NAVY, RED)), {}),
    (32.30, dossie(titulo='COMO UM BUG SALVOU TUDO?', fotos=('O BUG',), rosto=('falando',), bilhetes=(('bug?!', 260, 280, -6),),
                   recortes=(('1995', 330, 860, 3),)), {}),
    (34.70, fabrica_relogio('aberta', texto='UMA FÁBRICA DE RELÓGIOS', t_texto=1.6), {}),
    # ------------------------------------------------ contexto
    (37.80, mapa(nome='ESCÓCIA', rio=False, marcadores=[(1080, 520, 'DUNDEE', 0.2)], pers=[(0, P + 'apontando_esq')]), {}),
    (40.20, fabrica_relogio('aberta', texto='ANOS 80'), {'cam': 2}),
    (44.50, tom(vila(placa='DUNDEE', pers=[(0, P + 'explicando')], interrog=False, ceu=((150, 160, 175), (205, 205, 205))), 'sepia'), {}),
    (46.20, dossie(titulo='DAVID JONES', fotos=('DAVID JONES',), carimbo='DEMITIDO', t_carimbo=2.3, rosto=('rosto_neutro', 'rosto_triste')), {}),
    (48.60, fabrica_relogio('fechada', pers=[(0.3, P + 'triste')]), {'cam': 5}),
    (50.40, numero(3000, prefixo='£ ', legenda='DE INDENIZAÇÃO', tendencia=None, pers=[(0, P + 'pensando')]), NU),
    (53.60, computador(modo='codigo', ano='1987', texto='UM COMPUTADOR CASEIRO', pers=[(0.3, P + 'explicando')]), {}),
    (56.40, apresentador(cartoes=[(0.1, 'AMIGOS', WHITE), (1.0, '+ UM CLUBE DE INFORMÁTICA', YEL)]), AP),
    (58.60, computador(modo='titulo', ano='1988'), {'cam': 2}),
    (61.70, computador(modo='titulo', ano='1988', texto='PARECIA SÉRIO…', t_texto=0.3, pers=[(0.4, P + 'pensando')]), {'cam': 4}),
    (64.40, dossie(titulo='O QUE SIGNIFICA DMA?', fotos=('DMA',), carimbo='NADA', t_carimbo=1.6, rosto=('rosto_desconfiado', 'rosto_rindo')), {}),
    (67.20, versus('DMA', 'NADA', t_a=0.0, t_b=0.5, centro='=', cores=(NAVY, (120, 120, 130))), {}),
    (68.60, numero(15000, prefixo='', legenda='CÓPIAS DO PRIMEIRO JOGO', tendencia='sobe'), NU),
    (70.80, produto(objeto='carro', nome='UM CARRO', fundo=GREEN, pers=[(0.3, P + 'rindo')]), {}),
    (74.70, linha_tempo(marcos=(('1987', 'DMA Design'), ('1991', 'O sucesso'), ('1995', 'O projeto')), t_passo=0.3, destaque=1), {}),
    (76.80, computador(modo='bichinhos', ano='1991', texto='RUMO AO ABISMO', t_texto=2.8), {}),
    (81.50, numero(55000, prefixo='', legenda='CÓPIAS NO PRIMEIRO DIA', tendencia='sobe'), NU),
    (85.00, numero(20000000, prefixo='', legenda='CÓPIAS DA SÉRIE', tendencia='sobe', pers=[(0, P + 'chocado')]), NU),
    (87.70, sede(nome='DMA DESIGN', dinheiro=True, pers=[(0, P + 'dinheiro')]), {}),
    (91.10, linha_tempo(marcos=(('1991', 'Lemmings'), ('ABR 1995', 'O novo projeto')), t_passo=1.2, destaque=1), {}),
    (95.50, estudio(texto='O PROJETO MAIS ARRISCADO', modo='jogo', noite=False, t_texto=0.6), {}),
    # ------------------------------------------------ ato 1: o jogo quebrado
    (98.70, tela('calmo', texto='UMA CIDADE VISTA DE CIMA'), {}),
    (101.90, perseguicao('corrida', texto='CARROS, CORRIDAS E POLÍCIA'), {}),
    (104.50, versus('VOCÊ: POLICIAL', 'CRIMINOSOS', t_a=0.2, t_b=1.8, centro='×', cores=(NAVY, (120, 120, 130))), {}),
    (108.40, numero(18, prefixo='', sufixo=' MESES', legenda='PRAZO PARA TERMINAR', tendencia=None, formato='{:.0f}', dur_contagem=0.6), NU),
    (111.10, apresentador(cartoes=[(0.05, 'NÃO DEU.', RED)], humor='neutro'), AP),
    (112.10, tom(estudio(modo='misto', texto='OS MESES PASSAVAM', placa='DUNDEE · 1996'), 'frio'), {}),
    (115.30, tela('crash', texto='TRAVAVA', t_texto=0.0), {'cam': 4}),
    (118.10, tela('calmo', texto='UM SOFRIMENTO', pers=[(0.3, P + 'triste')]), {'cam': 2}),
    (121.30, entrevista(nome='GARY PENN', cargo='DESIGNER DO PRIMEIRO GTA'), {}),
    (124.20, perseguicao('corrida', texto='CONTROLE PÉSSIMO', pers=[(0.3, P + 'bravo')]), {'cam': 3}),
    (126.40, dossie(titulo='O CORAÇÃO DO JOGO', fotos=('O JOGO',), carimbo='QUEBRADO', t_carimbo=0.9, rosto=('rosto_desconfiado', 'rosto_bravo')), {}),
    (128.10, versus('CORRIDA', 'SEM GRAÇA', t_a=0.0, t_b=1.4, cores=(NAVY, (120, 120, 130))), {}),
    (131.60, escritorio(quadro='BMG', grafico='cai', executivos=4, ano='1996'), {}),
    (135.60, dossie(titulo='BMG INTERACTIVE', fotos=('A DISTRIBUIDORA',), carimbo='SEM FUTURO', t_carimbo=1.5), {}),
    (138.20, escritorio(quadro='CANCELAR', grafico='cai', executivos=4, ano='1996', pers=[(0.2, P + 'bravo')]), {'cam': 3}),
    (140.90, apresentador(cartoes=[(0.3, 'FALTAVA MUITO POUCO', WHITE), (1.0, 'PARA O FIM', RED)]), AP),
    (143.40, tom(estudio(modo='erro', texto='A FÉ ERA PEQUENA', placa='DMA DESIGN'), 'frio'), {}),
    (147.50, votacao(t_passo=0.25, carimbo=None), {}),
    (150.50, votacao(t_passo=0.01, carimbo='MENOS CHANCE', t_carimbo=1.5, pers=[(0.4, P + 'chocado')]), {'cam': 2}),
    (153.90, tom(estudio(modo='erro', texto='MESES DE ATRASO'), 'frio'), {'cam': 1}),
    (157.80, escritorio(quadro='O FIM?', grafico='cai', noite=True, executivos=0, ano='1996', pers=[(0.3, P + 'triste')]), {}),
    (160.90, apresentador(cartoes=[(0.6, 'NUM DIA QUALQUER…', YEL)]), AP),
    # ------------------------------------------------ ato 2: o bug
    (163.40, perseguicao('bug', texto='A POLÍCIA ENLOUQUECE', t_texto=1.3), {'cam': 5}),
    (165.40, tela('calmo', texto='ERA PRA SER ASSIM…'), {}),
    (169.50, perseguicao('bug', texto='BATEM! EMPURRAM!', t_texto=1.6), {'cam': 2}),
    (176.50, apresentador(cartoes=[(0.1, 'O QUE ACONTECEU?', YEL)]), AP),
    (177.80, entrevista(nome='GARY PENN', cargo='SOBRE O BUG DA POLÍCIA', texto='O CÓDIGO QUEBROU', t_texto=3.0), {}),
    (181.40, versus('POLICIAIS', 'JOGADOR', t_a=0.0, t_b=1.5, centro='→', cores=(NAVY, (214, 50, 50))), {}),
    (185.30, estudio(modo='erro', texto='UM BUG GROTESCO', t_texto=1.1), {'cam': 4}),
    (188.10, escritorio(quadro='CORRIGIR?', grafico='sobe', executivos=3, ano='1996', pers=[(0.2, P + 'duvida')]), {}),
    (190.80, estudio(modo='jogo', texto='NINGUÉM QUERIA PARAR', pers=[(0.2, P + 'rindo')]), {}),
    (193.10, perseguicao('bug', texto='DIVERTIDO DEMAIS', pers=[(0.4, P + 'rindo')]), {'cam': 1}),
    (197.90, apresentador(cartoes=[(0.4, 'ERA INCRÍVEL…', YEL), (3.0, 'ENTÃO FICOU', WHITE)], humor='feliz'), AP),
    (202.10, dossie(titulo='O ERRO', fotos=('O BUG',), carimbo='VIROU REGRA', t_carimbo=1.9, rosto=('rosto_desconfiado', 'rosto_feliz')), {}),
    (204.70, estudio(modo='jogo', texto='UMA IDEIA MAIS OUSADA…', t_texto=0.8, noite=False, pers=[(0.3, P + 'pensando')]), {'cam': 2}),
    (207.70, versus('POLICIAL', 'CRIMINOSO', t_a=0.0, t_b=0.4, centro='→', cores=(NAVY, (214, 50, 50))), {}),
    (208.90, dossie(titulo='PRA QUE SER O POLICIAL?', fotos=('POLICIAL',), carimbo='TROCADO', t_carimbo=2.4, rosto=('rosto_desconfiado', 'rosto_rindo')), {}),
    (212.50, tela('fuga', texto='VOCÊ É O FUGITIVO'), {}),
    (215.70, perseguicao('fuga', texto='ROUBA, FOGE…', pers=[(0.3, P + 'rindo')]), {'cam': 3}),
    (219.10, produto(objeto='caixa', nome='GRAND THEFT AUTO', fundo=RED, obj_kw={'txt': 'GTA'}), {}),
    # ------------------------------------------------ ato 3: o marketing
    (221.40, apresentador(cartoes=[(0.3, 'UM PROBLEMA…', WHITE), (2.9, 'O JOGO ERA FEIO', RED)]), AP),
    (225.40, tela('calmo', texto='CARRINHOS MINÚSCULOS'), {'cam': 4}),
    (227.70, versus('VISTO DE CIMA', 'GRÁFICOS 3D', t_a=0.0, t_b=1.2, cores=((120, 120, 130), NAVY)), {}),
    (230.60, escritorio(quadro='COMO VENDER?', grafico='cai', executivos=4, ano='1997', pers=[(0.2, P + 'duvida')]), {}),
    (232.10, dossie(titulo='A JOGADA', fotos=('MARKETING',), carimbo='OUSADA', t_carimbo=1.9), {}),
    (234.90, escritorio(quadro='CONTRATADO', grafico='sobe', executivos=3, ano='1997'), {'cam': 2}),
    (236.90, entrevista(nome='MAX CLIFFORD', cargo='RELAÇÕES-PÚBLICAS'), {}),
    (241.00, apresentador(cartoes=[(0.1, 'O PLANO?', YEL), (1.2, 'NÃO ESCONDER A POLÊMICA', WHITE)]), AP),
    (243.90, mapa(nome='INGLATERRA', rio=True, marcadores=[(600, 400, 'POLÊMICA', 0.3), (1100, 650, 'POLÊMICA', 0.8), (1400, 350, 'POLÊMICA', 1.3)],
                  pers=[(0, P + 'apontando_esq')]), {}),
    (247.50, jornal(manchete='JOGO DO CRIME VIRA POLÊMICA', data='MAIO DE 1997', nome_jornal='O DIÁRIO'), {}),
    (250.90, parlamento(texto='CÂMARA DOS LORDES', placas=()), {}),
    (254.00, parlamento(placas=('PROÍBAM!', 'VIOLENTO', 'ESCÂNDALO')), {'cam': 3}),
    (255.90, jornal(manchete='O JOGO QUE O PAÍS QUER PROIBIR', data='1997', nome_jornal='A FOLHA DE LONDRES'), {}),
    (258.00, apresentador(cartoes=[(0.4, 'PROPAGANDA DE GRAÇA', GREEN)], humor='feliz'), AP),
    (260.40, entrevista(nome='OS CRIADORES DO GTA', cargo='EM ENTREVISTA, ANOS DEPOIS'), {}),
    (263.50, dossie(titulo='MAX CLIFFORD', fotos=('MAX CLIFFORD',), carimbo='ORQUESTROU', t_carimbo=0.5, rosto=('rosto_surpreso',)), {}),
    (266.30, mapa(nome='BRASIL', rio=True, marcadores=[(960, 560, 'PROIBIDO', 2.4)], pers=[(0, P + 'chocado')]), {}),
    (269.50, jornal(manchete='JOGO PROIBIDO NO BRASIL', data='1998', nome_jornal='O DIÁRIO'), {}),
    (272.10, lancamento(letreiro='1997', caixa='GTA', texto='MAIS GENTE QUERIA JOGAR'), {}),
    (274.20, linha_tempo(marcos=(('1995', 'Race and Chase'), ('1997', 'GTA chega'), ('1998', '1 milhão')), t_passo=0.4, destaque=1), {}),
    (277.70, numero(1000000, prefixo='', legenda='CÓPIAS EM CERCA DE UM ANO', tendencia='sobe', pers=[(0, P + 'dinheiro')]), NU),
    (281.20, votacao(t_passo=0.01, carimbo='VIROU SUCESSO', t_carimbo=1.7, destaque=6, pers=[(0.3, P + 'rindo')]), {}),
    # ------------------------------------------------ virada
    (284.60, apresentador(cartoes=[(0.2, 'A MAIOR VIRADA', RED), (1.0, 'AINDA ESTAVA POR VIR', WHITE)]), AP),
    (287.10, escritorio(quadro='BMG', grafico='sobe', executivos=4, ano='1996'), {}),
    (290.50, dossie(titulo='QUEM DEFENDEU O JOGO?', fotos=('???',), rosto=('rosto_desconfiado',)), {}),
    (292.70, dossie(titulo='SAM HOUSER', fotos=('SAM HOUSER',), carimbo='O DEFENSOR', t_carimbo=1.2, rosto=('rosto_surpreso',)), {'cam': 2}),
    (294.90, versus('TAKE-TWO', 'BMG GAMES', t_a=0.1, t_b=1.6, centro='+', cores=(NAVY, (150, 30, 90))), {}),
    (299.80, mapa(nome='NOVA YORK', rio=True, marcadores=[(1000, 520, 'NOVO SELO', 2.0)], pers=[(0, P + 'apontando_esq')]), {}),
    (302.60, sede(nome='ROCKSTAR GAMES', noite=True, pers=[(0, P + 'apontando_esq')]), {}),
    (306.50, versus('TAKE-TWO', 'DMA DESIGN', t_a=0.1, t_b=2.4, centro='+', cores=(NAVY, GREEN)), {}),
    (309.80, estudio(placa='EDIMBURGO · 2002', texto='ROCKSTAR NORTH', t_texto=3.0, modo='jogo', noite=False), {}),
    (314.00, dossie(titulo='OS CRIADORES DO BUG', fotos=('DMA DESIGN', 'ROCKSTAR'), carimbo='MESMA EQUIPE', t_carimbo=1.6, rosto=('rosto_feliz',)), {}),
    (317.30, linha_tempo(marcos=(('2001', 'GTA 3'), ('2002', 'Vice City'), ('2004', 'San Andreas'), ('2013', 'GTA 5')), t_passo=0.5, destaque=3), {}),
    (323.50, lancamento(letreiro='2013', caixa='GTA V', texto='UM FENÔMENO'), {}),
    (327.30, numero(230000000, prefixo='', legenda='CÓPIAS DO GTA 5', tendencia='sobe', pers=[(0, P + 'chocado')]), NU),
    (331.10, lancamento(letreiro='MEIA-NOITE', caixa='GTA VI', texto='19 DE NOVEMBRO DE 2026'), {}),
    (336.80, produto(objeto='caixa', nome='GTA 6', fundo=RED, obj_kw={'txt': 'GTA VI'}, pers=[(0.3, P + 'rindo')]), {}),
    (338.60, painel(valor='US$ 1,5 BI+', legenda='ESTIMATIVAS ANTES DO LANÇAMENTO', tendencia='sobe', nome='TAKE-TWO',
                    linhas=('PRÉ-VENDA', 'GTA 6', 'RECORDE', '2026')), {}),
    # ------------------------------------------------ desfecho
    (345.20, tela('bug', texto='TUDO COMEÇOU AQUI'), {}),
    (349.30, estudio(modo='codigo', texto='APAGAR?', placa='DUNDEE · 1996'), {'cam': 3}),
    (352.30, dossie(titulo='O BUG', fotos=('O BUG',), carimbo='MANTIDO', t_carimbo=1.2, rosto=('rosto_desconfiado', 'rosto_sorriso_aberto')), {}),
    (355.10, apresentador(cartoes=[(0.1, 'A LIÇÃO', YEL), (1.3, 'O DEFEITO QUE VOCÊ ESCONDE…', WHITE)]), AP),
    (359.30, perseguicao('fuga', texto='…TE FAZ DIFERENTE'), {'cam': 2}),
    (360.80, computador(modo='titulo', texto='QUASE JOGOU FORA O FUTURO', ano='1995', t_texto=0.4), {}),
    (363.80, dossie(titulo='RACE AND CHASE', fotos=('O JOGO',), carimbo='QUEBRADO?', t_carimbo=0.9, rosto=('rosto_pensativo',)), {}),
    (366.10, apresentador(cartoes=[(0.2, 'ERRO → ACERTO?', YEL), (2.6, 'CONTA NOS COMENTÁRIOS', WHITE)], humor='feliz'), AP),
    (370.00, produto(objeto='caixa', nome='DEIXA O LIKE', fundo=GREEN, obj_kw={'txt': 'LIKE'}, pers=[(0.3, P + 'rindo')]), {}),
    (373.40, sede(nome='PRÓXIMO VÍDEO', noite=True, pers=[(0, P + 'apontando_esq')]), {}),
]

MAXD = 3.6


def _build():
    shots, k = [], 0
    for i, (a, cena, o) in enumerate(SEG):
        b = SEG[i + 1][0] if i + 1 < len(SEG) else FIM
        n = max(1, math.ceil((b - a) / MAXD))
        base = o.get('cam', k)
        for j in range(n):
            a1, b1 = a + (b - a) * j / n, a + (b - a) * (j + 1) / n
            z0, z1, c0, c1 = CAMS[(base + j * 3) % len(CAMS)]
            shots.append(Shot(round(a1, 3), round(b1, 3), cena, z=(z0, z1), c=(c0, c1),
                              fx=o.get('fx', 960), zv=o.get('zv', 0.56), fy=o.get('fy', 560)))
        k += 1
    return shots


SHOTS = _build()


def _lim(i0, i1):
    w = json.load(open(os.path.join(_AQUI, WORDS)))
    return round(max(0, w[i0]['s'] - 0.05), 2), round(w[i1]['e'] + 0.4, 2)


def _idx(t):
    w = json.load(open(os.path.join(_AQUI, WORDS)))
    return min(range(len(w)), key=lambda k: abs(w[k]['s'] - t))


SHORTS = [
    (*_lim(_idx(153.9), _idx(208.1)), 'O BUG QUE SALVOU O GTA'),
    (*_lim(_idx(0.0), _idx(31.1)), 'O GTA QUASE FOI CANCELADO'),
    (*_lim(_idx(234.9), _idx(283.5)), 'O ESCÂNDALO PLANEJADO'),
]
