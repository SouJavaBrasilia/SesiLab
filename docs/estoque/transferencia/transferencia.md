---
type: hub
dominio: estoque
funcionalidade: transferencia
titulo: "Transferência entre locais"
resumo: "Move saldo ou peça de patrimônio entre locais, atualizando origem e destino juntos (HU18, T31)."
palavras_chave: [transferência, transferir, mover material, origem, destino, saldo, patrimônio, lote, reposição, importar CSV, T31, T20, HU18]
---

# Transferência entre locais

[Índice](../../index.md) · domínio [estoque](../estoque.md)

## O que faz

O Controlador de estoque ou o Administrador move material de um local para outro. Vale para consumível e patrimônio. O tipo do item, o saldo na origem e um destino diferente decidem o comportamento. Há transferência em massa por Importar CSV ([T20](../../telas/index.md#t20)). Ver [HU18](../../historia-de-usuario.md#hu18--transferência-entre-locais) e [T31](../../telas/index.md#t31).

## Regras

| Id | Regra | Fonte |
|---|---|---|
| <a id="rn-est-transf-01"></a>RN-EST-TRANSF-01 | Transferem o Controlador de estoque ou o Administrador. | [HU18](../../historia-de-usuario.md#hu18--transferência-entre-locais) «Controlador de estoque ou Administrador» |
| <a id="rn-est-transf-02"></a>RN-EST-TRANSF-02 | Consumível: item, origem (só locais com saldo), destino e quantidade maior que zero são obrigatórios. Observação é opcional. | [HU18](../../historia-de-usuario.md#hu18--transferência-entre-locais) «local de origem (obrigatório, só locais com saldo do item)» |
| <a id="rn-est-transf-03"></a>RN-EST-TRANSF-03 | Origem e destino não podem ser o mesmo local. | [Penpot T31](../../telas/index.md#t31) «Origem e destino não podem ser o mesmo local.» |
| <a id="rn-est-transf-04"></a>RN-EST-TRANSF-04 | A quantidade não passa do saldo da origem. O saldo nunca fica negativo. | [HU18](../../historia-de-usuario.md#hu18--transferência-entre-locais) «A quantidade não pode passar do saldo da origem.» |
| <a id="rn-est-transf-05"></a>RN-EST-TRANSF-05 | A quantidade segue a regra de fração da unidade ([HU08](../../historia-de-usuario.md#hu08--cadastro-de-unidades-de-medida)). | [HU18](../../historia-de-usuario.md#hu18--transferência-entre-locais) «A quantidade respeita a regra de fração da unidade (HU08).» |
| <a id="rn-est-transf-06"></a>RN-EST-TRANSF-06 | Ou origem e destino mudam, ou nenhum muda. | [HU18](../../historia-de-usuario.md#hu18--transferência-entre-locais) «ou os dois mudam, ou nenhum muda.» |
| <a id="rn-est-transf-07"></a>RN-EST-TRANSF-07 | A validade é mantida no destino. | [HU18](../../historia-de-usuario.md#hu18--transferência-entre-locais) «A validade do material transferido é mantida no destino.» |
| <a id="rn-est-transf-08"></a>RN-EST-TRANSF-08 | No consumível, sai primeiro o lote mais próximo do vencimento. | [Penpot T31](../../telas/index.md#t31) «O lote mais próximo do vencimento sai primeiro.» |
| <a id="rn-est-transf-09"></a>RN-EST-TRANSF-09 | Usuário e data/hora são gravados automaticamente. | [HU18](../../historia-de-usuario.md#hu18--transferência-entre-locais) «Usuário e data/hora são gravados automaticamente.»; [DECISOES §2](../../decisoes.md#2-decidido-não-desfazer) «Toda movimentação tem um usuário.» |
| <a id="rn-est-transf-10"></a>RN-EST-TRANSF-10 | O histórico guarda origem, destino, lote e responsável. | [Penpot T31](../../telas/index.md#t31) «A transferência fica no histórico com origem, destino, lote e responsável.» |
| <a id="rn-est-transf-11"></a>RN-EST-TRANSF-11 | "Importar CSV" fica no catálogo e na transferência (#20). | [DECISOES §2](../../decisoes.md#2-decidido-não-desfazer) «Serve para cadastrar itens e transferir em massa.» |
| <a id="rn-est-transf-12"></a>RN-EST-TRANSF-12 | Patrimônio só muda de lugar por transferência, não sai por consumo. | [HU18](../../historia-de-usuario.md#hu18--transferência-entre-locais) «patrimônio só muda de lugar por transferência (P11).» |
| <a id="rn-est-transf-13"></a>RN-EST-TRANSF-13 | No patrimônio, escolhe-se o item e a peça, uma por vez, sem campo de quantidade. | [Penpot T31](../../telas/index.md#t31) «Para patrimônio, escolha o item e depois a peça.» |
| <a id="rn-est-transf-14"></a>RN-EST-TRANSF-14 | Caixa pode ser origem ou destino: é tipo de local (#17), não mais tipo de item. | [HU18](../../historia-de-usuario.md#hu18--transferência-entre-locais) «Uma caixa pode ser a origem ou o destino, porque é um local (#17).» |
| <a id="rn-est-transf-15"></a>RN-EST-TRANSF-15 | Não é atribuída a turma. O banco não garante isso: só exige `agendamento_id` na `RETIRADA` e não o proíbe nos outros tipos. A aplicação precisa gravar a transferência sem ele. A tela não tem o campo de motivo citado no F2 da issue #1. | [HU18](../../historia-de-usuario.md#hu18--transferência-entre-locais) «A transferência não é atribuída a nenhuma turma (F2).»; [SQL](../../banco/banco-de-dados.sql) «mov_retirada_agendada CHECK (tipo <> 'RETIRADA' OR agendamento_id IS NOT NULL)» |
| <a id="rn-est-transf-16"></a>RN-EST-TRANSF-16 | Em massa: CSV com ponto e vírgula, até 10 MB. Linhas com erro ficam de fora; nada muda antes da confirmação. | [Penpot T20](../../telas/index.md#t20) «Acima do saldo: MS04 tem 2 caixas.» |
| <a id="rn-est-transf-17"></a>RN-EST-TRANSF-17 | No código, a baixa do saldo de origem segue [RN-EST-ENTRADA-18](../entrada/entrada.md#rn-est-entrada-18): um só `UPDATE` condicional, e zero linhas alteradas é saldo insuficiente. | [SQL](../../banco/banco-de-dados.sql) «0 linhas alteradas = saldo insuficiente.» |

## Valores

| O quê | Valor | Fonte |
|---|---|---|
| Origem | No consumível com `*`; no patrimônio sem `*` | T31 |
| Peça | Patrimônio: obrigatória (`*`) | T31 |
| Arquivo CSV | Ponto e vírgula, até 10 MB | T20 |
| O que importar (`*`) | Itens e transferências, só itens ou só transferências | T20 |
| Estados da tela | Formulário, mesmo local, acima do saldo, patrimônio, concluída, janela de peça | Penpot |

## Dados

Banco em proposta. A transferência usa linhas de `movimentacao` com `tipo` `TRANSFERENCIA`.

Cada linha move um lote ou uma peça: a restrição `mov_lote_ou_peca` exige «CHECK (num_nonnulls(lote_id, bem_patrimonial_id) = 1)». Se sair de mais de um lote, há uma linha por lote, na mesma transação. Na peça, atualiza-se `bem_patrimonial.local_id`, sem mexer em saldo.

| Coluna | O que guarda | Aceita vazio |
|---|---|---|
| `id` | Chave da linha | Não |
| `codigo` | Código único (ex.: MV-2026-1024) | Não |
| `tipo` | `ENTRADA`, `RETIRADA`, `TRANSFERENCIA`, `AJUSTE`, `BAIXA` ou `ESTORNO` | Não |
| `item_id` | Item | Não |
| `lote_id` | Lote, quando não há peça | Sim |
| `bem_patrimonial_id` | Peça, quando não há lote | Sim |
| `local_origem_id` | Origem | Sim |
| `local_destino_id` | Destino | Sim |
| `quantidade` | Quantidade, até 3 casas decimais | Não |
| `quantidade_contada` | Contagem; não está na T31 | Sim |
| `motivo` | `PERDA`, `AVARIA`, `VENCIMENTO`, `USO_INTERNO`, `CORRECAO_CONTAGEM` ou `CONFERENCIA`; não está na T31 | Sim |
| `motivo_estorno` | Motivo do estorno | Sim |
| `observacao` | Observação livre | Sim |
| `agendamento_id` | Agendamento; não se usa na transferência (o banco não barra, ver [RN-EST-TRANSF-15](#rn-est-transf-15)) | Sim |
| `totem_id` | Totem | Sim |
| `estorno_de_id` | Movimentação estornada, sem repetir | Sim |
| `usuario_id` | Responsável | Não |
| `chave_idempotente` | uuid único da operação | Sim |
| `registrada_em` | Data e hora | Não |

Na transferência, a restrição `mov_locais` exige origem e destino preenchidos e diferentes. O SQL também prevê importação por CSV: «tipo IN ('CARGA_INICIAL', 'CSV')». O banco não obriga `importacao.conteudo` (o que importar), nem no tipo CSV ([RN-EST-ITENS-15](../itens/itens.md#rn-est-itens-15)).

## Telas

| Tela | O que mostra |
|---|---|
| `T31 · Transferência entre locais · Formulário + resumo` ([T31](../../telas/index.md#t31)) | Item, origem, destino, quantidade (com `*`), observação, lote e saldos antes e depois. Importar CSV, Ver histórico do item, Cancelar, Transferir. |
| `T31 · Transferência entre locais · Mesmo local` ([T31](../../telas/index.md#t31)) | «Origem e destino não podem ser o mesmo local.» e «Escolha outro destino». |
| `T31 · Transferência entre locais · Quantidade acima do saldo` ([T31](../../telas/index.md#t31)) | «Quantidade acima do saldo: M01 tem 28 unidades. Nada foi transferido.» |
| `T31 · Transferência entre locais · Patrimônio` ([T31](../../telas/index.md#t31)) | Item, peça, origem, destino, observação e resumo em peças. Cancelar, Transferir. |
| `T31 · Transferência concluída` ([T31](../../telas/index.md#t31)) | Saldos, código, lote, quem e quando. Ver histórico do item, Estornar, Nova transferência. |
| `Janela · Peça transferida` | «PAT-2026-018 está em MC02.» Fechar. |
| `T20 · Importar CSV · Arquivo` ([T20](../../telas/index.md#t20)) | Arquivo e o que importar. |
| `T20 · Importar CSV · Conferência` ([T20](../../telas/index.md#t20)) | Linha, Item, Ação, De → para, Resultado, Detalhe. |
| `T20 · Importar CSV · Concluída` ([T20](../../telas/index.md#t20)) | Conclusão da importação. |

A HU18 dizia que o protótipo estava pendente; hoje as telas existem.

## Em aberto

Para cada ponto, pergunte ao time na issue.

- **Colunas do CSV:** falta a lista exata. Fontes: #20, T20.
- **Código com vários lotes:** `codigo` é único por linha, mas a tela concluída mostra um só. Fontes: SQL, T31.
- **CSV no patrimônio:** essa variante não mostra o botão que a #20 mantém na transferência. Fontes: [DECISOES §2](../../decisoes.md#2-decidido-não-desfazer), T31.
- **Estorno:** há o botão, sem dizer quem pode, até quando ou o que ocorre sem saldo no destino. Fonte: T31.
- **Exportar itens de um local:** [DECISOES §3](../../decisoes.md#3-em-aberto-não-inventar) registra "Sem botão". Mas a [T20](../../telas/index.md#t20) tem o filtro «Todos os locais» e exporta o catálogo filtrado: «O arquivo tem os mesmos filtros da tela.» Falta o time confirmar se isso atende.
- **Kits e reserva:** sem botão ou tela. Fonte: [DECISOES §3](../../decisoes.md#3-em-aberto-não-inventar).
- **Mudar caixa de ambiente:** sem tela. Fonte: DECISOES §3.
- **Local de estoque ou de uso contínuo:** a diferença não está definida. Fonte: DECISOES §3.
- **Empréstimo e devolução de patrimônio:** sem tela. Fonte: DECISOES §3.

## Checklist de mudança

- Conferir as telas T31, T20 e a janela, em Desktop e Mobile.
- Manter "Importar CSV" na transferência ([#20](https://github.com/SouJavaBrasilia/SesiLab/issues/20)).
- Conferir `movimentacao`, `mov_locais`, `mov_lote_ou_peca` e os saldos.
- Testar HU18, vários lotes, peça de patrimônio e CSV com erro.
- Conferir responsividade e acessibilidade.
- Revisar hubs de catálogo, locais, patrimônio e histórico.
- Rodar `python3 scripts/verificar_decisoes.py`.

## Relacionados

- [Domínio estoque](../estoque.md): funcionalidades vizinhas.
- [HU09 — Locais](../../historia-de-usuario.md#hu09--cadastro-de-locais): origem e destino.
- [HU12 — Patrimônio](../../historia-de-usuario.md#hu12--cadastro-de-patrimônio): peças transferidas.
- [HU19 — Ajuste e baixa](../../historia-de-usuario.md#hu19--ajuste-e-baixa-de-estoque): outras saídas.
- [HU20 — Histórico](../../historia-de-usuario.md#hu20--histórico-de-movimentações): consulta das transferências.
