---
type: referencia
resumo: "Proposta de banco PostgreSQL do SesiLab: 26 tabelas, relações com as telas e questões em aberto."
palavras_chave: [banco, postgresql, tabelas, colunas, diagramas, modelo, sql]
---

# Banco de dados

[Índice](index.md)

O banco é uma **proposta em revisão** para a primeira migração. Não existe código da aplicação nesta revisão. O modelo tem 26 tabelas e 198 colunas, descritas em [banco-de-dados.sql](banco/banco-de-dados.sql) e mapeadas campo a campo em [banco-de-dados-campos.md](banco/banco-de-dados-campos.md). As regras de negócio ficam em [decisoes.md](decisoes.md); quando o banco e uma decisão divergirem, vale a decisão.

## Diagramas

Os seis diagramas da revisão de 23/12/2026 estão em `docs/banco/diagrams/`. O fonte PlantUML fica ao lado de cada imagem.

| Diagrama | O que mostra | Imagem | Fonte |
|---|---|---|---|
| 00 · Completo | Visão de todas as tabelas e suas ligações. | [SVG](banco/diagrams/00-completo.svg) | [PUML](banco/diagrams/00-completo.puml) |
| 01 · Cadastros | Ambientes, locais, ícones, unidades, categorias e itens. | [SVG](banco/diagrams/01-cadastros.svg) | [PUML](banco/diagrams/01-cadastros.puml) |
| 02 · Estoque | Item, patrimônio, lote, saldo e movimentação. | [SVG](banco/diagrams/02-estoque.svg) | [PUML](banco/diagrams/02-estoque.puml) |
| 03 · Oficinas | Turma, oficina, material previsto, totem e agendamento. | [SVG](banco/diagrams/03-oficinas.svg) | [PUML](banco/diagrams/03-oficinas.puml) |
| 04 · Acesso | Usuário, link de acesso, auditoria e importação. | [SVG](banco/diagrams/04-acesso.svg) | [PUML](banco/diagrams/04-acesso.puml) |
| 05 · Conferência | Inventário, itens conferidos e tentativas bloqueadas. | [SVG](banco/diagrams/05-conferencia.svg) | [PUML](banco/diagrams/05-conferencia.puml) |

## Tabelas por funcionalidade

Cada linha aponta para o hub que explica as regras e telas daquela tabela.

| Tabela | O que guarda | Hub |
|---|---|---|
| `ambiente` | Ambiente interno ou depósito externo, com nome, tipo, prefixo e situação. | [Ambientes](cadastros/ambientes/ambientes.md) |
| `tipo_local` | Tipo de local, com nome e situação. | [Locais, tipos, categorias e mapa](cadastros/locais/locais.md) |
| `categoria_local` | Categoria de local, com nome e situação. | [Locais, tipos, categorias e mapa](cadastros/locais/locais.md) |
| `icone` | Ícone do local, com nome, arquivo SVG e situação. | [Locais, tipos, categorias e mapa](cadastros/locais/locais.md) |
| `local` | Local de guarda ou caixa, com código, ambiente, tipo, categoria, ícone, acesso e situação. | [Locais, tipos, categorias e mapa](cadastros/locais/locais.md) |
| `categoria_item` | Categoria de item, com nome e situação. Não tem estoque mínimo (decisão #21). | [Unidades de medida e categorias de item](cadastros/unidades-categorias/unidades-categorias.md) |
| `unidade` | Unidade de medida, com nome, sigla opcional, permissão de fração e situação. | [Unidades de medida e categorias de item](cadastros/unidades-categorias/unidades-categorias.md) |
| `item` | Item consumível ou patrimônio, com código, unidade, categoria, local sugerido, perecível, estoque mínimo, foto, etiqueta, código Protheus e situação. | [Catálogo e cadastro de itens](estoque/itens/itens.md) |
| `bem_patrimonial` | Peça patrimonial do item, com número de patrimônio, local e situação. Patrimônio é contado aqui, não em saldo. | [Catálogo e cadastro de itens](estoque/itens/itens.md) |
| `lote` | Lote do item, com código e validade. | [Entrada de material, lotes e saldo](estoque/entrada/entrada.md) |
| `saldo` | Quantidade do item em um local e lote; não aceita quantidade negativa nem item patrimonial. | [Entrada de material, lotes e saldo](estoque/entrada/entrada.md) |
| `movimentacao` | Entrada, retirada, transferência, ajuste, baixa ou estorno, com item, lote ou peça, locais, quantidade, motivo, agendamento, totem, usuário e chave idempotente. Não pode ser editada nem apagada; correção é estorno. | [Histórico de movimentações](estoque/historico/historico.md) |
| `tentativa_bloqueada` | Tentativa de retirada sem saldo, com agendamento, item, local, totem, quantidade pedida, saldo do momento e data. | [Retirada no totem durante a oficina](oficinas/retirada/retirada.md) |
| `inventario` | Conferência de um local, com status, responsável, início e conclusão; só um inventário aberto por local. | [Inventário](estoque/inventario/inventario.md) |
| `inventario_item` | Item, lote, quantidade do sistema, quantidade contada e movimentação gerada em uma conferência. | [Inventário](estoque/inventario/inventario.md) |
| `turma` | Turma, com nome, instituição, responsável, contato livre e situação. | [Turmas](oficinas/turmas/turmas.md) |
| `oficina` | Oficina, com nome, ambiente e descrição. | [Cadastro de oficinas e lista de materiais](oficinas/cadastro-oficinas/cadastro-oficinas.md) |
| `oficina_material` | Material previsto e quantidade por realização de uma oficina. | [Cadastro de oficinas e lista de materiais](oficinas/cadastro-oficinas/cadastro-oficinas.md) |
| `totem` | Tablet de um ambiente, com nome, situação, código de pareamento, expiração, token e última conexão. | [Totens (tablets dos ambientes)](cadastros/totens/totens.md) |
| `agendamento` | Realização de oficina para uma turma em ambiente e horário, com totem, status, código de consumo e responsáveis por criar, alterar, liberar, encerrar e cancelar. | [Agenda e agendamento de oficinas](oficinas/agenda/agenda.md) |
| `usuario` | Usuário administrador ou controlador, com nome, login, hash de senha, perfil e situação. | [Cadastro de usuários](acesso/usuarios/usuarios.md) |
| `link_acesso` | Link de uso único para definir ou recuperar senha, com token, solicitação, geração, expiração, uso e invalidação. | [Login e recuperação de acesso](acesso/login/login.md) |
| `evento_auditoria` | Evento auditado, com data, usuário, ação, entidade, contexto, origem, ambiente e totem. | [Auditoria](acesso/auditoria/auditoria.md) |
| `importacao` | Lote de carga inicial ou CSV, com conteúdo, status, chave idempotente, envio e fechamento. | [Importação das planilhas](estoque/importacao/importacao.md) |
| `importacao_arquivo` | Arquivo de uma importação, com nome, tamanho, status e mensagem de erro. | [Importação das planilhas](estoque/importacao/importacao.md) |
| `importacao_linha` | Linha de um arquivo importado, com dados originais, ação, status, problema, correção, motivo de exclusão, item, movimentação e quem tratou. | [Importação das planilhas](estoque/importacao/importacao.md) |

## Regras que o banco garante

- O saldo não aceita quantidade negativa.
- Toda movimentação tem usuário (`movimentacao.usuario_id` é obrigatório).
- `movimentacao` é imutável: para corrigir, registra-se um `ESTORNO` ligado por `estorno_de_id` (trigger `movimentacao_imutavel`).
- `saldo` não aceita item do tipo `PATRIMONIO`; a peça fica em `bem_patrimonial` (trigger `saldo_sem_patrimonio`).
- Só um agendamento liberado por ambiente, e turma inativa não pode ser agendada (decisão #1, P8; índice e trigger do SQL).
- Não há horários sobrepostos no mesmo ambiente entre agendamentos `AGENDADO` e `LIBERADO` (restrição `ag_sem_sobreposicao`). A [HU21](historia-de-usuario.md#hu21--cadastro-de-agendamento-de-oficina) pede mais: «sobrepõe a outro agendamento não cancelado no mesmo ambiente». O banco aceita sobreposição com um agendamento `ENCERRADO`; esse caso precisa ser tratado no código ou no SQL.
- Um inventário aberto por local e uma linha por item e lote em `inventario_item` (índices únicos do SQL).
- `ambiente`, `tipo_local`, `categoria_local`, `icone`, `categoria_item`, `unidade`, `oficina`, `totem` e `usuario.login` têm nomes ou login únicos sem diferenciar maiúsculas (índices do SQL). `local.codigo` fica fora: o `UNIQUE` dele diferencia maiúsculas (ver a lista abaixo).
- A lista de categorias de item não tem estoque mínimo (decisão #21). `item.estoque_minimo` está no item por suposição; ver [Em aberto](#em-aberto).

## O que o código precisa fazer (o banco não garante)

O [SQL](banco/banco-de-dados.sql) lista estes pontos em «O que este arquivo NÃO garante e o código Java precisa fazer».

- Gravar a movimentação e o saldo na mesma transação. O SQL não obriga os dois a concordar.
- Baixar o saldo em um só `UPDATE`, com a condição `quantidade >= :q`.
- Em transferência, travar os dois saldos na mesma ordem (`ORDER BY id`), para evitar deadlock.
- Gerar `chave_idempotente` uma vez por retirada e repetir a mesma chave ao tentar de novo.
- Criar os índices nas chaves estrangeiras usadas nas consultas.
- Só desativar um local que não tenha itens.
- Não inativar turma com agendamento futuro ou formulário liberado ([tela T40](telas/index.md#t40)). O gatilho `agendamento_valido` só impede agendar uma turma já inativa; não barra a inativação. Este ponto não está na lista do SQL.
- Em `AJUSTE`, gravar em `quantidade` a quantidade contada menos o saldo.
- Aceitar só números inteiros em unidade que não permite fração.
- Na retirada do totem, gravar em `movimentacao.usuario_id` o `agendamento.liberado_por_id`, ou seja, quem liberou o formulário (decisão #1, P6).
- Converter `local.codigo` para maiúsculas antes de gravar e comparar. A [tela T23](telas/index.md#t23) pede «Único, em maiúsculas», mas o banco aceita `M01` e `m01` como locais diferentes. Este ponto não está na lista do SQL.
- Impedir `UPDATE` e `DELETE` em `evento_auditoria`, no código ou com um trigger. A [tela T54](telas/index.md#t54) diz «Nenhum registro pode ser alterado ou apagado», mas o trigger de imutabilidade existe só em `movimentacao`. Este ponto não está na lista do SQL.

## Em aberto

Questões que afetam o modelo, a maioria registrada em [decisoes.md](decisoes.md); pergunte ao time na issue antes de mudar o banco.

- Categoria e ícone do local são obrigatórios? A tela não mostra `*` e o banco aceita vazio (#15).
- O ambiente do agendamento pode ser diferente do da oficina? O banco não bloqueia (HU21).
- Onde fica o estoque mínimo depois da #21? Hoje está no item, comparado ao saldo total; é suposição, não decisão.
- O que acontece ao mudar uma caixa de ambiente? Não há tela (#17).
- O que é a "Etiqueta" do item: código, imagem ou QR Code? Hoje é campo de texto opcional (#22).
- Sobras voltam ao estoque depois da oficina? A decisão #1 P9 diz que não; a reunião pede registrar o que voltou e a tela T12 ainda diz que não voltam.
- Contato da turma só aceita e-mail na tela? A tela pede e-mail e o banco aceita texto (#12).

As questões abaixo também estão em aberto, e o SQL atual não as cobre:

- Perfil Usuário, que consulta e retira. `usuario.perfil` hoje prevê só administrador e controlador.
- Kits, reserva, modelos de oficina, participantes e agendamentos importados.
- Local de estoque ou de uso contínuo; item restrito ou livre.
- Empréstimo e devolução de patrimônio.
- Campos do item criados pelo Administrador. Hoje o item tem campos fixos.
- Registro dos locais criados pela carga inicial. `importacao_linha` não tem ação nem vínculo de local ([fluxo da carga](fluxos/importacao-planilhas.md#em-aberto)).

## Relacionados

- [Campos das telas → banco](banco/banco-de-dados-campos.md): qual campo de cada tela vira qual coluna.
- [SQL da revisão](banco/banco-de-dados.sql): definição das tabelas, chaves e triggers.
- [Decisões em vigor](decisoes.md): regras que o banco deve respeitar.
- [Catálogo de itens](estoque/itens/itens.md), [inventário](estoque/inventario/inventario.md), [agenda](oficinas/agenda/agenda.md), [importação](estoque/importacao/importacao.md) e [auditoria](acesso/auditoria/auditoria.md): hubs que usam as tabelas.
