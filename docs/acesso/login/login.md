---
type: hub
dominio: acesso
funcionalidade: login
titulo: "Login e recuperação de acesso"
resumo: "Entrada com usuário e senha para Administrador e Controlador de estoque, erro genérico, saída da sessão, recuperação de acesso por link e definição de nova senha."
palavras_chave: [login, senha, entrar, sair, sessão, esqueci minha senha, recuperar acesso, nova senha, primeiro acesso, link expirado, link de acesso, usuário inativo, perfil]
---

# Login e recuperação de acesso

[Índice](../../index.md) · domínio [acesso](../acesso.md)

## O que faz

Administrador e Controlador de estoque entram no sistema com usuário e senha. O perfil define o menu que aparece depois da entrada. As ações ficam registradas no nome de quem entrou. A turma não tem login: os participantes usam o formulário no totem do ambiente. Quem esqueceu a senha pede a recuperação a um administrador e define a nova senha por um link de uso único. A [HU01](../../historia-de-usuario.md#hu01--login) não fala em recuperação; as telas atuais mostram esse fluxo.

## Regras

| Id | Regra | Fonte |
|---|---|---|
| <a id="rn-ace-login-01"></a>RN-ACE-LOGIN-01 | A entrada é feita com usuário e senha. | [HU01](../../historia-de-usuario.md#hu01--login) «Login com usuário e senha.» |
| <a id="rn-ace-login-02"></a>RN-ACE-LOGIN-02 | Só entra usuário ativo com perfil Administrador ou Controlador. | [HU01](../../historia-de-usuario.md#hu01--login) «Só usuários ativos com perfil Administrador ou Controlador conseguem entrar.» |
| <a id="rn-ace-login-03"></a>RN-ACE-LOGIN-03 | Usuário inativo tem o acesso negado, mesmo com usuário e senha corretos. | [HU01](../../historia-de-usuario.md#hu01--login) «Dado que meu usuário foi inativado» |
| <a id="rn-ace-login-04"></a>RN-ACE-LOGIN-04 | A turma não tem login. Os participantes usam só o totem. | [HU01](../../historia-de-usuario.md#hu01--login) «A turma não tem login. Os participantes usam só o totem.» |
| <a id="rn-ace-login-05"></a>RN-ACE-LOGIN-05 | O erro de login é genérico: "Usuário ou senha inválidos". Não diz qual dos dois está errado. A pessoa continua na tela de login. | [HU01](../../historia-de-usuario.md#hu01--login) «sem dizer qual dos dois está errado.» |
| <a id="rn-ace-login-06"></a>RN-ACE-LOGIN-06 | Depois de entrar, o usuário vê só o menu do seu perfil. | [HU01](../../historia-de-usuario.md#hu01--login) «Após o login, o usuário vê só o menu do seu perfil» |
| <a id="rn-ace-login-07"></a>RN-ACE-LOGIN-07 | A opção "Sair" encerra a sessão e volta para a tela de login. | [HU01](../../historia-de-usuario.md#hu01--login) «Existe a opção "Sair", que encerra a sessão.» |
| <a id="rn-ace-login-08"></a>RN-ACE-LOGIN-08 | O login é a base da rastreabilidade: cada movimentação fica no nome de quem registrou. A retirada no totem leva o usuário que liberou o formulário ([DECISOES §2](../../decisoes.md#2-decidido-não-desfazer)). | [Penpot 00 · Login](../../telas/index.md) «cada movimentação fica no nome de quem registrou.» |
| <a id="rn-ace-login-09"></a>RN-ACE-LOGIN-09 | A recuperação só é encaminhada a um administrador se o login existir e estiver ativo. | [Penpot 00 · Recuperar acesso](../../telas/index.md) «Se o login existir e estiver ativo, a solicitação será encaminhada a um administrador.» |
| <a id="rn-ace-login-10"></a>RN-ACE-LOGIN-10 | A resposta ao pedido de recuperação não revela se a conta existe. | [Penpot 00 · Recuperar acesso](../../telas/index.md) «Não confirmamos a existência da conta.» |
| <a id="rn-ace-login-11"></a>RN-ACE-LOGIN-11 | O link de configuração vale por 24 h e exige troca da senha. | [Penpot 00 · Recuperar acesso](../../telas/index.md) «O link de configuração é válido por 24 h e exige troca da senha.» |
| <a id="rn-ace-login-12"></a>RN-ACE-LOGIN-12 | O login deve contemplar responsividade e acessibilidade. | [HU01](../../historia-de-usuario.md#hu01--login) «A acessibilidade deve estar contemplada.» |
| <a id="rn-ace-login-13"></a>RN-ACE-LOGIN-13 | O administrador pode gerar um link de configuração de uso único. | [Penpot 00 · Recuperar acesso · Solicitar](../../telas/index.md) «Um administrador poderá gerar um link de configuração de uso único.» |
| <a id="rn-ace-login-14"></a>RN-ACE-LOGIN-14 | Link já usado ou com mais de 24 h é recusado. A pessoa pode solicitar um novo. | [Penpot 00 · Recuperar acesso · Link expirado](../../telas/index.md) «Este link já foi usado ou passou das 24 h de validade.» |
| <a id="rn-ace-login-15"></a>RN-ACE-LOGIN-15 | A nova senha tem no mínimo 12 caracteres, com letras e números. Vale no primeiro acesso e na recuperação. O banco não garante essa regra: só guarda o hash (`usuario.senha_hash`), então a aplicação precisa validar ([SQL](../../banco/banco-de-dados.sql)). | [Penpot 00 · Recuperar acesso · Nova senha](../../telas/index.md) «Mínimo de 12 caracteres, com letras e números.» |
| <a id="rn-ace-login-16"></a>RN-ACE-LOGIN-16 | A confirmação deve ser igual à nova senha. | [Penpot 00 · Recuperar acesso · Nova senha](../../telas/index.md) «Os valores devem ser iguais.» |
| <a id="rn-ace-login-17"></a>RN-ACE-LOGIN-17 | Nenhuma senha aparece para o administrador. | [Penpot 00 · Recuperar acesso · Nova senha](../../telas/index.md) «Nenhuma senha aparece para o administrador.» |

## Valores

| Item | Valor | Fonte |
|---|---|---|
| Perfis com login | `ADMINISTRADOR` e `CONTROLADOR` | SQL `usuario`, [HU01](../../historia-de-usuario.md#hu01--login), [issue #1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) (P2) |
| Situação do usuário | Ativo ou inativo; obrigatória no banco | SQL `usuario`, HU01 |
| Login | Obrigatório e único no banco | SQL `usuario` |
| Senha | Guardada como hash; a coluna aceita vazio | SQL `usuario` |
| Nova senha | Obrigatória (`*`); mínimo de 12 caracteres, com letras e números | Penpot `00 · Recuperar acesso · Nova senha` |
| Confirmação da nova senha | Obrigatória (`*`); igual à nova senha | Penpot `00 · Recuperar acesso · Nova senha` |
| Mensagem de erro | "Usuário ou senha inválidos." | Penpot `00 · Login · Erro` |
| Link de acesso | Uso único; validade de 24 h | Penpot `00 · Recuperar acesso · Solicitar` e `· Link expirado` |

## Dados

O banco é uma proposta em revisão.

**`usuario`**

| Coluna | O que guarda | Aceita vazio |
|---|---|---|
| `usuario.id` | Identificador, gerado pelo banco | Não |
| `usuario.nome` | Nome do usuário | Não |
| `usuario.login` | Nome de usuário para entrar; único | Não |
| `usuario.senha_hash` | Hash da senha | Sim |
| `usuario.perfil` | `ADMINISTRADOR` ou `CONTROLADOR` | Não |
| `usuario.ativo` | Se o usuário está ativo | Não |

**`link_acesso`**

| Coluna | O que guarda | Aceita vazio |
|---|---|---|
| `link_acesso.id` | Identificador, gerado pelo banco | Não |
| `link_acesso.usuario_id` | Usuário a que o registro pertence (`usuario`) | Não |
| `link_acesso.token_hash` | Hash do token do link; único | Sim |
| `link_acesso.solicitado_em` | Data e hora do pedido | Sim |
| `link_acesso.gerado_por_id` | Usuário que gerou o link (`usuario`) | Sim |
| `link_acesso.gerado_em` | Data e hora da geração | Sim |
| `link_acesso.expira_em` | Data e hora em que o link expira | Sim |
| `link_acesso.usado_em` | Data e hora do uso | Sim |
| `link_acesso.invalidado_em` | Data e hora da invalidação | Sim |

## Telas

| Tela | O que mostra |
|---|---|
| `00 · Login` | Campos "Usuário" ("Seu usuário") e "Senha" ("Digite sua senha"). Ações "Entrar" e "Esqueci minha senha". Avisa que o acesso é para Administrador e Controlador de estoque e que participantes usam o totem. |
| `00 · Login · Controlador` | A tela de login preenchida com um usuário de exemplo e a senha oculta. |
| `00 · Login · Erro` | A tela de login com o alerta "Usuário ou senha inválidos." e o botão de fechar (×). |
| `00 · Recuperar acesso · Solicitar` | Campo "Usuário" ("O mesmo usado para entrar."). Ações "Solicitar recuperação" e "Voltar para o login". Avisa que um administrador poderá gerar o link e que ele chega pelo canal combinado. |
| `00 · Recuperar acesso · Confirmação` | "Solicitação recebida". Não confirma a existência da conta. Em "Próximos passos", pede para aguardar o contato pelo canal seguro. Informa a validade de 24 h e a troca de senha. Ação "Voltar para o login". |
| `00 · Recuperar acesso · Nova senha` | "Definir nova senha", para o primeiro acesso ou a recuperação. Campos "Nova senha *" e "Confirmar nova senha *", com as exigências. Ação "Salvar nova senha". Avisa que o link deixa de valer após o uso. |
| `00 · Recuperar acesso · Link expirado` | "Link inválido ou expirado": o link já foi usado ou passou das 24 h. Ações "Solicitar novo link" e "Voltar para o login". Avisa que, em caso de indisponibilidade, nenhuma alteração é feita. |
| `00 · Recuperar acesso · Sucesso` | "Senha atualizada". Ação "Ir para o login". Orienta procurar um administrador se a pessoa não pediu a alteração. |

## Em aberto

- **Perfil "Usuário"**, que consulta e retira: aparece na [reunião](../../resumo-da-reuniao-projeto-sesilab.md#2-perfis-de-acesso) e na [#3](https://github.com/SouJavaBrasilia/SesiLab/issues/3) ("menu de usuário comum"). A P2 da issue #1 prevê só dois logins. Não há tela ([DECISOES §3](../../decisoes.md#3-em-aberto-não-inventar)). Pergunte ao time na issue.
- **Retirada por QR Code com autenticação:** o fluxo ainda precisa ser validado ([reunião](../../resumo-da-reuniao-projeto-sesilab.md#retirada-por-qr-code)). Pergunte ao time na issue.
- **Segurança do login:** a [#26](https://github.com/SouJavaBrasilia/SesiLab/issues/26) levanta salt no banco, ataque via HTML/JS e, como bônus, OAuth2 com PKCE. São pontos de estudo, sem decisão. Pergunte ao time na issue.
- **Canal seguro:** as telas dizem que o link chega por um canal combinado, mas as fontes lidas não dizem qual é. Pergunte ao time na issue.
- **Sessão e tentativas:** as fontes lidas não definem tempo de expiração da sessão nem limite de tentativas de login. Pergunte ao time na issue.

## Checklist de mudança

- Conferir as telas `00 · Login`, `00 · Login · Controlador` e `00 · Login · Erro`.
- Conferir as telas `00 · Recuperar acesso · Solicitar`, `· Confirmação`, `· Nova senha`, `· Link expirado` e `· Sucesso`.
- Manter genéricas a mensagem de erro e a resposta da recuperação.
- Manter iguais, nas telas e nas regras, a exigência da senha, o uso único e a validade do link.
- Conferir as tabelas `usuario` e `link_acesso`.
- Conferir as regras RN-ACE-LOGIN e os critérios da HU01.
- Se mudar perfil ou menu, conferir a página do domínio [acesso](../acesso.md), a HU02 e a HU03.
- Rodar `python3 scripts/verificar_decisoes.py`.

## Relacionados

- [Domínio acesso](../acesso.md): reúne as funcionalidades de acesso.
- [HU02 — Cadastro de usuários](../../historia-de-usuario.md#hu02--cadastro-de-usuários): cria e inativa quem pode entrar.
- [HU03 — Permissões por perfil](../../historia-de-usuario.md#hu03--permissões-por-perfil): define o menu visto depois do login.
