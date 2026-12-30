---
type: hub
dominio: acesso
funcionalidade: usuarios
titulo: "Cadastro de usuários"
resumo: "O Administrador cadastra, edita, inativa e reativa as contas de quem opera o estoque e gera o link de acesso."
palavras_chave: [usuário, conta, perfil, administrador, controlador, login, senha, link de acesso, redefinir acesso, inativar, reativar, T60, HU02]
---

# Cadastro de usuários

[Índice](../../index.md) · domínio [acesso](../acesso.md)

## O que faz

O Administrador gerencia as contas de quem opera o estoque (HU02, T60). Cada conta tem nome, login, perfil e situação. Os perfis são Administrador e Controlador de estoque. A conta não é excluída: ela é inativada, e o histórico é mantido. A senha é definida pela própria pessoa, por um link. O comportamento atual segue o protótipo do Penpot lido em 29/12/2026.

## Regras

| Id | Regra | Fonte |
|---|---|---|
| <a id="rn-ace-usuarios-01"></a>RN-ACE-USUARIOS-01 | Só o Administrador gerencia usuários. | [HU02](../../historia-de-usuario.md#hu02--cadastro-de-usuários) «Só o Administrador gerencia usuários (seção 5, T60).» |
| <a id="rn-ace-usuarios-02"></a>RN-ACE-USUARIOS-02 | Nome, login e perfil são obrigatórios. O perfil é Administrador ou Controlador de estoque. A conta é ativa ou inativa. Mudou: o formulário não tem campo Situação; ela muda por Inativar e Reativar. | [#10](https://github.com/SouJavaBrasilia/SesiLab/issues/10) «nome (obrigatório), login (obrigatório e único), perfil (obrigatório; Administrador ou Controlador de estoque)» |
| <a id="rn-ace-usuarios-03"></a>RN-ACE-USUARIOS-03 | Dois usuários não podem ter o mesmo login. | [#10](https://github.com/SouJavaBrasilia/SesiLab/issues/10) «Não é permitido cadastrar dois usuários com o mesmo login.» |
| <a id="rn-ace-usuarios-04"></a>RN-ACE-USUARIOS-04 | Usuário inativo não consegue entrar. | [HU02](../../historia-de-usuario.md#hu02--cadastro-de-usuários) «Usuário inativo não consegue entrar (HU01).» |
| <a id="rn-ace-usuarios-05"></a>RN-ACE-USUARIOS-05 | A conta é inativada, nunca excluída. | [HU02](../../historia-de-usuario.md#hu02--cadastro-de-usuários) «O usuário é inativado, não excluído» |
| <a id="rn-ace-usuarios-06"></a>RN-ACE-USUARIOS-06 | O usuário inativado continua no histórico das movimentações que registrou. | [HU02](../../historia-de-usuario.md#hu02--cadastro-de-usuários) «Usuário inativado continua aparecendo no histórico das movimentações que registrou.» |
| <a id="rn-ace-usuarios-07"></a>RN-ACE-USUARIOS-07 | A lista filtra por perfil e situação e busca por nome ou login. Mudou: a HU02 falava só em busca por nome. | [HU02](../../historia-de-usuario.md#hu02--cadastro-de-usuários) «buscar por nome e filtrar por perfil e situação»; [Penpot T60](../../telas/index.md#t60) «Buscar por nome ou login» |
| <a id="rn-ace-usuarios-08"></a>RN-ACE-USUARIOS-08 | Ninguém inativa a própria conta. Mudou: a HU02 deixava isso a confirmar. O SQL proposto não tem essa restrição, então a aplicação precisa garantir ([SQL](../../banco/banco-de-dados.sql)). | [Penpot T60](../../telas/index.md#t60) «O próprio usuário não pode inativar a si mesmo.» |
| <a id="rn-ace-usuarios-09"></a>RN-ACE-USUARIOS-09 | O último Administrador ativo não pode ser inativado nem passar a outro perfil. Mudou: a HU02 deixava a confirmar se deveria existir sempre um ativo. O SQL proposto não tem essa restrição, então a aplicação precisa garantir ([SQL](../../banco/banco-de-dados.sql)). | [Penpot T60](../../telas/index.md#t60) «O último administrador ativo não pode ser inativado nem rebaixado.» |
| <a id="rn-ace-usuarios-10"></a>RN-ACE-USUARIOS-10 | A pessoa define a própria senha por um link. A senha não aparece no cadastro. | [Penpot T60](../../telas/index.md#t60) «A pessoa define a própria senha por um link.» |
| <a id="rn-ace-usuarios-11"></a>RN-ACE-USUARIOS-11 | O link é gerado no cadastro, se a opção de "Primeiro acesso" estiver selecionada, ou depois, em Editar usuário. Ele é entregue por canal seguro. | [Penpot T60](../../telas/index.md#t60) «Alternativa: cadastrar agora e preparar o acesso depois em Editar usuário.» |
| <a id="rn-ace-usuarios-12"></a>RN-ACE-USUARIOS-12 | O link vale 24 horas e só pode ser usado uma vez. | [Penpot T60](../../telas/index.md#t60) «Ele vale por 24 horas e só pode ser usado uma vez.» |
| <a id="rn-ace-usuarios-13"></a>RN-ACE-USUARIOS-13 | A troca de senha é obrigatória no primeiro acesso. | [Penpot T60](../../telas/index.md#t60) «troca obrigatória no primeiro acesso.» |
| <a id="rn-ace-usuarios-14"></a>RN-ACE-USUARIOS-14 | Gerar um link novo invalida o anterior, e o novo vale 24 horas. O banco não impede dois links válidos para o mesmo usuário (em `link_acesso`, fora o `id`, só `token_hash` é único), então a aplicação precisa invalidar o anterior ([SQL](../../banco/banco-de-dados.sql)). | [Penpot T60](../../telas/index.md#t60) «O link anterior deixou de valer. O novo vale por 24 horas.» |
| <a id="rn-ace-usuarios-15"></a>RN-ACE-USUARIOS-15 | Conta inativa não pode redefinir o acesso. | [Penpot T60](../../telas/index.md#t60) «Contas inativas não podem redefinir acesso.» |
| <a id="rn-ace-usuarios-16"></a>RN-ACE-USUARIOS-16 | Cada redefinição de acesso registra autor, data e hora. | [Penpot T60](../../telas/index.md#t60) «Toda redefinição registra autor, data e hora.» |
| <a id="rn-ace-usuarios-17"></a>RN-ACE-USUARIOS-17 | As telas devem contemplar responsividade e acessibilidade. | [#10](https://github.com/SouJavaBrasilia/SesiLab/issues/10) «A acessibilidade deve estar contemplada.» |
| <a id="rn-ace-usuarios-18"></a>RN-ACE-USUARIOS-18 | No cadastro, um login repetido mostra a mensagem "Este login já está em uso. Escolha outro." | [Penpot T60](../../telas/index.md#t60) «Este login já está em uso. Escolha outro.» |

## Valores

| O que | Valor | Fonte |
|---|---|---|
| Nome | Obrigatório. Na tela: `Nome completo *` | #10, Penpot T60 |
| Login | Obrigatório e único | #10, SQL |
| Perfil | Obrigatório. Administrador ou Controlador de estoque (no banco, `ADMINISTRADOR` ou `CONTROLADOR`) | #10, SQL |
| Situação | Ativo ou Inativo. Não é campo do formulário; a conta nova aparece como Ativo. Obrigatória no banco, sem valor padrão | Penpot T60, SQL |
| Senha | Aceita vazio no banco. Nunca aparece no cadastro | SQL, Penpot T60 |
| Primeiro acesso | "Gerar link de configuração de uso único" aparece selecionado; o acesso pode ser preparado depois | Penpot T60 |
| Validade do link | 24 horas, uso único | Penpot T60 |
| Filtros da lista | Todos os perfis, Todas as situações, Limpar filtros | Penpot T60 |
| Indicadores da lista | Total de contas, Ativos, Inativos, Administradores | Penpot T60 |

## Dados

O banco é uma proposta em revisão ([SQL](../../banco/banco-de-dados.sql)).

Tabela `usuario`:

| Coluna | O que guarda | Aceita vazio? |
|---|---|---|
| `id` | Identificador gerado pelo banco (chave primária) | Não |
| `nome` | Nome da pessoa | Não |
| `login` | Login usado para entrar, único | Não |
| `senha_hash` | Hash da senha | Sim |
| `perfil` | `ADMINISTRADOR` ou `CONTROLADOR` | Não |
| `ativo` | Situação da conta | Não |

Tabela `link_acesso`, que guarda os links de acesso ([mapa de campos](../../banco/banco-de-dados-campos.md)). Confira no SQL quais colunas aceitam vazio.

| Coluna | O que guarda |
|---|---|
| `id` | Identificador do link |
| `usuario_id` | Conta a que o link pertence |
| `token_hash` | Hash do código do link, único |
| `solicitado_em` | Data e hora da solicitação |
| `gerado_por_id` | Quem gerou o link (autor) |
| `gerado_em` | Data e hora da geração |
| `expira_em` | Fim da validade (24 horas) |
| `usado_em` | Quando foi usado (uso único) |
| `invalidado_em` | Quando deixou de valer, como na troca por um link novo |

## Telas

As pessoas e as quantidades mostradas no protótipo são exemplos.

| Tela | O que mostra |
|---|---|
| [`T60 · Lista de usuários`](../../telas/index.md#t60) | Botões "+ Novo usuário" e "Auditoria". Indicadores de contas. Busca por nome ou login, filtros de perfil e situação, "Limpar filtros". Colunas Nome, Login, Perfil, Situação e Ações. Ações: Editar, Inativar, Reativar. Confirmação "Inativar usuário" e aviso de que o histórico foi preservado. Paginação. |
| [`T60 · Cadastro de usuário`](../../telas/index.md#t60) | Campos `Nome completo *`, `Login *` e `Perfil *`, sem campo Situação. Quadro "Proteções". Bloco "Primeiro acesso", com o link selecionado e a alternativa de preparar o acesso depois. Botões "Cancelar" e "Salvar usuário". Erro: "Este login já está em uso. Escolha outro." Sucesso: "Usuário cadastrado", link válido por 24 h, "Cadastrar outro" e "Copiar link de acesso". |
| [`T60 · Editar usuário`](../../telas/index.md#t60) | Campos `Nome completo *`, `Login *` e `Perfil *`. Quadro "Proteções". Quadro "Acesso e recuperação", com "Gerar novo link de configuração" e a última solicitação (data, hora e autor). Botões "Cancelar" e "Salvar alterações". |
| [`T60 · Editar usuário · Confirmar redefinição`](../../telas/index.md#t60) | Confirmação sobre a tela de edição. Avisa que o link anterior será invalidado, que a ação registra a autora com data e hora e que nenhuma senha será exibida. Botões "Cancelar" e "Gerar novo link". |
| `Janela · Redefinir acesso` | Pergunta se deve redefinir o acesso da pessoa. Avisa que o link anterior deixa de valer. Botões "Cancelar" e "Gerar novo link". |
| `Janela · Link gerado` | "Novo link gerado". O anterior deixou de valer e o novo vale 24 horas. Botão "Fechar". |
| `Janela · Link copiado` | "Link copiado". Pede envio por canal seguro; 24 horas e uso único. Botão "Fechar". |
| `Janela · Usuário salvo` | "Usuário salvo". As alterações já estão valendo. Botão "Fechar". |

## Em aberto

- Perfil Usuário, que consulta e retira: a [reunião de 10/12](../../resumo-da-reuniao-projeto-sesilab.md#2-perfis-de-acesso) cita três perfis. A P2 da issue #1 prevê só dois logins, e a tela e o banco também têm dois. Não há tela para o terceiro ([DECISOES §3](../../decisoes.md#3-em-aberto-não-inventar)). Pergunte ao time na issue.

## Checklist de mudança

- [ ] Telas: conferir as quatro telas T60 e as quatro janelas, em desktop e mobile.
- [ ] Banco: conferir as tabelas `usuario` e `link_acesso`, a unicidade de `login` e os valores de `perfil`.
- [ ] Regras: manter as proteções do próprio usuário e do último Administrador ativo.
- [ ] Histórico: garantir que inativar não apaga o autor das movimentações.
- [ ] Login e permissões: conferir o efeito em HU01 e HU03.
- [ ] Decisões: ler `docs/decisoes.md` e rodar `python3 scripts/verificar_decisoes.py`.

## Relacionados

- [Domínio acesso](../acesso.md): reúne as funcionalidades de entrada e permissão.
- [HU01, Login](../../historia-de-usuario.md#hu01--login): conta inativa não entra.
- [HU03, Permissões por perfil](../../historia-de-usuario.md#hu03--permissões-por-perfil): o que cada perfil pode fazer.
- [HU20, Histórico de movimentações](../../historia-de-usuario.md#hu20--histórico-de-movimentações): mostra quem fez cada movimentação.
