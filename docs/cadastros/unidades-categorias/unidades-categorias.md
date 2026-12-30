---
type: hub
dominio: cadastros
funcionalidade: unidades-categorias
titulo: "Unidades de medida e categorias de item"
resumo: "Unidades de medida com sigla e permissão de fração, e categorias de item sem estoque mínimo."
palavras_chave: [unidades, categorias de item, fração, sigla, cadastros auxiliares, T61, HU08]
---

# Unidades de medida e categorias de item

[Índice](../../index.md) · domínio [cadastros](../cadastros.md)

## O que faz

O Administrador mantém as unidades de medida e as categorias de item em Cadastros auxiliares (T61). A unidade define nome, sigla opcional e se a quantidade aceita fração; ela é usada no cadastro de itens e nas entradas e movimentações. A categoria de item agrupa os itens por assunto para facilitar a busca e os relatórios. A lista de categorias de item não tem estoque mínimo desde a #21. Quem define o formato das quantidades é a permissão de fração da unidade.

## Regras

| Id | Regra | Fonte |
| --- | --- | --- |
| <a id="rn-cad-unidades-01"></a>RN-CAD-UNIDADES-01 | A unidade tem nome obrigatório e único, sigla opcional e "permite fração" (sim/não). A sigla da unidade é opcional. | [HU08](../../historia-de-usuario.md#hu08--cadastro-de-unidades-de-medida) «Campos: nome (obrigatório e único), sigla (opcional) e "permite fração" (sim/não).» |
| <a id="rn-cad-unidades-02"></a>RN-CAD-UNIDADES-02 | Carga inicial de unidades: caixa, pacote, unidade, rolo, pote, kit, lata, bobina, placa e maleta. A unidade "cm" depende de confirmação (ver [Em aberto](#em-aberto)). | [HU08](../../historia-de-usuario.md#hu08--cadastro-de-unidades-de-medida) «Carga inicial (seção 3.1): caixa, pacote, unidade, rolo, pote, kit, lata, bobina, placa, maleta.» |
| <a id="rn-cad-unidades-03"></a>RN-CAD-UNIDADES-03 | Em unidades que não permitem fração, o sistema aceita só números inteiros. | [HU08](../../historia-de-usuario.md#hu08--cadastro-de-unidades-de-medida) «Em unidades que não permitem fração, o sistema aceita só números inteiros.» |
| <a id="rn-cad-unidades-04"></a>RN-CAD-UNIDADES-04 | Em unidades que permitem fração, o sistema aceita números decimais. | [HU08](../../historia-de-usuario.md#hu08--cadastro-de-unidades-de-medida) «Em unidades que permitem fração, o sistema aceita números decimais.» |
| <a id="rn-cad-unidades-05"></a>RN-CAD-UNIDADES-05 | A lista de categorias de item não tem estoque mínimo; não há coluna de estoque mínimo na aba Categorias de item. | [#21](https://github.com/SouJavaBrasilia/SesiLab/issues/21) «Remover a coluna estoque mínimo na tela cadastro auxiliares na Aba Categorias de itens» |
| <a id="rn-cad-unidades-06"></a>RN-CAD-UNIDADES-06 | O nome de unidade e de categoria de item não pode se repetir; maiúsculas e minúsculas não diferenciam o nome. | [Penpot T61](../../telas/index.md) «Maiúsculas e minúsculas não diferenciam o nome.» |
| <a id="rn-cad-unidades-07"></a>RN-CAD-UNIDADES-07 | Inativar unidade ou categoria de item tira a lista das escolhas, continua onde já é usada e pode ser reativada depois. | [Penpot T61](../../telas/index.md) «Ela some das listas de escolha e continua onde já é usada. Você pode reativar depois.» |
| <a id="rn-cad-unidades-08"></a>RN-CAD-UNIDADES-08 | Só desligar a permissão de fração da unidade se nenhum saldo tiver casas decimais. | [Penpot T61](../../telas/index.md) «Desligue “Permite fração” só se nenhum saldo tiver casas decimais.» |
| <a id="rn-cad-unidades-09"></a>RN-CAD-UNIDADES-09 | A categoria de item agrupa os itens por assunto para facilitar a busca e os relatórios. | [Penpot T61](../../telas/index.md) «Agrupe os itens por assunto para facilitar a busca e os relatórios.» |

## Valores

| Item | Valores e obrigatoriedade | Fonte |
| --- | --- | --- |
| Nome da unidade | Obrigatório e único; sem diferenciar maiúsculas e minúsculas. | [HU08](../../historia-de-usuario.md#hu08--cadastro-de-unidades-de-medida), [Penpot T61](../../telas/index.md) |
| Sigla da unidade | Opcional; exemplo: `un.`, `m`, `cm`. | [HU08](../../historia-de-usuario.md#hu08--cadastro-de-unidades-de-medida), [T61](../../telas/index.md) |
| Permite fração | Obrigatório na tela; Sim ou Não; no SQL não aceita nulo. | [Penpot T61](../../telas/index.md), [banco](../../banco/banco-de-dados.sql) |
| Quantidade sem fração | Só números inteiros. | [HU08](../../historia-de-usuario.md#hu08--cadastro-de-unidades-de-medida) |
| Quantidade com fração | Números decimais, como 0,5 ou 1,5. | [HU08](../../historia-de-usuario.md#hu08--cadastro-de-unidades-de-medida) |
| Carga inicial | caixa, pacote, unidade, rolo, pote, kit, lata, bobina, placa e maleta; "cm" depende de confirmação. | [HU08](../../historia-de-usuario.md#hu08--cadastro-de-unidades-de-medida) |
| Nome da categoria de item | Obrigatório e único; sem diferenciar maiúsculas e minúsculas. | [Penpot T61](../../telas/index.md), [banco](../../banco/banco-de-dados.sql) |
| Estoque mínimo da categoria | Não existe na lista de categorias de item (#21). | [#21](https://github.com/SouJavaBrasilia/SesiLab/issues/21) |
| Situação | Ativo ou inativo; inativar some das listas e mantém o uso onde já existe; dá para reativar. | [Penpot T61](../../telas/index.md) |
| Itens e Em uso | Contagens calculadas nas listas, não gravadas. | [campos](../../banco/banco-de-dados-campos.md) |

## Dados

Proposta do SQL de 23/12/2026; sem código de aplicação.

| Tabela | Coluna | Guarda | Aceita vazio |
| --- | --- | --- | --- |
| `unidade` | `id` | Identificador | Não |
| `unidade` | `nome` | Nome único da unidade | Não |
| `unidade` | `sigla` | Sigla opcional | Sim |
| `unidade` | `permite_fracao` | Se aceita quantidade decimal | Não |
| `unidade` | `ativo` | Unidade ativa | Não |
| `categoria_item` | `id` | Identificador | Não |
| `categoria_item` | `nome` | Nome único da categoria | Não |
| `categoria_item` | `ativo` | Categoria ativa | Não |

O item referencia as duas tabelas por `item.unidade_id` e `item.categoria_item_id`; a categoria é opcional no item.

O SQL proposto não impede quantidade decimal em unidade sem fração, nem desligar "permite fração" com saldo decimal; a aplicação precisa validar ([RN-CAD-UNIDADES-03](#rn-cad-unidades-03), [RN-CAD-UNIDADES-08](#rn-cad-unidades-08)).

## Telas

| Tela | O que mostra |
| --- | --- |
| `T61 · Cadastros auxiliares · Categorias de item` | [T61](../../telas/index.md): abas de Cadastros auxiliares, lista com Nome, Itens e Ações, e Nova categoria. Descrição: agrupe os itens por assunto. |
| `T61 · Cadastros auxiliares · Unidades` | [T61](../../telas/index.md): lista com Nome, Sigla, Permite fração, Em uso e Ações; Nova unidade; aviso para desligar fração só sem saldo decimal. |
| `Janela · Categorias de item · Nova categoria` | Nome obrigatório; o nome não pode se repetir; Cancelar e Salvar. |
| `Janela · Categorias de item · Editar` | Edita o Nome; o nome não pode se repetir; Cancelar e Salvar. |
| `Janela · Categorias de item · Inativar` | Confirma a inativação e mostra quantos itens usam a categoria; ela some das listas e continua onde já é usada. |
| `Janela · Categorias de item · Nome repetido` | Bloqueia nome repetido sem diferenciar maiúsculas e minúsculas; botão Corrigir. |
| `Janela · Categorias de item · Salvo` | "Alteração salva" e retorno à lista atualizada. |
| `Janela · Unidades · Nova unidade` | Nome obrigatório e único, Sigla (opcional), Permite fração obrigatório com Sim/Não e ajuda "Aceita quantidades como 1,5."; Cancelar e Salvar. |
| `Janela · Unidades · Editar` | Edita Nome, Sigla (opcional) e Permite fração (obrigatório, Sim/Não); Cancelar e Salvar. |
| `Janela · Unidades · Inativar` | Confirma a inativação e mostra quantos itens usam a unidade; ela some das listas e continua onde já é usada. |
| `Janela · Unidades · Nome repetido` | Bloqueia nome repetido sem diferenciar maiúsculas e minúsculas; botão Corrigir. |
| `Janela · Unidades · Salvo` | "Alteração salva" e retorno à lista atualizada. |
| `Janela · Cadastros auxiliares` | Lista as abas Ambientes, Unidades, Categorias de item, Categorias de local, Tipos de local, Ícones e Campos dos itens. |

## Em aberto

- Onde fica o estoque mínimo, depois da #21? A #21 removeu a coluna de estoque mínimo das categorias de item; a nota em [DECISOES](../../decisoes.md#3-em-aberto-não-inventar) diz "No item, comparado com o saldo total", mas isso é suposição, não decisão ([#21](https://github.com/SouJavaBrasilia/SesiLab/issues/21)). Pergunte ao time na issue.
- A unidade "cm" entra na carga inicial? A HU08 não a inclui na lista e diz que ela depende de confirmação ([HU08](../../historia-de-usuario.md#hu08--cadastro-de-unidades-de-medida)). Pergunte ao time na issue.

## Checklist de mudança

- Confira as telas T61 de Categorias de item e Unidades e as dez janelas de edição, inativação, nome repetido, nova e salvo.
- Confira as tabelas `unidade` e `categoria_item` no SQL e no mapa de campos, incluindo `sigla` opcional e `permite_fracao`.
- Atualize as regras RN-CAD-UNIDADES-01 a 09 e as fontes citadas.
- Revise os hubs [itens](../../estoque/itens/itens.md), [entrada](../../estoque/entrada/entrada.md), [importação](../../estoque/importacao/importacao.md) e [locais](../locais/locais.md).
- Rode `python3 scripts/verificar_decisoes.py`.

## Relacionados

- [Catálogo e cadastro de itens](../../estoque/itens/itens.md) — usa unidade e categoria de item no cadastro.
- [Entrada de material](../../estoque/entrada/entrada.md) — quantidade segue a permissão de fração da unidade.
- [Importação das planilhas](../../estoque/importacao/importacao.md) — carga inicial usa unidades e categorias.
- [Locais, tipos e categorias](../locais/locais.md) — categorias de local ficam em outro cadastro.
- [Telas](../../telas/index.md) e [Índice](../../index.md).
