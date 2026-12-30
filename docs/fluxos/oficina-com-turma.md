---
type: fluxo
id: oficina-com-turma
---

# F1 — da agenda à retirada no totem e ao encerramento

[Fluxos](index.md)

## Passos

O Controlador de estoque ou o Administrador agenda, libera e encerra. Os participantes retiram no totem, sem login. A base é o fluxo F1 da [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1), atualizado pelas telas.

| # | Passo | Tela | Regra |
|---|---|---|---|
| 1 | Agendar a oficina: turma ativa, oficina, ambiente, data, início e fim. Horário sobreposto no mesmo ambiente impede salvar. | [`T10 · Agenda · Calendário da semana`](../telas/index.md#t10), [`T11 · Agendar oficina · Sem sobreposição + previsão`](../telas/index.md#t11), [`T11 · Agendar oficina · Horário em conflito`](../telas/index.md#t11) | [RN-OFI-AGENDA-01](../oficinas/agenda/agenda.md#rn-ofi-agenda-01), [02](../oficinas/agenda/agenda.md#rn-ofi-agenda-02), [03](../oficinas/agenda/agenda.md#rn-ofi-agenda-03) |
| 2 | Ver o aviso de material insuficiente. O agendamento é salvo mesmo assim, como Agendado. | [`T11 · Agendamento salvo`](../telas/index.md#t11) | [RN-OFI-AGENDA-05](../oficinas/agenda/agenda.md#rn-ofi-agenda-05), [06](../oficinas/agenda/agenda.md#rn-ofi-agenda-06) |
| 3 | Antes do dia, resolver a falta com entrada ou transferência. | [`T10 · Detalhe do agendamento`](../telas/index.md#t10), [painel de alertas T14](../telas/index.md#t14) | [RN-OFI-AGENDA-11](../oficinas/agenda/agenda.md#rn-ofi-agenda-11), [#1, F1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) |
| 4 | No dia, liberar o formulário. A realização passa a Liberado e o totem passa a aceitar retiradas. A HU21 deixava em aberto se seria por horário ou botão; a tela mostra o botão. | [`T12 · Liberar e encerrar realização · Liberar formulário`](../telas/index.md#t12) | [RN-OFI-AGENDA-12](../oficinas/agenda/agenda.md#rn-ofi-agenda-12), [RN-OFI-RETIRADA-04](../oficinas/retirada/retirada.md#rn-ofi-retirada-04) |
| 5 | O totem mostra turma, oficina e horário. Lista só consumíveis com saldo nos locais do ambiente. | [`T01 · Formulário de retirada · Lista`](../telas/index.md#t01) | [RN-OFI-RETIRADA-05](../oficinas/retirada/retirada.md#rn-ofi-retirada-05), [06](../oficinas/retirada/retirada.md#rn-ofi-retirada-06) |
| 6 | O participante escolhe item e local, informa a quantidade e retira. A baixa é imediata. O usuário registrado é quem liberou. | [`T01 · Formulário de retirada · Item selecionado`](../telas/index.md#t01), [`T01 · Formulário de retirada · Sucesso + desfazer`](../telas/index.md#t01) | [RN-OFI-RETIRADA-08](../oficinas/retirada/retirada.md#rn-ofi-retirada-08), [10](../oficinas/retirada/retirada.md#rn-ofi-retirada-10), [11](../oficinas/retirada/retirada.md#rn-ofi-retirada-11), [15](../oficinas/retirada/retirada.md#rn-ofi-retirada-15) |
| 7 | Se a quantidade passa do saldo do local, nada é baixado e a tentativa é registrada. O totem mostra «Quantidade indisponível — procure o responsável pelo estoque. Nada foi baixado; a tentativa foi registrada.» | [`T01 · Formulário de retirada · Estoque insuficiente`](../telas/index.md#t01) | [RN-OFI-RETIRADA-09](../oficinas/retirada/retirada.md#rn-ofi-retirada-09) |
| 8 | Em erro de digitação, desfazer o último lançamento dentro do prazo. O estorno fica registrado. | [`T01 · Formulário de retirada · Sucesso + desfazer`](../telas/index.md#t01) | [RN-OFI-RETIRADA-12](../oficinas/retirada/retirada.md#rn-ofi-retirada-12) |
| 9 | Acompanhar retiradas e bloqueios ao vivo. Se preciso, registrar entrada ou transferir de outro local. | [`T13 · Acompanhamento ao vivo`](../telas/index.md#t13) | [RN-OFI-RETIRADA-17](../oficinas/retirada/retirada.md#rn-ofi-retirada-17) |
| 10 | Encerrar: revisar o consumo e confirmar. A realização encerrada não reabre. | [`T12 · Liberar e encerrar realização · Encerrar e revisar consumo`](../telas/index.md#t12), `Janela · Encerrar realização` | [RN-OFI-AGENDA-14](../oficinas/agenda/agenda.md#rn-ofi-agenda-14) |
| 11 | O totem deixa de aceitar retiradas. O resumo fica disponível para consulta e exportação. | [`T01 · Formulário de retirada · Formulário encerrado`](../telas/index.md#t01), [`T10 · Agenda · Lista`](../telas/index.md#t10) | [RN-OFI-RETIRADA-13](../oficinas/retirada/retirada.md#rn-ofi-retirada-13), [Penpot T12](../telas/index.md#t12) |

Desvios:

- Enquanto está Agendado, o agendamento pode ser editado ou cancelado ([RN-OFI-AGENDA-07](../oficinas/agenda/agenda.md#rn-ofi-agenda-07), [08](../oficinas/agenda/agenda.md#rn-ofi-agenda-08)).
- Sem formulário liberado, o totem não aceita retiradas ([RN-OFI-RETIRADA-03](../oficinas/retirada/retirada.md#rn-ofi-retirada-03)).
- Sem conexão, a retirada não é registrada e precisa ser refeita ([RN-OFI-RETIRADA-14](../oficinas/retirada/retirada.md#rn-ofi-retirada-14)).

## Em aberto

Para cada ponto, pergunte ao time na issue.

- **Sobras voltam ao estoque?** A #1 (P9) diz que não. A reunião pede registrar o que voltou. A tela T12 ainda diz que não voltam. Fonte: [DECISOES §3](../decisoes.md#3-em-aberto-não-inventar).
- **O ambiente do agendamento pode ser diferente do da oficina?** Vem preenchido e o banco não bloqueia. Fonte: HU21, [DECISOES §3](../decisoes.md#3-em-aberto-não-inventar).
- **A liberação abre todos os totens do ambiente ou só o de destino?** Um ambiente pode ter vários totens ([T63](../telas/index.md#t63)). A [T12](../telas/index.md#t12) mostra "Totem de destino", e o banco proposto guarda um só, em `agendamento.totem_id`.
- **Falta de material antes de liberar.** `T10 · Detalhe do agendamento` diz que a falta não impede liberar. `T11 · Agendamento salvo` pede para resolver antes de liberar. Confirmar se é só recomendação.
- **Encerramento automático.** A #1 apenas sugere encerrar no horário de fim mais uma tolerância. Fonte: [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1), T12.
- **Prazo para desfazer.** A #1 diz "alguns minutos"; a tela mostra 02:00, que pode ser exemplo. Fonte: [#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1), T01.
- **Kits e modelos de oficina.** A reunião cita a preparação; não há tela. Fonte: [DECISOES §3](../decisoes.md#3-em-aberto-não-inventar).
- **Retirada por QR Code e perfil Usuário.** Citados na reunião; sem tela. Fonte: [DECISOES §3](../decisoes.md#3-em-aberto-não-inventar).

## Diagrama

![F1 — da agenda à retirada no totem e ao encerramento](images/oficina-com-turma.svg)

Fonte do diagrama. Depois de editar, gere o SVG de novo com `plantuml -tsvg`.

```plantuml
@startuml
title F1 - Oficina com turma
|Controlador ou Admin|
start
:Agendar oficina (T11);
if (Horário sobreposto no ambiente?) then (sim)
  :Sistema impede salvar;
  stop
else (não)
endif
:Salvar como Agendado e ver aviso de material;
if (Falta material?) then (sim)
  :Registrar entrada ou transferir;
else (não)
endif
:Liberar formulário no dia (T12);
repeat
  |Participantes|
  :Informar item e quantidade no totem (T01);
  |Sistema|
  if (Quantidade cabe no saldo do local?) then (sim)
    :Baixar saldo e registrar retirada;
  else (não)
    :Travar e registrar tentativa bloqueada;
  endif
  |Controlador ou Admin|
  :Acompanhar ao vivo (T13);
repeat while (Mais retiradas?) is (sim) not (não)
:Revisar consumo e encerrar (T12);
|Sistema|
:Bloquear novas retiradas no totem;
stop
@enduml
```
