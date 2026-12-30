---
type: hub
dominio: painel
funcionalidade: relatorios
titulo: "Relatórios"
resumo: "Consumo por turma e por oficina, posição de estoque por local e tentativas bloqueadas, com exportação."
palavras_chave: [relatórios, consumo, turma, agendamento, oficina, posição de estoque, saldo, tentativas bloqueadas, exportar, PDF, Excel, CSV]
---

# Relatórios

[Índice](../../index.md) · domínio [painel](../painel.md)

## O que faz

Os relatórios mostram o consumo por turma e agendamento (T50) e a média de material por oficina (T51). Mostram também a posição de estoque por ambiente e local (T52) e as tentativas bloqueadas por falta de saldo (T53). O Controlador de estoque usa os relatórios, e o Administrador pode tudo o que o Controlador pode. Servem para acompanhar o consumo, planejar compras e repor o que falta. Os resultados dependem dos filtros de cada tela e das movimentações registradas.

## Regras

| Id | Regra | Fonte |
|---|---|---|
| <a id="rn-pai-rel-01"></a>RN-PAI-REL-01 | Os relatórios fazem parte do perfil Controlador de estoque. O Administrador também tem acesso. A turma não tem login. | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «**painel de alertas de estoque**; etiquetas; inventário; relatórios» |
| <a id="rn-pai-rel-02"></a>RN-PAI-REL-02 | O consumo por turma ou agendamento (T50) filtra por período, oficina e categoria. Exporta Excel e PDF. A tela também mostra Turma e Agendamento. | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «Consumo por turma / por agendamento** — período, oficina, categoria; exporta Excel/PDF.» |
| <a id="rn-pai-rel-03"></a>RN-PAI-REL-03 | O consumo por oficina (T51) traz a média de material por realização, como base para compras. | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «Consumo por oficina** — média de material por realização (base para planejar compras).» |
| <a id="rn-pai-rel-04"></a>RN-PAI-REL-04 | Na tela atual, a média por oficina é comparada com o material previsto. | [Penpot T51](../../telas/index.md#t51) «Média de material por realização, comparada com o previsto.» |
| <a id="rn-pai-rel-05"></a>RN-PAI-REL-05 | A posição de estoque (T52) é vista por ambiente e local. | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «Posição de estoque** por ambiente/local (equivale à "Lista Geral" que hoje está vazia).» |
| <a id="rn-pai-rel-06"></a>RN-PAI-REL-06 | Em T52, o mínimo é do item e é comparado com o saldo total, não com o saldo de cada local. Mudou: a P13 punha o mínimo na categoria, e a #21 o tirou da lista de categorias. É uma suposição (ver Em aberto). | [Penpot T52](../../telas/index.md#t52) «O mínimo é comparado com o saldo total do item.» |
| <a id="rn-pai-rel-07"></a>RN-PAI-REL-07 | O relatório de tentativas bloqueadas (T53) mostra, por período, os itens que mais faltaram nas oficinas. | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «Tentativas bloqueadas por período** — itens que mais faltaram nas oficinas.» |
| <a id="rn-pai-rel-08"></a>RN-PAI-REL-08 | Uma tentativa bloqueada não muda o saldo. | [Penpot T53](../../telas/index.md#t53) «Bloqueios não alteram o saldo. Reponha os itens que se repetem.» |
| <a id="rn-pai-rel-09"></a>RN-PAI-REL-09 | T52 também lista patrimônio. Ele não é guardado em `saldo`: as peças são contadas em `bem_patrimonial`. | [Banco proposto](../../banco/banco-de-dados.sql) «Patrimônio é contado em bem_patrimonial, nunca em saldo» |

## Valores

| O que | Valor | Fonte |
|---|---|---|
| Exportação em T50 e T51 | PDF e Excel | Penpot T50, T51 |
| Exportação em T52 | botão "Exportar posição"; o formato não é informado | Penpot T52 |
| Exportação em T53 | CSV | Penpot T53 |
| Filtros de T50 | Período, Turma, Agendamento, Oficina, Categoria | Penpot T50 |
| Filtros de T51 | período, Ambiente, Oficina | Penpot T51 |
| Filtros de T52 | busca por item ou categoria, Ambiente, Local, Categoria, Situação | Penpot T52 |
| Filtros de T53 | período, Ambiente, Oficina, Turma | Penpot T53 |
| Situações em T52 | os exemplos mostram OK, Zerado e Lote vencido; há também o contador "Abaixo do mínimo" | Penpot T52 |
| Situação hoje em T53 | os exemplos mostram Zerado, Com saldo e Abaixo do mínimo | Penpot T53 |
| Lotes em validade (T52) | "Vencidos ou em 30 dias" | Penpot T52 |
| Validade de patrimônio (T52) | "Não se aplica" | Penpot T52 |

## Dados

O banco é uma proposta em revisão. O mapeamento das telas está em [banco-de-dados-campos.md](../../banco/banco-de-dados-campos.md), e as tabelas estão em [banco-de-dados.sql](../../banco/banco-de-dados.sql). A tabela abaixo traz os dados mapeados para os relatórios. Se cada coluna aceita vazio não foi conferido nesta página; veja o SQL.

| Tela | Tabela e colunas | O que guardam ou para que servem |
|---|---|---|
| T50 | `movimentacao`: todas as colunas (`movimentacao.*`), entre elas `registrada_em`, `item_id`, `quantidade`, `local_origem_id` e `usuario_id` | Data e hora do registro, item, quantidade, local de origem e usuário. |
| T50 | `item`: `categoria_item_id` | Categoria do item. |
| T52 | `saldo`: todas as colunas (`saldo.*`) | Saldo de item consumível. |
| T52 | `local`: `ambiente_id` | Ambiente do local. |
| T52 | `item`: `unidade_id`, `estoque_minimo` | Unidade de medida e mínimo do item. |
| T52 | `lote`: `validade` | Validade do lote. |
| T52 | `bem_patrimonial`: `local_id`, `situacao` | Local e situação de cada peça de patrimônio, para contá-las. |
| T51 | calculado, não gravado | Os valores do relatório são calculados. |
| T53 | `tentativa_bloqueada`: `agendamento_id`, `item_id`, `local_id`, `totem_id`, `quantidade_solicitada`, `saldo_no_momento`, `registrada_em` | Origem do relatório: cada bloqueio gravado (todas obrigatórias). Os totais são calculados a partir dele, não gravados. |
| T53 | `agendamento`: `turma_id`, `oficina_id` | Turma e oficina de cada bloqueio, pelo `agendamento_id`. |

## Telas

| Tela | O que mostra |
|---|---|
| [`T50 · Consumo por turma e agendamento · C-014`](../../telas/index.md#t50) | Filtros de período, turma, agendamento, oficina e categoria. Totais de itens consumidos, retiradas e estornos. Detalhe com Hora, Item, Categoria, Quantidade, Local e Registro (quem registrou ou liberou). Ações: Exportar PDF e Exportar Excel. |
| [`T51 · Consumo por oficina`](../../telas/index.md#t51) | Filtros de período, ambiente e oficina. Totais de realizações, itens consumidos e média por realização. Por oficina: itens por realização, material mais usado, previsto × real e "Ver oficina". Lista dos materiais mais consumidos. Ações: Exportar PDF e Exportar Excel. |
| [`T52 · Posição de estoque · Por ambiente e local`](../../telas/index.md#t52) | Totais de posições item + local, abaixo do mínimo, zerados e lotes em validade. Colunas: Item, Ambiente / local, Unidade, Saldo, Mínimo do item, Próxima validade, Situação e Ações. Lista consumíveis e patrimônio. Ações: Exportar posição, Entrada, Registrar entrada, Transferir, Ver lotes e Baixa. |
| [`T53 · Tentativas bloqueadas por período`](../../telas/index.md#t53) | Totais de itens que faltaram e oficinas afetadas. Colunas: Item e local, Tentativas, Pedido, Disponível, Oficina e turma, Situação hoje. Ações: Exportar CSV e Painel de alertas. |

## Em aberto

Para cada ponto, pergunte ao time na issue.

- **Estoque mínimo.** Depois da #21, está no item e é comparado com o saldo total. É suposição, não decisão. Fonte: [DECISOES §3](../../decisoes.md#3-em-aberto-não-inventar).
- **Sobras.** A P9 diz que não voltam ao estoque. A reunião pede registrar o que voltou. A resposta afeta o cálculo do consumo. Fonte: [DECISOES §3](../../decisoes.md#3-em-aberto-não-inventar).
- **Perfil Usuário.** A reunião fala em consulta e retirada, mas a P2 só prevê dois logins. Não está definido se esse perfil vê relatórios. Fonte: [DECISOES §3](../../decisoes.md#3-em-aberto-não-inventar).
- **Cálculos de T50 e T51.** As fontes não dizem como os estornos entram no consumo, como se somam unidades diferentes nem como se calcula "previsto × real". Fonte: Penpot T50 e T51.
- **Formato de "Exportar posição".** A tela não informa. Fonte: Penpot T52.
- **Prazo de validade.** T52 mostra 30 dias. A #1 diz que o prazo do alerta de validade do T14 é configurável, mas não diz onde se configura nem se vale para T52. O T14 não tem esse controle e o banco proposto não tem coluna para o prazo. Fonte: [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1).

## Checklist de mudança

- Conferir as telas T50 a T53: filtros, colunas, totais e botões de exportação.
- Conferir no [banco proposto](../../banco/banco-de-dados.sql) e no [mapeamento de campos](../../banco/banco-de-dados-campos.md) se os dados usados existem.
- Em T52, contar patrimônio em `bem_patrimonial`, nunca em `saldo`.
- Conferir as regras RN-PAI-REL desta página e a [DECISOES](../../decisoes.md#2-decidido-não-desfazer).
- Não voltar o estoque mínimo para a categoria (#21).
- Ver o impacto em movimentações, oficinas, agendamentos e painel de alertas.
- Rodar `python3 scripts/verificar_decisoes.py`.

## Relacionados

- [Domínio painel](../painel.md): visão do conjunto.
- [Índice de telas](../../telas/index.md): T50 a T53; T14 (alertas) e T54 (auditoria) são telas próximas.
- [HU20, histórico de movimentações](../../historia-de-usuario.md#hu20--histórico-de-movimentações): registros por trás do consumo.
- [HU15, cadastro de oficinas](../../historia-de-usuario.md#hu15--cadastro-de-oficinas): origem do material previsto.
- [HU21, agendamento de oficina](../../historia-de-usuario.md#hu21--cadastro-de-agendamento-de-oficina): liga o consumo à turma.
