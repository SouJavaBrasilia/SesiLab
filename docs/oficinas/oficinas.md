---
type: dominio
dominio: oficinas
---

# Oficinas

[Índice](../index.md)

## Comece aqui

| Tipo de tarefa | Hub |
|---|---|
| Criar, editar, buscar, inativar ou reativar turma | [Turmas](turmas/turmas.md) |
| Cadastrar oficina, ambiente e lista de materiais prevista | [Cadastro de oficinas e lista de materiais](cadastro-oficinas/cadastro-oficinas.md) |
| Agendar, editar, cancelar ou encerrar uma realização; ver a agenda; liberar o formulário no totem | [Agenda e agendamento de oficinas](agenda/agenda.md) |
| Retirar material no totem; acompanhar retiradas e bloqueios ao vivo | [Retirada no totem durante a oficina](retirada/retirada.md) |

## Funcionalidades

| Funcionalidade | O que faz |
|---|---|
| [Turmas](turmas/turmas.md) | Cadastro das turmas que participam das oficinas, sem perder o histórico de consumo. |
| [Cadastro de oficinas e lista de materiais](cadastro-oficinas/cadastro-oficinas.md) | Cadastro da oficina, com seu ambiente e o material previsto por realização. |
| [Agenda e agendamento de oficinas](agenda/agenda.md) | Agendamento de oficina para uma turma, com ambiente, data e horário, e acompanhamento por dia e semana. |
| [Retirada no totem durante a oficina](retirada/retirada.md) | Retirada de material pelos participantes, sem login, enquanto o formulário está liberado. |

## Como funciona

O Controlador de estoque ou o Administrador cadastra as turmas e as oficinas. A turma não é um usuário e não faz login. Cada oficina tem um ambiente e pode ter uma lista de materiais prevista. Essa lista serve para avisar quando o material não cobre uma oficina agendada e para planejar a reposição.

O agendamento liga turma, oficina, ambiente e horário. Só turma ativa entra em novos agendamentos. Uma turma com agendamento futuro ou formulário liberado não pode ser inativada. Na agenda se veem a situação de cada realização e o indicador de falta de material.

Com o agendamento liberado, os participantes retiram material no totem daquele ambiente. Eles informam o item, o local e a quantidade, e o saldo do local permite ou bloqueia a retirada. O material retirado é atribuído à turma, e o controlador acompanha as retiradas e os bloqueios. O percurso completo está no [fluxo da agenda à retirada](../fluxos/oficina-com-turma.md). As decisões vigentes estão em [DECISOES.md](../DECISOES.md).
