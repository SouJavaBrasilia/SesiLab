---
type: dominio
dominio: estoque
---

# Estoque

[Índice](../index.md)

## Comece aqui

| Tipo de tarefa | Hub |
|---|---|
| Cadastrar ou buscar consumível ou patrimônio, ver saldo por local, importar ou exportar CSV do catálogo | [Itens](itens/itens.md) |
| Registrar material que chegou, com validade e lote | [Entrada](entrada/entrada.md) |
| Mover saldo ou peça de patrimônio entre locais | [Transferência](transferencia/transferencia.md) |
| Corrigir saldo ou registrar perda, avaria, vencimento, uso interno ou baixa patrimonial | [Ajuste e baixa](ajuste-baixa/ajuste-baixa.md) |
| Saber o que mudou, quando e quem registrou, ou fazer um estorno | [Histórico](historico/historico.md) |
| Contar o estoque de um local e tratar as diferenças | [Inventário](inventario/inventario.md) |
| Fazer a carga inicial pelas planilhas e resolver pendências | [Importação](importacao/importacao.md) |

## Funcionalidades

| Funcionalidade | Em uma frase |
|---|---|
| [Itens](itens/itens.md) | Catálogo único de consumíveis e patrimônio, em que cada item existe uma vez: o consumível tem saldo por local e o patrimônio é controlado peça a peça. |
| [Entrada](entrada/entrada.md) | Registra a chegada de material em um local (T30): quantidade e validade (campo opcional na tela) para consumível, quantidade de peças para patrimônio. |
| [Transferência](transferencia/transferencia.md) | Tira o material da origem e põe no destino na mesma operação (T31). |
| [Ajuste e baixa](ajuste-baixa/ajuste-baixa.md) | Corrige o saldo pela contagem ou tira material do estoque, sempre com motivo e autor (T32). |
| [Histórico](historico/historico.md) | Consulta as movimentações com filtros e detalhe; nada é editado nem apagado (T34). |
| [Inventário](inventario/inventario.md) | Compara a contagem de um local com o saldo do sistema e transforma cada diferença em ajuste. |
| [Importação](importacao/importacao.md) | Carga inicial das planilhas (T62), com validação, pendências e retomada sem duplicar saldos. |

## Como funciona

O [catálogo](itens/itens.md) é a base. O item não tem saldo próprio no cadastro. O saldo de consumível fica por item, local e lote. O patrimônio não usa saldo: cada peça é registrada em `bem_patrimonial`, com seu local (o banco é uma proposta em revisão). O tipo do item (Consumível ou Patrimônio) decide quais movimentações ele aceita e se aparece no [totem](../oficinas/retirada/retirada.md): consumível aparece, patrimônio não. [Unidades e categorias](../cadastros/unidades-categorias/unidades-categorias.md) e [locais](../cadastros/locais/locais.md) vêm dos cadastros.

A [entrada](entrada/entrada.md) cria saldo e lotes de consumível ou registra peças de patrimônio, e a [importação](importacao/importacao.md) faz a carga inicial. A [transferência](transferencia/transferencia.md) muda o material de lugar. O [ajuste](ajuste-baixa/ajuste-baixa.md) aumenta ou diminui o saldo, e a baixa só diminui o estoque. No [inventário](inventario/inventario.md), as diferenças da contagem viram ajustes. O [histórico](historico/historico.md) reúne as movimentações gravadas, e a correção de um registro é feita por estorno. Para baixar saldo no código, e detectar saldo insuficiente, siga [RN-EST-ENTRADA-18](entrada/entrada.md#rn-est-entrada-18).

Quem opera o dia a dia é o Controlador de estoque; o Administrador também pode. Na importação, o Administrador envia os arquivos e confirma o lote, e o Controlador corrige as pendências. Para ver o caminho de ponta a ponta, consulte os fluxos de [entrada e reposição](../fluxos/entrada-reposicao.md), [transferência](../fluxos/transferencia.md), [importação de planilhas](../fluxos/importacao-planilhas.md) e [inventário](../fluxos/inventario.md). As telas estão no [índice de telas](../telas/index.md).
