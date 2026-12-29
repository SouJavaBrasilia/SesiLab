---
type: fluxo
id: login
---

# Entrar, errar a senha, recuperar o acesso, usuário inativo

[Fluxos](index.md)

## Passos

Vale para Administrador e Controlador de estoque. A turma não tem login e usa o totem ([RN-ACE-LOGIN-04](../acesso/login/login.md#rn-ace-login-04)). Os detalhes estão no hub [Login e recuperação de acesso](../acesso/login/login.md).

| # | Passo | Tela | Regra |
|---|---|---|---|
| 1 | **Entrar:** a pessoa informa usuário e senha e aciona "Entrar". | [`00 · Login`](../telas/index.md) | [RN-ACE-LOGIN-01](../acesso/login/login.md#rn-ace-login-01), [RN-ACE-LOGIN-02](../acesso/login/login.md#rn-ace-login-02) |
| 2 | Com dados corretos e usuário ativo, ela entra e vê só o menu do seu perfil. As ações ficam no nome dela. | [`00 · Login`](../telas/index.md) | [RN-ACE-LOGIN-06](../acesso/login/login.md#rn-ace-login-06), [RN-ACE-LOGIN-08](../acesso/login/login.md#rn-ace-login-08) |
| 3 | **Senha errada:** aparece "Usuário ou senha inválidos." e a pessoa continua no login. A mensagem não diz qual dado está errado. | [`00 · Login · Erro`](../telas/index.md) | [RN-ACE-LOGIN-05](../acesso/login/login.md#rn-ace-login-05) |
| 4 | **Usuário inativo:** o acesso é negado, mesmo com usuário e senha corretos. | [`00 · Login`](../telas/index.md) | [RN-ACE-LOGIN-03](../acesso/login/login.md#rn-ace-login-03) |
| 5 | **Recuperar o acesso:** a pessoa aciona "Esqueci minha senha", informa o mesmo usuário que usa para entrar e aciona "Solicitar recuperação". | [`00 · Recuperar acesso · Solicitar`](../telas/index.md) | [RN-ACE-LOGIN-13](../acesso/login/login.md#rn-ace-login-13) |
| 6 | Aparece "Solicitação recebida". A resposta não confirma se a conta existe. A solicitação só vai para um administrador se o login existir e estiver ativo. A pessoa aguarda o contato pelo canal seguro combinado. | [`00 · Recuperar acesso · Confirmação`](../telas/index.md) | [RN-ACE-LOGIN-09](../acesso/login/login.md#rn-ace-login-09), [RN-ACE-LOGIN-10](../acesso/login/login.md#rn-ace-login-10) |
| 7 | O administrador gera um link de configuração de uso único, em "Redefinir acesso". A geração não está disponível para conta inativa. | [`T60 · Editar usuário`](../telas/index.md#t60) | [RN-ACE-LOGIN-13](../acesso/login/login.md#rn-ace-login-13), [Penpot T60](../telas/index.md#t60) «Indisponível para contas inativas.» |
| 8 | Pelo link, a pessoa informa a nova senha e a confirmação, e aciona "Salvar nova senha". A senha tem no mínimo 12 caracteres, com letras e números. A mesma tela serve ao primeiro acesso. | [`00 · Recuperar acesso · Nova senha`](../telas/index.md) | [RN-ACE-LOGIN-11](../acesso/login/login.md#rn-ace-login-11), [RN-ACE-LOGIN-15](../acesso/login/login.md#rn-ace-login-15), [RN-ACE-LOGIN-16](../acesso/login/login.md#rn-ace-login-16), [RN-ACE-LOGIN-17](../acesso/login/login.md#rn-ace-login-17) |
| 9 | Aparece "Senha atualizada". A pessoa aciona "Ir para o login" e entra com a nova senha. | [`00 · Recuperar acesso · Sucesso`](../telas/index.md) | [RN-ACE-LOGIN-01](../acesso/login/login.md#rn-ace-login-01) |
| 10 | **Link já usado ou com mais de 24 h:** aparece "Link inválido ou expirado". A pessoa pode acionar "Solicitar novo link" ou "Voltar para o login". | [`00 · Recuperar acesso · Link expirado`](../telas/index.md) | [RN-ACE-LOGIN-14](../acesso/login/login.md#rn-ace-login-14) |
| 11 | **Sair:** a opção "Sair" encerra a sessão e volta para o login. | [`00 · Login`](../telas/index.md) | [RN-ACE-LOGIN-07](../acesso/login/login.md#rn-ace-login-07) |

A [HU01](../HISTORIA-DE-USUARIO.md#hu01--login) não fala em recuperação de acesso. As telas atuais mostram esse fluxo.

## Em aberto

- **Aviso ao usuário inativo:** a HU01 diz que o acesso é negado, mas as fontes lidas não dizem qual mensagem aparece. Pergunte ao time na issue.
- **Canal seguro:** as telas dizem que o link chega por um canal combinado com o administrador, mas as fontes lidas não dizem qual é. Pergunte ao time na issue.
- **Sessão e tentativas:** não há tempo de expiração da sessão nem limite de tentativas definidos. Pergunte ao time na issue.
- **Segurança do login:** a [#26](https://github.com/SouJavaBrasilia/SesiLab/issues/26) levanta salt no banco, ataque via HTML/JS e, como bônus, OAuth2 com PKCE. Não há decisão. Pergunte ao time na issue.
- **Perfil "Usuário":** a [reunião](../Resumo%20da%20reuni%C3%A3o%20%E2%80%93%20Projeto%20SESILAB.md#2-perfis-de-acesso) cita quem consulta e retira. A premissa P2 da issue #1 prevê só dois logins. Não há tela ([DECISOES §3](../DECISOES.md#3-em-aberto-não-inventar)). Pergunte ao time na issue.
- **Retirada por QR Code:** a autenticação nesse fluxo ainda precisa ser validada ([reunião](../Resumo%20da%20reuni%C3%A3o%20%E2%80%93%20Projeto%20SESILAB.md#retirada-por-qr-code)). Pergunte ao time na issue.

## Diagrama

![Entrar, errar a senha, recuperar o acesso, usuário inativo](images/login.svg)

Fonte do diagrama. Depois de editar, gere o SVG de novo com `plantuml -tsvg`.

```plantuml
@startuml
start
:Abrir "00 · Login";
if (Esqueceu a senha?) then (sim)
  :Acionar "Esqueci minha senha";
  :Informar o usuário em "Solicitar";
  :Acionar "Solicitar recuperação";
  :Ver "Solicitação recebida";
  if (Login existe e está ativo?) then (sim)
    :Solicitação vai para um administrador;
    :Administrador gera o link em T60;
    :Pessoa recebe o link pelo canal combinado;
    if (Link já usado ou com mais de 24 h?) then (sim)
      :Ver "Link inválido ou expirado";
      :Solicitar novo link ou voltar para o login;
      stop
    else (não)
      :Definir e confirmar a nova senha;
      :Acionar "Salvar nova senha";
      :Ver "Senha atualizada";
      :Acionar "Ir para o login";
      stop
    endif
  else (não)
    :Solicitação não é encaminhada;
    stop
  endif
else (não)
  :Informar usuário e senha;
  :Acionar "Entrar";
  if (Usuário e senha corretos?) then (não)
    :Ver "00 · Login · Erro";
    :Continuar no login;
    stop
  elseif (Usuário ativo?) then (não)
    :Acesso negado;
    stop
  else (sim)
    :Ver o menu do seu perfil;
    :Acionar "Sair";
    :Encerrar a sessão e voltar ao login;
    stop
  endif
endif
@enduml
```
