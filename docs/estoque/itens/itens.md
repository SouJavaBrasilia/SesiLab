---
type: hub
dominio: estoque
funcionalidade: itens
titulo: "Catálogo e cadastro de itens"
resumo: "Catálogo único e cadastro de itens consumíveis e patrimônio, com saldo por local."
palavras_chave: [itens, catálogo, patrimônio, etiqueta, inventário]
---

# Catálogo e cadastro de itens

[Índice](../../index.md) · domínio [estoque](../estoque.md)

## O que faz

Controlador de estoque e Administrador cadastram materiais e patrimônio em um catálogo único. Cada item existe uma vez e tem saldo por local. O tipo (Consumível ou Patrimônio) decide se aparece no totem e quais movimentações aceita. O catálogo permite buscar, filtrar, ver saldos e importar ou exportar CSV.

## Regras

| Id | Regra | Fonte |
|---|---|---|
| <a id="rn-est-itens-01"></a>RN-EST-ITENS-01 | Patrimônio é um tipo de item (#18). Há um só cadastro, Novo item (#22). | [HU12](../../historia-de-usuario.md#hu12--cadastro-de-patrimônio) «patrimônio é um tipo de item no Catálogo de itens» |
| <a id="rn-est-itens-02"></a>RN-EST-ITENS-02 | Novo item tem Nome, Tipo, Validade ("Indefinida" se não perecível), Unidade, Descrição, Foto, Local, Etiqueta, Último inventário e Cód. Protheus. | [DECISOES §2](../../decisoes.md#2-decidido-não-desfazer) «Novo item tem Nome, Tipo, Validade» |
| <a id="rn-est-itens-03"></a>RN-EST-ITENS-03 | O cadastro não cria saldo. Quantidade e local nascem pela entrada de material (HU17). | [HU11](../../historia-de-usuario.md#hu11--cadastro-de-item-consumível) «O item não tem saldo próprio no cadastro» |
| <a id="rn-est-itens-04"></a>RN-EST-ITENS-04 | Item inativo não aceita novas entradas, mas continua no histórico. | [HU11](../../historia-de-usuario.md#hu11--cadastro-de-item-consumível) «Item inativo não aceita novas entradas, mas continua no histórico» |
| <a id="rn-est-itens-05"></a>RN-EST-ITENS-05 | O catálogo busca e mostra saldo total e por local. A situação compara o total com o mínimo do item. | [Penpot T20](../../telas/index.md#t20) «A situação compara o saldo total com o mínimo do item.» |
| <a id="rn-est-itens-06"></a>RN-EST-ITENS-06 | Patrimônio não aparece no totem de retirada (P11). | [HU12](../../historia-de-usuario.md#hu12--cadastro-de-patrimônio) «Patrimônio não aparece no totem de retirada (P11)» |
| <a id="rn-est-itens-07"></a>RN-EST-ITENS-07 | As peças nascem pela entrada de material. Depois, patrimônio muda de local por transferência e sai por baixa patrimonial com motivo. Não aceita retirada por consumo. | [HU12](../../historia-de-usuario.md#hu12--cadastro-de-patrimônio) «Patrimônio aceita só transferência e baixa patrimonial com motivo» |
| <a id="rn-est-itens-08"></a>RN-EST-ITENS-08 | Obrigatórios: Tipo do item, Nome, Unidade (lista da HU08), Situação e, no consumível, Validade. No patrimônio a tela não mostra Validade. Os demais são opcionais. | [Penpot T21](../../telas/index.md#t21) «Local sugerido (opcional)» |
| <a id="rn-est-itens-09"></a>RN-EST-ITENS-09 | Consumível não perecível fica com Validade Indefinida. Se for perecível, a data é pedida em cada entrada. Na T30 o campo aparece como opcional; se é obrigatório no perecível está [em aberto](#em-aberto). | [Penpot T21](../../telas/index.md#t21) «Se for perecível, a data é pedida em cada entrada» |
| <a id="rn-est-itens-10"></a>RN-EST-ITENS-10 | O nº de patrimônio é opcional e informado na entrada de cada peça. | [DECISOES §2](../../decisoes.md#2-decidido-não-desfazer) «O nº de patrimônio é opcional» |
| <a id="rn-est-itens-11"></a>RN-EST-ITENS-11 | Importar CSV fica no catálogo e na transferência, para cadastrar itens e transferir em massa (#20). | [DECISOES §2](../../decisoes.md#2-decidido-não-desfazer) «fica no catálogo e na transferência» |
| <a id="rn-est-itens-12"></a>RN-EST-ITENS-12 | A Etiqueta é um texto opcional do item (#22). O que ela representa está em aberto. | [DECISOES §3](../../decisoes.md#3-em-aberto-não-inventar) «Campo de texto opcional» |
| <a id="rn-est-itens-13"></a>RN-EST-ITENS-13 | No CSV, o código identifica itens existentes. Linhas com erro ficam de fora e nada muda antes da confirmação. | [Penpot T20](../../telas/index.md#t20) «Nada muda antes de você confirmar.» |
| <a id="rn-est-itens-14"></a>RN-EST-ITENS-14 | O banco não impede trocar `item.tipo` para PATRIMONIO em item que já tem linhas em `saldo`: o gatilho `saldo_sem_patrimonio` só dispara ao inserir em `saldo` ou ao mudar `saldo.item_id`. A aplicação precisa barrar essa troca. | [SQL](../../banco/banco-de-dados.sql) «CREATE TRIGGER saldo_sem_patrimonio BEFORE INSERT OR UPDATE OF item_id ON saldo» |
| <a id="rn-est-itens-15"></a>RN-EST-ITENS-15 | `importacao.conteudo` aceita ITENS, TRANSFERENCIAS ou AMBOS. O banco não obriga o preenchimento, nem no tipo CSV: a coluna aceita vazio e nada a liga a `importacao.tipo`. A T20 marca "O que importar" com `*`, então a aplicação precisa validar. | [SQL](../../banco/banco-de-dados.sql) «conteudo text CHECK (conteudo IN ('ITENS', 'TRANSFERENCIAS', 'AMBOS'))» |

## Valores

| Item | Valores ou padrão | Fonte |
|---|---|---|
| Tipo do item | Consumível ou Patrimônio | [Penpot T21](../../telas/index.md#t21) |
| Unidade | Lista da HU08; define se permite fração | [Penpot T61](../../telas/index.md#t61) |
| Situação do item (os dois tipos) | Ativo ou Inativo | [Penpot T21](../../telas/index.md#t21) |
| Situação da peça de patrimônio | ATIVO ou BAIXADO | [SQL](../../banco/banco-de-dados.sql) |
| Situação de estoque no catálogo | OK, Abaixo do mínimo ou Zerado | [Penpot T20](../../telas/index.md#t20) |
| Foto | Opcional; JPG ou PNG | [Penpot T21](../../telas/index.md#t21) |
| Local sugerido | Opcional; já vem escolhido na primeira entrada | [Penpot T21](../../telas/index.md#t21) |
| Estoque mínimo | Opcional; no item, comparado com o saldo total (suposição) | [DECISOES §3](../../decisoes.md#3-em-aberto-não-inventar) |
| Último inventário | Só leitura; vem da conferência; calculado, não gravado | [Campos](../../banco/banco-de-dados-campos.md) |
| Cód. Protheus, Referência | Opcionais, para uso futuro (P5) | [HU11](../../historia-de-usuario.md#hu11--cadastro-de-item-consumível) |
| Arquivo CSV | Ponto e vírgula; até 10 MB; itens e/ou transferências | [Penpot T20](../../telas/index.md#t20) |

## Dados

Proposta em revisão de 23/12/2026 ([SQL](../../banco/banco-de-dados.sql)).

Tabela `item`:

| Coluna | Guarda | Aceita vazio? |
|---|---|---|
| `item.id` | Identificador interno | não |
| `item.codigo` | Código único, como IT-0042 | não |
| `item.nome` | Nome | não |
| `item.tipo` | CONSUMIVEL ou PATRIMONIO | não |
| `item.unidade_id` | Unidade de medida | não |
| `item.categoria_item_id` | Categoria | sim |
| `item.local_sugerido_id` | Local da primeira entrada | sim |
| `item.descricao` | Especificação do material | sim |
| `item.perecivel` | Se tem validade; o banco não exige `lote.validade` por causa dele ([RN-EST-ENTRADA-19](../entrada/entrada.md#rn-est-entrada-19)) | não |
| `item.estoque_minimo` | Mínimo do item (suposição) | sim |
| `item.foto` | Imagem | sim |
| `item.etiqueta` | Etiqueta | sim |
| `item.cod_protheus` | Código Protheus | sim |
| `item.referencia` | Referência | sim |
| `item.ativo` | Ativo ou inativo | não |

Tabela `bem_patrimonial` (uma linha por peça):

| Coluna | Guarda | Aceita vazio? |
|---|---|---|
| `bem_patrimonial.id` | Identificador da peça | não |
| `bem_patrimonial.item_id` | Item da peça | não |
| `bem_patrimonial.numero_patrimonio` | Nº de patrimônio; preenchido, não se repete; várias peças podem ficar vazias ([RN-EST-ENTRADA-13](../entrada/entrada.md#rn-est-entrada-13)) | sim |
| `bem_patrimonial.local_id` | Local atual | não |
| `bem_patrimonial.situacao` | ATIVO ou BAIXADO | não |

## Telas

| Tela | O que mostra |
|---|---|
| `T20 · Catálogo de itens` ([T20](../../telas/index.md#t20)) | Busca por nome, categoria ou código; filtros; saldo total, locais, situação e cadastro; Importar CSV, Exportar CSV, Novo item, Ver, Editar. |
| `T20 · Catálogo · Busca sem resultado` ([T20](../../telas/index.md#t20)) | "Nenhum item encontrado"; Cadastrar novo item. |
| `T20 · Catálogo · Falha de carga` ([T20](../../telas/index.md#t20)) | "Não foi possível carregar o catálogo"; filtros mantidos; Tentar novamente. |
| `T20 · Catálogo · Vazio inicial` ([T20](../../telas/index.md#t20)) | Cadastrar primeiro item ou importar CSV; carga inicial pelo Administrador. |
| `T20 · Detalhe do item` ([T20](../../telas/index.md#t20)) | Saldo total, mínimo, saldo por local, lotes e movimentações; Editar item, Transferir, Registrar entrada, Ver histórico. |
| `T20 · Detalhe do patrimônio` ([T20](../../telas/index.md#t20)) | Peças com Nº, Local, Situação e Última movimentação; Editar patrimônio, Registrar entrada, Transferir, Dar baixa. |
| `T20 · Exportação · Sucesso` ([T20](../../telas/index.md#t20)) | Arquivo catalogo-filtrado.csv; Voltar ao catálogo, Baixar novamente. |
| `T20 · Exportação · Falha` ([T20](../../telas/index.md#t20)) | Nenhum arquivo gerado; filtros preservados; Tentar novamente. |
| `T20 · Importar CSV · Arquivo` ([T20](../../telas/index.md#t20)) | O que importar e Arquivo CSV; Baixar modelo, Conferir arquivo. |
| `T20 · Importar CSV · Conferência` ([T20](../../telas/index.md#t20)) | Linhas prontas e com erro ou revisão (saldo, nome parecido); nada alterado ainda. |
| `T20 · Importar CSV · Concluída` ([T20](../../telas/index.md#t20)) | Itens criados, transferências e linhas de fora; Baixar relatório, Ver catálogo. |
| `Janela · Arquivo gerado` | "Arquivo pronto", com os filtros da tela; Fechar. |
| `HU11 · T21 · Novo item · Consumível` ([T21](../../telas/index.md#t21)) | Formulário com Validade; aviso de que é gasto nas oficinas; Cancelar, Salvar item. |
| `HU11 · T21 · Novo item · Campos obrigatórios` ([T21](../../telas/index.md#t21)) | "Não foi possível salvar. Corrija os campos destacados."; erros em Nome e Unidade. |
| `HU12 · T21 · Novo item · Patrimônio` ([T21](../../telas/index.md#t21)) | Sem Validade; Nº de patrimônio (opcional) com o aviso «Informado na entrada de cada peça» (não é gravado neste formulário; a coluna é `bem_patrimonial.numero_patrimonio`); muda por transferência e sai por baixa. |
| `HU11 · Item consumível · Possível duplicidade` | Item parecido; Revisar os dados informados, Abrir item existente. |
| `HU11 · Item consumível · Salvo` | Item criado, sem saldo; Registrar entrada, Voltar ao catálogo. |
| `HU12 · T21 · Item patrimonial · Salvo` ([T21](../../telas/index.md#t21)) | Item criado, nenhuma peça; Registrar entrada, Voltar ao catálogo. |
| `T61 · Configuração de campos do item` ([T61](../../telas/index.md#t61)) | Administrador: campos fixos por tipo, prévia, Salvar alterações. |

## Em aberto

Para cada questão, pergunte ao time na issue.

- Onde fica o estoque mínimo, depois da #21? Hoje fica no item, mas é suposição (#1 P13, #21).
- O que é a Etiqueta: código, imagem ou QR Code? (#22)
- A T61 trata Local e Validade como fora do cadastro e não lista Último inventário. A #22 ([DECISOES §2](../../decisoes.md#2-decidido-não-desfazer)) e a T21 os têm em Novo item; manter em Novo item e confirmar a T61.
- Empréstimo e devolução de patrimônio: citados na reunião de 10/12, sem tela.
- Campos criados pelo Administrador: a reunião pede, mas a T61 só mostra campos fixos.
- Último inventário no detalhe do item e alerta de item sem conferência: a reunião pede; hoje só aparece em Novo item.
- Item restrito ou livre: a reunião pede; hoje só o local tem "Acesso".
- Exportar os itens de um local: a reunião pede, e [DECISOES §3](../../decisoes.md#3-em-aberto-não-inventar) registra "Sem botão". Mas a T20 tem o filtro «Todos os locais» e exporta o catálogo filtrado: «O arquivo tem os mesmos filtros da tela.» Isso atende ao pedido? Confirme antes de criar botão novo.
- No item perecível, a data de validade é obrigatória na entrada ou só solicitada? A T21 diz «a data é pedida em cada entrada», a T30 mostra «Mês/ano de validade (opcional)» e a #1 (P15) diz «sem ser obrigatória». Até a resposta, não crie a obrigação.

## Checklist de mudança

- Telas: conferir T20, T21 e T61, incluindo estados de erro e vazios.
- Tabelas: conferir `item`, `bem_patrimonial` e o mapa de campos.
- Regras: conferir [#13](https://github.com/SouJavaBrasilia/SesiLab/issues/13), [#18](https://github.com/SouJavaBrasilia/SesiLab/issues/18), [#20](https://github.com/SouJavaBrasilia/SesiLab/issues/20), [#22](https://github.com/SouJavaBrasilia/SesiLab/issues/22), HU11, HU12 e [DECISOES](../../decisoes.md).
- Hubs: conferir os de Relacionados.
- Rodar `python3 scripts/verificar_decisoes.py`.

## Relacionados

- [Entrada de material](../entrada/entrada.md): cria saldo, lotes e peças.
- [Transferência](../transferencia/transferencia.md): move saldo e peça.
- [Ajuste e baixa](../ajuste-baixa/ajuste-baixa.md): baixa patrimonial.
- [Histórico](../historico/historico.md): movimentações do item.
- [Importação](../importacao/importacao.md): carga inicial.
- [Unidades e categorias](../../cadastros/unidades-categorias/unidades-categorias.md): unidade e categoria.
- [Locais e mapa](../../cadastros/locais/locais.md): local sugerido; caixa é tipo de local (#17).
- [Retirada no totem](../../oficinas/retirada/retirada.md): só consumíveis.
- Fluxos: [entrada](../../fluxos/entrada-reposicao.md), [transferência](../../fluxos/transferencia.md), [importação](../../fluxos/importacao-planilhas.md), [inventário](../../fluxos/inventario.md).
