---
type: hub
dominio: oficinas
funcionalidade: agenda
titulo: "Agenda e agendamento de oficinas"
resumo: "Como agendar, editar, cancelar, liberar e encerrar oficinas, com agenda por dia, semana e lista e aviso de falta de material."
palavras_chave: [agenda, agendamento, oficina, turma, ambiente, horário, cancelar, liberar formulário, totem, calendário]
---

# Agenda e agendamento de oficinas

[Índice](../../index.md) · domínio [oficinas](../oficinas.md)

## O que faz

O Controlador de estoque ou o Administrador agenda uma oficina para uma turma, com ambiente, data e horário. O material retirado durante a oficina é atribuído a essa turma. A agenda mostra as realizações, a situação de cada uma e a falta de material. A partir dela se agenda, edita, cancela, libera o formulário no totem e encerra.

## Regras

| Id | Regra | Fonte |
|---|---|---|
| <a id="rn-ofi-agenda-01"></a>RN-OFI-AGENDA-01 | Campos todos obrigatórios: turma ativa, oficina, ambiente interno, data, hora de início e de fim. O ambiente vem preenchido com o da oficina. Agendamento novo nasce como Agendado. | [HU21](../../HISTORIA-DE-USUARIO.md#hu21--cadastro-de-agendamento-de-oficina) «Campos (todos obrigatórios)» «Agendamento novo nasce com a situação Agendado.» |
| <a id="rn-ofi-agenda-02"></a>RN-OFI-AGENDA-02 | A hora de fim é maior que a de início. | [HU21](../../HISTORIA-DE-USUARIO.md#hu21--cadastro-de-agendamento-de-oficina) «A hora de fim precisa ser maior que a hora de início.» |
| <a id="rn-ofi-agenda-03"></a>RN-OFI-AGENDA-03 | O sistema impede salvar horário sobreposto a outro agendamento não cancelado no mesmo ambiente (P8). A mensagem informa o conflito (turma e horário). O banco proposto só compara Agendado e Liberado (ver [Em aberto](#em-aberto)). | [HU21](../../HISTORIA-DE-USUARIO.md#hu21--cadastro-de-agendamento-de-oficina) «O sistema impede salvar um agendamento cujo horário se sobrepõe a outro agendamento não cancelado no mesmo ambiente (P8).» «A mensagem informa o agendamento em conflito (turma e horário).» · [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «o sistema impede agendamentos sobrepostos» |
| <a id="rn-ofi-agenda-04"></a>RN-OFI-AGENDA-04 | Ambientes diferentes podem ter o mesmo horário. | [HU21](../../HISTORIA-DE-USUARIO.md#hu21--cadastro-de-agendamento-de-oficina) «Agendamentos em ambientes diferentes no mesmo horário são permitidos.» |
| <a id="rn-ofi-agenda-05"></a>RN-OFI-AGENDA-05 | Ao salvar, se a oficina tem lista de materiais e o saldo não cobre algum item, há aviso dos insuficientes (previsto × saldo). O agendamento é salvo mesmo assim. O saldo é o do ambiente do agendamento; a HU21 dizia só "saldo atual". | [HU21](../../HISTORIA-DE-USUARIO.md#hu21--cadastro-de-agendamento-de-oficina) «Ao salvar, se a oficina tem lista de materiais e o saldo atual não cobre algum item» «O agendamento é salvo mesmo assim.» · [Penpot T41](../../telas/index.md#t41) «Ao agendar, o sistema avisa se faltar material no ambiente.» |
| <a id="rn-ofi-agenda-06"></a>RN-OFI-AGENDA-06 | Oficina sem lista de materiais é agendada sem aviso. | [HU21](../../HISTORIA-DE-USUARIO.md#hu21--cadastro-de-agendamento-de-oficina) «Oficina sem lista de materiais é agendada sem aviso.» |
| <a id="rn-ofi-agenda-07"></a>RN-OFI-AGENDA-07 | Só se edita enquanto Agendado, com as mesmas validações. | [HU21](../../HISTORIA-DE-USUARIO.md#hu21--cadastro-de-agendamento-de-oficina) «A edição passa pelas mesmas validações.» |
| <a id="rn-ofi-agenda-08"></a>RN-OFI-AGENDA-08 | O agendamento pode ser cancelado enquanto Agendado. Cancelado não bloqueia o horário e não volta a Agendado. | [HU21](../../HISTORIA-DE-USUARIO.md#hu21--cadastro-de-agendamento-de-oficina) «O agendamento pode ser cancelado. Cancelado não bloqueia o horário e não pode voltar a Agendado.» · [Penpot T10](../../telas/index.md#t10) «Edite ou cancele enquanto a situação for Agendado.» |
| <a id="rn-ofi-agenda-09"></a>RN-OFI-AGENDA-09 | Registram-se usuário e data/hora de criação, alteração e cancelamento (P6). O banco guarda também liberação e encerramento. | [HU21](../../HISTORIA-DE-USUARIO.md#hu21--cadastro-de-agendamento-de-oficina) «Usuário e data/hora de criação, alteração e cancelamento são registrados (P6).» |
| <a id="rn-ofi-agenda-10"></a>RN-OFI-AGENDA-10 | No computador: visões Dia, Semana e Lista. No celular, a tela atual tem só Dia e Lista (mudou em relação à HU22, que pedia dia e semana). Há navegação para o período anterior e o próximo. Filtro por ambiente; sem filtro, todos os internos. | [HU22](../../HISTORIA-DE-USUARIO.md#hu22--agenda-de-oficinas) «Visões por dia e por semana, com navegação para o período anterior e o próximo.» «sem filtro, mostra todos os ambientes internos.» · [Penpot T10](../../telas/index.md#t10), celular: «Qua, 25 de novembro» |
| <a id="rn-ofi-agenda-15"></a>RN-OFI-AGENDA-15 | Situações: Agendado, Liberado, Encerrado ou Cancelado (a HU22 previa só Agendado e Cancelado). Cancelados aparecem diferenciados e podem ser ocultados. | [HU22](../../HISTORIA-DE-USUARIO.md#hu22--agenda-de-oficinas) «Agendamentos cancelados aparecem diferenciados e podem ser ocultados por filtro.» |
| <a id="rn-ofi-agenda-11"></a>RN-OFI-AGENDA-11 | Oficina com item insuficiente mostra indicador na agenda. Ao abrir o agendamento, aparecem os itens (previsto × disponível). | [HU22](../../HISTORIA-DE-USUARIO.md#hu22--agenda-de-oficinas) «Agendamentos cuja oficina tem item insuficiente mostram um indicador.» «Ao abrir o agendamento, aparecem os itens insuficientes (previsto × disponível).» |
| <a id="rn-ofi-agenda-16"></a>RN-OFI-AGENDA-16 | Horário livre abre o cadastro com ambiente, data e hora. Clicar em um agendamento abre os detalhes, com editar e cancelar quando Agendado. | [HU22](../../HISTORIA-DE-USUARIO.md#hu22--agenda-de-oficinas) «Clicar em um horário livre abre o cadastro de agendamento (HU21)» «Clicar em um agendamento abre os detalhes, com as opções editar e cancelar quando estiver como Agendado.» |
| <a id="rn-ofi-agenda-12"></a>RN-OFI-AGENDA-12 | Administrador ou Controlador libera o formulário com "Liberar formulário", não pelo horário. A HU21 deixava isso pendente. | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «Admin/Controlador cadastram a agenda e» · [Penpot T01](../../telas/index.md#t01) «O formulário abre sozinho quando o responsável liberar uma realização» |
| <a id="rn-ofi-agenda-13"></a>RN-OFI-AGENDA-13 | Só uma oficina fica liberada por ambiente. Um ambiente pode ter vários totens. | [Penpot T12](../../telas/index.md#t12) «Só uma oficina pode estar liberada por ambiente.» · [Penpot T63](../../telas/index.md#t63) «Um ambiente pode ter vários.» |
| <a id="rn-ofi-agenda-14"></a>RN-OFI-AGENDA-14 | Encerrar bloqueia novas retiradas. Encerrada não reabre. | [Penpot T12](../../telas/index.md#t12) «Ao encerrar, o formulário é bloqueado» · Janela de encerrar: «Uma realização encerrada não pode ser reaberta.» |

## Valores

| Item | Valor | Fonte |
|---|---|---|
| Campos com `*` | Turma, oficina, ambiente, data, hora de início e de fim. | [Penpot T11](../../telas/index.md#t11) |
| Totem | Opcional no banco; se informado, é do mesmo ambiente. | [SQL](../../2026-12-23-review-bruno/banco-de-dados.sql) «o ambiente do agendamento é diferente do ambiente do totem» |
| Situações no banco | AGENDADO (inicial), LIBERADO, ENCERRADO, CANCELADO. | [SQL](../../2026-12-23-review-bruno/banco-de-dados.sql) «status IN ('AGENDADO', 'LIBERADO', 'ENCERRADO', 'CANCELADO')» |
| Sobreposição no banco | Conferida só entre AGENDADO e LIBERADO. | [SQL](../../2026-12-23-review-bruno/banco-de-dados.sql) «WHERE (status IN ('AGENDADO', 'LIBERADO'))» |
| Liberação | No máximo um LIBERADO por ambiente. | [SQL](../../2026-12-23-review-bruno/banco-de-dados.sql) «CREATE UNIQUE INDEX agendamento_um_liberado_por_ambiente ON agendamento» |
| Turma inativa | Não pode ser agendada. | [SQL](../../2026-12-23-review-bruno/banco-de-dados.sql) «turma inativa não pode ser agendada» |
| Visões da agenda | Computador: Dia, Semana e Lista. Celular: Dia e Lista. | [Penpot T10](../../telas/index.md#t10) |

## Dados

Proposta em revisão no [banco](../../2026-12-23-review-bruno/banco-de-dados.sql). Tabela `agendamento`.

| Colunas | O que guardam | Aceita vazio? |
|---|---|---|
| `id`, `codigo` | Identificador interno e código único (ex.: AG-2026-042). | Não |
| `oficina_id`, `turma_id`, `ambiente_id` | Oficina, turma e ambiente. | Não |
| `totem_id` | Um só totem. | Sim |
| `data`, `hora_inicio`, `hora_fim` | Quando acontece. | Não |
| `status` | Situação. | Não |
| `codigo_consumo` | Código único do consumo (ex.: C-014). | Sim |
| `criado_por_id`, `criado_em` | Quem criou e quando. | Não |
| `alterado_por_id`, `alterado_em` | Alteração. | Sim |
| `liberado_por_id`, `liberado_em` | Liberação. | Sim |
| `encerrado_por_id`, `encerrado_em` | Encerramento. | Sim |
| `cancelado_por_id`, `cancelado_em` | Cancelamento. | Sim |

## Telas

| Tela | O que mostra |
|---|---|
| `Janela · Encerrar realização` | Turma, oficina, aviso de que não reabre; Voltar, Encerrar. |
| `T10 · Agenda · Calendário da semana` | [T10](../../telas/index.md#t10): só no computador. Grade, filtro de ambiente, Mostrar cancelados, situações, Novo agendamento. |
| `T10 · Agenda · Calendário da semana · Próxima semana` | [T10](../../telas/index.md#t10): só no computador. Semana seguinte. |
| `T10 · Agenda · Calendário da semana · Semana anterior` | [T10](../../telas/index.md#t10): só no computador. Semana anterior. |
| `T10 · Agenda · Dia` | [T10](../../telas/index.md#t10): dia por ambiente; "+ Agendar" em horário livre. No celular, alterna só entre Dia e Lista. |
| `T10 · Agenda · Dia · Dia anterior` | [T10](../../telas/index.md#t10): dia anterior. |
| `T10 · Agenda · Dia · Próximo dia` | [T10](../../telas/index.md#t10): dia seguinte. |
| `T10 · Agenda · Lista` | [T10](../../telas/index.md#t10): data, turma e oficina, ambiente, totem, materiais, status, ações; filtros. |
| `T10 · Agendamento cancelado` | [T10](../../telas/index.md#t10): só consulta; quem cancelou; Ver no histórico, Voltar, Agendar outra turma. |
| `T10 · Cancelar agendamento` | [T10](../../telas/index.md#t10): confirmação; horário fica livre; Voltar, Cancelar agendamento. |
| `T10 · Detalhe do agendamento` | [T10](../../telas/index.md#t10): dados e faltas; Editar, Cancelar, Liberar formulário; "Falta material. Isso não impede liberar a oficina." |
| `T11 · Agendamento salvo` | [T11](../../telas/index.md#t11): código, faltas, "Resolva antes de liberar o formulário."; Ver detalhe, Voltar. |
| `T11 · Agendar oficina · Hora de fim inválida` | [T11](../../telas/index.md#t11): "O fim deve ser depois do início (09:00)." |
| `T11 · Agendar oficina · Horário em conflito` | [T11](../../telas/index.md#t11): turma, oficina e horário em conflito. |
| `T11 · Agendar oficina · Sem sobreposição + previsão` | [T11](../../telas/index.md#t11): Disponível, previsão e "Falta material. Isso não impede o agendamento." |
| `T12 · Liberar e encerrar realização · Encerrar e revisar consumo` | [T12](../../telas/index.md#t12): consumo da turma, "Sobras não voltam ao estoque.", Encerrar realização. |
| `T12 · Liberar e encerrar realização · Liberar formulário` | [T12](../../telas/index.md#t12): Totem de destino, formulário sem login, Voltar, Liberar formulário. |

## Em aberto

Para cada ponto, pergunte ao time na issue.

- Sobras voltam ao estoque? A [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) (P9) diz que não, e a T12 mostra isso. A reunião pede registrar o que voltou ([DECISOES §3](../../DECISOES.md#3-em-aberto-não-inventar)).
- O ambiente pode ser diferente do da oficina? (HU21, DECISOES §3). Vem preenchido; o banco não bloqueia.
- Pode haver horário sobre um Encerrado? A HU21 só exclui cancelados; o banco proposto permite.
- A falta de material impede liberar? A T10 diz que não; a T11 pede para resolver antes.
- A liberação abre todos os totens do ambiente (T63) ou só o "Totem de destino" (T12, `totem_id`)?
- Haverá encerramento automático no fim do horário? A #1 (T12) só sugere.
- Da HU21: data no passado; mesma turma em dois ambientes no mesmo horário; horários colados; motivo no cancelamento.
- Reserva de material e agendamentos importados: pedidos na reunião, sem tela (DECISOES §3).

## Checklist de mudança

- Telas: conferir T10, T11, T12 e a janela de encerrar, no computador e no celular.
- Banco: conferir `agendamento` e suas restrições.
- Regras: manter âncora e fonte; respeitar `DECISOES.md` §2.
- Outros hubs: turmas, cadastro de oficinas, retirada e o fluxo abaixo.
- Rodar `python3 scripts/verificar_decisoes.py`.

## Relacionados

- [Turmas](../turmas/turmas.md): o agendamento exige turma ativa.
- [Cadastro de oficinas](../cadastro-oficinas/cadastro-oficinas.md): ambiente e lista de materiais.
- [Retirada no totem](../retirada/retirada.md): retiradas do agendamento liberado.
- [Ambientes](../../cadastros/ambientes/ambientes.md): ambiente interno.
- [Fluxo da oficina com turma](../../fluxos/oficina-com-turma.md): percurso até o encerramento.
