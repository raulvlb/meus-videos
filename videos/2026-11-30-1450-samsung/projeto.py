# Samsung: do peixe seco à fogueira de 150 mil celulares. Tempos absolutos de words.json.
import sys, os, math
_AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, '/home/claude/meus-videos/.claude/skills/create-video-dinheiro/kit')
sys.path.insert(0, _AQUI)
from cenas import *
from cenas_extra import tom, esteira
from cenas_samsung import *

NARRACAO = 'narracao.wav'
WORDS = 'words.json'
HL_YEL = {'samsung', 'lee', 'byung-chul', 'kun-hee', 'daegu', 'busan', 'seul', 'gumi', 'sanyo', 'goldstar', 'lg', 'frankfurt',
          'tóquio', 'nokia', 'manaus', 'campinas', 'brasil', 'peixe', 'seco', 'qualidade', 'estrelas', 'chips', 'pequim', 'manchúria'}
HL_RED = {'fogo', 'guerra', 'saqueados', 'some', 'perdido', 'cinzas', 'defeito', 'ruins', 'loucura', 'queima', 'falhavam',
          'marretas', 'fumaça', 'barata', 'segunda', 'invade', 'cai', 'intacto', 'louca', 'câncer', 'empoeirada', 'riem'}
IMPACTOS = [14.37, 74.87, 119.53, 123.23, 191.6, 236.59, 262.53, 284.79, 291.55]
SFX = [(7.4, 'tick'), (96.8, 'tick'), (279.1, 'tick'), (298.9, 'tick'), (326.0, 'tick'), (105.34, 'whoosh'), (110.2, 'whoosh')]
FIM = 359.35

P = 'pose_'
CAMS = [  # (z0, z1, c0, c1)
    (1.00, 1.08, (960, 540), (960, 540)),
    (1.12, 1.04, (860, 540), (1060, 540)),
    (1.04, 1.16, (1000, 520), (900, 500)),
    (1.18, 1.08, (1060, 560), (880, 540)),
    (1.02, 1.12, (900, 580), (1020, 520)),
    (1.10, 1.00, (960, 500), (960, 560)),
]

coreia = dict(nome='COREIA', rio=False)

# (início, cena, opções)   opções: fx (centro no vertical), zv, fy, cam (índice), pers já embutido na cena
SEG = [
    (0.00, fogueira('pilha', texto='MARÇO DE 1995', t_texto=0.2), {}),
    (2.58, mapa(nome='COREIA DO SUL', rio=False, marcadores=[(1100, 620, 'GUMI', 0.4)], pers=[(0, P + 'apontando_esq')]), {}),
    (3.83, fogueira('pilha', texto='2.000 FUNCIONÁRIOS', t_texto=0.4), {'cam': 2}),
    (7.35, numero(150000, prefixo='', sufixo='', legenda='APARELHOS NOVINHOS', tendencia=None, pers=[(0, P + 'chocado')]), {'zv': 0.42}),
    (9.90, fogueira('pilha', pers=[(0.3, P + 'duvida')]), {'cam': 3}),
    (12.39, dossie(titulo='GUMI · 1995', fotos=('O DONO',), bilhetes=(('fogo??', 260, 280, -6),), rosto=('rosto_desconfiado', 'rosto_chocado'), t_carimbo=1.4), {}),
    (14.37, fogueira('fogo', texto='FOGO EM TUDO!', t_texto=0.25), {'cam': 5}),
    (16.29, sede(nome='SAMSUNG', noite=True, pers=[(0, P + 'apontando_esq')]), {}),
    (18.09, apresentador(cartoes=[(0.2, 'POR QUE QUEIMAR', YEL), (1.2, 'A PRÓPRIA PRODUÇÃO?', RED)]), {'fx': 560, 'zv': 0.62, 'fy': 760}),
    (22.93, celular_hoje(texto='ELA NÃO VENDIA CELULAR…', fundo=(29, 53, 87)), {}),
    (24.88, banca(placa='PEIXE SECO', ano='', pers=[(0, P + 'rindo')]), {'cam': 2}),
    (26.77, linha_tempo(marcos=(('1938', 'Peixe seco'), ('1950', 'Guerra'), ('1969', 'Televisor'), ('1983', 'Chips'), ('1995', 'A fogueira')), t_passo=0.35, destaque=0), {}),
    (29.81, vila(placa='DAEGU', pers=[(0, P + 'explicando')], interrog=False), {}),
    (34.02, numero(30000, prefixo='₩ ', legenda='≈ US$ 23 EM VALORES DE HOJE', tendencia=None, pers=[(0, P + 'rindo')]), {'zv': 0.42}),
    (37.10, banca(placa='SAMSUNG SANGHOE', ano='1938', pers=[(0.4, P + 'explicando')]), {}),
    (41.67, mapa(nome='ÁSIA · 1938', rio=False, marcadores=[(1200, 700, 'DAEGU', 0.2), (700, 360, 'MANCHÚRIA', 0.6), (420, 560, 'PEQUIM', 1.0)], pers=[(0, P + 'apontando_esq')]), {}),
    (44.26, apresentador(cartoes=[(0.3, 'SAMSUNG', YEL), (1.2, '= TRÊS ESTRELAS', WHITE)], humor='feliz'), {'fx': 560, 'zv': 0.62, 'fy': 760}),
    (48.57, dossie(titulo='POR QUE "TRÊS ESTRELAS"?', fotos=('GRANDE', 'NUMEROSO', 'PODEROSO'), rosto=('falando',), recortes=(('1938', 330, 860, 3),), bilhetes=()), {}),
    (53.04, banca(placa='SAMSUNG SANGHOE', ano='', pers=[(0, P + 'rindo'), (2.5, P + 'bracos_cruzados')]), {'cam': 4}),
    (57.51, versus('PEIXE SECO', 'TEIMOSIA', t_a=0.1, t_b=0.8, cores=(NAVY, GREEN)), {}),
    (59.40, produto(objeto='garrafa', nome='UMA CERVEJARIA', fundo=(170, 110, 40), obj_kw={'txt': ''}, pers=[(0.3, P + 'explicando')]), {}),
    (61.90, tom(sede(nome='SEUL · 1948', pers=[(0, P + 'apontando_esq')]), 'sepia'), {}),
    (64.33, ranking(itens=(('SAMSUNG', 1), ('RIVAIS', 2)), titulo='COMÉRCIO EXTERIOR · 1950'), {}),
    (67.79, sede(nome='SAMSUNG', dinheiro=True, pers=[(0, P + 'dinheiro')]), {}),
    (69.50, escritorio(quadro='TUDO CERTO', grafico='sobe', ano='1950', pers=[(0, P + 'rindo')]), {}),
    (70.73, jornal(manchete='GUERRA NA COREIA', data='25 DE JUNHO DE 1950', nome_jornal='O DIÁRIO'), {}),
    (74.87, mapa(nome='COREIA · 1950', rio=False, dividir_em=0.15, lados=('NORTE', 'SUL'), pers=[(0.2, P + 'chocado')]), {}),
    (77.81, guerra(carimbo='SAQUEADO', t_carimbo=0.5), {}),
    (80.05, guerra(texto='PERDEU QUASE TUDO', pers=[(0.3, P + 'triste')]), {'cam': 2}),
    (82.30, escritorio(quadro='FORTUNA', grafico='cai', noite=True, ano='1950', executivos=0, pers=[(0, P + 'triste')]), {}),
    (84.44, mapa(nome='FUGA PARA O SUL', rio=False, marcadores=[(900, 300, 'SEUL', 0.1), (1200, 720, 'DAEGU', 0.8)], pers=[(0, P + 'pensando')]), {}),
    (89.10, apresentador(cartoes=[(0.4, 'A PRIMEIRA COISA', WHITE), (1.3, 'INACREDITÁVEL', RED)]), {'fx': 560, 'zv': 0.62, 'fy': 760}),
    (93.13, tom(esteira('cerveja', texto='A CERVEJARIA DE DAEGU'), 'sepia'), {}),
    (96.74, numero(300000000, prefixo='₩ ', legenda='EM DUAS CAIXAS DE MADEIRA', tendencia=None, pers=[(0, P + 'dinheiro')]), {'zv': 0.42}),
    (100.36, estrada('vai', texto='RUMO A BUSAN'), {}),
    (102.90, mapa(nome='DAEGU → BUSAN', rio=False, marcadores=[(1000, 400, 'DAEGU', 0.1), (1250, 820, 'BUSAN', 0.6)], pers=[(0, P + 'explicando')]), {}),
    (105.34, estrada('some', texto='O CARRO SOME'), {}),
    (107.90, dossie(titulo='DINHEIRO PERDIDO', fotos=('O MOTORISTA',), carimbo='SUMIU', t_carimbo=0.6, rosto=('rosto_desconfiado', 'rosto_triste')), {}),
    (110.17, vila(placa='UM MÊS DEPOIS', pers=[(0, P + 'chocado')], interrog=True), {}),
    (113.25, dossie(titulo='O QUE ACONTECEU', fotos=('MOTORISTA', 'EXÉRCITO'), carimbo='CONVOCADO', t_carimbo=1.6, rosto=('falando',)), {}),
    (116.40, estrada('vai', texto='ESCONDIDAS NUM MOINHO'), {'cam': 1}),
    (119.53, cinzas('fogo', texto='O MOINHO PEGOU FOGO'), {}),
    (120.67, cinzas('cinzas', pers=[(0.5, P + 'lupa')]), {'cam': 2}),
    (123.23, numero(300000000, prefixo='₩ ', legenda='INTACTO!', tendencia='sobe', t_impacto=0.05), {'zv': 0.42}),
    (125.07, apresentador(cartoes=[(0.1, 'SEGUNDO A FAMÍLIA', YEL)], humor='feliz'), {'fx': 560, 'zv': 0.62, 'fy': 760}),
    (126.53, mapa(nome='BUSAN · 1951', rio=False, marcadores=[(1100, 700, 'RECOMEÇO', 0.3)], pers=[(0, P + 'apontando_esq')]), {}),
    (130.16, produto(objeto='caixa', nome='AÇÚCAR', fundo=(46, 140, 87), obj_kw={'txt': 'AÇÚCAR'}), {}),
    (132.59, tom(sede(nome='FÁBRICA DE LÃ', fabrica=True, pers=[]), 'sepia'), {}),
    (133.85, escritorio(quadro='SEGUROS', grafico='sobe', pers=[(0, P + 'dinheiro')]), {}),
    (134.96, sede(nome='SAMSUNG', dinheiro=True, pers=[(0, P + 'bracos_cruzados')]), {}),
    (138.28, dossie(titulo='FORA DA COREIA', fotos=('SAMSUNG?',), carimbo='DESCONHECIDA', t_carimbo=1.6, rosto=('rosto_pensativo', 'rosto_desconfiado')), {}),
    (141.94, linha_tempo(marcos=(('1938', 'Peixe seco'), ('1951', 'Recomeço'), ('1969', 'Eletrônicos')), t_passo=0.4, destaque=2), {}),
    (144.00, tv_pb(ano='1969', texto='ELETRÔNICOS?', pers=[(0, P + 'duvida')]), {}),
    (147.47, versus('SAMSUNG', 'SANYO', t_a=0.1, t_b=1.2, centro='+', cores=(NAVY, (120, 120, 130))), {}),
    (151.50, tv_pb(ano='1970', texto='O PRIMEIRO TELEVISOR', pers=[(0.5, P + 'explicando')]), {'cam': 3}),
    (154.40, tom(sede(nome='SAMSUNG-SANYO', fabrica=True, pers=[]), 'sepia'), {}),
    (157.17, escritorio(quadro='SAMSUNG?', grafico='cai', executivos=5, pers=[(0, P + 'rindo')]), {}),
    (158.84, versus('GOLDSTAR', 'SAMSUNG', t_a=0.1, t_b=1.0, cores=(RED, NAVY)), {}),
    (162.00, ranking(itens=(('GOLDSTAR', 1), ('SAMSUNG', 2)), titulo='TELEVISORES NA COREIA'), {}),
    (165.15, dossie(titulo='A FAMA DA SAMSUNG', fotos=('SAMSUNG',), carimbo='CÓPIA BARATA', t_carimbo=0.6), {}),
    (168.72, numero(2, prefixo='', sufixo='ª', legenda='FÁBRICA DE SEGUNDA', tendencia='cai', formato='{:.0f}', dur_contagem=0.4), {}),
    (171.21, linha_tempo(marcos=(('1969', 'Televisor'), ('1983', 'A aposta')), t_passo=0.5, destaque=1), {}),
    (173.90, apresentador(cartoes=[(0.1, '73 ANOS', YEL), (0.6, 'DOENTE', WHITE), (1.2, 'A APOSTA MAIS LOUCA', RED)]), {'fx': 560, 'zv': 0.62, 'fy': 760}),
    (176.56, hotel(cartaz='TÓQUIO · 1983', sub='CHIPS DE MEMÓRIA', t_cartaz=0.2), {}),
    (182.05, escritorio(quadro='LOUCURA', grafico='cai', executivos=4, pers=[(0, P + 'rindo')]), {}),
    (183.65, versus('EUA', 'JAPÃO', t_a=0.1, t_b=0.6, cores=(NAVY, RED), centro='+'), {}),
    (185.80, chip(texto='?', legenda='UM MERCADO DE AMERICANOS E JAPONESES', fundo=(40, 30, 40)), {}),
    (187.94, jornal(manchete='COREIA FAZ SEU PRIMEIRO CHIP', data='DEZEMBRO DE 1983', nome_jornal='O DIÁRIO'), {}),
    (190.90, chip(texto='64K', legenda='DEZEMBRO DE 1983', t_txt=0.6, pers=[(0.8, P + 'dinheiro')]), {}),
    (194.05, ranking(itens=(('EUA', 1), ('JAPÃO', 2), ('COREIA', 3)), titulo='QUEM FAZIA ESSE CHIP', t_passo=0.3), {}),
    (197.42, dossie(titulo='1987', fotos=('LEE BYUNG-CHUL',), carimbo='1910 – 1987', t_carimbo=0.8, rosto=('rosto_triste',)), {}),
    (200.34, versus('O PAI', 'LEE KUN-HEE', t_a=0.0, t_b=0.9, cores=((120, 120, 130), NAVY), centro='→'), {}),
    (203.95, apresentador(cartoes=[(0.3, 'UM PROBLEMA', RED), (1.4, 'QUE O PAI NUNCA RESOLVEU', WHITE)]), {'fx': 560, 'zv': 0.62, 'fy': 760}),
    (207.90, produto(objeto='caixa', nome='BARATO…', fundo=(120, 120, 130), obj_kw={'txt': 'SAMSUNG'}, pers=[(0.3, P + 'duvida')]), {}),
    (210.83, presente('defeito', texto='E RUIM'), {}),
    (211.88, mapa(nome='ESTADOS UNIDOS', rio=False, marcadores=[(1300, 520, 'LOJA', 0.3)], pers=[(0, P + 'lupa')]), {}),
    (214.90, loja(t_poeira=0.6, texto='A VITRINE'), {}),
    (218.00, loja(t_poeira=0.0, texto='E A SAMSUNG… NO CANTO', pers=[(0.3, P + 'bravo')], pers_x=1250), {'cam': 3}),
    (221.03, mapa(nome='FRANKFURT · 1993', rio=True, marcadores=[(960, 540, 'HOTEL', 0.4)], pers=[(0, P + 'apontando_esq')]), {}),
    (224.30, hotel(cartaz='FRANKFURT · 1993', sub='CERCA DE 200 EXECUTIVOS', t_cartaz=0.2), {}),
    (227.48, escritorio(quadro='DIAS DE REUNIÃO', grafico='cai', noite=True, ano='1993', executivos=5), {}),
    (230.13, dossie(titulo='O DIAGNÓSTICO', fotos=('SAMSUNG',), carimbo='2ª CLASSE', t_carimbo=0.7, rosto=('rosto_desconfiado', 'rosto_bravo')), {}),
    (233.74, apresentador(cartoes=[(0.3, 'A FRASE', YEL), (1.0, 'QUE VIROU LENDA', WHITE)]), {'fx': 560, 'zv': 0.62, 'fy': 760}),
    (236.59, hotel(cartaz='MUDEM TUDO', sub='MENOS A ESPOSA E OS FILHOS', t_cartaz=0.05), {}),
    (241.31, versus('QUALIDADE', 'QUANTIDADE', t_a=0.0, t_b=0.5, cores=(GREEN, (120, 120, 130)), centro='>'), {}),
    (243.06, escritorio(quadro='SERÁ?', grafico='cai', executivos=5, pers=[(0, P + 'duvida')]), {}),
    (246.38, presente('abre', texto='1994: O PRIMEIRO CELULAR'), {}),
    (248.86, presente('abre', texto='PRESENTE DE ANO-NOVO', pers=[(0.6, P + 'rindo')]), {'cam': 2}),
    (252.00, dossie(titulo='PARA AMIGOS E PARCEIROS', fotos=('AMIGOS', 'PARCEIROS'), rosto=('falando',), bilhetes=(('Feliz\nAno-Novo!', 230, 260, -6),)), {}),
    (255.16, escritorio(quadro='RECLAMAÇÕES', grafico='cai', executivos=4, pers=[(0, P + 'bravo')]), {}),
    (257.69, presente('defeito', texto='OS TELEFONES FALHAVAM'), {}),
    (259.47, presente('defeito', texto='O PRESENTE ERA…', pers=[(0.3, P + 'chocado')]), {'cam': 3}),
    (262.53, dossie(titulo='PRESENTE DE ANO-NOVO', fotos=('CELULAR',), carimbo='DEFEITO', t_carimbo=0.05, rosto=('rosto_bravo',)), {}),
    (263.82, apresentador(cartoes=[(0.2, 'DISCURSO', WHITE), (0.8, 'NÃO ADIANTA MAIS', RED)]), {'fx': 560, 'zv': 0.62, 'fy': 760}),
    (266.70, escritorio(quadro='ALGO INESQUECÍVEL', grafico='sobe', noite=True, executivos=0, pers=[(0, P + 'pensando')]), {}),
    (270.68, mapa(nome='COREIA DO SUL', rio=False, marcadores=[(1100, 620, 'GUMI', 0.4)], pers=[(0, P + 'apontando_esq')]), {}),
    (272.98, fogueira('pilha', texto='"QUALIDADE EM PRIMEIRO LUGAR"', t_texto=0.4), {'zv': 0.42}),
    (279.07, numero(150000, prefixo='', legenda='CELULARES, TELEFONES E FAX', tendencia=None, pers=[(0, P + 'chocado')]), {'zv': 0.42}),
    (282.00, fogueira('pilha', pers=[(0.2, P + 'lupa')]), {'cam': 3}),
    (284.79, fogueira('marreta', texto='MARRETAS', t_texto=0.0), {'cam': 5}),
    (286.65, versus('MONTARAM', 'QUEBRARAM', t_a=0.1, t_b=0.9, cores=(NAVY, RED)), {'zv': 0.42}),
    (288.70, fogueira('marreta'), {'cam': 2}),
    (290.80, fogueira('fogo', texto='FOGO', t_texto=0.75), {'cam': 5}),
    (292.56, numero(150000, prefixo='', legenda='VIRANDO FUMAÇA', tendencia='cai', pers=[(0, P + 'triste')]), {'zv': 0.42}),
    (295.00, fogueira('fogo', pers=[(0.3, P + 'triste')]), {'cam': 1}),
    (297.61, apresentador(cartoes=[(0.1, 'O RECADO ENTROU', GREEN)], humor='feliz'), {'fx': 560, 'zv': 0.62, 'fy': 760}),
    (298.86, numero(2, prefixo='', sufixo='%', legenda='TAXA DE DEFEITO', tendencia='cai', formato='{:.0f}', dur_contagem=0.8, pers=[(0, P + 'rindo')]), {'zv': 0.42}),
    (301.85, tom(sede(nome='SAMSUNG', pers=[(0, P + 'apontando_esq')]), 'quente'), {}),
    (305.53, chip(texto='Nº 1', legenda='EM CHIPS DE MEMÓRIA DESDE 1992'), {}),
    (308.50, ranking(itens=(('SAMSUNG', 1), ('RIVAIS', 2)), titulo='CHIPS DE MEMÓRIA'), {}),
    (311.20, ranking(itens=(('SAMSUNG', 1), ('NOKIA', 2)), titulo='CELULARES · 2012'), {'cam': 2}),
    (314.00, versus('SAMSUNG', 'NOKIA', t_a=0.0, t_b=0.6, cores=(NAVY, (120, 120, 130)), centro='>'), {}),
    (316.45, celular_hoje(texto='NO TOPO ATÉ HOJE'), {}),
    (318.29, mapa(nome='BRASIL', rio=True, marcadores=[(700, 330, 'MANAUS', 0.6), (1150, 760, 'CAMPINAS', 1.2)], pers=[(0, P + 'apontando_esq')]), {}),
    (322.50, sede(nome='FÁBRICAS NO BRASIL', fabrica=True, pers=[(0, P + 'explicando')]), {}),
    (325.80, numero(4, prefixo='', sufixo=' EM 10', legenda='SMARTPHONES DOS BRASILEIROS (PESQUISA 2025)', tendencia='sobe', formato='{:.0f}', dur_contagem=0.5), {}),
    (329.02, celular_hoje(texto='TALVEZ O QUE ESTÁ NA SUA MÃO', fundo=(193, 39, 45), pers=[(0.2, P + 'apontando_esq')]), {}),
    (331.42, banca(placa='PEIXE SECO', ano='1938'), {'cam': 4}),
    (333.99, linha_tempo(marcos=(('1938', 'Peixe seco'), ('1950', 'A guerra'), ('1951', 'As cinzas'), ('1995', 'A fogueira')), t_passo=0.6, destaque=3), {}),
    (337.60, fogueira('fogo', noite=True), {'cam': 2}),
    (341.19, apresentador(cartoes=[(0.1, 'A LIÇÃO', YEL), (1.4, 'QUEIME O QUE TE FAZ', WHITE), (2.4, 'SER SÓ MAIS UM', RED)]), {'fx': 560, 'zv': 0.62, 'fy': 760}),
    (344.60, fogueira('fogo', texto='SÓ MAIS UM?', t_texto=0.4, pers=[(0.3, P + 'bracos_cruzados')]), {'cam': 3}),
    (347.94, apresentador(cartoes=[(0.2, 'DEIXA O LIKE 👍'.replace(' 👍', ''), YEL), (2.2, 'QUAL MARCA VOCÊ QUER?', WHITE)], humor='feliz'), {'fx': 560, 'zv': 0.62, 'fy': 760}),
    (351.50, dossie(titulo='PRÓXIMO ARQUIVO', fotos=('PRÓXIMA MARCA?',), rosto=('falando',), carimbo='EM BREVE', t_carimbo=1.5), {}),
    (353.99, sede(nome='PRÓXIMO VÍDEO', noite=True, pers=[(0, P + 'apontando_esq')]), {}),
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

SHORTS = [
    (0.0, 34.42, 'ELA QUEIMOU 150 MIL CELULARES'),
    (93.08, 126.76, 'O DINHEIRO NAS CINZAS'),
    (259.42, 305.47, 'A FOGUEIRA DA SAMSUNG'),
]
