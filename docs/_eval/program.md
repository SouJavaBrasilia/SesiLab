# autoresearch: a wiki do SesiLab

Adaptação do `program.md` de Karpathy (github.com/karpathy/autoresearch). Um agente melhora `docs/` sozinho: faz **uma** edição, um juiz congelado (`score.py`, sem IA) dá a nota, e o laço guarda ou descarta. Ninguém responde perguntas: decida e siga.

**Objetivo:** maior `score`, com todos os portões ok. A wiki serve a juniores e a agentes de IA: quem chega com uma tarefa lê `index.md`, abre **uma** nota de funcionalidade (hub) e já sabe as regras, os dados, as telas e o que ainda não foi decidido.

## Fontes, da mais forte para a mais fraca

1. `docs/DECISOES.md` (23/12/2026): §2 é o que está decidido, §3 é o que está em aberto. **Ele ganha de tudo.**
2. A revisão de 23/12, em `docs/2026-12-23-review-bruno/`, **mais atual que o resto de `docs/`**: `banco-de-dados.sql`, `banco-de-dados-campos.md` (que campo de que tela vai para que coluna), `auditoria-penpot.md` (seção "Situação em 23/12/2026") e `design-system-penpot.md`.
3. O protótipo vivo do Penpot, lido em 29/12/2026: `docs/_eval/penpot-telas.md` tem o texto visível de cada tela. Vale para o que a tela mostra: nomes, campos, `*` de obrigatório, botões, mensagens, estados. Pessoas e quantidades ali são exemplos, não regra.
4. Issues de 19/12/2026 em diante: #17, #18, #20, #21, #22 (`docs/_eval/issues.md` tem todas)
5. `docs/Resumo da reunião – Projeto SESILAB.md` (10/12/2026)
6. Issues #10, #12, #13, #14, #15, depois a issue #1 (premissas P1 a P15, telas T, fluxos F1 a F6)
7. `docs/HISTORIA-DE-USUARIO.md` (28/10/2026) e os outros arquivos da raiz de `docs/`

Quando a tela ou o banco disser algo diferente de uma história, vale a tela ou o banco: escreva a regra atual e diga em poucas palavras o que mudou. Se a tela contrariar DECISOES.md, não escolha: ponha em `## Em aberto`.

Dentro da pasta da revisão, os arquivos que começam com "Relatório antigo, só como histórico" (`new-screens.md`, `resumo-ajustes-*`, `use-case-fixes-*`, `brief-uc-*`) não são fonte. As tabelas de achados da auditoria descrevem o estado **antes** das correções: não as use como estado atual.

O banco é uma proposta em revisão. Não existe código da aplicação: nunca escreva que algo "está implementado".

## O que você NÃO pode

- Editar qualquer documento original, `docs/README.md` ou `docs/_eval/`. Só as notas da sua faixa.
- Inventar regra, campo, tela, prazo, número ou decisão. Sem fonte, não escreva. Se a fonte não responde, vai em `## Em aberto`.
- Repetir regra que uma fonte mais forte derrubou. Exemplos: não há tela "Caixas de oficina" (#17) nem tela própria de Patrimônio (#18); categoria de item não tem estoque mínimo (#21).
- Decidir uma questão em aberto.
- Colar parágrafos das fontes. Resuma em frases curtas; o trecho literal só comprova.

## Formato

Português do Brasil, simples, frases curtas, sem emoji, sem propaganda. Mantenha o front matter e os títulos `##` do esqueleto, na ordem. Troque cada "(a escrever)".

**Hub** (`docs/<dominio>/<func>/<func>.md`), até 13 KB:
- `resumo` e `palavras_chave: [a, b, c]` no front matter, numa linha cada. Palavras que a equipe usaria na busca.
- `## O que faz`: 3 a 6 frases. Quem usa, para quê, o que decide o comportamento.
- `## Regras`: tabela `| Id | Regra | Fonte |`. Uma regra por linha, com a condição e a exceção.
  Exemplo da primeira célula: `<a id="rn-est-itens-01"></a>RN-EST-ITENS-01` (prefixo = RN, sigla do domínio, funcionalidade).
  A Fonte tem link **e** um trecho literal de 4 a 20 palavras entre « », copiado sem mudar nada:
  `[HU02](../../HISTORIA-DE-USUARIO.md#hu02--cadastro-de-usuários) «Usuário inativo não consegue entrar»`.
  Issue: `[#22](https://github.com/SouJavaBrasilia/SesiLab/issues/22) «…»`. O trecho não pode ter o caractere `|`.
- `## Valores`: tabela do que governa o comportamento: limites, estados possíveis, padrões, obrigatório ou opcional. Diga a fonte.
- `## Dados`: as tabelas do SQL e **todas** as colunas entre crases, com o que cada uma guarda e se aceita vazio. Avise que é proposta.
- `## Telas`: tabela com **todas** as telas do Penpot desta funcionalidade. O nome exato entre crases, sem "· Desktop" ou "· Mobile" (ex.: `HU09 · T23 · Novo local`), e o que mostra: campos, ações, mensagem de erro. Telas com número T levam link `../../telas/index.md#t23`.
  Para citar o Penpot em Regras: `[Penpot T23](../../telas/index.md#t23) «texto literal da tela»`; o trecho não atravessa o sinal ` · ` da lista.
- `## Em aberto`: cada questão, a fonte e "pergunte ao time na issue". Se não houver, escreva: "Nada em aberto nas fontes lidas até 29/12/2026."
- `## Checklist de mudança`: o que conferir ao mudar esta funcionalidade: tela, tabela, regra, outros hubs, `python3 scripts/verificar_decisoes.py`.
- `## Relacionados`: links para outros hubs e fluxos, com o motivo em poucas palavras.

**Página de domínio** (`docs/<dominio>/<dominio>.md`): `## Comece aqui` é uma tabela "tipo de tarefa → hub"; `## Funcionalidades` é uma tabela com link e uma frase; `## Como funciona` conta em até 3 parágrafos como as partes se ligam.

**Links:** relativos. `docs/_eval/ancoras.md` lista as âncoras que existem nas fontes: copie de lá, não adivinhe. Arquivo com espaço no nome usa `%20`, como nessa lista.

## Como trabalhar

1. Leia as fontes da nota-alvo, não o repositório inteiro. Use `grep` pelo id (HU, T, tabela) e leia o trecho.
2. Escreva a nota-alvo completa de uma vez.
3. Rode `python3 docs/_eval/score.py <prefixo da faixa>` e corrija o que a lista apontar. Primeiro os portões: um trecho reprovado se conserta copiando de novo da fonte, nunca mudando a fonte.
4. Pare quando a nota-alvo passar de 95 com os portões ok. Responda em uma linha o que mudou.

A nota mede forma e cobertura, não verdade. Não escreva para enganar o juiz: um texto falso ou vazio que pontua é pior que uma lacuna.
