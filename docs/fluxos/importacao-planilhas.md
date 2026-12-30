---
type: fluxo
id: importacao-planilhas
---

# Carga inicial: envio, validação, pendências, confirmação

[Fluxos](index.md)

## Passos

O Administrador envia os arquivos e confirma o lote. O Controlador corrige as pendências ([DECISOES §2](../decisoes.md#2-decidido-não-desfazer)). As regras completas estão no hub [Importação das planilhas](../estoque/importacao/importacao.md).

| # | Passo | Tela | Regra |
|---|---|---|---|
| 1 | O Administrador prepara os cadastros auxiliares: ambientes, tipos de local, categorias, unidades e ícones. Vêm antes de locais, itens e saldos. | [T61](../telas/index.md#t61) | [RN-EST-IMPORTACAO-02](../estoque/importacao/importacao.md#rn-est-importacao-02) |
| 2 | O Administrador envia as planilhas em `.xlsx` ou `.csv`, com até 10 MB por arquivo. | [`T62 · Importação · 0 Início vazio` e `T62 · Importação · 1 Enviar planilhas`](../telas/index.md#t62) | [RN-EST-IMPORTACAO-01](../estoque/importacao/importacao.md#rn-est-importacao-01) |
| 3 | Se um arquivo tiver erro, ele é substituído ou removido. Os válidos continuam. | [`T62 · Importação · 1 Erro de arquivo`](../telas/index.md#t62) | [RN-EST-IMPORTACAO-07](../estoque/importacao/importacao.md#rn-est-importacao-07) |
| 4 | O Administrador valida as planilhas e vê as linhas prontas e pendentes. O inventário ainda não muda. | [`T62 · Importação · 2 Validação`](../telas/index.md#t62) | [RN-EST-IMPORTACAO-06](../estoque/importacao/importacao.md#rn-est-importacao-06) |
| 5 | As linhas válidas entram primeiro. Nas abas de cada local, cada linha vira item, se ainda não existir, e entrada de saldo no local. Nos depósitos, a caixa é um local do tipo Caixa, não um item (mudou pela [#17](../decisoes.md#2-decidido-não-desfazer)). Caixa sem código de local vai para as pendências. | [`T62 · Importação · 2 Validação` e `T62 · Importação · 3 Pendências`](../telas/index.md#t62) | [RN-EST-IMPORTACAO-05](../estoque/importacao/importacao.md#rn-est-importacao-05), [RN-EST-IMPORTACAO-03](../estoque/importacao/importacao.md#rn-est-importacao-03), [DECISOES §2](../decisoes.md#2-decidido-não-desfazer) |
| 6 | O Controlador corrige a fila e usa "Salvar correções". A tela do Administrador também permite corrigir. | [`T62 · Importação · 3 Pendências · Controlador` e `T62 · Importação · 3 Pendências`](../telas/index.md#t62) | [RN-EST-IMPORTACAO-04](../estoque/importacao/importacao.md#rn-est-importacao-04), [RN-EST-IMPORTACAO-08](../estoque/importacao/importacao.md#rn-est-importacao-08) |
| 7 | Em item duplicado com divergência, escolhe-se usar o existente, criar novo ou mesclar após correção. | [`T62 · Importação · 3 Conflito de item` e a versão do Controlador](../telas/index.md#t62) | [RN-EST-IMPORTACAO-09](../estoque/importacao/importacao.md#rn-est-importacao-09) |
| 8 | Uma linha pode ser ignorada, com motivo e confirmação. Ela não gera saldo e pode ser restaurada até o fechamento. | [`T62 · Importação · 3 Ignorar linha` e a versão do Controlador](../telas/index.md#t62) | [RN-EST-IMPORTACAO-10](../estoque/importacao/importacao.md#rn-est-importacao-10), [RN-EST-IMPORTACAO-11](../estoque/importacao/importacao.md#rn-est-importacao-11) |
| 9 | Se o trabalho parar, o lote é retomado. As linhas já importadas não se repetem. | [`T62 · Importação · Retomada`](../telas/index.md#t62) | [RN-EST-IMPORTACAO-14](../estoque/importacao/importacao.md#rn-est-importacao-14) |
| 10 | Com a fila zerada, o Administrador conclui e confirma o lote. O relatório pode ser baixado. | [`T62 · Importação · 3 Pendências` e `T62 · Importação · 4 Concluída`](../telas/index.md#t62) | [RN-EST-IMPORTACAO-12](../estoque/importacao/importacao.md#rn-est-importacao-12), [RN-EST-IMPORTACAO-01](../estoque/importacao/importacao.md#rn-est-importacao-01) |
| 11 | O lote fechado não entra de novo. Mudanças no estoque são feitas por Entrada, Transferência ou Ajuste e baixa. | [`T62 · Importação · Carga já realizada`](../telas/index.md#t62) | [RN-EST-IMPORTACAO-13](../estoque/importacao/importacao.md#rn-est-importacao-13) |

## Em aberto

- **Usuário da movimentação.** A [issue #1](https://github.com/SouJavaBrasilia/SesiLab/issues/1), §8, fala em usuário "importação". A premissa P6 pede o registro do usuário responsável. Fica gravado esse, quem enviou ou quem corrigiu? Pergunte ao time na issue.
- **Momento do saldo das linhas corrigidas.** A janela `Janela · Correções salvas` diz que elas já podem entrar no estoque e que o Administrador confirma o lote ([Penpot T62](../telas/index.md#t62)). Não está claro se o saldo muda ao salvar ou na confirmação. Pergunte ao time na issue.
- **Arquivo repetido.** A T62 diz que o mesmo arquivo não entra duas vezes. O [SQL proposto](../banco/banco-de-dados.sql) tem `chave_idempotente` no lote. As fontes lidas não dizem como reconhecer o arquivo. Pergunte ao time na issue.
- **Registro dos locais criados.** A carga cria locais, e a tela final conta os `Locais criados` ([Penpot T62](../telas/index.md#t62)). No [SQL proposto](../banco/banco-de-dados.sql), `importacao_linha.acao` só aceita `ITEM`, `ENTRADA` ou `TRANSFERENCIA`, e a tabela não tem vínculo com `local`. Como registrar os locais criados pela carga e não repeti-los na retomada? Pergunte ao time na issue.

## Diagrama

![Carga inicial: envio, validação, pendências, confirmação](images/importacao-planilhas.svg)

Fonte do diagrama. Depois de editar, gere o SVG de novo com `plantuml -tsvg`.

```plantuml
@startuml
|Administrador|
start
:Prepara os cadastros auxiliares (T61);
:Envia as planilhas (T62);
while (Arquivo com erro?) is (sim)
  :Substitui ou remove o arquivo;
endwhile (não)
:Valida as planilhas;
:Importa as linhas válidas;
|Controlador|
while (Há pendências?) is (sim)
  :Corrige, resolve o conflito
  ou ignora a linha com motivo;
  :Salva as correções;
endwhile (não)
|Administrador|
:Confirma o lote;
:Lote fechado, sem novo envio;
stop
@enduml
```
