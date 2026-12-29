---
type: hub
dominio: cadastros
funcionalidade: totens
titulo: "Totens (tablets dos ambientes)"
resumo: "Cadastro dos totens (tablets), vínculo de cada um a um ambiente, código de pareamento, situação e conexão (HU16, T63)."
palavras_chave: [totem, totens, tablet, dispositivo, pareamento, ambiente, formulário de retirada, inativar, T63, HU16]
---

# Totens (tablets dos ambientes)

[Índice](../../index.md) · domínio [cadastros](../cadastros.md)

## O que faz

O Administrador cadastra os totens e vincula cada um a um ambiente (HU16, T63). Os participantes usam o totem para registrar retiradas, sem login. O ambiente do totem define quais itens aparecem. O formulário só abre com uma oficina liberada nesse ambiente. Um totem inativo não funciona.

## Regras

| Id | Regra | Fonte |
|---|---|---|
| <a id="rn-cad-totens-01"></a>RN-CAD-TOTENS-01 | Só o Administrador cadastra, edita e inativa totens. | [HU16](../../HISTORIA-DE-USUARIO.md#hu16--cadastro-de-totens) «Só o Administrador cadastra, edita e inativa totens.» |
| <a id="rn-cad-totens-02"></a>RN-CAD-TOTENS-02 | O nome do totem é obrigatório e único. Nome repetido é recusado. | [Penpot T63](../../telas/index.md#t63) «Já existe um totem com este nome.» |
| <a id="rn-cad-totens-03"></a>RN-CAD-TOTENS-03 | O cadastro tem nome (obrigatório e único), ambiente (obrigatório) e situação (ativo ou inativo). Só ambientes internos aparecem; depósito não recebe totem. | [HU16](../../HISTORIA-DE-USUARIO.md#hu16--cadastro-de-totens) «Campos: nome/identificação do totem (obrigatório e único), ambiente (obrigatório, só ambientes internos) e situação (ativo/inativo).» |
| <a id="rn-cad-totens-04"></a>RN-CAD-TOTENS-04 | Cada totem atende um ambiente. Um ambiente pode ter vários totens. | [Penpot T63](../../telas/index.md#t63) «Cada totem atende um ambiente.» |
| <a id="rn-cad-totens-05"></a>RN-CAD-TOTENS-05 | Totem inativo não funciona. | [HU16](../../HISTORIA-DE-USUARIO.md#hu16--cadastro-de-totens) «Totem inativo não funciona.» |
| <a id="rn-cad-totens-06"></a>RN-CAD-TOTENS-06 | Inativar desliga o formulário de retirada naquele totem. O histórico é mantido. | [Penpot T63](../../telas/index.md#t63) «As retiradas já feitas continuam no histórico.» |
| <a id="rn-cad-totens-07"></a>RN-CAD-TOTENS-07 | Trocar o ambiente de um totem encerra o formulário aberto nele. | [Penpot T63](../../telas/index.md#t63) «Trocar o ambiente encerra o formulário aberto neste totem.» |
| <a id="rn-cad-totens-08"></a>RN-CAD-TOTENS-08 | Depois do cadastro, a tela mostra um código de pareamento para ligar o totem. O código vale 15 minutos. | [Penpot T63](../../telas/index.md#t63) «O código vale por 15 minutos.» |
| <a id="rn-cad-totens-09"></a>RN-CAD-TOTENS-09 | O formulário só abre quando há oficina liberada no ambiente do totem. | [Penpot T63](../../telas/index.md#t63) «O formulário só abre quando houver uma oficina liberada no ambiente do totem.» |
| <a id="rn-cad-totens-10"></a>RN-CAD-TOTENS-10 | O formulário lista só itens do ambiente da oficina (P12). | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «O formulário mostra apenas itens consumíveis com saldo em locais do ambiente» |
| <a id="rn-cad-totens-11"></a>RN-CAD-TOTENS-11 | Na retirada pelo totem, o usuário da movimentação é quem liberou o formulário (P6). | [Decisões §2](../../DECISOES.md#2-decidido-não-desfazer) «Na retirada do totem, é **quem liberou o formulário**.» |

O que mudou: a issue #1 chamava a tela de "T63 Dispositivos"; hoje ela é "Totens". A HU16 dizia "protótipo pendente"; as telas já existem.

## Valores

| O quê | Valor | Fonte |
|---|---|---|
| Nome do totem | Obrigatório (`*`), único | HU16, Penpot T63 |
| Ambiente | Obrigatório (`*`), só internos | HU16, Penpot T63 |
| Situação | Ativo ou inativo | HU16 |
| Conexão | A lista mostra "Online" ou há quanto tempo está sem conexão (ex.: "Sem conexão há 2 h") | Penpot T63 |
| Código de pareamento | Vale 15 minutos. Exemplo na tela: "K7Q-4M2" | Penpot T63 |
| Totens por ambiente | Um ou mais | HU16 |

A HU16 também pede responsividade e acessibilidade.

## Dados

Tabela `totem`, do [SQL da revisão](../../2026-12-23-review-bruno/banco-de-dados.sql). É uma proposta em revisão.

| Coluna | O que guarda | Aceita vazio? |
|---|---|---|
| `id` | Identificador gerado pelo banco (chave primária) | Não |
| `nome` | Nome do totem, único | Não |
| `ambiente_id` | Ambiente atendido (referência a `ambiente.id`) | Não |
| `ativo` | Situação: ativo ou inativo | Não |
| `codigo_pareamento` | Código para ligar o totem, único | Sim |
| `codigo_expira_em` | Data e hora em que o código expira | Sim |
| `token_hash` | Hash do token do totem | Sim |
| `ultima_conexao_em` | Data e hora da última conexão | Sim |

O SQL proposto só exige que o ambiente exista. Ele não verifica o tipo do ambiente e, portanto, não impede um totem em depósito externo. A aplicação precisa validar isso.

## Telas

| Tela | O que mostra |
|---|---|
| [`T63 · Totens · Lista`](../../telas/index.md#t63) | Menu Administração › Totens. Colunas Nome, Ambiente, Conexão, Situação e Ações. Botões "Novo totem", "Editar" e "Inativar". Aviso de que o formulário depende de oficina liberada. |
| [`Janela · Totens · Novo totem`](../../telas/index.md#t63) | Campos "Nome do totem *" e "Ambiente *". Avisos de nome único e só ambientes internos. "Cancelar" e "Salvar". |
| [`Janela · Totens · Código`](../../telas/index.md#t63) | "Totem cadastrado", código de pareamento, validade de 15 minutos e "Concluir". |
| [`Janela · Totens · Editar`](../../telas/index.md#t63) | Nome e ambiente. Aviso de que trocar o ambiente encerra o formulário aberto. "Cancelar" e "Salvar". |
| [`Janela · Totens · Inativar`](../../telas/index.md#t63) | Confirmação: o formulário para de funcionar e o histórico fica. "Cancelar" e "Inativar". |
| [`Janela · Totens · Nome repetido`](../../telas/index.md#t63) | Erro "Já existe um totem com este nome." e botão "Corrigir". |
| [`Janela · Totens · Salvo`](../../telas/index.md#t63) | "Alteração salva", aviso de lista atualizada e "Voltar à lista". |

## Em aberto

- **Novo código de pareamento:** as telas só mostram o código depois do cadastro. Não dizem como gerar outro se ele expirar ou se o tablet for trocado (Penpot T63). Pergunte ao time na issue.
- **Reativar totem:** a HU16 cita a situação ativo/inativo, mas a lista só mostra "Editar" e "Inativar" (Penpot T63). Pergunte ao time na issue.
- **Conexão:** nenhuma fonte diz depois de quanto tempo o totem deixa de aparecer como "Online". Pergunte ao time na issue.
- **Celular dos participantes:** a [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) sugere, como alternativa ao totem, um link ou QR temporário do agendamento. Não há tela. Pergunte ao time na issue.
- **Retirada por QR Code:** citada na reunião de 10/12, segue sem tela ([Decisões §3](../../DECISOES.md#3-em-aberto-não-inventar)). Pergunte ao time na issue.

## Checklist de mudança

- Conferir a tela `T63 · Totens · Lista` e as janelas de Totens, em desktop e mobile.
- Conferir a tabela `totem` e a referência a `ambiente`.
- Manter o nome único na tela e no banco.
- Manter a validação de só ambientes internos na tela e na aplicação; o SQL proposto não garante essa regra.
- Verificar o efeito no formulário de retirada: troca de ambiente, inativação e oficina liberada.
- Verificar quem fica registrado como usuário da retirada (quem liberou o formulário).
- Revisar os hubs de ambientes, agenda de oficinas e retirada.
- Rodar `python3 scripts/verificar_decisoes.py`.

## Relacionados

- [Cadastros](../cadastros.md): domínio desta funcionalidade.
- [HU04: ambientes](../../HISTORIA-DE-USUARIO.md#hu04--cadastro-de-ambientes): o totem é vinculado a um ambiente.
- [HU21: agendamento de oficina](../../HISTORIA-DE-USUARIO.md#hu21--cadastro-de-agendamento-de-oficina): a oficina do ambiente é o que o formulário atende.
- [Issue #1](https://github.com/SouJavaBrasilia/SesiLab/issues/1): formulário de retirada (T01), liberação (T12) e fluxo F1.

### Entrada de material (T30): não são regras do totem

Estes critérios aparecem nas [histórias de usuário](../../HISTORIA-DE-USUARIO.md), na entrada de material. Quem faz a entrada é o Controlador de estoque ou o Administrador. Não valem para o cadastro de totens.

| Critério da entrada | Trecho da fonte |
|---|---|
| Item obrigatório (só ativos), local de destino obrigatório e quantidade obrigatória, maior que zero. | «Campos: item (obrigatório, só itens ativos), local de destino (obrigatório), quantidade (obrigatória, maior que zero)» |
| Validade opcional. Observação opcional. | «validade (opcional) e observação (opcional — ex.: "1 com defeito").» |
| A unidade é a do item, só para leitura. | «A unidade é a do item e aparece só para leitura.» |
| A quantidade segue a regra de fração da unidade. | «A quantidade respeita a regra de fração da unidade (HU08).» |
| Data, hora e usuário são automáticos e não mudam. | «Data/hora e usuário são gravados automaticamente e não podem ser alterados.» |
| Salvar aumenta o saldo do item no local. | «Ao salvar, o saldo do item no local aumenta na quantidade informada.» |
| Validades diferentes do mesmo item e local ficam separadas. | «Entradas com validade diferente do mesmo item no mesmo local ficam separadas» |

O que mudou: a história fala só em "validade". A [tela T30](../../telas/index.md#t30) atual pede «Mês/ano de validade (opcional)» e avisa: «O lote vence no último dia do mês informado.»
