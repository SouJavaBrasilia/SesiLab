---
type: fluxo
id: entrada-reposicao
---

# F3 — material chega, entrada, lote e saldo

[Fluxos](index.md)

## Passos

O passo a passo muda conforme o tipo do item. Consumível tem lote e saldo. Patrimônio é registrado peça por peça, sem validade, lote nem saldo.

| # | Passo | Tela | Regra |
|---|---|---|---|
| 1 | Abrir a entrada de material com Controlador de estoque ou Administrador. | [T30 · Entrada de material](../telas/index.md#t30) | [Entrada de material](../estoque/entrada/entrada.md): registra a entrada em um local. No consumível, atualiza o saldo na hora. |
| 2 | Escolher o item ativo e o local de destino. | [T30 · Entrada de material](../telas/index.md#t30) | [Entrada de material](../estoque/entrada/entrada.md): item e local são obrigatórios; item inativo não aceita nova entrada. |
| 3 | Consumível: informar a quantidade na unidade do item. Patrimônio: informar a quantidade de peças. | [T30 · Entrada de material](../telas/index.md#t30) e `T30 · Entrada de material · Patrimônio` | [Entrada de material](../estoque/entrada/entrada.md): no consumível, quantidade maior que zero, com a regra de fração da unidade em [Itens](../estoque/itens/itens.md). No patrimônio, a quantidade de peças é obrigatória. |
| 4 | Consumível: preencher a validade em mês/ano (a T30 mostra o campo como opcional; no perecível, ver [Em aberto](#em-aberto)). Patrimônio: informar o nº de cada peça (opcional). Nos dois, a observação. | [T30 · Entrada de material](../telas/index.md#t30) e `T30 · Entrada de material · Patrimônio` | [Entrada de material](../estoque/entrada/entrada.md): o lote vence no último dia do mês informado, e essa data vai para `lote.validade`. No cadastro do item, o campo Validade grava só `item.perecivel`, não a data. O nº de patrimônio não pode se repetir e pode ser informado depois. |
| 5 | Consumível: conferir o saldo antes e depois. Patrimônio: conferir o resultado previsto em peças. | [T30 · Entrada de material](../telas/index.md#t30) e `T30 · Entrada de material · Patrimônio` | [Entrada de material](../estoque/entrada/entrada.md): no consumível, o saldo do local e o total aumentam. No patrimônio, cada peça é registrada em separado, sem saldo. |
| 6 | Registrar a entrada e fechar a janela de confirmação. | [T30 · Entrada de material](../telas/index.md#t30) e `Janela · Entrada registrada` | [Entrada de material](../estoque/entrada/entrada.md): grava usuário e data/hora automáticos. Consumível: movimentação ENTRADA ligada ao lote. Patrimônio: para cada peça, um registro em `bem_patrimonial` e uma movimentação ENTRADA de quantidade 1. Aparece em [Histórico de movimentações](../estoque/historico/historico.md). |
| 7 | Consumível: conferir o lote, a validade e o novo saldo no item. | `T30 · Entrada · Sucesso` | [Itens](../estoque/itens/itens.md): o saldo nasce pela entrada; o detalhe do item mostra saldo por local, lotes e validade. Este passo não vale para patrimônio. |

## Em aberto

- Onde fica o estoque mínimo depois da #21: a tela T30 mostra estoque mínimo no item, a premissa P13 da #1 diz que é na categoria e a #21 tirou a coluna da categoria. Pergunte ao time na issue #21.
- A reunião de 10/12 cita campos do item criados pelo Administrador, mas as telas mostram apenas campos fixos. Pergunte ao time na issue correspondente.
- As fontes não dizem como o código do lote é formado, nem se entradas sem validade se somam em um mesmo lote. Pergunte ao time na issue.
- A validade é obrigatória no item perecível ou só solicitada? A T30 mostra o campo como opcional, e a [T21](../telas/index.md#t21) diz «Se for perecível, a data é pedida em cada entrada». Até a resposta, não crie a obrigação. Pergunte ao time na issue.

## Diagrama

![F3 — material chega, entrada, lote e saldo](images/entrada-reposicao.svg)

Fonte do diagrama. Depois de editar, gere o SVG de novo com `plantuml -tsvg`.

```plantuml
@startuml
start
:Controlador ou Administrador abre T30 - Entrada de material;
:Escolhe item ativo e local de destino;
if (Tipo do item?) then (consumível)
  :Informa quantidade na unidade do item;
  :Informa validade (mês/ano; opcional na T30,
  obrigatoriedade no perecível em aberto) e observação;
  if (Quantidade maior que zero e, se a unidade não permite fração, inteira?) then (não)
    :Mostra erro e não altera o saldo;
    stop
  else (sim)
  endif
  :Com validade: soma no lote da mesma validade ou cria um novo.
  Sem validade: se soma em um mesmo lote está em aberto;
  :Registra movimentação ENTRADA com usuário e data/hora;
  :Atualiza saldo do local e total;
else (patrimônio)
  :Informa quantidade de peças;
  :Informa nº de cada peça (opcional) e observação;
  if (Algum nº de patrimônio repetido?) then (sim)
    :Não registra a entrada;
    stop
  else (não)
  endif
  repeat
    :Registra a peça em bem_patrimonial;
    :Registra movimentação ENTRADA de quantidade 1
    com usuário e data/hora;
  repeat while (Há outra peça?) is (sim) not (não)
endif
:Mostra Entrada registrada;
:Entrada aparece no histórico;
stop
@enduml
```
