---
type: guia
---

# Fluxo de trabalho

[Índice](index.md)

## Qual fonte vale mais

Leia primeiro o [decisoes.md](decisoes.md): a seção 2 é o que está decidido e a seção 3 é o que está em aberto. Ele ganha de todas as outras fontes. Quando duas fontes discordam, vale a mais nova: issues de 19/12/2026 em diante (#17, #18, #20, #21 e #22), depois a [reunião de 10/12/2026](resumo-da-reuniao-projeto-sesilab.md), as issues de design de novembro (#10, #12, #13, #14 e #15), a issue #1 e, por último, as histórias de usuário de 28/10/2026.

A revisão de 23/12/2026, em [banco/](banco/banco-de-dados.sql) e [penpot/](penpot/auditoria-penpot.md), é mais nova que o restante de `docs/`. O protótipo vivo do Penpot vale para o que a tela mostra. Se a tela contrariar o decisoes.md, não escolha: registre em aberto. As tabelas de achados da auditoria descrevem o estado anterior às correções; não as use como estado atual. O banco de dados é uma proposta em revisão: não existe código da aplicação e nada está implementado.

Para consulta, há uma cópia das issues em `docs/_eval/issues.md` e uma leitura das telas do Penpot em `docs/_eval/penpot-telas.md`.

## Quem decide

Quem decide é o time, nas issues do repositório, com os comentários. Se nenhuma fonte responder, a regra está em aberto: não escolha sozinho, pergunte ao time na issue e registre a questão em `decisoes.md`. O que já foi decidido fica na seção 2 de `decisoes.md` e não deve ser desfeito. O que está em aberto fica na seção 3 e não pode ser tratado como decisão nem travado no banco ou na tela sem resposta do time. O Kanban organiza o andamento em Backlog, Ready, In Progress, Review e Done, mas não substitui as issues nem o `decisoes.md`. Quando o time tomar uma decisão nova, atualize o `decisoes.md` antes de mudar telas, banco ou documentação.

## Como fazer uma mudança

1. Leia todas as issues, abertas e fechadas, com os comentários: `gh issue list -R SouJavaBrasilia/SesiLab --state all --limit 200` e `gh issue view <n> --comments`.
2. Compare com as seções 2 e 3 do [decisoes.md](decisoes.md). Se o time decidiu algo novo, atualize esse arquivo primeiro.
3. No Penpot, edite só o arquivo `web` (`44a908ac-e72e-813b-8008-fe93705d8415`) e salve uma versão no histórico antes de editar. Os links antigos das issues abrem o arquivo antigo, que não deve ser editado.
4. Mude só o que a issue pede e cite o número dela. Se ela muda uma regra, atualize também a linha dela em [issues.md](issues.md).
5. Rode `python3 scripts/verificar_decisoes.py` para conferir banco e documentos; com o arquivo exportado do Penpot, rode `python3 scripts/verificar_decisoes.py web.penpot` para conferir também as telas.
6. Na wiki, edite só a nota da funcionalidade ou da referência afetada, rode `python3 docs/_eval/score.py <prefixo>` e corrija até os portões ficarem ok.

A verificação por script cobre só as regras da seção 2 que dá para conferir por texto; ela não substitui a leitura das issues. O portão de fontes do `score.py` ignora o `decisoes.md`, que se atualiza primeiro quando o time decide. Não edite os outros documentos originais nem os arquivos de consulta em `docs/_eval/`. Se um documento original mudar por decisão do time, rode `python3 docs/_eval/score.py --fixar` para registrar a nova versão. Não repita uma regra que uma fonte mais forte derrubou.

## Docs a atualizar

Dependendo da mudança, atualize o [decisoes.md](decisoes.md) primeiro e depois as notas afetadas:

- o hub da funcionalidade em `docs/<dominio>/<funcionalidade>/`;
- o [índice](index.md), quando houver nota ou rota nova;
- a página do domínio e os [fluxos](fluxos/index.md);
- o [banco de dados](banco-de-dados.md), quando o SQL ou os campos mudarem;
- a lista de [telas](telas/index.md), quando o Penpot mudar;
- o [glossário](glossario.md), quando um termo novo aparecer;
- os [casos de uso](casos-de-uso.md), quando uma história ou ator mudar.

Se uma decisão derrubar uma regra antiga, diga em poucas palavras o que mudou. Onde a fonte não responde, escreva em `## Em aberto` com a fonte e a orientação para perguntar ao time na issue; não preencha com suposição.

## Definição de pronto

Uma mudança está pronta quando:

- a issue correspondente foi atendida, só o que ela pede mudou e o número dela foi citado;
- no Penpot, a alteração está só no arquivo `web`, com versão salva no histórico;
- `python3 scripts/verificar_decisoes.py` não aponta nenhuma decisão desfeita e, quando houver telas, a execução com `web.penpot` também passa;
- na wiki, `python3 docs/_eval/score.py <prefixo>` passa de 95 com todos os portões ok: fontes originais intactas (o portão ignora o `decisoes.md`; mudança em outro documento original, só por decisão do time, é registrada com `--fixar`), nenhum id inventado, nenhum trecho entre aspas francesas fora das fontes e nenhum link quebrado;
- as seções obrigatórias estão preenchidas, as regras têm link e trecho literal da fonte, e os dados e telas da funcionalidade estão cobertos;
- as questões em aberto foram registradas sem virar decisão;
- a entrega foi compartilhada para revisão na issue e no Kanban, conforme o [README](../README.md).
