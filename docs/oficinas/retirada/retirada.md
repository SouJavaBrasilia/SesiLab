---
type: hub
dominio: oficinas
funcionalidade: retirada
titulo: "Retirada no totem durante a oficina"
resumo: "Participantes retiram material no totem do ambiente, sem login, com o formulário da oficina liberado; o controlador acompanha ao vivo."
palavras_chave: [retirada, totem, formulário de retirada, oficina, turma, estoque insuficiente, tentativa bloqueada, desfazer, estorno, sem conexão, ao vivo]
---

# Retirada no totem durante a oficina

[Índice](../../index.md) · domínio [oficinas](../oficinas.md)

## O que faz

Os participantes da turma retiram material no totem do ambiente, sem login. Escolhem o item e o local e informam a quantidade. O formulário só funciona com um agendamento liberado naquele ambiente. O saldo do local permite ou bloqueia a retirada. O controlador acompanha tudo na T13. A issue #1 fala em tablet; as telas atuais mostram "Totem".

## Regras

| Id | Regra | Fonte |
|---|---|---|
| <a id="rn-ofi-retirada-01"></a>RN-OFI-RETIRADA-01 | A retirada no totem não pede login. | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «sem login — roda no tablet do ambiente» |
| <a id="rn-ofi-retirada-02"></a>RN-OFI-RETIRADA-02 | Cada totem é vinculado a um ambiente. | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «(T63 Dispositivos), vinculando-o ao ambiente.» |
| <a id="rn-ofi-retirada-03"></a>RN-OFI-RETIRADA-03 | Sem formulário liberado, o totem avisa e não aceita lançamentos. | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «mostra "Nenhuma oficina liberada neste ambiente" e não aceita lançamentos.» |
| <a id="rn-ofi-retirada-04"></a>RN-OFI-RETIRADA-04 | Há um só agendamento liberado por ambiente, sem horários sobrepostos. | [DECISOES §2](../../DECISOES.md#2-decidido-não-desfazer) «Um agendamento liberado por ambiente e nenhum horário sobreposto.» |
| <a id="rn-ofi-retirada-05"></a>RN-OFI-RETIRADA-05 | Com o formulário liberado, o topo mostra turma, oficina e horário. O participante não escolhe a turma, pois há no máximo uma por ambiente. | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «mostra no topo a turma, a oficina e o horário.» «Como há no máximo uma turma por ambiente (P8), o participante não precisa escolher nada.» |
| <a id="rn-ofi-retirada-06"></a>RN-OFI-RETIRADA-06 | A lista só traz consumíveis com saldo nos locais do ambiente do agendamento. Patrimônios não aparecem. | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «Lista **somente itens consumíveis com saldo nos locais do ambiente** do agendamento (P12); patrimônios não aparecem (P11).» |
| <a id="rn-ofi-retirada-07"></a>RN-OFI-RETIRADA-07 | O item é buscado por nome. A leitura do QR do armário fica para a fase 2. | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «Busca do item por nome (e, na fase 2, leitura do QR do armário).» |
| <a id="rn-ofi-retirada-20"></a>RN-OFI-RETIRADA-20 | A lista mostra item e local, para achar o armário. A baixa sai do saldo desse local. | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «A lista mostra **item + local** ("Cola bastão 40g — MG13")» «permite baixar o saldo do local certo.» |
| <a id="rn-ofi-retirada-08"></a>RN-OFI-RETIRADA-08 | O participante informa a quantidade e toca em "Retirar". Grava na hora, sem revisão, como consumo definitivo. | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «Campo quantidade + botão **Retirar**. Grava na hora, **sem revisão** (P1); a retirada é consumo definitivo (P9).» |
| <a id="rn-ofi-retirada-09"></a>RN-OFI-RETIRADA-09 | Saldo insuficiente trava a retirada e mostra a mensagem de quantidade indisponível. Nada é baixado e a tentativa fica registrada. | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «**Saldo insuficiente → trava** (P10): mensagem "Quantidade indisponível — procure o responsável pelo estoque".» «Nada é baixado e a tentativa fica registrada para o controlador.» |
| <a id="rn-ofi-retirada-10"></a>RN-OFI-RETIRADA-10 | Toda retirada é ligada ao agendamento e, por ele, à turma. | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «toda retirada é vinculada a um agendamento» |
| <a id="rn-ofi-retirada-11"></a>RN-OFI-RETIRADA-11 | O usuário da movimentação é quem liberou o formulário. Não pode ficar vazio. | [DECISOES §2](../../DECISOES.md#2-decidido-não-desfazer) «Toda movimentação tem um usuário. Na retirada do totem» |
| <a id="rn-ofi-retirada-18"></a>RN-OFI-RETIRADA-18 | O formulário mostra o que a turma já retirou. | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «Mostra a lista do que a turma já retirou.» |
| <a id="rn-ofi-retirada-12"></a>RN-OFI-RETIRADA-12 | O último lançamento pode ser desfeito por alguns minutos, para corrigir digitação. O estorno fica registrado. | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «Permite **desfazer o último lançamento** por alguns minutos (erro de digitação); o estorno também fica registrado.» |
| <a id="rn-ofi-retirada-16"></a>RN-OFI-RETIRADA-16 | O formulário só permite retirar, sem acesso a cadastros, saldos detalhados nem relatórios. | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «Só permite retirar: não dá acesso a cadastros, saldos detalhados nem relatórios.» |
| <a id="rn-ofi-retirada-13"></a>RN-OFI-RETIRADA-13 | Com o formulário encerrado, não há novas retiradas. | [Penpot T01](../../telas/index.md#t01) «Novas retiradas não são aceitas.» |
| <a id="rn-ofi-retirada-14"></a>RN-OFI-RETIRADA-14 | Sem conexão, a tela avisa que não registrou e pede "Retirar" de novo. O código deve gerar `movimentacao.chave_idempotente` uma vez por retirada e repeti-la na nova tentativa. Assim não baixa o saldo duas vezes se a primeira tiver sido gravada. | [Penpot T01](../../telas/index.md#t01) «Aguarde a conexão voltar e toque em Retirar de novo.» [SQL](../../2026-12-23-review-bruno/banco-de-dados.sql) «Gerar chave_idempotente uma vez por retirada e repetir a mesma chave ao tentar de novo.» |
| <a id="rn-ofi-retirada-15"></a>RN-OFI-RETIRADA-15 | Sai primeiro o lote que vence antes; sem validade, por último. Lotes vencidos vão à T14 para baixa. | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «baixa primeiro o lote que **vence antes** (lotes sem validade por último)» |
| <a id="rn-ofi-retirada-17"></a>RN-OFI-RETIRADA-17 | O controlador vê retiradas e bloqueios em tempo real. | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «lista as retiradas em tempo real e as tentativas bloqueadas» |
| <a id="rn-ofi-retirada-19"></a>RN-OFI-RETIRADA-19 | Sobras não são devolvidas ao encerrar. O pedido da reunião sobre isso está [em aberto](#em-aberto). | [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) «Retirada = consumo definitivo; não há devolução de sobras ao encerrar» |

## Valores

| O quê | Valor | Fonte |
|---|---|---|
| Estados do totem | nenhuma oficina liberada, liberado, encerrado | Penpot T01 |
| Situação da retirada | Retirado, Bloqueado, Desfeito | Penpot T13 |
| Quantidade | obrigatória (`Quantidade *`), até o saldo do local | Penpot T01 |
| Prazo para desfazer | "alguns minutos"; a tela mostra 02:00 | #1, Penpot T01 |
| Login no totem | não há | #1 |

## Dados

Proposta em revisão ([SQL](../../2026-12-23-review-bruno/banco-de-dados.sql)).

A retirada aceita é uma movimentação do tipo RETIRADA. Dela, `movimentacao.chave_idempotente` (única, aceita vazio) evita gravar a mesma retirada duas vezes. As demais colunas não estão detalhadas aqui.

Tabela `tentativa_bloqueada`: retiradas travadas por falta de saldo. Nenhuma coluna aceita vazio.

| Coluna | O que guarda |
|---|---|
| `id` | identificador gerado pelo banco |
| `agendamento_id` | agendamento da tentativa |
| `item_id` | item pedido |
| `local_id` | local de onde sairia |
| `totem_id` | totem usado |
| `quantidade_solicitada` | quantidade pedida |
| `saldo_no_momento` | saldo na hora do pedido |
| `registrada_em` | data e hora do registro |

## Telas

| Tela | O que mostra |
|---|---|
| [`T01 · Formulário de retirada · Nenhuma oficina liberada`](../../telas/index.md#t01) | Aviso, próxima realização e orientação de procurar o responsável. |
| [`T01 · Formulário de retirada · Lista`](../../telas/index.md#t01) | Turma, oficina, ambiente, horário, "Liberado por", busca, itens com local e disponível, "Retirar" e últimas retiradas. |
| [`T01 · Formulário de retirada · Item selecionado`](../../telas/index.md#t01) | `Quantidade *`, "Saldo após a retirada" e "Retirar". |
| [`T01 · Formulário de retirada · Busca sem resultado`](../../telas/index.md#t01) | "Nenhum item encontrado" e "Limpar busca". |
| [`T01 · Formulário de retirada · Estoque insuficiente`](../../telas/index.md#t01) | "Quantidade maior que o saldo do local.", a mensagem de bloqueio e a tentativa na lista. |
| [`T01 · Formulário de retirada · Sucesso + desfazer`](../../telas/index.md#t01) | Saldo antes e depois e "Desfazer último lançamento" com contagem. |
| [`T01 · Formulário de retirada · Sem conexão`](../../telas/index.md#t01) | Retirada não registrada; tocar em "Retirar" quando a conexão voltar. |
| [`T01 · Formulário de retirada · Formulário encerrado`](../../telas/index.md#t01) | Encerramento, total de retiradas e a quem pedir mais material. |
| [`T13 · Acompanhamento ao vivo`](../../telas/index.md#t13) | Totem, "Agir agora", tempo restante, contagens e retiradas. Ações: "Encerrar realização", "Transferir de outro local", "Registrar entrada", "Ver painel de alertas". |

## Em aberto

Para cada ponto, pergunte ao time na issue.

- **O totem exclui o lote vencido do saldo?** Pela ordem de validade, ele sairia primeiro. A [T14](../../telas/index.md#t14) o mostra como "bloqueado"; a #1 (F6) só prevê a baixa.
- **Sobras voltam ao estoque?** A #1 (P9) diz que não; a reunião pede registrar o que voltou. A T12 diz que não voltam. Fonte: [DECISOES §3](../../DECISOES.md#3-em-aberto-não-inventar).
- **Retirada por QR Code.** A reunião prevê ler o QR do local e autenticar. Sem tela. Fonte: DECISOES §3.
- **Usar o próprio celular.** A #1 traz como alternativa: «gerar um link/QR temporário do agendamento para os participantes usarem o próprio celular». Sem tela.
- **Perfil Usuário.** A reunião cita; a #1 prevê só dois logins. Sem tela. Fonte: DECISOES §3.
- **Uso contínuo.** A reunião sugere não controlar cada unidade desses armários. O efeito no totem não está definido. Fonte: [reunião, §9](../../Resumo%20da%20reuni%C3%A3o%20%E2%80%93%20Projeto%20SESILAB.md#9-regras-específicas-de-consumo).
- **Prazo exato para desfazer.** A #1 não fixa; o 02:00 da tela pode ser exemplo.
- **Encerramento automático.** A #1 (T12) só sugere encerrar no fim do horário mais uma tolerância.

## Checklist de mudança

- Conferir os oito estados da T01 e a T13.
- Conferir `tentativa_bloqueada`, a movimentação e o [mapa de campos](../../2026-12-23-review-bruno/banco-de-dados-campos.md).
- Manter a mesma chave idempotente ao tentar de novo.
- Manter quem liberou como usuário e um só agendamento liberado por ambiente.
- Manter fora da lista o patrimônio e outros ambientes.
- Conferir lotes vencidos junto com a T14.
- Conferir [DECISOES.md](../../DECISOES.md) e rodar `python3 scripts/verificar_decisoes.py`.

## Relacionados

- [Oficinas](../oficinas.md): agendamento, liberação e encerramento.
- [Índice de telas](../../telas/index.md): T01, T13 e T14.
- [Decisões em vigor](../../DECISOES.md): o que não desfazer e o que está em aberto.
