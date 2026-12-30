---
type: hub
dominio: estoque
funcionalidade: inventario
titulo: "Inventário"
resumo: "Conferência de estoque por local: contar cada item e lote, comparar com o sistema e transformar as diferenças em ajustes."
palavras_chave: [inventário, conferência, contagem, divergência, diferença, ajuste, último inventário, lote, local]
---

# Inventário

[Índice](../../index.md) · domínio [estoque](../estoque.md)

## O que faz

O inventário é a conferência do estoque de um local. O Controlador de estoque conta cada item e informa a quantidade encontrada. O sistema compara a contagem com o saldo, e cada diferença vira um ajuste. Ao fim, a tela mostra quantos itens foram contados e quantos ajustes foram criados. A [issue #1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) colocava o inventário na fase 2; hoje o protótipo já tem as telas de conferência.

## Regras

| Id | Regra | Fonte |
|---|---|---|
| <a id="rn-est-inventario-01"></a>RN-EST-INVENTARIO-01 | A conferência é feita por local. O usuário escolhe o local, conta, e o sistema compara com o saldo. | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «Controlador escolhe o local (ou lê o QR do armário) → conta» |
| <a id="rn-est-inventario-02"></a>RN-EST-INVENTARIO-02 | O inventário é atribuição do Controlador de estoque. | [Reunião, perfis](../../resumo-da-reuniao-projeto-sesilab.md#2-perfis-de-acesso) «Gestão de materiais, entradas, saídas, movimentações e inventários.» |
| <a id="rn-est-inventario-03"></a>RN-EST-INVENTARIO-03 | O Administrador pode tudo o que o Controlador pode, inclusive o inventário. | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «Tudo do controlador + usuários, cadastros auxiliares» |
| <a id="rn-est-inventario-04"></a>RN-EST-INVENTARIO-04 | Cada item do local é contado, e a quantidade encontrada é informada. | [Penpot, conferência](../../telas/index.md) «Conte cada item e informe a quantidade encontrada.» |
| <a id="rn-est-inventario-05"></a>RN-EST-INVENTARIO-05 | Há no máximo uma linha por item e lote em cada conferência. Isso vale também quando o lote da linha está vazio. | [SQL](../../banco/banco-de-dados.sql) «UNIQUE NULLS NOT DISTINCT (inventario_id, item_id, lote_id)» |
| <a id="rn-est-inventario-06"></a>RN-EST-INVENTARIO-06 | Ao concluir, cada diferença vira um ajuste com o motivo "Conferência de estoque". | [Penpot, conferência](../../telas/index.md) «Ao concluir, cada diferença vira um ajuste com o motivo “Conferência de estoque”.» |
| <a id="rn-est-inventario-07"></a>RN-EST-INVENTARIO-07 | A conferência está em andamento ou concluída. A tela permite "Continuar depois". | [SQL](../../banco/banco-de-dados.sql) «CHECK (status IN ('EM_ANDAMENTO', 'CONCLUIDO'))» |
| <a id="rn-est-inventario-08"></a>RN-EST-INVENTARIO-08 | O ajuste é uma movimentação, e toda movimentação tem um usuário. | [DECISOES §2](../../decisoes.md#2-decidido-não-desfazer) «Toda movimentação tem um usuário.» |
| <a id="rn-est-inventario-09"></a>RN-EST-INVENTARIO-09 | A linha contada pode apontar para a movimentação do ajuste. Uma movimentação não se repete em duas linhas. | [SQL](../../banco/banco-de-dados.sql) «ADD FOREIGN KEY (movimentacao_id) REFERENCES movimentacao (id)» |
| <a id="rn-est-inventario-10"></a>RN-EST-INVENTARIO-10 | O último inventário é calculado a partir das conferências e não é gravado no item. Onde ele aparece está [em aberto](#em-aberto). | [Campos do banco](../../banco/banco-de-dados-campos.md); [Reunião, inventário](../../resumo-da-reuniao-projeto-sesilab.md#6-inventário) «Permitir atualizar essa informação durante as conferências.» |
| <a id="rn-est-inventario-11"></a>RN-EST-INVENTARIO-11 | O ajuste, como toda movimentação, aponta para um lote ou para uma peça de patrimônio, nunca os dois. O ajuste de consumível exige lote. | [SQL](../../banco/banco-de-dados.sql) «CHECK (num_nonnulls(lote_id, bem_patrimonial_id) = 1)» |

## Valores

| O quê | Valor | Fonte |
|---|---|---|
| Estado da conferência | `EM_ANDAMENTO` ou `CONCLUIDO`; obrigatório | SQL |
| Quantidade no sistema | Obrigatória, até 3 casas decimais | SQL |
| Quantidade contada | Opcional no banco, até 3 casas decimais; na tela, item sem contagem fica "Falta contar" e "Pendente" | SQL e Penpot |
| Situação na tela | Exemplos: "Confere", "Pendente" e a diferença, como "−0,5 rolo" | Penpot |
| Lote | A linha da conferência aceita lote vazio; no banco, saldo e ajuste de consumível exigem lote. As telas mostram estoque "sem lote" ([em aberto](#em-aberto)) | SQL e Penpot |
| Motivo do ajuste | "Conferência de estoque" | Penpot |
| Frequência | Periódica, aproximadamente anual, segundo comentário na reunião; não é regra definida | [Reunião](../../resumo-da-reuniao-projeto-sesilab.md#6-inventário) |

## Dados

O banco é uma **proposta em revisão** ([SQL](../../banco/banco-de-dados.sql)).

### Tabela `inventario` (a conferência)

| Coluna | Guarda | Aceita vazio |
|---|---|---|
| `id` | Identificador, gerado por padrão | Não |
| `local_id` | Local conferido (`local`) | Não |
| `status` | `EM_ANDAMENTO` ou `CONCLUIDO` | Não |
| `feito_por_id` | Usuário que fez a conferência (`usuario`) | Não |
| `iniciado_em` | Data e hora de início | Não |
| `concluido_em` | Data e hora de conclusão | Sim |

### Tabela `inventario_item` (cada linha contada)

| Coluna | Guarda | Aceita vazio |
|---|---|---|
| `id` | Identificador, gerado por padrão | Não |
| `inventario_id` | Conferência da linha (`inventario`) | Não |
| `item_id` | Item contado (`item`) | Não |
| `lote_id` | Lote contado (`lote`); o ajuste de consumível exige um lote | Sim |
| `quantidade_sistema` | Quantidade que o sistema registra | Não |
| `quantidade_contada` | Quantidade encontrada | Sim |
| `movimentacao_id` | Movimentação do ajuste (`movimentacao`); valor único | Sim |

A combinação `inventario_id`, `item_id` e `lote_id` não se repete.

A data do último inventário não é uma coluna de `item`: ela é calculada ([campos do banco](../../banco/banco-de-dados-campos.md)).

## Telas

As telas não têm número T. Os textos abaixo vêm do protótipo lido em 29/12/2026; os nomes e as quantidades são exemplos. O texto lido não traz mensagem de erro.

| Tela | O que mostra |
|---|---|
| `Inventário · Conferência do local` | Caminho "Operação › Locais e mapa › M01 › Conferência". Totais: "Itens no local", "Contados" e "Com diferença". Lista "Itens para contar" com Item, Lote, No sistema, Contado, Diferença e Situação. Ações: "Continuar depois" e "Concluir conferência". Aviso de que cada diferença vira ajuste. |
| `Inventário · Concluído` | Mensagem "Conferência concluída". Local, "Feita por", data e hora, "Itens contados" e "Ajustes criados". Lista a diferença ajustada. Ações: "Ver ajuste no histórico", "Baixar relatório" e "Voltar para M01". |

## Em aberto

- **Último inventário no detalhe do item e alerta de item sem conferência.** [DECISOES §3](../../decisoes.md#3-em-aberto-não-inventar) diz que o campo "Só aparece em Novo item". A tela `Inventário · Concluído` diz que "A data desta conferência aparece como “Último inventário” em cada item." A [reunião](../../resumo-da-reuniao-projeto-sesilab.md#6-inventário) pede a data na consulta e a identificação de itens sem conferência há muito tempo. Pergunte ao time na issue.
- **Estoque "sem lote".** As telas mostram estoque "sem lote" (ex.: Jumper em M01, na [T22](../../telas/index.md#t22)), mas o [banco](../../banco/banco-de-dados.sql) exige lote no saldo. É um lote sem validade com outro rótulo ou existe saldo sem lote? Como conferir e ajustar esse item? Pergunte ao time na issue.
- **Conferência de patrimônio.** `inventario_item` não tem coluna para a peça de patrimônio. Um ajuste sem lote exigiria a peça (RN-EST-INVENTARIO-11). As fontes não dizem como conferir patrimônio. Pergunte ao time na issue.
- **Concluir com itens pendentes.** As telas e o SQL não dizem se é permitido, nem o que acontece com o item não contado. Pergunte ao time na issue.
- **Movimentação durante a conferência.** As fontes não dizem o que acontece se o saldo mudar antes da conclusão. Pergunte ao time na issue.
- **Início pelo QR Code.** A [issue #1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) cita a leitura do QR do armário. As duas telas de conferência não mostram essa ação. Pergunte ao time na issue.

## Checklist de mudança

- [ ] Telas: conferir `Inventário · Conferência do local` e `Inventário · Concluído`.
- [ ] Tabelas: conferir `inventario` e `inventario_item`, e as ligações com `local`, `usuario`, `item`, `lote` e `movimentacao`.
- [ ] Ajuste: conferir a exigência de lote ou peça em `movimentacao` e o lote em `saldo`.
- [ ] Regras: revisar as RN-EST-INVENTARIO e [decisoes.md](../../decisoes.md).
- [ ] Outros assuntos: conferir o efeito em ajustes, histórico de movimentações, itens ("Último inventário", que é calculado) e locais.
- [ ] Rodar `python3 scripts/verificar_decisoes.py`.

## Relacionados

- [Domínio estoque](../estoque.md): reúne as funcionalidades ligadas ao saldo, aos ajustes e ao histórico.
- [Fluxo F4, na issue #1](https://github.com/SouJavaBrasilia/SesiLab/issues/1): origem do inventário periódico.
- [Reunião de 10/12, inventário](../../resumo-da-reuniao-projeto-sesilab.md#6-inventário): pedidos sobre a data da última conferência.
- [Telas](../../telas/index.md): índice das telas do protótipo.
