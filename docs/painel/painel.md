---
type: dominio
dominio: painel
---

# Painel

[Índice](../index.md)

## Comece aqui

| Tipo de tarefa | Abra primeiro |
|---|---|
| Ver estoque baixo ou zerado, falta prevista, tentativa bloqueada e lote vencido para decidir a reposição | [Dashboard e alertas de estoque](alertas/alertas.md) |
| Consultar consumo por turma ou oficina, posição de estoque por ambiente e local e tentativas bloqueadas por período | [Relatórios](relatorios/relatorios.md) |

## Funcionalidades

| Funcionalidade | O que cobre |
|---|---|
| [Dashboard e alertas de estoque](alertas/alertas.md) | Visão geral da operação diária e painel T14 com prioridades de estoque, oficinas de hoje, tentativas bloqueadas e lotes vencidos ou próximos do vencimento. |
| [Relatórios](relatorios/relatorios.md) | Quatro telas de consulta e exportação: consumo por turma e agendamento (T50), consumo por oficina (T51), posição de estoque por ambiente e local (T52) e tentativas bloqueadas por período (T53). |

## Como funciona

O domínio Painel reúne a leitura do estoque e das oficinas em dois hubs. O de alertas parte do Dashboard, com a visão geral da operação diária, e do painel T14, que reúne o que exige ação; o de relatórios reúne as telas T50 a T53 para consulta e exportação. O Controlador de estoque usa essas telas; o participante não tem acesso a relatórios ([#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1)).

As telas do domínio não têm tabela própria no banco proposto: alertas, indicadores e totais são calculados a partir de itens, locais, saldos, lotes, movimentações, agendamentos, oficinas e tentativas bloqueadas. Por isso, mudanças nesses cadastros e nas movimentações aparecem no painel e nos relatórios.

O painel T14 leva à entrada, à transferência, à baixa e ao agendamento; os relatórios e a tela de tentativas bloqueadas levam de volta ao painel de alertas e às telas de estoque. Os limites de estoque baixo e crítico e a comparação do estoque mínimo ainda estão em aberto nas fontes; pergunte ao time na issue e veja [decisoes.md](../decisoes.md#3-em-aberto-não-inventar).
