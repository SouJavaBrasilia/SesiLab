---
type: fluxo
id: estoque-baixo
---

# F3a — do alerta à reposição

[Fluxos](index.md)

## Passos

| # | Passo | Tela | Regra |
|---|---|---|---|
| 1 | Controlador de estoque ou Administrador abre o painel de alertas. | [T14 · Painel de alertas](../telas/index.md) | [Alertas](../painel/alertas/alertas.md): a tela reúne estoque baixo ou zerado, faltas previstas, tentativas bloqueadas e validade. |
| 2 | Filtra por ambiente, local, previsão (próximos 7 dias) e tipo; confere os cartões e os alertas priorizados. | [T14 · Painel de alertas](../telas/index.md) | [Alertas](../painel/alertas/alertas.md): os filtros mudam o conjunto; cada alerta mostra prioridade, ambiente/local, oficina/período, situação e ações. |
| 3 | Escolhe um item zerado ou abaixo do mínimo e usa a ação de entrada ou transferência. | [T14 · Painel de alertas](../telas/index.md) | [Alertas](../painel/alertas/alertas.md): o painel tem atalho para lançar entrada ou transferência a partir do alerta. |
| 4 | Se for comprar ou receber material, abre a entrada de material. A entrada aumenta o saldo. | [T30 · Entrada de material](../telas/index.md) | [Entrada de material](../estoque/entrada/entrada.md): o saldo do item no local é atualizado na hora. |
| 5 | Escolhe item, local de destino, quantidade na unidade, validade opcional e observação; confere o resumo e registra a entrada. | [T30 · Entrada de material](../telas/index.md) | [Entrada de material](../estoque/entrada/entrada.md): item e local são obrigatórios; a quantidade deve ser maior que zero; a validade aparece como opcional na tela (no perecível, a obrigatoriedade está [em aberto](../estoque/entrada/entrada.md#em-aberto)); erro não altera o saldo. |
| 6 | Se a falta for em um local ou ambiente e houver material em outro, pode abrir a transferência entre locais. | [T31 · Transferência entre locais](../telas/index.md) | [Transferência](../estoque/transferencia/transferencia.md): os saldos de origem e destino são atualizados juntos e o lote mais próximo do vencimento sai primeiro. O saldo total do item não muda, então a transferência não resolve o mínimo do item. |
| 7 | Informa origem, destino, item, lote, quantidade e observação; confere o resultado previsto e transfere. | [T31 · Transferência entre locais](../telas/index.md) | [Transferência](../estoque/transferencia/transferencia.md): origem e destino não podem ser o mesmo local e a quantidade não pode passar do saldo de origem. |
| 8 | Para lote vencido que aparece no alerta, abre a baixa com motivo de vencimento. | [T32 · Ajuste e baixa](../telas/index.md) | [Ajuste e baixa](../estoque/ajuste-baixa/ajuste-baixa.md): a baixa tira material do estoque e o motivo é obrigatório. |
| 9 | Confere o novo saldo e a situação do item no catálogo ou na posição de estoque. | [T20 · Catálogo de itens](../telas/index.md) ou [T52 · Posição de estoque](../telas/index.md) | [Itens](../estoque/itens/itens.md): o catálogo mostra a situação de cada item, comparando o saldo total com o mínimo, e os totais abaixo do mínimo e zerados. O filtro por situação está na posição de estoque ([Relatórios](../painel/relatorios/relatorios.md)). |

## Em aberto

- Onde fica o estoque mínimo depois da #21: a premissa P13 da #1 diz que é na categoria, a #21 tirou a coluna da categoria e as telas T14, T20 e T21 mostram estoque mínimo no item, comparado com o saldo total. Pelo [decisoes.md](../decisoes.md), isso é suposição, não decisão. Pergunte ao time na issue #21.
- Os limites que separam estoque baixo de crítico estão pendentes na reunião de 10/12, §11. A tela T14 usa prioridades Crítico e Atenção e situações como zerado, baixo, previsão, tentativa e vencido. Pergunte ao time na issue #4.
- O alerta de item sem inventário recente aparece na reunião de 10/12, mas o T14 não tem essa categoria e o último inventário só aparece em Novo item, como registra o [decisoes.md](../decisoes.md). Pergunte ao time na issue correspondente.

## Diagrama

![F3a — do alerta à reposição](images/estoque-baixo.svg)

Fonte do diagrama. Depois de editar, gere o SVG de novo com `plantuml -tsvg`.

```plantuml
@startuml
start
:Controlador ou Administrador abre T14 - Painel de alertas;
:Filtra por ambiente, local, previsao e tipo;
if (Existe alerta no filtro?) then (nao)
  :Nada a repor neste filtro;
  stop
else (sim)
  :Le o alerta priorizado;
endif
if (Item zerado ou abaixo do minimo?) then (sim)
  if (Escolha do Controlador) then (entrada)
    :T30 - registra compra ou recebimento;
    :Saldo do local e saldo total sobem;
  else (transferencia)
    :T31 - informa origem, destino, item, lote e quantidade;
    :Reduz a falta no local de destino;
    :Saldo total nao muda e o minimo do item nao se resolve;
  endif
else (nao)
  if (Lote vencido?) then (sim)
    :T32 - registra baixa com motivo vencimento;
  else (nao)
    :Confere previsao e tentativa bloqueada;
  endif
endif
:Confere saldo e situacao em T20 ou T52;
stop
@enduml
```
