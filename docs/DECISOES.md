# Decisões em vigor

Atualizado em 23/12/2026. **Leia este arquivo antes de mudar telas, banco ou documentação.**

As [histórias de usuário](HISTORIA-DE-USUARIO.md) são de 28/10/2026. As issues e a reunião de 10/12 são mais novas e mudaram várias regras. Quem usou só as histórias desfez decisões do time; este arquivo existe para isso não se repetir.

## 1. Qual fonte vale mais

Quando duas fontes discordam, vale a mais nova:

1. Issues de 19/12 em diante: #17, #18, #20, #21 e #22
2. [Reunião de 10/12/2026](Resumo%20da%20reuni%C3%A3o%20%E2%80%93%20Projeto%20SESILAB.md)
3. Issues de design de novembro: #10, #12, #13, #14 e #15
4. Issue #1, comentário de 14/10 (premissas P1 a P15 e telas T01 a T63)
5. Histórias de usuário, de 28/10

A issue #1 é mais antiga que as histórias, mas define as premissas que elas citam. Uma história só muda uma premissa quando diz isso.

Se nenhuma fonte responder, a regra está **em aberto**: pergunte ao time na issue e registre aqui. Não escolha sozinho.

## 2. Decidido: não desfazer

| Fonte | Decisão | Não fazer |
|---|---|---|
| #17 | Caixa é um **tipo de local**, em Locais e mapa, com Local, Tipo, Categoria e Resumo. Ela guarda itens como qualquer local. | Criar tela, menu ou tipo de item "Caixas de oficina" |
| #18 | Patrimônio é um **tipo de item**, no Catálogo de itens. | Criar tela ou menu próprio de Patrimônio |
| #20 | "Importar CSV" fica no catálogo e na transferência. Serve para cadastrar itens e transferir em massa. | Tirar o botão de uma das duas telas |
| #21 | A lista de categorias de item não tem estoque mínimo. | Voltar a coluna |
| #22 | Novo item tem Nome, Tipo, Validade ("Indefinida" se não perecível), Unidade, Descrição, Foto, Local, **Etiqueta**, Último inventário e Cód. Protheus. O saldo nasce só na entrada. | Tirar um desses campos |
| #1, P6 | Toda movimentação tem um usuário. Na retirada do totem, é **quem liberou o formulário**. | Deixar o usuário vazio |
| #1, §8 | O **Controlador** corrige as pendências da importação. O Administrador envia e confirma o lote. | Deixar as pendências só para o Administrador |
| #1, P8 | Um agendamento liberado por ambiente e nenhum horário sobreposto. | |
| #12 | Contato da turma é livre e opcional. | Exigir e-mail no banco |
| HU08 | A sigla da unidade é opcional. | Marcar com `*` |
| HU12 | O nº de patrimônio é opcional. | Exigir na entrada ou no banco |

## 3. Em aberto: não inventar

| Assunto | Fonte | Como está hoje |
|---|---|---|
| Categoria e ícone do local são obrigatórios? | #15 | Sem `*` na tela; aceitam vazio no banco |
| O ambiente do agendamento pode ser diferente do da oficina? | HU21 | Vem preenchido; o banco não bloqueia |
| Onde fica o estoque mínimo, depois da #21? | #1 P13, #21 | No item, comparado com o saldo total. **Suposição, não decisão** |
| O que acontece ao mudar uma caixa de ambiente? | #17 | Sem tela |
| O que é a "Etiqueta" do item: código, imagem ou QR Code? | #22 | Campo de texto opcional |
| Sobras voltam ao estoque depois da oficina? | #1 P9 diz que não; a reunião pede registrar o que voltou | A tela T12 ainda diz que não voltam |
| Perfil **Usuário**, que consulta e retira | Reunião, #3, README; #1 P2 diz que só há dois logins | Sem tela |
| Kits, reserva, modelos de oficina, participantes e agendamentos importados | Reunião | Sem tela |
| Retirada por QR Code | Reunião | Sem tela |
| Local de estoque ou de uso contínuo; item restrito ou livre | Reunião | Só o local tem "Acesso" livre ou restrito |
| Empréstimo e devolução de patrimônio | Reunião | Sem tela |
| Campos do item criados pelo Administrador | Reunião | A tela T61 só mostra campos fixos |
| Último inventário no detalhe do item e alerta de item sem conferência | Reunião | Só aparece em Novo item |
| Exportar os itens de um local | Reunião | Sem botão |
| Contato da turma só aceita e-mail na tela? | #12 | A tela pede e-mail; o banco aceita texto |

O Kanban não foi consultado nesta revisão. Se houver decisão lá, traga para cá.

## 4. Antes de mudar qualquer coisa

1. Leia todas as issues, abertas e fechadas, com os comentários:
   `gh issue list -R SouJavaBrasilia/SesiLab --state all --limit 200` e `gh issue view <n> --comments`.
2. Compare com as seções 2 e 3. Se algo mudou, atualize este arquivo primeiro.
3. No Penpot, edite só o arquivo **`web`** (`44a908ac-e72e-813b-8008-fe93705d8415`). Os links antigos das issues abrem o arquivo "antigo, não editar".
4. Salve uma versão no histórico do Penpot antes de editar.
5. Mude só o que a issue pede e cite o número dela.
6. Rode a verificação:
   `python3 scripts/verificar_decisoes.py` confere o banco e os documentos.
   `python3 scripts/verificar_decisoes.py web.penpot` confere também as telas, a partir do arquivo exportado do Penpot.

A verificação cobre só as regras da seção 2 que dá para conferir por texto. Ela não substitui a leitura das issues.

## 5. O que foi corrigido em 23/12/2026

Estas regras tinham sido desfeitas por quem seguiu documentos antigos ou decidiu sozinho uma questão em aberto:

- as telas de Caixas de oficina foram mantidas e ampliadas, contra a #17;
- a Etiqueta saiu do cadastro de item, contra a #22;
- o usuário ficou opcional na retirada, contra a #1;
- as pendências da importação ficaram só com o Administrador, contra a #1;
- sigla e nº de patrimônio viraram obrigatórios, contra a HU08 e a HU12;
- categoria, ícone e ambiente do agendamento foram travados no banco sem decisão do time.
