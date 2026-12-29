---
type: fluxo
id: transferencia
---

# Transferência entre locais, avulsa e em massa

[Fluxos](index.md)

## Passos

Quem transfere é o Controlador de estoque ou o Administrador. Regras completas no hub [Transferência entre locais](../estoque/transferencia/transferencia.md).

### Avulsa

| # | Passo | Tela | Regra |
|---|---|---|---|
| 1 | Abrir a Transferência entre locais. | [T31 Formulário + resumo](../telas/index.md#t31) | [RN-EST-TRANSF-01](../estoque/transferencia/transferencia.md#rn-est-transf-01): perfis que podem transferir. |
| 2 | Escolher o item. | [T31](../telas/index.md#t31) | [RN-EST-TRANSF-02](../estoque/transferencia/transferencia.md#rn-est-transf-02): item obrigatório. |
| 3 | Consumível: escolher a origem, entre os locais com saldo, e o destino. | [T31](../telas/index.md#t31); erro em [T31 Mesmo local](../telas/index.md#t31) | [RN-EST-TRANSF-03](../estoque/transferencia/transferencia.md#rn-est-transf-03): destino diferente da origem. |
| 4 | Consumível: informar a quantidade. | [T31](../telas/index.md#t31); erro em [T31 Quantidade acima do saldo](../telas/index.md#t31) | [RN-EST-TRANSF-04](../estoque/transferencia/transferencia.md#rn-est-transf-04) e [RN-EST-TRANSF-05](../estoque/transferencia/transferencia.md#rn-est-transf-05): limite do saldo e fração da unidade. |
| 5 | Patrimônio, no lugar do passo 4: escolher a peça, uma por vez, e o local de destino. | [T31 Patrimônio](../telas/index.md#t31) | [RN-EST-TRANSF-12](../estoque/transferencia/transferencia.md#rn-est-transf-12) e [RN-EST-TRANSF-13](../estoque/transferencia/transferencia.md#rn-est-transf-13): sem campo de quantidade. |
| 6 | Se quiser, escrever uma observação. Conferir o resultado previsto. No consumível, conferir o lote. | [T31](../telas/index.md#t31) | [RN-EST-TRANSF-07](../estoque/transferencia/transferencia.md#rn-est-transf-07) e [RN-EST-TRANSF-08](../estoque/transferencia/transferencia.md#rn-est-transf-08): validade mantida; sai primeiro o lote que vence antes. |
| 7 | Clicar em Transferir. Origem e destino mudam juntos. | [T31](../telas/index.md#t31) | [RN-EST-TRANSF-06](../estoque/transferencia/transferencia.md#rn-est-transf-06) e [RN-EST-TRANSF-09](../estoque/transferencia/transferencia.md#rn-est-transf-09): tudo ou nada, com usuário e data/hora. |
| 8 | Ver a confirmação. Para peça de patrimônio, há a `Janela · Peça transferida`. | [T31 Transferência concluída](../telas/index.md#t31) | [RN-EST-TRANSF-10](../estoque/transferencia/transferencia.md#rn-est-transf-10): fica no histórico. |

### Em massa

As telas da importação são as `T20 · Importar CSV`. Elas servem para «Cadastre itens novos e transfira itens de local em massa.»

| # | Passo | Tela | Regra |
|---|---|---|---|
| 1 | Na Transferência, clicar em "Importar CSV". | [T31](../telas/index.md#t31) | [RN-EST-TRANSF-11](../estoque/transferencia/transferencia.md#rn-est-transf-11): o botão serve para transferir em massa (#20). |
| 2 | Escolher o que importar: itens e transferências, só itens ou só transferências. Enviar o arquivo. Há "Baixar modelo". | [`T20 · Importar CSV · Arquivo`](../telas/index.md#t20) | CSV com ponto e vírgula, até 10 MB. |
| 3 | Conferir as linhas antes de confirmar. | [`T20 · Importar CSV · Conferência`](../telas/index.md#t20) | Nada muda antes da confirmação. Linhas com erro ou em revisão ficam de fora. Exemplo de erro: «Acima do saldo: MS04 tem 2 caixas.» |
| 4 | Confirmar a importação das linhas prontas. | [`T20 · Importar CSV · Conferência`](../telas/index.md#t20) | Importação parcial: as outras linhas são corrigidas no arquivo e importadas de novo. «linhas já importadas não se repetem» |
| 5 | Ver o resultado: lote CSV e relatório. | [`T20 · Importar CSV · Concluída`](../telas/index.md#t20) | As transferências ficam no histórico. |

## Em aberto

- **Colunas do CSV:** as telas não mostram a lista completa de colunas. Fontes: [#20](https://github.com/SouJavaBrasilia/SesiLab/issues/20) e Penpot T20. Pergunte ao time na issue.
- **Exportar os itens de um local:** a [reunião de 10/12](../Resumo%20da%20reuni%C3%A3o%20%E2%80%93%20Projeto%20SESILAB.md#7-importação-exportação-e-movimentação-em-massa) pediu exportar, mudar o destino e importar. Não há botão para exportar por local. Fonte: [DECISOES §3](../DECISOES.md#3-em-aberto-não-inventar). Pergunte ao time na issue.
- **Importar CSV no patrimônio:** a decisão #20 mantém o botão na transferência, mas a tela T31 Patrimônio não o mostra. Fontes: [DECISOES §2](../DECISOES.md#2-decidido-não-desfazer) e Penpot T31. Pergunte ao time na issue.
- **Estornar uma transferência:** a tela concluída tem o botão. Não se sabe quem pode, até quando, nem o que acontece sem saldo no destino. Fonte: Penpot T31. Pergunte ao time na issue.
- **Kits e reserva:** a reunião fala em transferir itens para uma caixa de preparação e bloquear quantidades. Não há tela. Fonte: DECISOES §3. Pergunte ao time na issue.
- **Mudar uma caixa de ambiente:** não há tela. Fontes: #17 e DECISOES §3. Pergunte ao time na issue.
- **Local de estoque ou de uso contínuo:** a reunião pede a diferença. Hoje só o local tem "Acesso" livre ou restrito. Fonte: DECISOES §3. Pergunte ao time na issue.
- **Empréstimo e devolução de patrimônio:** não há tela. Fonte: DECISOES §3. Pergunte ao time na issue.

## Diagrama

![Transferência entre locais, avulsa e em massa](images/transferencia.svg)

Fonte do diagrama. Depois de editar, gere o SVG de novo com `plantuml -tsvg`.

```plantuml
@startuml
title Transferência entre locais
start
:Abrir a Transferência (T31);
if (Em massa?) then (sim)
  :Clicar em Importar CSV;
  :Escolher o que importar e enviar o CSV (T20 Arquivo);
  :Conferir as linhas, sem mudar nada (T20 Conferência);
  :Confirmar a importação das linhas prontas;
  :Ver lote e relatório (T20 Concluída);
  :Registrar as transferências no histórico;
  if (Ficaram linhas de fora?) then (sim)
    :Corrigir no arquivo e importar de novo;
  else (não)
  endif
  stop
else (não)
endif
:Escolher o item;
if (Patrimônio?) then (sim)
  :Escolher a peça, uma por vez;
  :Escolher o local de destino;
else (não)
  :Escolher origem, destino e quantidade;
  while (Mesmo local ou quantidade acima do saldo?) is (sim)
    :Mostrar o aviso, sem transferir;
    :Corrigir os dados;
  endwhile (não)
endif
:Escrever observação, se quiser;
:Conferir o resultado previsto;
:Clicar em Transferir;
:Atualizar origem e destino juntos;
:Registrar usuário e data/hora;
:Mostrar a confirmação;
stop
@enduml
```
