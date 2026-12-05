# Peguei a BORRACHA ERRADA… e apaguei a professora

**Gênero:** Comédia absurda
**Slug:** borracha-errada
**Molde:** (b) erro pessoal absurdo com risco imediato para o narrador (usou a borracha proibida da professora no meio da prova; a diretora vem buscar as provas e a sala não tem porta nem professora).
**Resumo:** Um menino usa a borracha rosa proibida da professora, apaga o nome dela da prova e ela some; tudo que ele e o colega apagam desaparece, até descobrirem que a borracha não apaga nada, só manda tudo para o verso da folha.

**Gancho (primeira frase):** Eu peguei a borracha errada na escola… e apaguei a minha professora!

**Regra do mundo:** a borracha rosa da Dona Graça (etiqueta NÃO USE) faz sumir de verdade tudo cujo nome você escreve e apaga.

**Mistério central:** para onde foi a professora (e tudo que foi apagado)? Cada clipe traz uma pista nova: a folha esquenta, o zumbido da mosca continua perto dele, o caderno fica pesado igual tijolo, treme, cheira a lavanda e uma vozinha chama o nome dele.

**Plot twist (~72–80%):** ele vira a folha da prova e tudo o que foi apagado está no verso, desenhado a lápis e vivo (a mosca, a porta, o relógio, a lousa e a Dona Graça bufando). A borracha não apaga nada: só manda as coisas para o outro lado da folha. Ele apaga o verso e todos pulam de volta para a sala. Nasce das pistas plantadas (zumbido perto dele, caderno pesado, perfume e voz saindo do caderno) e muda como se enxerga tudo: ninguém foi destruído, estava tudo no caderno dele.

**Pós-twist e loop:** a Dona Graça, de volta, pega a borracha e apaga o nome DELE. Agora quem está no verso da folha é o narrador. Última imagem: a sala igual ao gancho, a borracha rosa na mesa e agora a cadeira DELE vazia, com o caderno aberto mostrando o menino desenhado a lápis acenando. Emenda no replay (gancho = cadeira vazia + borracha rosa).

**CTA:** Deixa o like antes que ela apague você. Segue o canal… antes que virem a página.

---

## Elenco visual (spec para `avatar()`)

| Personagem | Pele | Cabelo | Roupa | Acessório fixo / traços |
|---|---|---|---|---|
| **Narrador (menino, ~10 anos)** | pêssego claro `#F2C9A0` | `short`, castanho `#5A3A22` | camiseta amarela `#F5C542` com `star` laranja, bermuda jeans azul `#3E6FB0`, tênis vermelho `#D9412B` | lápis amarelo atrás da orelha; mochila laranja na cadeira. Expressões: sorriso maroto, olhos arregalados, boca em O, pânico, alívio, choro cômico |
| **Dona Graça (professora)** | morena média `#B9805A` | `bun` (coque) cinza-prata `#BFC3C8` alto | vestido (`dress`) verde-oliva `#6E8B3D` com cardigã bege `#E6D3B0` | óculos redondos grandes vermelhos `#C0392B` presos por cordinha dourada (os óculos são a marca dela e caem no chão quando ela some); cara brava, sobrancelha franzida, bufa |
| **Caio (colega bagunceiro)** | marrom `#8A5A3C` | `cap` (boné) vermelho virado para trás | moletom azul-petróleo `#2F7F86`, calça cinza `#7A7F85` | chiclete rosa sempre na boca (bola de chiclete em alguns quadros), sorriso largo travesso |
| **Diretora** (só na janela, clipe 6) | clara `#F0D2B6` | `flat`, preto `#1E1E1E` em franja reta | blazer roxo `#6B3FA0` | prancheta e apito no pescoço; aparece em silhueta/meio corpo pelo vidro, cara séria |
| Figurantes | 2–3 alunos ao fundo com camisetas verde, rosa e branca | | | reagem com caras de susto e riso |

**Elemento central — a borracha e o verso da folha**
- **Objeto:** borracha rosa grande (bloco arredondado rosa-chiclete `#F28AB2`) com etiqueta branca escrita NÃO USE em vermelho. Quando apaga, solta farelos rosa e um *puf* de fumacinha rosa; o que some se desfaz em pixels/rabiscos de lápis cinza que somem para baixo da mesa.
- **Presságio (antes do twist):** a folha da prova esquenta (brilho âmbar leve), o caderno treme e afunda a mesa como tijolo, fumacinha lilás de "lavanda" sai entre as páginas, zumbido da mosca vindo do caderno, uma vozinha (balão de onda sonora) saindo das páginas. Nunca mostrar o verso antes do clipe 7: a câmera sempre vê a frente da folha ou o caderno fechado.
- **Forma revelada:** ao virar a folha, o verso mostra um mundo em traço de grafite (cinza-chumbo sobre papel creme) com a Dona Graça, a mosca, a porta, o relógio e a lousa desenhados e se mexendo, a professora bufando com fumacinha de raiva. No 3D: plano com `CanvasTexture` animada sobre a folha, com os desenhos em linhas pretas grossas e leve tremido de "animação de lápis".

## Cenário (simples, um só)
Sala de aula de blocos com luz quente de fim de tarde entrando por uma janela lateral grande (céu azul-claro, árvore verde lá fora como contraste frio). Piso de madeira, paredes bege, lousa verde-escura, relógio redondo branco de ponteiro vermelho, porta de madeira com vidrinho, mesa da professora com gaveta e vasinho de planta, 4–6 carteiras com cadernos, estojo, lápis. Partículas: pó de giz no raio de sol, farelos rosa de borracha. Acentos quentes: borracha rosa, camiseta amarela, óculos vermelhos, boné vermelho; neutros e verde para equilibrar.

---

## Escada de engajamento

| % do vídeo | O que acontece | Pergunta aberta no fim do clipe | O que fica escondido |
|---|---|---|---|
| 0–6% (clipe 1) | Cold open: a professora some em um *puf* rosa no meio da sala | Como uma borracha apagou uma pessoa? | A regra e para onde ela foi |
| 6–18% (clipe 2) | Volta: a borracha dele acabou, ele pega a rosa da gaveta (NÃO USE) e apaga o nome dela da prova para escrever Dona Bruxa | O que vai acontecer quando o nome sumir? | O poder da borracha |
| 18–28% (clipe 3) | Cadeira vazia, óculos no chão; ele testa com a palavra mosca e a mosca some, mas o zumbido continua perto dele | Por que a mosca ainda zumbe ali do lado? | Que a mosca está no caderno |
| 28–39% (clipe 4) | Caio rouba a borracha e apaga relógio, lousa e porta: estão presos; o caderno fica pesado igual tijolo | Por que o caderno está ficando pesado? | Que tudo apagado está indo para o caderno |
| 39–50% (clipe 5) | O caderno treme, solta perfume de lavanda da Dona Graça e uma vozinha chama o nome dele | A professora está… dentro do caderno? | Onde exatamente e como trazer de volta |
| 50–60% (clipe 6) | Falsa calma (ninguém sabe que foi ele) e logo batem na janela: a diretora vem buscar as provas (risco imediato) | O que ele faz sem professora e sem porta? | A solução |
| 60–72% (clipe 7) | **PLOT TWIST:** ele vira a folha e tudo está no verso, desenhado a lápis e vivo, e a Dona Graça bufando | Dá para trazer todos de volta? | Como a borracha funciona de verdade |
| 72–83% (clipe 8) | Explicação em uma frase: a borracha só manda as coisas para o outro lado da folha; ele apaga o verso e todos voltam | E agora, a Dona Graça vai se vingar? | A vingança |
| 83–100% (clipe 9) | Ela pega a borracha e apaga o nome DELE; ele vai para o verso. CTA de like + seguir; loop na cadeira vazia com a borracha rosa | (loop para o gancho) | — |

---

## Plano de cenas (2–3 tomadas por clipe; câmera sempre em movimento)

**Clipe 1 — Gancho (cold open)**
1. Close rápido na mão do menino esfregando a borracha rosa no papel, farelos voando, câmera em dolly-in.
2. Corte seco com flash rosa e tremor: a Dona Graça, em pé ao lado da lousa, some num *puf* de fumacinha rosa; os óculos vermelhos ficam girando no ar e caem.
3. Plano médio da sala: alunos com boca em O, o menino com olhos arregalados segurando a borracha, zoom lento na cara dele.

**Clipe 2 — Setup / regra**
1. Close no estojo: a borracha dele vira um toquinho e some; cara de desespero, ele olha para os lados.
2. Ele se esgueira até a mesa da professora (de costas para ela, que escreve na lousa), abre a gaveta e tira a borracha rosa com a etiqueta NÃO USE em destaque (insert).
3. Over-the-shoulder na prova: no alto, "Prof.ª Graça"; ele dá um sorriso maroto e apaga o nome, letra por letra, farelos rosa.

**Clipe 3 — Primeira pista**
1. Plano da mesa da professora: cadeira girando vazia, óculos no chão, pó de giz flutuando no raio de sol.
2. Close no caderno: ele escreve "mosca" e apaga; corte para a mosca voando perto da janela que some em pixels cinza.
3. Close no menino: ele relaxa e logo vira a cabeça devagar, desconfiado, para a própria mochila/caderno ao lado (ícone de onda de zumbido perto dele).

**Clipe 4 — Complicação (Caio)**
1. Caio arranca a borracha da mão dele, rindo, bola de chiclete estourando.
2. Montagem rápida de três sumiços com *puf*: o relógio da parede, a lousa e a porta (fica só a parede lisa); câmera chicoteia entre eles.
3. O menino tenta levantar o caderno e ele afunda a mesa com um *TUM*, a carteira range; cara de esforço exagerada.

**Clipe 5 — Pista forte**
1. Close no caderno fechado tremendo sozinho, saltinhos na mesa, farelos pulando.
2. Fumacinha lilás sai entre as páginas; o menino cheira e faz cara de "conheço esse perfume"; Caio tapa o nariz.
3. Dolly-in lento no caderno; ondinhas de som saindo das páginas; o menino aproxima a orelha, olhos arregalados.

**Clipe 6 — Falsa calma + risco**
1. Menino encosta na cadeira, suspira aliviado, sorriso amarelo para os colegas.
2. *TOC TOC* com tremor: corte para a janela, silhueta da diretora de blazer roxo e prancheta batendo no vidro, cara séria.
3. Plano dos dois meninos: a borracha passa de mão em mão como batata quente, pânico, a câmera gira em volta deles.

**Clipe 7 — PLOT TWIST**
1. Close nas mãos virando a folha da prova devagar (câmera acompanha a folha virando).
2. Corte seco com flash: o verso, em traço de lápis animado, mostra a mosca voando, a porta, o relógio, a lousa e a Dona Graça bufando com fumacinha de raiva, batendo o pezinho.
3. Reação: o menino e o Caio de boca aberta, o menino aponta para a folha; zoom rápido.

**Clipe 8 — Explicação e resolução**
1. Close no menino com cara de "entendi!", lampadinha de brilho, sorriso.
2. Ele esfrega a borracha no verso freneticamente; farelos voando.
3. Plano aberto com flashes rosa em sequência: a porta, o relógio, a lousa e a mosca reaparecem com *puf*; por último a Dona Graça pula da folha para a sala, de braços cruzados, óculos tortos.

**Clipe 9 — Vingança, CTA e loop**
1. A Dona Graça arruma os óculos, pega a borracha da mão dele com cara de deboche e apaga o nome dele na prova.
2. *Puf* rosa: a cadeira do menino fica vazia; insert do verso da folha com o menino desenhado a lápis, acenando em pânico.
3. Plano final igual ao gancho: sala, borracha rosa na mesa, cadeira vazia, dolly-in na borracha (emenda no replay). Sem fade, cauda de no máximo 0,5 s.

---

## Narração — `style` (R4)
Narrador brasileiro de histórias para Shorts, em português do Brasil, ritmo rápido e envolvente, voz sempre alta e clara, tom de comédia exagerado e debochado, com espanto cômico nos sumiços, pânico engraçado quando a diretora bate na janela e energia lá em cima na revelação e no final; nunca sussurrar.

Voz: `Fenrir`, modelo `gemini-3-8-flash-lite-voiceover`. Roteiro em `roteiro.txt` (9 parágrafos, 209 palavras, cerca de 70–75 s).

---

## Título do YouTube
- **Recomendado:** Peguei a BORRACHA ERRADA… e apaguei a professora ✏️😂 #roblox #shorts
- Alternativa 1: Essa BORRACHA apaga gente de verdade… e eu usei na prova 😱✏️ #roblox #shorts
- Alternativa 2: NUNCA use a BORRACHA da professora… ✏️😂 #roblox #shorts

## Texto da thumbnail (até 4 palavras)
**APAGUEI** A PROFESSORA
- Palavra mais forte: **APAGUEI** (amarelo, cerca de 1,5× maior); "A PROFESSORA" em branco; todas com contorno preto grosso.
- Imagem: close do menino em pânico (olhos arregalados, boca gritando) segurando a borracha rosa NÃO USE, com a cadeira vazia da professora e os óculos vermelhos caindo no ar ao fundo, *puf* de fumaça rosa. Nunca mostrar o verso da folha.

## Descrição (pronta para colar)
```
Eu peguei a borracha errada na escola… e apaguei a minha professora! ✏️😱

Uma borracha rosa com a etiqueta NÃO USE, uma prova de matemática e uma diretora batendo na janela. Assiste até o fim pra descobrir para onde foi a Dona Graça!

E você, teria coragem de usar essa borracha? Quem você apagaria? 👇

Deixa o like antes que ela apague você também! 👍
Se inscreve no canal… antes que virem a página. 🔔

#roblox #historiaroblox #shorts #robloxbrasil #comedia #humor #escola #animacao
```

Tags: roblox, historia roblox, historias em bloco, roblox brasil, shorts, roblox shorts, comedia, comedia roblox, humor, animacao 3d, historia engraçada, borracha, borracha magica, borracha errada, professora, escola, prova, sala de aula, apaguei a professora, plot twist, historia com plot twist, desenho animado, animação roblox, historinha, video engraçado, roblox animacao, historia de escola, diretora, comedia absurda, brookhaven
