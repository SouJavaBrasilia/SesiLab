# Use-case fixes — worker B

> **Relatório antigo, só como histórico. Não é requisito.** Parte do que está aqui foi desfeita depois (por exemplo, as telas de Caixas de oficina, pela #17). Antes de mudar algo, leia [DECISOES.md](../DECISOES.md).

Arquivo Penpot: `44a908ac-e72e-813b-8008-fe93705d8415` · página `Telas`.
Escopo: telas ausentes de operação diária, em área própria do canvas (`y >= 40000`).

## Decisões de produto aplicadas

- **T01 sem login:** o tablet é identificado pela associação T63; turma, oficina, horário e ambiente vêm do único agendamento liberado. A versão Mobile pedida no briefing foi desenhada como **Tablet 1024 × 768**, e a Desktop mantém o mesmo formulário público, sem shell administrativo.
- **Retirada:** somente consumíveis com saldo nos locais do ambiente; item + local são visíveis, patrimônio/caixas/outros ambientes ficam fora. Quantidade é o único dado operacional após escolher o item. A baixa é imediata, sem aprovação; saldo insuficiente não altera estoque e registra tentativa bloqueada.
- **Desfazer:** janela demonstrativa de **2 minutos**, somente para o último lançamento, com estorno auditado. Não foi criada devolução de sobras.
- **Agenda:** sobreposição no mesmo ambiente é impeditiva; insuficiência prevista é aviso não bloqueante, com atalhos para entrada, transferência e T14. Há no máximo um agendamento liberado por ambiente.
- **Encerramento:** manual no MVP; bloqueia T01 e preserva o resumo de consumo. Encerramento automático e T13 ficam para a fase 2.
- **Movimentações:** transferência é atômica e imediata, sem saldo “em trânsito”. Ajuste/baixa exige motivo; vencimento exige lote; patrimônio só transfere ou tem baixa patrimonial, nunca saída por consumo.
- **Estoque/alertas:** situação é calculada no ambiente/local selecionado, usando o mínimo numérico da categoria na unidade de cada item. Alertas incluem baixo/zerado, previsão por agendamento, tentativas bloqueadas e validade.
- **Validade:** os novos boards usam dia/mês/ano quando a data é conhecida; a retirada FEFO não pede escolha de lote ao participante.
- **Exportações:** T50 oferece Excel/PDF; T34/T52/T54 usam CSV/trilha exportável. Como nos demais boards, ações são especificação visual estática, sem protótipo navegável.
- **Dados:** todos os exemplos são fictícios e compartilhados entre boards: Turma 7º A, `AG-2026-041`, `C-014`, Robô Treme-Treme, Maker, Tablet MK-01, Cola bastão 40 g e locais M01/M02.

## Layout do canvas

Desktop em `x = 0`; Mobile/Tablet em `x = 1520`; gap horizontal de 80 px. Cada grupo tem rótulo em `rowY − 120`. As linhas começam em `rowY = 40120`, com espaçamento suficiente para a altura responsiva de cada grupo. Nenhum board anterior foi movido ou editado.

## Boards e exports

### T01 · Formulário de retirada

| Estado | Boards criados | Exports |
|---|---|---|
| Lista | `T01 · Formulário de retirada · Lista · Desktop`; `T01 · Formulário de retirada · Lista · Tablet` | `penpot/exports/uc/t01-formulario-retirada-lista-desktop.png`; `penpot/exports/uc/t01-formulario-retirada-lista-tablet.png` |
| Item selecionado | `T01 · Formulário de retirada · Item selecionado · Desktop`; `T01 · Formulário de retirada · Item selecionado · Tablet` | `penpot/exports/uc/t01-formulario-retirada-item-selecionado-desktop.png`; `penpot/exports/uc/t01-formulario-retirada-item-selecionado-tablet.png` |
| Estoque insuficiente | `T01 · Formulário de retirada · Estoque insuficiente · Desktop`; `T01 · Formulário de retirada · Estoque insuficiente · Tablet` | `penpot/exports/uc/t01-formulario-retirada-estoque-insuficiente-desktop.png`; `penpot/exports/uc/t01-formulario-retirada-estoque-insuficiente-tablet.png` |
| Sucesso + desfazer | `T01 · Formulário de retirada · Sucesso + desfazer · Desktop`; `T01 · Formulário de retirada · Sucesso + desfazer · Tablet` | `penpot/exports/uc/t01-formulario-retirada-sucesso-desfazer-desktop.png`; `penpot/exports/uc/t01-formulario-retirada-sucesso-desfazer-tablet.png` |

### T10–T12 · Agenda e realização

| Tela | Boards criados | Exports |
|---|---|---|
| T10 Agenda | `T10 · Agenda · Semana · Desktop`; `T10 · Agenda · Semana · Mobile` | `penpot/exports/uc/t10-agenda-semana-desktop.png`; `penpot/exports/uc/t10-agenda-semana-mobile.png` |
| T11 Cadastro de agendamento | `T11 · Cadastro de agendamento · Sem sobreposição + previsão · Desktop`; `T11 · Cadastro de agendamento · Sem sobreposição + previsão · Mobile` | `penpot/exports/uc/t11-cadastro-agendamento-sem-sobreposicao-previsao-desktop.png`; `penpot/exports/uc/t11-cadastro-agendamento-sem-sobreposicao-previsao-mobile.png` |
| T12 Liberar formulário | `T12 · Liberar e encerrar realização · Liberar formulário · Desktop`; `T12 · Liberar e encerrar realização · Liberar formulário · Mobile` | `penpot/exports/uc/t12-liberar-encerrar-realizacao-liberar-formulario-desktop.png`; `penpot/exports/uc/t12-liberar-encerrar-realizacao-liberar-formulario-mobile.png` |
| T12 Encerrar e revisar | `T12 · Liberar e encerrar realização · Encerrar e revisar consumo · Desktop`; `T12 · Liberar e encerrar realização · Encerrar e revisar consumo · Mobile` | `penpot/exports/uc/t12-liberar-encerrar-realizacao-encerrar-revisar-consumo-desktop.png`; `penpot/exports/uc/t12-liberar-encerrar-realizacao-encerrar-revisar-consumo-mobile.png` |

### Não priorizados neste worker

- **T51 · Consumo por oficina** — não feito, prioridade inferior indicada no briefing.
- **T53 · Tentativas bloqueadas por período** — não feito; o painel T14 representa as tentativas recentes e seus detalhes operacionais.
- **T13 · Acompanhamento ao vivo** — não feito, fase 2 conforme issue #1.
