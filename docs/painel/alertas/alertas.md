---
type: hub
dominio: painel
funcionalidade: alertas
titulo: "Dashboard e alertas de estoque"
resumo: "Visão geral da operação diária e painel de alertas de estoque, previsões de oficinas, tentativas bloqueadas e validade."
palavras_chave: [painel, alertas, estoque, validade, vencimento, oficinas]
---

# Dashboard e alertas de estoque

[Índice](../../index.md) · domínio [painel](../painel.md)

## O que faz

O Controlador de estoque usa o Dashboard para ver a operação diária e o painel T14 para resolver o que exige ação; o Administrador também acessa essas telas. O Dashboard resume prioridades de estoque, oficinas de hoje, tentativas bloqueadas, lotes vencendo e movimentações recentes; o escopo inicial veio da issue [#4](https://github.com/SouJavaBrasilia/SesiLab/issues/4). O painel T14 reúne itens baixos ou zerados, faltas previstas para agendamentos, tentativas bloqueadas e alertas de validade, com atalhos para agir. O comportamento vem de P10 e P15 da #1. A tela não grava os alertas: ela calcula tudo a partir do estoque, das oficinas agendadas, das tentativas bloqueadas e dos lotes.

## Regras

| Id | Regra | Fonte |
|---|---|---|
| <a id="rn-pai-alertas-01"></a>RN-PAI-ALERTAS-01 | O painel T14 mostra os itens consumíveis abaixo do mínimo do item e os itens zerados, por ambiente e local. Mudou: a #1 usava o mínimo da categoria, que a #21 tirou. Comparar o mínimo do item com o saldo total ainda é suposição. | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «itens consumíveis abaixo do mínimo da sua categoria e itens zerados, por ambiente/local»; [decisoes.md](../../decisoes.md#2-decidido-não-desfazer) «A lista de categorias de item não tem estoque mínimo» |
| <a id="rn-pai-alertas-02"></a>RN-PAI-ALERTAS-02 | O painel faz a previsão para os próximos agendamentos (ex.: próximos 7, 15 ou 30 dias). Soma a lista de materiais das oficinas agendadas, em ordem de data, e compara com o saldo nos locais do ambiente de cada agendamento. A #1 dizia só "saldo". Mostra quais itens ficarão insuficientes e para qual agendamento. | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «soma a lista de materiais das oficinas agendadas, por ordem de data, e compara com o saldo»; [Penpot T41](../../telas/index.md#t41) «Ao agendar, o sistema avisa se faltar material no ambiente.»; ver [Agenda](../../oficinas/agenda/agenda.md) |
| <a id="rn-pai-alertas-11"></a>RN-PAI-ALERTAS-11 | A falta de material prevista não impede agendar. Se impede liberar o formulário está em aberto (ver Em aberto). | [Penpot T11](../../telas/index.md#t11) «Falta material. Isso não impede o agendamento.» |
| <a id="rn-pai-alertas-03"></a>RN-PAI-ALERTAS-03 | O painel mostra as tentativas bloqueadas recentes, com item, turma, quantidade pedida e saldo. | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «recentes (item, turma, quantidade pedida × saldo)» |
| <a id="rn-pai-alertas-04"></a>RN-PAI-ALERTAS-04 | O alerta de validade mostra lotes vencidos e lotes que vencem nos próximos 30 dias (padrão). A #1 diz que o prazo é configurável, mas onde configurar e gravar está em aberto. Vale só para itens em que a validade foi informada (P15). | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «lotes vencidos e lotes que vencem nos próximos 30 dias (prazo configurável)»; [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «só para itens em que a validade foi informada» |
| <a id="rn-pai-alertas-05"></a>RN-PAI-ALERTAS-05 | O painel tem atalhos para lançar entrada ou transferência a partir do alerta. Outras ações dependem do alerta: tentativa bloqueada leva a "Ver agendamento"; lote a vencer, a "Ver lote"; lote vencido, a "Dar baixa" com motivo de vencimento. | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «atalhos para lançar entrada ou transferência a partir do alerta»; [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «para o controlador dar baixa com motivo "vencimento"» |
| <a id="rn-pai-alertas-06"></a>RN-PAI-ALERTAS-06 | A validade é opcional na entrada de material (P15). | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «Campo "validade" opcional na entrada de material» |
| <a id="rn-pai-alertas-07"></a>RN-PAI-ALERTAS-07 | Saldo insuficiente trava a retirada; nada é baixado e a tentativa fica registrada para o controlador. | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «Nada é baixado e a tentativa fica registrada para o controlador» |
| <a id="rn-pai-alertas-08"></a>RN-PAI-ALERTAS-08 | A lista de categorias de item não tem estoque mínimo; o mínimo no item ainda é suposição em aberto. | [decisoes.md](../../decisoes.md#2-decidido-não-desfazer) «A lista de categorias de item não tem estoque mínimo» |
| <a id="rn-pai-alertas-09"></a>RN-PAI-ALERTAS-09 | O Dashboard é a visão geral da operação diária, com prioridades de estoque, oficinas de hoje e movimentações recentes. | [Penpot Dashboard](../../telas/index.md) «Prioridades de estoque, oficinas de hoje e movimentações recentes.» |
| <a id="rn-pai-alertas-10"></a>RN-PAI-ALERTAS-10 | O painel de alertas de estoque faz parte das permissões do Controlador de estoque. | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «painel de alertas de estoque» |

## Valores

| Item | Valor ou estado | Fonte |
|---|---|---|
| Janela da previsão | Próximos 7, 15 ou 30 dias; o Penpot abre com "próximos 7 dias". | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) e [Penpot T14](../../telas/index.md#t14) |
| Saldo usado na previsão | Saldo nos locais do ambiente de cada agendamento; a #1 dizia só "saldo". | [Penpot T41](../../telas/index.md#t41) e [Agenda](../../oficinas/agenda/agenda.md) |
| Prazo do alerta de validade | Lotes vencidos e lotes que vencem em até 30 dias (padrão). Configurável segundo a #1, sem controle no T14 nem coluna no banco proposto (ver Em aberto). | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) |
| Validade na entrada | Opcional; o item guarda se é perecível e a validade fica no lote. | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) P15 e `item`/`lote` |
| Tentativas bloqueadas | Últimas 24 horas é o filtro exibido no T14; a tela mostra quantidade solicitada × saldo disponível. | [Penpot T14](../../telas/index.md#t14) |
| Filtros do T14 | Ambiente, local, previsão e "Tipos" (ver Em aberto). | [Penpot T14](../../telas/index.md#t14) |
| Estoque mínimo do item | Opcional no cadastro do item, comparado com o saldo total; suposição, não decisão. | [decisoes.md](../../decisoes.md#3-em-aberto-não-inventar) e [Penpot T21](../../telas/index.md#t21) |
| Categoria do item | Não tem coluna de estoque mínimo desde a #21. | [decisoes.md](../../decisoes.md#2-decidido-não-desfazer) |
| Estados do agendamento | Agendado, liberado, encerrado e cancelado. | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) e `agendamento` |
| Acesso | Controlador de estoque; o Administrador tem as mesmas rotinas e os cadastros. | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) §5 |

## Dados

O banco é uma proposta em revisão. O painel e o Dashboard não têm tabela própria: as colunas Prioridade, Alerta, Ambiente/local, Oficina/período e Situação são calculadas, não gravadas. Os alertas saem destas tabelas:

- `item`: `id`, `codigo`, `nome`, `tipo` (consumível ou patrimônio), `unidade_id`, `categoria_item_id`, `local_sugerido_id`, `descricao`, `perecivel`, `estoque_minimo`, `foto`, `etiqueta`, `cod_protheus`, `referencia`, `ativo`. Aceitam vazio: `categoria_item_id`, `local_sugerido_id`, `descricao`, `estoque_minimo`, `foto`, `etiqueta`, `cod_protheus`, `referencia`.
- `lote`: `id`, `item_id`, `codigo`, `validade`; `validade` aceita vazio quando o item não tem data informada.
- `saldo`: `id`, `item_id`, `local_id`, `lote_id`, `quantidade`; todos obrigatórios. O saldo é por item, local e lote.
- `tentativa_bloqueada`: `id`, `agendamento_id`, `item_id`, `local_id`, `totem_id`, `quantidade_solicitada`, `saldo_no_momento`, `registrada_em`; todos obrigatórios. É a origem das tentativas bloqueadas.
- `oficina_material`: `oficina_id`, `item_id`, `quantidade_prevista`; todos obrigatórios. É a lista de materiais usada na previsão.
- `agendamento`: `id`, `codigo`, `oficina_id`, `turma_id`, `ambiente_id`, `totem_id`, `data`, `hora_inicio`, `hora_fim`, `status`, `codigo_consumo`, `criado_por_id`, `criado_em`, `alterado_por_id`, `alterado_em`, `liberado_por_id`, `liberado_em`, `encerrado_por_id`, `encerrado_em`, `cancelado_por_id`, `cancelado_em`. Aceitam vazio os campos de totem, consumo, alteração, liberação, encerramento e cancelamento.
- `local`: `ambiente_id` liga o saldo ao ambiente; `movimentacao` alimenta as movimentações recentes do Dashboard.

## Telas

| Tela | O que mostra |
|---|---|
| `Dashboard · Visão geral · Operação diária` | Visão geral para Controlador e Administrador: botões Nova entrada e Painel de alertas; cartões Alertas críticos, Oficinas hoje, Tentativas bloqueadas e Lotes vencendo; bloco Agir agora com Entrada, Transferir e Dar baixa; Agenda de hoje e Movimentações recentes. |
| `T14 · Painel de alertas · Estoque + oficinas + validade` ([T14](../../telas/index.md#t14)) | Filtros Ambiente, Local, Previsão e Tipos; abas Baixo ou zerado, Faltas previstas, Tentativas bloqueadas e Validade; botões Pendências da importação e Exportar alertas; tabela Alertas priorizados com Prioridade, Alerta, Ambiente/local, Oficina/período, Situação e Ações (Entrada, Transferir, Ver agendamento, Dar baixa, Ver lote). |

As quatro abas do T14 seguem as regras RN-PAI-ALERTAS-01 a 05.

## Em aberto

- **Onde fica o estoque mínimo, depois da #21?** Fonte: [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) P13, #21 e [decisoes.md §3](../../decisoes.md#3-em-aberto-não-inventar). Hoje é registrado como suposição: no item, comparado com o saldo total, não decisão. O painel não deve fixar isso sozinho; pergunte ao time na issue.
- **O alerta de item sem inventário recente existe no painel?** Fonte: reunião de 10/12 §10, [decisoes.md §3](../../decisoes.md#3-em-aberto-não-inventar). Hoje "Último inventário" só aparece em Novo item; pergunte ao time na issue.
- **Quais valores e limites separam estoque crítico de atenção?** Fonte: [Resumo da reunião](../../resumo-da-reuniao-projeto-sesilab.md#10-dashboard-alertas-e-relatórios). A reunião sugeriu cores, mas não fixou limites; pergunte ao time na issue.
- **A falta de material impede liberar o formulário?** [T10](../../telas/index.md#t10) diz que não impede; [T11](../../telas/index.md#t11), em Agendamento salvo, pede para resolver antes de liberar. Ver [Agenda](../../oficinas/agenda/agenda.md); pergunte ao time na issue.
- **Onde o prazo de validade é configurado, quem configura e onde é gravado?** A #1 diz que é configurável, mas o T14 não tem esse controle e o banco proposto não tem coluna para ele. Pergunte ao time na issue.
- **O filtro "Tipos" do T14 é por tipo de item ou por tipo de alerta?** A tela mostra só "Tipos: todos". Fonte: [Penpot T14](../../telas/index.md#t14). Pergunte ao time na issue.

## Checklist de mudança

1. Conferir as telas `Dashboard · Visão geral · Operação diária` e `T14 · Painel de alertas · Estoque + oficinas + validade` no Penpot.
2. Conferir as tabelas de Dados no banco proposto e em `banco-de-dados-campos.md`.
3. Revisar as regras de mínimo, previsão, tentativas bloqueadas, validade e permissões; não tratar a suposição do estoque mínimo como decisão.
4. Atualizar os hubs de entrada, transferência, baixa, agenda, retirada, itens e relatórios quando um alerta mudar de comportamento.
5. Rodar `python3 scripts/verificar_decisoes.py` e, se necessário, `python3 scripts/verificar_decisoes.py web.penpot`.

## Relacionados

- [Estoque baixo (fluxo F3a)](../../fluxos/estoque-baixo.md): do alerta à reposição, com entrada ou transferência.
- [Entrada de material](../../estoque/entrada/entrada.md): origem dos lotes, da validade e do saldo que o painel lê.
- [Transferência entre locais](../../estoque/transferencia/transferencia.md): um dos atalhos do alerta.
- [Ajuste e baixa](../../estoque/ajuste-baixa/ajuste-baixa.md): baixa de lote vencido e correções de saldo.
- [Agenda e agendamento](../../oficinas/agenda/agenda.md): agendamentos que entram na previsão.
- [Cadastro de oficinas](../../oficinas/cadastro-oficinas/cadastro-oficinas.md): lista de materiais prevista por realização.
- [Retirada no totem](../../oficinas/retirada/retirada.md): gera as tentativas bloqueadas e as retiradas do dia.
- [Catálogo e cadastro de itens](../../estoque/itens/itens.md): tipo, validade e estoque mínimo do item.
- [Unidades de medida e categorias de item](../../cadastros/unidades-categorias/unidades-categorias.md): categoria sem estoque mínimo depois da #21.
- [Relatórios](../relatorios/relatorios.md): consumo, posição de estoque e tentativas bloqueadas por período.
