---
type: dominio
dominio: acesso
---

# Acesso

[Índice](../index.md)

## Comece aqui

| Tipo de tarefa | Abrir |
|---|---|
| Entrar no sistema, sair ou recuperar a senha | [Login e recuperação de acesso](login/login.md) |
| Cadastrar, editar, inativar ou reativar quem acessa o sistema | [Cadastro de usuários](usuarios/usuarios.md) |
| Entender o que Administrador e Controlador de estoque podem ver e fazer | [Permissões por perfil](permissoes/permissoes.md) |
| Consultar quem registrou, liberou ou alterou cada evento | [Auditoria](auditoria/auditoria.md) |

## Funcionalidades

| Funcionalidade | O que cobre |
|---|---|
| [Login e recuperação de acesso](login/login.md) | Entrada com usuário e senha e definição de nova senha por link de uso único. |
| [Cadastro de usuários](usuarios/usuarios.md) | Cadastro de pessoas, perfil e situação ativo ou inativo. |
| [Permissões por perfil](permissoes/permissoes.md) | Menu e acesso direto conforme o perfil Administrador ou Controlador de estoque. |
| [Auditoria](auditoria/auditoria.md) | Trilha de eventos com usuário, ação, objeto, contexto, origem e data. |

## Como funciona

O login é a porta de entrada e a base da rastreabilidade: só entram usuários ativos com perfil Administrador ou Controlador de estoque (P2 e HU01). A partir do perfil, as permissões decidem o que aparece no menu e o que pode ser aberto por endereço; função fora do perfil é negada. O perfil Usuário aparece em aberto nas decisões, então não há regra fechada para ele.

O Administrador cadastra e inativa usuários, mas a inativação não apaga o nome: o histórico continua mostrando quem registrou cada movimentação (P6). Toda movimentação guarda o usuário responsável; nas retiradas do totem, sem login, fica registrado quem liberou o formulário. A recuperação de senha é feita por link de uso único, gerado por um administrador e válido por 24 h.

Os eventos gerados no uso do sistema alimentam a auditoria, que o Administrador consulta e exporta. Nenhum registro auditado pode ser alterado ou apagado. Assim, login, cadastro de usuários e permissões definem quem age, e a auditoria registra o que foi feito.
