---
type: hub
dominio: estoque
funcionalidade: historico
titulo: "Histórico de movimentações"
resumo: "Consulta de todas as movimentações de estoque, com filtros, detalhe de cada registro e correção só por estorno."
palavras_chave: [histórico, movimentações, extrato, auditoria, quem retirou, rastreabilidade, estorno, filtros, T34, HU20, exportar CSV]
---

# Histórico de movimentações

[Índice](../../index.md) · domínio [estoque](../estoque.md)

## O que faz

O Controlador de estoque e o Administrador consultam todas as movimentações gravadas pelo sistema (HU20, T34). Serve para saber o que mudou, quando e quem registrou. A lista tem filtros e abre o detalhe de cada registro. Nada é editado nem apagado: a correção é feita por estorno.

## Regras

| Id | Regra | Fonte |
|---|---|---|
| <a id="rn-est-hist-01"></a>RN-EST-HIST-01 | Controlador de estoque e Administrador consultam todas as movimentações com filtros. | [HU20](../../HISTORIA-DE-USUARIO.md#hu20--histórico-de-movimentações) «consultar todas as movimentações com filtros» |
| <a id="rn-est-hist-02"></a>RN-EST-HIST-02 | Cada registro mostra: data/hora, tipo, item, local de origem e/ou destino, quantidade e unidade, usuário, e motivo e observação quando houver. | [HU20](../../HISTORIA-DE-USUARIO.md#hu20--histórico-de-movimentações) «motivo e observação, quando houver» |
| <a id="rn-est-hist-03"></a>RN-EST-HIST-03 | Os tipos são entrada, retirada, transferência, ajuste, baixa e estorno. Mudou: a HU20 não listava retirada nem estorno. | [Penpot T34](../../telas/index.md#t34) «Consulte entradas, retiradas, transferências, ajustes, baixas e estornos» |
| <a id="rn-est-hist-04"></a>RN-EST-HIST-04 | Filtros: item, local, tipo, usuário, período, turma e agendamento. | [HU20](../../HISTORIA-DE-USUARIO.md#hu20--histórico-de-movimentações) «Filtros: item, local, tipo, usuário, período, turma e agendamento.» |
| <a id="rn-est-hist-05"></a>RN-EST-HIST-05 | Ordem padrão: da mais recente para a mais antiga. | [HU20](../../HISTORIA-DE-USUARIO.md#hu20--histórico-de-movimentações) «Ordem padrão: da mais recente para a mais antiga.» |
| <a id="rn-est-hist-06"></a>RN-EST-HIST-06 | Nenhum registro pode ser editado ou excluído pela tela. | [HU20](../../HISTORIA-DE-USUARIO.md#hu20--histórico-de-movimentações) «Nenhum registro pode ser editado ou excluído pela tela.» |
| <a id="rn-est-hist-07"></a>RN-EST-HIST-07 | Para corrigir uma movimentação, registra-se um estorno. O registro original permanece. | [Penpot T34](../../telas/index.md#t34) «Uma movimentação não pode ser editada nem excluída. Para corrigir, registre um estorno.» |
| <a id="rn-est-hist-08"></a>RN-EST-HIST-08 | O estorno feito pela janela `Janela · Estornar movimentação` exige motivo, devolve o saldo ao valor anterior e mantém o original no histórico. | [Penpot T34](../../telas/index.md#t34) «Para corrigir, registre um estorno.»; janela: «O registro original não é apagado.» |
| <a id="rn-est-hist-09"></a>RN-EST-HIST-09 | Toda movimentação tem um usuário. Na retirada do totem, é quem liberou o formulário (a tela mostra o nome com "(liberou)"). | [DECISOES §2](../../DECISOES.md#2-decidido-não-desfazer) «Na retirada do totem, é **quem liberou o formulário**.» |
| <a id="rn-est-hist-10"></a>RN-EST-HIST-10 | A tela deve ser responsiva e acessível. | [HU20](../../HISTORIA-DE-USUARIO.md#hu20--histórico-de-movimentações) «A responsividade deve estar contemplada.» |
| <a id="rn-est-hist-11"></a>RN-EST-HIST-11 | Ajuste e baixa exigem motivo. Nos demais tipos, o motivo pode ficar vazio. | [SQL](../../2026-12-23-review-bruno/banco-de-dados.sql) «ADD CONSTRAINT mov_motivo CHECK (tipo NOT IN ('AJUSTE', 'BAIXA') OR motivo IS NOT NULL)» |
| <a id="rn-est-hist-12"></a>RN-EST-HIST-12 | Toda retirada é ligada a um agendamento. | [SQL](../../2026-12-23-review-bruno/banco-de-dados.sql) «mov_retirada_agendada CHECK (tipo <> 'RETIRADA' OR agendamento_id IS NOT NULL)» |
| <a id="rn-est-hist-13"></a>RN-EST-HIST-13 | Toda movimentação tem exatamente um entre lote e bem patrimonial (peça). | [SQL](../../2026-12-23-review-bruno/banco-de-dados.sql) «mov_lote_ou_peca CHECK (num_nonnulls(lote_id, bem_patrimonial_id) = 1)» |
| <a id="rn-est-hist-14"></a>RN-EST-HIST-14 | No totem, a turma pode desfazer o último lançamento por um prazo curto (a tela mostra 02:00). Isso gera estorno, sem pedir motivo. Depois do prazo, o totem não desfaz. | [Issue #1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «por alguns minutos (erro de digitação); o estorno também fica registrado.»; [Penpot T01](../../telas/index.md#t01) «Consumo definitivo após o prazo de estorno.» |

A [issue #5](https://github.com/SouJavaBrasilia/SesiLab/issues/5) pediu o protótipo do histórico. A HU20 o dava como pendente; o Penpot lido em 29/12/2026 já tem as telas.

## Valores

| O quê | Valor | Fonte |
|---|---|---|
| Tipo | `ENTRADA`, `RETIRADA`, `TRANSFERENCIA`, `AJUSTE`, `BAIXA`, `ESTORNO` | [SQL](../../2026-12-23-review-bruno/banco-de-dados.sql) |
| Motivo | `PERDA`, `AVARIA`, `VENCIMENTO`, `USO_INTERNO`, `CORRECAO_CONTAGEM`, `CONFERENCIA`. Obrigatório em `AJUSTE` e `BAIXA`; pode ficar vazio nos demais | SQL (`mov_motivo`) |
| Motivo do estorno | Obrigatório (`*`) na janela. O desfazer do totem não pede. No banco a coluna aceita vazio | Penpot, SQL |
| Locais por tipo | `ENTRADA`: só destino. `RETIRADA` e `BAIXA`: só origem. `TRANSFERENCIA`: origem e destino diferentes. `AJUSTE`: só um dos dois. `ESTORNO`: ao menos um | SQL (`mov_locais`) |
| Quantidade contada | Obrigatória no `AJUSTE`; proibida nos outros tipos | SQL (`mov_contada`) |
| Movimentação estornada | Obrigatória no `ESTORNO`; proibida nos outros tipos | SQL (`mov_estorno`) |
| Ordem padrão | Mais recente primeiro | HU20 |
| Quantidade | Número com até 3 casas decimais; obrigatória | SQL |
| Estornos por movimentação | No máximo um (`estorno_de_id` é único) | SQL |
| Prazo para desfazer no totem | A tela mostra 02:00 | Penpot T01 |
| Usuário | Obrigatório | DECISOES §2, SQL |
| Código | Obrigatório e único; a tela mostra, por exemplo, `MV-2026-1024` | SQL, Penpot T34 |

## Dados

Proposta de banco em revisão: [banco-de-dados.sql](../../2026-12-23-review-bruno/banco-de-dados.sql). Tabela `movimentacao`.

| Coluna | O que guarda | Aceita vazio |
|---|---|---|
| `id` | Chave interna | Não |
| `codigo` | Código único da movimentação | Não |
| `tipo` | Tipo da movimentação | Não |
| `item_id` | Item movimentado | Não |
| `lote_id` | Lote | Só quando há `bem_patrimonial_id`; um dos dois, nunca ambos |
| `bem_patrimonial_id` | Bem patrimonial (peça) | Só quando há `lote_id`; um dos dois, nunca ambos |
| `local_origem_id` | Local de origem | Conforme o tipo (ver Locais por tipo) |
| `local_destino_id` | Local de destino | Conforme o tipo (ver Locais por tipo) |
| `quantidade` | Quantidade movimentada | Não |
| `quantidade_contada` | Quantidade contada | Obrigatória no `AJUSTE`; vazia nos outros |
| `motivo` | Motivo, da lista acima | Não em `AJUSTE` e `BAIXA`; sim nos demais |
| `motivo_estorno` | Motivo do estorno | Sim |
| `observacao` | Observação livre | Sim |
| `agendamento_id` | Agendamento vinculado | Não em `RETIRADA`; sim nos demais |
| `totem_id` | Totem vinculado | Sim |
| `estorno_de_id` | Movimentação que este registro estorna; único | Obrigatória no `ESTORNO`; vazia nos outros |
| `usuario_id` | Usuário responsável | Não |
| `chave_idempotente` | Identificador único (UUID), pelo nome, contra registro repetido | Sim |
| `registrada_em` | Data e hora do registro | Não |

## Telas

| Tela | O que mostra |
|---|---|
| `T34 · Histórico de movimentações · Filtros + resultados` ([T34](../../telas/index.md#t34)) | Busca por item. Filtros de local, turma, agendamento, usuário, tipo e período. Totais de movimentações, retiradas de oficinas e estornos. Colunas: data e hora, tipo, item, quantidade, origem → destino, turma / agendamento, usuário. Ações: `Tentativas bloqueadas`, `Exportar CSV`, `Nova movimentação`. |
| `T34 · Detalhe da movimentação` ([T34](../../telas/index.md#t34)) | Código, tipo, data e hora, item, quantidade, origem e destino com saldo antes e depois, lote e validade, registrado por, observação, turma. Ações: `Ver item`, `Voltar ao histórico`, `Estornar`. |
| `Janela · Estornar movimentação` | Pergunta "Estornar movimentação?". Campo `Motivo *`, com a mensagem "Obrigatório.". Avisa que o original não é apagado. Ações: `Cancelar`, `Estornar`. |
| `Janela · Estorno registrado` | Confirma que o saldo voltou ao valor anterior e que o original continua no histórico. Ação: `Fechar`. |
| `Movimentações · Início` | Atalhos de operação, `Ver histórico` e a lista `Últimas movimentações`, com data e hora, tipo, item, quantidade, local e usuário. |

## Em aberto

- No estorno feito pelo Controlador ou Administrador: quais tipos podem ser estornados, quais perfis podem e até quando? As fontes lidas não dizem. Pergunte ao time na issue.
- Qual é o prazo definitivo para desfazer no totem? A tela mostra 02:00 e a issue #1 diz "alguns minutos". Pergunte ao time na issue.
- O detalhe mostra o saldo antes e depois, mas `movimentacao` não tem coluna para isso. Como esse valor é obtido? Fonte: Penpot T34 e SQL. Pergunte ao time na issue.
- Que colunas o `Exportar CSV` gera, e se ele respeita os filtros? Fonte: Penpot T34. Pergunte ao time na issue.
- O perfil Usuário (consulta e retira) vê o histórico? O perfil não tem tela ([DECISOES §3](../../DECISOES.md#3-em-aberto-não-inventar)). Pergunte ao time na issue.
- Sobras voltam ao estoque depois da oficina? Há também empréstimo e devolução de patrimônio sem tela. As respostas podem afetar o que o histórico registra ([DECISOES §3](../../DECISOES.md#3-em-aberto-não-inventar)). Pergunte ao time na issue.

## Checklist de mudança

- Telas: conferir as duas telas T34, as duas janelas de estorno e `Movimentações · Início`.
- Totem: conferir o desfazer do último lançamento na T01.
- Banco: conferir `movimentacao`, os valores de `tipo` e `motivo`, as restrições por tipo e as chaves ligadas a ela.
- Regras: manter o registro sem edição nem exclusão e o usuário sempre preenchido.
- Novo tipo de movimentação: rever filtros, lista, detalhe e as restrições de `tipo`, locais e motivo no banco.
- Outras funcionalidades: conferir as que gravam movimentação (entrada, retirada, transferência, ajuste e baixa).
- Rodar `python3 scripts/verificar_decisoes.py`.

## Relacionados

- [Domínio estoque](../estoque.md): como o histórico se liga às demais funcionalidades.
- [HU18, transferência entre locais](../../HISTORIA-DE-USUARIO.md#hu18--transferência-entre-locais): gera registros com origem e destino.
- [HU19, ajuste e baixa](../../HISTORIA-DE-USUARIO.md#hu19--ajuste-e-baixa-de-estoque): gera registros com motivo.
- [HU21, agendamento de oficina](../../HISTORIA-DE-USUARIO.md#hu21--cadastro-de-agendamento-de-oficina): origem do filtro por agendamento.
