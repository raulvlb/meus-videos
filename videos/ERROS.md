# Erros da rotina de Shorts

## 2026-11-25 — NUNCA apague a luz do PORÃO da vovó… 😱💡 (slug: a-luz-do-porao)

- **Etapa:** narração (R4). `flashloop_generate_voiceover` (gemini-3-8-flash-lite-voiceover, Fenrir) retornou `status: failed` / `upstream_error: Generation failed.` no job `voice_generation:f03db00a-3305-4bbb-8ee8-49461ad57a19`. A Flashloop devolveu os 1.094 créditos, então nada foi cobrado.
- Uma segunda chamada de geração foi bloqueada pela regra "nunca gerar a narração duas vezes para o mesmo vídeo", então o vídeo não foi produzido nesta execução.
- **O que já estava pronto (para reaproveitar na próxima execução):** gênero Terror/suspense (rotação depois de Drama), molde (a) (regra proibida + lugar concreto: a luz do porão da vó nunca apaga). Twist: o "monstro" do porão é um monstrinho peludo com medo do escuro; a luz nunca foi para prendê-lo, era a luz de noite dele (ele roubou todas as lâmpadas da casa para o ninho). Final em loop: a luz do porão apaga sozinha de novo, com olhos maiores na escada.
- **Roteiro (203 palavras, 9 parágrafos):**

```
Eu apaguei a luz do porão da minha vó… e alguma coisa subiu a escada! Lá, a regra é uma só: a luz do porão nunca apaga.

O interruptor tem uma fita escrita nunca. A lâmpada vive quente, zumbindo. E a vovó troca ela toda semana… sem nunca queimar.

Naquela noite, o zumbido não me deixava dormir. Eu desci e apertei o interruptor. Tudo ficou escuro. E lá embaixo… alguma coisa suspirou.

Um degrau rangeu. Depois outro. Eu me escondi no cobertor. A maçaneta girou… e dedos compridos tatearam a parede, procurando alguma coisa.

De manhã, não sobrou uma lâmpada na casa. Nem a do meu abajur. Só pegadinhas de poeira descendo pro porão. Pra que ele queria tanta luz?

A vovó ficou pálida e desceu comigo, de lanterna. No fundo do porão, uma luz piscava… e alguma coisa tremia embaixo dela.

Era um monstrinho peludo, abraçado em todas as lâmpadas da casa. A luz do porão nunca foi pra prender ele… ele tem medo do escuro!

Eu dei o meu abajur pra ele. Deixa o like pra ele nunca ficar no escuro… e segue o canal antes que o seu porão apague.

Mas hoje… a luz do porão apagou de novo. E não fui eu.
```

- **Sugestão:** a próxima execução pode usar este roteiro. Se a falha da Flashloop se repetir, vale permitir uma nova tentativa quando o job anterior falhou e os créditos foram devolvidos.

## 2026-11-30 — Todas as CHAVES da cidade apareceram na minha janela…🔑😱 (slug: chaves-da-cidade)

- **Etapa:** envio privado ao YouTube (etapa 6b). O vídeo foi produzido e está no repositório (`videos/2026-11-30-0807-chaves-da-cidade/`).
- A conta @historiasembloco está conectada no vidIQ com `canPublish: true`.
- `vidiq_video_upload` com `localFile` foi recusado duas vezes com: "Cowork's sandbox cannot reach vidIQ storage. Use vidiq_file_upload (the upload picker) or a public video URL". O ambiente da rotina não alcança o armazenamento do vidIQ, e não há URL pública do MP4 (o repositório é privado). Uma tentativa de gerar URL pública pela Flashloop foi bloqueada pelas permissões da sessão, então não insisti.
- **Nada foi enviado ao YouTube:** nenhum rascunho criado, nenhum vídeo público, não listado ou agendado.
- **Para resolver:** subir o `chaves-da-cidade.mp4` manualmente no YouTube Studio (como privado) usando título, descrição e tags do `info.md`; ou liberar nas próximas rotinas uma forma de URL pública do MP4 (ex.: link do Google Drive "qualquer pessoa com o link") para o `vidiq_video_upload` usar `url`.
- **Resolvido em 30/11/2026:** o MP4 foi importado no vidIQ pelo link raw do GitHub (repositório deixado público temporariamente) e enviado como privado: https://www.youtube.com/watch?v=h0cCphHzfxM

## 2026-11-30 — Meu vizinho ROUBA o meu cachorro toda noite… 🐶😱 (slug: vizinho-rouba-cachorro)

- **Etapa:** envio privado ao YouTube (etapa 6). O vídeo foi produzido e está no repositório (`videos/2026-11-30-1845-vizinho-rouba-cachorro/`).
- O MP4 foi importado no vidIQ pelo link raw (uploadId `9e4e115d-1a4e-4b81-bba0-71c21a8c3cfc`) e o rascunho foi criado como **privado** (postId `6fcd3ee6-a16a-488a-a564-a8e642693745`, publicationId `88b860d2-359d-438b-9666-9c9b3ac1b25d`), mas `vidiq_social_post_publish` recusou: **os 3 envios grátis ao YouTube de hoje já foram usados** (chaves-da-cidade, pipa-do-vizinho e caixinha-da-vovo). O limite zera às 05:00 de Brasília de 01/12/2026 (08:00 UTC).
- **Nada foi enviado ao YouTube** — nenhum vídeo público, não listado ou agendado. O rascunho privado continua salvo no vidIQ; o vidIQ não publica sozinho quando o limite zera.
- **Para resolver:** depois das 05:00 de Brasília, publicar esse rascunho (`vidiq_social_post_publish` com o postId acima) ou subir o `vizinho-rouba-cachorro.mp4` manualmente no YouTube Studio como privado, com título, descrição, tags e `thumb-vertical.jpg` do `info.md`. Thumbnail não aplicada (o vidIQ também estava sem créditos).
- **Sugestão:** com o plano grátis do vidIQ (3 envios/dia), 4 rotinas por dia sempre deixam uma de fora; vale reduzir para 3 execuções diárias ou fazer o upgrade do vidIQ.

## 2026-11-30 — Peguei o ÔNIBUS ERRADO… e todos tinham a minha cara 🚌😱 (slug: onibus-errado)

- **Etapa:** envio privado ao YouTube (etapa 6). O vídeo foi produzido e está no repositório (`videos/2026-11-30-2149-onibus-errado/`).
- O MP4 foi importado no vidIQ pelo link raw (uploadId `3895f8c6-4956-4737-a1c9-5f51d59a7eba`) e o rascunho foi criado como **privado** (postId `5caa7317-2475-4653-85e2-c89bfb8c94a0`, publicationId `c99dea50-d8cf-43de-a79c-c30070721fb0`), mas `vidiq_social_post_publish` recusou: **os 3 envios grátis ao YouTube de hoje já foram usados**. O limite zera às 05:00 de Brasília de 01/12/2026 (08:00 UTC).
- **Nada foi enviado ao YouTube** — nenhum vídeo público, não listado ou agendado. O rascunho privado continua salvo no vidIQ (o vidIQ não publica sozinho no reset). Thumbnail não aplicada (depende do vídeo existir no YouTube).
- **Para resolver:** depois das 05:00 de Brasília, publicar esse rascunho (`vidiq_social_post_publish` com o postId acima) — junto com o rascunho pendente de `vizinho-rouba-cachorro`, isso usa 2 dos 3 envios de 01/12 — ou subir o `onibus-errado.mp4` manualmente no Studio como privado, com título, descrição, tags e `thumb-vertical.jpg` do `info.md`.
- **Sugestão:** com 4–5 rotinas por dia e 3 envios grátis no vidIQ, os vídeos da noite sempre ficam de fora; vale reduzir as execuções ou fazer o upgrade do vidIQ.

## 2026-12-03 — Minha mãe lê o MESMO livro… e a história sempre muda 📖😱 (slug: o-livro-da-mamae)

- **Etapa:** envio privado ao YouTube (R7). O vídeo foi produzido e está no repositório (`videos/2026-12-03-1909-o-livro-da-mamae/`, 84,9 s).
- O MP4 foi importado no vidIQ pelo link raw (uploadId `369a973b-0945-4ce7-a445-2c45d6bf6438`) e o rascunho foi criado como **privado** (postId `bee46b37-95fe-4921-a4f1-df4e9fc458c2`, publicationId `3ef57c00-6685-47f2-aa03-be43f81b8760`, revisão `f7be107d`), mas `vidiq_social_post_publish` recusou: **os 3 envios grátis ao YouTube de hoje já foram usados**. O limite zera à meia-noite do Pacífico (2026-12-04 08:00 UTC, 05:00 de Brasília).
- **Nada foi enviado ao YouTube** — nenhum vídeo público, não listado ou agendado. O rascunho privado continua salvo no vidIQ (ele não publica sozinho no reset). Thumbnail não aplicada.
- **Para resolver:** depois das 05:00 de Brasília de 04/12, publicar o rascunho (`vidiq_social_post_publish` com o postId acima) e aplicar `thumb-vertical.jpg` (5 créditos), ou subir o MP4 manualmente no Studio como privado com título, descrição e tags do `info.md`.
- **Sugestão:** com o plano grátis (3 envios/dia), rotinas extras no mesmo dia sempre ficam sem envio; vale reduzir as execuções ou fazer upgrade do vidIQ.

## 2026-12-03 — Tem um homem em TODAS as fitas da minha família… 📼😱 (slug: fitas-do-vovo)

- **Etapa:** envio privado ao YouTube (R7). O vídeo foi produzido e está no repositório (`videos/2026-12-03-2214-fitas-do-vovo/`, 84,8 s).
- O MP4 foi importado no vidIQ pelo link raw (uploadId `b9aaf7e6-f1d5-4479-bad0-6ebb8018559e`) e o rascunho foi criado como **privado** (postId `6497ad73-2690-4bf5-85ae-42926895238d`, publicationId `1e6c6dbf-7d1d-45d1-9b1e-4f491b23dfe6`, revisão `be3453ed`), mas `vidiq_social_post_publish` recusou: **os 3 envios grátis ao YouTube de hoje já foram usados**. O limite zera à meia-noite do Pacífico (2026-12-04 08:00 UTC, 05:00 de Brasília).
- **Nada foi enviado ao YouTube** — nenhum vídeo público, não listado ou agendado. O rascunho privado continua salvo no vidIQ (ele não publica sozinho no reset). Thumbnail não aplicada.
- **Para resolver:** depois das 05:00 de Brasília de 04/12, publicar os rascunhos pendentes (`vidiq_social_post_publish`; este e o de `o-livro-da-mamae` usam 2 dos 3 envios) e aplicar `thumb-vertical.jpg` (5 créditos), ou subir os MP4 manualmente no Studio como privados.
- **Sugestão:** com o plano grátis (3 envios/dia), rotinas extras no mesmo dia sempre ficam sem envio; vale reduzir as execuções ou fazer upgrade do vidIQ.

## 2026-12-04 — Nunca tire o pé do COBERTOR da vovó… 😱🛏️ (slug: cobertor-da-vovo)

- **Etapa:** envio privado ao YouTube (R7). O vídeo foi produzido e está no repositório (`videos/2026-12-04-1905-cobertor-da-vovo/`, 73,3 s).
- O MP4 foi importado no vidIQ pelo link raw (uploadId `6b96101a-03f9-4d8a-8b8e-cfdb2edf565b`) e o rascunho foi criado como **privado** (postId `71a1a466-ee82-4578-b827-1c4f991e139a`, publicationId `249ec150-8dbb-42bf-886f-c49577923fdc`, revisão `e4f6274b`), mas `vidiq_social_post_publish` recusou: os 3 envios grátis de hoje já foram usados (zera à meia-noite do Pacífico, 05/12 08:00 UTC = 05h de Brasília).
- **Nada foi enviado ao YouTube** — nenhum vídeo público, não listado ou agendado. Thumbnail não aplicada.
- **Para resolver:** depois das 05:00 de Brasília de 05/12, publicar o rascunho (`vidiq_social_post_publish`) e aplicar `thumb-vertical.jpg` (5 créditos), ou subir o MP4 manualmente no Studio como privado.
- **Sugestão:** com 3 envios grátis/dia, a 4ª rotina do dia sempre fica sem envio; reduzir para 3 execuções diárias ou fazer upgrade do vidIQ.

## 2026-12-04 — Meu melhor amigo virou VELHINHO… numa noite só 😢🌳 (slug: casa-da-arvore)

- **Etapa:** envio privado ao YouTube (R7). O vídeo foi produzido e está no repositório (`videos/2026-12-04-2204-casa-da-arvore/`, 73,7 s).
- Importado no vidIQ (uploadId `43816a06-25f3-48d9-a0b9-da9e9392e128`) e rascunho **privado** criado (postId `d1677b29-484f-4011-a8ee-ad53c9108cb4`, publicationId `f7167fb0-d59f-4e8b-ae7a-d2ba4180a4c4`, revisão `c518a412`), mas `vidiq_social_post_publish` recusou: os 3 envios grátis de hoje já foram usados (zera 05/12 08:00 UTC = 05h de Brasília).
- **Nada foi enviado ao YouTube** — nenhum vídeo público, não listado ou agendado. Thumbnail não aplicada.
- **Para resolver:** depois das 05:00 de Brasília de 05/12, publicar o rascunho (`vidiq_social_post_publish`) e aplicar `thumb-vertical.jpg` (5 créditos), ou subir o MP4 manualmente no Studio como privado.
- **Sugestão:** o plano grátis permite 3 envios/dia; rotinas extras no mesmo dia ficam sem envio. Reduzir para 3 execuções diárias ou fazer upgrade do vidIQ.

## 2026-12-05 — Olhei pela LUPA do vovô… e a formiga virou um ônibus 🐜😱 (slug: lupa-do-vovo)

- **Etapa:** envio privado ao YouTube (R7). O vídeo foi produzido e está no repositório (`videos/2026-12-05-1912-lupa-do-vovo/`, 77,0 s).
- Importado no vidIQ (uploadId `b4261aa8-981a-4635-b05a-8c84ed59ef99`) e rascunho **privado** criado (postId `607f1611-c3db-412f-ab83-c993ece87d23`, publicationId `7cf017d5-b78c-4b1f-a864-5d084c47417b`, revisão `17aeb99e`), mas `vidiq_social_post_publish` recusou: os 3 envios grátis de hoje já foram usados (zera à meia-noite do Pacífico = 05:00 de Brasília, 06/12).
- **Nada foi enviado ao YouTube** — nenhum vídeo público, não listado ou agendado. Thumbnail não aplicada.
- **Para resolver:** depois das 05:00 de Brasília de 06/12, publicar o rascunho (`vidiq_social_post_publish`) e aplicar `thumb-vertical.jpg` (5 créditos), ou subir o MP4 manualmente no Studio como privado.
- **Sugestão:** limitar a 3 execuções por dia ou fazer upgrade do vidIQ.

## 2026-12-05 — O trem fantasma PAROU no escuro… e os bonecos se mexeram 😱 (slug: trem-fantasma)

- **Etapa:** envio privado ao YouTube (R7). O vídeo foi produzido e está no repositório (`videos/2026-12-05-2212-trem-fantasma/`, 82,2 s).
- Importado no vidIQ (uploadId `a7ae8e22-8cd8-4abf-9644-50f39d96ca90`) e rascunho **privado** criado (postId `2d8cc1fe-a2cf-4558-9a15-16eacb30321f`, publicationId `94280423-80ae-47b0-8741-3e106740c281`, revisão `a721892e`), mas `vidiq_social_post_publish` recusou: os 3 envios grátis de hoje já foram usados (zera 2026-12-06 08:00 UTC = 05:00 de Brasília).
- **Nada foi enviado ao YouTube** — nenhum vídeo público, não listado ou agendado. Thumbnail não aplicada.
- **Para resolver:** depois das 05:00 de Brasília de 06/12, publicar o rascunho (`vidiq_social_post_publish`) e aplicar `thumb-vertical.jpg` (5 créditos), ou subir o MP4 manualmente no Studio como privado. Há outros rascunhos pendentes (ver entradas acima).
- **Sugestão:** limitar a 3 execuções por dia ou fazer upgrade do vidIQ.

## 2026-12-06 — Peguei o CADERNO errado… (slug: caderno-da-livia)

- **Etapa:** thumbnail (R7 passo 7). Vídeo enviado como **privado** com sucesso: https://www.youtube.com/watch?v=E6VThWgDXzM
- `vidiq_update_video_thumbnail` recusou: sem créditos vidIQ. Capa não aplicada; subir `thumb-vertical.jpg` manualmente no Studio.

## 2026-12-06 — Olhei pelo BINÓCULO do vovô… e uma coisa acenou (slug: binoculo-do-vovo)

- **Etapa:** thumbnail (R7 passo 7). Vídeo enviado como **privado** com sucesso: https://www.youtube.com/watch?v=6gTEnx-oiRk
- `vidiq_update_video_thumbnail` recusou: sem créditos vidIQ. Capa não aplicada; subir `thumb-vertical.jpg` manualmente no Studio.

## 2026-12-06 — Alguém pôs BIGODE em todos os retratos da cidade… (slug: bigode-do-barbeiro)

- **Etapa:** envio privado ao YouTube (R7 passo 6). Vídeo produzido e no repositório (`videos/2026-12-06-2216-bigode-do-barbeiro/`, 86,8 s).
- Importado no vidIQ (uploadId `a73346ec-8bc4-43bd-ba06-b9d92dd4d85c`) e rascunho **privado** criado (postId `4e8b95bf-9f69-41c9-80ed-009d4fac9584`, publicationId `48883eff-ccb5-4cdc-9c37-7e6659b095f0`, revisão `1d6cb33b`), mas `vidiq_social_post_publish` recusou: os 3 envios grátis do dia já foram usados (zera 2026-12-07 08:00 UTC = 05:00 de Brasília).
- **Nada foi enviado ao YouTube.** Thumbnail não aplicada.
- **Para resolver:** depois das 05:00 de Brasília de 07/12, publicar o rascunho (privado) e aplicar `thumb-vertical.jpg`, ou subir o MP4 manualmente no Studio como privado.

## 2026-12-06 — Eu CORRI na ponte do relógio… e ela desabou (slug: ponte-do-relogio)

- **Etapa:** envio privado ao YouTube (R7 passo 6). Vídeo produzido e no repositório (`videos/2026-12-06-2150-ponte-do-relogio/`, 82,0 s).
- Importado no vidIQ (uploadId `48675079-7669-460b-b7ad-bd5d07d02bb3`) e rascunho **privado** criado (postId `60db56fd-3ee0-4fee-99a0-dd6941c0ed71`, publicationId `4f3f0457-2db7-42c4-a9d9-bb1fa1f0116a`, revisão `84e5aab0`), mas `vidiq_social_post_publish` recusou: os 3 envios grátis do dia já foram usados (zera 2026-12-07 08:00 UTC = 05:00 de Brasília).
- **Nada foi enviado ao YouTube.** Thumbnail não aplicada.
- **Para resolver:** depois das 05:00 de Brasília de 07/12, publicar o rascunho (privado) e aplicar `thumb-vertical.jpg`, ou subir o MP4 manualmente no Studio como privado. Há também o rascunho pendente do vídeo bigode-do-barbeiro (postId 4e8b95bf-9f69-41c9-80ed-009d4fac9584): só 3 envios por dia no plano gratuito.

## 2026-12-07 — A ESTÁTUA da praça apareceu no meu quintal… (slug: estatua-da-praca)

- **Etapa:** envio agendado ao YouTube (passo 6). Vídeo produzido e no repositório (`videos/2026-12-07-1747-estatua-da-praca/`, 83,1 s).
- Importado no vidIQ (uploadId `4f340b32-8e23-4d81-a322-2e3f43f21c1f`), capa enviada (imageId `b098eafb-ec1a-403f-bc56-cdea90a1baa4`) e rascunho criado com público + publishAt 2026-12-07T20:00:00-03:00 (postId `87654268-4038-48e1-8e49-9b83063e7fde`, publicationId `71604da0-dd2d-4312-b2ef-74e7fda30d57`, revisão `2727b549`), mas `vidiq_social_post_publish` recusou: os 3 envios grátis do dia ao YouTube já foram usados (zera 2026-12-08 08:00 UTC = 05:00 de Brasília).
- **Nada foi enviado ao YouTube.** O vidIQ não publica o rascunho sozinho na virada.
- **Para resolver:** depois das 05:00 de Brasília de 08/12, mudar o publishAt do rascunho para um horário livre da lista (ex.: 08/12 11:00, se a rotina das 8h não o ocupar) com `vidiq_social_post_draft_update` e publicar; ou subir o MP4 manualmente no Studio agendado. Observação: hoje já são 5 execuções e só 3 envios grátis por dia — a última execução do dia vai sempre bater no limite, a não ser com upgrade do vidIQ.

## 2026-12-08 — O PRESÉPIO ganhou um bonequinho… com a minha cara (slug: presepio-da-vovo)

- **Etapa:** envio agendado ao YouTube (passo 6). Vídeo produzido e no repositório (`videos/2026-12-08-1541-presepio-da-vovo/`, 73,9 s).
- Importado no vidIQ (uploadId `a8213ad0-bcf0-438c-b4e5-e359d9d2eca9`), capa enviada (imageId `759625e2-247c-4b45-b56f-1c0701fcf5c7`) e rascunho criado com público + publishAt 2026-12-08T18:00:00-03:00 (postId `6c0e695f-d0e7-430a-842e-9b74fd936b43`, publicationId `bc2063e8-75ad-441e-ae75-1d0aef657c85`, revisão `786b08a4`), mas `vidiq_social_post_publish` recusou: os 3 envios grátis do dia ao YouTube já foram usados (pause-do-papai, relogio-da-vovo, gps-do-papai). Zera 2026-12-09 08:00 UTC = 05:00 de Brasília.
- **Nada foi enviado ao YouTube.** O rascunho fica salvo, mas o vidIQ não o publica sozinho na virada.
- **Para resolver:** depois das 05:00 de Brasília de 09/12, mudar o publishAt do rascunho para um horário livre da lista com `vidiq_social_post_draft_update` e publicar; ou subir o MP4 manualmente no Studio agendado (capa: `thumb-vertical.jpg`). Com 5 execuções por dia e 3 envios grátis, as rotinas das 15h e 17h vão sempre bater no limite sem upgrade do vidIQ.

## 2026-12-08 — O CACHECOL da vovó já dá volta na cidade… e alguém puxa (slug: cachecol-da-vovo)

- **Etapa:** envio agendado ao YouTube (passo 6). Vídeo produzido e no repositório (`videos/2026-12-08-1742-cachecol-da-vovo/`, 77,9 s).
- Importado no vidIQ (uploadId `3424dec2-86b8-4ecd-97f7-e54e9bd99848`), capa enviada (imageId `2cae2df4-3d50-4dac-ba66-30bbb00971e0`) e rascunho criado com público + publishAt 2026-12-08T20:00:00-03:00 (postId `e7a740e4-0fb2-42cf-babe-18d36d44475e`, publicationId `cbe70e2b-9464-44f9-91d8-7754e10ee7bf`, revisão `041d371a`), mas `vidiq_social_post_publish` recusou: os 3 envios grátis do dia ao YouTube já foram usados. Zera 2026-12-09 08:00 UTC = 05:00 de Brasília.
- **Nada foi enviado ao YouTube.** O rascunho fica salvo, mas o vidIQ não o publica sozinho na virada.
- **Para resolver:** depois das 05:00 de Brasília de 09/12, mudar o publishAt do rascunho para um horário livre da lista com `vidiq_social_post_draft_update` e publicar; ou subir o MP4 manualmente no Studio agendado (capa: `thumb-vertical.jpg`). Já há outros rascunhos pendentes (presepio-da-vovo) disputando os 3 envios de 09/12.
