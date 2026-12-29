---
type: hub
dominio: estoque
funcionalidade: importacao
titulo: "Importação das planilhas"
resumo: "Carga inicial das planilhas pela T62: envio, validação, pendências, confirmação do lote e retomada sem duplicar saldos."
palavras_chave: [importação, planilha, carga inicial, CSV, lote, pendências, conflito de item, ignorar linha, retomada, T62]
---

# Importação das planilhas

[Índice](../../index.md) · domínio [estoque](../estoque.md)

## O que faz

Faz a carga inicial do estoque a partir das planilhas, na tela [T62](../../telas/index.md#t62). O Administrador envia os arquivos e confirma o lote. O Controlador corrige as pendências. As linhas válidas entram antes, e as pendentes só geram saldo depois de corrigidas. O lote pode ser retomado sem duplicar saldos e, depois de confirmado, não entra de novo. O banco também prevê o tipo `CSV`, ligado ao botão "Importar CSV" do catálogo e da transferência.

## Regras

| Id | Regra | Fonte |
|---|---|---|
| <a id="rn-est-importacao-01"></a>RN-EST-IMPORTACAO-01 | O Controlador corrige as pendências. O Administrador envia e confirma o lote. As pendências não ficam só com o Administrador (#1, §8). | [DECISOES §2](../../DECISOES.md#2-decidido-não-desfazer) «O Administrador envia e confirma o lote.» |
| <a id="rn-est-importacao-02"></a>RN-EST-IMPORTACAO-02 | Cadastros auxiliares vêm primeiro: ambientes, tipos de local, categorias, unidades e ícones. Depois vêm locais, itens e saldos. | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «categorias, unidades, ícones), definidos pelo admin» |
| <a id="rn-est-importacao-03"></a>RN-EST-IMPORTACAO-03 | Cada linha de item vira item, se ainda não existir. No consumível, o saldo fica por local e lote e entra como movimentação `ENTRADA` da carga inicial. Exceções: patrimônio (RN-16) e caixa (RN-17). | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «cada linha vira item (se ainda não existir) + saldo naquele local» |
| <a id="rn-est-importacao-16"></a>RN-EST-IMPORTACAO-16 | Patrimônio não tem saldo. Cada peça vira um registro em `bem_patrimonial`, com `ENTRADA` de quantidade 1. | [SQL](../../2026-12-23-review-bruno/banco-de-dados.sql) «Patrimônio é contado em bem_patrimonial, nunca em saldo»; «CHECK (bem_patrimonial_id IS NULL OR abs(quantidade) = 1)» |
| <a id="rn-est-importacao-17"></a>RN-EST-IMPORTACAO-17 | Caixa dos Depósitos é um local do tipo Caixa, não um item. Mudou pela #17. | [#17 em DECISOES](../../DECISOES.md#2-decidido-não-desfazer) «Caixa é um **tipo de local**, em Locais e mapa» |
| <a id="rn-est-importacao-04"></a>RN-EST-IMPORTACAO-04 | Linha com erro (campo obrigatório vazio, unidade fora do cadastro, quantidade não numérica) vai para a fila de pendências. A issue diz que o controlador confirma. Hoje quem confirma o lote é o Administrador (RN-01). | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «ficam numa lista de pendências na T62 para o controlador corrigir» |
| <a id="rn-est-importacao-05"></a>RN-EST-IMPORTACAO-05 | A carga é parcial: as linhas válidas entram antes das correções. | [Penpot T62](../../telas/index.md#t62) «linhas válidas entram antes das correções.» |
| <a id="rn-est-importacao-06"></a>RN-EST-IMPORTACAO-06 | Validar não altera o inventário. | [Penpot T62](../../telas/index.md#t62) «A validação ainda não altera o inventário.» |
| <a id="rn-est-importacao-07"></a>RN-EST-IMPORTACAO-07 | Um arquivo com erro pode ser substituído ou removido, sem perder os válidos. | [Penpot T62](../../telas/index.md#t62) «uma aba inválida não apaga os arquivos válidos.» |
| <a id="rn-est-importacao-08"></a>RN-EST-IMPORTACAO-08 | A correção só entra no lote depois de salva. | [Penpot T62](../../telas/index.md#t62) «cada correção entra no lote somente após Salvar correções.» |
| <a id="rn-est-importacao-09"></a>RN-EST-IMPORTACAO-09 | Item que parece já existir, com categoria ou unidade diferentes, exige escolha: usar o existente e corrigir, criar novo ou mesclar após correção. | [Penpot T62](../../telas/index.md#t62) «Escolha qual item vale antes de importar o saldo.» |
| <a id="rn-est-importacao-10"></a>RN-EST-IMPORTACAO-10 | Ignorar uma linha exige motivo, com pelo menos 10 caracteres, e confirmação. | [Penpot T62](../../telas/index.md#t62) «Ignorar exige motivo e confirmação.» |
| <a id="rn-est-importacao-11"></a>RN-EST-IMPORTACAO-11 | A linha ignorada não gera saldo. Pode ser restaurada até o fechamento do lote. Motivo e responsável vão para o relatório. | [Penpot T62](../../telas/index.md#t62) «A linha ignorada não gera saldo e pode ser restaurada» |
| <a id="rn-est-importacao-12"></a>RN-EST-IMPORTACAO-12 | O lote só é concluído com a fila de pendências zerada. | [Penpot T62](../../telas/index.md#t62) «“Concluir pendências” fica indisponível até a fila chegar a zero.» |
| <a id="rn-est-importacao-13"></a>RN-EST-IMPORTACAO-13 | Lote confirmado não entra de novo. Para mudar o estoque depois, usa-se Entrada, Transferência ou Ajuste e baixa. | [Penpot T62](../../telas/index.md#t62) «Para alterar o estoque, use Entrada, Transferência ou Ajuste e baixa.» |
| <a id="rn-est-importacao-14"></a>RN-EST-IMPORTACAO-14 | A revisão de conflitos e pendências pede tela maior. O lote fica salvo para retomar. | [Penpot T62](../../telas/index.md#t62) «A revisão de conflitos e pendências precisa de uma tela maior.» |
| <a id="rn-est-importacao-15"></a>RN-EST-IMPORTACAO-15 | "Importar CSV" fica no catálogo e na transferência, para cadastrar itens e transferir em massa. O botão não sai de nenhuma das duas telas. | [#20 em DECISOES](../../DECISOES.md#2-decidido-não-desfazer) «Serve para cadastrar itens e transferir em massa.» |

Mudança em relação à issue #1: a P14 e o F5 tratavam caixa de oficina como item, contado em caixas. Pela #17, caixa é um tipo de local. A T62 pede "local do tipo Caixa" para uma caixa sem código de local.

## Valores

| O quê | Valor | Fonte |
|---|---|---|
| Formatos de arquivo | `.xlsx` ou `.csv` | Penpot T62 |
| Tamanho máximo | 10 MB por arquivo | Penpot T62 |
| Planilhas da carga inicial | cinco. A tela mostra `maker.xlsx`, `biomaker.xlsx`, `educativo.xlsx`, `estoque-educativo.xlsx` e `depositos.xlsx` | Penpot T62 |
| Etapas | Enviar planilhas, Validar, Pendências, Concluída | Penpot T62 |
| Motivo de exclusão | obrigatório ao ignorar; mínimo de 10 caracteres | Penpot T62 |
| Problemas mostrados como exemplo | quantidade não numérica, unidade vazia, item duplicado com divergência, categoria divergente, caixa sem código de local | Penpot T62 |
| Tipo do lote | `CARGA_INICIAL`, `CSV` | [SQL](../../2026-12-23-review-bruno/banco-de-dados.sql) |
| Conteúdo do lote | `ITENS`, `TRANSFERENCIAS`, `AMBOS`; opcional | SQL |
| Estado do lote | `EM_VALIDACAO`, `EM_ANDAMENTO`, `CONCLUIDA` | SQL |
| Estado do arquivo | `PRONTO`, `ERRO` ("Aguardando" aparece só na tela) | SQL, Penpot T62 |
| Ação da linha | `ITEM`, `ENTRADA`, `TRANSFERENCIA` | SQL |
| Estado da linha | `PRONTA`, `PENDENTE`, `IGNORADA`, `IMPORTADA` | SQL |

## Dados

Proposta em revisão, em [banco-de-dados.sql](../../2026-12-23-review-bruno/banco-de-dados.sql).

**`importacao`** (o lote)

| Coluna | Guarda | Vazio? |
|---|---|---|
| `id` | chave do lote | não |
| `codigo` | código único do lote | não |
| `tipo` | carga inicial ou CSV | não |
| `conteudo` | itens, transferências ou ambos | sim |
| `status` | estado do lote | não |
| `chave_idempotente` | chave única contra repetição | não |
| `enviado_por_id` | usuário que enviou (`usuario`) | não |
| `criada_em` | quando foi criado | não |
| `fechada_em` | quando foi fechado | sim |

**`importacao_arquivo`** (cada planilha)

| Coluna | Guarda | Vazio? |
|---|---|---|
| `id` | chave do arquivo | não |
| `importacao_id` | lote do arquivo | não |
| `nome` | nome do arquivo | não |
| `tamanho_bytes` | tamanho em bytes | não |
| `status` | pronto ou erro | não |
| `mensagem_erro` | descrição do erro | sim |

**`importacao_linha`** (cada linha lida)

| Coluna | Guarda | Vazio? |
|---|---|---|
| `id` | chave da linha | não |
| `arquivo_id` | arquivo de origem | não |
| `numero` | número da linha | não |
| `dados_originais` | conteúdo recebido (JSON) | não |
| `acao` | item, entrada ou transferência | não |
| `status` | estado da linha | não |
| `problema` | o que impede a importação | sim |
| `correcao` | correção ou decisão (JSON) | sim |
| `motivo_exclusao` | motivo de ignorar | sim |
| `item_id` | item ligado à linha (`item`) | sim |
| `movimentacao_id` | movimentação gerada (`movimentacao`) | sim |
| `tratada_por_id` | usuário que tratou (`usuario`) | sim |
| `tratada_em` | quando foi tratada | sim |

A carga também alcança `bem_patrimonial`, onde fica cada peça de patrimônio (RN-16). O patrimônio não entra em `saldo`.

## Telas

Todas são do fluxo [T62](../../telas/index.md#t62). Nomes, números e pessoas nas telas são exemplos.

| Tela | O que mostra |
|---|---|
| `T62 · Importação` | Aviso de tela pequena: "Continue no computador". Ações: Continuar no computador, Solicitar ajuda ao suporte, Voltar para o início. |
| `T62 · Importação · 0 Início vazio` | Cinco planilhas aguardando; "0 de 5 planilhas prontas". Ações: Selecionar arquivos, Cancelar, Validar planilhas. |
| `T62 · Importação · 1 Enviar planilhas` | Arquivos com tamanho e "arquivo válido". Permite arrastar, substituir ou remover. Ação: Validar planilhas. |
| `T62 · Importação · 1 Erro de arquivo` | Erro: aba “Etiquetas” ilegível. Ações: substituir ou remover o arquivo com erro. |
| `T62 · Importação · 2 Validação` | Totais de linhas, prontas e pendentes, por arquivo. Ações: Revisar pendências, Importar as linhas válidas, Voltar. |
| `T62 · Importação · 3 Pendências` | Administrador: fila com busca, filtros, origem, problema e correção. Ações: Ignorar, Resolver, Salvar correções, Concluir pendências. |
| `T62 · Importação · 3 Pendências · Controlador` | Mesma fila, com Salvar correções e sem Concluir pendências. Avisa que o Administrador confirma o lote. |
| `T62 · Importação · 3 Conflito de item` | Administrador: item escolhido, valores divergentes e opções. Ações: Adicionar decisão às correções, Voltar às pendências. |
| `T62 · Importação · 3 Conflito de item · Controlador` | A mesma decisão, para o Controlador. |
| `T62 · Importação · 3 Ignorar linha` | Administrador: "Motivo da exclusão *". Ações: Confirmar exclusão, Cancelar. |
| `T62 · Importação · 3 Ignorar linha · Controlador` | A mesma confirmação, para o Controlador. |
| `T62 · Importação · 4 Concluída` | Totais de locais, itens, entradas e ignoradas; responsáveis e data. Ações: Baixar relatório, Ver catálogo de itens. |
| `T62 · Importação · Carga já realizada` | Lote fechado, sem novo envio. Ações: Baixar relatório, Ver catálogo de itens. |
| `T62 · Importação · Retomada` | Já importadas, correções salvas, ignoradas e próxima etapa. Ações: Retomar pendências, Baixar relatório parcial, Voltar ao início. |
| `Janela · Continue no computador` | "Esta tarefa precisa de uma tela maior. O que você já fez foi salvo." Ação: Fechar. |
| `Janela · Correções salvas` | As linhas corrigidas já podem entrar no estoque; o Administrador confirma o lote. Ação: Fechar. |

## Em aberto

- **Usuário da movimentação.** A [issue #1](https://github.com/SouJavaBrasilia/SesiLab/issues/1), §8, fala em usuário "importação". A P6 pede um usuário em toda movimentação. Qual usuário fica gravado: esse, quem enviou ou quem corrigiu? Pergunte ao time na issue.
- **Momento do saldo das linhas corrigidas.** A janela "Correções salvas" diz que já podem entrar no estoque e que o Administrador confirma o lote (Penpot). Não está claro se o saldo muda ao salvar ou na confirmação. Pergunte ao time na issue.
- **Linha com várias peças de patrimônio.** Cada peça tem sua entrada (RN-16), mas `importacao_linha` guarda um só `movimentacao_id` ([SQL](../../2026-12-23-review-bruno/banco-de-dados.sql)). Como ligar a linha às demais entradas? Pergunte ao time na issue.
- **Arquivo repetido.** A T62 diz que o mesmo arquivo não entra duas vezes. O SQL tem `chave_idempotente` no lote, mas as fontes lidas não dizem como ela é formada nem como reconhecer o arquivo. Pergunte ao time na issue.

## Checklist de mudança

- Conferir as telas da [T62](../../telas/index.md#t62), incluindo as versões do Controlador e as duas janelas.
- Conferir `importacao`, `importacao_arquivo` e `importacao_linha`, e os vínculos com `usuario`, `item` e `movimentacao`.
- Conferir que patrimônio vai para `bem_patrimonial`, nunca para `saldo`, e que caixa vira local (RN-16 e RN-17).
- Manter a divisão de papéis da RN-01 e o "Importar CSV" da RN-15.
- Conferir os hubs de catálogo, locais, movimentações e cadastros auxiliares.
- Conferir [DECISOES.md](../../DECISOES.md) e rodar `python3 scripts/verificar_decisoes.py`.

## Relacionados

- [Domínio estoque](../estoque.md): itens, saldos e movimentações que a carga gera.
- [Índice da wiki](../../index.md): hubs de catálogo, locais e cadastros auxiliares.
- [Telas](../../telas/index.md#t62): protótipo da T62.
- [Reunião de 10/12, importação em massa](../../Resumo%20da%20reuni%C3%A3o%20%E2%80%93%20Projeto%20SESILAB.md#7-importação-exportação-e-movimentação-em-massa): pedido de importar e transferir por CSV.
