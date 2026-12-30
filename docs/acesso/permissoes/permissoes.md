---
type: hub
dominio: acesso
funcionalidade: permissoes
titulo: "Permissões por perfil"
resumo: "O que Administrador e Controlador de estoque veem no menu e podem acessar, e o que acontece no acesso negado."
palavras_chave: [permissão, perfil, administrador, controlador de estoque, menu, acesso negado, usuário, auditoria, HU03]
---

# Permissões por perfil

[Índice](../../index.md) · domínio [acesso](../acesso.md)

## O que faz

Define o que cada perfil logado vê no menu e pode abrir (HU03). Os perfis com tela são Administrador e Controlador de estoque. O Administrador cuida também da administração do sistema. O Controlador cuida da operação do estoque. O objetivo é proteger as configurações. O perfil "Usuário" está em aberto.

## Regras

| Id | Regra | Fonte |
|---|---|---|
| <a id="rn-ace-permissoes-01"></a>RN-ACE-PERMISSOES-01 | Há login só para Administrador e Controlador de estoque. A turma não é perfil de acesso, é um cadastro. O perfil "Usuário" está em aberto. | [#1 P2](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «Login só para Admin e Controlador de estoque» |
| <a id="rn-ace-permissoes-02"></a>RN-ACE-PERMISSOES-02 | O Administrador faz tudo o que o Controlador faz e também a administração. | [HU03](../../historia-de-usuario.md#hu03--permissões-por-perfil) «O Administrador faz tudo o que o Controlador faz» |
| <a id="rn-ace-permissoes-03"></a>RN-ACE-PERMISSOES-03 | Somente o Administrador acessa: usuários, cadastros auxiliares (ambientes, tipos de local, categorias, ícones e unidades) e totens. | [HU03](../../historia-de-usuario.md#hu03--permissões-por-perfil) «cadastros auxiliares (ambientes, tipos de local, categorias de local, ícones e unidades»; [#1 §5](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «categorias, unidades, ícones), dispositivos, importação das planilhas, auditoria» |
| <a id="rn-ace-permissoes-04"></a>RN-ACE-PERMISSOES-04 | Administrador e Controlador acessam: locais e mapa, catálogo de itens (consumível e patrimônio), turmas, oficinas, entrada, transferência, ajuste/baixa e histórico. | [HU03](../../historia-de-usuario.md#hu03--permissões-por-perfil) «entrada, transferência, ajuste/baixa e histórico»; [Penpot HU03](../../telas/index.md) «Operação: visão geral, locais e mapa, catálogo de itens, turmas, oficinas e agenda.» |
| <a id="rn-ace-permissoes-05"></a>RN-ACE-PERMISSOES-05 | Na importação das planilhas, o Controlador corrige as pendências em Operação › Catálogo de itens › Pendências da importação, sem o menu Importação. Só o Administrador envia e confirma o lote. | [DECISOES §2](../../decisoes.md#2-decidido-não-desfazer) «O Administrador envia e confirma o lote»; [Penpot T62](../../telas/index.md#t62) «Operação › Catálogo de itens › Pendências da importação» |
| <a id="rn-ace-permissoes-06"></a>RN-ACE-PERMISSOES-06 | Uma função fora do perfil não aparece no menu. Ex.: o Controlador não vê Usuários, Cadastros auxiliares nem Totens. | [HU03](../../historia-de-usuario.md#hu03--permissões-por-perfil) «Uma função fora do perfil não aparece no menu.» |
| <a id="rn-ace-permissoes-07"></a>RN-ACE-PERMISSOES-07 | O acesso direto a uma função fora do perfil, por endereço, é negado. | [HU03](../../historia-de-usuario.md#hu03--permissões-por-perfil) «O acesso direto a uma função fora do perfil, por endereço, é negado.» |
| <a id="rn-ace-permissoes-08"></a>RN-ACE-PERMISSOES-08 | No acesso negado, a tela explica o motivo, orienta falar com um administrador e oferece voltar ao início. | [Penpot HU03](../../telas/index.md) «Seu perfil não tem permissão para abrir esta página.» |
| <a id="rn-ace-permissoes-09"></a>RN-ACE-PERMISSOES-09 | O cadastro auxiliar de categorias de local é só do Administrador. No cadastro do local, Administrador e Controlador escolhem a categoria. Mudou: a referência da HU03 deixava a categoria do local só com o Administrador. | [HU03](../../historia-de-usuario.md#hu03--permissões-por-perfil) «cadastros auxiliares (ambientes, tipos de local, categorias de local»; [#15](https://github.com/SouJavaBrasilia/SesiLab/issues/15) «Controlador de estoque ou Administrador»; [Penpot T23](../../telas/index.md#t23) «Perfil: Controlador de estoque» |
| <a id="rn-ace-permissoes-10"></a>RN-ACE-PERMISSOES-10 | Caixa não tem função própria: é um tipo de local. Patrimônio é um tipo de item do catálogo. Mudou com #17 e #18. | [HU03](../../historia-de-usuario.md#hu03--permissões-por-perfil) «caixa passou a ser um tipo de local, sem função própria» |
| <a id="rn-ace-permissoes-11"></a>RN-ACE-PERMISSOES-11 | Responsividade e acessibilidade devem estar contempladas. | [HU03](../../historia-de-usuario.md#hu03--permissões-por-perfil) «A acessibilidade deve estar contemplada.» |
| <a id="rn-ace-permissoes-12"></a>RN-ACE-PERMISSOES-12 | A Auditoria é só do Administrador. Ela se abre em Administração › Usuários › Auditoria. | [#1 §5](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «dispositivos, importação das planilhas, auditoria»; [Penpot T54](../../telas/index.md#t54) «Administração › Usuários › Auditoria» |
| <a id="rn-ace-permissoes-13"></a>RN-ACE-PERMISSOES-13 | O Controlador tem o Painel de alertas. Ele se abre pela Visão geral. | [#1 §5](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «painel de alertas de estoque»; [Penpot Visão geral](../../telas/index.md) «Operação › Visão geral» |
| <a id="rn-ace-permissoes-14"></a>RN-ACE-PERMISSOES-14 | A etiqueta do local se abre pelo local, em Locais e mapa. | [#1 T23](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «gerar etiqueta com QR Code»; [Penpot T22](../../telas/index.md#t22) «Etiqueta do local» |
| <a id="rn-ace-permissoes-15"></a>RN-ACE-PERMISSOES-15 | O Controlador faz inventário. Ele se abre por Movimentações, em "Conferir estoque", ou pelo conteúdo do local. | [#1 §5](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «**painel de alertas de estoque**; etiquetas; inventário; relatórios»; telas [Movimentações · Início](../../telas/index.md) e [T22](../../telas/index.md#t22) |
| <a id="rn-ace-permissoes-16"></a>RN-ACE-PERMISSOES-16 | Os relatórios não têm item próprio no menu. Consumo por turma (T50) fica no caminho de Turmas. Consumo por oficina (T51), em Oficinas e agenda. Posição de estoque (T52), em Catálogo de itens. Tentativas bloqueadas (T53), em Histórico. | [Penpot T50](../../telas/index.md#t50) «Operação › Turmas › Turma 7º A › Consumo C-014»; [Penpot T52](../../telas/index.md#t52) «Operação › Catálogo de itens › Posição de estoque»; [Penpot T53](../../telas/index.md#t53) «Estoque › Histórico › Tentativas bloqueadas»; tela [T41](../../telas/index.md#t41), "Consumo por oficina" |

## Valores

| O que | Valor | Fonte |
|---|---|---|
| Perfis com tela | Administrador; Controlador de estoque | Penpot HU03 |
| Menu OPERAÇÃO (os dois) | Visão geral, Locais e mapa, Catálogo de itens, Turmas, Oficinas e agenda | Penpot HU03 |
| Menu ESTOQUE (os dois) | Movimentações, Histórico | Penpot HU03 |
| Menu ADMINISTRAÇÃO (só Administrador) | Usuários, Cadastros auxiliares, Importação, Totens | Penpot HU03 |
| Auditoria (só Administrador) | Dentro de Usuários | Penpot T54 |
| Pendências da importação (Controlador) | Dentro de Catálogo de itens | Penpot T62 |
| Inventário | Por Movimentações ou pelo conteúdo do local | Penpot Movimentações e T22 |
| Relatórios | Sem item de menu; dentro de Turmas, Oficinas e agenda, Catálogo de itens e Histórico | Penpot T41, T50, T52, T53 |
| Áreas mostradas na visão geral | 11 para Administrador; 7 para Controlador | Penpot HU03 |
| Função fora do perfil | Oculta no menu; negada no acesso direto | HU03 |

"Totens" é o nome na HU03 e na tela. A [issue #1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) chama de "dispositivos".

## Dados

O banco é uma proposta em revisão ([SQL](../../banco/banco-de-dados.sql)). O perfil e a situação da conta ficam na tabela `usuario`. O SQL não tem tabela de permissões por função.

| Coluna de `usuario` | O que guarda | Aceita vazio? |
|---|---|---|
| `id` | Identificador, gerado pelo banco | Não |
| `nome` | Nome do usuário | Não |
| `login` | Nome para entrar; único | Não |
| `senha_hash` | Hash da senha | Sim |
| `perfil` | Perfil: só `ADMINISTRADOR` ou `CONTROLADOR` | Não |
| `ativo` | Situação da conta: ativa ou não | Não |

## Telas

| Tela | O que mostra |
|---|---|
| `HU03 · Administrador` | Perfil "Administrador". Menu com OPERAÇÃO, ESTOQUE e ADMINISTRAÇÃO. Texto "Você tem acesso às rotinas de estoque e às configurações administrativas." Quadro "O que aparece no menu". Ação "Sair". |
| `HU03 · Controlador de estoque` | Perfil "Controlador de estoque". Menu com OPERAÇÃO e ESTOQUE. Texto "As opções administrativas ficam ocultas." Em Administração: "sem itens disponíveis para este perfil". Ação "Sair". |
| `HU03 · Acesso negado` | Título "Acesso negado". Mensagem "Seu perfil não tem permissão para abrir esta página. Se precisar de acesso, fale com um administrador." Botão "Voltar ao início". |

## Em aberto

- **Perfil "Usuário", que consulta e retira.** Está na [reunião de 10/12](../../resumo-da-reuniao-projeto-sesilab.md#2-perfis-de-acesso), na [#3](https://github.com/SouJavaBrasilia/SesiLab/issues/3) («Criar menu de usuário comum») e no README. A #1 P2 diz que só há dois logins. Não há tela. Fonte: [DECISOES §3](../../decisoes.md#3-em-aberto-não-inventar). Pergunte ao time na issue.

## Checklist de mudança

- Telas: conferir `HU03 · Administrador`, `HU03 · Controlador de estoque` e `HU03 · Acesso negado`.
- Menu e acesso direto: uma função nova precisa de perfil definido, menu coerente e bloqueio por endereço.
- Entradas fora do menu: conferir Pendências da importação, Auditoria, Painel de alertas, etiqueta do local, inventário e relatórios (T50 a T53).
- Banco: conferir [banco-de-dados.sql](../../banco/banco-de-dados.sql) e [banco-de-dados-campos.md](../../banco/banco-de-dados-campos.md).
- Regras: conferir [decisoes.md](../../decisoes.md) e a [HU03](../../historia-de-usuario.md#hu03--permissões-por-perfil).
- Outros hubs: rever os das funções cujo acesso mudou.
- Responsividade e acessibilidade: conferir nas telas alteradas.
- Rodar `python3 scripts/verificar_decisoes.py`.

## Relacionados

- [Domínio acesso](../acesso.md): visão das partes de acesso.
- [HU01 — Login](../../historia-de-usuario.md#hu01--login): entrada dos perfis no sistema.
- [HU02 — Cadastro de usuários](../../historia-de-usuario.md#hu02--cadastro-de-usuários): função exclusiva do Administrador.
- [Issue #3](https://github.com/SouJavaBrasilia/SesiLab/issues/3): protótipo de login e navegação por perfil.
