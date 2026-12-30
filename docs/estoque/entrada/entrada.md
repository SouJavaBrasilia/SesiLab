---
type: hub
dominio: estoque
funcionalidade: entrada
titulo: "Entrada de material, lotes e saldo"
resumo: "Registro da chegada de material em um local (T30), com campo de validade, lotes, saldo por local e entrada de patrimônio por peça."
palavras_chave: [entrada, reposição, recebimento, lote, validade, vencimento, saldo, quantidade, patrimônio, T30]
---

# Entrada de material, lotes e saldo

[Índice](../../index.md) · domínio [estoque](../estoque.md)

## O que faz

O Controlador de estoque registra na T30 o material que chega a um local. O Admin pode tudo o que o Controlador pode ([#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1), perfis). A entrada atualiza o saldo na hora e fica no histórico. O formulário muda conforme o item: consumível pede quantidade e tem o campo de validade, que a tela marca como opcional; patrimônio pede a quantidade de peças. O saldo de consumível é guardado por item, local e lote; patrimônio é contado por peça, sem saldo nem lote.

## Regras

| Id | Regra | Fonte |
|---|---|---|
| <a id="rn-est-entrada-01"></a>RN-EST-ENTRADA-01 | O saldo de um item só nasce pela entrada, não pelo cadastro. | [DECISOES §2](../../decisoes.md#2-decidido-não-desfazer) «O saldo nasce só na entrada» |
| <a id="rn-est-entrada-02"></a>RN-EST-ENTRADA-02 | A entrada é feita em um local, e o saldo é atualizado na hora. | [Penpot T30](../../telas/index.md#t30) «Registre a entrada de um item em um local. O saldo é atualizado na hora.» |
| <a id="rn-est-entrada-03"></a>RN-EST-ENTRADA-03 | Data, hora e usuário são automáticos. A Data de Entrada não é digitada. | [Penpot T30](../../telas/index.md#t30) «Data, hora e usuário são registrados automaticamente.» |
| <a id="rn-est-entrada-04"></a>RN-EST-ENTRADA-04 | Toda movimentação tem um usuário responsável. | [DECISOES §2](../../decisoes.md#2-decidido-não-desfazer) «Toda movimentação tem um usuário» |
| <a id="rn-est-entrada-05"></a>RN-EST-ENTRADA-05 | Validades diferentes do mesmo item no mesmo local ficam separadas. Se entradas de mesma validade usam sempre o mesmo lote está [em aberto](#em-aberto). A entrada de patrimônio não gera lote: registra as peças. | [HU17](../../historia-de-usuario.md) «Entradas com validade diferente do mesmo item no mesmo local ficam separadas»; [SQL](../../banco/banco-de-dados.sql) «mov_lote_ou_peca CHECK (num_nonnulls(lote_id, bem_patrimonial_id) = 1)» |
| <a id="rn-est-entrada-06"></a>RN-EST-ENTRADA-06 | Na T30, o campo de validade aparece como opcional. Se ele é obrigatório para item perecível está [em aberto](#em-aberto). O saldo de consumível é separado por lote; sem validade, o lote fica com a validade vazia. | [#1, P15](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «o saldo é guardado por lote (com ou sem validade)» |
| <a id="rn-est-entrada-07"></a>RN-EST-ENTRADA-07 | A tela pede a validade em mês/ano. O lote vence no último dia desse mês. | [Penpot T30](../../telas/index.md#t30) «O lote vence no último dia do mês informado.» |
| <a id="rn-est-entrada-08"></a>RN-EST-ENTRADA-08 | A quantidade tem de ser maior que zero. Validações de quantidade são pedidas na [#5](https://github.com/SouJavaBrasilia/SesiLab/issues/5). | [Penpot T30](../../telas/index.md#t30) «Informe uma quantidade maior que zero.» |
| <a id="rn-est-entrada-09"></a>RN-EST-ENTRADA-09 | Se a unidade não permite fração, a quantidade tem de ser inteira. Senão, a entrada não é registrada. | [Penpot T30](../../telas/index.md#t30) «A unidade “caixa” não permite fração. Informe um número inteiro de caixas.» |
| <a id="rn-est-entrada-10"></a>RN-EST-ENTRADA-10 | A quantidade é informada na unidade do item. Mudou em relação à #1, que listava unidade como campo da entrada. | [Penpot T30](../../telas/index.md#t30) «Informe a quantidade na unidade do item.» |
| <a id="rn-est-entrada-11"></a>RN-EST-ENTRADA-11 | No patrimônio, cada peça é registrada em separado: um registro em `bem_patrimonial` e uma movimentação de entrada de quantidade 1. Não usa saldo nem lote. | [Penpot T30](../../telas/index.md#t30) «Cada peça é registrada em separado.»; [SQL](../../banco/banco-de-dados.sql) «Patrimônio é contado em bem_patrimonial, nunca em saldo», «mov_uma_peca CHECK (bem_patrimonial_id IS NULL OR abs(quantidade) = 1)» |
| <a id="rn-est-entrada-12"></a>RN-EST-ENTRADA-12 | O nº de patrimônio é opcional na entrada. Pode ser informado depois. | [DECISOES §2](../../decisoes.md#2-decidido-não-desfazer) «O nº de patrimônio é opcional.» |
| <a id="rn-est-entrada-13"></a>RN-EST-ENTRADA-13 | O nº de patrimônio preenchido não pode se repetir. Várias peças podem ficar sem número: a coluna aceita vazio, e o `UNIQUE` do PostgreSQL permite vários nulos. | [Penpot T30](../../telas/index.md#t30) «Pode ser informado depois. Não pode se repetir.»; [SQL](../../banco/banco-de-dados.sql) «numero_patrimonio text UNIQUE,» |
| <a id="rn-est-entrada-14"></a>RN-EST-ENTRADA-14 | Há um só saldo de consumível para cada combinação de item, local e lote. | [SQL](../../banco/banco-de-dados.sql) «UNIQUE (item_id, local_id, lote_id)» |
| <a id="rn-est-entrada-15"></a>RN-EST-ENTRADA-15 | O saldo nunca fica negativo. | [SQL](../../banco/banco-de-dados.sql) «ADD CONSTRAINT saldo_nao_negativo CHECK (quantidade >= 0)» |
| <a id="rn-est-entrada-16"></a>RN-EST-ENTRADA-16 | Na retirada, sai primeiro o lote que vence antes, e os sem validade saem por último. Lotes vencidos vão ao painel (T14) para baixa. Se o totem pode entregar um lote vencido está em aberto (ver [retirada](../../oficinas/retirada/retirada.md)). | [#1, F6](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «o sistema baixa primeiro o lote que **vence antes**», «Lotes vencidos aparecem no painel (T14) para o controlador dar baixa» |
| <a id="rn-est-entrada-17"></a>RN-EST-ENTRADA-17 | Na carga inicial, o saldo das planilhas entra como movimentação de entrada. Linhas com erro viram pendências. | [#1, §8](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «registrado como movimentação **ENTRADA — carga inicial**» |
| <a id="rn-est-entrada-18"></a>RN-EST-ENTRADA-18 | Vale para toda operação que baixa saldo: o código subtrai em um só `UPDATE`, sem ler antes, e só se `quantidade >= :q`. Assim duas operações simultâneas não usam a mesma quantidade. Zero linhas alteradas significa saldo insuficiente. | [SQL](../../banco/banco-de-dados.sql) «UPDATE saldo SET quantidade = quantidade - :q WHERE id = :id AND quantidade >= :q», «0 linhas alteradas = saldo insuficiente.» |
| <a id="rn-est-entrada-19"></a>RN-EST-ENTRADA-19 | O banco não obriga a validade, nem para item perecível: `lote.validade` aceita vazio e nenhuma restrição a liga a `item.perecivel`. | [SQL](../../banco/banco-de-dados.sql) «codigo text NOT NULL, validade date,» |

## Valores

| O quê | Valor | Fonte |
|---|---|---|
| Item | Obrigatório (`Nome do item *`), com busca por nome, categoria ou código | Penpot T30 |
| Local | Obrigatório (`Local *`) | Penpot T30 |
| Quantidade (consumível) | Obrigatória, maior que zero; inteira se a unidade não permite fração | Penpot T30 |
| Quantidade de peças (patrimônio) | Obrigatória (`Quantidade de peças *`); cada peça é uma movimentação de quantidade 1 | Penpot T30 Patrimônio, SQL |
| Unidade | Vem do item | Penpot T30 |
| Validade | Só consumível; opcional na T30, em mês/ano; em branco se não se aplicar. No perecível, obrigatoriedade em aberto | Penpot T30, #1 P15 |
| Lote | Validades diferentes ficam separadas; com a mesma validade, o uso do mesmo lote está em aberto | HU17, #1 T30 |
| Observação | Sem `*`; na de patrimônio aparece como opcional | Penpot T30 |
| Nº de patrimônio | Opcional, um por peça; várias peças podem ficar sem número, e número preenchido não se repete | DECISOES §2, Penpot T30, SQL |
| Data, hora e usuário | Automáticos | Penpot T30 |
| Saldo (consumível) | `numeric(12,3)`, zero ou mais | SQL |

## Dados

Proposta em revisão: [banco-de-dados.sql](../../banco/banco-de-dados.sql).

**`lote`** (consumível; um código não se repete dentro do mesmo item)

| Coluna | Guarda | Aceita vazio |
|---|---|---|
| `id` | Identificador do lote | Não |
| `item_id` | Item do lote | Não |
| `codigo` | Código do lote | Não |
| `validade` | Data de validade; vazia no lote sem validade | Sim |

**`saldo`** (consumível; um registro por item, local e lote)

| Coluna | Guarda | Aceita vazio |
|---|---|---|
| `id` | Identificador do saldo | Não |
| `item_id` | Item | Não |
| `local_id` | Local onde está | Não |
| `lote_id` | Lote, que tem de ser do mesmo item | Não |
| `quantidade` | Quantidade em saldo | Não |

**`bem_patrimonial`**: um registro por peça de patrimônio. Peças nunca entram em `saldo`.

**`movimentacao`**: registra a entrada. Só as colunas ligadas a estas regras; as demais, e as de `bem_patrimonial`, estão no SQL.

| Coluna | Guarda | Aceita vazio |
|---|---|---|
| `lote_id` | Lote, no consumível | Sim, quando há peça |
| `bem_patrimonial_id` | Peça, no patrimônio | Sim, quando há lote |
| `quantidade` | Quantidade movimentada; com peça, o valor absoluto é 1 | Ver SQL |
| `usuario_id` | Usuário responsável | Não |

Cada movimentação tem um lote ou uma peça, nunca os dois.

## Telas

| Tela | O que mostra |
|---|---|
| `T30 · Entrada de material` ([T30](../../telas/index.md#t30)) | Item, local, quantidade, validade e observação. Resumo do saldo no local e total (antes e depois), estoque mínimo e situação do item. Botões `Cancelar` e `Registrar entrada`. |
| `T30 · Entrada de material · Patrimônio` ([T30](../../telas/index.md#t30)) | Item, local, quantidade de peças, um nº de patrimônio por peça e observação. Resultado previsto. Avisa: «Patrimônio não aparece no formulário de retirada.» |
| `T30 · Entrada · Erro quantidade` ([T30](../../telas/index.md#t30)) | Fração em unidade inteira. Mensagem: «Não foi possível registrar a entrada. Corrija o campo destacado e tente novamente.» Sugere pedir a um administrador para revisar a unidade. |
| `T30 · Entrada · Quantidade zero` ([T30](../../telas/index.md#t30)) | Quantidade 0, com «Informe uma quantidade maior que zero.» O resumo indica que não há alteração no saldo. |
| `T30 · Entrada · Sucesso` ([T30](../../telas/index.md#t30)) | Detalhe do item com o aviso de entrada registrada, saldo antes e depois, saldo por local, lotes e validade, última entrada e movimentações. Botões `Editar`, `Transferir`, `Registrar entrada` e `Estornar última entrada (com motivo)`. |
| `Janela · Entrada registrada` | «O saldo do local foi atualizado e a entrada está no histórico.» Botão `Fechar`. |

## Em aberto

- **Estoque mínimo:** onde ele fica depois da #21? A #1 (P13) punha na categoria. A T30 mostra um mínimo no item, mas [DECISOES §3](../../decisoes.md#3-em-aberto-não-inventar) diz que isso é suposição. Pergunte ao time na issue.
- **Mesma validade, mesmo lote?** A [#1, T30](https://github.com/SouJavaBrasilia/SesiLab/issues/1) diz «Cada entrada gera um lote.» O exemplo da T30 soma a validade 08/2027 no lote 2027-08. A mesma validade usa sempre o mesmo lote? Pergunte ao time na issue.
- **Código do lote e entrada sem validade:** as fontes não dizem como o código do lote é formado. Também não dizem se entradas sem validade se somam em um mesmo lote. Pergunte ao time na issue.
- **O que significa "Sem lote":** as telas mostram saldo "Sem lote" (T30) e também lote "Sem validade" (T22). A T22 traz "sem lote" e "1 lote" em itens sem validade. O banco exige lote em todo saldo («lote_id bigint NOT NULL»). Pergunte ao time na issue.
- **Validade no item perecível:** a T30 mostra o campo como opcional e a [#1, P15](https://github.com/SouJavaBrasilia/SesiLab/issues/1) diz «sem ser obrigatória». A T21 diz «a data é pedida em cada entrada». A data é obrigatória ou só solicitada? Até a resposta, não crie a obrigação. Pergunte ao time na issue.
- **Lote vencido no totem:** as fontes não decidem se a retirada pode entregar um lote vencido ([retirada](../../oficinas/retirada/retirada.md)). Pergunte ao time na issue.
- **Usuário da carga inicial:** a [#1, §8](https://github.com/SouJavaBrasilia/SesiLab/issues/1) fala em usuário "importação". O banco exige um usuário cadastrado, com perfil Administrador ou Controlador. Não está decidido qual usuário fica gravado (ver [importação](../importacao/importacao.md)). Pergunte ao time na issue.
- **Estorno da última entrada:** a tela tem o botão e pede motivo. As fontes lidas não dizem quem pode estornar, até quando, nem o que acontece se o saldo já foi usado. Pergunte ao time na issue.

## Checklist de mudança

- Telas: conferir as seis acima.
- Banco: conferir `lote`, `saldo`, `bem_patrimonial`, `movimentacao` e suas restrições.
- Regras: conferir [DECISOES](../../decisoes.md#2-decidido-não-desfazer) (#22, P6 e nº de patrimônio).
- Outros hubs: avaliar o efeito em catálogo de itens, locais, transferência, retirada, importação e histórico.
- Rodar `python3 scripts/verificar_decisoes.py`.

## Relacionados

- [Domínio estoque](../estoque.md): visão geral.
- [Importação](../importacao/importacao.md): carga inicial e usuário gravado.
- [Retirada](../../oficinas/retirada/retirada.md): ordem de saída dos lotes e lote vencido.
- [Índice de telas, T30](../../telas/index.md#t30): telas da entrada.
- [#1, fluxos F3 e F6](https://github.com/SouJavaBrasilia/SesiLab/issues/1): reposição e validade.
- [#5](https://github.com/SouJavaBrasilia/SesiLab/issues/5): protótipo do registro de entrada e das validações.
- [Reunião de 10/12, movimentações](../../resumo-da-reuniao-projeto-sesilab.md#5-controle-de-estoque-e-movimentações): pede registro da quantidade e da data de entrada.
