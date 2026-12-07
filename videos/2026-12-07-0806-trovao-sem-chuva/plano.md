# Trovejou sem chuva (slug: trovao-sem-chuva)

- **Gênero:** Terror/suspense (sem sangue/gore)
- **Molde:** (a) regra proibida + lugar/objeto concreto: na fazenda do vovô, quando trovejar sem chover, apaga tudo e conta do clarão até o trovão.
- **Resumo em uma linha:** numa tempestade sem chuva, um menino conta os segundos entre o relâmpago e o trovão, a contagem cai até zero e ele descobre que não é tempestade.
- **Gancho (primeira frase):** Eu contei do relâmpago até o trovão… e deu zero!
- **Mistério central (do clipe 1 ao twist):** o que é essa "tempestade" que troveja sem chuva e chega cada vez mais perto?
- **Plot twist (~75–80%, clipe 7):** não existe tempestade. O clarão é um olho gigante abrindo acima das nuvens e o trovão são os passos de um gigante que procura luz acesa. A regra do vovô (apagar tudo) existe por isso, e a contagem mede a distância do gigante, não de uma nuvem. A única luz acesa na casa era o tablet que o narrador escondeu embaixo do cobertor no clipe 3. Nasce do que foi plantado (tablet ligado, nenhuma gota, trovão no ritmo de passos, relâmpago "andando" e parando onde tem lâmpada, rádio dizendo céu limpo, vovô olhando o cobertor).
- **Final em loop:** a tela do tablet acende sozinha, clarão, ele começa a contar de novo: volta para a imagem do gancho (contagem até o trovão). CTA: like antes que ele veja a sua tela + seguir o canal porque eu ainda tô contando.
- **Palavras:** 210 em 8 parágrafos (alvo ~70–75 s com a Fenrir).

## Narração: `style` (R4)
Narrador brasileiro de histórias para Shorts, em português do Brasil, ritmo rápido e envolvente, voz sempre alta e clara, com suspense crescente a cada número da contagem, números falados com peso e pausa curta depois, e susto real e forte na palavra "olho" no clímax.

## Elenco visual (spec do `avatar()`)
- **Narrador (Téo, 10 anos):** pele morena clara, cabelo castanho escuro `short`; pijama amarelo-mostarda com `star` laranja no peito, calça de pijama azul-acinzentada, pés descalços cinza-claro. Acessório fixo: **tablet** retangular preto cuja tela emite luz azul-ciano (`glowMat`) e ilumina o rosto por baixo. Expressões: curioso, medo, olhos arregalados, alívio, grito.
- **Vovô Zé:** pele morena, cabelo e **bigode brancos grossos** (`hair: 'flat'`, `hairc` branco), camisa **xadrez vermelha** (`topMap`), suspensório marrom, calça bege, botina marrom. Acessórios fixos: **lampião** de querosene (luz âmbar quente) e **rádio de pilha** verde-oliva com antena. Expressões: sério, desconfiado, alívio, pálido de medo.
- **Gigante do Trovão (elemento central):**
  - *Presságio (um detalhe novo por clipe):* clarões brancos sem nenhuma gota de chuva (clipe 3); trovão em batidas ritmadas que fazem o lampião e os quadros pularem, e as vacas deitando viradas para o mesmo lado (clipe 4); o "relâmpago" vira um facho redondo que varre o pasto devagar como lanterna e o galinheiro com lâmpada acesa some num clarão (clipe 5); rádio "céu limpo" e sombra enorme passando sobre a claraboia (clipe 6).
  - *Forma revelada (só no clipe 7):* cabeça cúbica gigante cinza-pedra, com rachaduras de luz branco-azulada, acima e no meio das nuvens; **um olho só**, enorme, branco-azulado neon (bloom forte) com pálpebras feitas de nuvem que abrem de cima e de baixo; contorno preto toon. Nunca mostrar boca nem nada de gore. As pernas só aparecem como colunas escuras sumindo nas nuvens, com pé de pedra quadrado deixando marca no pasto.
- **Figurantes/objetos:** 3 vacas blocadas (brancas com manchas marrons), galinheiro de madeira com uma lâmpada amarela acesa (some no clipe 5).

## Cenários (simples para three.js)
1. **Quarto da fazenda (interior):** cama de madeira com cobertor de retalhos (laranja, verde, bege), janela com cortina, **claraboia** quadrada no teto, mesinha com lampião e rádio, quadro na parede. Luz âmbar do lampião (até apagar), depois só a luz azul-ciano do tablet e os clarões brancos pela janela/claraboia. Poeira no ar.
2. **Pasto noturno (exterior):** plano de grama verde-escura, cerca de madeira, 3 vacas, galinheiro com lâmpada, casa ao fundo com janelas apagadas, céu azul-escuro com camadas de nuvens (planos/caixas cinza). Contraluz fria + acentos quentes (lâmpada do galinheiro, janela).
3. **Céu (revelação):** nuvens em camadas e a cabeça do gigante saindo delas, olho neon.

## Escada de engajamento
| % do vídeo | O que acontece | Pergunta aberta no fim do clipe | O que fica escondido |
|---|---|---|---|
| 0–9% (clipe 1) | Cold open: clarão, contagem chega a zero, algo enorme em cima da casa | O que estava em cima da casa? | Tudo sobre o gigante |
| 9–20% (clipe 2) | Regra do vovô: trovejou sem chover, apaga tudo e conta | Por que contar? Por que apagar tudo? | O motivo real da regra |
| 20–32% (clipe 3) | Vovô apaga o lampião; narrador esconde o tablet ligado; doze; nenhuma gota | Como troveja sem chuva? | O tablet é a luz que atrai |
| 32–44% (clipe 4) | Nove; trovão bate no ritmo de passos; vacas deitam viradas pro mesmo lado | Trovão que anda? | Que são passos de verdade |
| 44–57% (clipe 5) | Sete; o relâmpago anda como lanterna e some com o galinheiro aceso | O que levou o galinheiro? | Que ele procura luz |
| 57–70% (clipe 6) | Cinco; falsa calma; rádio diz céu limpo; vovô encara o cobertor | Por que o vovô olha pro cobertor? | O brilho do tablet |
| 70–85% (clipe 7) | **Plot twist:** zero, claraboia acende, é um olho de gigante procurando luz; a luz é o tablet | Ele vai achar o menino? | — |
| 85–100% (clipe 8) | Desliga, o olho fecha, passos vão embora; ufa; tela acende sozinha; clarão; conta de novo (loop) + CTA | Vai dar zero de novo? | — |

## Plano de cenas (2–3 tomadas por clipe; cortes secos com flash/tremor nos fortes)
1. **Clipe 1 (gancho, cold open):** (a) close do Téo de olhos arregalados, rosto iluminado de azul pelo tablet, contando nos dedos; flash branco pela claraboia. (b) corte seco: plano de baixo para cima pela claraboia, clarão total + tremor forte, sombra enorme cobrindo o vidro (sem mostrar o olho). (c) plano aberto rápido da casa no pasto com um clarão gigante bem em cima dela, contraluz, poeira caindo do telhado.
2. **Clipe 2 (regra):** (a) dia/entardecer âmbar: vovô Zé na varanda, levantando um dedo, bigode mexendo, sério. (b) close na mão do vovô apagando o lampião (luz âmbar some) e fechando a cortina. (c) Téo revira os olhos, desconfiado, contando nos dedos de brincadeira.
3. **Clipe 3:** (a) quarto à noite: vovô sopra o lampião, quarto escurece; Téo se encolhe na cama. (b) Téo puxa o cobertor por cima da cabeça, o cobertor brilha azul por dentro (tablet ligado), cara de sapeca. (c) clarão branco na janela; Téo espia pela fresta: pasto seco, nenhuma gota no vidro, rosto confuso.
4. **Clipe 4:** (a) BUM: lampião e quadro pulam na mesinha, câmera treme a cada batida (3 batidas). (b) exterior: 3 vacas deitam ao mesmo tempo, todas viradas para o mesmo lado, cabeça virando devagar. (c) Téo arregala os olhos, boca em "o".
5. **Clipe 5:** (a) exterior: um facho redondo branco-azulado desce das nuvens e varre o pasto devagar, como lanterna, iluminando cerca e vacas. (b) o facho para no galinheiro com a lâmpada acesa; flash + tremor; corte para o galinheiro vazio, só a marca quadrada no chão e penas flutuando. (c) Téo grudado na janela, mão na boca.
6. **Clipe 6:** (a) silêncio: vovô cochicha e solta o ar, Téo sorri aliviado (falsa calma), câmera respira lenta. (b) close do rádio chiando, antena tremendo, luzinha verde. (c) vovô fica pálido (rosto clareia), vira a cabeça devagar para o cobertor do Téo, que brilha azul; dolly in no cobertor.
7. **Clipe 7 (plot twist):** (a) claraboia acende inteira, branco total, tremor; Téo olha para cima gritando. (b) corte seco + flash: contraplano pelo vidro da claraboia: nuvens se abrem como pálpebras e revelam o **olho gigante** neon olhando para baixo, cabeça cúbica de pedra com rachaduras de luz. (c) close do tablet brilhando nas mãos do Téo, o facho do olho se fechando sobre a cama.
8. **Clipe 8 (resolução + loop + CTA):** (a) Téo aperta o botão, tela apaga, escuro; o olho se fecha devagar, cabeça do gigante afunda nas nuvens; passos se afastam (lampião treme cada vez menos). (b) Téo e vovô aliviados, se abraçam. (c) a tela do tablet acende sozinha no colo do Téo, clarão na claraboia, Téo começa a contar nos dedos — mesma composição do gancho (loop), cauda ≤0,5 s.

## Destaques de legenda (sugestão)
- HL_RED: zero, doze, nove, sete, cinco, dez, olho, gigante, sumiu, bum
- HL_YEL: relâmpago, trovão, clarão, tablet, vovô, galinheiro, lampião, like

## YouTube
- **Título recomendado:** Eu contei até o TROVÃO… e deu zero 😱⚡ #roblox #shorts
- **Alternativa 1:** Trovejou sem CHUVA na fazenda do meu avô… 😱⚡ #roblox #shorts
- **Alternativa 2:** NUNCA deixe a tela acesa quando trovejar… 😱📱 #roblox #shorts

## Thumbnail
- **Texto (até 4 palavras):** NÃO CHEGUE NO **ZERO** (palavra mais forte: **ZERO**, em vermelho/amarelo e ~1,5× maior; as demais em branco, contorno preto grosso).
- **Imagem:** close do Téo embaixo do cobertor, rosto iluminado de azul pelo tablet, olhos arregalados e boca de grito; atrás, pela claraboia/janela, um clarão branco enorme e uma sombra gigante nas nuvens (sem mostrar o olho). Acento quente: cobertor de retalhos laranja e lampião âmbar apagado fumegando.

## Descrição (pronta para colar)
```
Na fazenda do meu avô, quando troveja sem chover, a regra é apagar tudo e contar do relâmpago até o trovão… e naquela noite a conta chegou a zero. ⚡😱

Você teria escondido o tablet embaixo do cobertor? 👇

Deixa o like antes que ele veja a sua tela… e se inscreve no canal, porque eu ainda tô contando.

#roblox #historiaroblox #shorts #robloxbrasil #terror #suspense #historiadeterror #misterio
```

Tags: roblox, historia roblox, roblox brasil, shorts, terror, suspense, historia de terror, terror roblox, roblox terror, historia roblox terror, relampago, trovao, tempestade, tempestade sem chuva, fazenda do vovo, regra proibida, gigante, monstro gigante, plot twist, historias em bloco, animacao 3d, animacao roblox, historia assustadora, conte ate o trovao, tablet, creepypasta, terror infantil, shorts roblox, historia com final surpreendente, roblox shorts
