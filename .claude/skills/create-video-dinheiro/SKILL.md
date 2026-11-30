---
name: create-video-dinheiro
description: Produz vídeos longos (5+ min) do canal de histórias de empresas em 2D animado, voz Sadaltager e ritmo acelerado, mais 3 shorts, thumbnails e textos. Use com /create-video-dinheiro.
---

# /create-video-dinheiro

Canal brasileiro de **histórias de empresas e marcas contadas como drama**: história real + gancho de humilhação, injustiça ou erro + virada no fim. Vale empresa do mundo todo, desde que o brasileiro conheça a marca ou tenha relação com ela. Tudo é feito com IA: roteiro, narração, animação 2D por código, shorts, thumbnails e textos.

Entregas de cada execução:
1. `video.mp4`: 1920x1080, **no mínimo 5 minutos** (alvo de 5:30 a 6:30).
2. `thumb.jpg`: thumbnail horizontal, 1280x720.
3. `short_1.mp4`, `short_2.mp4`, `short_3.mp4`: 1080x1920, de 30 a 58 s, tirados do vídeo.
4. `thumb_short_1.jpg`, `thumb_short_2.jpg`, `thumb_short_3.jpg`: capas verticais, 1080x1920.
5. `publicacao.md`: título e descrição do vídeo e dos 3 shorts.

O fluxo tem duas paradas para a pessoa: a escolha da ideia (etapa 1) e, opcionalmente, a aprovação do roteiro, se ela pedir. Fora isso, produza tudo de uma vez e mantenha uma lista de tarefas visível.

## 0. Preparação (sempre)

O código, os PNGs do personagem, as fontes e a música ficam **na própria pasta da skill** (`create-video-dinheiro/`), que é guardada no repositório privado `raulvlb/meus-videos` em `.claude/skills/create-video-dinheiro/`. Nos comandos abaixo, `D` é o caminho absoluto dessa pasta; escreva o caminho completo em cada comando, porque variáveis do shell não passam de um comando para o outro.

1. Ache a pasta (a primeira que tiver `kit/video.py`):
   ```
   for d in /home/claude/meus-videos/.claude/skills/create-video-dinheiro $(find / -path /proc -prune -o -type d -name create-video-dinheiro -print 2>/dev/null); do [ -f "$d/kit/video.py" ] && echo "$d" && break; done
   ```
2. Se não achar, anexe o repositório com `add_repo` (owner `raulvlb`, repo `meus-videos`, access `read`; ou `push` para salvar o histórico) e faça um **clone esparso só da skill**. O repositório tem mais de 6 GB de vídeos, então nunca clone tudo:
   ```
   git clone --depth 1 --filter=blob:none --sparse https://github.com/raulvlb/meus-videos /home/claude/meus-videos
   git -C /home/claude/meus-videos sparse-checkout set .claude/skills/create-video-dinheiro
   ```
   Se nada disso for possível, peça à pessoa o `canal-dinheiro-kit.zip` e descompacte.
3. Rode `python3 D/kit/video.py setup`, que instala `skia-python`, `soundfile`, `scipy`, `numpy` e `pillow`.
4. Leia `D/historico.md` (temas já feitos, para não repetir), `D/kit/cenas.py` (cenas-modelo e parâmetros) e `D/exemplo/projeto.py` (o teste aprovado). O exemplo é a referência de estilo e de ritmo.
5. Crie a pasta do vídeo em `/home/claude/videos-dinheiro/AAAA-MM-DD-HHMM-<slug>/`. Todos os comandos do kit rodam **de dentro dela**: `python3 D/kit/video.py <comando> projeto.py ...`.

Os PNGs do personagem ficam em `D/assets/personagem/`. Use os nomes que estiverem lá (`ls`): `pose_*` (corpo inteiro) e `rosto_*` (busto). Se a pessoa mandar novas poses, recorte o fundo, salve nessa pasta com o mesmo padrão de nome e faça commit e push no repositório, se tiver acesso de escrita.

## 1. Pesquisar e apresentar 10 ideias

**Pesquisa (silenciosa, em paralelo):**
- vidIQ `vidiq_outliers` (`contentType` long, `language` pt, `publishedWithin` sixMonths), com palavras como "história da empresa", "marca que sumiu", "faliu", "fundador", "humilharam", "recusou vender". Veja o que está estourando e em que formato de título.
- Para cada candidata, `vidiq_youtube_search` com o nome da empresa + "história" (`order` viewCount), para medir a concorrência em português. Prefira temas com poucos vídeos bons ou com um ângulo ainda não usado.
- WebSearch para **confirmar que o fato da virada é verdadeiro** (datas, valores, nomes). Nada de lenda apresentada como fato; quando for "segundo ele contou", diga isso.
- Se o vidIQ responder que está sem créditos, não chame mais nenhuma ferramenta paga dele: avise a pessoa em uma linha, siga só com WebSearch e marque a concorrência como estimativa.

**Mistura das 10 ideias:** cerca de 5 gigantes globais conhecidas no Brasil (sempre com ângulo pouco explorado ou ligado ao Brasil), 3 marcas brasileiras de nostalgia e 2 do tipo "você não sabia que era brasileira" ou "você não sabe quem é o dono".

**Formato (exatamente assim, numerado):**
**1. "Título com gancho"**
- **Gancho:** a cena dos primeiros 10 s (humilhação, injustiça, erro, mistério).
- **Virada:** o fato surpreendente que chega por volta de 75–80% do vídeo.
- **Concorrência:** baixa / média / alta, em uma linha.

Peça para a pessoa escolher um número (ou combinar). **Pare aqui e espere.**

## 2. Pesquisa e roteiro

1. Pesquise a fundo a empresa escolhida: de 5 a 10 buscas e 2 a 4 páginas lidas com WebFetch. Anote as fontes, que vão para a descrição.
2. Escreva `roteiro.txt` em português do Brasil, falado e direto, **de 820 a 950 palavras** (a Sadaltager fala cerca de 2,45 palavras/s, o que dá de 5:35 a 6:30), dividido em **parágrafos de 20 a 40 palavras** separados por linha em branco (cada parágrafo vira um bloco de cerca de 10–15 s).
3. Estrutura de retenção:
   - **0–15 s, abertura sem introdução:** começa pelo momento mais dramático ou pelo resultado absurdo, sem "olá" e sem nome do canal. Fecha com uma promessa ("e o que ele fez depois mudou…").
   - **Contexto rápido (até 1:00):** quem é a pessoa, onde e quando.
   - **3 a 4 atos**, cada um terminando num mini-gancho ("mas o pior ainda estava por vir…").
   - **Virada em ~75–80%:** a revelação principal.
   - **Desfecho e lição** em 20–30 s, mais o CTA ligado à história ("se você também já foi subestimado, deixa o like…") e um convite para o próximo vídeo. Nada de pedir inscrição no começo.
   - Frases curtas, números concretos, perguntas retóricas, reticências (…) para suspense, nenhum parágrafo só de transição.
   - **Escreva números, anos e siglas por extenso** ("mil novecentos e setenta e um", "quatro bilhões", "três G"): a narradora lê certo e o alinhador conta as sílabas corretamente. Nos destaques, inclua essas palavras em `HL_YEL`.
4. Guarde as palavras-chave para destacar: nomes e números em amarelo (`HL_YEL`), palavras de impacto em vermelho (`HL_RED`). Números já saem em amarelo sozinhos.
5. Regras de conteúdo e monetização:
   - O roteiro é original e baseado em pesquisa, nunca uma cópia de outro vídeo.
   - O narrador conta a história; não dá conselho financeiro nem se apresenta como especialista.
   - Nunca desenhe ou mostre logotipos reais: use o nome escrito na fonte do canal e objetos genéricos.
   - Não invente diálogos como se fossem citações reais; dramatização é narrada como dramatização.

## 3. Narração (voz fixa do canal)

Ferramenta `flashloop_generate_voiceover` com **exatamente**:
- `model_id`: `gemini-3-8-flash-voiceover`
- `voice_id`: `Sadaltager`
- `style`: `Narrador brasileiro maduro de canal de histórias de negócios, em português do Brasil, timbre médio e nada grave demais, voz clara, enérgica e envolvente, ritmo rápido de vídeo do YouTube, tom de quem está contando um segredo empolgante, com ênfase forte nas palavras de impacto. Nunca sussurre.`
- `text`: o roteiro sem as linhas em branco extras.

O limite é de 5000 caracteres por chamada. Divida o roteiro em 2 ou 3 partes **em fronteiras de parágrafo**, com no máximo 4500 caracteres cada, e gere cada parte uma única vez (cada geração gasta créditos; nunca repita para "tentar de novo"). Use `flashloop_wait_for_job` e baixe com `curl -sL -o parte1.wav "<url>"`. Junte as partes com `python3 D/kit/video.py juntar narracao.wav parte1.wav parte2.wav [parte3.wav]` (coloca 0,25 s entre elas e imprime a duração). Com uma parte só, use o mesmo comando com um arquivo.

Confira a duração (`ffprobe`). **Se ficar abaixo de 300 s**, escreva mais um parágrafo antes do desfecho, gere só esse trecho e encaixe; não gere tudo de novo. Se passar de 8 min, tudo bem.

## 4. Alinhamento e plano de tomadas

1. `python3 D/kit/video.py alinhar narracao.wav roteiro.txt` gera `words.json` (palavra, início, fim) e imprime `palavra:tempo`. Use esses tempos para cortar.
2. Escreva `projeto.py` a partir de `exemplo/projeto.py`, importando também as cenas extras (`from cenas import *` e `from cenas_extra import *`):
   - `NARRACAO`, `WORDS`, `HL_YEL`, `HL_RED`;
   - `IMPACTOS = [t, ...]`: palavras de choque (tremor, flash vermelho e estrondo), em média uma a cada 20–30 s;
   - `SHOTS = [Shot(a, b, cena(...), z=(z0, z1), c=((x0, y0), (x1, y1)), fx=..., zv=..., fy=..., impacto=False)]`, com tempos absolutos em segundos, contíguos, cobrindo de 0 até o fim da narração mais 0,5 s;
   - `SHORTS = [(início, fim, 'TÍTULO DO TOPO'), ...]` (etapa 6).
3. **Ritmo (o que faz o canal funcionar):**
   - **Um corte a cada 2 a 3 s** (nunca mais de 4 s na mesma tomada). Para 6 min, são de 120 a 170 tomadas.
   - Dá para reaproveitar o mesmo cenário em tomadas seguidas, mudando câmera e personagem: crie a cena numa variável (`rua = vila(...)`) e use-a em 2 ou 3 `Shot` com `z`/`c` diferentes (plano aberto → close → outro lado). Cada `Shot` reinicia o tempo local, então os elementos "pop" entram de novo e o corte fica dinâmico.
   - **Variedade de fundo (regra do canal):** nenhuma cena-modelo passa de **10% do tempo** do vídeo e a mesma cena-modelo não aparece em mais de **2 tomadas seguidas**. `numero`, `escritorio`, `dossie` e `apresentador` são as que mais cansam: use-as como tempero, não como base.
   - **Pelo menos 1 cenário da própria história por ato** (a cozinha do restaurante, o tribunal do processo, a fábrica do produto, o banco onde tudo começou…). Se não existir no kit, escreva a cena nova no projeto; cenas próprias devem somar ~20–25% do vídeo.
   - **Números dentro da cena** sempre que der: o valor da compra vira `cheque(...)`, ação e mercado viram `painel(...)`, demitidos viram `saida(contador=...)`. Quando usar `numero(...)`, troque o `fundo` conforme o sentido (verde = ganho, vinho = perda, dourado = posição/ranking, roxo = conceito).
   - **Cor por época:** envolva as cenas com `tom(cena, 'sepia')` no passado distante (anos 60–90), `tom(cena, 'frio')` nas crises e quedas e `tom(cena, 'quente')` nos picos de sucesso. Isso muda o visual mesmo quando o cenário se repete.
   - Sempre tem algo se mexendo: a câmera anda (`z` sobe ou desce de 4 a 15%; `c` faz pan), o personagem troca de pose (`pers=[(0,'pose_pensando'), (1.2,'pose_chocado')]`), elementos entram com pop ou batida.
   - Corte nas palavras: o início de cada `Shot` coincide com o início de uma frase ou de uma palavra-chave em `words.json`.
   - A cada 40–60 s, uma tomada de `apresentador(...)` (rosto falando, com boca sincronizada à narração) com 1 a 3 cartões resumindo o ponto. É o "respiro" que segura a retenção.
   - Toda cifra importante vira `numero(...)`; toda data-chave, `linha_tempo(...)` ou `jornal(...)`; todo confronto, `versus(...)`; toda revelação, `dossie(..., carimbo='...')` ou `IMPACTOS`.
4. **Cenas-modelo** (`kit/cenas.py`; leia os parâmetros no arquivo):

| Cena | Para quê |
|---|---|
| `vila(placa, pers, pers_x, pessoas, interrog, ceu)` | rua de cidade antiga, começo de história, época |
| `oficina(objeto, quadro, pers, obj_kw)` | onde o produto nasceu; `objeto`: tenis, garrafa, caixa, biscoito |
| `dossie(titulo, fotos, carimbo, t_carimbo, recortes, bilhetes, rosto)` | investigação, pessoas envolvidas, revelação com carimbo; `rosto=('falando',)` = narrador falando |
| `mapa(nome, dividir_em, lados, marcadores, pers)` | lugares, expansão (alfinetes), divisão |
| `versus(a, b, t_a, t_b, cores)` | rivalidade, antes × depois, empresa × empresa |
| `numero(valor, prefixo, sufixo, legenda, tendencia, formato)` | dinheiro, anos, %, com contagem e gráfico subindo ou caindo |
| `linha_tempo(marcos, t_passo, destaque)` | datas |
| `escritorio(quadro, grafico, executivos, noite, ano)` | reunião, decisão de diretoria |
| `apresentador(cartoes, humor, lado)` | narrador falando de frente + cartões de texto |
| `jornal(manchete, data, nome_jornal)` | notícia, escândalo, anúncio |
| `produto(objeto, nome, fundo)` | o produto em destaque; `objeto` também aceita `carro` |
| `sede(nome, fabrica, noite, dinheiro)` | empresa grande hoje, cidade moderna, chuva de dinheiro |

   Cenas extras (`kit/cenas_extra.py`):

| Cena | Para quê |
|---|---|
| `lanchonete(nome, pers, triste, placa, interrog, chuva)` | loja/restaurante de rua com placa no telhado; `triste=True` = céu cinza, chuva e placa piscando |
| `cozinha(texto, pers, pedido)` | cozinha de fast food: chapa com fumaça, fritadeira, tela de pedidos, drive-thru |
| `sede_alerta(nome, texto, pers)` | sede com polícia/ambulância e luzes piscando (crise, demissões, escândalo) |
| `saida(texto, contador, t_cont, pers)` | funcionários saindo do prédio com caixas; `contador` = número de demitidos subindo |
| `banco70(texto, ano, placa, pers)` | escritório dos anos 70 no Rio: máquinas de escrever, telefone de disco, ventilador, Pão de Açúcar (use com `tom(..., 'sepia')`) |
| `tribunal(texto, t_martelo, placas, carimbo, pers)` | processo, briga judicial, credores; martelo bate em `t_martelo` |
| `painel(valor, legenda, tendencia, nome, linhas)` | telão da bolsa com cotações correndo e gráfico; valor gigante verde (sobe) ou vermelho (cai) |
| `cheque(valor, para, nota, t_assina, carimbo, t_carimbo)` | compra, oferta, investimento: cheque gigante sendo assinado |
| `esteira(tipo, texto, carimbo)` | fábrica com esteira de garrafas (`'ketchup'` ou `'cerveja'`), tanques e engrenagens |
| `quadra(texto, dinheiro, pers)` | quadra de tênis/esporte do fundador; `dinheiro=True` = chuva de moedas |
| `jatinho(carimbo, t_carimbo)` | luxo, jato da diretoria, corte de mordomias |
| `frigobar(t_off, rotulo)` | corte de custos pequenos (frigobar desligado da tomada) |
| `impressora(rotulos, t2)` | folha de papel virando + 2 etiquetas (regras, políticas, cortes) |
| `trono(carimbo, t_carimbo, texto)` | "o rei" perdendo a coroa, liderança perdida |
| `trio(carimbo, xis, texto)` | três produtos no balcão (hambúrguer, ketchup, cerveja); `xis=True` risca os três |
| `destaque(objeto, nome, coroa, t_coroa, fundo, txt, carimbo)` | produto girando em destaque: `burger`, `ketchup`, `cerveja`, `cafe`, `livro`, `tenis` |
| `tom(cena, estilo)` | filtro de época: `'sepia'`, `'frio'`, `'quente'` |

   Primitivas para cenas novas (`kit/engine.py`): `put_char`, `face_circle`, `face_big`, `text`, `pop_text`, `stamp`, `arrow`, `red_string`, `sparks`, `particles`, `rect`, `poly`, `smooth`, `lin`, `rad`, `obj_*`. Se a história pedir um cenário que não existe (fazenda, avião, loja, laboratório…), escreva uma cena nova no `projeto.py` no mesmo estilo: contorno preto de 4–7 px, gradientes suaves, camadas com `cam.layer(p)` para dar paralaxe, partículas, nada parado. Personagem: poses só com `put_char`/`char_track`. Nada de logotipo real.
5. **Confira a variedade:** `python3 D/kit/video.py folha projeto.py` gera `stills/folha.jpg` (um quadro de cada tomada) e imprime o tempo de tela de cada cena-modelo, com `ATENÇÃO` quando algo passa de 10% ou aparece 3 vezes seguidas. Abra a folha: se der para ver blocos do mesmo fundo, troque tomadas antes de renderizar (`variedade projeto.py` imprime só os números).
6. **Confira antes do render:** `python3 D/kit/video.py stills projeto.py <12 a 20 tempos espalhados>` e abra `stills/contato.jpg`. Faça o mesmo com `--vertical` nos trechos dos shorts. Corrija qualquer quadro vazio, parado, com texto cortado ou sobreposto, legenda cobrindo o rosto ou personagem cortado no vertical (ajuste `fx`; `zv=0.6` a `0.8` afasta a câmera só no vertical; `fy` move o centro vertical).

## 5. Render do vídeo

- O render faz cerca de 10 quadros/s com 2 núcleos (6 min ≈ 18 min). Rode em blocos de até 2 min de vídeo por chamada, cada uma em primeiro plano com timeout de 600000: `python3 D/kit/video.py render projeto.py --de 0 --ate 120`, depois `--de 120 --ate 240` e assim por diante. O comando pula quadros que já existem, então dá para retomar.
- `python3 D/kit/video.py audio projeto.py` junta narração, música e efeitos automáticos.
  - **Música padrão do canal: "Sonho de Bilhões"** (`D/assets/musica/musica-fundo.mp3`, 5:29, instrumental gerada com IA na Flashloop da pessoa, volume 0,22). Não troque sem a pessoa pedir; um projeto pode apontar outra com `MUSICA = 'arquivo.mp3'`.
  - **Efeitos:** a cada 4 cortes toca um "fiu" de ar curto e brilhante (`swish`), e 2 cortes depois um "pop" de bolha (`pop`); os outros cortes ficam em silêncio. Os impactos têm estrondo. Não use o `whoosh` antigo de ruído grave: a pessoa achou que soava como arrasto. Para efeitos extras, adicione ao projeto `SFX = [(t, 'boom'|'whoosh'|'pop'|'tick')]` (`whoosh` e `click` já tocam o som novo).
- `python3 D/kit/video.py montar projeto.py` gera `video.mp4`. Assista a 3 ou 4 trechos (extraia quadros com ffmpeg) antes de seguir.

## 6. Shorts (3)

- Escolha 3 trechos **autocontidos** de 30 a 58 s que comecem numa frase de gancho e terminem numa virada ou frase de efeito (por exemplo: a abertura, a virada principal, uma revelação do meio). Os limites seguem `words.json`: comece 0,05 s antes da primeira palavra e termine 0,4 s depois da última.
- Preencha `SHORTS = [(início, fim, 'TÍTULO DO TOPO EM 2 A 5 PALAVRAS'), ...]`. Confira com `stills --vertical` e ajuste `fx`/`zv`/`fy` das tomadas desses trechos.
- `python3 D/kit/video.py short projeto.py 1` (depois 2 e 3) renderiza em 9:16, com o título no topo, as legendas maiores e o selo "VÍDEO COMPLETO NO CANAL" no fim.

## 7. Thumbnails

- Horizontal: `python3 D/kit/video.py thumb projeto.py --t <tempo de um cenário forte> --pose pose_chocado --texto "LINHA 1|LINHA 2" --destaque PALAVRA --seta`. Use de 3 a 6 palavras no total, em no máximo 2 linhas, com uma palavra em amarelo. A expressão precisa combinar com a emoção do título (chocado, bravo, dinheiro, apontando).
- Vertical de cada short: `... thumb projeto.py --t <tempo dentro do short> --pose <pose> --texto "..." --vertical --saida thumb_short_N.jpg`.
- Abra cada imagem e confira se o texto está legível em tamanho pequeno.

## 8. publicacao.md

```
# Vídeo
## Título
<título principal, até 70 caracteres, com gancho>
Alternativas: <2 opções>
## Descrição
<2–3 linhas de gancho sem entregar a virada>
<capítulos: 00:00 ..., um a cada ~45–60 s, a partir dos tempos de words.json>
Fontes: <links usados na pesquisa>
Narração e animação produzidas com auxílio de IA; roteiro baseado em pesquisa.
<3–5 hashtags>
## Tags
<10–15 tags separadas por vírgula>

# Short 1
## Título
<até 60 caracteres + #shorts>
## Descrição
<1–2 linhas + "Vídeo completo no canal" + 3 hashtags>
(idem Short 2 e Short 3)
```

## 9. Entrega

Envie com SendUserFile: `video.mp4`, `thumb.jpg`, `short_1..3.mp4`, `thumb_short_1..3.jpg` e `publicacao.md`. No texto final: o título escolhido, a duração do vídeo, onde começa cada short e qualquer limitação (por exemplo, legenda com sincronia aproximada). Ofereça renderizar de novo só a tomada que a pessoa quiser mudar. Por fim, se o repositório estiver anexado com escrita (como nas tarefas agendadas), acrescente uma linha ao `D/historico.md` (data, empresa, título) e copie para `videos/AAAA-MM-DD-HHMM-<slug>/` do repositório: `roteiro.txt`, `projeto.py`, `publicacao.md`, as thumbnails e os shorts. **Não suba o `video.mp4`**: ele passa de 100 MB, o limite de arquivo do GitHub. Depois faça commit e `git -c push.negotiate=true push`.

## Problemas comuns

- **`FileNotFoundError` de asset:** confira o nome do PNG em `D/assets/personagem/`.
- **Legenda com palavra errada ou fora de tempo:** corrija o tempo direto em `words.json` e rode de novo só os quadros afetados (apague-os em `frames/` e rode `render` no intervalo).
- **Boca não mexe:** apague `narracao.mouth.npy` para recalcular.
- **Render lento ou interrompido:** rode de novo o mesmo comando; ele continua de onde parou.
