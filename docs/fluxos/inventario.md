---
type: fluxo
id: inventario
---

# F4 — conferência periódica e ajuste

[Fluxos](index.md)

## Passos

O Controlador de estoque confere um local, e as diferenças viram ajustes. O Administrador também pode fazer a conferência. A [issue #1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) punha este fluxo na fase 2; hoje o protótipo já tem as telas. A [reunião de 10/12](../Resumo%20da%20reuni%C3%A3o%20%E2%80%93%20Projeto%20SESILAB.md#6-inventário) comenta conferências aproximadamente anuais. O banco citado abaixo é uma proposta em revisão.

| # | Passo | Tela | Regra |
|---|---|---|---|
| 1 | Escolher o local a conferir. | [`Inventário · Conferência do local`](../telas/index.md) | [RN-EST-INVENTARIO-01](../estoque/inventario/inventario.md#rn-est-inventario-01), [02](../estoque/inventario/inventario.md#rn-est-inventario-02) e [03](../estoque/inventario/inventario.md#rn-est-inventario-03) |
| 2 | Contar cada item e lote e informar a quantidade encontrada. A conferência de patrimônio está [em aberto](#em-aberto). | [`Inventário · Conferência do local`](../telas/index.md) | [RN-EST-INVENTARIO-04](../estoque/inventario/inventario.md#rn-est-inventario-04) e [05](../estoque/inventario/inventario.md#rn-est-inventario-05) |
| 3 | O sistema compara a contagem com o saldo. A tela mostra a diferença e a situação, como "Confere" ou "Pendente". | [`Inventário · Conferência do local`](../telas/index.md) | [RN-EST-INVENTARIO-01](../estoque/inventario/inventario.md#rn-est-inventario-01) |
| 4 | Se precisar parar, usar "Continuar depois". | [`Inventário · Conferência do local`](../telas/index.md) | [RN-EST-INVENTARIO-07](../estoque/inventario/inventario.md#rn-est-inventario-07) |
| 5 | Usar "Concluir conferência". Cada diferença vira um ajuste com o motivo "Conferência de estoque". | [`Inventário · Conferência do local`](../telas/index.md) | [RN-EST-INVENTARIO-06](../estoque/inventario/inventario.md#rn-est-inventario-06) |
| 6 | O ajuste é registrado como movimentação, com usuário. A linha contada pode apontar para ela. | [`Inventário · Concluído`](../telas/index.md) | [RN-EST-INVENTARIO-08](../estoque/inventario/inventario.md#rn-est-inventario-08) e [09](../estoque/inventario/inventario.md#rn-est-inventario-09) |
| 7 | Ver o resumo: local, quem fez, quando, itens contados e ajustes criados. Dá para ver o ajuste no histórico, baixar o relatório ou voltar ao local. | [`Inventário · Concluído`](../telas/index.md) | [Hub de inventário](../estoque/inventario/inventario.md#telas) |

Uma correção de saldo pontual também pode ser feita na tela [T32, ajuste de contagem](../telas/index.md#t32). Veja o hub de [ajuste e baixa](../estoque/ajuste-baixa/ajuste-baixa.md).

O motivo depende da origem do ajuste ([RN-EST-AJUSTE-17](../estoque/ajuste-baixa/ajuste-baixa.md#rn-est-ajuste-17) e [18](../estoque/ajuste-baixa/ajuste-baixa.md#rn-est-ajuste-18)):

- Ajuste manual na T32: "Correção de contagem" (`CORRECAO_CONTAGEM`).
- Ajuste gerado pela conferência: "Conferência de estoque" (`CONFERENCIA`).

## Em aberto

- **Último inventário.** [DECISOES §3](../DECISOES.md#3-em-aberto-não-inventar) diz que o campo "Só aparece em Novo item". A tela `Inventário · Concluído` diz que a data da conferência aparece em cada item. A [reunião](../Resumo%20da%20reuni%C3%A3o%20%E2%80%93%20Projeto%20SESILAB.md#6-inventário) também pede alerta de item sem conferência há muito tempo. Pergunte ao time na issue.
- **Conferência de patrimônio.** No [banco proposto](../2026-12-23-review-bruno/banco-de-dados.sql), `inventario_item` não tem coluna para a peça. Um ajuste sem lote exigiria a peça ([RN-EST-INVENTARIO-11](../estoque/inventario/inventario.md#rn-est-inventario-11)). As fontes não dizem como conferir patrimônio. Pergunte ao time na issue.
- **Concluir com itens pendentes.** As fontes não dizem se é permitido, nem o que acontece com o item não contado. Pergunte ao time na issue.
- **Movimentação durante a conferência.** As fontes não dizem o que acontece se o saldo mudar antes da conclusão. Pergunte ao time na issue.
- **Início pelo QR Code.** A [issue #1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) cita a leitura do QR do armário. As telas de conferência não mostram essa ação. Pergunte ao time na issue.
- **Ajuste pela T32 e último inventário.** As fontes não dizem se o ajuste pontual atualiza essa data. Pergunte ao time na issue.

## Diagrama

![F4 — conferência periódica e ajuste](images/inventario.svg)

Fonte do diagrama. Depois de editar, gere o SVG de novo com `plantuml -tsvg`.

```plantuml
@startuml
title F4 - Conferência periódica e ajuste
start
:Escolher o local;
:Contar cada item e lote;
:Informar a quantidade encontrada;
:Sistema compara com o saldo;
if (Concluir agora?) then (sim)
  :Concluir conferência;
  if (Há diferença?) then (sim)
    :Cada diferença vira um ajuste
    com o motivo "Conferência de estoque";
  else (não)
  endif
  :Mostrar "Conferência concluída";
else (não)
  :Continuar depois;
  note right: Conferência em andamento
endif
stop
@enduml
```
