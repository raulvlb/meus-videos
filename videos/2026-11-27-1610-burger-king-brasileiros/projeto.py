# "Os brasileiros que compraram o Burger King" — 3G Capital
# Tempos absolutos tirados de words.json.
import sys, os
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, '/home/claude/meus-videos/.claude/skills/create-video-dinheiro/kit')
sys.path.insert(0, AQUI)
from cenas import *
from cenas_extra import *

NARRACAO = 'narracao.wav'
WORDS = 'words.json'
HL_YEL = {'burger', 'king', 'lemann', 'garantia', 'telles', 'sicupira', 'brahma', 'ambev', 'budweiser', 'anheuser-busch',
          'inbev', 'wendy\'s', 'schwartz', 'buffett', 'heinz', 'kraft', 'skechers', 'tim', 'hortons', 'popeyes',
          'bilhões', 'bilhão', 'milhões', 'dólares', 'dólar', 'mil', 'três', 'g', 'quatorze', 'quinze', 'cinquenta',
          'oitocentos', 'trinta', 'dezoito', 'quarenta', 'vinte', 'oito', 'nove', 'dez', 'quatro', 'royalties',
          'brasileiros', 'americanas', 'mcdonald\'s', 'rei', 'sonho', 'grande'}
HL_RED = {'demissões', 'policiais', 'doeu', 'cortava', 'vergonha', 'coroa', 'despenca', 'tombo', 'pior', 'doente',
          'processar', 'louca', 'cortando', 'nunca', 'absurda', 'subestimado', 'escondida', 'desligados', 'vendidos'}
IMPACTOS = [5.3, 84.3, 115.8, 138.7, 144.0, 155.3, 169.5, 233.7, 256.7, 266.5]

L = []


def s(a, cena, z=(1.0, 1.07), c=None, fx=None, **kw):
    L.append([a, cena, z, c, fx, kw])


# ---------------------------------------------------------------- P1 abertura (0–14.7)
alerta = sede_alerta('BURGER KING', 'MIAMI · 2010')
s(0.0, alerta, z=(1.0, 1.08), fx=860)
s(2.7, escritorio(quadro='DEMISSÕES', grafico='cai', executivos=4, pers=[(0, 'pose_chocado')]), z=(1.04, 1.12), fx=1300, zv=0.8)
s(4.8, sede_alerta('BURGER KING', 'SEDE', pers=[(0.3, 'pose_chocado')]), z=(1.15, 1.25), c=((860, 500), (900, 520)), fx=1200, zv=0.75)
s(6.8, alerta, z=(1.2, 1.1), c=((400, 800), (600, 800)), fx=500)
s(8.9, apresentador(cartoes=[(0.1, 'POLÍCIA NA SEDE', RED), (0.5, 'EQUIPE MÉDICA', WHITE), (1.0, 'POR PRECAUÇÃO', YEL)]), z=(1.0, 1.05), fx=560, zv=0.62, fy=760)
s(10.1, numero(250, prefixo='+', legenda='DEMITIDOS SÓ NA SEDE', tendencia='cai', formato='{:,.0f}'), z=(1.0, 1.06), fx=960)
s(12.8, escritorio(quadro='VAZIO', grafico='cai', executivos=0, noite=True, pers=[(0, 'pose_triste')]), z=(1.05, 1.0), fx=1450, zv=0.8)
# ---------------------------------------------------------------- P2 (14.7–23.7)
s(14.7, dossie(titulo='QUEM MANDOU?', fotos=('???', '???', '???'), recortes=(('BURGER KING VENDIDO', 330, 860, 3),),
               bilhetes=(('quem\nsão?', 1700, 600, 5),), rosto=('rosto_desconfiado',)), z=(1.0, 1.08), fx=960)
s(16.0, dossie(titulo='3 BRASILEIROS', fotos=('LEMANN', 'TELLES', 'SICUPIRA'), carimbo='BRASILEIROS', t_carimbo=0.5,
               recortes=(('DESCONHECIDOS', 330, 860, 3),), bilhetes=(('ninguém\nconhecia', 1700, 600, 5),),
               rosto=('rosto_desconfiado', 'rosto_surpreso')), z=(1.06, 1.12), c=((960, 520), (1000, 540)), fx=960)
s(19.4, destaque('burger', nome='O REI DO HAMBÚRGUER', coroa=0), z=(1.0, 1.08), c=((860, 540), (860, 540)), fx=860)
s(21.7, lanchonete('BURGER KING', pers=[(0.1, 'pose_apontando_esq')]), z=(1.0, 1.06), fx=1150, zv=0.7)
# ---------------------------------------------------------------- P3 (23.7–35.9)
s(23.7, mapa(nome='RIO DE JANEIRO', marcadores=[(1400, 600, 'RIO', 0.3)], pers=[(0, 'pose_pensando')], pers_x=500), z=(1.15, 1.05), fx=1300)
s(26.9, quadra('JORGE PAULO LEMANN', pers=[(0.2, 'pose_explicando')]), z=(1.0, 1.07), fx=1020, zv=0.62)
q_davis = quadra('COPA DAVIS')
s(29.3, q_davis, z=(1.12, 1.2), c=((900, 700), (1000, 700)), fx=900)
s(30.2, apresentador(cartoes=[(0.2, 'NUNCA SERIA', WHITE), (0.7, 'UM ASTRO DAS QUADRAS', RED)], humor='neutro', lado='esq'), z=(1.0, 1.05), fx=560, zv=0.62, fy=760)
s(33.1, quadra('DA RAQUETE PRO DINHEIRO', dinheiro=True, pers=[(0.2, 'pose_dinheiro')]), z=(1.0, 1.08), fx=1020, zv=0.62)
# ---------------------------------------------------------------- P4 (35.9–48.1)
s(35.9, jornal(manchete='COMPRA-SE CORRETORA', data='RIO DE JANEIRO, 1971', nome_jornal='JORNAL DO RIO'), z=(1.0, 1.06), fx=900)
s(37.4, escritorio(quadro='CORRETORA GARANTIA', grafico='sobe', executivos=2, ano='1971', pers=[(0, 'pose_explicando')]), z=(1.02, 1.1), fx=1300, zv=0.8)
s(40.0, numero(800000, prefixo='US$ ', legenda='O PREÇO DA GARANTIA', tendencia='sobe'), z=(1.0, 1.06), fx=960)
socios = dossie(titulo='OS SÓCIOS', fotos=('LEMANN', 'TELLES', 'SICUPIRA'), carimbo='PARA SEMPRE', t_carimbo=1.1,
                recortes=(('GARANTIA 1971', 330, 860, 3),), bilhetes=(('o trio', 1700, 600, 5),), rosto=('falando',))
s(42.3, socios, z=(1.0, 1.06), fx=960)
s(45.4, socios, z=(1.25, 1.35), c=((1200, 500), (1300, 480)), fx=1250)
# ---------------------------------------------------------------- P5 (48.1–61.7)
s(48.1, escritorio(quadro='A REGRA ERA DURA', grafico='sobe', executivos=4, pers=[(0, 'pose_bracos_cruzados')]), z=(1.0, 1.07), fx=1300, zv=0.8)
s(50.5, destaque('livro', nome='SEGUNDO O LIVRO', fundo=(40, 70, 130)), z=(1.0, 1.08), fx=860)
s(52.2, apresentador(cartoes=[(0.1, 'POBRE', WHITE), (0.8, 'INTELIGENTE', WHITE)]), z=(1.0, 1.05), fx=560, zv=0.62, fy=760)
s(54.4, apresentador(cartoes=[(0.1, 'FOME DE FICAR RICO', YEL)], lado='dir'), z=(1.05, 1.0), fx=1360, zv=0.62, fy=760)
s(57.0, escritorio(quadro='ENTREGOU = SÓCIO', grafico='sobe', executivos=3, pers=[(0, 'pose_dinheiro')]), z=(1.0, 1.08), fx=1300, zv=0.8)
s(59.4, escritorio(quadro='NÃO ENTREGOU = RUA', grafico='cai', executivos=3, pers=[(0, 'pose_bravo')]), z=(1.08, 1.0), fx=1300, zv=0.8)
# ---------------------------------------------------------------- P6 (61.7–71.8)
s(61.7, dossie(titulo='EMPRESAS EM CRISE', fotos=('LOJA', 'CERVEJARIA'), carimbo='À VENDA', t_carimbo=1.2,
               recortes=(('CRISE!', 330, 860, 3), ('PREJUÍZO', 1620, 840, -4)), bilhetes=(('compra\ntudo', 230, 260, -6),), rosto=None), z=(1.0, 1.07), fx=960)
s(64.1, lanchonete('LOJAS AMERICANAS', placa='1982', pers=[(0.1, 'pose_apontando_esq')]), z=(1.0, 1.07), fx=1300, zv=0.85)
s(66.8, destaque('cerveja', nome='BRAHMA · 1989', txt='BRAHMA', fundo=(170, 40, 40)), z=(1.0, 1.08), fx=860)
s(69.6, linha_tempo(marcos=(('1982', 'Lojas Americanas'), ('1989', 'Brahma'), ('1999', 'Ambev')), t_passo=0.45, destaque=2), z=(1.0, 1.05), fx=1400)
# ---------------------------------------------------------------- P7 (71.8–87.7)
s(71.8, sede(nome='AMBEV', fabrica=True, pers=[(0.1, 'pose_rindo')]), z=(1.0, 1.07), fx=1300, zv=0.85)
s(74.0, versus('AMBEV', 'INTERBREW', t_a=0.15, t_b=0.9, centro='+'), z=(1.0, 1.06), fx=960)
s(76.2, numero(2004, prefixo='', legenda='NASCE A INBEV', tendencia='sobe', formato='{:.0f}', dur_contagem=0.7), z=(1.0, 1.05), fx=960)
s(77.3, jornal(manchete='BRASILEIROS COMPRAM A BUDWEISER', data='2008', nome_jornal='THE DAILY TIMES'), z=(1.0, 1.06), fx=900)
bud = destaque('cerveja', nome='A MAIS AMERICANA', txt='BUDWEISER', fundo=(29, 53, 87))
s(80.0, bud, z=(1.0, 1.08), fx=860)
s(81.4, bud, z=(1.3, 1.4), c=((860, 470), (860, 450)), fx=860)
s(83.9, apresentador(cartoes=[(0.3, 'MAS O PIOR…', RED), (1.2, 'AINDA ESTAVA POR VIR', WHITE)]), z=(1.0, 1.06), fx=560, zv=0.62, fy=760)
s(85.9, lanchonete('BURGER KING', triste=True), z=(1.0, 1.08), fx=960, zv=0.8)
# ---------------------------------------------------------------- P8 (87.7–97.9)
s(87.7, lanchonete('BURGER KING', triste=True, pers=[(0.2, 'pose_triste')], placa='2010'), z=(1.1, 1.18), c=((960, 500), (1000, 520)), fx=1400, zv=0.8)
s(90.3, escritorio(quadro='VENDAS', grafico='cai', executivos=4, pers=[(0, 'pose_duvida')]), z=(1.0, 1.08), fx=1300, zv=0.8)
s(91.8, jornal(manchete='FRANQUEADOS PROCESSAM A EMPRESA', data='2009', nome_jornal='FAST FOOD NEWS'), z=(1.0, 1.06), fx=900)
s(94.2, destaque('burger', nome='DUPLO POR 1 DÓLAR', fundo=(46, 120, 80)), z=(1.0, 1.08), fx=860)
s(96.1, numero(1, prefixo='US$ ', legenda='E O FRANQUEADO NO PREJUÍZO', tendencia='cai', formato='{:.0f}', dur_contagem=0.4), z=(1.0, 1.05), fx=960)
# ---------------------------------------------------------------- P9 (97.9–113.9)
s(97.9, dossie(titulo='A OFERTA', fotos=('LEMANN', 'TELLES', 'SICUPIRA'), carimbo='3G CAPITAL', t_carimbo=1.0,
               recortes=(('NOVO FUNDO', 330, 860, 3),), bilhetes=(('2004', 1700, 600, 5),), rosto=('falando',)), z=(1.0, 1.07), fx=960)
s(101.1, escritorio(quadro='OFERTA', grafico='sobe', executivos=4, pers=[(0, 'pose_apontando_dir')]), z=(1.0, 1.07), fx=1300, zv=0.8)
s(102.4, numero(4, prefixo='US$ ', sufixo=' BILHÕES', legenda='CONTANDO AS DÍVIDAS', tendencia='sobe', formato='{:.0f}', dur_contagem=0.6), z=(1.0, 1.06), fx=960)
s(105.3, numero(45, prefixo='+', sufixo='%', legenda='ACIMA DO VALOR NA BOLSA', tendencia='sobe', formato='{:.0f}', dur_contagem=0.8), z=(1.0, 1.06), fx=960)
s(108.1, sede(nome='WALL STREET', noite=True, pers=[(0.1, 'pose_duvida')]), z=(1.0, 1.08), fx=1300, zv=0.85)
s(110.4, apresentador(cartoes=[(0.4, 'COMO VÃO RECUPERAR', WHITE), (1.0, 'ESSE DINHEIRO?', YEL)], lado='dir'), z=(1.0, 1.05), fx=1360, zv=0.62, fy=760)
# ---------------------------------------------------------------- P10 (113.9–126.8)
s(113.9, apresentador(cartoes=[(0.1, 'A RESPOSTA VEIO RÁPIDO', WHITE), (1.8, 'E DOEU', RED)]), z=(1.0, 1.06), fx=560, zv=0.62, fy=760)
s(116.6, jatinho('VENDIDO', t_carimbo=1.8), z=(1.0, 1.08), fx=860)
s(119.3, frigobar(t_off=1.6), z=(1.0, 1.08), fx=860)
papel = impressora(t2=1.2)
s(122.1, papel, z=(1.0, 1.06), fx=860)
s(124.8, papel, z=(1.15, 1.08), c=((1100, 540), (1100, 540)), fx=1300)
# ---------------------------------------------------------------- P11 (126.8–139.9)
s(126.8, numero(0, prefixo='', sufixo='', legenda='ORÇAMENTO BASE ZERO', tendencia='cai', formato='{:.0f}'), z=(1.0, 1.08), fx=960)
s(129.8, escritorio(quadro='TODO GASTO: POR QUÊ?', grafico='cai', executivos=4, pers=[(0, 'pose_lupa')]), z=(1.0, 1.08), fx=1300, zv=0.8)
s(131.8, dossie(titulo='JUSTIFIQUE DO ZERO', fotos=('VIAGENS', 'MARKETING', 'ESCRITÓRIO'), recortes=(('GASTO 2010', 330, 860, 3),),
                bilhetes=(('por quê?', 1700, 600, 5),), rosto=('rosto_desconfiado',)), z=(1.0, 1.06), fx=960)
s(134.3, escritorio(quadro='ANO PASSADO? NÃO IMPORTA', grafico='cai', executivos=3, noite=True, pers=[(0, 'pose_bracos_cruzados')]), z=(1.06, 1.0), fx=1300, zv=0.8)
s(137.0, dossie(titulo='SEM EXPLICAÇÃO?', fotos=('GASTO',), carimbo='CORTADO', t_carimbo=1.7, recortes=(('CUSTOS', 330, 860, 3),),
                bilhetes=(('fora!', 1700, 600, 5),), rosto=('rosto_desconfiado', 'rosto_bravo')), z=(1.0, 1.1), fx=960)
# ---------------------------------------------------------------- P12 (139.9–156.2)
s(139.9, escritorio(quadro='RESULTADO', grafico='cai', executivos=4, pers=[(0, 'pose_duvida')]), z=(1.0, 1.08), fx=1300, zv=0.8)
s(142.6, jornal(manchete="WENDY'S PASSA O BURGER KING", data='2012 · VENDAS DE 2011', nome_jornal='THE DAILY TIMES'), z=(1.0, 1.07), fx=900)
vs_w = versus("WENDY'S", 'BURGER KING', t_a=0.2, t_b=1.3, cores=(RED, NAVY))
s(145.5, vs_w, z=(1.0, 1.06), fx=960)
s(147.4, vs_w, z=(1.08, 1.14), fx=1460)
s(149.2, numero(8.5, prefixo='US$ ', sufixo=' BI', legenda="WENDY'S EM 2011", tendencia='sobe', formato='{:,.1f}', decimais=1, dur_contagem=0.7), z=(1.0, 1.06), fx=960)
s(150.9, numero(8.4, prefixo='US$ ', sufixo=' BI', legenda='BURGER KING EM 2011', tendencia='cai', formato='{:,.1f}', decimais=1, dur_contagem=0.7), z=(1.0, 1.06), fx=960)
s(153.6, destaque('burger', nome='O REI PERDEU A COROA', coroa=0, t_coroa=1.5, fundo=(90, 30, 40)), z=(1.0, 1.1), fx=860)
# ---------------------------------------------------------------- P13 (156.2–173.6)
s(156.2, apresentador(cartoes=[(0.2, 'QUE VERGONHA', RED)], lado='dir'), z=(1.0, 1.06), fx=1360, zv=0.62, fy=760)
s(158.4, linha_tempo(marcos=(('1972', 'Nº 2 nos EUA'), ('2010', 'Ainda Nº 2'), ('2011', 'Caiu para Nº 3')), t_passo=0.7, destaque=2), z=(1.0, 1.05), fx=1300)
s(161.1, numero(2, prefixo='Nº ', legenda='DOS HAMBÚRGUERES NOS EUA', tendencia=None, formato='{:.0f}', dur_contagem=0.3), z=(1.0, 1.06), fx=960)
s(163.0, linha_tempo(marcos=(('1972', 'Nº 2 nos EUA'), ('2010', 'Ainda Nº 2'), ('2011', 'Caiu para Nº 3')), t_passo=0.3, destaque=2), z=(1.2, 1.3), c=((1300, 560), (1400, 560)), fx=1400)
s(164.7, lanchonete('BURGER KING', triste=True, interrog=True, pers=[(0.2, 'pose_chocado')]), z=(1.0, 1.07), fx=1400, zv=0.8)
s(167.2, trono('APOSENTADO', t_carimbo=2.2, texto='O MASCOTE'), z=(1.0, 1.08), fx=860)
s(170.3, dossie(titulo='E OS BRASILEIROS?', fotos=('LEMANN', 'TELLES', 'SICUPIRA'), recortes=(('CORTES', 330, 860, 3),),
                bilhetes=(('nem\nligaram', 1700, 600, 5),), rosto=('rosto_desconfiado',)), z=(1.0, 1.08), fx=960)
s(171.5, escritorio(quadro='CORTES', grafico='cai', executivos=2, pers=[(0, 'pose_bracos_cruzados')]), z=(1.0, 1.08), fx=1300, zv=0.8)
# ---------------------------------------------------------------- P14 (173.6–184.9)
s(173.6, apresentador(cartoes=[(0.3, 'APOSTA AINDA', WHITE), (1.3, 'MAIS LOUCA', RED)]), z=(1.0, 1.06), fx=560, zv=0.62, fy=760)
s(176.5, escritorio(quadro='NOVO CEO', grafico='sobe', executivos=1, pers=[(0, 'pose_apontando_esq')]), z=(1.0, 1.08), fx=1300, zv=0.8)
s(178.4, dossie(titulo='O NOVO CEO', fotos=('DANIEL SCHWARTZ',), carimbo='32 ANOS', t_carimbo=1.7, recortes=(('ANALISTA', 330, 860, 3),),
                bilhetes=(('nunca\nfritou\nhambúrguer', 1700, 600, 5),), rosto=('rosto_desconfiado', 'rosto_chocado')), z=(1.0, 1.1), fx=960)
s(182.3, lanchonete('BURGER KING', interrog=True, pers=[(0.1, 'pose_duvida')], placa='NUNCA TRABALHOU AQUI'), z=(1.0, 1.07), fx=1400, zv=0.8)
# ---------------------------------------------------------------- P15 (184.9–196.8)
s(184.9, dossie(titulo='O PLANO', fotos=('PEÇA ESCONDIDA',), carimbo='SEGREDO', t_carimbo=1.0, recortes=(('ESTRATÉGIA', 330, 860, 3),),
                bilhetes=(('???', 1700, 600, 5),), rosto=('rosto_desconfiado',)), z=(1.0, 1.08), fx=960)
s(187.5, numero(1000, prefixo='+', legenda='RESTAURANTES PRÓPRIOS', tendencia='sobe', formato='{:,.0f}', pers=[(0, 'pose_explicando')]), z=(1.0, 1.06), fx=960)
pins = [(x, y, 'VENDIDO', 0.1 + 0.18 * i) for i, (x, y) in enumerate([(300, 320), (620, 560), (420, 820), (1250, 300), (1500, 640), (1720, 420), (1150, 860)])]
s(190.4, mapa(nome='EUA', rio=False, marcadores=pins, pers=[(0, 'pose_apontando_dir')], pers_x=1000), z=(1.0, 1.06), fx=1000)
s(193.2, numero(52, prefixo='', legenda='SOBRARAM SÓ 52', tendencia='cai', formato='{:.0f}', dur_contagem=0.6), z=(1.0, 1.06), fx=960)
s(195.0, destaque('burger', nome='TESTES E TREINAMENTO', fundo=(29, 53, 87)), z=(1.0, 1.08), fx=860)
# ---------------------------------------------------------------- P16 (196.8–208.9)
s(196.8, apresentador(cartoes=[(0.3, 'PENSA NISSO', YEL)], lado='dir'), z=(1.0, 1.06), fx=1360, zv=0.62, fy=760)
fr = lanchonete('FRANQUEADO', pers=[(0.1, 'pose_apontando_esq')], placa='REFORMA · ALUGUEL')
s(198.6, fr, z=(1.0, 1.06), fx=1350, zv=0.8)
s(200.4, fr, z=(1.25, 1.3), c=((960, 330), (960, 340)), fx=960)
s(202.6, sede(nome='BURGER KING', dinheiro=True, pers=[(0.1, 'pose_dinheiro')]), z=(1.0, 1.08), fx=1300, zv=0.85)
s(205.0, numero(0, prefixo='ROYALTIES ', sufixo='', legenda='UMA PARTE DE CADA VENDA', tendencia='sobe', formato='', dur_contagem=0.3), z=(1.0, 1.06), fx=960)
s(207.0, apresentador(cartoes=[(0.1, 'QUASE NENHUM CUSTO', GREEN)]), z=(1.0, 1.06), fx=560, zv=0.62, fy=760)
# ---------------------------------------------------------------- P17 (208.9–220.7)
s(208.9, jornal(manchete='BURGER KING VOLTA À BOLSA', data='2012', nome_jornal='THE DAILY TIMES'), z=(1.0, 1.07), fx=900)
s(211.5, escritorio(quadro='LUCRO 2013', grafico='sobe', executivos=4, ano='2013', pers=[(0, 'pose_dinheiro')]), z=(1.0, 1.08), fx=1300, zv=0.8)
s(213.6, numero(99, prefixo='+', sufixo='%', legenda='LUCRO EM 2013', tendencia='sobe', formato='{:.0f}', dur_contagem=0.5), z=(1.0, 1.06), fx=960)
s(215.3, numero(2, sufixo='X', prefixo='', legenda='A AÇÃO EM 18 MESES', tendencia='sobe', formato='{:.0f}', dur_contagem=0.5), z=(1.0, 1.08), fx=960)
s(218.0, numero(-8, sufixo='%', prefixo='', legenda="AÇÃO DO MCDONALD'S", tendencia='cai', formato='{:.0f}', dur_contagem=0.5), z=(1.0, 1.06), fx=960)
# ---------------------------------------------------------------- P18 (220.7–234.7)  VIRADA
s(220.7, dossie(titulo='O QUE NINGUÉM CONTA', fotos=('3G CAPITAL',), carimbo='CONFIDENCIAL', t_carimbo=1.6, recortes=(('O BOLSO', 330, 860, 3),),
                bilhetes=(('quanto\ncolocaram?', 1700, 600, 5),), rosto=('falando',)), z=(1.0, 1.08), fx=960)
s(223.7, escritorio(quadro='DO PRÓPRIO BOLSO', grafico='sobe', executivos=3, pers=[(0, 'pose_dinheiro')]), z=(1.0, 1.08), fx=1300, zv=0.8)
s(226.8, numero(1.5, prefixo='US$ ', sufixo=' BI', legenda='DINHEIRO DA 3G', tendencia=None, formato='{:,.1f}', decimais=1, dur_contagem=0.6), z=(1.0, 1.06), fx=960)
s(228.8, escritorio(quadro='O RESTO: DÍVIDA', grafico='cai', executivos=3, pers=[(0, 'pose_explicando')]), z=(1.05, 1.0), fx=1300, zv=0.8)
s(230.6, linha_tempo(marcos=(('2010', 'A compra'), ('2016', 'O ganho')), t_passo=0.8, destaque=1), z=(1.0, 1.05), fx=1200)
s(233.3, numero(14, prefixo='US$ ', sufixo=' BILHÕES', legenda='DE GANHO', tendencia='sobe', formato='{:.0f}', dur_contagem=0.5, t_impacto=0.4), z=(1.0, 1.1), fx=960)
# ---------------------------------------------------------------- P19 (234.7–244.4)
s(234.9, numero(10, prefixo='QUASE ', sufixo='X', legenda='O DINHEIRO INVESTIDO', tendencia='sobe', formato='{:.0f}', dur_contagem=0.5), z=(1.0, 1.06), fx=960)
s(236.7, sede(nome='WALL STREET', dinheiro=True, pers=[(0.1, 'pose_rindo')]), z=(1.0, 1.08), fx=1300, zv=0.85)
s(239.1, apresentador(cartoes=[(0.3, 'E LEMANN TEVE', WHITE), (1.0, 'UMA IDEIA', YEL)]), z=(1.0, 1.06), fx=560, zv=0.62, fy=760)
s(242.2, dossie(titulo='O SÓCIO', fotos=('LEMANN', 'WARREN BUFFETT'), carimbo='PARCERIA', t_carimbo=1.3,
                recortes=(('BILIONÁRIOS', 330, 860, 3),), bilhetes=(('2013', 1700, 600, 5),), rosto=None), z=(1.0, 1.08), fx=960)
# ---------------------------------------------------------------- P20 (244.4–257.8)
s(244.4, destaque('ketchup', nome='HEINZ', txt='KETCHUP', fundo=(170, 30, 30)), z=(1.0, 1.08), fx=860)
s(247.4, destaque('cafe', nome='TIM HORTONS', txt='CAFÉ', fundo=(150, 40, 40)), z=(1.0, 1.08), fx=860)
s(249.5, versus('HEINZ', 'KRAFT', t_a=0.1, t_b=1.0, centro='+'), z=(1.0, 1.06), fx=960)
tr = trio(carimbo='MESMO SOTAQUE', t_carimbo=4.9, texto='HAMBÚRGUER · KETCHUP · CERVEJA')
s(251.8, tr, z=(1.0, 1.06), fx=900)
s(254.4, trio(carimbo='MESMO SOTAQUE', t_carimbo=2.3, texto='BRASILEIROS'), z=(1.1, 1.0), fx=900)
# ---------------------------------------------------------------- P21 (257.8–269.4)
s(257.8, apresentador(cartoes=[(0.1, 'MAS TEM TOMBO', RED)], lado='dir'), z=(1.0, 1.06), fx=1360, zv=0.62, fy=760)
s(259.9, jornal(manchete='KRAFT HEINZ: MARCAS VALEM MENOS', data='2019', nome_jornal='THE DAILY TIMES'), z=(1.0, 1.07), fx=900)
s(263.1, numero(15.4, prefixo='-US$ ', sufixo=' BI', legenda='NO VALOR DAS MARCAS', tendencia='cai', formato='{:,.1f}', decimais=1, dur_contagem=0.7), z=(1.0, 1.06), fx=960)
s(266.1, numero(-27, sufixo='%', prefixo='', legenda='EM UM ÚNICO DIA', tendencia='cai', formato='{:.0f}', dur_contagem=0.5), z=(1.0, 1.1), fx=960)
# ---------------------------------------------------------------- P22 (269.4–278.9)
s(269.4, escritorio(quadro='CORTAR CUSTO', grafico='sobe', executivos=4, pers=[(0, 'pose_explicando')]), z=(1.0, 1.08), fx=1300, zv=0.8)
s(272.4, escritorio(quadro='E O PRODUTO?', grafico='cai', executivos=4, pers=[(0, 'pose_duvida')]), z=(1.08, 1.0), fx=1300, zv=0.8)
s(275.3, jornal(manchete='3G SAI DA KRAFT HEINZ', data='2023', nome_jornal='THE DAILY TIMES'), z=(1.0, 1.07), fx=900)
s(277.3, destaque('ketchup', nome='VENDEU TUDO', txt='KETCHUP', fundo=(90, 30, 40), carimbo='VENDIDO', t_carimbo=0.3), z=(1.0, 1.06), fx=860)
# ---------------------------------------------------------------- P23 (278.9–292.0)
s(278.9, sede(nome='BURGER KING', pers=[(0.1, 'pose_apontando_esq')]), z=(1.0, 1.08), fx=1300, zv=0.85)
s(281.2, versus('TIM HORTONS', 'POPEYES', t_a=0.5, t_b=1.1, cores=(RED, (220, 110, 40))), z=(1.0, 1.06), fx=960)
s(283.5, dossie(titulo='OS SUBESTIMADOS', fotos=('LEMANN', 'TELLES', 'SICUPIRA'), carimbo='SUBESTIMADOS', t_carimbo=2.3,
                recortes=(('QUEM SÃO ELES?', 330, 860, 3),), bilhetes=(('ninguém\nlevava a\nsério', 1700, 600, 5),), rosto=('falando',)), z=(1.0, 1.1), fx=960)
s(287.4, destaque('tenis', nome='SKECHERS', fundo=(29, 53, 87)), z=(1.0, 1.08), fx=860)
s(289.2, numero(9.4, prefixo='US$ ', sufixo=' BI', legenda='O PREÇO DA SKECHERS · 2025', tendencia='sobe', formato='{:,.1f}', decimais=1, dur_contagem=0.6), z=(1.0, 1.06), fx=960)
# ---------------------------------------------------------------- P24 (292.0–305.7)
s(292.0, apresentador(cartoes=[(0.1, 'A LIÇÃO', YEL)]), z=(1.0, 1.06), fx=560, zv=0.62, fy=760)
s(294.0, trio(xis=True, texto='NÃO INVENTARAM NADA DISSO'), z=(1.0, 1.06), fx=900)
s(296.7, escritorio(quadro='EMPRESAS CANSADAS', grafico='cai', executivos=4, pers=[(0, 'pose_pensando')]), z=(1.0, 1.08), fx=1300, zv=0.8)
s(299.1, escritorio(quadro='NOVO JEITO DE GASTAR', grafico='sobe', executivos=4, pers=[(0, 'pose_dinheiro')]), z=(1.08, 1.0), fx=1300, zv=0.8)
s(301.4, apresentador(cartoes=[(0.4, 'A VIRADA NÃO ESTÁ', WHITE), (1.3, 'NO PRODUTO…', WHITE)], lado='dir'), z=(1.0, 1.06), fx=1360, zv=0.62, fy=760)
s(304.1, numero(0, prefixo='ESTÁ NA CONTA', sufixo='', legenda='', tendencia='sobe', formato='', dur_contagem=0.2, pers=[(0, 'pose_apontando_esq')]), z=(1.0, 1.08), fx=960)
# ---------------------------------------------------------------- P25 (305.7–317.3)
s(305.7, apresentador(cartoes=[(0.2, 'JÁ FOI SUBESTIMADO?', YEL)]), z=(1.0, 1.06), fx=560, zv=0.62, fy=760)
s(308.8, apresentador(cartoes=[(0.1, 'DEIXA O LIKE', RED), (1.2, 'COMENTA A MARCA', WHITE)], lado='dir'), z=(1.0, 1.06), fx=1360, zv=0.62, fy=760)
s(311.0, lanchonete('PRÓXIMO VÍDEO', interrog=True, pers=[(0.1, 'pose_duvida')]), z=(1.0, 1.07), fx=1400, zv=0.8)
s(313.1, dossie(titulo='PRÓXIMA HISTÓRIA', fotos=('???',), recortes=(('EM BREVE', 330, 860, 3),), bilhetes=(('não\nperca', 1700, 600, 5),),
                rosto=('rosto_desconfiado',)), z=(1.0, 1.08), fx=960)
prox = dossie(titulo='PRÓXIMA HISTÓRIA', fotos=('???',), carimbo='ABSURDA', t_carimbo=0.6, recortes=(('EM BREVE', 330, 860, 3),),
              bilhetes=(('não\nperca', 1700, 600, 5),), rosto=('rosto_desconfiado', 'rosto_chocado'))
s(315.0, prox, z=(1.1, 1.2), fx=960)

FIM = 317.3
SHOTS = []
for i, (a, cena, z, c, fx, kw) in enumerate(L):
    b = L[i + 1][0] if i + 1 < len(L) else FIM
    if 'zv' not in kw:
        nome_cena = getattr(cena, '__qualname__', '').split('.')[0]
        kw['zv'] = {'jornal': 0.56, 'destaque': 0.58, 'numero': 0.6, 'versus': 0.6, 'trio': 0.6, 'linha_tempo': 0.6}.get(nome_cena, 0.68)
    SHOTS.append(Shot(a, b, cena, z=z, c=c, fx=fx, **kw))

SHORTS = [
    (0.0, 47.7, 'QUEM COMPROU O BURGER KING?'),
    (108.95, 156.0, 'OS CORTES DOS BRASILEIROS'),
    (220.65, 257.55, 'US$ 14 BILHÕES DE LUCRO'),
]
