# Sol de Bolso

**Título recomendado:** Eu GRITEI de calor… e o sol caiu no meu quintal ☀️😂 #roblox

**Alternativas:**
1. Na minha cidade, todo GRITO vira verdade… 😱☀️ #roblox
2. O sol CAIU na piscina do vizinho… 🤣 #roblox

**Descrição (pronta para colar):**
```
Eu gritei que tava calor… e o sol caiu no meu quintal! ☀️
O que você gritaria se tudo virasse verdade? 👇
Deixa o seu like antes que meu irmão grite!
Se inscreve para mais histórias de Roblox!
#roblox #historiaroblox #shorts #robloxbrasil #comedia #humor #engracado #sol
```

- **Gênero:** Comédia absurda
- **Gancho:** Eu gritei que tava calor… e o sol caiu no meu quintal!
- **Plot twist:** em vez de desfazer o caos, o garoto usa a própria regra e grita que o sol é do tamanho de uma bolinha de gude; o sol encolhe e vira o abajur do quarto (e agora faz um frio de congelar).
- **Duração:** 55,4 s (1080×1920, 30 fps, com música de fundo TEMPOREX – "Numbers")
- **Narração:** Flashloop `gemini-3-8-flash-lite-voiceover`, voz Fenrir — job `voice_generation:81b4e510-3d62-492a-afb4-3fb5afa5213f`
- **Créditos usados:** 854 (narração). Render, música e efeitos: locais, sem créditos.

## Execução de teste — tempo por etapa (UTC)
| Etapa | Início–fim | Duração |
|---|---|---|
| Gênero, ideia e roteiro | 16:50:00–16:50:41 | ~1 min |
| Narração (geração Flashloop ~30 s, download, ajuste de pausas/velocidade, alinhamento) | 16:50:41–16:51:25 | ~1 min |
| Cena 3D (código, stills, 4 rodadas de correção) | 16:51:25–16:57:21 | ~6 min |
| Render (1.663 quadros, 2 processos em paralelo, 1,4–1,9 s/quadro) | 16:57:21–17:22:07 | ~25 min |
| Mixagem, thumbnails e conferência final | 17:22:07–17:24 | ~2 min |
| **Total até o commit** | | **~35 min** |

## Problemas encontrados (para ajustar a rotina)
1. **`add_repo` / `register_repo_root` não existem nesta sessão.** O repositório já estava clonado no diretório de trabalho, então a rotina usou esse clone. Vale tirar o passo 1 do prompt ou torná-lo condicional ("se o clone não existir").
2. **Narração mais longa que o alvo:** o Gemini/Fenrir leu 165 palavras em 58,8 s (no vídeo anterior, 175 palavras deram 64,9 s). Encurtei pausas (silenceremove) e acelerei 1,06× para 53,9 s sem gerar de novo. Sugestão: limitar o roteiro a ~150 palavras (≈25 por parágrafo) para cair em 45–55 s sem ajuste.
3. **Volume da voz:** a média (−18,2 dB) já estava acima de −22 dB, então a mixagem foi refeita sem o reforço de 1,6× que o comando-modelo da skill aplica sempre. Sugestão: deixar o `volume=1.6` explicitamente condicional no comando da skill.
4. **Bugs de cena achados nos stills (corrigidos antes do render):** rosto do sol escondido dentro da esfera; `lookAt` do sol usando a câmera do quadro anterior; vapor tapando a câmera no encolhimento; patos atrás da cerca; pote estourado pela luz interna; thumbnail vertical cortando o personagem.
5. **Legendas:** alinhamento por pausas, sem ASR — sincronia aproximada palavra a palavra.
6. **Render é o gargalo (~70% do tempo).** Cenas claras renderizam mais rápido (~1,7 s/quadro) que as escuras com sombra de holofote e espelho do vídeo anterior (~3,4–4,2 s/quadro, ~45 min).
