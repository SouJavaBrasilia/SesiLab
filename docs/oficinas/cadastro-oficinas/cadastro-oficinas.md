---
type: hub
dominio: oficinas
funcionalidade: cadastro-oficinas
titulo: "Cadastro de oficinas e lista de materiais"
resumo: "Como cadastrar uma oficina com ambiente e lista de materiais prevista, e como a lista alimenta os avisos de falta de material."
palavras_chave: [oficina, nova oficina, lista de materiais, material previsto, ambiente, falta de material, HU15, T41]
---

# Cadastro de oficinas e lista de materiais

[Índice](../../index.md) · domínio [oficinas](../oficinas.md)

## O que faz

O Controlador de estoque ou o Administrador cadastra as oficinas ([HU15](../../HISTORIA-DE-USUARIO.md#hu15--cadastro-de-oficinas), [#14](https://github.com/SouJavaBrasilia/SesiLab/issues/14)). Cada oficina tem um ambiente e pode ter uma lista de materiais prevista por realização. A lista serve para avisar quando o material não cobre uma oficina agendada e para planejar a reposição. O comportamento depende do ambiente escolhido, dos itens consumíveis da lista e da unidade de cada item.

## Regras

| Id | Regra | Fonte |
|---|---|---|
| <a id="rn-ofi-cadastro-01"></a>RN-OFI-CADASTRO-01 | O nome é obrigatório e único. Nome repetido gera mensagem de erro. | [HU15](../../HISTORIA-DE-USUARIO.md#hu15--cadastro-de-oficinas) «nome (obrigatório e único)»; [Penpot T41](../../telas/index.md#t41) «Já existe uma oficina com este nome. Use outro nome.» |
| <a id="rn-ofi-cadastro-02"></a>RN-OFI-CADASTRO-02 | O ambiente é obrigatório. Só ambientes internos podem ser escolhidos. | [HU15](../../HISTORIA-DE-USUARIO.md#hu15--cadastro-de-oficinas) «ambiente (obrigatório, lista da HU04, só ambientes internos)» |
| <a id="rn-ofi-cadastro-03"></a>RN-OFI-CADASTRO-03 | A lista de materiais é opcional. A oficina pode ser salva sem ela e preenchida depois. | [Penpot T41](../../telas/index.md#t41) «Você pode salvar e preencher depois.» |
| <a id="rn-ofi-cadastro-04"></a>RN-OFI-CADASTRO-04 | A lista aceita itens consumíveis, com a quantidade por realização. | [HU15](../../HISTORIA-DE-USUARIO.md#hu15--cadastro-de-oficinas) «itens consumíveis (HU11) com quantidade por realização» |
| <a id="rn-ofi-cadastro-05"></a>RN-OFI-CADASTRO-05 | Patrimônio não entra na lista, porque não é consumido. A #14 também citava "caixa de oficina" como tipo de item. Isso mudou com a #17: caixa é tipo de local. | [HU15](../../HISTORIA-DE-USUARIO.md#hu15--cadastro-de-oficinas) «Patrimônio não entra na lista (não é consumido — P11).»; [DECISOES §2](../../DECISOES.md#2-decidido-não-desfazer) «Caixa é um **tipo de local**, em Locais e mapa» |
| <a id="rn-ofi-cadastro-06"></a>RN-OFI-CADASTRO-06 | O mesmo item aparece uma só vez na lista da oficina. Para mudar, altera-se a quantidade da linha. | [HU15](../../HISTORIA-DE-USUARIO.md#hu15--cadastro-de-oficinas) «O mesmo item não pode aparecer duas vezes na lista da mesma oficina.» |
| <a id="rn-ofi-cadastro-07"></a>RN-OFI-CADASTRO-07 | A quantidade segue a regra de fração da unidade do item. Unidade sem fração exige número inteiro. | [HU15](../../HISTORIA-DE-USUARIO.md#hu15--cadastro-de-oficinas) «A quantidade da lista respeita a regra de fração da unidade do item (HU08).» |
| <a id="rn-ofi-cadastro-08"></a>RN-OFI-CADASTRO-08 | Ao agendar, o sistema avisa se faltar material no ambiente. O agendamento continua permitido. | [Penpot T41](../../telas/index.md#t41) «Ao agendar, o sistema avisa se faltar material no ambiente.» |
| <a id="rn-ofi-cadastro-09"></a>RN-OFI-CADASTRO-09 | A lista é a base da previsão de falta de material no painel de alertas (T14). | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «É a base da previsão de insuficiência no T14.» |

## Valores

| O quê | Valor | Fonte |
|---|---|---|
| Nome | Obrigatório (`*`) e único | Penpot T41, HU15 |
| Ambiente | Obrigatório (`*`), só internos. Exemplos na tela: Maker, Biomaker, Educativo, Estoque Educativo | Penpot T41, HU15 |
| Descrição | Opcional | Penpot T41, HU15 |
| Lista de materiais | Opcional, de zero a vários itens | Penpot T41, HU15 |
| Quantidade | Obrigatória (`*`) em cada linha. Fração só se a unidade permitir | Penpot T41, HU15 |
| Item repetido | Não permitido | HU15, SQL |
| Falta de material | Gera aviso, não bloqueia o agendamento | Penpot T41 |

Mensagens de erro da tela:

- "Informe o nome da oficina."
- "Selecione o ambiente."
- "Já existe uma oficina com este nome. Use outro nome."
- "Motor 3 V já está na lista. Altere a quantidade desta linha." (o item é exemplo)
- "Esta unidade não permite fração. Informe um número inteiro."

## Dados

O banco é uma proposta em revisão (`docs/2026-12-23-review-bruno/banco-de-dados.sql`).

| Coluna | O que guarda | Vazio? |
|---|---|---|
| `oficina.id` | Identificador, gerado pelo banco. Chave primária | Não |
| `oficina.nome` | Nome da oficina, único | Não |
| `oficina.ambiente_id` | Ambiente da oficina (referência a `ambiente`) | Não |
| `oficina.descricao` | Descrição | Sim |
| `oficina_material.oficina_id` | Oficina dona da linha (referência a `oficina`) | Não |
| `oficina_material.item_id` | Item previsto (referência a `item`) | Não |
| `oficina_material.quantidade_prevista` | Quantidade por realização, `numeric(12,3)` | Não |

A chave primária (`oficina_id`, `item_id`) impede item repetido. As definições das duas tabelas não restringem ambiente interno, item consumível nem fração por unidade.

## Telas

| Tela | O que mostra |
|---|---|
| `HU15 · T41 · L0 · Oficinas` ([T41](../../telas/index.md#t41)) | Lista vazia: "Nenhuma oficina cadastrada". Ações "Nova oficina" e "Abrir Agenda" |
| `HU15 · T41 · L1 · Oficinas após salvar` ([T41](../../telas/index.md#t41)) | "Oficina salva". Busca, filtro de ambiente, materiais e próxima realização. Ações "Ver detalhe", "Editar", "Agendar" e "Consumo por oficina" |
| `HU15 · T41 · F0 · Cadastro vazio` ([T41](../../telas/index.md#t41)) | Campos Nome `*`, Ambiente `*`, Descrição; "Nenhum material adicionado"; "+ Adicionar material", "Cancelar", "Salvar oficina" |
| `HU15 · T41 · A0 · Selecionar ambiente` ([T41](../../telas/index.md#t41)) | Lista de ambientes aberta; "Somente ambientes internos." |
| `HU15 · T41 · F1 · Com materiais` ([T41](../../telas/index.md#t41)) | Formulário com três materiais, quantidade, unidade, regra de fração e "Remover" |
| `HU15 · T41 · F2 · Sem materiais` ([T41](../../telas/index.md#t41)) | Formulário preenchido sem materiais; pode salvar |
| `HU15 · T41 · F3 · Um material previsto` ([T41](../../telas/index.md#t41)) | Formulário preenchido com um material |
| `Janela · Adicionar materiais` | "Buscar item consumível", com unidade e saldo no Maker. "Cancelar" e "Adicionar 2 itens" (exemplo). A quantidade é informada na oficina |
| `HU15 · T41 · A2 · Adicionar item repetido` ([T41](../../telas/index.md#t41)) | Item já adicionado e sua quantidade atual. "Voltar e alterar quantidade" ou "Escolher outro material" |
| `HU15 · T41 · E1 · Item repetido` ([T41](../../telas/index.md#t41)) | Erro na linha: o item já está na lista |
| `HU15 · T41 · E2 · Obrigatórios` ([T41](../../telas/index.md#t41)) | Erros de nome e ambiente não informados |
| `HU15 · T41 · E3 · Nome existente` ([T41](../../telas/index.md#t41)) | Erro de nome repetido e "Ver oficina existente" |
| `HU15 · T41 · E4 · Quantidade inválida` ([T41](../../telas/index.md#t41)) | Erro de fração em unidade que só aceita inteiro |
| `HU15 · T41 · D1 · Detalhe com materiais` ([T41](../../telas/index.md#t41)) | Ambiente, descrição, materiais e aviso de agendamento. "Voltar para oficinas", "Editar oficina", "Agendar realização" |
| `HU15 · T41 · D2 · Detalhe sem materiais` ([T41](../../telas/index.md#t41)) | Detalhe com "Sem materiais" |
| `HU15 · T41 · D3 · Detalhe com um material` ([T41](../../telas/index.md#t41)) | Detalhe com um material |
| `HU15 · T41 · D4 · Detalhe com falta de material` ([T41](../../telas/index.md#t41)) | Quantidade prevista e saldo no ambiente, aviso de falta para a próxima realização. "Registrar entrada", "Abrir painel de alertas" |

## Em aberto

Em todos os casos, pergunte ao time na issue.

- Kits, reserva, modelos de oficina, participantes e agendamentos importados: pedidos na [reunião](../../Resumo%20da%20reuni%C3%A3o%20%E2%80%93%20Projeto%20SESILAB.md#8-controle-de-oficinas-e-montagem-de-kits), sem tela ([DECISOES §3](../../DECISOES.md#3-em-aberto-não-inventar)). Isso inclui preparar kits para oficinas itinerantes.
- O ambiente do agendamento pode ser diferente do da oficina? Vem preenchido e o banco não bloqueia (HU21, [DECISOES §3](../../DECISOES.md#3-em-aberto-não-inventar)).
- Há o botão "Editar oficina", mas as telas lidas não incluem a edição salva nem exclusão ou desativação de oficina. HU15 e #14 não definem essas regras.

## Checklist de mudança

- Ler [DECISOES.md](../../DECISOES.md) antes.
- Telas: conferir lista, formulário, janela de materiais, erros e detalhes (T41).
- Banco: conferir `oficina` e `oficina_material`, e as referências a `ambiente` e `item`.
- Regras: nome único, ambiente interno, só consumíveis, sem repetição e fração da unidade.
- Efeitos: conferir o aviso no agendamento (T11), o painel de alertas (T14) e o consumo por oficina (T51).
- Atualizar a [página do domínio](../oficinas.md) e os hubs afetados.
- Rodar `python3 scripts/verificar_decisoes.py`.

## Relacionados

- [Domínio oficinas](../oficinas.md): como o cadastro se liga às outras funcionalidades.
- [Índice de telas, T41](../../telas/index.md#t41): telas desta funcionalidade.
- [HU21, agendamento](../../HISTORIA-DE-USUARIO.md#hu21--cadastro-de-agendamento-de-oficina): usa a oficina e o ambiente.
- [HU08, unidades de medida](../../HISTORIA-DE-USUARIO.md#hu08--cadastro-de-unidades-de-medida): define a regra de fração.
- [HU04, ambientes](../../HISTORIA-DE-USUARIO.md#hu04--cadastro-de-ambientes): origem da lista de ambientes.
- [HU11, item consumível](../../HISTORIA-DE-USUARIO.md#hu11--cadastro-de-item-consumível): itens que entram na lista.
