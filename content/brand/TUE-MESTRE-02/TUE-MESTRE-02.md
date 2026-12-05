# TUE-MESTRE-02 — PADRÃO VISUAL ATIVO (aprovado pelo proprietário em 05/12/2026)

**Substitui a direção visual do TUE-MESTRE-01** (papel claro, pincelada amarela tremida, faixa branca). Regras editoriais, de publicação, Stories, selo de IA e aprovação do TUE-MESTRE-01 continuam valendo.

![Capa-modelo](REFERENCIA-CAPA-TUE-MESTRE-02.jpg)

## 1. Capa-modelo = post único e thumb geral
`REFERENCIA-CAPA-TUE-MESTRE-02.jpg` é o modelo de **toda capa de carrossel, todo post único e toda thumb** (Reels, YouTube, vídeos).

- **Imagem em tela cheia** (full-bleed, `object-fit: cover`), sem faixa branca/creme, sem bordas.
- **Lúmino grande** à direita, ocupando metade da tela ou mais (imagem ampliada, rosto e lupa até o centro). Gerado no Canva com o prompt-modelo do Lúmino (abaixo) e a referência `../lumino-original.png`.
- **Texto ocupa o lado esquerdo inteiro**, de cima até a caixa de resposta. Nada de espaço vazio.
- Manchete: Barlow Condensed 800, caixa alta, ~235 px (em 2160×2700), creme `#fff7ea`; parte de impacto em **vermelho `#ff3d3d`**.
- Subtítulo: Barlow Condensed 600, ~104 px, creme.
- Caixa de resposta: fundo `#151210`, borda amarela translúcida, ícone de lâmpada amarelo, linha de destaque em amarelo `#ffd23f`.
- Sombreamento: gradiente escuro quente da esquerda (`rgba(22,11,4,.86)` → 0 em ~72%) + gradiente no rodapé.
- Post único/thumb: sem pontos e sem "ARRASTE".

## 2. Lâminas internas = liberdade criativa
- **Sem obrigação do Lúmino.** Cada lâmina tem uma **cena própria do assunto** (lugar, objeto, época), gerada para a ideia daquela lâmina. Nunca repetir cenário.
- Pedir no prompt: *"left third of the frame dark and open for text, main subject on the right, dark moody cinematic lighting, warm amber tones, 4:5/9:16 vertical"*.
- Texto cobre o lado aberto (esquerda): manchete ~200 px, subtítulo ~88 px, caixa de resposta quando houver.
- As cenas precisam **fazer sentido juntas**: mesma paleta quente/escura, mesma luz, mesma tipografia. Aconchegante e coeso, nada de cores aleatórias.
- Exemplo aprovado: `exemplo-carrossel-natal/` (Evangelho à luz de velas → catacumba com o peixe → calendário romano → templo com sol de inverno → ceia de Natal).

## 3. Amarelo (destaque)
- **Aprovado:** etiqueta amarela `#ffd23f` com **cantos arredondados (14 px)**, texto escuro `#1a120c` em 700, leve sombra. Uma expressão-chave por lâmina, sem quebrar linha.
- **Proibido:** pincelada amarela tremida atrás de letras; grifo retangular cru.
- Cores do sistema: preto/marrom escuro · creme · vermelho `#ff3d3d` · amarelo `#ffd23f`.

## 4. Rodapé de carrossel
Pontos pequenos (ativo amarelo `#ffc51a`, demais brancos translúcidos), seta fina e `ARRASTE PARA O LADO →` pequeno e espaçado, centralizado, em branco. Na última lâmina: só os pontos e `@TEMUMAEXPLICACAO`.

## 5. Produção
1. Gerar cenas no Canva (generate-image → create-design só com a imagem em página inteira → export JPG 2160 px, qualidade pro). Capa com o Lúmino: usar só `lumino-original.png` como referência (a imagem-mestre antiga aciona filtro).
2. Editar a lista `S` em `template/gerar_laminas.py` (imagem, linhas creme `w`, linhas vermelhas `r`, `sub` com `<span class="hl">`, `call` opcional; capa com `fs=235, sw=1000, z=1`).
3. `FONTS=<pasta @fontsource> python3 gerar_laminas.py` e `node shot.mjs slideN.html saida-N.jpg` (2160×2700) → reduzir para 1080×1350.
4. Conferir folha de contato no tamanho do celular: texto cobrindo o lado aberto, nada cortado, nenhum espaço vazio.
5. Empacotar e aprovar pelo fluxo do TUE-MESTRE-01 (sem publicar/agendar sem autorização).

### Prompt-modelo do Lúmino (capa)
Subject: Lúmino, a small floating legless detective robot. His head is a vintage glass lantern housing a glowing warm incandescent bulb inside. He wears round glasses over expressive neon cyan LED eyes, with no mouth, conveying emotion solely through hand gestures, eye shapes, and bulb brightness. He wears a khaki detective trench coat.
Action / Scene: [cena do tema; Lúmino à direita, lado esquerdo livre para texto].
Style & Format: Flat 2D vector animation style, dark moody aesthetic, thick clean black outlines, atmospheric high-contrast lighting with deep shadows and glowing cyan and amber accents, vertical.
Negative: legs, feet, walking, mouth, lips, human face, human skin, 3D render, CGI, photorealistic, anime, chibi, watercolor, sketch, blurry, low quality, bright sunny background, pastel colors, thin outlines, distorted hands, extra fingers, text, watermark, horizontal.
