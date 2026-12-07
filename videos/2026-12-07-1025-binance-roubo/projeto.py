# O maior roubo de cripto da história: Binance, 29/10/2026 (US$ 6,3 bi). Narração 343,45 s.
import sys, os, json
sys.path.insert(0, '/home/claude/meus-videos/.claude/skills/create-video-dinheiro/kit')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cenas_hack import *
from cenas_extra import cheque, painel

NARRACAO = 'narracao.wav'
WORDS = 'words.json'
_W = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'words.json')))
DUR = 343.95


def W(prefixo, depois=0.0):
    """início da primeira palavra que começa com `prefixo` a partir do tempo `depois`"""
    p = prefixo.lower()
    for x in _W:
        k = x['w'].lower().strip('.,;:!?…"“”()')
        if x['s'] >= depois - 0.01 and k.startswith(p):
            return round(x['s'] - 0.05, 2)
    raise ValueError(f'palavra não achada: {prefixo} depois de {depois}')


HL_YEL = {'binance', 'bitcoins', 'bitcoin', 'xrp', 'eth', 'sol', 'tether', 'circle', 'fbi', 'tradertraitor', 'cz', "mcdonald's",
          'ethereum', 'changpeng', 'zhao', 'richard', 'teng', 'brasil', 'brasília', 'dólares', 'bilhões'}
HL_RED = {'roubo', 'roubada', 'adulterada', 'vírus', 'invasor', 'errado', 'falsa', 'desaparecem', 'nega', 'fim', 'hackers',
          'assustador', 'despenca', 'invasores', 'caçada', 'culpado', 'enganaram', 'roubadas', 'golpe', 'tarde'}

IMP = ['desaparecem@12', 'entrevista@27', 'pior@69', 'adulterada@80', 'errado@89', 'existia@124', 'trabalho@129',
       'dentro@145', 'dispara@190', 'saem@203', 'oito@230', 'tradertraitor@248', 'virada@271', 'enganaram@322']
IMPACTOS = [W(*((s.split('@')[0], float(s.split('@')[1])))) + 0.05 for s in IMP]

# câmeras: (z, c)
CAMS = [
    ((1.0, 1.09), ((960, 540), (960, 520))),
    ((1.14, 1.03), ((1000, 560), (930, 540))),
    ((1.08, 1.12), ((1060, 540), (870, 540))),
    ((1.08, 1.12), ((860, 540), (1050, 540))),
    ((1.22, 1.30), ((960, 440), (960, 470))),
    ((1.04, 1.0), ((960, 560), (960, 540))),
]

# (início, cena, opções)  -- opções: cam (índice ou (z, c)), fx, imp
B = []


def b(t, cena, cam=None, fx=None, imp=False, zv=1.0, fy=None):
    B.append((t, cena, cam, fx, imp, zv, fy))


P_ = lambda *a: [(0.0, a[0])] + [(t, n) for t, n in zip(a[1::2], a[2::2])]

# --- abertura
b(0.0, relogio('17:04', data='29 DE OUTUBRO DE 2026', seg0=52))
b(2.90, relogio('17:05', legenda='HORÁRIO DE BRASÍLIA', seg0=0), 1)
srv_al = servidores(alerta_t=W('alarme', 5) - 5.76 + 0.3)
b(5.76, srv_al, 0)
b(W('maior', 5.8), sede(nome='MAIOR CORRETORA', noite=True, pers='pose_chocado'), 2)
b(10.66, numero(20, prefixo='', sufixo=' MINUTOS', legenda='TEMPO DO ATAQUE', tendencia=None, fundo=(60, 20, 26)), 5)
cof1 = cofre(texto='US$ 6,3 BILHÕES', t_fluxo=0.1)
b(12.35, cof1, 0)
b(W('desaparecem', 12), cof1, ((1.25, 1.4), ((1450, 520), (1560, 520))), imp=False)
b(17.94, jornal('O MAIOR ROUBO CRIPTO DA HISTÓRIA', data='30 DE OUTUBRO DE 2026', nome_jornal='DIÁRIO CRIPTO'), 1)
b(21.47, versus('RECORDE ANTERIOR', 'BINANCE', t_a=0.1, t_b=0.9, centro='4X'), 0)
b(24.44, apresentador(cartoes=[(0.2, 'O MAIS ASSUSTADOR', WHITE), (1.4, 'NÃO É O VALOR...', YEL)]), 5, fx=560, zv=0.62, fy=760)
ent = chamada(nome='ENTREVISTA DE EMPREGO', falas=((1.6, 'Vaga dos sonhos!', 'esq'),))
b(27.33, ent, 0)
b(W('entrevista', 27), ent, 4)
# --- contexto
b(31.98, dossie(titulo='A VÍTIMA', fotos=('BINANCE',), carimbo='VÍTIMA', t_carimbo=1.3, bilhetes=(('quem?', 230, 260, -6),), recortes=(('ROUBO!', 330, 830, 3),)), 2)
b(34.38, linha_tempo(marcos=(('2017', 'Fundação'), ('2018', 'Nº 1 do mundo'), ('2019', '1º roubo'), ('2026', 'O maior roubo')), destaque=3, t_passo=0.45), 0)
b(W('programador', 34), dossie(titulo='O FUNDADOR', fotos=('CZ',), rosto=('rosto_pensativo',), bilhetes=(("ex-McDonald's", 230, 260, -6), ('programador', 1700, 560, 5)), recortes=(('2017', 330, 830, 3),)), 3)
b(41.50, numero(15000000, prefixo='US$ ', legenda='VENDENDO A PRÓPRIA MOEDA', tendencia='sobe'), 1)
sd1 = sede(nome='Nº 1 DO MUNDO', dinheiro=True, pers='pose_dinheiro')
b(45.97, sd1, 0)
b(W('maior', 46), sd1, 3)
b(50.23, mapa(nome='CLIENTES', marcadores=[(420, 380, 'BRASIL', 0.6), (1300, 300, 'ÁSIA', 0.2), (1000, 700, 'EUROPA', 0.4)], pers='pose_apontando_esq'), 1)
b(54.08, cofre(fluxo=False, texto='UM COFRE DIGITAL GIGANTE'), 1)
b(55.25, servidores(texto='VIGIADO 24 HORAS'), 0)
b(56.46, apresentador(cartoes=[(0.3, 'JÁ TINHA SIDO ROUBADA', RED)], humor='neutro'), 5, fx=560, zv=0.62, fy=760)
b(59.80, jornal('HACKERS LEVAM 7.000 BITCOINS', data='MAIO DE 2019', nome_jornal='DIÁRIO CRIPTO'), 2)
b(W('quarenta', 59.8), numero(40000000, prefixo='US$ ', legenda='EM 2019', tendencia='cai'), 0)
b(64.71, cofre(fluxo=False, texto='FUNDO DE EMERGÊNCIA', legenda='CLIENTES PAGOS'), 1)
b(67.20, apresentador(cartoes=[(0.1, 'LIÇÃO APRENDIDA?', WHITE)], lado='dir'), 5, fx=1360, zv=0.62, fy=760)
b(69.04, encapuzado(texto='O PIOR AINDA ESTAVA POR VIR', alerta=True), 0)
# --- junho
b(71.98, linha_tempo(marcos=(('JUN', 'Download'), ('SET', 'Entrevista'), ('20 OUT', 'Invasão'), ('29 OUT', 'Roubo')), destaque=0, t_passo=0.15), 1)
b(W('engenheiro', 72), escritorio(quadro='EQUIPE DAS CARTEIRAS', grafico='sobe', pers='pose_explicando'), 2)
b(W('ferramenta', 72), computador('codigo'), 0)
b(80.20, computador('instalar', t_evento=1.35), 4)
b(83.85, escritorio(quadro='NOVO COMPUTADOR', grafico='sobe', pers='pose_bracos_cruzados', executivos=3), 3)
b(W('troca', 85.5), dossie(titulo='INCIDENTE DE JUNHO', fotos=('ENG. 1',), carimbo='RESOLVIDO', t_carimbo=1.0, bilhetes=(('senhas\ntrocadas', 230, 260, -6),)), 1)
b(89.16, apresentador(cartoes=[(0.1, 'PROBLEMA RESOLVIDO?', WHITE), (1.7, 'ERRADO.', RED)], humor='neutro'), 5, fx=560, zv=0.62, fy=760)
b(91.46, encapuzado(texto='ALGUÉM ANOTOU A EQUIPE'), 0)
b(95.19, encapuzado(texto='E NÃO IA DESISTIR', alerta=True), 4)
# --- setembro
b(97.14, relogio('10:30', data='SETEMBRO DE 2026', seg0=12), 1)
b(98.23, chamada(nome='NOVA MENSAGEM', falas=((0.4, 'Vi seu perfil!', 'esq'), (1.5, 'Temos uma vaga', 'esq'))), 0)
b(W('quem', 102), dossie(titulo='"DIRETOR DE PROJETOS"', fotos=('???',), bilhetes=(('quem é?', 230, 260, -6),), recortes=(('VAGA!', 330, 830, 3),), rosto=('rosto_desconfiado',)), 2)
b(105.90, painel(valor='SALÁRIO', legenda='PROPOSTA ÓTIMA', tendencia='sobe', linhas=('VAGA +', 'BÔNUS +', 'REMOTO ✓', 'SÊNIOR')), 1)
b(107.77, numero(1, prefixo='ETAPA ', legenda='CHAMADA DE VÍDEO', tendencia=None, fundo=(30, 50, 90)), 0)
b(W('chamada', 108.5), chamada(nome='RECRUTADORA · RH', rede_social=False), 4)
b(112.68, chamada(nome='RECRUTADORA · RH', rede_social=True), ((1.0, 1.06), ((1100, 540), (1200, 540))))
b(116.02, apresentador(cartoes=[(0.1, 'TUDO PARECE REAL', WHITE), (1.6, 'FEITO PARA GANHAR CONFIANÇA', YEL)]), 5, fx=560, zv=0.62, fy=760)
pres = chamada(nome='"PRESIDENTE"', falas=((1.4, 'Faça esta tarefa', 'esq'),))
b(119.90, numero(2, prefixo='ETAPA ', legenda='CONVERSA COM O CHEFE', tendencia=None, fundo=(30, 50, 90)), 1)
b(W('conversa', 120.5), pres, 4)
b(123.97, dossie(titulo='A EMPRESA', fotos=('EMPRESA X',), carimbo='NÃO EXISTE', t_carimbo=W('existia', 124) - 123.97 + 0.05, bilhetes=(('cadê o site?', 230, 260, -6),)), 0)
b(126.75, computador('tarefa', t_evento=99), 2)
b(129.83, escritorio(quadro='O ARQUIVO', grafico='sobe', pers='pose_lupa', executivos=2), 3)
b(W('no', 132.3), computador('tarefa', t_evento=W('trabalho', 132.3) - W('no', 132.3) + 0.05, titulo='NO COMPUTADOR DO TRABALHO'), 4)
b(134.72, dossie(titulo='MALWARE', fotos=('DIA ZERO',), carimbo='INVISÍVEL', t_carimbo=2.2, bilhetes=(('nunca\nvisto', 230, 260, -6),)), 1)
b(W('segundo', 140), servidores(texto='NENHUM ALERTA'), 0)
b(W('nenhuma', 140), computador('virus', t_evento=0.2, titulo='NADA DETECTADO'), 4)
b(144.98, encapuzado(texto='O INVASOR ESTAVA DENTRO', alerta=True), 0)
# --- 20 de outubro
b(146.97, apresentador(cartoes=[(0.1, 'E ELE TEVE PACIÊNCIA', WHITE)], lado='dir'), 5, fx=1360, zv=0.62, fy=760)
b(148.48, relogio('03:12', data='20 DE OUTUBRO', seg0=40), 1)
b(149.66, rede(texto='COMPUTADOR DO ENG. 2', infecta=(0.3, 99, 99, 99)), 0)
b(W('ferramenta', 150), servidores(texto='FERRAMENTA INTERNA DE IA'), 1)
b(W('toma', 150), rede(texto='+2 MÁQUINAS', infecta=(0.0, 0.5, 1.0, 99)), 4)
b(158.42, dossie(titulo='ENGENHEIRO 1', fotos=('ENG. 1',), carimbo='DE NOVO', t_carimbo=0.9), 2)
b(160.79, computador('login', t_evento=1.6), 0)
b(164.41, linha_tempo(marcos=(('JUN', 'Download'), ('SET', 'Entrevista'), ('20 OUT', 'Controle'), ('???', 'O dia')), destaque=3, t_passo=0.3), 1)
b(166.72, relogio('17:00', data='QUINTA-FEIRA', seg0=0), 0)
# --- 29 de outubro
b(169.23, encapuzado(texto='29 DE OUTUBRO'), 4)
b(171.29, encapuzado(texto='3 HORAS EM SILÊNCIO'), 2)
b(174.50, rede(texto='CREDENCIAIS ROUBADAS', infecta=(0.0, 0.0, 0.0, 2.0)), 0)
b(W('assina', 175), cofre(fluxo=False, texto='CARTEIRAS QUENTES'), 1)
b(182.08, relogio('17:05', legenda='HORÁRIO DE BRASÍLIA', alarme=True, seg0=0), 0)
b(W('cinco', 183), cofre(rotulos=('XRP',), texto='233 MILHÕES DE XRP', t_fluxo=0.2), 1)
b(190.44, servidores(alerta_t=0.05), 0)
b(192.21, apresentador(cartoes=[(0.1, 'TARDE DEMAIS', RED)], humor='neutro'), 5, fx=560, zv=0.62, fy=760)
b(194.66, encapuzado(texto='O GOLPE MAIS PESADO', alerta=True), 1)
b(197.72, computador('login', t_evento=2.2), 3)
b(W('programa', 199), cofre(rotulos=('ETH',), texto='CARTEIRA PRINCIPAL', t_fluxo=0.1), 0)
b(203.78, relogio('17:23', legenda='3 MINUTOS E MEIO', alarme=True, seg0=30), 1)
b(W('saem', 204), numero(167464, prefixo='', sufixo=' ETH', legenda='SAEM DA CARTEIRA', tendencia='cai'), 4)
b(208.42, cofre(rotulos=('SOL', 'BTC'), texto='SOL + 18 MIL BITCOINS', t_fluxo=0.1), 0)
b(212.20, rede(nos=(('XRP', 400, 500), ('ETH', 960, 300), ('SOL', 1520, 500), ('BTC', 960, 740)), infecta=(0.0, 0.25, 0.5, 0.75), texto='+10 BLOCKCHAINS'), 1)
b(214.64, escritorio(quadro='SAQUES PAUSADOS', grafico='cai', noite=True, pers='pose_chocado'), 2)
b(216.42, apresentador(cartoes=[(0.1, 'NÃO ADIANTA', RED)], lado='dir'), 5, fx=1360, zv=0.62, fy=760)
b(218.08, computador('virus', t_evento=0.15, titulo='CONTROLE GRAVADO NA BLOCKCHAIN'), 0)
b(221.65, relogio('00:10', data='30 DE OUTUBRO · HORA UTC', legenda='QUASE 4 HORAS DEPOIS', seg0=0), 1)
b(W('cortar', 222), servidores(texto='ACESSO CORTADO'), 4)
b(227.72, painel(valor='-4,9%', legenda='BITCOIN', tendencia='cai', nome='', linhas=('BTC -4,9%', 'BNB -8,0%', 'BTC -4,9%', 'BNB -8,0%')), 0)
b(230.61, numero(8, prefixo='-', sufixo='%', legenda='MOEDA DA BINANCE', tendencia='cai', fundo=(60, 20, 26)), 5)
# --- caçada
b(233.48, dossie(titulo='A CAÇADA', fotos=('TETHER', 'CIRCLE'), bilhetes=(('congelar!', 230, 260, -6),)), 1)
b(234.76, numero(1570000000, prefixo='US$ ', legenda='CONGELADOS PELA TETHER', tendencia=None), 0)
b(238.49, numero(800000000, prefixo='US$ ', legenda='CONGELADOS PELA CIRCLE', tendencia=None, fundo=(30, 50, 90)), 2)
b(241.43, versus('US$ 2,8 BI TRAVADOS', 'US$ 3,3 BI SOLTOS', t_a=0.1, t_b=1.6, centro='VS'), 0)
b(245.74, jornal('FBI APONTA O CULPADO', data='31 DE OUTUBRO DE 2026', nome_jornal='DIÁRIO CRIPTO'), 0)
b(248.70, dossie(titulo='SUSPEITO', fotos=('TRADERTRAITOR',), carimbo='COREIA DO NORTE', t_carimbo=W('tradertraitor', 248) - 248.70 + 0.05), 2)
b(252.57, escritorio(quadro='COREIA DO NORTE NEGA', grafico='cai', noite=True, pers='pose_duvida'), 5)
b(254.63, encapuzado(texto='+ US$ 3 BI COM OS INVASORES', alerta=True), 1)
b(W('dezoito', 256), cofre(rotulos=('BTC',), texto='18.270 BITCOINS', t_fluxo=0.1), 1)
# --- clientes
b(260.95, vila(placa='SAQUES PAUSADOS', pers='pose_triste', interrog=True), 0)
b(W('sangrando', 263), painel(valor='-US$ 6,3 BI', legenda='A MAIOR DO MUNDO SANGRANDO', tendencia='cai', linhas=('SAQUES ✗', 'BNB -8%', 'BTC -4,9%', 'PÂNICO')), 1)
b(W('ninguém', 263), vila(placa='CADÊ MEU DINHEIRO?', pers='pose_duvida', interrog=True), 2)
b(269.63, apresentador(cartoes=[(0.1, 'PARECIA O FIM...', RED)], lado='dir'), 5, fx=1360, zv=0.62, fy=760)
# --- virada
b(271.41, versus('PREJUÍZO', 'VIRADA', t_a=0.0, t_b=0.6, centro='!', cores=(RED, GREEN)), 0)
b(273.39, jornal('NENHUM CLIENTE VAI PERDER UM CENTAVO', data='31 DE OUTUBRO DE 2026', nome_jornal='DIÁRIO CRIPTO'), 1)
chq = cheque(valor='US$ 6.340.000.000', para='CLIENTES', t_assina=0.8, carimbo='DO PRÓPRIO CAIXA', t_carimbo=2.4, banco='CAIXA DA EMPRESA')
b(277.23, chq, 0)
b(W('sem', 280), apresentador(cartoes=[(0.05, 'SEM EMPRÉSTIMO', WHITE), (0.95, 'SEM INVESTIDOR DE FORA', YEL)]), 5, fx=560, zv=0.62, fy=760)
b(283.98, numero(90, prefixo='', sufixo='%', legenda='REPOSTO EM 2 DIAS', tendencia='sobe', fundo=(20, 60, 40)), 0)
b(288.12, linha_tempo(marcos=(('29 OUT', 'Roubo'), ('31 OUT', '90% reposto'), ('1º NOV', 'Saques voltam')), destaque=2, t_passo=0.5), 1)
b(291.96, cofre(fluxo=False, texto='FUNDO DE EMERGÊNCIA', legenda='METADE GASTA'), 0)
b(295.62, numero(7499, prefixo='', sufixo=' BTC', legenda='SAÍRAM DO FUNDO', tendencia='cai'), 0)
b(298.89, sede(nome='BINANCE', pers='pose_explicando'), 2)
b(301.92, jornal('COPRESIDENTE PEDE DESCULPAS', data='DEZEMBRO DE 2026', nome_jornal='DIÁRIO CRIPTO'), 1)
b(W('disse', 303), escritorio(quadro='RESPONSABILIDADE', grafico='sobe', pers='pose_bracos_cruzados'), 0)
# --- lição
b(309.83, apresentador(cartoes=[(0.1, 'PENSA BEM NISSO', WHITE)], lado='dir'), 5, fx=1360, zv=0.62, fy=760)
b(310.63, cofre(fluxo=False, texto='O COFRE MAIS VIGIADO'), 0)
b(W('bilhões', 311), servidores(texto='BILHÕES EM SEGURANÇA'), 4)
b(315.84, chamada(nome='ENTREVISTA FALSA', t_falso=0.6), 1)
b(W('download', 316), computador('instalar', t_evento=0.4, titulo='DOWNLOAD ERRADO'), 0)
b(320.81, versus('CRIPTOGRAFIA', 'PESSOAS', t_a=0.0, t_b=1.6, centro='X'), 0)
b(322.64, dossie(titulo='O ELO MAIS FRACO', fotos=('ENG. 1', 'ENG. 2', 'ENG. 3'), carimbo='ENGANADOS', t_carimbo=0.3), 2)
b(324.52, apresentador(cartoes=[(0.1, 'A LIÇÃO', YEL), (2.0, 'A PORTA MAIS FRACA', WHITE), (3.6, 'É QUEM SEGURA A CHAVE', RED)]), 5, fx=560, zv=0.62, fy=760)
b(W('chave', 327), cofre(fluxo=False, texto='QUEM SEGURA A CHAVE?'), 1)
b(330.62, chamada(nome='PROPOSTA BOA DEMAIS?', falas=((0.5, 'Salário em dobro!', 'esq'),), t_falso=1.8, carimbo='GOLPE'), 0)
b(W('deixa', 331), apresentador(cartoes=[(0.1, 'DEIXA O LIKE', YEL), (1.1, 'CONTA NOS COMENTÁRIOS', WHITE)], humor='feliz', lado='dir'), 5, fx=1360, zv=0.62, fy=760)
b(336.44, sede(nome='PRÓXIMO VÍDEO', noite=True, pers='pose_apontando_esq'), 1)
b(W('perderam', 337), escritorio(quadro='QUASE PERDERAM TUDO', grafico='cai', pers='pose_chocado'), 2)
b(342.38, sede(nome='TE VEJO LÁ', noite=True, pers='pose_rindo', dinheiro=True), 0)

# ---------------------------------------------------------------- monta tomadas (divide o que passar de 3,6 s)
SHOTS = []
B.sort(key=lambda x: x[0])
_k = 0
for i, (t, cena, cam, fx, imp, zv, fy) in enumerate(B):
    t1 = B[i + 1][0] if i + 1 < len(B) else DUR
    n = max(1, int((t1 - t) / 3.2 + 0.999)) if (t1 - t) > 3.95 else 1
    for j in range(n):
        a = t + (t1 - t) * j / n
        e = t + (t1 - t) * (j + 1) / n
        cc = cam if j == 0 else None
        if cc is None:
            cc = CAMS[_k % len(CAMS)] if j == 0 else CAMS[(_k + 2 + j) % len(CAMS)]
        if isinstance(cc, int):
            cc = CAMS[cc]
        _k += 1
        SHOTS.append(Shot(round(a, 2), round(e, 2), cena, z=cc[0], c=cc[1], fx=fx, impacto=(imp and j == 0), zv=zv, fy=fy))

SHORTS = [(0.0, 31.2, 'O MAIOR ROUBO CRIPTO'), (97.14, 146.62, 'A ENTREVISTA FALSA'), (260.95, 309.58, 'A VIRADA DA BINANCE')]

# shorts: afasta a câmera só no vertical para caber os textos grandes
for _s in SHOTS:
    if any(a - 0.1 <= _s.a < b for a, b, _ in SHORTS) and _s.zv == 1.0:
        _s.zv = 0.56
        if _s.fx is None:
            _s.fx = 960
