---
type: hub
dominio: cadastros
funcionalidade: locais
titulo: "Locais, tipos, categorias e mapa"
resumo: "Cadastro de locais, tipos, categorias e ícones, com lista filtrável e mapa de ambientes."
palavras_chave: [locais, mapa, tipos de local, categorias de local, ícones, caixas, etiqueta, QR Code]
---

# Locais, tipos, categorias e mapa

[Índice](../../index.md) · domínio [cadastros](../cadastros.md)

## O que faz

Controlador de estoque e Administrador cadastram os locais físicos de armazenamento em um cadastro único. O local é o último nível da hierarquia Ambiente → Tipo de local → Local. O Administrador mantém tipos de local, categorias de local e ícones usados nas etiquetas. O mapa permite navegar pelos ambientes, achar um local e ver os itens guardados nele. A tela de locais gera a etiqueta com QR Code e filtra por ambiente, tipo e categoria. Caixas de oficina são locais do tipo Caixa, sem tela própria.

## Regras

| Id | Regra | Fonte |
| --- | --- | --- |
| <a id="rn-cad-locais-01"></a>RN-CAD-LOCAIS-01 | O local é o último nível da hierarquia e substitui o nome das abas e a aba Etiquetas. | [HU09](../../historia-de-usuario.md#hu09--cadastro-de-locais) «O local é o último nível da hierarquia Ambiente → Tipo de local → Local.» |
| <a id="rn-cad-locais-02"></a>RN-CAD-LOCAIS-02 | O código é obrigatório, único e em maiúsculas. Mudou: a tela pede maiúsculas, mas a HU09 dá como exemplos `Experimento 33` e `Guará` (ver Em aberto). O banco não garante as maiúsculas: o `UNIQUE` de `local.codigo` diferencia maiúsculas de minúsculas, sem índice em `lower()` nem `CHECK`. Assim, aceita `m01` mesmo com `M01` cadastrado. A aplicação precisa garantir isso. | [HU09](../../historia-de-usuario.md#hu09--cadastro-de-locais) «Não é permitido dois locais com o mesmo código.»; «código (obrigatório e único — ex.: M01, BG05, E12, Experimento 33, Guará);»; [Penpot T23](../../telas/index.md#t23) «Único, em maiúsculas.»; [SQL](../../banco/banco-de-dados.sql) «codigo text NOT NULL UNIQUE,» |
| <a id="rn-cad-locais-03"></a>RN-CAD-LOCAIS-03 | Ambiente e tipo de local são obrigatórios, escolhidos em lista. | [HU09](../../historia-de-usuario.md#hu09--cadastro-de-locais) «ambiente (obrigatório, lista da HU04);» |
| <a id="rn-cad-locais-04"></a>RN-CAD-LOCAIS-04 | Categoria e ícone são listas; a obrigatoriedade está em aberto. | [HU09](../../historia-de-usuario.md#hu09--cadastro-de-locais) «categoria (lista da HU06; obrigatoriedade a confirmar);» |
| <a id="rn-cad-locais-05"></a>RN-CAD-LOCAIS-05 | Resumo do conteúdo, observação e link de conteúdo são opcionais; o link é para uso futuro (P5). | [HU09](../../historia-de-usuario.md#hu09--cadastro-de-locais) «link de conteúdo (opcional, reservado para uso futuro — P5).» |
| <a id="rn-cad-locais-06"></a>RN-CAD-LOCAIS-06 | A lista de locais filtra por ambiente, tipo e categoria. | [HU09](../../historia-de-usuario.md#hu09--cadastro-de-locais) «A lista de locais permite filtrar por ambiente, tipo e categoria.» |
| <a id="rn-cad-locais-07"></a>RN-CAD-LOCAIS-07 | Tipo de local: nome obrigatório e único, sem diferenciar maiúsculas. Carga inicial: Armário, Gaveta, Armário Suspenso, Carrinho, Prateleira, Posição, Depósito e Caixa. | [HU05](../../historia-de-usuario.md#hu05--cadastro-de-tipos-de-local) «Campo: nome (obrigatório e único).»; [Penpot T61](../../telas/index.md#t61) «Maiúsculas e minúsculas não diferenciam o nome.» |
| <a id="rn-cad-locais-08"></a>RN-CAD-LOCAIS-08 | Categoria de local: nome obrigatório e único, sem diferenciar maiúsculas. Só o Administrador cria, edita e inativa. | [HU06](../../historia-de-usuario.md#hu06--cadastro-de-categorias-de-local) «Só o Administrador cria, edita e inativa categorias.» |
| <a id="rn-cad-locais-09"></a>RN-CAD-LOCAIS-09 | Categoria inativa não aparece para novos locais, mas continua nos que já a usam. | [HU06](../../historia-de-usuario.md#hu06--cadastro-de-categorias-de-local) «Categoria inativa não aparece para novos locais, mas continua nos locais que já a usam.» |
| <a id="rn-cad-locais-10"></a>RN-CAD-LOCAIS-10 | Ícone: nome obrigatório e único, sem diferenciar maiúsculas, e arquivo SVG obrigatório, de uma cor, que sai em preto na etiqueta. Novos ícones vêm da biblioteca aprovada. Só o Administrador cria, edita e inativa. Mudou: a HU07 deixava a imagem a confirmar. | [Penpot T61](../../telas/index.md#t61) «Novos ícones vêm da biblioteca aprovada (SVG monocromático)»; [HU07](../../historia-de-usuario.md) «Só o Administrador cria, edita e inativa ícones.» |
| <a id="rn-cad-locais-11"></a>RN-CAD-LOCAIS-11 | Caixa é um tipo de local, em Locais e mapa, e guarda itens como qualquer local (#17). | [DECISOES](../../decisoes.md#2-decidido-não-desfazer) «Ela guarda itens como qualquer local.» |
| <a id="rn-cad-locais-12"></a>RN-CAD-LOCAIS-12 | O mapa mostra os ambientes e, em cada um, os locais agrupados por tipo. | [HU10](../../historia-de-usuario.md#hu10--mapa-de-ambientes-e-locais) «A árvore mostra os ambientes e, dentro de cada um, os seus locais» |
| <a id="rn-cad-locais-13"></a>RN-CAD-LOCAIS-13 | Ao abrir um local, aparecem seus dados (tipo, categoria, ícone, observação) e os itens guardados, com quantidade e unidade. Dá para buscar um local pelo código. | [HU10](../../historia-de-usuario.md#hu10--mapa-de-ambientes-e-locais) «os itens guardados nele, com quantidade e unidade.» |
| <a id="rn-cad-locais-14"></a>RN-CAD-LOCAIS-14 | O mapa busca o local pelo código (a tela busca também pelo resumo) e é só consulta. | [HU10](../../historia-de-usuario.md#hu10--mapa-de-ambientes-e-locais) «É só consulta: alterações são feitas nas telas de cadastro e de movimentação.» |
| <a id="rn-cad-locais-15"></a>RN-CAD-LOCAIS-15 | Local com itens não pode ser desativado; é preciso transferir os itens antes. O SQL proposto não impede desativar um local com itens; a aplicação precisa validar. | [Penpot T23](../../telas/index.md#t23) «Um local com itens não pode ser desativado.»; [SQL](../../banco/banco-de-dados.sql) «Conferir: local só é desativado sem itens» |
| <a id="rn-cad-locais-16"></a>RN-CAD-LOCAIS-16 | Local desativado some das listas, mas continua no histórico. O acesso é Livre ou Restrito; restrito sai em vermelho na etiqueta. | [Penpot T23](../../telas/index.md#t23) «Um local desativado some das listas, mas continua no histórico.»; «Restrito sai em vermelho na etiqueta.» |
| <a id="rn-cad-locais-17"></a>RN-CAD-LOCAIS-17 | Cada local tem exatamente um tipo. | [Penpot T61](../../telas/index.md#t61) «Cada local tem exatamente um tipo.» |
| <a id="rn-cad-locais-18"></a>RN-CAD-LOCAIS-18 | Inativar tipo de local, categoria de local ou ícone tira o item das listas de escolha, mas ele continua nos locais que já o usam. A ação é reversível: dá para reativar depois. | [Penpot T61](../../telas/index.md#t61) «Ele some das listas de escolha e continua onde já é usado.»; «Ela some das listas de escolha e continua onde já é usada.»; «Você pode reativar depois.» |

## Valores

| Item | Valor | Fonte |
| --- | --- | --- |
| Código | Obrigatório, único, em maiúsculas (ex.: M01, BG05). Conflito com a HU09: ver Em aberto. O banco só tem `UNIQUE`, que diferencia `m01` de `M01` (RN-CAD-LOCAIS-02). | [T23](../../telas/index.md#t23), [SQL](../../banco/banco-de-dados.sql) |
| Ambiente e tipo | Obrigatórios; um de cada por local. | [T23](../../telas/index.md#t23) |
| Categoria e ícone | Sem `*` na tela; aceitam vazio no banco. Em aberto. | [DECISOES](../../decisoes.md#3-em-aberto-não-inventar) |
| Arquivo do ícone | Obrigatório; SVG de uma cor. | [T61](../../telas/index.md#t61) |
| Resumo, observação, link | Opcionais. | [HU09](../../historia-de-usuario.md#hu09--cadastro-de-locais) |
| Acesso | Obrigatório: Livre ou Restrito. | [T23](../../telas/index.md#t23) |
| Situação | Ativo ou desativado. | [T23](../../telas/index.md#t23) |
| Etiqueta | 100 × 70 mm. | [T22](../../telas/index.md#t22) |

## Dados

Proposta do SQL de 23/12/2026, ainda em revisão.

| Coluna de `local` | Guarda | Vazio |
| --- | --- | --- |
| `id` | Identificador | Não |
| `codigo` | Código único (`UNIQUE` diferencia maiúsculas; o banco não força maiúsculas) | Não |
| `ambiente_id` | Ambiente | Não |
| `tipo_local_id` | Tipo | Não |
| `categoria_local_id` | Categoria | Sim |
| `icone_id` | Ícone | Sim |
| `acesso` | LIVRE ou RESTRITO | Não |
| `resumo_conteudo` | Resumo do conteúdo | Sim |
| `observacoes` | Observações | Sim |
| `link_conteudo` | Link de conteúdo | Sim |
| `ativo` | Se o local está ativo | Não |

As três tabelas abaixo não aceitam vazio em nenhuma coluna.

| Tabela | Colunas |
| --- | --- |
| `tipo_local` | `id` (identificador), `nome` (único), `ativo` (se está ativo) |
| `categoria_local` | `id` (identificador), `nome` (único), `ativo` (se está ativa) |
| `icone` | `id` (identificador), `nome` (único), `arquivo_svg` (arquivo SVG), `ativo` (se está ativo) |

## Telas

| Tela | O que mostra |
| --- | --- |
| `HU09 · T23 · Cadastro de locais` | [T23](../../telas/index.md#t23): lista, busca, filtros e ações. |
| `HU09 · T23 · Cadastro de locais · Caixas` | [T23](../../telas/index.md#t23): filtro Depósito externo e Caixa. |
| `HU09 · T23 · Editar local` | [T23](../../telas/index.md#t23): formulário, itens guardados e Desativar local. |
| `HU09 · T23 · Local salvo` | [T23](../../telas/index.md#t23): confirmação na lista. |
| `HU09 · T23 · Novo local` | [T23](../../telas/index.md#t23): dados do local e etiqueta. |
| `HU09 · T23 · Novo local · Campos obrigatórios` | [T23](../../telas/index.md#t23): "Informe o código do local." e "Selecione o ambiente." |
| `HU09 · T23 · Novo local · Código duplicado` | [T23](../../telas/index.md#t23): "Este código já está em uso. Use outro código." |
| `T22 · Conteúdo do local` | [T22](../../telas/index.md#t22): dados, itens, validade, filtros e atalhos. |
| `T22 · Conteúdo do local · Caixa` | [T22](../../telas/index.md#t22): itens da caixa e Transferir. |
| `T22 · Conteúdo do local · Vazio` | [T22](../../telas/index.md#t22): "Nenhum item neste local" e registrar entrada. |
| `T22 · Etiqueta do local` | [T22](../../telas/index.md#t22): prévia com QR Code, que abre o local para quem tem login; opções de resumo e ícone; imprimir e PDF. |
| `T61 · Cadastros auxiliares · Categorias de local` | [T61](../../telas/index.md#t61): lista, locais em uso e ações. |
| `T61 · Cadastros auxiliares · Tipos de local` | [T61](../../telas/index.md#t61): lista, locais em uso e ações. |
| `T61 · Cadastros auxiliares · Ícones` | [T61](../../telas/index.md#t61): busca, uso em locais e ações. |
| `Janela · Categorias de local · Nova categoria` | Nome obrigatório. |
| `Janela · Categorias de local · Editar` | Altera o nome. |
| `Janela · Categorias de local · Inativar` | Confirma e mostra locais em uso. |
| `Janela · Categorias de local · Nome repetido` | Bloqueia nome repetido. |
| `Janela · Categorias de local · Salvo` | "Alteração salva". |
| `Janela · Tipos de local · Novo tipo` | Nome obrigatório. |
| `Janela · Tipos de local · Editar` | Altera o nome. |
| `Janela · Tipos de local · Inativar` | Confirma e mostra locais em uso. |
| `Janela · Tipos de local · Nome repetido` | Bloqueia nome repetido. |
| `Janela · Tipos de local · Salvo` | "Alteração salva". |
| `Janela · Ícones · Novo ícone` | Nome e arquivo SVG obrigatórios. |
| `Janela · Ícones · Editar` | Nome e arquivo SVG. |
| `Janela · Ícones · Inativar` | Confirma e mostra locais em uso. |
| `Janela · Ícones · Nome repetido` | Bloqueia nome repetido. |
| `Janela · Ícones · Salvo` | "Alteração salva". |
| `Janela · Desativar local` | Bloqueia: o local ainda tem itens. |
| `Janela · Impressão enviada` | "Etiqueta pronta"; conferir o tamanho. |

## Em aberto

- Como entram códigos com minúsculas, como `Experimento 33` e `Guará`: convertidos para maiúsculas ou aceitos como exceção? A [tela T23](../../telas/index.md#t23) pede maiúsculas; a [HU09](../../historia-de-usuario.md#hu09--cadastro-de-locais) os dá como exemplos. Vale para a validação e para a carga inicial. Pergunte ao time na issue.
- Categoria e ícone do local são obrigatórios? ([#15](https://github.com/SouJavaBrasilia/SesiLab/issues/15), [DECISOES](../../decisoes.md#3-em-aberto-não-inventar)). Pergunte ao time na issue.
- Biblioteca de ícones: na [reunião de 10/12](../../resumo-da-reuniao-projeto-sesilab.md#etiquetas-e-qr-code), o SESILAB ficou de fornecê-la. As fontes não dizem como o sistema confere que o arquivo enviado pertence a ela. Pergunte ao time na issue.
- O que acontece ao mudar uma caixa de ambiente? Sem tela ([#17](https://github.com/SouJavaBrasilia/SesiLab/issues/17), [DECISOES](../../decisoes.md#3-em-aberto-não-inventar)). Pergunte ao time na issue.
- Local de estoque ou de uso contínuo; item restrito ou livre: hoje só o local tem acesso ([DECISOES](../../decisoes.md#3-em-aberto-não-inventar)). Pergunte ao time na issue.
- Exportar os itens de um local: sem botão ([DECISOES](../../decisoes.md#3-em-aberto-não-inventar)). Pergunte ao time na issue.

- Reativação de tipo de local, categoria de local e ícone: a janela diz que dá para reativar, mas os textos das telas não mostram a ação. Fonte: Penpot T61. Pergunte ao time na issue.

## Checklist de mudança

- Confira as telas T22, T23 e T61 e as janelas.
- Confira `local`, `tipo_local`, `categoria_local` e `icone` no SQL e no mapa de campos.
- Atualize as regras RN-CAD-LOCAIS e as fontes citadas.
- Revise os hubs [ambientes](../ambientes/ambientes.md), [itens](../../estoque/itens/itens.md) e [transferência](../../estoque/transferencia/transferencia.md).
- Rode `python3 scripts/verificar_decisoes.py`.

## Relacionados

- [Ambientes](../ambientes/ambientes.md): primeiro nível da hierarquia.
- [Unidades e categorias](../unidades-categorias/unidades-categorias.md): categorias de item e unidades.
- [Itens](../../estoque/itens/itens.md): o que fica em cada local.
- [Entrada](../../estoque/entrada/entrada.md): registra saldo em um local.
- [Transferência](../../estoque/transferencia/transferencia.md): move saldo entre locais e caixas.
- [Inventário](../../estoque/inventario/inventario.md): conferência dos itens de um local.
- [Telas](../../telas/index.md) e [Fluxos](../../fluxos/index.md): visão geral.
