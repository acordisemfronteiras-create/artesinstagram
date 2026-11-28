# Kit de Stories de domingo: frase de começo de semana (@tiagoassessorxp)

Pedido do Tiago em 28/11/2026: "todo domingo, final do dia, postar também alguma frase motivadora, para início de semana, organizando a semana, algo motivador sobre o futuro", publicado automaticamente.
Referência visual (exemplo enviado em 28/11/2026): `referencia_seneca_29-11.jpg`.

## Ideia
Um Stories por domingo à noite, para abrir a semana, com SÓ duas coisas (padrão aprovado pelo Tiago em 28/11/2026): uma frase curta sobre futuro, planejamento, constância, legado, disciplina ou família; e uma "Pergunta da semana" ao seguidor, ligando a frase ao planejamento do próximo ano (objetivos, planejamento financeiro, família, empresa). Sem reflexão, sem lista "Para a semana", sem nome do autor.

## Frase
- Só duas origens permitidas:
  1. Autor de domínio público com autoria verificada (obra publicada antes de 1929): Sêneca, Marco Aurélio, Epicteto, Cícero, Confúcio, Benjamin Franklin, Machado de Assis, Rui Barbosa, Goethe etc. Confirmar a autoria em fonte confiável (obra original, Wikiquote com referência de obra e capítulo, edição acadêmica). Muitas frases da internet têm autoria falsa: na dúvida, não use. NÃO mostrar o nome do autor na arte (pedido do Tiago em 28/11/2026); registrar autor e obra só no historico.md.
  2. Frase autoral do Tiago (sem atribuição, campo "author" vazio).
- Nunca autores modernos com obra protegida, letras de música, slogans, pessoas vivas, políticos ou personalidades ligadas a partidos.
- Não repetir frase já publicada (ver `historico.md`).

## Pergunta da semana
- Uma pergunta curta (até 2 linhas na arte), que faça a pessoa pensar no próprio planejamento: objetivos do próximo ano, se o planejamento financeiro acompanha esses objetivos, proteção da família, sucessão, caixa da empresa, safra. Variar a cada semana; sem oferecer produto e sem prometer resultado. Ex.: "Você já definiu seus objetivos para 2027? Seu planejamento financeiro está pronto para eles?"

## Compliance
- Nada de recomendação de investimento, produto, emissor, rentabilidade ou "hora de". Os itens "Para a semana" falam de organização, família, prioridades, tempo, revisão de metas pessoais.
- Sem política, sem religião, sem promessa de resultado.

## Visual
- 1080x1920, mesma paleta dos Stories de notícia (escuro + dourado #c9a45c, Fraunces + Inter). Frase em Fraunces itálico, uma palavra-chave em dourado (`<em>`).
- Ilustração SVG desenhada para a frase (ex.: veleiro e farol para "porto"; estrada ao amanhecer; árvore com raízes; escada; semente brotando; bússola; ponte), entre y≈380 e y≈850; abaixo de ~y=900, fundo #0a0a0a. Sem logos, marcas ou pessoas reais. Não repetir a ilustração da semana anterior.
- Zonas seguras: nada importante acima de y=230 nem abaixo de y=1745.
- Frase de até 3 linhas (no tamanho grande do layout "solo"); pergunta de até 3 linhas. Campos sub e items ficam vazios.

## Como gerar
1. Script Python novo que gera `bg.svg` (exemplo: `exemplo_bg_veleiro_farol.py`).
2. `spec.json` (exemplo: `exemplo_spec_seneca.json`; formato no topo de `render_frase.py`).
3. `python3 _kit_frases/render_frase.py spec.json bg.svg saida.png`, conferir, depois JPG qualidade 94.

## Publicação
SEMPRE com aprovação do Tiago (decisão de 28/11/2026): a tarefa de domingo gera a arte, sobe como RASCUNHO no HubPost (STORY, sem legenda) e manda para ele. Só agenda (agora + 3 min) depois do OK dele por escrito na sessão.

## Aprendizados
- 28/11/2026: kit criado; exemplo com Sêneca (Cartas a Lucílio, 71) enviado ao Tiago. Ele gostou e pediu: tirar o nome do autor da arte e incluir uma pergunta embaixo sobre planejamento para 2027 (objetivos do ano, planejamento financeiro). Depois pediu para deixar só a frase e a pergunta (tirar reflexão e "Para a semana") e para sempre aprovar antes de postar.
