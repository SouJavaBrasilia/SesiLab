---
type: hub
dominio: estoque
funcionalidade: ajuste-baixa
titulo: "Ajuste e baixa"
resumo: "Corrige o saldo pela contagem ou tira material do estoque (perda, avaria, vencimento, uso interno, baixa patrimonial), sempre com motivo."
palavras_chave: [ajuste, baixa, correção de contagem, conferência de estoque, perda, avaria, vencimento, uso interno, baixa patrimonial, saldo, motivo, estorno]
---

# Ajuste e baixa

[Índice](../../index.md) · domínio [estoque](../estoque.md)

## O que faz

O Controlador de estoque ou o Administrador usa esta função para corrigir um saldo ou tirar material do estoque (HU19, tela T32). O ajuste corrige o saldo pela contagem e pode aumentá-lo ou diminuí-lo. A baixa só diminui e cobre perda, avaria, vencimento e uso interno da equipe. O tipo da operação e o tipo do item (consumível ou patrimônio) decidem o que a tela pede. Toda operação tem motivo e autor.

## Regras

| Id | Regra | Fonte |
|---|---|---|
| <a id="rn-est-ajuste-01"></a>RN-EST-AJUSTE-01 | Operam o Controlador de estoque ou o Administrador. | [HU19](../../historia-de-usuario.md#hu19--ajuste-e-baixa-de-estoque) «Controlador de estoque ou Administrador» |
| <a id="rn-est-ajuste-02"></a>RN-EST-AJUSTE-02 | O tipo da operação é obrigatório: Ajuste ou Baixa. | [HU19](../../historia-de-usuario.md#hu19--ajuste-e-baixa-de-estoque) «Tipo da operação (obrigatório): Ajuste ou Baixa.» |
| <a id="rn-est-ajuste-03"></a>RN-EST-AJUSTE-03 | O saldo não é editado direto. Uma correção é um ajuste com motivo. | [HU19](../../historia-de-usuario.md#hu19--ajuste-e-baixa-de-estoque) «O saldo nunca é editado diretamente: correção vira ajuste com motivo.» |
| <a id="rn-est-ajuste-04"></a>RN-EST-AJUSTE-04 | A história pede item, local, quantidade e motivo obrigatórios, e observação opcional. A tela atual também pede o lote no consumível. Na baixa patrimonial, pede a peça em vez de local e quantidade. | [HU19](../../historia-de-usuario.md#hu19--ajuste-e-baixa-de-estoque) «Campos: item (obrigatório), local (obrigatório), quantidade (obrigatória), motivo (obrigatório) e observação (opcional).» |
| <a id="rn-est-ajuste-05"></a>RN-EST-AJUSTE-05 | No ajuste, informa-se a quantidade contada no lote. A tela mostra o resultado previsto e a diferença. | [Penpot T32](../../telas/index.md#t32) «Informe o que você contou.» |
| <a id="rn-est-ajuste-06"></a>RN-EST-AJUSTE-06 | O ajuste pode aumentar ou diminuir o saldo. | [HU19](../../historia-de-usuario.md#hu19--ajuste-e-baixa-de-estoque) «O ajuste pode aumentar ou diminuir o saldo, conforme a opção definida na observação acima.» |
| <a id="rn-est-ajuste-07"></a>RN-EST-AJUSTE-07 | A baixa só diminui e não passa do saldo do local. O saldo nunca fica negativo. | [HU19](../../historia-de-usuario.md#hu19--ajuste-e-baixa-de-estoque) «A baixa só diminui o saldo e não pode passar do saldo do local.» |
| <a id="rn-est-ajuste-08"></a>RN-EST-AJUSTE-08 | A tela também limita a baixa ao saldo do lote escolhido. Acima disso, nada é baixado. | [Penpot T32](../../telas/index.md#t32) «Acima do saldo: o lote tem 1 lata. Nada foi baixado.» |
| <a id="rn-est-ajuste-09"></a>RN-EST-AJUSTE-09 | Motivos de baixa: perda, avaria, vencimento e uso interno da equipe. Ampliar a lista está a confirmar. | [HU19](../../historia-de-usuario.md#hu19--ajuste-e-baixa-de-estoque) «Motivos de baixa: perda, avaria, vencimento e uso interno da equipe.» |
| <a id="rn-est-ajuste-10"></a>RN-EST-AJUSTE-10 | Sem motivo, a operação não é salva. | [HU19](../../historia-de-usuario.md#hu19--ajuste-e-baixa-de-estoque) «Sem motivo, a operação não é salva.» |
| <a id="rn-est-ajuste-11"></a>RN-EST-AJUSTE-11 | A quantidade respeita a regra de fração da unidade ([HU08](../../historia-de-usuario.md#hu08--cadastro-de-unidades-de-medida)). | [HU19](../../historia-de-usuario.md#hu19--ajuste-e-baixa-de-estoque) «A quantidade respeita a regra de fração da unidade (HU08).» |
| <a id="rn-est-ajuste-12"></a>RN-EST-AJUSTE-12 | Usuário e data/hora são gravados sem digitação. | [HU19](../../historia-de-usuario.md#hu19--ajuste-e-baixa-de-estoque) «Usuário e data/hora são gravados automaticamente.» |
| <a id="rn-est-ajuste-13"></a>RN-EST-AJUSTE-13 | No patrimônio, é a baixa patrimonial. A peça sai do estoque, fica no histórico e passa à situação Baixado. | [Penpot T32](../../telas/index.md#t32) «A peça baixada sai do estoque e continua no histórico.» |
| <a id="rn-est-ajuste-14"></a>RN-EST-AJUSTE-14 | Uso interno fora de oficina não é atribuído a turma. Pode ser baixa ou transferência, com motivo. | [#1, F2](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «o controlador registra em T32/T31 como baixa ou transferência, com motivo» |
| <a id="rn-est-ajuste-15"></a>RN-EST-AJUSTE-15 | Nada é apagado. Um erro é corrigido por estorno. | [Penpot T32](../../telas/index.md#t32) «Nada é apagado: um erro é corrigido por estorno.» |
| <a id="rn-est-ajuste-16"></a>RN-EST-AJUSTE-16 | Lote vencido recebe baixa com motivo vencimento. | [#1, F6](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «Lotes vencidos aparecem no painel (T14) para o controlador dar baixa» |
| <a id="rn-est-ajuste-17"></a>RN-EST-AJUSTE-17 | O ajuste manual usa o motivo "Correção de contagem" (`CORRECAO_CONTAGEM`). A proposta de banco prevê também `CONFERENCIA`. | [SQL](../../banco/banco-de-dados.sql) «motivo IN ('PERDA', 'AVARIA', 'VENCIMENTO', 'USO_INTERNO', 'CORRECAO_CONTAGEM', 'CONFERENCIA')» |
| <a id="rn-est-ajuste-18"></a>RN-EST-AJUSTE-18 | No inventário, cada diferença vira um ajuste com o motivo "Conferência de estoque". | [Penpot, Inventário](../../telas/index.md) «cada diferença vira um ajuste com o motivo “Conferência de estoque”» |
| <a id="rn-est-ajuste-19"></a>RN-EST-AJUSTE-19 | No banco, o ajuste grava a diferença (contada − saldo), que não pode ser zero. Contagem igual ao saldo não vira ajuste. | [SQL](../../banco/banco-de-dados.sql) «CASE WHEN tipo = 'AJUSTE' THEN quantidade <> 0 ELSE quantidade > 0 END» |
| <a id="rn-est-ajuste-20"></a>RN-EST-AJUSTE-20 | O banco não amarra cada motivo a um tipo: não rejeita, por exemplo, `BAIXA` com `CORRECAO_CONTAGEM`. | [SQL](../../banco/banco-de-dados.sql) «ADD CONSTRAINT mov_motivo CHECK (tipo NOT IN ('AJUSTE', 'BAIXA') OR motivo IS NOT NULL)» |
| <a id="rn-est-ajuste-21"></a>RN-EST-AJUSTE-21 | A baixa patrimonial não muda `saldo`. Grava uma movimentação `BAIXA` que aponta a peça, com quantidade 1, e `bem_patrimonial.situacao` passa a `BAIXADO`. | [SQL](../../banco/banco-de-dados.sql) «patrimônio é contado em bem_patrimonial, não em saldo»; «CHECK (bem_patrimonial_id IS NULL OR abs(quantidade) = 1)»; [Penpot T32](../../telas/index.md#t32) «A peça baixada sai do estoque e continua no histórico.» |

A [#5](https://github.com/SouJavaBrasilia/SesiLab/issues/5), de design, pede para «Representar validações de quantidade e saldo» nas movimentações.

A HU19 ainda não tinha protótipo dessa tela. Hoje as telas T32 existem no Penpot.

## Valores

| O quê | Valor | Fonte |
|---|---|---|
| Tipo | Ajuste ou Baixa; obrigatório | HU19, Penpot T32 |
| Item | Obrigatório | HU19, Penpot T32 |
| Local | Obrigatório no consumível. A baixa patrimonial não mostra o campo; o banco exige origem, que vem da peça | HU19, Penpot T32, banco |
| Lote | Obrigatório nas telas de consumível | Penpot T32 |
| Peça | Obrigatória na baixa patrimonial | Penpot T32 |
| Lote ou peça no banco | Exatamente um dos dois | Banco |
| Quantidade | Obrigatória no consumível: contada (ajuste) ou a baixar (baixa) | HU19, Penpot T32 |
| Quantidade gravada | Ajuste: contada − saldo, diferente de zero. Baixa: maior que zero | Banco |
| Motivo | Obrigatório. Baixa: perda, avaria, vencimento, uso interno. Ajuste: correção de contagem (manual) ou conferência de estoque (inventário) | HU19, Penpot, banco |
| Observação | Opcional | HU19, Penpot T32 |
| Limite da baixa | Saldo do local e, na tela, do lote; saldo nunca negativo | HU19, Penpot T32 |
| Usuário e data/hora | Automáticos | HU19 |

## Dados

O banco é uma proposta em revisão ([`banco-de-dados.sql`](../../banco/banco-de-dados.sql) e [`banco-de-dados-campos.md`](../../banco/banco-de-dados-campos.md)). Tabela `movimentacao`:

| Coluna | O que guarda | Vazio |
|---|---|---|
| `tipo` | `AJUSTE` ou `BAIXA` | Não |
| `bem_patrimonial_id` | Peça de patrimônio | Sim, quando há lote |
| `motivo` | `PERDA`, `AVARIA`, `VENCIMENTO`, `USO_INTERNO`, `CORRECAO_CONTAGEM` ou `CONFERENCIA` | Obrigatório no ajuste e na baixa |
| `quantidade_contada` | O valor digitado em "Quantidade contada" | Obrigatória no ajuste; vazia na baixa |
| `quantidade` | No ajuste, a diferença (contada − saldo), diferente de zero. Na baixa, valor maior que zero | Não |
| `local_origem_id` | Local de onde sai o material | Obrigatório na baixa; na patrimonial, vem da peça |

As demais colunas estão no [hub do histórico](../historico/historico.md#dados). Na tabela `bem_patrimonial`, `situacao` é `ATIVO` ou `BAIXADO`.

- O ajuste usa só o local de origem ou só o de destino.
- Cada movimentação dessas aponta para exatamente um entre lote e peça.

## Telas

| Tela | O que mostra |
|---|---|
| [`T32 · Ajuste e baixa · Ajuste de contagem`](../../telas/index.md#t32) | Tipo \*, Item \*, Local \*, Lote \*, Quantidade contada \*, Motivo \*, Observação (opcional). Resultado previsto (ex.: 3,5 → 3 rolos), diferença e situação do item. Ações: "Ver histórico do item", "Cancelar", "Registrar ajuste". |
| [`T32 · Ajuste e baixa · Baixa com motivo`](../../telas/index.md#t32) | Tipo \*, Item \*, Local \*, Lote \* (com a validade), Quantidade \*, Motivo \*, Observação. Resultado previsto do item e do lote. Ações: "Ver histórico do item", "Cancelar", "Registrar baixa". |
| [`T32 · Ajuste e baixa · Baixa patrimonial`](../../telas/index.md#t32) | Tipo \*, Item \*, Peça \*, Motivo \*, Observação. Resultado previsto: 7 → 6 peças, e a peça vai de Ativo para Baixado. Ações: "Cancelar", "Registrar baixa". |
| [`T32 · Ajuste e baixa · Motivo não informado`](../../telas/index.md#t32) | Motivo sem escolha ("Selecione"). Erro: "Informe o motivo para registrar a baixa." |
| [`T32 · Ajuste e baixa · Quantidade acima do saldo`](../../telas/index.md#t32) | Baixa de 5 em lote com 1. Erro: "Acima do saldo: o lote tem 1 lata. Nada foi baixado." Resultado sem alteração. |
| [`T32 · Movimentação registrada`](../../telas/index.md#t32) | "Baixa registrada", número da movimentação, tipo, motivo, item e lote, saldo antes e depois, quem registrou e quando. Ações: "Ver histórico", "Voltar para os alertas", "Estornar", "Nova movimentação". |
| `Janela · Ajuste registrado` | Exemplo: "Fio flexível 1 mm em M01: 3,5 → 3 rolos." Ação: "Fechar". |
| `Janela · Baixa registrada` | Exemplo: "PAT-2026-009 está com a situação Baixado." Ação: "Fechar". |

## Em aberto

- O Administrador pode ampliar a lista de motivos? A [HU19](../../historia-de-usuario.md#hu19--ajuste-e-baixa-de-estoque) marca esse ponto como ainda por confirmar. A proposta de banco traz uma lista fechada. Pergunte ao time na issue.
- Quando o uso interno é baixa e quando é transferência? A [reunião](../../resumo-da-reuniao-projeto-sesilab.md#11-pontos-pendentes-de-definição) deixa pendente quais materiais terão baixa ao irem para uso. Pergunte ao time na issue.
- O ajuste de contagem atualiza a data do último inventário do item? As fontes usadas não dizem. Pergunte ao time na issue.
- Como ajustar ou baixar estoque que a tela mostra como "sem lote" (ex.: Jumper em M01, na [T22](../../telas/index.md#t22))? A T32 marca Lote como obrigatório e o [banco](../../banco/banco-de-dados.sql) exige lote no saldo. Não está claro se é um lote sem validade com outro rótulo ou saldo sem lote. Pergunte ao time na issue.

## Checklist de mudança

- Conferir as telas T32 e as duas janelas no Penpot, em Desktop e Mobile.
- Conferir o `banco-de-dados.sql` e o `banco-de-dados-campos.md`.
- Ao mexer nos motivos, conferir também o inventário, que gera ajustes.
- Manter motivo obrigatório, saldo nunca negativo e usuário em toda movimentação ([DECISOES §2](../../decisoes.md#2-decidido-não-desfazer)).
- Conferir o efeito em lotes, patrimônio, histórico e estorno.
- Revisar a [página do domínio](../estoque.md) e os hubs ligados.
- Rodar `python3 scripts/verificar_decisoes.py`.

## Relacionados

- [Estoque](../estoque.md): página do domínio.
- [HU18, transferência](../../historia-de-usuario.md#hu18--transferência-entre-locais): alternativa para o uso interno.
- [HU20, histórico](../../historia-de-usuario.md#hu20--histórico-de-movimentações): onde as movimentações são consultadas.
- [HU12, patrimônio](../../historia-de-usuario.md#hu12--cadastro-de-patrimônio): itens da baixa patrimonial.
- [HU08, unidades](../../historia-de-usuario.md#hu08--cadastro-de-unidades-de-medida): regra de fração.
