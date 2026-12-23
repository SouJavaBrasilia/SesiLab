# SesiLab · Auditoria do protótipo Penpot

## Situação depois das correções (23/12/2026)

As correções foram aplicadas no arquivo **web** do Penpot e no modelo do banco. O arquivo agora tem 275 telas, 58 janelas e 129 flows com nome próprio. As tabelas mais abaixo descrevem o estado **antes** das correções.

Conferido no arquivo final:

- nenhuma tela fora dos flows, nenhum link quebrado e nenhuma tela sobreposta no canvas;
- nenhuma tela do Controlador leva a uma tela do Administrador;
- nenhum texto menor que 11 px e nenhuma área de toque menor que 43 px;
- 0 erros no validador do Penpot.

Para voltar atrás, use a versão "2026-12-23 · Antes das correções da auditoria" no histórico do Penpot.

### Decisões que o produto precisa confirmar

As telas e o banco já seguem a coluna "Adotado". Se a resposta for outra, os dois mudam.

| ID | Pergunta | Adotado |
|---|---|---|
| C05 | Um agendamento tem uma ou várias turmas? | Uma turma |
| C04 | O estoque mínimo vale por item, ambiente ou local? | Por item, comparado com o saldo total |
| C06 | As sobras voltam ao estoque? | Não voltam |
| C13 | Existe um terceiro perfil, Usuário? | Não; só Administrador e Controlador |
| C12 | A tela Caixas de oficina continua (#17)? | Continua |
| C02 | Quem trata as pendências da importação? | O Administrador |
| C11 | Categoria e ícone do local são obrigatórios? | Sim |
| L13 | O calendário da semana existe no mobile? | Não; o mobile tem Dia e Lista |
| L17 | Fornecedor tem campo próprio na entrada? | Não; fica em Observação |
| novo | Como a conferência trata uma peça de patrimônio que não foi encontrada? | Sem regra; a tela só conta quantidades |

### Não foi feito

Da L16: kits e reserva, retorno de sobras, participantes por oficina e importação de agendamentos. Dependem de prioridade do produto. "Desativar local" e "Acesso livre ou restrito" foram criados.

## Auditoria original

23/12/2026 · arquivo **web**, 250 telas atuais · leitura feita antes das correções.

**92 achados:** 31 de impacto alto, 55 médio e 6 baixo.

| Área | Alta | Média | Baixa | Total |
|---|---|---|---|---|
| 1. Conflitos de regra e permissão | 6 | 7 | 1 | 14 |
| 2. Conflitos nos dados de exemplo | 8 | 18 | 2 | 28 |
| 3. Navegação quebrada | 5 | 7 | 0 | 12 |
| 4. Lacunas | 5 | 11 | 1 | 17 |
| 5. Duplicações e padrões diferentes | 3 | 5 | 1 | 9 |
| 6. Leitura e acessibilidade | 1 | 3 | 0 | 4 |
| 7. Modelo do banco de dados (feito por mim) | 3 | 4 | 1 | 8 |

Origem: 31 em telas que o assistente criou ou editou (incluindo o modelo do banco), 54 já existiam, 7 dependem de decisão do produto.

Fontes: arquivo do Penpot, issue #1, `docs/HISTORIA-DE-USUARIO.md`, resumo da reunião de 10/12 e issues #17 a #22.

**O que esta auditoria não cobre:** leitor de tela e navegação por teclado, o Kanban e o Notion, e uma nova revisão visual de cada tela. As contagens vêm da leitura automática do arquivo; as contradições de conteúdo foram conferidas uma a uma, mas pode haver outras.

## 1. Conflitos de regra e permissão

| ID | Impacto | Onde | Achado | Correção sugerida | Origem |
|---|---|---|---|---|---|
| C01 | Alta | T10, T12, T20 | O Controlador recebe links para telas só do Administrador: "Ver na auditoria" e "Ver histórico do agendamento" (T54), "Ver associação do dispositivo" (T63), "Importar planilhas" e "Carga inicial das planilhas" (T62). | Esconder do Controlador ou abrir uma versão permitida a ele. | tela minha |
| C02 | Alta | T62 × HU03 | T62 diz que o Controlador trata as pendências e até o nomeia responsável, mas o menu dele não tem Importação e a HU03 não a libera. | Decidir quem trata pendências e ajustar menu ou textos. | já existia |
| C03 | Alta | T40, T10 | Turma Ipê está Inativa, mas a lista oferece "Agendar" e o calendário a mostra agendada em 27/11. A HU14 proíbe agendar turma inativa. | Tirar "Agendar" da linha inativa e trocar a turma no calendário. | tela minha |
| C04 | Alta | T22, T20, T52, T32 | O mesmo estoque mínimo é comparado com três coisas: o total (T20), o local (T22, T52) e o ambiente (T32). A Cola aparece OK em T20 e abaixo do mínimo em T52. | Definir uma regra única: por item, por ambiente ou por local. | decisão |
| C05 | Alta | T11 × HU21, P8 | T11 permite várias turmas; HU21 e P8 dizem uma. Com duas, o consumo não pode ser atribuído a uma delas. | Decisão do produto. | decisão |
| C06 | Alta | T01, T12 × reunião 10/12 | As telas dizem que sobras não voltam; a reunião pediu registrar o que retornou. | Decisão do produto. | decisão |
| C07 | Média | T32 × HU19 | A HU19 pede Ajuste ou Baixa e motivos perda, avaria, vencimento e uso interno. A tela tem quatro tipos (inclui "Saída"), não tem "uso interno" e repete a razão em Tipo e em Motivo. | Tipo = Ajuste ou Baixa; Motivo = lista fechada; Observação = texto livre. | já existia |
| C08 | Média | T40 · 05 | A tela usa o status CONFIRMADO, que não existe (Agendado, Liberado, Encerrado, Cancelado), e mostra LIBERADO para uma data futura. | Trocar os dois para Agendado. | já existia |
| C09 | Média | T40 · 05 | A inativação está "bloqueada", mas o botão "Inativar turma" continua ativo e volta à lista. | Desabilitar o botão. | já existia |
| C10 | Média | T21 × T61 | Categoria é opcional em Novo item e obrigatória em Campos do item. A HU11 diz que o item nem tem categoria. | Escolher uma regra. | tela minha |
| C11 | Média | T23 × HU09 | Categoria e ícone são obrigatórios na tela; a HU09 ainda marca "a confirmar". | Confirmar com o produto. | decisão |
| C12 | Média | Caixas × #17 | A issue #17 pede remover a tela; HU13 e P14 pedem mantê-la. | Decisão do produto. | decisão |
| C13 | Média | Reunião × P2 | A reunião cita um terceiro perfil, Usuário, que consulta e retira. Nenhuma tela o prevê. | Decisão do produto. | decisão |
| C14 | Baixa | 00 × HU01 | A HU01 define a mensagem "Usuário ou senha inválidos"; a tela diz "incorretos" e fala em conta inativa. | Usar o texto da HU01. | já existia |

## 2. Conflitos nos dados de exemplo

| ID | Impacto | Onde | Achado | Correção sugerida | Origem |
|---|---|---|---|---|---|
| D01 | Alta | T10, T11, T14 × T41 | Light Play exige 12 colas e 20 LEDs na agenda e nos alertas, mas o cadastro da oficina mostra "Sem materiais". | Cadastrar os materiais em Light Play. | já existia |
| D02 | Alta | T01, T12, T50 × T41 | Robô Treme-Treme prevê Motor 3 V e LED, mas o consumo registrado é cola e fio. | Alinhar lista prevista e consumo. | já existia |
| D03 | Alta | T41 × T20 | Motor 3 V é material de oficina, mas não existe no catálogo: eu o troquei por Multímetro digital em T20 e T22 para resolver outro conflito. | Incluir Motor 3 V como consumível no catálogo. | tela minha |
| D04 | Alta | T20, T30, T34, T54, Início | A mesma entrada de 10 colas em M01 tem duas datas (24/11 e 25/11) e dois autores (Ana e Maria). No Início, a entrada de 10:12 é de Papel A4. | Fixar uma linha do tempo única. | já existia |
| D05 | Alta | T13 | O bloqueio das 14:12 mostra 10 disponíveis, mas a retirada das 14:09 já tinha deixado 8. T01 usa 14:12 tanto para a retirada quanto para o bloqueio. | Bloqueio primeiro, retirada depois. | tela minha |
| D06 | Alta | T13 × T50, T12 | O fio sai às 14:21 em T13 e às 14:08 em T50. T13 mostra uma retirada desfeita; T50 diz "Nenhuma retirada desfeita". | Usar os mesmos eventos. | tela minha |
| D07 | Alta | T51 | Os números não fecham: 4×13,5 + 3×20 + 2×8 = 130 itens, o cartão diz 78 e as barras somam 88. A média seria 14,4, não 8,7. | Recalcular a tela. | tela minha |
| D08 | Alta | T60 | Maria Silva é Administradora no cabeçalho e Controladora na lista. Ana Paula é ana.costa e Administradora na lista, ana.paula e Controladora na edição. João Mendes também muda de perfil. | Uma ficha por pessoa. | já existia |
| D09 | Média | T60 | Os cartões não mudam depois de cadastrar nem de inativar (12, 11 e 1 sempre). Outra lista mostra "5 usuários". | Atualizar os totais em cada estado. | já existia |
| D10 | Média | T31 × T54 | A transferência das 11:20 é MV-2026-1025 em T31 e MV-2026-1024 em T54. | Usar 1024. | tela minha |
| D11 | Média | T31 × T01 | Depois da transferência M02 teria 14 colas, mas T01 mostra 10 no mesmo dia à tarde. | Ajustar os saldos do dia. | já existia |
| D12 | Média | T20 × T22 × T52 | Lotes da cola: M01 tem 2 lotes em T20 e nenhum em T22; M02 não tem lote em T20 e tem 1 em T52. | Uma ficha de lotes por item. | já existia |
| D13 | Média | T22 × T14, T32, T52 | O Álcool 70% vencido fica em M01 (03/2026) em T22 e em BG07 (10/2026) nas outras telas. | Tirar o álcool de M01. | já existia |
| D14 | Média | T20 × T22 × T52 | Proveta: 6 no total em T20, mas 2 em M01 mais 6 em B05. Luva: 2 caixas no total, porém 2 em MS04 e 2 em M01. Papel A4: 12 em 2 locais, mas aparece em M01, M02 e E03. | Saldos que somem o total. | já existia |
| D15 | Média | T10, T11 | O agendamento é criado com 6º B e 7º A; a confirmação, o detalhe e a agenda mostram só 6º B. O erro diz que 7º A conflita consigo mesma. | Usar uma turma só no exemplo ou mostrar as duas. | tela minha |
| D16 | Média | T11 × T10 | A mesma falta de cola é "disponível 10" ao salvar e "disponível 8" no detalhe. | Usar o mesmo saldo. | tela minha |
| D17 | Média | T10 · Calendário | Há uma realização com falta de material; o cartão da lista diz 2. T41 e T40 citam Turma Aurora em 27/11, e o calendário mostra Ipê. | Alinhar as agendas. | tela minha |
| D18 | Média | T40 × T10 | T40 diz "3 turmas cadastradas", mas a agenda usa outras seis. "Turma Sabiá" não é encontrada na busca e está no calendário. | Completar a lista de turmas. | tela minha |
| D19 | Média | T12, T10 × T40 | "Colégio Horizonte" (10 telas) e "Escola Horizonte" (6 telas). | Um nome só. | já existia |
| D20 | Média | T61 · Unidades | As unidades em uso somavam 1.264, o total de itens. Com as três que acrescentei, somam 1.328. | Zerar o uso das novas ou redistribuir. | tela minha |
| D21 | Média | T61, T62, T14 × Unidades | Resma (8 telas) e frasco (T14) são usados, mas não estão em Unidades. | Cadastrar as duas. | já existia |
| D22 | Média | T61 · Tipos × T23 | T61 tem 9 posições e 3 depósitos; pelos ambientes seriam 16 posições (Estoque Educativo) e 2 depósitos. | Corrigir a distribuição dos 115 locais. | já existia |
| D23 | Média | T52 × T62 | T52 mostra 1.373 posições; a importação gerou 1.359 entradas e ignorou 14. | Usar 1.359. | já existia |
| D24 | Média | Início × T63 | O Educativo tem "Tablet ED-01" no Início e "Totem ED-01" em T63. | Um nome só. | já existia |
| D25 | Média | Início × T23 | E03 aparece como Estoque Educativo; o prefixo E é do Educativo. | Trocar o ambiente. | já existia |
| D26 | Média | Início, T51 × T41 | Light Play acontece no Educativo, mas o cadastro só aceita um ambiente e diz Maker. | Alinhar, ou permitir vários ambientes. | já existia |
| D27 | Baixa | HU03 | "13 áreas" e "9 áreas disponíveis", mas os menus têm 12 e 8 desde a saída de Patrimônio (#18). | Trocar para 12 e 8. | já existia |
| D28 | Baixa | T22, T20 | Uma plaqueta (PAT-2026-018) vale para 8 unidades em 2 locais. | Uma plaqueta por peça. | já existia |

## 3. Navegação quebrada

| ID | Impacto | Onde | Achado | Correção sugerida | Origem |
|---|---|---|---|---|---|
| N01 | Alta | 111 telas desktop | O item "Turmas" do menu não abre nada em 111 de 129 telas. Já era assim em 84 de 96, e eu não percebi. No mobile também não abre. | Ligar à lista de turmas. | já existia |
| N02 | Alta | 12 telas do Controlador | "Visão geral" leva ao início do Administrador. | Levar ao painel do Início. | já existia |
| N03 | Alta | 00 | O login sempre entra como Administrador. O início do Controlador só abre pelo flow dele. | Dar um caminho para cada perfil. | já existia |
| N04 | Alta | Menu Movimentações | "Movimentações" e "Histórico" abrem a mesma tela (T34), que não tem botão para nova entrada, transferência ou baixa. | Criar a página Movimentações ou pôr os três botões em T34. | já existia |
| N05 | Alta | T61 · mobile | As abas de Unidades no mobile não abrem Categorias, Tipos nem Ícones: 13 telas que criei só abrem pelos flows. | Ligar as abas. | tela minha |
| N06 | Média | T61 · Ambientes | "Inativar" ambiente abre Unidades, e "Editar" não abre nada. | Criar os estados e ligar. | já existia |
| N07 | Média | 8 telas | "Oficinas e agenda" abre o seletor de ambiente de uma oficina, em vez da agenda. | Ligar à agenda. | já existia |
| N08 | Média | T23 | A tela do Controlador mostra o menu completo do Administrador. | Trocar o menu. | já existia |
| N09 | Média | T20 | "Ver" em Proveta e Multímetro abre o detalhe da Cola bastão. | Abrir Detalhe do patrimônio. | tela minha |
| N10 | Média | HU12 | Salvar "Câmera fotográfica" abre o detalhe do Multímetro. | Criar "Patrimônio salvo". | tela minha |
| N11 | Média | T23, T40 · mobile | "Editar" abre o formulário de criação. | Criar a edição mobile. | tela minha |
| N12 | Média | 22 telas | 23 botões diferentes sem destino: exportar, imprimir, baixar, "Salvar unidade", "Associar dispositivo", período anterior e próximo. | Ligar a um estado de sucesso. | já existia |

## 4. Lacunas

| ID | Impacto | Onde | Achado | Correção sugerida | Origem |
|---|---|---|---|---|---|
| L01 | Alta | T30, T31, T32 | Baixa patrimonial e transferência exigem a plaqueta, mas nenhum formulário tem esse campo. A entrada também não pede. | Campo "Nº de patrimônio" quando o item for patrimônio. | já existia |
| L02 | Alta | Inventário | O item mostra "Último inventário", mas não existe tela para registrar uma conferência. | Criar Inventário por local. | tela minha |
| L03 | Alta | T60 · mobile | Não há edição de usuário nem redefinição de acesso no mobile. | Criar as duas telas. | já existia |
| L04 | Alta | T63 × HU16 | Faltam edição, inativação, nome repetido e sucesso. Lista e formulário dividem a mesma tela. | Separar lista e formulário e criar os estados. | já existia |
| L05 | Alta | T61 · Ambientes | Faltam edição, inativação e sucesso; não há listagem mobile. | Seguir o padrão das categorias. | já existia |
| L06 | Média | T61 | Unidades não tem edição, inativação, nome repetido nem sucesso. O aviso de nome repetido só existe em Categorias de local. | Completar os estados. | tela minha |
| L07 | Média | T22 × HU10 | O mapa pede locais agrupados por tipo dentro do ambiente; a tela só lista ambientes. O local vazio não existe no mobile e usa outro texto. | Adicionar o nível Tipo e usar "Nenhum item neste local". | já existia |
| L08 | Média | T34 × HU20 | Não dá para abrir uma movimentação. Motivo, observação e estorno não aparecem. | Criar o detalhe da movimentação. | já existia |
| L09 | Média | T30 × HU17 | Falta o erro de quantidade zero ou negativa, e não há erro no mobile. | Criar os estados. | já existia |
| L10 | Média | T32 | Observação só existe no Ajuste que criei; falta na Baixa. Não há tela de Saída nem de Baixa patrimonial. | Mesmos campos em todos os tipos. | tela minha |
| L11 | Média | T01 | Falta busca sem resultado, perda de conexão e formulário encerrado durante o uso. | Criar os estados. | já existia |
| L12 | Média | T12 | Encerrar bloqueia o tablet sem pedir confirmação. | Adicionar confirmação. | já existia |
| L13 | Média | T10 | O calendário da semana só existe no desktop. | Decidir se o mobile fica só com o dia. | tela minha |
| L14 | Média | Caixas | Não há detalhe da caixa com total por depósito (HU13), nem baixa. "Registrar entrada" abre o formulário da cola. | Criar o detalhe e a entrada de caixa. | já existia |
| L15 | Média | HU11, HU12 | Item duplicado só existe no mobile; item salvo só no desktop. | Criar os pares. | já existia |
| L16 | Média | Reunião 10/12 | Sem tela: kits e reserva, retorno de sobras, local restrito ou livre, desativar local, participantes por oficina, importar agendamentos. | Priorizar com o produto. | decisão |
| L17 | Baixa | T34 | O histórico mostra "Fornecedor", mas a entrada só o guarda em Observação. | Campo próprio, se for útil. | já existia |

## 5. Duplicações e padrões diferentes

| ID | Impacto | Onde | Achado | Correção sugerida | Origem |
|---|---|---|---|---|---|
| P01 | Alta | Página Cadastro de usuários | Suas 4 telas repetem as de T60 em Telas (textos 95% a 100% iguais). | Apagar a página ou arquivar. | já existia |
| P02 | Alta | T60 | Há dois desenhos de "Novo usuário" (um com Situação, outro com primeiro acesso) e dois resultados de cadastro. | Ficar com o de primeiro acesso. | já existia |
| P03 | Alta | T41 | Há duas gerações do formulário: uma usa "Nome *" e o cabeçalho "Controlador de estoque / CE"; a outra, "Nome da oficina *" e "Ana Souza / AS". | Refazer a geração antiga no padrão novo. | já existia |
| P04 | Média | 20 telas | Cabeçalho antigo, com o nome do perfil no lugar da pessoa, em T40, T41, T60 e HU03. | Padronizar. | já existia |
| P05 | Média | T10 | "Agenda · Semana" é a lista e "Calendário da semana" é a semana. | Renomear para "Agenda · Lista". | tela minha |
| P06 | Média | T63 | A mesma coisa tem três nomes: Totens (menu e HU16), Dispositivos (tela), tablet (textos). | Um termo só. | já existia |
| P07 | Média | T20 | O menu diz "Itens consumíveis" e a tela, "Catálogo de itens", que também tem patrimônio. | Renomear o menu. | já existia |
| P08 | Média | Migalhas | T34 diz Operação e fica em Estoque; T54 diz Administração e marca Histórico; T52 inventa Operação › Estoque; T41 alterna "Oficinas" e "Oficinas e agenda". | Seguir o menu. | já existia |
| P09 | Baixa | Notas HU03 | Duas notas com o mesmo texto. | Manter uma. | já existia |

## 6. Leitura e acessibilidade

| ID | Impacto | Onde | Achado | Correção sugerida | Origem |
|---|---|---|---|---|---|
| V01 | Alta | 26 telas | Recados de projeto aparecem como texto da interface, por exemplo "Lista + toast com a turma destacada" e "Nenhuma senha é exibida neste protótipo". | Mover para notas fora da tela. | já existia |
| V02 | Média | 97 telas mobile e tablet | 496 áreas de toque abaixo de 44 px. Todas as histórias pedem acessibilidade. | Aumentar links de lista e abas. | tela minha |
| V03 | Média | T11 | 66 textos de 9 e 10 px no cadastro rápido de turma; o mínimo do projeto é 11. | Refazer o bloco com os campos padrão. | já existia |
| V04 | Média | 00, T01, vários | Contraste abaixo do recomendado em cerca de 64 textos: cinza #64748B em fundo cinza, #A2A2A2 no login e o botão desabilitado (isento pela norma). | Escurecer os cinzas. | já existia |

## 7. Modelo do banco de dados (feito por mim)

| ID | Impacto | Onde | Achado | Correção sugerida | Origem |
|---|---|---|---|---|---|
| B01 | Alta | movimentacao | T32 pede "Quantidade contada", mas liguei o campo a `quantidade`, que guarda a diferença. | Coluna `quantidade_contada` ou saldo antes e depois. | tela minha |
| B02 | Alta | saldo × bem_patrimonial | O patrimônio é contado nas duas tabelas e pode divergir. | Patrimônio só em `bem_patrimonial`. | tela minha |
| B03 | Alta | saldo | A chave única inclui `lote_id`, que pode ser nulo. Na maioria dos bancos isso deixa criar linhas repetidas para item sem lote. | Lote obrigatório (com um lote "sem validade") ou índice próprio. | tela minha |
| B04 | Média | movimentacao | `motivo_baixa` não tem USO_INTERNO, pedido na HU19. | Acrescentar. | tela minha |
| B05 | Média | item | `ultimo_inventario` é uma data por item, mas a conferência é por local. | Mover para o local ou criar `inventario`. | tela minha |
| B06 | Média | agendamento | Nada garante que oficina, agendamento e dispositivo usem o mesmo ambiente, nem que só um esteja LIBERADO por ambiente. | Registrar as duas restrições no modelo. | tela minha |
| B07 | Média | local | Não tem `ativo`, e a reunião pediu desativar locais. | Acrescentar com a tela. | tela minha |
| B08 | Baixa | item | `etiqueta` não tem uso claro: a etiqueta das telas é do local. | Remover ou definir. | tela minha |
