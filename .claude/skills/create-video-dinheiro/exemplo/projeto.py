# Projeto exemplo (teste aprovado): abertura de "Adidas x Puma", 13,9 s.
# Tempos absolutos tirados de words.json (python3 KIT/video.py alinhar narracao.wav roteiro.txt).
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'kit'))
from cenas import *

NARRACAO = 'narracao.wav'
WORDS = 'words.json'
HL_YEL = {'alemã', 'sapato', 'irmãos', 'adidas', 'puma'}
HL_RED = {'ninguém', 'odiavam', 'inteira', 'meio', 'briga'}
IMPACTOS = [5.45, 8.59, 11.82, 12.74]          # tremor + flash vermelho + estrondo

SHOTS = [
    Shot(0.00, 2.60, vila(placa='SCHUHE'), z=(1.0, 1.07), c=((960, 560), (910, 560)), fx=1480),
    Shot(2.60, 4.79, oficina(objeto='tenis', quadro='1924'), z=(1.03, 1.17), c=((900, 520), (900, 520)), curva='out', fx=1320),
    Shot(4.79, 6.52, dossie(titulo='ARQUIVO Nº 03 · HERZOGENAURACH', fotos=('ADOLF', 'RUDOLF'), carimbo='RIVAIS', t_carimbo=0.66,
                            recortes=(('BRÜDERSTREIT!', 330, 830, 3), ('SPORT 1948', 1620, 820, -4)),
                            bilhetes=(('1948\nporquê?', 230, 260, -6), ('mesma\nfábrica!', 1700, 560, 5))),
         z=(1.02, 1.10), c=((920, 540), (1000, 540)), fx=960),
    Shot(6.52, 8.59, mapa(nome='HERZOGENAURACH', lados=('LADO DO ADOLF', 'LADO DO RUDOLF')), z=(1.18, 1.08), fx=960),
    Shot(8.59, 10.02, mapa(nome='HERZOGENAURACH', dividir_em=0.0, lados=('LADO DO ADOLF', 'LADO DO RUDOLF'),
                           pers=[(0.0, 'pose_chocado')]), z=(1.04, 1.0), fx=1480),
    Shot(10.02, 11.82, apresentador(cartoes=[(0.15, 'UMA BRIGA DE FAMÍLIA', YEL), (0.7, 'DUAS FÁBRICAS', WHITE), (1.1, 'UMA CIDADE DIVIDIDA', RED)]),
         z=(1.0, 1.05), fx=560, zv=0.62, fy=760),
    Shot(11.82, 13.90, versus('ADIDAS', 'PUMA', t_a=0.0, t_b=0.92), z=(1.0, 1.06), fx=960),
]

SHORTS = [(0.0, 13.9, 'IRMÃOS QUE SE ODIAVAM')]
