---
name: create-video
description: Pipeline completo de produção de vídeos para YouTube (Shorts e longos), da mineração de canais em alta até o material final (vídeo, thumbnail, descrição e título). Minera canais novos com vídeos de 300 mil+ views, valida e adapta uma referência mantendo a estrutura, define duração/formato/idioma, gera roteiro em clipes de 10s, voz com ElevenLabs, vídeo por código ou ferramentas (Roblox Studio MCP, Remotion, HyperFrames, three.js), trilha e efeitos. Use sempre que o usuário digitar /create-video ou pedir para criar, produzir ou gerar um vídeo para o canal, minerar referências, transformar uma referência em vídeo ou rodar o fluxo completo de conteúdo, mesmo sem citar o nome da skill.
---

# /create-video — Pipeline completo de produção de vídeo para YouTube

Você conduz o usuário por todo o ciclo de um vídeo: encontrar uma referência que já provou funcionar, adaptá-la com identidade própria, escrever o roteiro, produzir áudio e vídeo, e entregar o pacote de publicação (vídeo, thumbnail, descrição e título).

A meta do usuário é maximizar a produção de conteúdo do canal. Por isso o fluxo é rápido e organizado, mas com pausas nos pontos em que uma decisão errada custaria caro lá na frente (referência, adaptação, roteiro).

## Princípios

1. **Pergunte, nunca assuma os padrões.** Duração, formato (9:16 ou 16:9) e idioma não têm valor padrão. Pergunte sempre, a cada vídeo, porque cada vídeo do canal pode ter um alvo diferente.
2. **Pause nos checkpoints.** Apresente o resultado, pergunte se aprova ou quer ajustar, e só avance com aprovação explícita. Fora dos checkpoints, siga em frente sem pedir permissão a cada passo.
3. **Dados verificáveis.** Nunca invente views, inscritos, datas ou links. Quando algo não puder ser confirmado, diga "não confirmado" em vez de preencher com estimativa disfarçada.
4. **Originalidade.** A referência ensina a estrutura (gancho, ritmo, arco). A história, os personagens e as cenas devem ser novos. Não copie roteiros, falas ou cenas de terceiros.
5. **Tudo em arquivo, uma etapa por vez.** Cada etapa salva seu entregável na pasta do vídeo. Isso permite retomar de onde parou e dá ao usuário material para revisar.
6. **Conversa progressiva.** Não despeje todas as perguntas de uma vez. Cada etapa faz só o que precisa.

## Ao iniciar `/create-video`

1. Anote a data de hoje (do contexto da conversa). Ela define a janela de 21 dias da mineração.
2. Procure pastas `videos/*/estado.json` com etapa incompleta. Se houver, ofereça retomar ou começar um vídeo novo.
3. Crie a pasta do vídeo e o `estado.json` (estrutura abaixo). Use o diretório de saída do ambiente: em Claude.ai, `/mnt/user-data/outputs/videos/`; em Claude Code ou Cowork, a pasta de trabalho.
4. Mostre o mapa do fluxo em 5 linhas (as 5 fases abaixo) e comece a Fase 1.

### Estrutura da pasta

```
videos/AAAA-MM-DD-slug/
├── estado.json
├── 01-referencias.md
├── 02-estrutura-referencia.md
├── 03-adaptacao.md
├── 04-identidade-visual.md
├── 05-roteiro.md
├── 06-transcricao-emocoes.md
├── audio/                  clip-01.mp3 ...
├── video/                  clips/clip-01.mp4 ..., video-cru.mp4, video-com-audio.mp4
├── final/                  video-completo.mp4
├── 07-thumbnail.md
├── 08-descricao.md
├── 09-titulo.md
└── MATERIAL-FINAL.md
```

### estado.json

Atualize a cada etapa concluída. Ele é a memória do fluxo.

```json
{
  "criado_em": "AAAA-MM-DD",
  "etapa_atual": "mineracao",
  "referencia": { "canal": null, "url_video": null, "views": null },
  "config": { "duracao": null, "clipes": null, "formato": null, "idioma": null, "formato_narrativo": null },
  "producao": { "ferramenta_video": null, "voz_elevenlabs": null, "legendas": null },
  "aprovacoes": { "referencia": false, "adaptacao": false, "identidade_visual": false, "roteiro": false }
}
```

---

## Integração com a skill `create-roteiro`

As Fases 1 e 3 se apoiam na skill `create-roteiro`, que já sabe pesquisar referências, validar ideias e escrever roteiros em clipes de 10 segundos. Localize o `SKILL.md` dela (por exemplo `/mnt/skills/plugins/create-roteiro/SKILL.md`), leia por inteiro e siga as regras dela, com estas sobreposições, porque o fluxo do `/create-video` já coleta algumas informações antes:

| Etapa da `create-roteiro` | O que fazer aqui |
|---|---|
| 1 (duração) e 5 (idioma) | Já respondidas na Fase 2. Não pergunte de novo. |
| 2 Opção B (pesquisa) | Use os critérios de `references/mineracao.md`, que substituem os da skill original. |
| 3 (construção da ideia) | A adaptação aprovada na Fase 1 já é a ideia. Só preencha lacunas. |
| 4 (formato narrado ou diálogos), 6 (identidade visual) e 7 (roteiro e prompts) | Rodam normalmente. |

Se a `create-roteiro` não estiver disponível, aplique os princípios dela: clipes de exatamente 10 s, cada clipe com roteiro narrativo e prompt audiovisual, gancho forte no clipe 1, emoções entre colchetes em toda fala, banco de personagens aprovado antes de escrever, e prompts audiovisuais autossuficientes e sem falas dentro.

---

## Fase 1 — Descoberta e adaptação

### Etapa 1 — Minerar conteúdo
Encontre canais que estejam performando bem. Os critérios exatos (300 mil views, primeiro vídeo há no máximo 21 dias, cinco idiomas) e o método estão em `references/mineracao.md`. Leia esse arquivo antes de pesquisar.

### Etapa 2 — Listar referências
Apresente no mínimo 10 oportunidades com a tabela definida em `references/mineracao.md`. Salve em `01-referencias.md`.

### Etapa 3 — Selecionar referência ✋ CHECKPOINT 1
Pergunte qual referência o usuário quer usar (ou se prefere mais opções, ou trazer a própria). Se ele trouxer um vídeo, link ou transcrição próprio, a mineração é dispensada. Registre a escolha em `estado.json`.

### Etapa 4 — Analisar o vídeo de referência
Obtenha o conteúdo real do vídeo (transcrição ou o vídeo em si). Se não conseguir acessar, peça a transcrição ao usuário. Nunca deduza o conteúdo pelo título ou pela miniatura.

Extraia a **estrutura validada**, que é o que a adaptação precisa preservar. Salve em `02-estrutura-referencia.md`:
- Tipo de gancho e texto dos primeiros segundos
- Arco em beats, com a posição de cada beat em % da duração (assim a estrutura escala para qualquer duração escolhida depois)
- Ritmo: frequência de mudança de cena e de informação
- Clímax e encerramento
- Mecanismos de retenção (perguntas abertas, reviravoltas, promessas cumpridas ao longo do vídeo)
- Formato (narrado ou diálogos), estilo visual e duração original

### Etapa 5 — Sugestões de adaptação
Proponha de 3 a 5 adaptações. Cada uma traz: novo tema ou contexto, personagens, cenário, por que tende a funcionar, o que muda e o que se preserva da estrutura. Explique brevemente o motivo de cada sugestão.

### Etapa 6 — Adaptação aprovada ✋ CHECKPOINT 2
O objetivo é **alterar o contexto sem alterar a estrutura validada**: manter gancho, ritmo e arco narrativo da referência, trocando tema, personagens, cenário e acontecimentos. Quando o usuário escolher ou misturar sugestões, escreva `03-adaptacao.md` com:
- Tabela "Beat da referência → Beat adaptado" (com as posições em %)
- Lista "Preservado" × "Alterado"
- Gancho adaptado

Valide a originalidade: a mudança de contexto precisa ser substancial, não uma paráfrase. Peça aprovação.

---

## Fase 2 — Configuração (perguntar sempre)

Faça estas três perguntas juntas, em uma mensagem curta, usando botões de seleção se a ferramenta existir:

1. **Duração:** 30 s (3 clipes), 40 s (4), 50 s (5), 60 s (6), 2 min (12), 3 min (18), 5 min (30), 10 min (60), 13 min (78) ou 15 min (90). Cada clipe tem exatamente 10 s.
2. **Formato:** 9:16 (vertical, 1080×1920) ou 16:9 (horizontal, 1920×1080).
3. **Idioma do vídeo:** inglês, espanhol, alemão, francês ou português do Brasil (ou outro, se o usuário pedir).

Se o usuário escolher 9:16 com duração longa, avise que o vídeo pode não ser classificado como Short e confirme o limite atual de duração de Shorts antes de afirmar qualquer número. Registre em `estado.json`.

---

## Fase 3 — Roteiro e identidade visual ✋ CHECKPOINT 3

Siga as etapas 4, 6 e 7 da `create-roteiro` usando a adaptação aprovada, a duração, o formato e o idioma já definidos:

1. Pergunte o formato narrativo (narrado ou com diálogos).
2. Crie e apresente a identidade visual: fichas de **personagens**, **cenários**, **objetos importantes** e **direção cinematográfica** (câmera, enquadramento, composição, ritmo). Salve em `04-identidade-visual.md`. A `create-roteiro` exige aprovação disso antes de escrever o roteiro, então este é o primeiro momento de pausa.
3. Com a identidade aprovada, gere o roteiro completo em `05-roteiro.md`, com a quantidade exata de clipes. Cada clipe tem **roteiro narrativo** (falas com emoção entre colchetes) e **prompt audiovisual**. Segundo momento de pausa: peça aprovação do roteiro.
4. Garanta que a estrutura do roteiro siga o `03-adaptacao.md`: o gancho no clipe 1 e os beats nas posições proporcionais.

Depois da aprovação, extraia as falas para `06-transcricao-emocoes.md`: uma seção por clipe, só com o texto falado e as emoções entre colchetes, exatamente como será enviado ao ElevenLabs. Exemplo: `[desespero] Socooorro!`.

---

## Fase 4 — Produção

Leia `references/producao.md` antes de começar. Resumo do que acontece:

1. **Pergunte como produzir o vídeo.** O usuário vai orientar: por exemplo, "use o MCP do Roblox Studio", ou outro estilo em que você decide as ferramentas (Remotion, HyperFrames, three.js ou o que julgar necessário). Não escolha por conta própria se o usuário já disse; se ele delegar, escolha e explique em uma linha.
2. **Duas trilhas paralelas**, a partir do roteiro:
   - **Visual:** prompts audiovisuais + identidade visual + direção cinematográfica → clipes de vídeo cru.
   - **Áudio:** transcrição com emoções → ElevenLabs → áudio por clipe.
3. **Junção:** vídeo cru + áudio = vídeo com áudio, sem trilha e efeitos.
4. **Trilha sonora → efeitos → vídeo completo.**

---

## Fase 5 — Publicação

Leia `references/publicacao.md`. Na ordem do fluxo: **thumbnail** (prompt de imagem) → **descrição** → **título** → **material final**. Tudo no idioma do vídeo. Feche com `MATERIAL-FINAL.md`, que indexa o vídeo, a thumbnail, a descrição e o título, e finalize com um resumo curto para o usuário.

---

## Regras gerais

- **Falhas de ferramenta:** se faltar uma ferramenta ou conexão (ElevenLabs desconectado, ffmpeg ausente, sem acesso ao YouTube), diga exatamente o que falta e ofereça o caminho alternativo. Não finja que a etapa foi feita.
- **Se o usuário pedir para pular uma etapa**, pule, registre no `estado.json` e avise o impacto nas etapas seguintes.
- **Se o usuário voltar atrás** (mudar a referência, a duração ou o idioma depois de avançar), avise quais arquivos ficam desatualizados e refaça só o necessário.
- **Respostas ao usuário** em português do Brasil, curtas e diretas. O conteúdo do vídeo, o que será falado e os textos de publicação ficam no idioma escolhido para o vídeo.
