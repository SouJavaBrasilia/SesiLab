---
type: referencia
---

# Casos de uso

[Índice](index.md)

Cada história de usuário de [historia-de-usuario.md](historia-de-usuario.md) aponta para o hub que descreve a regra atual. Onde a história ficou antiga, vale o hub e a nota de atualização dele.

## Atores

| Ator | O que faz |
| --- | --- |
| Administrador | Faz o que o Controlador faz e cuida da administração do sistema: usuários, cadastros auxiliares e totens. |
| Controlador | Também chamado de Controlador de estoque. Cuida da operação: locais, mapa, catálogo de itens, turmas, oficinas, movimentações e consultas. |
| Participante | Usa o totem durante a oficina, sem login. Não tem conta no sistema. |

## Histórias por hub

| História | Ator principal | Assunto | Hub |
| --- | --- | --- | --- |
| HU01 | Administrador, Controlador | Login com usuário e senha e sessão por perfil. | [Login](acesso/login/login.md) |
| HU02 | Administrador | Cadastro de usuários, perfis e inativação sem excluir. | [Usuários](acesso/usuarios/usuarios.md) |
| HU03 | Administrador | Permissões por perfil e bloqueio de acesso fora do perfil. | [Permissões](acesso/permissoes/permissoes.md) |
| HU04 | Administrador | Cadastro de ambientes internos e depósitos externos. | [Ambientes](cadastros/ambientes/ambientes.md) |
| HU05 | Administrador | Cadastro de tipos de local, inclusive Caixa. | [Locais, tipos, categorias e mapa](cadastros/locais/locais.md) |
| HU06 | Administrador | Cadastro de categorias de local e inativação sem perder o vínculo. | [Locais, tipos, categorias e mapa](cadastros/locais/locais.md) |
| HU07 | Administrador | Cadastro de ícones usados nas etiquetas (marcada como WIP na fonte). | [Locais, tipos, categorias e mapa](cadastros/locais/locais.md) |
| HU08 | Administrador | Cadastro de unidades de medida e regra de fração. | [Unidades de medida e categorias de item](cadastros/unidades-categorias/unidades-categorias.md) |
| HU09 | Administrador, Controlador | Cadastro de locais, incluindo caixas de oficina como tipo de local. | [Locais, tipos, categorias e mapa](cadastros/locais/locais.md) |
| HU10 | Administrador, Controlador | Mapa de ambientes e locais em árvore, só consulta. | [Locais, tipos, categorias e mapa](cadastros/locais/locais.md) |
| HU11 | Administrador, Controlador | Cadastro de item consumível no catálogo único. | [Catálogo e cadastro de itens](estoque/itens/itens.md) |
| HU12 | Administrador, Controlador | Patrimônio como tipo de item do catálogo, com nº de patrimônio. | [Catálogo e cadastro de itens](estoque/itens/itens.md) |
| HU13 | Controlador | Substituída pela issue #17: caixa passou a ser tipo de local em Locais e mapa. | [Locais, tipos, categorias e mapa](cadastros/locais/locais.md) |
| HU14 | Administrador, Controlador | Cadastro de turmas sem login, usadas no agendamento. | [Turmas](oficinas/turmas/turmas.md) |
| HU15 | Administrador, Controlador | Cadastro de oficinas com ambiente interno e lista de materiais prevista. | [Cadastro de oficinas e lista de materiais](oficinas/cadastro-oficinas/cadastro-oficinas.md) |
| HU16 | Administrador | Cadastro de totens vinculados a ambientes internos. | [Totens](cadastros/totens/totens.md) |
| HU17 | Administrador, Controlador | Entrada de material em um local (na fonte, o texto vem sem título, depois da HU16). | [Entrada de material, lotes e saldo](estoque/entrada/entrada.md) |
| HU18 | Administrador, Controlador | Transferência de material entre locais, com origem e destino atualizados juntos. | [Transferência entre locais](estoque/transferencia/transferencia.md) |
| HU19 | Administrador, Controlador | Ajuste e baixa de saldo sempre com motivo. | [Ajuste e baixa](estoque/ajuste-baixa/ajuste-baixa.md) |
| HU20 | Administrador, Controlador | Histórico de movimentações com filtros e sem edição. | [Histórico de movimentações](estoque/historico/historico.md) |
| HU21 | Administrador, Controlador | Agendamento de oficina para uma turma, com conflito de horário e aviso de material. | [Agenda e agendamento de oficinas](oficinas/agenda/agenda.md) |
| HU22 | Administrador, Controlador | Agenda de oficinas por dia e por semana, com indicador de material insuficiente. | [Agenda e agendamento de oficinas](oficinas/agenda/agenda.md) |
