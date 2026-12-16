---
name: "create-video-bloco"
description: "Cria Shorts em 3D (three.js, toon com contorno) com avatares blocados estilo Roblox, de qualquer gênero (terror, comédia, mistério, aventura, drama etc.), roteirizados para ~80% de retenção com gancho absurdo em cold open e plot twist forte em ~80%, de cerca de 1 minuto. /create-video-bloco pergunta o gênero, sugere 10 ideias (título, gancho e plot twist), escreve o roteiro, gera a narração sozinha pela Flashloop (voz Fenrir) e produz vídeo, legendas, thumbnail, título e descrição. Use sempre que a pessoa pedir um Short ou vídeo estilo Roblox, roteiro com plot twist ou ideias de vídeo para o canal."
---

# Create Video Bloco

> **Modo rotina (100% automático).** Se o pedido disser "modo rotina", ou se a sessão for uma tarefa agendada sem ninguém para responder, **não faça nenhuma pergunta e não pare em nenhuma etapa**: siga a seção **MODO ROTINA** no fim deste arquivo, que substitui as paradas das etapas 1 a 4.

Fluxo em **quatro etapas**:
1. **Gênero:** a pessoa chama `/create-video-bloco` e a skill pergunta o gênero.
2. **Ideias:** a skill sugere 10 ideias (título, gancho, plot twist) e a pessoa escolhe, manda outra, pede mais ou pede para incrementar uma.
3. **Roteiro:** com a ideia definida, a skill mostra o roteiro e **segue sem parar**.
4. **Narração e produção:** a skill **gera a narração sozinha** pela Flashloop (voz Fenrir, mesmo processo da seção R4 do modo rotina) e produz o vídeo 3D, as thumbnails, o título e a descrição. A pessoa não precisa gravar nem enviar áudio.

Formato padrão: Shorts verticais 1080×1920, de cerca de 1 minuto (alvo de 55 a 75 s, máximo 90 s), em português brasileiro, **sempre com a música de fundo padrão do canal** (TEMPOREX – "Numbers" instrumental, ver Etapa 4, passo 6). A arte é **3D em three.js com acabamento de desenho**: blocos arredondados, sombreado toon em 3 faixas, contorno preto grosso e bloom só no que emite luz. Os personagens têm proporção de avatar de Roblox (cabeça cúbica, corpo em blocos). O motor 2D original fica como reserva, para quando a pessoa pedir ou o WebGL sem tela falhar. Cada cor de destaque significa uma coisa só. As legendas são grandes, com palavras-chave destacadas.

O conteúdo **não precisa ser terror nem ter monstros**. O que todo vídeo precisa ter é um **gancho forte** e um **plot twist muito bom em ~80%**, que mantêm a audiência até o fim e miram os 80% de retenção. Antes de escrever qualquer ideia ou roteiro, leia `references/exemplo-espirro.md`: é o nível de gancho, escalada e plot twist esperado.

---

## PADRÕES DO CANAL (valem sempre: no uso manual e no modo rotina)
Estas regras valem sobre qualquer regra mais antiga deste arquivo que diga o contrário.

**Dados reais do canal (análise de 14/12/2026) — valem sobre tudo abaixo, inclusive sobre a rotação de gêneros**
- **Retenção é tudo.** 95% das views vêm do feed de Shorts. Os Shorts de 10 a 28/nov tiveram média de 73% assistido e mediana de ~9,3 mil views; os de dezembro caíram para 57% e ~2,2 mil. A queda veio da troca de "terror leve com regra proibida" por "comédia absurda sem perigo" (gato com salário, gelatina que fugiu, interruptor que apaga o sol): curiosidade sem perigo não segura ninguém.
- **Molde principal (usar em pelo menos 3 de cada 4 Shorts): regra proibida + ameaça que avança.**
  1. **Lugar familiar + parente** (casa da vovó, sítio do vovô, vizinho, escola, prédio).
  2. **A regra**, dita logo no começo.
  3. **Ameaça que se aproxima ou escala, com número** (passos, noites, degraus, horário, contagem).
  4. **A quebra da regra** pelo narrador.
  5. **Twist em 75–80%** que inverte quem é vilão e quem é protetor (ex.: o espantalho não vinha pegar, vinha proteger).
  6. **Final em loop**: a última frase reconecta com a primeira.
  Modelo de referência: "NUNCA olhe pro milharal à noite" (23 mil views, 79% ainda assistindo na metade). Também funcionaram: farol, porta, porão, interfone, espantalho, mochila errada antes de pular do avião, lava que não queimava o gato.
- **Comédia: no máximo 1 a cada 4 Shorts, e sempre com perigo ou consequência real** para o narrador (funcionaram: "Arranquei um cabelo BRANCO do vovô… e nasceram 7 vovôs", "Peguei a BORRACHA ERRADA… e apaguei a professora"). **Proibido:** premissa fofa ou absurda sem ameaça, final fofo, e qualquer ideia em que ninguém corre risco.
- **Evite (flopou):** fuga ou perseguição sem mistério, premissas vagas, cenários abstratos (névoa, escuridão genérica, sombra), objetos/lugares sem perigo.
- **Primeiros 15 segundos (é onde o canal perde metade do público):**
  - **0–2 s:** frase e imagem de PERIGO, não só de curiosidade. Bom: "Toda manhã o espantalho do meu vô amanhece um passo mais perto." Fraco: "Meu gato chegou do trabalho com salário na boca." Primeira frase com no máximo 12 palavras, já com a coisa acontecendo na tela no frame 0.
  - **2–15 s:** **proibido explicar rotina, horário de costume ou contexto** ("ele sai todo dia às 7:58, pontual…"). Entram a regra e a primeira escalada com número.
  - **A cada ~10 s:** uma nova escalada (mais perto, mais tarde, mais um).
- **Meio do vídeo plano:** UM mistério central desde o primeiro clipe, que só se resolve no twist. Todo clipe traz uma pista ou complicação nova. Proibido clipe de perseguição ou ação que não acrescente informação ao mistério.
- **Final em loop, sem tela preta:** a última frase e a última imagem voltam para a cena do gancho. Nada de fade para preto nem cauda parada no fim (no máximo 0,5 s). A narração termina com o CTA de like ligado à história + convite curto para seguir o canal, também ligado à história (ex.: "Deixa o like antes que a babá cante o seu nome… e se inscreve no canal, porque às três ela acende de novo!").
- **Duração:** 60 a 90 s (os campeões tinham de 58 s a 1:50, com 61 s assistidos em média).
- **Nunca repetir.** Antes de escolher a ideia, liste os títulos de `videos/historico.md` e descarte qualquer ideia cujo objeto/lugar central, mecânica ou título se pareça com os últimos 60 Shorts. Já estão gastos (não usar de novo, a não ser como "PARTE 2" de um campeão): farol, milharal, espantalho, chaves da cidade, porão, interfone, orelhão, caixinha de música, poço, boneco, guarda-chuva, mala, ovo, pipa, balanço. Nunca reenviar um Short nem repetir título.
- **Continuações:** a cada 7 Shorts, um é "PARTE 2" de um campeão (interfones, milharal, lava/gato, mochila do avião, farol, "NÃO abra a porta"), com mecânica e twist novos e "PARTE 2" no título.
- **Títulos:** ameaça + objeto concreto + contexto (noite, vovó, vizinho, escola). "NUNCA / NÃO" em cerca de metade dos títulos; na outra metade alterne "Toda noite o X chega mais perto…", "Na casa da vovó ninguém pode…", "TROCARAM o/a X…", "Peguei o X errado ANTES de…". No máximo ~60 caracteres, uma palavra em CAIXA ALTA, reticências e emoji, terminando com #roblox #shorts. A fórmula "Peguei o X ERRADO" no máximo 1 vez a cada 7 Shorts.
- **Público:** 59% feminino, 25–44 anos como maior faixa e 19% de 13–17: muita criança assistindo na conta dos pais. O tom é **terror de família**: arrepio e tensão, sem sangue nem violência.
- Registre no `info.md` o molde usado (regra proibida / comédia com perigo / parte 2) e a duração final.

**Roteiro e retenção**
- **Meta: 80% de engajamento/retenção.** Toda decisão de roteiro, cena e thumbnail serve para a pessoa não sair do vídeo.
- **Duração: de 60 a 90 s** (nunca abaixo de 55 s nem acima de 100 s). Escreva **de 7 a 9 parágrafos** (um por clipe de cerca de 10 s), com **de 165 a 235 palavras no total** e **nunca mais de 250** (a voz Fenrir lê cerca de 2,8 palavras por segundo).
- **O plot cozinha até 80%.** A revelação/plot twist acontece **em ~80% do vídeo**. Até lá, a tensão sobe a cada clipe: cada um traz uma pista nova, uma complicação nova ou uma falsa calma, e termina com uma pergunta aberta. Nada de resolver nem explicar antes da hora. Os 20% finais colhem a revelação, com o susto ou a piada final e o CTA de like em loop com o gancho.
- **Ritmo acelerado:** frases curtas, sem enrolação, sem parágrafo só de transição.

**Visual**
- **Paleta levemente quente, sem exagero:** base de cores naturais e equilibradas, puxada um pouco para o quente (luz de fim de tarde suave, âmbar, pêssego, dourado claro), com **acentos** laranja, vermelho e amarelo em objetos, roupas e luzes de destaque. **A tela não pode ficar inteira laranja ou vermelha:** mantenha tons neutros (bege, cinza, madeira, verde) e um pouco de azul ou verde frio como contraste. Saturação moderada. No terror, a escuridão pode ter contraluz quente (âmbar de lanterna, vermelho discreto) misturada com sombras neutras ou frias.
- **Nenhuma cena estática.** Em todo momento algo se mexe na tela: os personagens **andam, correm, gesticulam, viram a cabeça, pulam, se encolhem**, os braços e as pernas se mexem (ciclo de caminhada real, não deslize), e o corpo respira/balança mesmo parado. A câmera também se move (dolly, pan, zoom lento, tremor nos sustos).
- **Expressões o tempo todo:** troque o rosto conforme a narração (surpresa, medo, raiva, riso, desconfiança, alívio), com piscadas e bocas falando. Cada clipe tem pelo menos duas expressões diferentes.
- **Mais detalhes nos cenários:** objetos de cena, móveis, plantas, partículas (poeira, faíscas, folhas, fumaça), luzes piscando, figurantes ao fundo. Nada de cenário vazio.
- **Cortes rápidos:** de 3 a 5 tomadas por clipe de 10 s (uma a cada 2 a 3 s), cada uma com uma ação clara. Cortes secos com flash e tremor nos momentos fortes.
- Na folha de contato dos stills, reprove e corrija qualquer quadro em que nada esteja em movimento, o personagem esteja sem expressão, a cena esteja vazia, ou a cor esteja fria demais **ou laranja/saturada demais**.

**Thumbnails (vertical e horizontal):**
- Cores vivas com acentos quentes (sem deixar a imagem inteira laranja), alto contraste, personagem em close com expressão extrema.
- **Título da thumbnail: um gancho forte de no máximo 4 palavras**, com o objeto ou lugar concreto (ex.: "NÃO ABRA ESSA PORTA").
- **A palavra mais forte fica em outra cor (amarelo ou vermelho) e com fonte bem maior** que as demais (cerca de 1,5×); as outras em branco. Todas com contorno preto grosso.
- Nunca revele o plot twist na thumbnail.

**Música:** a trilha padrão (`assets/musica-fundo.mp3`) já vem acelerada 1,5×; não acelere de novo.

**Narração:** sempre gerada automaticamente pela Flashloop (`gemini-3-8-flash-lite-voiceover`, voz `Fenrir`), também no uso manual. Na mixagem, só aplique `volume=1.6` na voz se a média medida for menor que −22 dB; a Fenrir costuma vir em torno de −18 dB, então normalmente use `volume=1.0`.

---

## ETAPA 1 — Gênero (`/create-video-bloco`)

Quando a pessoa chamar a skill, pergunte **qual gênero de vídeo ela quer produzir**. Se houver a ferramenta de opções tocáveis, use-a com 4 opções (por exemplo: Comédia absurda, Terror/suspense, Mistério, Aventura/ação), lembrando que ela pode digitar outro gênero ou tema. Sem a ferramenta, pergunte em uma linha com esses exemplos. Se a pessoa já tiver dito o gênero ou trazido uma ideia pronta na própria chamada, pule a pergunta (e, com ideia pronta, vá direto à etapa 3).

Não faça outras perguntas agora. Os padrões são: cerca de 1 minuto (alvo 55 a 75 s) em 7 a 9 clipes de cerca de 10 s, em português brasileiro, com o plot twist em ~80%.

---

## ETAPA 2 — 10 ideias

Com o gênero escolhido, entregue **10 ideias**, cada uma com:
- **Título** curto e curioso;
- **Gancho:** a primeira frase do vídeo, já como seria falada, contando o resultado mais absurdo ou impactante;
- **Plot twist:** o que vira o jogo em ~80% e por que surpreende.

Regras para as ideias:
- Varie a mecânica: regra absurda do mundo, objeto proibido, contagem regressiva, lógica que se vira contra o personagem, solução inesperada, e assim por diante. Não repita a mesma fórmula.
- O gancho e o plot twist precisam ser compreensíveis em uma frase cada.
- O plot twist nunca pode ser "era um sonho" nem algo que dê para adivinhar pelo gancho.
- No terror, os monstros são grotescos de desenho, **sem sangue nem gore** (ver Estilo dos monstros).
- Formato de lista numerada, com título em negrito e as linhas "Gancho:" e "Plot twist:". Sem enrolação.

Termine com uma linha convidando a pessoa a **escolher um número, mandar uma ideia nova, pedir mais ideias ou pedir para incrementar uma delas**. Depois pare e espere. Se ela pedir mais ideias, gere 10 novas sem repetir as anteriores. Se pedir para incrementar uma, reescreva só aquela com as mudanças e confirme se pode seguir para o roteiro. Se mandar uma ideia própria, aproveite-a e fortaleça o gancho e o plot twist, se necessário.

---

## ETAPA 3 — Roteiro

Quando a ideia estiver escolhida, entregue o roteiro sem fazer mais perguntas.

### Meta: 80% de retenção
- **Gancho em cold open (0–15%).** A **primeira frase** conta o resultado mais absurdo do vídeo, concreto e visual, em até cerca de 12 palavras ("Eu espirrei e a cidade inteira explodiu!"). Não explique nada nela. Logo depois, **volte** e apresente a regra do mundo ou a situação normal em uma ou duas frases. Pode ser uma regra proibida, uma ameaça com prazo ou uma situação impossível. Nunca comece com "Era uma vez" ou "Hoje vamos…". O gancho é **cumprido de verdade** mais à frente no vídeo.
- **A regra do mundo aparece cedo** e vale até o fim: o plot twist é bom quando nasce dela.
- **Escalada.** Cada clipe é mais absurdo, mais perigoso ou mais divertido que o anterior. Use a falsa calma ("ufa, nada explodiu") logo antes de piorar. Nenhum clipe é só de transição, e **cada clipe termina com uma pergunta aberta** que só o próximo responde.
- **Plot twist em ~80%** (por exemplo, início do clipe 8 num vídeo de 10 clipes). Ele precisa: nascer de algo plantado antes, ser entendido em uma frase, mudar como a pessoa enxerga o que viu e resolver ou virar o problema de um jeito inesperado. Se der para adivinhar pelo gancho, refaça.
- **Pós-twist curto.** O resto do clipe 5 e o clipe 6 colhem o efeito, com uma piada ou susto final. No terror, a revelação do monstro pode ser o plot twist ou fazer parte dele, com corte seco, flash e tremor.
- **Final em loop e CTA.** A última imagem ou frase reabre a premissa do gancho. A última frase é uma **ameaça ou piada de like ligada à história** ("Agora deixa o seu like antes que te dê vontade de espirrar também.").
- A duração alvo é de 55 a 75 s (mínimo 50 s, máximo 90 s), conforme os PADRÕES DO CANAL.
- Não prometa à pessoa que o vídeo vai bater 80%. O roteiro só aplica as alavancas que mais ajudam.

### Estilo dos monstros (quando o gênero tiver criaturas)
Grotesco de desenho, **sem sangue nem gore**, porque o público de Roblox inclui crianças e o vídeo precisa ficar dentro das regras do YouTube. O grotesco vem da deformação dos blocos: cabeça que racha e abre como mandíbula, pescoço de blocos empilhados e longo demais, dedos com juntas a mais, sorriso largo demais cheio de dentes, olhos vazios brancos ou neon, gengiva roxa, baba e luz interna. Cada monstro tem um **presságio** visível antes da revelação e uma **forma revelada** que só aparece no plot twist. Antes dele, mostre um detalhe parcial e novo por clipe (de costas, silhueta, sombra, uma parte do corpo, um som). Em gêneros sem monstro, o mesmo princípio vale para o elemento central: mostre pistas parciais e revele tudo só no twist.

### Regras de texto
- **Voz:** primeira pessoa por padrão (como no exemplo), ou segunda pessoa ("você…") quando a ideia pedir. Mantenha a mesma do início ao fim, em português brasileiro.
- Use de 22 a 30 palavras por clipe de 10 s, em frases curtas e faladas. Reticências (…) marcam suspense e viram pausas na voz.
- Sem diálogo direto e sem frases entre aspas.
- Números por extenso ("dez", "cinquenta"), para a voz ler certo.
- Onomatopeias escritas com letras esticadas ("Atchuuuuuum", "Booooom").
- **Sem tags entre colchetes.** A narração é feita pelo Gemini na Flashloop, que **lê o texto literalmente**: a emoção vem da pontuação (frases curtas, "!", "?", "…") e do campo `style` da geração. Use, com moderação, só as marcas `<short pause>`, `<breath>`, `<laugh>` e `<sigh>`.

### Entrega da etapa 3
Responda com:
1. **Título provisório** e um resumo em uma linha.
2. **Elenco visual**, uma linha por personagem, com as cores de pele, cabelo, roupa e acessório fixo. Isso vira a spec do `avatar()` 3D na etapa 4, então mantenha cada personagem com dois ou três traços inconfundíveis. Para cada monstro ou elemento central, descreva o **presságio** e a **forma revelada**.
3. **Escada de engajamento**: uma tabela com % do vídeo, o que acontece, a pergunta aberta no fim do clipe e o que fica escondido, terminando no plot twist em ~80%.
4. **Plano de cenas**: por clipe, de 2 a 3 tomadas curtas, dizendo o que aparece na tela (inclusive o plano curto do gancho em cold open).
5. **Narração** num único bloco de código, **um parágrafo por clipe** separados por linha em branco, sem tags entre colchetes.
6. Uma linha final: "Gerando a narração e o vídeo agora."

**Não pare para esperar áudio:** siga direto para a etapa 4. Se a pessoa mandar uma narração própria (.mp3/.wav) antes da geração, use a dela no lugar.

---

## ETAPA 4 — Narração automática e produção

### 0. Narração pela Flashloop (automática)
Gere a narração exatamente como na seção **R4 do MODO ROTINA**: `flashloop_generate_voiceover` com `model_id` `gemini-3-8-flash-lite-voiceover`, `voice_id` `Fenrir`, `text` com todos os parágrafos e um `style` em português adequado ao gênero; depois `flashloop_wait_for_job`, download com `curl` e conversão para `narracao.mp3`. **Gere uma vez só** (cada geração gasta créditos). Se o conector Flashloop não estiver disponível nesta conversa ou o download falhar, avise em uma linha e peça que a pessoa mande o áudio da narração. Se a narração passar de 90 s, encurte pausas (`silenceremove`) e acelere no máximo 1,1× com `atempo`, sem gerar de novo.

Se o roteiro não estiver nesta conversa, peça que a pessoa cole o bloco de narração. Use o gênero, o elenco visual e o plano de cenas definidos na etapa 3. Monte uma lista de tarefas: setup, alinhamento, personagens e cenas, stills, render, áudio, thumbnail, entrega.

### 1. Setup do kit
O kit vem **junto com esta skill**: a pasta `kit/` (motor 2D, alinhador, renderizador, efeitos sonoros e o projeto completo do vídeo do museu em `kit/examples/`), a pasta `assets/` (`personagens-3d.html`, o modelo 3D aprovado) e `examples/andar13/` (projeto 3D completo do vídeo "Nunca Aperte o Andar Treze"). Use os caminhos relativos à pasta desta skill.
1. Copie o kit e instale as dependências:
```bash
mkdir -p ~/bloco && cp -r "<pasta da skill>/kit" ~/bloco/kit
pip install --break-system-packages -q skia-python soundfile numpy playwright
ls /usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf || fc-list | grep -i bold | head
which google-chrome chromium || python3 -m playwright install chromium
```
2. Se a Poppins não existir, ajuste `FONT_B` em `engine.py` para outra TTF negrito (e use a mesma fonte no `@font-face` da cena 3D).
3. Crie uma pasta por vídeo (`~/bloco/<slug>/`) e copie para ela `align.py` e `sfxlib.py` (no 3D) ou também `engine.py`, `kit.py` e `render.py` (no 2D).
4. Leia `examples/museu_clips.py` e `examples/museu_sets.py` antes de escrever as cenas: é o projeto completo do vídeo do museu e o melhor modelo. Os exemplos importam `sets`/`engine` direto; num projeto novo, use `from kit import *`.

Se a pasta `kit/` não estiver junto da skill, avise a pessoa em uma linha e reconstrua um motor equivalente em skia-python a partir da API descrita abaixo, antes de seguir.

### 2. Alinhar a narração (não há ASR disponível)
Salve o roteiro em `roteiro.txt`, com um parágrafo por clipe (as tags podem ficar, o alinhador ignora) e a narração como `narracao.mp3`. Depois rode:
```bash
python3 align.py narracao.mp3 roteiro.txt
```
O script detecta as pausas e distribui as palavras por sílabas, gerando `words.json` e `clips.json`. Os limites dos clipes seguem a fala, e o último ganha 1,5 s de cauda. **A duração do vídeo segue a narração, não 60 s fixos.** Confira a lista impressa: se um grupo juntar duas contagens ("Vinte. Dez.") ou estiver claramente errado, corrija os tempos direto em `words.json`. Imprima `palavra:início` de tudo e use esses tempos para sincronizar os cortes com as palavras.

### 3D: personagens, cenas e render (padrão)
Com o motor 3D, esta seção substitui os passos 3 a 5 abaixo. O kit 2D continua servindo para `align.py` (passo 2) e `sfxlib.py` (passo 6). Use os passos 3 a 5 em 2D só como reserva.

**Base de personagens.** O modelo aprovado pela pessoa é `assets/personagens-3d.html` ("Teste 3D — Andar Treze"). O projeto completo de um vídeo pronto está em `examples/andar13/`: `scene.html` (cenários, elenco, tomadas e `renderAt(t)`), `r3d.py` (stills e render por clipe), `thumb.py`, `sfx.py`, `make_chunks.py` (legendas) e `roteiro.txt`. **Leia `examples/andar13/scene.html` antes de escrever um vídeo novo e parta dele.** Reaproveite, sem reinventar:
- materiais: `MeshToonMaterial` com `gradientMap` de 3 faixas (70, 150, 255, filtro Nearest) e contorno por casca invertida (`BackSide` preto, espessura absoluta de cerca de 0,028), aplicado por `part()`;
- `rbox` (RoundedBoxGeometry), `limb` e `avatar(o)`, com os campos `skin`, `top`, `pants`, `foot`, `topMap`, `star`, `dress`, `hair` (`short`, `bun`, `cap`, `flat`), `hairc`, `face`, `neck` (blocos do pescoço), `crookedNeck`, `split` (cabeça que abre), `longFingers` e `scale`;
- proporções: pernas com 1,0 de altura, tronco 1,0×1,0×0,52, braços 0,45, cabeça 0,82×0,76×0,76;
- rostos desenhados em `CanvasTexture` como decalque na frente da cabeça, com uma textura por expressão;
- `glowMat` (`toneMapped:false`, cor ×4) com `UnrealBloomPass`, usando threshold de 0,88 a 0,9 e strength de 0,55 a 0,9;
- a revelação do Rachado: metades da cabeça girando no eixo z, gengiva roxa, duas fileiras de dentes em cone, fios de baba entre as metades e `PointLight` roxa interna.
Novos monstros, objetos ou elementos absurdos (lava, rachaduras, explosões toon) seguem a mesma linguagem (Estilo dos monstros, quando o gênero pedir criaturas) e ganham um parâmetro de revelação ou intensidade de 0 a 1 animado pelo tempo.

**Projeto.** Em `~/bloco/<slug>/3d/`, rode `npm i three@0.160.0`. Copie `examples/andar13/scene.html`, `r3d.py` e `thumb.py` para o projeto, copie também a fonte negrito como `3d/Poppins-Bold.ttf`, e troque cenários, elenco e a lista `SHOTS` (tempos absolutos tirados de `words.json`). Ajuste os caminhos `D=` nos scripts Python. Gere as legendas com `make_chunks.py`, trocando `HL_RED`/`HL_YEL`. Lições do vídeo do elevador: em 9:16 o campo horizontal é estreito, então use FOV vertical de 50 a 62° em planos abertos (com 38° tudo vira close extremo); confira se nenhuma parede ou móvel fica entre a câmera e a ação; personagem sentado visto de frente mostra as coxas em primeiro plano; o render sai a cerca de 1,5 a 2,5 s por quadro com 2 núcleos. A página expõe `window.renderAt(t)`, que é **determinística**: toda animação vem do `t` absoluto, sem `Clock`, sem `Math.random` fora de seed e sem amortecimento entre quadros. As legendas são desenhadas na mesma página, num canvas 2D por cima, a partir de `words.json`: fonte negrito 900 com contorno preto, `HL_RED`/`HL_YEL` como no 2D e centro em y≈1390 de 1920.

**Render.** Use Playwright em Python com `/usr/bin/google-chrome` (ou o Chromium do Playwright) e os args `--use-gl=angle --use-angle=swiftshader --enable-unsafe-swiftshader --ignore-gpu-blocklist`, com viewport 1080×1920. A rede do shell não alcança o jsdelivr, então sirva o three local com `page.route` (URL `cdn.jsdelivr.net/npm/three@0.160.0/...` → `node_modules/three/...`, `content_type='application/javascript'`). Para cada quadro a 30 fps, rode `page.evaluate('renderAt(t)')` e depois `page.screenshot(type='jpeg', quality=92)`, enviando por pipe para `ffmpeg -f image2pipe -framerate 30 -i - -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p clipN.mp4`. Meça a velocidade em 10 quadros antes. Se passar de cerca de 1 s por quadro, use `pixelRatio` 1, sombra de 1024 e um processo por clipe em paralelo. A concatenação, o áudio e a mixagem seguem os passos 5 e 6.

**Direção 3D.** Use câmera vertical com FOV de 32 a 40° e a ação principal entre 25% e 70% da altura da tela. Antes do plot twist (~80%), esconda o que vai ser revelado pelo enquadramento e pela luz: de costas, cortado pelo quadro, silhueta com contraluz, algo fora de campo. Em gêneros sem monstro, o mesmo vale para o objeto, o lugar ou o fato que vira o jogo. No gancho em cold open, mostre o resultado absurdo em um plano curto e rápido (a cidade explodindo, por exemplo), sem explicar, e volte para a cena normal em seguida. Em comédia e aventura, use luz mais aberta; o escuro e o contraluz forte ficam para terror e suspense. Em todos, siga a paleta dos PADRÕES DO CANAL. A lanterna é uma `SpotLight` com decay 2 e intensidade proporcional à distância ao alvo ao quadrado (cerca de 1,4·d²), para não estourar nos closes. Ambiente escuro usa `FogExp2`, hemisférica fraca e contraluzes coloridas. Faça stills e folha de contato (passo 4) chamando `renderAt` nos momentos-chave e **olhe** antes do render completo.

**Thumbnail 3D.** Renderize na mesma página com viewports 1080×1920 e 1280×720, no momento de *quase* revelação ou de maior tensão antes do plot twist (em terror: olhos neon no escuro, rachadura, dedos longos; em outros gêneros: o personagem diante da consequência absurda, como o nariz coçando antes do espirro), nunca com o plot twist ou a forma revelada. O texto vai no canvas 2D por cima, com 2 a 4 palavras em branco e amarelo e contorno preto.

### 3. Escrever `story.py` (motor 2D, reserva)
`story.py` deve começar com `from kit import *` e definir:
- `SPECS.update({...})` com o elenco;
- os cenários, como funções que desenham em coordenadas de mundo de cerca de 1080×1920;
- `CLIPS = [clip1, …]`, com uma função `f(c, t)` por parágrafo, onde `t` é o tempo local do clipe;
- `HL_RED` e `HL_YEL`, conjuntos de palavras minúsculas destacadas nas legendas (números e ameaças em vermelho; personagens, objetos e "like" em amarelo);
- opcionalmente `END_BLACK`, o segundo absoluto em que começa o fade final para preto.

**API do motor (`engine.py` + `kit.py`)**
- `SPECS[nome]`, com os campos `skin`, `torso`, `arm`, `hand` e `sleeve` (manga curta), `leg`, `short` + `shortlen`, `foot`, `hair` (`prot`, `jake`, `bro`, `mom`, `sis`, `dad`, `pony`, `loose`, `cap`), `hairc`, `motif` (`star`, `controller`, `robe`, `dots`, `plaid`, `hoodie`, `dress`, `uniform`, `none`), `h` (altura: adulto 1.15–1.2, criança 0.72), `wd` (largura), `head` (escala da cabeça: criança 1.18), e os traços opcionais `mustache`/`mustc`, `headset`, `backpack`, `bear`, `clone`. Personagens prontos: `prot`, `clone`, `jake`, `mom`, `sis`, `dad`, `bro`, `sis2`, `guard` e os figurantes `v1` a `v4`.
- `Pose(...)` com os campos `view` (`front`, `side` ou `back`), `dir` (±1 na vista lateral), `la`/`ra` (ângulo dos braços em graus), `ll`/`rl` (pernas), `tilt`, `bob`, `eyes` (`normal`, `wide`, `narrow`, `closed`, `glow`), `brows` (`up`, `worried`, `angry`), `mouth` (`line`, `smile`, `creepy`, `frown`, `o`, `talk` + `talk`, `scream`), `blink`, `t` (tempo para animações), `sit`, `crouch`, `prop='controller'`, `light`/`beam`/`beamlen` (lanterna na mão direita), `tears`, `bow`, `alien` (braço com tentáculos) e `holdbear`.
- `walk_pose(t, vel, amp, **kw)` gera caminhada lateral. `fwalk(t, vel, arms, **kw)` gera caminhada de frente; para vista de costas, crie o pose e faça `po.view='back'`. **Não passe `la`/`ra` como kwargs para esses helpers**, porque dá erro de argumento duplicado: altere depois de criar.
- `draw_char(c, nome, x_pés, y_pés, escala, pose, alpha)`.
- Iluminação: `lit(c, fn, tint, amt, lights)` desenha `fn` numa camada, escurece com `tint` e aplica luzes coloridas (`light(x, y, r, cor, a)` ou `(radial(...), a)`). Coisas que emitem luz (olhos neon, glows, janelas, feixes) vão em `emit(c, fn)` e saem **sem** o escurecimento.
- Primitivas: `box`, `poly`, `line`, `glow`, `radial`, `lingrad`, `star`, `pod` (casulo alienígena), `splash`, `tentacles`, `red_bow`, `draw_bear` e `caption`. Em `kit.py` ficam `cam(c, zoom, cx, cy, shake, t)`, `vignette`, `flash(c, t, t0, dur, cor, a)`, `light`, `emerg(t)` (pisca de emergência), `text` e `stroke_text`.
- Use `ease`, `eout`, `seg(t, a, b)`, `lerp` e `clamp` para animar.
- Os exemplos têm cenários prontos para adaptar: corredor em perspectiva com vitrines e escuridão avançando, museu (galeria, hall com porta, placa e piso xadrez, T-Rex, vitrines), fachada noturna com postes, mão de sombra e sombras no chão.

**Regras de direção**
- Faça de 2 a 3 tomadas por clipe, cada uma com uma ação só. Corte seco nas revelações, com `flash` e `shake` curtos.
- Enquadramento vertical: a ação principal fica entre y≈450 e y≈1300 na tela, e a legenda fica em y≈1390. O centro da cabeça fica em `y_pés − 290·escala·h`; use isso como `cy` em closes.
- Tudo o que vai em `emit` é desenhado **por cima** de todo o resto da mesma chamada `lit`. Objetos brilhantes atrás dos personagens (casulos, escuridão, janelas) vão numa chamada `lit` e os personagens em outra, depois. Fundos como "céu visto pela porta" são desenhados direto, sem `emit`, para que as portas fiquem na frente.
- Preto sobre preto não aparece: escuridão, mãos e sombras precisam de contraluz (glow vermelho ou verde atrás, ou luz da lanterna).
- O personagem mantém roupa e traços em todas as cenas. Mudanças da história, como perder o laço, valem dali em diante (use uma spec variante, por exemplo `'sis2l'`).

### 4. Conferir antes do render
`python3 render.py still 2.5 7 ...` gera um still por momento: escolha de 10 a 14 momentos de maior ação, pelo menos um por tomada. Monte uma folha de contato (PIL, 270×480 por quadro) e **olhe**. Corrija enquadramento, sobreposição e personagens cortados antes de renderizar.

### 5. Render
Rode `python3 render.py clip N` para cada clipe, em dois processos paralelos (por exemplo, pares e ímpares). Cada clipe sai como `clipN.mp4`, H.264 a 30 fps. Depois:
```bash
printf "file 'clip%d.mp4'\n" 0 1 2 3 4 5 > list.txt
ffmpeg -v error -y -f concat -safe 0 -i list.txt -c copy video.mp4
```

### 6. Áudio
Escreva `sfx.py` com `from sfxlib import *`, `init(duração_total)`, `drone(times, levels)` (mais alto nas cenas tensas), `alarm(a, b)` se houver emergência, e efeitos sincronizados com os cortes: `boom` nas revelações e batidas, `tick` em números de contagem, `whoosh`, `squelch`, `creak`, `click`, `heart` e `blip`. Termine com `save()`. Veja `examples/museu_sfx.py`.

**Música de fundo (obrigatória em todo vídeo).** A trilha padrão é a instrumental **TEMPOREX – "Numbers" (Perfect intro loop)**, **já acelerada 1,5× sem mudar o tom** (pedido do canal), com cerca de 2 min 03 s, contínua e sem silêncio no início. A versão original, na velocidade normal, fica em `assets/musica-fundo-original.mp3` e só é usada se a pessoa pedir. Não acelere de novo na mixagem. Procure o arquivo nesta ordem:
1. `assets/musica-fundo.mp3` dentro da pasta desta skill;
2. um anexo da conversa cujo nome contenha `TEMPOREX` ou `Numbers`;
3. se não achar, peça à pessoa, em uma linha, que anexe o mp3 da música (uma vez só) e siga com o resto da produção enquanto espera.
Copie para a pasta do vídeo como `musica.mp3`. Não use outra música nem separe a música de outro vídeo, a não ser que a pessoa peça. A trilha tem cerca de 2 min 03 s, então use os primeiros DUR segundos direto, sem loop. Se o vídeo passar de 2 min, faça loop com `-stream_loop -1`.

Mixagem: meça com `ffmpeg -i narracao.mp3 -af volumedetect -f null -`. Se a média estiver abaixo de −22 dB, use `volume=1.6` na voz. A música entra com `volume=0.4`, cerca de 8 a 10 dB abaixo da voz. **Não deixe mais baixo que isso:** a pessoa já reprovou a música baixa demais. Ela tem um ducking leve quando a narração fala e um fade de 2 s no fim. Rode, com DUR = último valor de `clips.json`:
```bash
ffmpeg -y -i narracao.mp3 -i sfx.wav -i musica.mp3 -filter_complex "[0:a]aresample=48000,volume=1.6,pan=stereo|c0=c0|c1=c0,apad=whole_dur=DUR,asplit=2[n][sc];[1:a]volume=0.5[s];[2:a]aresample=48000,atrim=0:DUR,volume=0.4,afade=t=out:st=DUR-2:d=2[m0];[m0][sc]sidechaincompress=threshold=0.08:ratio=2:attack=20:release=300[m];[n][s][m]amix=inputs=3:normalize=0:duration=longest,atrim=0:DUR,alimiter=limit=0.95[a]" -map "[a]" -c:a aac -b:a 192k mix.m4a
ffmpeg -y -i video.mp4 -i mix.m4a -map 0:v -map 1:a -c copy -shortest -movflags +faststart <slug>.mp4
```
(Troque `DUR-2` pelo número calculado, porque o ffmpeg não faz a conta.) Se a pessoa pedir a música mais alta ou mais baixa, ajuste só o `volume` da música, de 0,1 em 0,1.
Extraia de 10 a 13 quadros do arquivo final e confira.

### 7. Thumbnail, título e descrição
- Faça duas thumbnails, **vertical 1080×1920** (capa do Short) e **horizontal 1280×720**, com os personagens do vídeo em close e expressão extrema (`eyes='wide'`, `mouth='scream'`, `tears`). Mostre o elemento de curiosidade perto deles (a ameaça, a flor, o botão, o objeto proibido), de 2 a 4 palavras grandes com `stroke_text` (branco + amarelo) e um elemento de tensão ou humor (cronômetro vermelho, placa). Se o gênero for terror, use contraluz forte. Não revele o plot twist. Modelo: `examples/museu_thumb.py`. Olhe o resultado antes de entregar.
- Título: 3 opções e uma recomendada, com até cerca de 60 caracteres e o lugar ou objeto concreto no título. Uma palavra em CAIXA ALTA, reticências e emoji no fim, e um gancho que só se resolve no fim do vídeo. Termine com #roblox #shorts.
- **Descrição: só duas partes**, nada além disso (sem resumo do gancho, sem pergunta, sem links):
  1. A frase de like + inscrição ligada à história, igual ou quase igual ao CTA final da narração, com 🔔 no fim.
  2. Uma linha em branco e de 6 a 8 hashtags: #roblox #historiaroblox #shorts #robloxbrasil, mais as do gênero (#terror, #suspense, #misterio, #comedia, #plottwist…) e uma com o objeto central sem acento (ex.: #babaeletronica).
  Exemplo exato do formato:
  ```
  Deixa o like antes que a babá cante o seu nome… e se inscreve no canal, porque às três ela acende de novo! 🔔

  #roblox #historiaroblox #shorts #robloxbrasil #terror #suspense #plottwist #babaeletronica
  ```
- **Tags: sempre e só as tags padrão do canal**, nesta ordem: `roblox`, `shorts`, `minecraft`, `mistério`, `histórias`. Nunca gere outras tags nem acrescente nada a essa lista. (Os padrões de envio do YouTube não valem para envios pela API, por isso a lista vai fixa no envio.)
- **Categoria:** Jogos (`categoryId: 20`), jogo **Roblox 2006**. A API não define o jogo; a rotina escolhe no YouTube Studio pelo navegador (R7, passo 9).

### 8. Entrega
Envie o vídeo (já com a música de fundo) e as duas thumbnails com SendUserFile. No texto, dê o título recomendado, as alternativas, a descrição num bloco de código e as limitações que importam (por exemplo, sincronia aproximada das legendas). Se o vídeo saiu sem música porque o arquivo não estava disponível, avise. Ofereça renderizar de novo só a cena que a pessoa quiser mudar.
---

## MODO ROTINA (tarefa agendada, sem ninguém respondendo)

Objetivo: cada execução produz **um Short completo**, do tema ao arquivo final, e o entrega no repositório. Nunca pergunte nada e nunca pare esperando resposta. Quando houver dúvida, decida pelo que mais favorece retenção e registre a decisão no `info.md` do vídeo.

Os **PADRÕES DO CANAL** no início deste arquivo são a fonte única das regras de conteúdo (duração, tema, mistério, final em loop, visual, thumbnail, narração). Se uma etapa de produção falhar sem conserto, registre o erro em `videos/ERROS.md`, faça commit/push desse arquivo e encerre.

**Modelo:** a rotina inteira roda no Opus, na própria sessão (ideia, roteiro, título, thumbnail, descrição, narração, 3D, render, áudio, entrega e envio). Não use subagentes.

### R1. Histórico e tipo de Short (substitui a etapa 1)
1. Leia `videos/historico.md` na raiz do repositório (crie com um cabeçalho se não existir). Cada linha registra: data, slug, gênero, título, gancho e plot twist.
2. Escolha o tipo olhando os últimos 7 Shorts do histórico, nesta prioridade:
   - se nenhum dos últimos 7 foi "PARTE 2", faça uma **PARTE 2** de um campeão (PADRÕES DO CANAL);
   - senão, se nenhum dos últimos 3 foi comédia, pode fazer **comédia com perigo real**;
   - em todos os outros casos, **regra proibida + ameaça que avança** (terror de família, suspense ou mistério).

### R2. Ideia (substitui a etapa 2)
Gere internamente as 10 ideias da etapa 2 para o tipo escolhido, **descarte as que repetem objeto/lugar central, mecânica, gancho, twist ou título de qualquer um dos últimos 60 Shorts do histórico** e as que não seguem os PADRÕES DO CANAL, e escolha a de ameaça mais clara nos primeiros 2 s, escalada com número mais forte e twist menos previsível. Não mostre a lista; anote só a escolhida.

### R3. Roteiro (etapa 3, com estas mudanças, que valem sobre as regras gerais)
- Siga os **PADRÕES DO CANAL** (60 a 90 s, 7 a 9 parágrafos, 165 a 235 palavras, perigo no primeiro segundo, nada de rotina/contexto até 15 s, escalada com número a cada ~10 s, twist em 75–80%, final em loop com like + inscrição).
- A voz é do **Gemini (Flashloop), que lê o texto literalmente**: **não use tags entre colchetes**. A emoção vem da pontuação (frases curtas, "!", "?", "…") e do campo `style` (R4). Você pode usar, com moderação, só estas marcas: `<short pause>`, `<breath>`, `<laugh>`, `<sigh>`.
- Salve `roteiro.txt` (um parágrafo por clipe, sem marcas) e o plano completo (elenco visual, escada de engajamento, plano de cenas) em `plano.md`.

### R4. Narração automática pela Flashloop (substitui "a pessoa manda o áudio")
1. Chame `flashloop_generate_voiceover` com:
   - `model_id`: `gemini-3-8-flash-lite-voiceover`
   - `voice_id`: `Fenrir`
   - `text`: todos os parágrafos juntos, separados por linha em branco (com as marcas `<short pause>` etc., se usadas)
   - `style`: uma frase em português descrevendo a entrega para o gênero. Base: "Narrador brasileiro de histórias para Shorts, em português do Brasil, ritmo rápido e envolvente, voz sempre alta e clara." Acrescente o tom do gênero (terror: suspense crescente e susto real no clímax; comédia: exagerado e debochado; mistério: intrigante e tenso; aventura: urgente e empolgado; drama: emocionado). Nunca peça sussurro.
2. Chame `flashloop_wait_for_job` com o `job_id` até `status: completed` (repita a chamada se vier `timeout`). **Não gere de novo para "tentar outra vez"**: cada geração gasta créditos.
3. Baixe o áudio com `curl -sSL -o narracao.wav "<output.url>"` e converta: `ffmpeg -y -i narracao.wav -ar 44100 -b:a 192k narracao.mp3`. Se o download falhar, tente `flashloop_get_download_url` com essa URL e baixe o `download_url`. Se ainda falhar, registre o erro em `videos/ERROS.md` e encerre.
4. Siga a etapa 4 normalmente a partir do passo 2 (alinhamento com `align.py`, que não precisa de ASR).

### R5. Produção (etapa 4)
- Siga os **PADRÕES DO CANAL** (visual, movimento, expressões, cores e thumbnails).

**Produção:**
- Faça tudo da etapa 4 (3D, stills, render, sfx, **música de fundo `assets/musica-fundo.mp3`**, mixagem, thumbnails, título, descrição).
- A conferência visual (stills, folha de contato, quadros finais) continua obrigatória: olhe e corrija antes de seguir.
- Para caber no tempo, use `pixelRatio` 1, sombra 1024 e dois processos de render em paralelo desde o início (um vídeo de 2 min pode levar de 60 a 90 min de render).
- **Volume da voz:** só aplique `volume=1.6` na narração se a média medida for menor que −22 dB; caso contrário use `volume=1.0` no comando de mixagem (a voz Fenrir costuma vir em torno de −18 dB).
- Se a narração passar de 90 s, encurte pausas longas (`silenceremove`) e acelere no máximo 1,1× com `atempo`, **sem gerar de novo**. Se ficar abaixo de 50 s, siga assim mesmo e anote no `info.md`.
- **Sem fade para preto no fim:** corte a cauda do último clipe para no máximo 0,5 s e termine na imagem do gancho, para o replay emendar.
- **Produza exatamente um vídeo por execução** e encerre depois do envio agendado ao YouTube (R7).

### R6. Entrega no repositório (substitui o SendUserFile)
1. Crie `videos/AAAA-MM-DD-HHMM-<slug>/` com: `<slug>.mp4` (final, com música), `thumb-vertical.jpg`, `thumb-horizontal.jpg`, `roteiro.txt`, `plano.md` e `info.md`. O `info.md` traz o título recomendado, as 2 alternativas, a descrição pronta para colar, o gênero, o gancho, o plot twist, o `job_id` da narração e os créditos usados.
2. Não versione arquivos de trabalho (quadros, clipes parciais, `node_modules`). O `.mp4` final precisa ficar abaixo de 95 MB; se passar, recodifique com `-crf 23`.
3. Acrescente uma linha ao `videos/historico.md`.
4. `git add` só dessa pasta e do histórico, commit "Short: <título>" e `git push` para o branch `main` (se o push for recusado por divergência, `git pull --rebase` e push de novo).
5. No `info.md`, a linha **Tags:** é sempre `roblox, shorts, minecraft, mistério, histórias` (as tags padrão do canal; nunca outras). A descrição do `info.md` segue o formato de duas partes da ETAPA 4, passo 7.

### R7. Envio ao YouTube com publicação agendada (vidIQ), depois do push
Instrução permanente do dono do canal: todo Short vai para o canal **já agendado** num dos horários fixos abaixo, sem esperar aprovação. Nunca publique na hora (sempre com `publishAt`) e nunca use `unlisted`.

**Horários fixos (America/Sao_Paulo): 14:00, 17:00 e 19:00** — 3 Shorts por dia. O plano gratuito do vidIQ permite exatamente 3 envios ao YouTube por dia (zera às 5h de Brasília).
- Horário pela execução: a da manhã (~10h40) → 14:00; a do começo da tarde (~13h40) → 17:00; a da tarde (~15h40) → 19:00, sempre de hoje.
- Se esse horário já passou, falta menos de 20 minutos ou já há outro Short agendado nele (confira com `vidiq_social_post_list`, statuses `["scheduled","draft"]`), use o próximo horário livre da lista, hoje ou nos dias seguintes. Nunca dois Shorts no mesmo horário, nunca fora da lista.

O vidIQ **não consegue** ler o arquivo local deste ambiente, então o vídeo vai pelo **link raw do GitHub**, que só funciona com o repositório **público**.

1. **Repositório público?** `gh api repos/raulvlb/meus-videos --jq .private` deve dar `false`. Se der `true`, registre em `videos/ERROS.md` que o envio ficou pendente (com o link raw), faça commit/push e encerre.
2. **URLs** (só depois do push): `RAW=https://raw.githubusercontent.com/raulvlb/meus-videos/main/videos/<pasta>`; vídeo = `$RAW/<slug>.mp4`, capa = `$RAW/thumb-vertical.jpg`. Confira com `curl -sI` que respondem 200 (espere alguns segundos e confira de novo se precisar).
3. **Conta:** `vidiq_social_account_list` com platform `YOUTUBE`: @historiasembloco (platformAccountId `UC7V4I5XiXa2vejf2Rr6sqCA`) com `canPublish: true`. Se não, registre em `ERROS.md` e encerre.
4. **Importar:** `vidiq_video_upload` com `url` = link raw do MP4 e `title` = título. Deve voltar `status: ready` e um `uploadId` (se vier `processing`, chame de novo com o `uploadId`). Se falhar duas vezes, registre em `ERROS.md` e encerre.
5. **Capa:** `vidiq_upload_image` com o link raw de `thumb-vertical.jpg` → `imageId`.
6. **Rascunho:** `vidiq_social_post_draft_create` com `media` = `[{type: video, id: <uploadId>}]`, `text` = descrição do `info.md` (formato de duas partes: frase de like + inscrição e hashtags) e um único destino YOUTUBE com:
   - `title` = título do YouTube (até 100 caracteres, com #roblox #shorts);
   - `categoryId: 20` (Jogos);
   - `thumbnailImageId` = `imageId` do passo 5;
   - `privacyStatus: "public"` e `publishAt` no horário escolhido (ISO 8601 com `-03:00`);
   - `tags: ["roblox", "shorts", "minecraft", "mistério", "histórias"]` (as tags padrão do canal, exatamente essas, nunca outras).
   **TikTok (mesmo rascunho, segundo destino):** platform `TIKTOK`, platformAccountId `_000KoobLBJ_9tgZGUyD0PrhNqYyET1JUuQk` (Histórias em Bloco), o mesmo `publishAt` do YouTube, e as escolhas fixas do dono da conta: `privacyLevel: "PUBLIC_TO_EVERYONE"`, `allowComment: true`, `musicUsageConfirmed: true`, sem `isAiGenerated` (o dono escolheu não marcar). `text` próprio do TikTok = título do YouTube sem "#shorts" + linha em branco + a descrição do passo sem "#shorts" (acrescente #fyp no fim). Se só o destino do TikTok for recusado e não der para corrigir, remova-o do rascunho, publique só no YouTube e anote no `info.md` "TikTok: não publicado (<motivo>)". Depois de publicar, anote o link do TikTok no `info.md`.
   Se o destino voltar recusado, corrija com `vidiq_social_post_draft_update` no mesmo `postId` (nunca crie outro rascunho). Não aplique as edições pagas que o vidIQ oferece.
7. **Enviar:** `vidiq_social_post_publish` com `postId` e `revision`. Depois `vidiq_social_post_status` a cada ~30–60 s até `finished: true`; guarde o `postUrl`. Se falhar (inclusive por limite diário ou falta de créditos), registre em `ERROS.md`.
8. **Vídeo relacionado (instrução permanente do dono do canal):** todo Short tem como "Vídeo relacionado" o vídeo LONGO mais recente do canal. A API não define esse campo, então ele é posto pelo navegador embutido do app Claude (ferramentas `Claude_Browser`, que só existem quando a tarefa roda com o computador do dono; carregue antes a skill do navegador embutido, se listada):
   a) `vidiq_user_videos` com channelId `UC7V4I5XiXa2vejf2Rr6sqCA`, videoType `["long"]`, privacyStatus `["public"]`, order `newest`, limit 1 → título do vídeo longo mais recente.
   b) Abra `https://studio.youtube.com/video/<videoId do Short>/edit?authuser=raulvlb1942000@gmail.com` (o `authuser` com o e-mail do dono é obrigatório: sem ele o navegador pode abrir o Studio em outra conta do Google, sem acesso ao canal), ache "Vídeo relacionado" (find "Vídeo relacionado" e role até ele), clique no lápis, digite parte do título do vídeo longo na busca da janela "Escolha um vídeo específico", clique no card dele e clique em "Salvar". Confirme "Alterações salvas" e o título certo no campo. Não mexa em nenhum outro campo.
   c) Na mesma passada, confira os Shorts dos últimos 3 dias (`vidiq_user_videos` videoType `["short"]`, privacyStatus `["public","private"]`) e faça o mesmo nos que estiverem com "Nenhum" ou com outro vídeo no campo.
   d) Se as ferramentas `Claude_Browser` não existirem nesta sessão, o Studio pedir login, mostrar "você não tem permissão" ou o navegador não responder: não tente entrar em conta nenhuma; anote no `info.md` "Vídeo relacionado: pendente (<motivo>)" e siga. A execução seguinte pega os que ficaram para trás pelo item c.
9. **Jogo Roblox 2006 (na mesma visita ao Studio do passo 8, antes de clicar em "Salvar"):** clique em "Mostrar mais", role até "Categoria" e confira que está "Jogos" (se não estiver, abra a lista e escolha "Jogos"). No campo "Título do jogo (opcional)" que aparece logo abaixo, digite "Roblox", espere a lista e clique na opção **"Roblox 2006"** (não em outra, como "Roblox Bloxburg"). Ela costuma ser a primeira da lista; o `find` por "Roblox 2006" não acha porque o ano fica num elemento separado, então use screenshot e clique nela. Depois de salvar, o campo mostra só "Roblox" (sem o ano) e o botão Salvar fica cinza: isso é o certo. Depois salve tudo junto com o vídeo relacionado e confirme "Alterações salvas". Faça isso só no Short desta execução e nos dos últimos 3 dias que já estiverem na categoria Jogos; nunca mude a categoria de Shorts antigos. Se não der (mesmos motivos do 8d), anote no `info.md` "Jogo: pendente (<motivo>)".
9b. **Capa pelo Studio (na mesma visita, antes de "Salvar"):** a capa enviada pelo vidIQ (`thumbnailImageId`) é ignorada pelo YouTube sem erro, então ela é posta no Studio. Rode com a ferramenta de JavaScript do navegador, na página de edição do Short:
   ```js
   const r = await fetch('https://raw.githubusercontent.com/raulvlb/meus-videos/main/videos/<pasta>/thumb-vertical.jpg');
   const b = await r.blob(); const f = new File([b], 'thumb-vertical.jpg', {type:'image/jpeg'});
   const dt = new DataTransfer(); dt.items.add(f);
   const inp = document.getElementById('file-loader'); inp.files = dt.files;
   inp.dispatchEvent(new Event('change', {bubbles:true})); ({status:r.status, size:b.size})
   ```
   Deve voltar `status: 200`. Role até "Miniatura" (`document.querySelector('ytcp-thumbnail-uploader').scrollIntoView()`), tire um screenshot e confira que a capa nova aparece antes de salvar. Depois de "Alterações salvas", anote no `info.md` "Capa no Studio: aplicada". Nos Shorts dos últimos 3 dias cujo `info.md` não tem essa linha, faça o mesmo. Se falhar, anote "Capa no Studio: pendente (<motivo>)".
10. **Registro:** no `info.md`, linha "**YouTube:** Agendado para <data e hora de Brasília> — <postUrl>" e se a capa foi aplicada. Commit/push.
11. Termine com um resumo de 5 linhas: título, duração, horário agendado, se o envio (e a capa) deu certo, com o link, e se o vídeo relacionado foi posto.
