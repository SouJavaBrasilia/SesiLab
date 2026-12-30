---
type: indice
---

# SesiLab — wiki do projeto

## Que documento abrir

Ache a frase mais parecida com o seu pedido. Abra o primeiro documento e siga para o segundo.

| O pedido diz… | Abra primeiro | Depois |
| --- | --- | --- |
| "sou novo no projeto" | [Reunião de 13/10/2026](reuniao-2026-10-13.md#nosso-propósito) → `Nosso propósito` | [arquitetura.md](arquitetura.md#visão-geral) e [glossario.md](glossario.md) |
| "vou fazer uma mudança, por onde começo?" | [fluxo-de-trabalho.md](fluxo-de-trabalho.md) | [decisoes.md §4](decisoes.md#4-antes-de-mudar-qualquer-coisa) |
| "o que é totem / patrimônio / lote" | [glossario.md](glossario.md) | [Totens](cadastros/totens/totens.md), [Itens](estoque/itens/itens.md) ou [Entrada](estoque/entrada/entrada.md) → `## O que faz` |
| "o que acontece quando…" | [fluxos/index.md](fluxos/index.md) | `## Regras` do hub, na lista de [Funcionalidades](#funcionalidades) |
| "qual é a história ou o caso de uso?" | [casos-de-uso.md](casos-de-uso.md) | [historia-de-usuario.md](historia-de-usuario.md), conferindo [qual fonte vale mais](decisoes.md#1-qual-fonte-vale-mais) |
| "que regra essa issue traz?", "ainda vale o que está na #13?" | [issues.md](issues.md) | O hub da coluna "Onde está na wiki" → `## Regras` |
| "as fontes discordam" | [decisoes.md §1](decisoes.md#1-qual-fonte-vale-mais) | [decisoes.md §2](decisoes.md#2-decidido-não-desfazer) → o que já está decidido |
| "ninguém decidiu isso" | [decisoes.md §3](decisoes.md#3-em-aberto-não-inventar) | `## Em aberto` do hub; pergunte ao time na issue |
| "o Penpot está diferente da regra" | [decisoes.md §1](decisoes.md#1-qual-fonte-vale-mais) | Se a tela contrariar decisoes.md, registre em `## Em aberto` do hub |
| "essa tela existe?" | [telas/index.md](telas/index.md) | `## Telas` do hub, na lista de [Funcionalidades](#funcionalidades) |
| "quero criar uma tela nova" | [design-system.md](design-system.md#fluxo-de-prototipação) → `Fluxo de prototipação` | [design-system-penpot.md](penpot/design-system-penpot.md) |
| "qual tabela guarda…" | [banco-de-dados.md](banco-de-dados.md) (proposta em revisão) | `## Dados` do hub e [banco-de-dados-campos.md](banco/banco-de-dados-campos.md) |
| "mudar um campo do cadastro de item" | [Itens](estoque/itens/itens.md) → `## Dados` e `## Telas` | [banco-de-dados-campos.md](banco/banco-de-dados-campos.md) e `## Checklist de mudança` do hub |
| "o saldo está errado" | [Ajuste e baixa](estoque/ajuste-baixa/ajuste-baixa.md) → `## Regras` | [Histórico](estoque/historico/historico.md) e [Inventário](estoque/inventario/inventario.md) → `## Regras` |
| "quem fez essa movimentação?" | [Histórico](estoque/historico/historico.md) → `## Telas` | [Auditoria](acesso/auditoria/auditoria.md) → `## Regras` |
| "o totem não deixa retirar" | [Retirada](oficinas/retirada/retirada.md) → `## Regras` | [Totens](cadastros/totens/totens.md) e [Agenda](oficinas/agenda/agenda.md) → `## Regras` |
| "quero agendar ou cancelar uma oficina" | [Agenda](oficinas/agenda/agenda.md) → `## Regras` | [Cadastro de oficinas](oficinas/cadastro-oficinas/cadastro-oficinas.md) e [Turmas](oficinas/turmas/turmas.md) |
| "não consigo entrar / esqueci a senha" | [Login](acesso/login/login.md) → `## Regras` | [Usuários](acesso/usuarios/usuarios.md) → `## Regras` |
| "quem pode ver ou fazer isso?" | [Permissões](acesso/permissoes/permissoes.md) → `## Regras` | [Permissões](acesso/permissoes/permissoes.md) → `## Em aberto` |
| "o alerta de estoque baixo" | [Alertas](painel/alertas/alertas.md) → `## Regras` | [Alertas](painel/alertas/alertas.md) → `## Em aberto`, sobre o estoque mínimo |
| "importar a planilha" | [Importação](estoque/importacao/importacao.md) → `## Regras` | [Importação](estoque/importacao/importacao.md) → `## Telas` |

## Funcionalidades

| Link | O que cobre | Pergunte sobre |
| --- | --- | --- |
| [Login](acesso/login/login.md) | Entrada, saída e recuperação de acesso | login, senha, sessão, sair, link de acesso |
| [Usuários](acesso/usuarios/usuarios.md) | Contas de quem opera o estoque | usuário, conta, perfil, inativar, reativar, HU02 |
| [Permissões](acesso/permissoes/permissoes.md) | O que cada perfil vê e abre | permissão, perfil, menu, acesso negado, HU03 |
| [Auditoria](acesso/auditoria/auditoria.md) | Trilha de eventos do sistema | auditoria, eventos, trilha, usuário, exportar |
| [Ambientes](cadastros/ambientes/ambientes.md) | Primeiro nível onde ficam os locais | ambiente, depósito externo, prefixo, Maker, inativar |
| [Locais](cadastros/locais/locais.md) | Locais, tipos, categorias, ícones e mapa | locais, mapa, ícones, caixas, etiqueta |
| [Unidades e categorias](cadastros/unidades-categorias/unidades-categorias.md) | Unidades de medida e categorias de item | unidades, sigla, fração, categorias de item |
| [Totens](cadastros/totens/totens.md) | Tablets dos ambientes | totem, tablet, dispositivo, pareamento, ambiente, T63 |
| [Itens](estoque/itens/itens.md) | Catálogo de consumíveis e patrimônio | itens, catálogo, patrimônio, etiqueta, inventário |
| [Entrada](estoque/entrada/entrada.md) | Chegada de material em um local | entrada, recebimento, lote, validade, saldo, T30 |
| [Transferência](estoque/transferencia/transferencia.md) | Material de um local para outro | transferir, origem, destino, peça, reposição, T31 |
| [Ajuste e baixa](estoque/ajuste-baixa/ajuste-baixa.md) | Correção de saldo e saída de material | ajuste, baixa, perda, avaria, vencimento, motivo, estorno |
| [Histórico](estoque/historico/historico.md) | Consulta das movimentações | extrato, quem retirou, rastreabilidade, estorno, T34 |
| [Inventário](estoque/inventario/inventario.md) | Conferência do estoque de um local | conferência, contagem, divergência, lote, local |
| [Importação](estoque/importacao/importacao.md) | Carga inicial das planilhas | planilha, CSV, lote, pendências, retomada, T62 |
| [Turmas](oficinas/turmas/turmas.md) | Cadastro das turmas | turma, instituição, responsável, contato, inativar, T40 |
| [Cadastro de oficinas](oficinas/cadastro-oficinas/cadastro-oficinas.md) | Oficina, ambiente e lista de materiais | oficina, material previsto, ambiente, falta, T41 |
| [Agenda](oficinas/agenda/agenda.md) | Agendamento de oficinas por dia e semana | agendamento, turma, horário, cancelar, calendário |
| [Retirada](oficinas/retirada/retirada.md) | Retirada no totem durante a oficina | totem, bloqueio, desfazer, ao vivo, estorno |
| [Alertas](painel/alertas/alertas.md) | Dashboard e alertas de estoque | painel, estoque, validade, vencimento, oficinas |
| [Relatórios](painel/relatorios/relatorios.md) | Consumo, posição de estoque e bloqueios | consumo, turma, posição de estoque, PDF, CSV |

## Dentro de uma pasta

Cada domínio tem uma pasta com uma página de entrada: [Acesso](acesso/acesso.md), [Cadastros](cadastros/cadastros.md), [Estoque](estoque/estoque.md), [Oficinas](oficinas/oficinas.md) e [Painel](painel/painel.md). Ela traz:

- `Comece aqui`: qual hub abrir para cada tipo de tarefa.
- `Funcionalidades`: os hubs do domínio, com uma frase cada.
- `Como funciona`: como as partes se ligam.

Cada funcionalidade tem a sua pasta e um hub com o mesmo nome. O caminho é `<dominio>/<func>/<func>.md`. O hub tem estas seções:

| Seção | O que responde |
| --- | --- |
| O que faz | Quem usa e para quê |
| Regras | Cada regra, com identificador e fonte |
| Valores | Limites, estados, padrões e obrigatoriedade |
| Dados | Tabelas e colunas propostas |
| Telas | Telas do protótipo, com campos, ações e mensagens |
| Em aberto | O que o time ainda precisa responder |
| Checklist de mudança | O que conferir ao mudar |
| Relacionados | Outros hubs e fluxos afetados |

## Exemplo

A tarefa é mudar algo na transferência de material entre locais.

1. Em [Funcionalidades](#funcionalidades), abra o hub [Transferência](estoque/transferencia/transferencia.md).
2. Leia `Regras` e `Em aberto`. Se a dúvida estiver em aberto, pergunte ao time na issue.
3. Confira a tela [T31](telas/index.md#t31) e a seção `Dados` do hub.
4. Siga o `Checklist de mudança` do hub.
5. Rode `python3 scripts/verificar_decisoes.py`.

## Outras notas

| Nota | O que é |
| --- | --- |
| [issues.md](issues.md) | As regras de negócio que o time registrou nas issues: o que vale, o que mudou e onde está na wiki |
| [Resumo da reunião de 10/12/2026](resumo-da-reuniao-projeto-sesilab.md) | Requisitos e pendências discutidos com o SESILAB |
| [Reunião de 13/10/2026](reuniao-2026-10-13.md) | Propósito, alinhamentos e como participar |
| [banco-de-dados.sql](banco/banco-de-dados.sql) | Banco proposto na revisão de 23/12 |
| [banco-de-dados-campos.md](banco/banco-de-dados-campos.md) | Que campo de cada tela vai para cada coluna |
| [auditoria-penpot.md](penpot/auditoria-penpot.md) | Revisão do protótipo; para o estado atual, leia "Situação em 23/12/2026" |
| [design-system-penpot.md](penpot/design-system-penpot.md) | Design system do protótipo no Penpot |

## Regras básicas

- [decisoes.md](decisoes.md) ganha de tudo. A seção 2 é o decidido e a seção 3 é o que está em aberto.
- Depois dele vale a revisão de 23/12/2026, mais atual que o resto de `docs/`.
- Para o que a tela mostra, vale o protótipo do Penpot lido em 29/12/2026. Pessoas e quantidades nas telas são exemplos.
- Se a tela ou o banco disser algo diferente de uma história, vale a tela ou o banco.
- Se a tela contrariar decisoes.md, não escolha: registre como questão em aberto.
- Não invente regra, campo, tela, prazo ou número. Sem fonte, a questão fica em aberto.
- O banco é uma proposta em revisão. Não existe código da aplicação.
- Na pasta da revisão, arquivos marcados como "Relatório antigo, só como histórico" não são fonte.
