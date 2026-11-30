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
