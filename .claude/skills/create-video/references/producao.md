# Produção — vídeo cru, áudio, junção, trilha e efeitos

Conteúdo deste arquivo:
1. Definir como o vídeo será produzido
2. Trilha visual (vídeo cru)
3. Trilha de áudio (ElevenLabs)
4. Junção: vídeo com áudio
5. Trilha sonora
6. Efeitos
7. Vídeo completo e verificação final

---

## 1. Definir como o vídeo será produzido

Pergunte ao usuário uma vez: "Como você quer produzir o vídeo?" O usuário costuma orientar por tipo de conteúdo:

- **Vídeo de Roblox:** ele vai pedir para usar o MCP do Roblox Studio. Use as ferramentas MCP disponíveis para montar e capturar as cenas.
- **Outros estilos:** ele deixa a escolha com você. Gere o vídeo por código e ferramentas como Remotion, HyperFrames, three.js, canvas, SVG animado ou o que fizer mais sentido para o estilo aprovado na identidade visual. Escolha e justifique em uma linha.

Antes de começar, verifique o ambiente (Node, ffmpeg, navegador headless para renderizar, bibliotecas necessárias). Se algo essencial faltar ou se o ambiente não puder renderizar vídeo, diga o que falta e ofereça gerar o projeto pronto para rodar localmente ou no Claude Code, em vez de prometer um render que não vai acontecer.

Pergunte também, uma única vez, se o usuário quer **legendas queimadas** no vídeo (comum em Shorts). A `create-roteiro` não coloca texto dentro das cenas por padrão, então legenda é uma decisão explícita.

Registre as escolhas em `estado.json`.

---

## 2. Trilha visual: do prompt ao vídeo cru

Entradas: `04-identidade-visual.md` (personagens, cenários, objetos, direção cinematográfica) e os prompts audiovisuais de `05-roteiro.md`.

Os prompts audiovisuais da `create-roteiro` funcionam aqui como especificação de cada cena: o que aparece, quais ações, qual câmera e enquadramento, qual ritmo. Eles descrevem a progressão dentro dos 10 segundos (início, desenvolvimento, conclusão).

Procedimento:

1. Monte primeiro os recursos reutilizáveis: personagens, cenários e objetos importantes, exatamente como aprovados. A consistência entre clipes depende de reutilizar o mesmo recurso, não de recriar.
2. Construa **cada clipe como uma unidade de 10,0 s** na resolução do formato escolhido (9:16 = 1080×1920, 16:9 = 1920×1080), 30 fps.
3. **Renderize o clipe 01 primeiro** e mostre ao usuário como amostra de estilo, câmera e ritmo. Ajuste antes de produzir os demais. Esse é um checkpoint leve, para evitar refazer dezenas de clipes.
4. Renderize os demais e salve em `video/clips/clip-01.mp4`, `clip-02.mp4`, etc.
5. Una os clipes em `video/video-cru.mp4` com ffmpeg (sem áudio ainda).

---

## 3. Trilha de áudio: ElevenLabs

Entrada: `06-transcricao-emocoes.md`.

As ferramentas do ElevenLabs ficam em tools adiadas: carregue com `tool_search` (por exemplo, "generate speech", "list voices", "design voice") antes de usar, para ter os parâmetros corretos. Se o ElevenLabs não estiver conectado, avise o usuário e pare essa trilha.

Procedimento:

1. **Escolher a voz.** Liste as vozes do workspace (`creative_list_voices`) e proponha candidatas compatíveis com o idioma e o tom do vídeo. Se nenhuma servir, desenhe uma voz nova (`creative_design_voice`) e salve a escolhida. Em vídeo com diálogos, uma voz distinta por personagem, mantida do começo ao fim.
2. **Entender como o modelo interpreta emoção.** Consulte o guia do modelo (`creative_get_model_guide`) e o esquema (`creative_get_model_schema`) para confirmar como as tags de emoção entre colchetes são lidas, e se elas precisam estar em algum idioma específico para funcionar bem. Se precisarem, ajuste as tags na hora de enviar (sem alterar a fala) e registre a conversão no arquivo.
3. **Gerar uma amostra** (clipe 01) e apresentar ao usuário para aprovar a voz e a emoção antes de gerar o restante.
4. **Gerar o áudio de cada clipe** com o texto e as emoções de `06-transcricao-emocoes.md`. Salve em `audio/clip-01.mp3`, etc. Se o ambiente não permitir baixar o arquivo, registre os links ou IDs retornados e diga ao usuário.
5. **Conferir a duração de cada áudio.** O clipe tem 10 s, então a fala precisa caber, com respiro de cerca de meio segundo no início e no fim. Se passar de 10 s, não acelere a voz: encurte o texto do clipe (e atualize `05-roteiro.md` e `06-transcricao-emocoes.md`) e gere de novo. Avise o usuário sobre o ajuste.

---

## 4. Junção: vídeo com áudio

Combine, clipe a clipe, o vídeo cru com o áudio correspondente (ffmpeg), alinhando o início da fala ao início do clipe. Depois concatene tudo em `video/video-com-audio.mp4`. Esse é o "vídeo com áudio, mas sem trilha e efeitos".

---

## 5. Trilha sonora

Pergunte como o usuário quer a trilha: arquivos próprios, músicas livres de direitos, ou trilha gerada por você. Respeite direitos autorais: não use música comercial protegida.

- Crie um **cue sheet** em `video/trilha-efeitos.md`: para cada clipe ou bloco, o clima, o andamento, os instrumentos e quando a música sobe ou cai (acompanhando os beats da adaptação: tensão antes do clímax, alívio no encerramento).
- Se você tiver como produzir a música no ambiente (por exemplo, síntese por código), faça. Caso contrário, entregue o cue sheet com prompts prontos para o gerador de música que o usuário usar, e mixe quando ele trouxer os arquivos.
- Mixagem: a música fica **bem abaixo da voz** e abaixa automaticamente quando há fala (ducking, por exemplo com `sidechaincompress` do ffmpeg). A voz deve ficar sempre inteligível.

---

## 6. Efeitos

- Liste os efeitos sonoros e visuais no mesmo `video/trilha-efeitos.md`, com o tempo exato (clipe e segundo) de cada um: impactos, passos, ambientes, transições, zoom, tremor de câmera, cortes.
- Efeitos visuais de código (transições, câmera, partículas) entram direto na composição. Efeitos sonoros usam arquivos livres de direitos ou sons sintetizados; se não houver fonte, entregue a lista com o que procurar.
- Use efeitos para reforçar o gancho (clipe 1) e o clímax, não para encher.

---

## 7. Vídeo completo e verificação final

Renderize `final/video-completo.mp4` com voz, trilha e efeitos. Antes de dizer que está pronto, confira com ffprobe e inspeção de frames:

- [ ] Resolução correta para o formato escolhido
- [ ] Duração total = quantidade de clipes × 10 s (tolerância de meio segundo)
- [ ] Há faixa de áudio, sem trechos mudos inesperados nem cortes na fala
- [ ] Voz inteligível sobre a trilha; sem estouro de volume
- [ ] Frames do início (gancho), do meio e do fim sem artefatos, textos indesejados ou marcas d'água
- [ ] Personagens e cenários consistentes com `04-identidade-visual.md`

Reporte o que passou e o que não passou. Se algo falhar, corrija antes de seguir para a publicação.
