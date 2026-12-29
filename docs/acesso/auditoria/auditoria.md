---
type: hub
dominio: acesso
funcionalidade: auditoria
titulo: "Auditoria"
resumo: "Trilha de eventos do sistema, com usuário, ação, objeto, contexto, origem e data."
palavras_chave: [auditoria, eventos, movimentações, trilha, usuário, exportar]
---

# Auditoria

[Índice](../../index.md) · domínio [acesso](../acesso.md)

## O que faz

A auditoria é a trilha de eventos do sistema, consultada pelo Administrador na tela T54. Ela mostra quem registrou ou liberou cada movimentação (P6), com data, contexto e origem. A tela permite filtrar por usuário, ação, entidade, período e ambiente e exportar a trilha. O comportamento vem da issue #1, de DECISOES.md e do protótipo T54: usuário responsável sempre preenchido e registro que não pode ser alterado nem apagado.

## Regras

| Id | Regra | Fonte |
|---|---|---|
| <a id="rn-ace-auditoria-01"></a>RN-ACE-AUDITORIA-01 | Toda movimentação tem um usuário responsável; na retirada do totem, registra quem liberou o formulário, nunca vazio (P6, #1). | [DECISOES §2](../../DECISOES.md#2-decidido-não-desfazer) «Toda movimentação tem um usuário. Na retirada do totem, é **quem liberou o formulário**» |
| <a id="rn-ace-auditoria-02"></a>RN-ACE-AUDITORIA-02 | Toda movimentação grava usuário responsável e data/hora e, quando houver, o agendamento ou a turma. | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «Toda movimentação grava usuário responsável, data/hora e, quando houver, o agendamento/turma» |
| <a id="rn-ace-auditoria-03"></a>RN-ACE-AUDITORIA-03 | A tela T54 de auditoria responde quem registrou ou liberou cada movimentação, com usuário, ação, objeto, contexto, origem e data. | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «quem registrou ou liberou cada movimentação» |
| <a id="rn-ace-auditoria-04"></a>RN-ACE-AUDITORIA-04 | A auditoria está entre as funções do Administrador na issue #1; o perfil Controlador de estoque não a lista. | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «importação das planilhas, auditoria» |
| <a id="rn-ace-auditoria-05"></a>RN-ACE-AUDITORIA-05 | A trilha é só consulta: nenhum registro auditado pode ser alterado ou apagado. O SQL proposto ainda não garante isso (ver [Dados](#dados)). | [Penpot T54](../../telas/index.md#t54) «Nenhum registro pode ser alterado ou apagado» |

## Valores

| Item | Valor ou regra | Fonte |
|---|---|---|
| Campos obrigatórios em `evento_auditoria` | `ocorrido_em`, `usuario_id`, `acao`, `entidade`, `entidade_id`, `origem` são `NOT NULL`. | [banco-de-dados.sql](../../2026-12-23-review-bruno/banco-de-dados.sql) |
| Campos opcionais em `evento_auditoria` | `contexto`, `ambiente_id` e `totem_id` aceitam vazio. | [banco-de-dados.sql](../../2026-12-23-review-bruno/banco-de-dados.sql) |
| Data e hora | Toda movimentação grava data/hora. | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) |
| Responsável no totem | Quem liberou o formulário. | [DECISOES §2](../../DECISOES.md#2-decidido-não-desfazer) |
| Filtros de T54 | Usuário, Ação, Entidade, Período e Ambiente; a tela mostra "todos" e um período de exemplo. | [Penpot T54](../../telas/index.md#t54) |
| Ação de T54 | Botão "Exportar trilha". | [Penpot T54](../../telas/index.md#t54) |

## Dados

O banco é uma proposta em revisão; nada está implementado. A tabela `evento_auditoria` guarda os eventos mostrados em T54. O mapeamento de campos está em [banco-de-dados-campos.md](../../2026-12-23-review-bruno/banco-de-dados-campos.md).

| Coluna | O que guarda | Aceita vazio? |
|---|---|---|
| `id` | Identificador do evento, chave primária (`bigint` identity). | Não |
| `ocorrido_em` | Data e hora em que o evento ocorreu (`timestamptz`). | Não |
| `usuario_id` | Usuário responsável (`bigint`, FK para `usuario.id`); no totem, quem liberou o formulário. | Não |
| `acao` | Ação registrada (`text`), como "Retirada registrada" ou "Formulário liberado". | Não |
| `entidade` | Entidade ou objeto afetado (`text`), como Cola, MV-2026-1024 ou Totem MK-01. | Não |
| `entidade_id` | Identificador da entidade afetada (`bigint`). | Não |
| `contexto` | Texto de contexto do evento (`text`), como turma, lote ou ambiente. | Sim |
| `origem` | Origem do evento (`text`), como Web, Painel da agenda ou Totem MK-01 nos exemplos da tela. | Não |
| `ambiente_id` | Ambiente relacionado (`bigint`, FK para `ambiente.id`). | Sim |
| `totem_id` | Totem relacionado (`bigint`, FK para `totem.id`). | Sim |

O SQL proposto não impede `UPDATE` ou `DELETE` em `evento_auditoria`. O gatilho existe só em `movimentacao`: «CREATE TRIGGER movimentacao_imutavel BEFORE UPDATE OR DELETE ON movimentacao». Para cumprir a regra da tela, a aplicação precisa garantir isso, ou o banco precisa de um gatilho próprio.

## Telas

| Tela | O que mostra |
|---|---|
| `T54 · Auditoria · Eventos + responsáveis` ([T54](../../telas/index.md#t54)) | Cabeçalho Administração › Usuários › Auditoria e perfil Administrador. Texto "Quem registrou, liberou, transferiu ou associou cada evento, com data, contexto e origem." Aviso "Nenhum registro pode ser alterado ou apagado." Filtros Usuário, Ação, Entidade, Período e Ambiente; botão "Exportar trilha"; lista "Eventos auditados" com Data e hora, Usuário, Ação, Objeto, Contexto e Origem. No mobile, os mesmos filtros e os eventos em cartões. |

## Em aberto

Nada em aberto nas fontes lidas até 29/12/2026.

## Checklist de mudança

- [ ] Conferir a tela T54 no Penpot: textos, filtros, colunas e o botão "Exportar trilha".
- [ ] Conferir a tabela `evento_auditoria` no SQL e o mapeamento em `banco-de-dados-campos.md`.
- [ ] Conferir como se impede alterar ou apagar eventos: na aplicação ou por gatilho no banco.
- [ ] Conferir a regra P6 em DECISOES.md §2 e na issue #1, inclusive a retirada no totem.
- [ ] Atualizar os hubs relacionados: usuários, permissões, retirada no totem, agenda e histórico de movimentações.
- [ ] Rodar `python3 scripts/verificar_decisoes.py` e conferir os links desta nota.

## Relacionados

- [Cadastro de usuários](../usuarios/usuarios.md): quem aparece como usuário responsável na trilha.
- [Permissões por perfil](../permissoes/permissoes.md): quais perfis veem a auditoria.
- [Retirada no totem](../../oficinas/retirada/retirada.md): registra quem liberou o formulário (P6).
- [Agenda e agendamento de oficinas](../../oficinas/agenda/agenda.md): liberação do formulário e eventos da agenda.
- [Histórico de movimentações](../../estoque/historico/historico.md): consulta das movimentações que alimentam a trilha.
- [Fluxo F1 — da agenda à retirada no totem](../../fluxos/oficina-com-turma.md): caminho que gera eventos de liberação e retirada.
