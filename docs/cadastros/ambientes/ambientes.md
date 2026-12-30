---
type: hub
dominio: cadastros
funcionalidade: ambientes
titulo: "Ambientes"
resumo: "Cadastro dos ambientes, o primeiro nível onde ficam os locais: nome, tipo (interno ou depósito externo), prefixo e inativação."
palavras_chave: [ambiente, depósito externo, prefixo, Maker, Biomaker, Educativo, cadastros auxiliares, inativar]
---

# Ambientes

[Índice](../../index.md) · domínio [cadastros](../cadastros.md)

## O que faz

O Administrador cadastra os ambientes, como Maker, Biomaker e Depósito externo. Todo local de armazenamento pertence a um ambiente, e o estoque pode ser consultado por ambiente. O tipo separa os ambientes internos, onde há atividades, dos depósitos externos, que não recebem oficinas. O ambiente também limita o que aparece no formulário de retirada e quantas turmas são liberadas ao mesmo tempo.

## Regras

| Id | Regra | Fonte |
|---|---|---|
| <a id="rn-cad-ambientes-01"></a>RN-CAD-AMBIENTES-01 | O Administrador mantém os ambientes, junto com os outros cadastros auxiliares. | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «usuários, cadastros auxiliares (ambientes, tipos de local, categorias, unidades, ícones)» |
| <a id="rn-cad-ambientes-02"></a>RN-CAD-AMBIENTES-02 | Todo local pertence a um ambiente. A hierarquia é Ambiente → Tipo de local → Local. | [HU04](../../historia-de-usuario.md#hu04--cadastro-de-ambientes) «todo local de armazenamento pertença a um ambiente» |
| <a id="rn-cad-ambientes-03"></a>RN-CAD-AMBIENTES-03 | Os campos são nome, tipo e prefixo. Nome e tipo são obrigatórios. O prefixo é opcional. | [HU04](../../historia-de-usuario.md#hu04--cadastro-de-ambientes) «Campos: nome (obrigatório e único), tipo (obrigatório; Interno ou Depósito externo)» |
| <a id="rn-cad-ambientes-04"></a>RN-CAD-AMBIENTES-04 | Não há dois ambientes com o mesmo nome. | [HU04](../../historia-de-usuario.md#hu04--cadastro-de-ambientes) «Não é permitido dois ambientes com o mesmo nome.» |
| <a id="rn-cad-ambientes-05"></a>RN-CAD-AMBIENTES-05 | Na comparação de nomes, maiúsculas e minúsculas não contam. A tela e o banco acrescentam isso à HU04. | [Penpot T61](../../telas/index.md#t61) «Já existe “Maker”. Maiúsculas e minúsculas não diferenciam o nome.»; [SQL](../../banco/banco-de-dados.sql) «CREATE UNIQUE INDEX ambiente_nome_unico ON ambiente (lower(nome));» |
| <a id="rn-cad-ambientes-06"></a>RN-CAD-AMBIENTES-06 | O prefixo entra no código dos locais. A HU04 o tratava só como informativo. | [Penpot T61](../../telas/index.md#t61) «Usado no código dos locais, como M01.» |
| <a id="rn-cad-ambientes-07"></a>RN-CAD-AMBIENTES-07 | O prefixo não muda depois que o ambiente tiver locais. | [Penpot T61](../../telas/index.md#t61) «Não muda depois que houver locais.» |
| <a id="rn-cad-ambientes-08"></a>RN-CAD-AMBIENTES-08 | Inativar tira o ambiente das listas de escolha, mas ele continua onde já é usado. Pode ser reativado. | [Penpot T61](../../telas/index.md#t61) «Ele some das listas de escolha e continua onde já é usado.» |
| <a id="rn-cad-ambientes-09"></a>RN-CAD-AMBIENTES-09 | Depósito externo guarda material e não recebe oficinas. | [Penpot T61](../../telas/index.md#t61) «Depósitos externos guardam material, mas não recebem oficinas.» |
| <a id="rn-cad-ambientes-10"></a>RN-CAD-AMBIENTES-10 | Cada ambiente tem no máximo um agendamento liberado, e os horários não se sobrepõem. | [DECISOES §2](../../decisoes.md#2-decidido-não-desfazer) «Um agendamento liberado por ambiente e nenhum horário sobreposto.» |
| <a id="rn-cad-ambientes-11"></a>RN-CAD-AMBIENTES-11 | O formulário de retirada mostra só consumíveis com saldo no ambiente do agendamento. | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «mostra apenas itens consumíveis com saldo em locais do ambiente do agendamento» |
| <a id="rn-cad-ambientes-12"></a>RN-CAD-AMBIENTES-12 | A carga inicial sugerida tem cinco ambientes (ver Valores). | [HU04](../../historia-de-usuario.md#hu04--cadastro-de-ambientes) «Carga inicial sugerida (seção 2): Maker (M), Biomaker (B), Educativo (E)» |
| <a id="rn-cad-ambientes-13"></a>RN-CAD-AMBIENTES-13 | O cadastro deve contemplar responsividade e acessibilidade. | [HU04](../../historia-de-usuario.md#hu04--cadastro-de-ambientes) «A acessibilidade deve estar contemplada.» |

## Valores

| O que | Valor | Fonte |
|---|---|---|
| Nome | Obrigatório e único, sem diferenciar maiúsculas | HU04, Penpot T61, SQL |
| Tipo | Obrigatório: Interno (`INTERNO`) ou Depósito externo (`DEPOSITO_EXTERNO`). A janela de novo ambiente mostra "Interno" preenchido | Penpot T61, SQL |
| Prefixo | Opcional e único quando preenchido. Ex.: M, B, E | HU04, SQL |
| Estado | Ativo ou inativo | SQL, Penpot T61 |
| Carga inicial sugerida | Maker (M), Biomaker (B), Educativo (E), Estoque Educativo (Experimento Lab) e Depósito externo | HU04 |

## Dados

O banco é uma proposta em revisão. Tabela `ambiente`:

| Coluna | Guarda | Aceita vazio |
|---|---|---|
| `ambiente.id` | Identificador gerado, chave primária | Não |
| `ambiente.nome` | Nome do ambiente, único sem diferenciar maiúsculas (índice em `lower(nome)`) | Não |
| `ambiente.tipo` | `INTERNO` ou `DEPOSITO_EXTERNO` | Não |
| `ambiente.prefixo` | Prefixo de código, único | Sim |
| `ambiente.ativo` | Se o ambiente está ativo | Não |

O SQL proposto não impede mudar o prefixo de um ambiente com locais; a aplicação precisa validar ([RN-CAD-AMBIENTES-07](#rn-cad-ambientes-07)).

O SQL proposto não impede oficina nem agendamento em depósito externo; a aplicação precisa validar ([RN-CAD-AMBIENTES-09](#rn-cad-ambientes-09)).

## Telas

| Tela | O que mostra |
|---|---|
| `T61 · Cadastros auxiliares · Ambientes` ([T61](../../telas/index.md#t61)) | Lista com Nome, Tipo, Prefixo, Locais e Ações. Botões `Novo ambiente`, `Editar` e `Inativar`. Aviso sobre depósitos externos e total de locais e ambientes. Perfil Administrador |
| `Janela · Ambientes · Novo ambiente` | `Nome *`, `Tipo *` e `Prefixo (opcional)`. Botões `Cancelar` e `Salvar` |
| `Janela · Ambientes · Editar` | Os mesmos campos, com o aviso de que o prefixo não muda depois que houver locais. `Cancelar` e `Salvar` |
| `Janela · Ambientes · Nome repetido` | Erro: "Já existe “Maker”. Maiúsculas e minúsculas não diferenciam o nome." Botão `Corrigir` |
| `Janela · Ambientes · Inativar` | Pergunta de confirmação, quantos locais usam o ambiente e o efeito da inativação. `Cancelar` e `Inativar` |
| `Janela · Ambientes · Salvo` | "Alteração salva" e "A lista de ambientes foi atualizada." Botão `Voltar à lista` |

A [issue #3](https://github.com/SouJavaBrasilia/SesiLab/issues/3), de design, registra a criação da tela de cadastro de ambientes no Penpot.

## Em aberto

- **Reativação.** A janela diz que dá para reativar, mas os textos das telas não mostram a ação nem como um inativo aparece na lista. Fonte: Penpot T61. Pergunte ao time na issue.
- **Mudança de tipo.** Nenhuma fonte diz se um ambiente com locais ou agendamentos pode virar depósito externo, ou o contrário. Fontes: HU04 e Penpot T61. Pergunte ao time na issue.
- **Ambiente da oficina e do agendamento.** Não está decidido se podem ser diferentes. Fonte: [DECISOES §3](../../decisoes.md#3-em-aberto-não-inventar). Pergunte ao time na issue.
- **Caixa que muda de ambiente.** Não há tela nem regra sobre o que acontece. Fonte: [DECISOES §3](../../decisoes.md#3-em-aberto-não-inventar). Pergunte ao time na issue.

## Checklist de mudança

- Telas: conferir a T61 e as cinco janelas de Ambientes.
- Banco: conferir a tabela `ambiente`, os valores de `tipo`, as restrições `UNIQUE` e o índice `ambiente_nome_unico`.
- Regras: conferir [decisoes.md](../../decisoes.md#2-decidido-não-desfazer), em especial o limite de agendamento por ambiente.
- Outros hubs: rever locais, agendamentos, oficinas, totens e formulário de retirada.
- Rodar `python3 scripts/verificar_decisoes.py`.

## Relacionados

- [Cadastros](../cadastros.md): domínio desta funcionalidade.
- [T61](../../telas/index.md#t61): tela dos cadastros auxiliares.
- [HU09, Cadastro de locais](../../historia-de-usuario.md#hu09--cadastro-de-locais): os locais ficam dentro dos ambientes.
- [HU16, Cadastro de totens](../../historia-de-usuario.md#hu16--cadastro-de-totens): cadastro dos aparelhos usados na retirada.
- [HU21, Agendamento de oficina](../../historia-de-usuario.md#hu21--cadastro-de-agendamento-de-oficina): o agendamento usa o ambiente.
