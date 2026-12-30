---
type: referencia
---

# Issues e regras de negócio

[Índice](index.md)

Use esta página para achar, a partir de uma issue, que regras ela traz, o que ainda vale e onde a regra está na wiki. A cópia das issues lida é de 29/12/2026. Se esta página e [decisoes.md](decisoes.md) discordarem, vale decisoes.md.

## Issues com regra de negócio

| Issue | Assunto | Regras que ela traz | Situação | Onde está na wiki |
|---|---|---|---|---|
| <a id="i1"></a>[#1](https://github.com/SouJavaBrasilia/SesiLab/issues/1) | Escopo e fluxos do MVP | Define as premissas P1 a P15 e as telas. Toda movimentação tem usuário e o saldo não fica negativo. No totem, dá para desfazer o último lançamento por alguns minutos, com estorno registrado. Na importação, o Controlador corrige as pendências; o Administrador envia e confirma o lote. «Toda movimentação grava usuário responsável, data/hora e, quando houver, o agendamento/turma» | Mudou em parte: a #17 mudou as caixas de oficina. A #21 tirou o estoque mínimo da lista de categorias. A #22 ampliou o cadastro de item. Veja [as premissas](#premissas-da-issue-1). | [Retirada](oficinas/retirada/retirada.md), [Agenda](oficinas/agenda/agenda.md), [Itens](estoque/itens/itens.md), [Importação](estoque/importacao/importacao.md) |
| <a id="i3"></a>[#3](https://github.com/SouJavaBrasilia/SesiLab/issues/3) | Login, cadastro de ambiente e navegação por perfil | Prevê três perfis, com menus coerentes com cada papel. «Prototipar acesso e navegação para os três perfis previstos» | Em aberto: a #1 (P2) prevê só dois logins. O perfil Usuário não tem tela. | [Login](acesso/login/login.md), [Permissões](acesso/permissoes/permissoes.md), [Ambientes](cadastros/ambientes/ambientes.md) |
| <a id="i4"></a>[#4](https://github.com/SouJavaBrasilia/SesiLab/issues/4) | Painel e lista de estoque | Resumo com alertas, movimentações recentes e atalhos. Lista com filtros. «Criar lista com filtros por nome, categoria, localização e armário» | Em vigor | [Alertas](painel/alertas/alertas.md), [Itens](estoque/itens/itens.md) |
| <a id="i5"></a>[#5](https://github.com/SouJavaBrasilia/SesiLab/issues/5) | Cadastro e movimentações | Cadastro, entrada, retirada, saída e histórico. Validar quantidade e saldo. «Representar validações de quantidade e saldo» | Em aberto: a issue fala em retirada pelo usuário comum. A #1 prevê retirada pelos participantes, sem login. | [Itens](estoque/itens/itens.md), [Entrada](estoque/entrada/entrada.md), [Retirada](oficinas/retirada/retirada.md), [Ajuste e baixa](estoque/ajuste-baixa/ajuste-baixa.md), [Histórico](estoque/historico/historico.md) |
| <a id="i10"></a>[#10](https://github.com/SouJavaBrasilia/SesiLab/issues/10) | Cadastro de usuários | Nome, login, perfil e situação. Login único. Usuário inativo não entra e continua no histórico. «Não é permitido cadastrar dois usuários com o mesmo login.» | Mudou em parte: segundo a página de Usuários, a situação não é campo do formulário no protótipo. Ela muda por Inativar e Reativar. | [Usuários](acesso/usuarios/usuarios.md) |
| <a id="i12"></a>[#12](https://github.com/SouJavaBrasilia/SesiLab/issues/12) | Cadastro de turmas | Nome obrigatório. Busca por nome e instituição. Turma inativa fica fora de novos agendamentos. «Turma inativa não pode ser usada em novos agendamentos, mas continua no histórico.» | Em vigor: o contato é livre e opcional. Está em aberto se a tela aceita só e-mail. | [Turmas](oficinas/turmas/turmas.md) |
| <a id="i13"></a>[#13](https://github.com/SouJavaBrasilia/SesiLab/issues/13) | Cadastro de itens, ajuste e baixa | O cadastro abrange todos os campos de todas as tabelas. Ajuste e baixa exigem motivo; a baixa é por perda, avaria, vencimento ou uso interno. O ajuste aumenta ou diminui o saldo; a baixa só diminui, até o saldo do local. Uso interno fora de oficina não tem turma. «O saldo nunca é editado diretamente: correção vira ajuste com motivo.» | Mudou em parte: a lista de campos da #22 substituiu a regra de cadastrar todos os campos de todas as tabelas. As regras de ajuste e baixa valem. | [Itens](estoque/itens/itens.md), [Ajuste e baixa](estoque/ajuste-baixa/ajuste-baixa.md) |
| <a id="i14"></a>[#14](https://github.com/SouJavaBrasilia/SesiLab/issues/14) | Cadastro de oficinas | Nome único e ambiente interno obrigatório. Lista de materiais opcional, só com consumíveis. «O mesmo item não pode aparecer duas vezes na lista da mesma oficina.» | Mudou em parte: pela #17, caixa de oficina é tipo de local, não item. | [Cadastro de oficinas](oficinas/cadastro-oficinas/cadastro-oficinas.md) |
| <a id="i15"></a>[#15](https://github.com/SouJavaBrasilia/SesiLab/issues/15) | Cadastro de locais | Código único. Ambiente e tipo obrigatórios. Lista com filtros por ambiente, tipo e categoria. «Não é permitido dois locais com o mesmo código.» | Em vigor: a obrigatoriedade de categoria e ícone segue em aberto. | [Locais](cadastros/locais/locais.md) |
| <a id="i17"></a>[#17](https://github.com/SouJavaBrasilia/SesiLab/issues/17) | Caixas de oficina | Caixa é um tipo de local, em Locais e mapa. Tem Local, Tipo, Categoria e Resumo. Não há tela própria. «Não ira existir a tela de Cadastro de Caixas de Oficina» | Em vigor | [Locais](cadastros/locais/locais.md) |
| <a id="i18"></a>[#18](https://github.com/SouJavaBrasilia/SesiLab/issues/18) | Tela Patrimônio | Patrimônio é um tipo de item, no Catálogo de itens. Não há tela nem menu próprio. «patrimonio pertence a um tipo de Item» | Em vigor | [Itens](estoque/itens/itens.md) |
| <a id="i19"></a>[#19](https://github.com/SouJavaBrasilia/SesiLab/issues/19) | Importar CSV no catálogo e na transferência | Importar CSV para cadastrar itens e transferir. «ao importar o usuário possa cadastrar novos itens e realizar tranferencia» | Substituída: a #20 repete o pedido e é a referência em decisoes.md. | [Itens](estoque/itens/itens.md), [Transferência](estoque/transferencia/transferencia.md) |
| <a id="i20"></a>[#20](https://github.com/SouJavaBrasilia/SesiLab/issues/20) | Catálogo e transferência de item | "Importar CSV" fica no catálogo e na transferência. Serve para cadastrar itens e transferir em massa. O sistema também tem o botão Exportar. «O sistema irá conter tanto botão para Exportar quanto para Importar dados» | Em vigor | [Itens](estoque/itens/itens.md), [Transferência](estoque/transferencia/transferencia.md) |
| <a id="i21"></a>[#21](https://github.com/SouJavaBrasilia/SesiLab/issues/21) | Categorias de item | A lista de categorias de item não tem estoque mínimo. «Remover a coluna estoque mínimo na tela cadastro auxiliares» | Em vigor: está em aberto onde o estoque mínimo fica. | [Unidades e categorias](cadastros/unidades-categorias/unidades-categorias.md) |
| <a id="i22"></a>[#22](https://github.com/SouJavaBrasilia/SesiLab/issues/22) | Cadastro de novo item | Novo item tem Nome, Tipo, Validade, Unidade, Descrição, Foto, Local, Etiqueta, Último inventário e Cód. Protheus. O saldo nasce na entrada. O catálogo busca por nome e mostra o saldo total e por local. «o saldo nasce só pela entrada de material» | Em vigor: está em aberto o que é a Etiqueta. | [Itens](estoque/itens/itens.md), [Entrada](estoque/entrada/entrada.md) |

## Premissas da issue #1

| Premissa | Regra | Situação hoje | Onde está na wiki |
|---|---|---|---|
| <a id="p1"></a>P1 | A turma retira informando item e quantidade, sem aprovação. | Em vigor | [Retirada](oficinas/retirada/retirada.md) |
| <a id="p2"></a>P2 | Só Administrador e Controlador de estoque têm login. | Em aberto: a reunião e a #3 citam o perfil Usuário. | [Login](acesso/login/login.md), [Permissões](acesso/permissoes/permissoes.md) |
| <a id="p3"></a>P3 | O que sai no dia da oficina é atribuído à turma agendada. | Em vigor | [Agenda](oficinas/agenda/agenda.md), [Retirada](oficinas/retirada/retirada.md) |
| <a id="p4"></a>P4 | Erros de preenchimento são evitados com campos obrigatórios, tipos numéricos e listas. | Em vigor | [Importação](estoque/importacao/importacao.md), [Unidades e categorias](cadastros/unidades-categorias/unidades-categorias.md) |
| <a id="p5"></a>P5 | Campos sempre vazios ficam opcionais, para uso futuro. | Em vigor | [Itens](estoque/itens/itens.md), [Locais](cadastros/locais/locais.md) |
| <a id="p6"></a>P6 | Toda movimentação registra usuário e data/hora. Na retirada do totem, o usuário é quem liberou o formulário. | Em vigor | [Histórico](estoque/historico/historico.md), [Retirada](oficinas/retirada/retirada.md), [Auditoria](acesso/auditoria/auditoria.md) |
| <a id="p7"></a>P7 | Os participantes lançam as retiradas. Administrador e Controlador agendam e liberam o formulário. | Em vigor | [Agenda](oficinas/agenda/agenda.md), [Retirada](oficinas/retirada/retirada.md) |
| <a id="p8"></a>P8 | Um agendamento liberado por ambiente e nenhum horário sobreposto. | Em vigor | [Agenda](oficinas/agenda/agenda.md) |
| <a id="p9"></a>P9 | Sobras não voltam ao estoque. | Em aberto: a reunião pede registrar o que voltou. A tela T12 ainda diz que não voltam. | [Agenda](oficinas/agenda/agenda.md), [Retirada](oficinas/retirada/retirada.md) |
| <a id="p10"></a>P10 | Saldo insuficiente trava a retirada: nada é baixado e a tentativa fica registrada. O Controlador acompanha estoque baixo e falta para oficinas. | Em vigor | [Retirada](oficinas/retirada/retirada.md), [Alertas](painel/alertas/alertas.md) |
| <a id="p11"></a>P11 | Patrimônio não sai por consumo e não aparece no formulário. Só tem transferência ou baixa patrimonial. | Em vigor: a #18 confirma que é um tipo de item. | [Itens](estoque/itens/itens.md), [Ajuste e baixa](estoque/ajuste-baixa/ajuste-baixa.md) |
| <a id="p12"></a>P12 | O formulário lista somente itens do ambiente da oficina. | Em vigor | [Retirada](oficinas/retirada/retirada.md) |
| <a id="p13"></a>P13 | Estoque mínimo por categoria. | Em aberto: a #21 tirou a coluna das categorias. Hoje fica no item, comparado com o saldo total. É suposição, não decisão. | [Unidades e categorias](cadastros/unidades-categorias/unidades-categorias.md), [Itens](estoque/itens/itens.md), [Alertas](painel/alertas/alertas.md) |
| <a id="p14"></a>P14 | Caixa de oficina é um item, controlado só pela quantidade de caixas. | Substituída: pela #17, caixa é um tipo de local e guarda itens. | [Locais](cadastros/locais/locais.md) |
| <a id="p15"></a>P15 | Validade é opcional, informada na entrada, com saldo por lote. Sai primeiro o lote que vence antes (sem validade por último). O painel alerta lotes vencidos e os que vencem em 30 dias, prazo configurável. | Mudou em parte: a #22 põe Validade também em Novo item, com "Indefinida" se não perecível. Se a data é obrigatória no perecível está [em aberto](estoque/entrada/entrada.md#em-aberto). | [Entrada](estoque/entrada/entrada.md), [Itens](estoque/itens/itens.md), [Retirada](oficinas/retirada/retirada.md), [Alertas](painel/alertas/alertas.md) |

## O que mudou de uma issue para outra

| Regra antiga | Regra atual | Mudou em |
|---|---|---|
| Caixa de oficina é um tipo de item, contado em caixas (#1, P14). | Caixa é um tipo de local e guarda itens. | #17 |
| Caixas de oficina têm tela própria. | As caixas ficam em Locais e mapa. | #17 |
| Patrimônio tem tela e menu próprios. | Patrimônio é um tipo de item no Catálogo de itens. | #18 |
| Categorias de item mostram estoque mínimo (#1, P13 e T61). | A lista não tem estoque mínimo. Onde ele fica está em aberto. | #21 |
| Validade é informada na entrada (#1, P15). | Novo item também tem Validade, "Indefinida" se não perecível. | #22 |
| O cadastro de item tem os campos da T21 (#1). | A #22 acrescenta Validade, Local, Etiqueta e Último inventário. A lista dela não traz Categoria, Referência nem nº de patrimônio, e não diz que saem. | #22 |

## Issues sem regra de negócio

| Issue | Do que trata |
|---|---|
| <a id="i2"></a>[#2](https://github.com/SouJavaBrasilia/SesiLab/issues/2) | Infraestrutura: Penpot colaborativo. |
| <a id="i6"></a>[#6](https://github.com/SouJavaBrasilia/SesiLab/issues/6) | Processo: revisar o protótipo e apresentar ao SESI Lab. |
| <a id="i7"></a>[#7](https://github.com/SouJavaBrasilia/SesiLab/issues/7) | Processo: backlog e contribuições. |
| <a id="i23"></a>[#23](https://github.com/SouJavaBrasilia/SesiLab/issues/23) | Definir template de frontend. Está sem descrição. |
| <a id="i24"></a>[#24](https://github.com/SouJavaBrasilia/SesiLab/issues/24) | Revisar `docs/`. Está sem descrição. |
| <a id="i25"></a>[#25](https://github.com/SouJavaBrasilia/SesiLab/issues/25) | Tokens no Penpot para normalizar atributos. Está sem descrição. |
| <a id="i26"></a>[#26](https://github.com/SouJavaBrasilia/SesiLab/issues/26) | Estudo sobre login: salt no banco, ataque via HTML/JS e OAuth2 com PKCE. Não traz decisão. |

## Em aberto nas issues

- Existe o perfil Usuário, que consulta e retira? [#3](#i3) e [#1](#i1). Veja [Permissões](acesso/permissoes/permissoes.md).
- Sobras voltam ao estoque? [#1](#i1). Veja [Agenda](oficinas/agenda/agenda.md).
- Onde fica o estoque mínimo? [#1](#i1) e [#21](#i21). Veja [Unidades e categorias](cadastros/unidades-categorias/unidades-categorias.md).
- O contato da turma só aceita e-mail na tela? [#12](#i12). Veja [Turmas](oficinas/turmas/turmas.md).
- O Administrador pode ampliar os motivos de baixa? [#13](#i13). Veja [Ajuste e baixa](estoque/ajuste-baixa/ajuste-baixa.md).
- Categoria e ícone do local são obrigatórios? [#15](#i15). Veja [Locais](cadastros/locais/locais.md).
- O que acontece quando uma caixa muda de ambiente? [#17](#i17). Veja [Locais](cadastros/locais/locais.md).
- O que é a Etiqueta: código, imagem ou QR Code? [#22](#i22). Veja [Itens](estoque/itens/itens.md).
- Como editar, excluir ou desativar uma oficina? [#14](#i14). Veja [Cadastro de oficinas](oficinas/cadastro-oficinas/cadastro-oficinas.md).
- Qual é o prazo para desfazer no totem? [#1](#i1). Veja [Histórico](estoque/historico/historico.md).
- Quais medidas de segurança o login terá? [#26](#i26). Veja [Login](acesso/login/login.md).

## Quando uma issue muda uma regra

1. Registre a decisão na issue.
2. Atualize primeiro o [decisoes.md](decisoes.md#4-antes-de-mudar-qualquer-coisa). Confira o que está [decidido](decisoes.md#2-decidido-não-desfazer) e o que está [em aberto](decisoes.md#3-em-aberto-não-inventar).
3. Atualize o hub da funcionalidade.
4. Atualize a linha da issue nesta página.
5. Rode `python3 scripts/verificar_decisoes.py` e `python3 docs/_eval/score.py`.
