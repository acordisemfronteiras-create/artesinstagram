# Kit de Stories de domingo: frase de começo de semana (@tiagoassessorxp)

Pedido do Tiago em 28/11/2026: "todo domingo, final do dia, postar também alguma frase motivadora, para início de semana, organizando a semana, algo motivador sobre o futuro", publicado automaticamente.
Referência visual (exemplo enviado em 28/11/2026): `referencia_seneca_29-11.jpg`.

## Ideia
Um Stories por domingo à noite, para abrir a semana: uma frase curta sobre futuro, planejamento, constância, legado, disciplina ou família; uma reflexão de 2 linhas na voz do Tiago, ligando a frase à vida de quem tem empresa, fazenda ou patrimônio para cuidar; e 3 itens práticos "Para a semana" (organização, não finanças).

## Frase
- Só duas origens permitidas:
  1. Autor de domínio público com autoria verificada (obra publicada antes de 1929): Sêneca, Marco Aurélio, Epicteto, Cícero, Confúcio, Benjamin Franklin, Machado de Assis, Rui Barbosa, Goethe etc. Confirmar a autoria em fonte confiável (obra original, Wikiquote com referência de obra e capítulo, edição acadêmica). Muitas frases da internet têm autoria falsa: na dúvida, não use. Indicar a obra e, se traduzida por nós, "Tradução livre do ...".
  2. Frase autoral do Tiago (sem atribuição, campo "author" vazio).
- Nunca autores modernos com obra protegida, letras de música, slogans, pessoas vivas, políticos ou personalidades ligadas a partidos.
- Não repetir frase já publicada (ver `historico.md`).

## Compliance
- Nada de recomendação de investimento, produto, emissor, rentabilidade ou "hora de". Os itens "Para a semana" falam de organização, família, prioridades, tempo, revisão de metas pessoais.
- Sem política, sem religião, sem promessa de resultado.

## Visual
- 1080x1920, mesma paleta dos Stories de notícia (escuro + dourado #c9a45c, Fraunces + Inter). Frase em Fraunces itálico, uma palavra-chave em dourado (`<em>`).
- Ilustração SVG desenhada para a frase (ex.: veleiro e farol para "porto"; estrada ao amanhecer; árvore com raízes; escada; semente brotando; bússola; ponte), entre y≈380 e y≈790; abaixo de ~y=840, fundo #0a0a0a. Sem logos, marcas ou pessoas reais. Não repetir a ilustração da semana anterior.
- Zonas seguras: nada importante acima de y=230 nem abaixo de y=1745.
- Frase de até 4 linhas (ideal 2 ou 3); reflexão até 3 linhas; itens com até ~40 caracteres (uma linha).

## Como gerar
1. Script Python novo que gera `bg.svg` (exemplo: `exemplo_bg_veleiro_farol.py`).
2. `spec.json` (exemplo: `exemplo_spec_seneca.json`; formato no topo de `render_frase.py`).
3. `python3 _kit_frases/render_frase.py spec.json bg.svg saida.png`, conferir, depois JPG qualidade 94.

## Publicação
Automática no HubPost como STORY (sem legenda), agora + 3 min, todo domingo à noite. Se houver dúvida de autoria ou de compliance, trocar por uma frase autoral; se ainda houver dúvida, rascunho e pedir o OK do Tiago.

## Aprendizados
- 28/11/2026: kit criado; exemplo com Sêneca (Cartas a Lucílio, 71) enviado ao Tiago.
