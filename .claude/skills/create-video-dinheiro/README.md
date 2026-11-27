# create-video-dinheiro

Assets e código da skill `/create-video-dinheiro` (vídeos de histórias de empresas, 2D animado, narração Sadaltager).

## Pastas

- `assets/personagem/`: PNGs do narrador com fundo transparente. Para trocar ou adicionar uma pose ou expressão, suba o PNG aqui mantendo o padrão de nome:
  - `pose_*.png`: corpo inteiro (explicando, apontando_dir, apontando_esq, bracos_cruzados, chocado, pensando, rindo, triste, bravo, lupa, dinheiro, duvida). Pode adicionar novas poses; elas ficam disponíveis pelo nome do arquivo.
  - `rosto_*.png`: busto (neutro, feliz, rindo, surpreso, chocado, desconfiado, triste, bravo, pensativo).
  - Boca sincronizada (precisam ter o MESMO enquadramento): `rosto_falando_fechada`, `rosto_boca_aberta`, `rosto_olhos_fechados`, `rosto_feliz`, `rosto_sorriso_aberto`.
- `assets/musica/musica-fundo.mp3`: trilha padrão.
- `assets/fontes/`: Anton, Anonymous Pro e Comic Relief (licença OFL).
- `kit/`: motor 2D (`engine.py`), cenas-modelo (`cenas.py`), linha de produção (`video.py`), alinhamento (`align.py`) e efeitos sonoros (`sfxlib.py`).
- `exemplo/`: o teste aprovado (abertura de Adidas x Puma), com narração, words.json e projeto.py.
- `historico.md`: vídeos já produzidos (para não repetir tema).
