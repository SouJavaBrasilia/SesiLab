
# Issue #1 — Planejamento: consolidar escopo e fluxos do MVP
Estado: OPEN · atualizada 2026-10-14

## Objetivo
Consolidar o escopo do primeiro MVP de controle de estoque do SESI Lab.

## Atividades
- [ ] Revisar planilhas e levantamento existente
- [ ] Confirmar perfis de usuário comum, controlador e administrador
- [ ] Listar telas e fluxos prioritários
- [ ] Confirmar se QR Code/totem pertence ao primeiro MVP
- [ ] Documentar dúvidas para o SESI Lab

## Critérios de aceite
- [ ] Escopo documentado no repositório
- [ ] Funcionalidades do MVP e futuras identificadas

**Responsável:** a definir  
**Prazo:** a definir

## Comentário na #lsegala 2026-10-14

[2026_Materiais_Biomaker.xlsx](https://github.com/user-attachments/files/33461727/2026_Materiais_Biomaker.xlsx)
[2026_Materiais_Depósitos.xlsx](https://github.com/user-attachments/files/33461726/2026_Materiais_Depositos.xlsx)
[2026_Materiais_Educativo.xlsx](https://github.com/user-attachments/files/33461725/2026_Materiais_Educativo.xlsx)
[2026_Materiais_Estoque_Educativo.xlsx](https://github.com/user-attachments/files/33461729/2026_Materiais_Estoque_Educativo.xlsx)
[2026_Materiais_Maker.xlsx](https://github.com/user-attachments/files/33461728/2026_Materiais_Maker.xlsx)

## Comentário na #lsegala 2026-10-14

## 0. Premissas definidas pela área

| # | Definição | Impacto na proposta |
|---|---|---|
| P1 | Durante uma atividade, a turma retira informando **apenas item e quantidade**, **sem revisão/aprovação** | Não há fluxo de requisição/aprovação. A retirada é registrada na hora e baixa o saldo imediatamente |
| P2 | **Login só para Admin e Controlador de estoque** | Turma deixa de ser perfil de acesso e passa a ser um **cadastro** |
| P3 | No dia da oficina, **tudo que sair do estoque é atribuído à turma agendada** | Surge o conceito de **Agendamento de oficina**; toda retirada é vinculada a um agendamento |
| P4 | Campos trocados, valores vazios e variações de grafia são **erro humano** | Não serão tratados como regra de negócio; o sistema evita esses erros com campos obrigatórios, tipos numéricos e cadastros auxiliares (listas de seleção) |
| P5 | Campos sempre vazios ficam **reservados para uso futuro** | Mantidos no modelo como opcionais (Cód. Protheus, Referência, Data de Entrada, Link Etiqueta, Descrição dos itens) |
| P6 | Hoje não se sabe quem incluiu ou retirou; o sistema **deve passar a registrar** | Toda movimentação grava usuário responsável, data/hora e, quando houver, o agendamento/turma |
| P7 | Os **próprios participantes** lançam as retiradas; Admin/Controlador cadastram a agenda e **liberam o formulário** | Tela de agenda + ação "Liberar formulário" para admin e controlador; formulário de retirada sem login |
| P8 | **Não há duas turmas simultâneas** no mesmo ambiente | No máximo um agendamento em andamento por ambiente; o formulário identifica a turma automaticamente; o sistema impede agendamentos sobrepostos |
| P9 | **Sobras não voltam** ao estoque | Retirada = consumo definitivo; não há devolução de sobras ao encerrar |
| P10 | **Saldo insuficiente trava** a retirada; o controlador precisa **acompanhar estoque baixo** e itens **insuficientes para uma oficina** | Bloqueio no formulário + painel de alertas (estoque mínimo, zerados, previsão por oficina agendada, tentativas bloqueadas) |
| P11 | Notebook, câmera, ferramentas e similares **são patrimônio** e não saem do estoque | Novo tipo de item **PATRIMÔNIO**: fica cadastrado no seu local (para localização e inventário), mas **não aparece no formulário** e não tem baixa por consumo — só transferência ou baixa patrimonial pelo controlador |
| P12 | O formulário lista **somente itens do ambiente** da oficina | O formulário mostra apenas itens consumíveis com saldo em locais do ambiente do agendamento; depósitos e outros ambientes ficam de fora |
| P13 | Estoque mínimo **por categoria** | O mínimo é definido na Categoria do item e vale para cada item daquela categoria |
| P14 | Depósitos Guará/SAAN controlados **somente pela quantidade de caixas** | Cada caixa de oficina é um item do tipo **CAIXA DE OFICINA**, com saldo em caixas; o conteúdo não é cadastrado. Não aparece no formulário (depósito não é ambiente de oficina — P12) e só é movimentado pelo controlador |
| P15 | Controlar **validade** (ex.: reagentes do Biomaker), **sem ser obrigatória** | Campo "validade" opcional na entrada de material; o saldo é guardado por lote (com ou sem validade); alerta de vencimento no painel |

---

## 1. O que existe hoje

| Arquivo | Abas | Itens | Como está organizado |
|---|---|---|---|
| `2026_Materiais_Maker.xlsx` | 59 | ~680 | 1 aba `Etiquetas` + 1 aba **por armário/gaveta/carrinho** (M01…M14, MG01…MG22, MS01…MS15, MC01…MC05, MP01) + `Lista Geral` (vazia) |
| `2026_Materiais_Biomaker.xlsx` | 27 | ~220 | Idem: B01…B11, BG01…BG12, BC01…BC02 + `Lista Geral` (vazia) |
| `2026_Materiais_Educativo.xlsx` | 16 | ~112 | Idem: E01…E14 + `Lista Geral` (só cabeçalho) |
| `2026_Materiais_Estoque_Educativo.xlsx` | 1 | 335 | Lista única ("Estoque Educativo Experimento Lab"), localização = "Experimento 33…48" |
| `2026_Materiais_Depósitos.xlsx` | 1 | 26 | Caixas/maletas guardadas nos depósitos externos **Guará** e **SAAN** |

**Diagnóstico:** as planilhas são um *inventário fotográfico* (o que há em cada lugar), não um controle de estoque. Não há registro de entrada, saída, quem movimentou nem quando — exatamente o que o sistema passa a registrar (P6).

---

## 2. Ambientes e locais de armazenamento

Hierarquia **Ambiente → Tipo de local → Local (código)**:

| Ambiente | Prefixo | Tipos de local (código) | Qtd. locais |
|---|---|---|---|
| **Maker** | M | Armário `M01–M14`, Gaveta `MG01–MG22`, Armário Suspenso `MS01–MS16`, Carrinho `MC01–MC05`, Prateleira `MP01` | 58 |
| **Biomaker** | B | Armário `B01–B11`, Gaveta `BG01–BG12`, Carrinho `BC01–BC02` | 25 |
| **Educativo** | E | Armário `E01–E14` | 14 |
| **Estoque Educativo (Experimento Lab)** | — | Posição `Experimento 33–48` | 16 |
| **Depósito externo** | — | `Guará`, `SAAN` | 2 |

Os carrinhos são temáticos (Plotter de Corte, Eletrônica, Corte Laser, Impressão 3D, Oficinas, Impressão Resina) — funcionam como kits móveis.

### Etiquetas (cadastro do local)
A aba `Etiquetas` de cada arquivo é, na prática, o **cadastro de locais**:

| Campo | Tipo | Observação |
|---|---|---|
| Cód Armário | texto (chave) | `M01`, `BG05`, `E12`… |
| Ícone | seleção (cadastro auxiliar) | Pictograma da etiqueta física: "Máscara", "Chip", "Cata-vento", "Microscópio"… |
| Categoria | seleção (cadastro auxiliar) | EPIs, Eletrônica, Artesanato, Reagentes, Vidraria, Oficinas Educativas, Itinerante… |
| Exemplo Conteúdos | texto | Resumo do conteúdo para a etiqueta |
| Link Conteúdo | URL | Uso futuro (P5) |
| Obs | texto | ex.: "Chave no claviculário" |

---

## 3. Campos e tipos

Legenda de status: **Ativo** = usado hoje · **Futuro** = sempre vazio, reservado (P5).

### 3.1 Abas de armário (Maker / Biomaker / Educativo) — cabeçalho idêntico

| Coluna | Tipo no sistema | Obrigatório | Status | Observação |
|---|---|---|---|---|
| Armário | seleção → Local | sim | Ativo | Hoje repete o nome da aba |
| Qtd. | decimal ≥ 0 | sim | Ativo | Decimal para permitir frações (ex.: meio pacote) |
| Unidade | seleção → Unidade | sim | Ativo | Cadastro auxiliar (caixa, pacote, unidade, rolo, pote, kit, lata, bobina, placa, cm…) |
| Item | texto / seleção → Item | sim | Ativo | Nome do produto no catálogo |
| Cód. Protheus | texto | não | Futuro | Integração com o ERP Protheus |
| Descrição | texto | não | Ativo | Especificação, marca, conteúdo da embalagem, dimensões |
| Referência | texto | não | Futuro | |
| Obs.: | texto | não | Ativo | Estado do item ("aberto", "1 com defeito") |

### 3.2 Estoque Educativo (Experimento Lab)

| Coluna | Tipo no sistema | Obrigatório | Status |
|---|---|---|---|
| Localização | seleção → Local ("Experimento 33…48") | sim | Ativo |
| Qtd. Disponível | decimal ≥ 0 | sim | Ativo |
| Unidade | seleção → Unidade | sim | Ativo |
| Categoria | seleção → Categoria do item (Papelaria, Armarinho, Eletrônica, Materiais diversos, Supermercado, Laboratório) | sim | Ativo |
| Item | texto | sim | Ativo |
| Cod. Protheus | texto | não | Futuro |
| Especificação | texto | não | Ativo |
| Referência | texto | não | Futuro |
| Observação | texto | não | Futuro |

> Esta é a única planilha com **categoria do item**; nas demais a categoria está no local (aba Etiquetas). No sistema, a categoria passa a ser do **item**, e o local mantém a sua própria categoria para a etiqueta.

### 3.3 Depósitos externos

| Coluna | Tipo no sistema | Obrigatório | Status |
|---|---|---|---|
| Depósito | seleção → Local (Guará, SAAN) | sim | Ativo |
| Qtde. Caixas | inteiro ≥ 0 | sim | Ativo |
| Unidade | seleção → Unidade (caixa, maleta…) | sim | Ativo |
| Descrição | texto (nome do kit/oficina) | sim | Ativo |
| Descrição dos itens | texto | não | Futuro |
| Data Entrada | data | não | Futuro — passa a ser preenchida automaticamente pela movimentação de entrada |
| Link Etiqueta | URL | não | Futuro |
| Observação | texto | não | Futuro |

Aqui o "item" é uma **caixa de oficina**, não um material avulso. Por definição da área (P14), o sistema controla só a quantidade de caixas por depósito — o conteúdo não é cadastrado.

### 3.4 Campos novos (P6 — rastreabilidade)
Não existem nas planilhas e passam a ser gravados automaticamente em toda movimentação:

| Campo | Tipo | Origem |
|---|---|---|
| Registrado por | usuário (Admin/Controlador) | sessão logada; nas retiradas da turma, quem liberou o formulário |
| Data/hora | data-hora | automático |
| Tipo de movimentação | entrada, retirada, transferência, ajuste, baixa (+ estorno de lançamento errado) | tela usada |
| Agendamento / Turma | referência | agendamento liberado no ambiente no momento da retirada |
| Motivo | texto | obrigatório em ajuste e baixa |

---

## 4. Modelo de dados proposto

```
-- Cadastros auxiliares (evitam erros de grafia — P4)
Ambiente     (id, nome, tipo[interno|deposito_externo])
TipoLocal    (id, nome)                     -- Armário, Gaveta, Armário Suspenso, Carrinho, Prateleira, Posição, Depósito
CategoriaLocal, CategoriaItem (id, nome, estoque_minimo)   -- P13
Unidade (id, nome, sigla, permite_fracao), Icone

-- Estrutura
Local (codigo PK, ambiente_id, tipo_local_id, categoria_local_id, icone_id,
       resumo_conteudo, observacao, link_conteudo*, qr_code)
Item  (id, nome, categoria_item_id, unidade_id, descricao, tipo[CONSUMIVEL|PATRIMONIO|CAIXA_OFICINA],
       cod_protheus*, referencia*, foto, ativo)
Saldo (item_id, local_id, quantidade)            -- PATRIMONIO: peças no local, sem baixa por consumo; CAIXA_OFICINA: nº de caixas
Lote  (id, item_id, local_id, validade NULL, quantidade, data_entrada)  -- P15: validade opcional; Saldo = soma dos lotes

-- Turmas e oficinas (turma NÃO tem login — P2)
Turma        (id, nome, instituicao, responsavel_nome, contato, ativa)
Oficina      (id, nome, descricao, ambiente_id)      -- "Robô Treme-Treme", "Light Play"…
OficinaMaterial (oficina_id, item_id, qtd_prevista)  -- lista de materiais prevista por realização (P10)
Agendamento  (id, turma_id, oficina_id, data, hora_inicio, hora_fim, ambiente_id,
              status[AGENDADO|LIBERADO|ENCERRADO|CANCELADO],
              liberado_por, liberado_em, encerrado_por, encerrado_em)
              -- regra: sem sobreposição de horário no mesmo ambiente (P8)
              -- regra: no máximo 1 agendamento LIBERADO por ambiente
Dispositivo  (id, nome, ambiente_id, token)          -- tablet do ambiente onde o formulário roda
TentativaBloqueada (id, agendamento_id, item_id, qtd_solicitada, saldo_no_momento, data_hora)  -- P10

-- Movimentação (rastreabilidade — P6)
Movimentacao (id, tipo[ENTRADA|RETIRADA|TRANSFERENCIA|AJUSTE|BAIXA],
              item_id, local_origem, local_destino, quantidade, unidade_id,
              agendamento_id (obrigatório em RETIRADA de oficina), turma_id (derivado do agendamento),
              usuario_id (quem registrou), data_hora, motivo, observacao)

-- Uso futuro / fases seguintes
ItemEmbalagem (item_id, unidade_id, fator)            -- 1 pacote = 100 unidades
Inventario + InventarioItem (qtd_sistema, qtd_contada)

Usuario (id, nome, login, perfil[ADMIN|CONTROLADOR], ativo)
                                                      (* = campo reservado, P5)
```

Pontos-chave:
- **Catálogo único de itens** com saldo por local (hoje o mesmo material aparece em várias abas como linhas independentes).
- **Turma não é usuário**: é um cadastro ligado a um **Agendamento**. O consumo é contabilizado pelo agendamento → turma (P3).
- **Toda movimentação tem um usuário responsável** (P6). Nas retiradas feitas pelos participantes, o registro guarda a turma/agendamento e o usuário (admin ou controlador) que **liberou** o formulário.
- **Saldo nunca é editado diretamente**: só muda por movimentação; correções viram ajuste com motivo.
- **Saldo nunca fica negativo** (P10): a retirada é validada e gravada na mesma transação; se faltar saldo, nada é baixado e a tentativa é registrada em `TentativaBloqueada`.
- **Retirada é consumo definitivo** (P9): não existe devolução de sobras.

---

## 5. Perfis

| Perfil | Login | Pode |
|---|---|---|
| **Admin** | sim | Tudo do controlador + usuários, cadastros auxiliares (ambientes, tipos de local, categorias, unidades, ícones), dispositivos, importação das planilhas, auditoria |
| **Controlador de estoque** | sim | Itens, locais, turmas, oficinas (com lista de materiais), **agenda**, **liberar/encerrar formulário**; entradas, transferências, ajustes, baixas; **painel de alertas de estoque**; etiquetas; inventário; relatórios |
| **Turma (participantes)** | **não** | Usam apenas o **formulário de retirada** no tablet do ambiente, enquanto ele estiver liberado para o agendamento da turma, informando item e quantidade |

---

## 6. Telas sugeridas

### 6.1 Formulário de retirada da oficina (usado pelos participantes)
- **T01 Formulário de retirada** *(sem login — roda no tablet do ambiente)*
  - **Sem formulário liberado:** mostra "Nenhuma oficina liberada neste ambiente" e não aceita lançamentos.
  - **Com formulário liberado:** mostra no topo a turma, a oficina e o horário. Como há no máximo uma turma por ambiente (P8), o participante não precisa escolher nada.
  - Lista **somente itens consumíveis com saldo nos locais do ambiente** do agendamento (P12); patrimônios não aparecem (P11).
  - Busca do item por nome (e, na fase 2, leitura do QR do armário). A lista mostra **item + local** ("Cola bastão 40g — MG13"), o que ajuda o participante a achar o armário e permite baixar o saldo do local certo.
  - Campo quantidade + botão **Retirar**. Grava na hora, **sem revisão** (P1); a retirada é consumo definitivo (P9).
  - **Saldo insuficiente → trava** (P10): mensagem "Quantidade indisponível — procure o responsável pelo estoque". Nada é baixado e a tentativa fica registrada para o controlador.
  - Mostra a lista do que a turma já retirou. Permite **desfazer o último lançamento** por alguns minutos (erro de digitação); o estorno também fica registrado.
  - Só permite retirar: não dá acesso a cadastros, saldos detalhados nem relatórios.

> **Como o tablet sabe qual é o ambiente:** o admin cadastra o tablet uma única vez (T63 Dispositivos), vinculando-o ao ambiente. Depois disso, o tablet só exibe o formulário quando houver um agendamento liberado naquele ambiente.
> **Alternativa:** gerar um link/QR temporário do agendamento para os participantes usarem o próprio celular, válido apenas enquanto o formulário estiver liberado.

### 6.2 Agenda e liberação *(admin e controlador — P7)*
- **T10 Agenda de oficinas** — calendário (dia/semana) por ambiente, com o status de cada agendamento (agendado, liberado, encerrado, cancelado) e um indicador de **materiais insuficientes** quando a oficina tem lista de materiais (ver T14).
- **T11 Cadastro de agendamento** — turma, oficina, ambiente, data, hora de início e de fim. Impede horário sobreposto no mesmo ambiente (P8). Ao salvar, mostra um aviso se o saldo atual não cobre a lista de materiais da oficina (o agendamento não é impedido).
- **T12 Liberar / encerrar formulário** — botão **Liberar formulário** no agendamento do dia: o tablet do ambiente passa a aceitar retiradas dessa turma. **Encerrar** bloqueia o formulário e mostra o resumo do que a turma consumiu. Sugestão: encerramento automático no horário de fim + tolerância, caso alguém esqueça.
- **T13 Acompanhamento ao vivo** — durante a oficina, lista as retiradas em tempo real e as tentativas bloqueadas por falta de saldo, para o controlador agir na hora (repor, transferir de outro local).
- **T14 Painel de alertas de estoque** (P10):
  - itens consumíveis **abaixo do mínimo da sua categoria** e itens **zerados**, por ambiente/local;
  - **previsão para os próximos agendamentos** (ex.: próximos 7/15/30 dias): soma a lista de materiais das oficinas agendadas, por ordem de data, e compara com o saldo — mostra quais itens ficarão insuficientes e para qual agendamento;
  - **tentativas bloqueadas** recentes (item, turma, quantidade pedida × saldo);
  - **validade**: lotes vencidos e lotes que vencem nos próximos 30 dias (prazo configurável) — só para itens em que a validade foi informada (P15);
  - atalhos para lançar entrada ou transferência a partir do alerta.

### 6.3 Catálogo e estoque
- **T20 Catálogo de itens** — busca por nome/categoria/ambiente, saldo total e por local.
- **T21 Cadastro de item** — nome, categoria, unidade, descrição, tipo (consumível/patrimônio/caixa de oficina), foto; o estoque mínimo vem da categoria (P13); campo futuro nº de patrimônio para itens PATRIMÔNIO; campos futuros (Cód. Protheus, Referência) visíveis porém opcionais.
- **T22 Mapa de ambientes/locais** — árvore Ambiente → Local; abrir um local mostra o conteúdo (substitui as abas `M01`, `B05`…).
- **T23 Cadastro de local** — código, ambiente, tipo, categoria, ícone, resumo, observação; **gerar etiqueta com QR Code** (substitui a aba `Etiquetas`).

### 6.4 Movimentações *(controlador)*
- **T30 Entrada de material** — item, local, quantidade, unidade, **validade (opcional — P15)**, observação (Data de Entrada passa a ser automática). Cada entrada gera um lote.
- **T31 Transferência entre locais** — ex.: Depósito SAAN → Carrinho MC02.
- **T32 Ajuste / Baixa** — perda, avaria, vencimento, correção de contagem; motivo obrigatório.
- **T34 Histórico de movimentações** — filtros por item, local, turma, agendamento, usuário, tipo e período.

### 6.5 Turmas e oficinas *(controlador)*
- **T40 Cadastro de turmas** — nome, instituição, responsável, contato.
- **T41 Cadastro de oficinas** — nome, descrição, ambiente e **lista de materiais prevista** por realização (item + quantidade). É a base da previsão de insuficiência no T14. Pode começar vazia e ser preenchida aos poucos, usando o T51 (consumo médio real) como referência.

### 6.6 Relatórios
- **T50 Consumo por turma / por agendamento** — período, oficina, categoria; exporta Excel/PDF.
- **T51 Consumo por oficina** — média de material por realização (base para planejar compras).
- **T52 Posição de estoque** por ambiente/local (equivale à "Lista Geral" que hoje está vazia).
- **T53 Tentativas bloqueadas por período** — itens que mais faltaram nas oficinas.
- **T54 Auditoria** — quem registrou ou liberou cada movimentação (P6).

### 6.7 Administração *(admin)*
- **T60 Usuários** (admin/controlador).
- **T61 Cadastros auxiliares** — ambientes, tipos de local, categorias de local e de item (com **estoque mínimo** da categoria — P13), unidades, ícones.
- **T62 Importação das planilhas** — carga inicial (§8).
- **T63 Dispositivos** — cadastra os tablets e vincula cada um a um ambiente.

---

## 7. Fluxos principais

### F1 — Oficina com turma agendada
```
Admin/Controlador ─► T11 agenda (turma + oficina + ambiente + data/hora)
                     └─► sistema valida sobreposição no ambiente e avisa se faltará material
                       │   (dias antes)
Controlador ─► T14 painel mostra itens insuficientes para o agendamento ─► entrada / transferência
                       │   (no dia)
Admin/Controlador ─► T12 "Liberar formulário" ─► status LIBERADO ─► tablet do ambiente exibe T01
                       │
Participantes ─► T01: item + quantidade ─► "Retirar"
                 ├─ saldo suficiente ─► baixa na hora (sem revisão, consumo definitivo)
                 │                     movimentação RETIRADA: agendamento, turma,
                 │                     usuário que liberou, data/hora
                 └─ saldo insuficiente ─► TRAVA; nada é baixado; tentativa registrada
                                         ─► aparece no T13 (ao vivo) e no T14
                       │
Admin/Controlador ─► T12 "Encerrar" (ou automático no fim do horário + tolerância)
                 ─► formulário bloqueado ─► resumo do consumo da turma
```

### F2 — Retirada fora de oficina
Uso interno da equipe (montagem, manutenção): o controlador registra em T32/T31 como baixa ou transferência, com motivo. Não é atribuída a nenhuma turma.

### F3 — Entrada / reposição
Material chega → T30 entrada → saldo atualizado → registra quem incluiu e quando.

### F3a — Acompanhamento de estoque baixo
Controlador abre o T14 (ou recebe um aviso, na fase 2) → vê os itens abaixo do mínimo, zerados, insuficientes para os próximos agendamentos e as tentativas bloqueadas → resolve com entrada (compra) ou transferência entre locais (ex.: do depósito para o armário do ambiente da oficina).

### F4 — Inventário periódico *(fase 2)*
Controlador escolhe o local (ou lê o QR do armário) → conta → o sistema compara com o saldo → divergências viram ajustes com motivo.

### F5 — Caixas de oficina nos depósitos externos
As caixas (ex.: "Ativação Robô na Rodô") são itens do tipo CAIXA DE OFICINA, contadas em caixas (P14). O controlador registra entrada no depósito, transferência entre depósitos ou para um ambiente (quando a caixa vai ser usada) e o retorno ao depósito, sempre por transferência. O conteúdo da caixa não é controlado.

### F6 — Validade
Na entrada, o controlador pode informar a validade (opcional). Nas retiradas, o sistema baixa primeiro o lote que **vence antes** (lotes sem validade por último), sem o participante precisar escolher. Lotes vencidos aparecem no painel (T14) para o controlador dar baixa com motivo "vencimento".

---

## 8. Carga inicial das planilhas

Com as premissas P4 e P5, a importação fica simples:

1. **Cadastros auxiliares primeiro** (ambientes, tipos de local, categorias, unidades, ícones), definidos pelo admin.
2. **Locais** a partir das abas `Etiquetas` + Estoque Educativo (Experimento 33–48) + Depósitos.
3. **Itens e saldos** a partir das abas de cada local: cada linha vira item (se ainda não existir) + saldo naquele local, registrado como movimentação **ENTRADA — carga inicial**, usuário "importação", data da carga.
4. **Linhas com erro humano** (vazio em campo obrigatório, unidade fora do cadastro, quantidade não numérica) **não entram direto**: ficam numa lista de pendências na T62 para o controlador corrigir e confirmar.
5. **Campos sempre vazios** são importados para os campos reservados (ficam vazios até o uso futuro).

---

## 9. Entrega por fases

| Fase | Escopo |
|---|---|
| **MVP** | Login (admin/controlador), cadastros auxiliares, locais, itens, turmas, oficinas com lista de materiais, dispositivos, **agenda + liberar/encerrar formulário**, **formulário de retirada (T01) com trava por saldo**, entrada (com validade opcional), transferência, ajuste/baixa, caixas de oficina nos depósitos, histórico, **painel de alertas (T14)** com estoque mínimo, zerados, previsão por agendamento, tentativas bloqueadas e vencimentos, relatório de consumo por turma, importação inicial |
| **Fase 2** | Acompanhamento ao vivo (T13), avisos por e-mail/notificação, encerramento automático, etiquetas com QR Code e leitura de QR na T01, link/QR temporário para celular dos participantes, inventário |
| **Fase 3** | Integração Protheus (campos reservados), fator de embalagem (retirar unidades de um pacote) |

---

## 10. Pontos ainda a confirmar

1. **"Experimento 33–48" — onde ficam?**
   Na planilha `2026_Materiais_Estoque_Educativo.xlsx` a coluna *Localização* traz "Experimento 33", "Experimento 34"… até "Experimento 48" (335 itens de papelaria, armarinho, eletrônica etc.).
   Como o formulário só mostra itens do ambiente da oficina (P12), cada um desses locais precisa estar ligado a um ambiente (Maker, Biomaker, Educativo ou outro).
   **Pergunta:** o que são esses "Experimentos" (salas, estantes, prateleiras?) e a qual ambiente pertencem? Se não pertencem a nenhum ambiente de oficina, os itens deles nunca aparecerão no formulário — só o controlador poderá transferi-los para um armário do ambiente.

   **Status:** pendente — a área vai verificar com o time.

### Definições já tomadas nesta seção
- Depósitos: controle somente por caixas (P14).
- Validade: controlada, mas opcional (P15).


# Issue #2 — Infra: disponibilizar Penpot colaborativo
Estado: OPEN · atualizada 2026-10-20

## Objetivo
Disponibilizar ambiente compartilhado de prototipação.

## Atividades
- [x] Verificar ambiente e acesso ao Penpot
- [x] Criar espaço compartilhado de prototipação
- [x] Documentar instruções de acesso
- [x] Definir alternativa temporária caso necessário

## Critérios de aceite
- [x] Equipe consegue acessar o projeto
- [ ] Instruções documentadas

**Responsável:** a definir  
**Prazo:** a definir


# Issue #3 — Design: prototipar login, cadastro de ambiente e navegação por perfil
Estado: OPEN · atualizada 2026-11-04

## Objetivo
Prototipar acesso e navegação para os três perfis previstos.

## Atividades
- [ ] Criar tela de login
- [ ] Criar menu de usuário comum
- [ ] Criar menu do controlador de estoque
- [ ] Prever menu administrativo
- [ ] Considerar navegação acessível

## Critérios de aceite
- [ ] Fluxo navegável
- [ ] Menus coerentes com os papéis

**Responsável:** a definir  
**Prazo:** a definir

## Comentário na #abreuwilliam 2026-10-27

Criada a tela de Login no Penpot, e a tela de cadastro de ambientes
alterado arquivo md definindo que a ferramenta sera o penpot 
[link do commit] (https://github.com/SouJavaBrasilia/SesiLab/commit/b735bb4d2b100bd4ccc014894b4b3223fa25030f)
criado arquivo com todas as historias extraidas do notion criado pela mayara amorin
[link do commit] (https://github.com/SouJavaBrasilia/SesiLab/commit/603c5d2b0bbe1f3f3d2de481f817fec911dfd176)
[LInk do Notion](https://app.notion.com/p/40111302e68080c390a2cf76692bfe6f?v=40111302e680801cb113000c377bacac&p=40111302e68080739673fde1d61dc60e&pm=s)

# Issue #4 — Design: prototipar dashboard e listagem de estoque
Estado: OPEN · atualizada 2026-10-19

## Objetivo
Representar o resumo e a consulta do estoque.

## Atividades
- [ ] Criar resumo do estoque e alertas
- [ ] Mostrar movimentações recentes e atalhos
- [ ] Criar lista com filtros por nome, categoria, localização e armário
- [ ] Representar estados vazios e de erro

## Critérios de aceite
- [ ] Protótipo navegável
- [ ] Revisão interna realizada

**Responsável:** a definir  
**Prazo:** a definir


# Issue #5 — Design: prototipar cadastro e movimentações
Estado: OPEN · atualizada 2026-10-19

## Objetivo
Representar fluxos principais de operação do estoque.

## Atividades
- [ ] Criar cadastro de item
- [ ] Criar registro de entrada
- [ ] Criar retirada pelo usuário comum
- [ ] Criar saída pelo controlador
- [ ] Criar histórico
- [ ] Representar validações de quantidade e saldo

## Critérios de aceite
- [ ] Fluxos navegáveis
- [ ] Regras essenciais representadas

**Responsável:** a definir  
**Prazo:** a definir


# Issue #6 — Validação: revisar protótipo e apresentar ao SESI Lab
Estado: OPEN · atualizada 2026-12-22

## Objetivo
Validar os fluxos com o cliente antes de implementar o frontend.

## Atividades
- [ ] Revisar fluxos e acessibilidade
- [ ] Preparar roteiro de demonstração
- [ ] Apresentar ao SESI Lab
- [ ] Registrar feedback e pendências

## Critérios de aceite
- [ ] Feedback documentado
- [ ] Status da validação registrado

**Responsável:** a definir  
**Prazo:** a definir


# Issue #7 — Processo: organizar backlog e contribuições
Estado: OPEN · atualizada 2026-10-14

## Objetivo
Facilitar a colaboração e o acompanhamento das atividades.

## Atividades
- [ ] Definir convenção de issues e critérios de aceite
- [ ] Documentar fluxo de branches e PRs
- [ ] Organizar quadro de acompanhamento
- [ ] Definir registro de atividades e horas para certificação
- [ ] Vincular links de documentação e protótipo

## Critérios de aceite
- [ ] Instruções acessíveis
- [ ] Backlog priorizável

**Responsável:** a definir  
**Prazo:** a definir


# Issue #10 — Design: prototipar cadastro de usuários - HU02
Estado: OPEN · atualizada 2026-11-17

## Objetivo
Prototipar lista de usuários e formulário de cadastro de usuários.

## Atividades

 - [ ]  Criar tela de cadastro de usuários. 
 - [ ]  Criar tela com lista de usuários e respectivos perfis


Considerar navegação acessível
## Critérios de aceite
 - [ ] Campos: nome (obrigatório), login (obrigatório e único), perfil (obrigatório; Administrador ou Controlador de estoque) e situação (ativo/inativo).
 - [ ]  Não é permitido cadastrar dois usuários com o mesmo login.
 - [ ] Usuário inativo não consegue entrar (HU01).
 - [ ]  Usuário inativado continua aparecendo no histórico das movimentações que registrou.
 - [ ]  A lista de usuários permite buscar por nome e filtrar por perfil e situação.
 - [ ]  A responsividade deve estar contemplada.
 - [ ]  A acessibilidade deve estar contemplada.

Responsável: Waldemir
Prazo: a definir

## Comentário na #waldemirpaixao 2026-11-05

## STAR

**Situação:** Necesidade do cliente Sesi Lab de gerenciar melhor os seus usuários com os respectivos perfis.

**Tarefa:** Desenvolver protótipo de listar e cadastrar usuários que seja interativa e de alta fidelidade usando o penpot.

**Ação:** Pedir permissão para os administradores: 

- do notion para ter acesso as histórias dos usuários; -
- do github para o repositório;
- configurar a integração com o mcp do penpot.
- Criação de interatividade do protótipo
- Criação de telas de Cadastro de usuários
- Criação de telas de Lista de usuários
- Criação de telas de Editar e Ativar e reativar usuários
- Configuração do GitHub
- Participação em reuniões semanais

**Resultado:** foram criadas 14 telas no total contendo a de listagem,  cadastro, edição de usuários pois dentre elas temos a de mobile e desktop

## Comentário na #waldemirpaixao 2026-11-05

## Característiva do prtótipo

Fonte: AI - Git Hub Copilot
Configurei as interações de protótipo:

**Novo usuário e Editar** levam ao formulário correspondente.
**Voltar e Cancelar** retornam à lista.
**nativar e Reativar** abrem uma confirmação; os botões dessa confirmação a fecham.

O formulário copiado mostra um login duplicado, então Salvar permanece desabilitado, conforme o estado de validação da tela. A confirmação é apenas visual: não altera nem persiste a situação do usuário, e busca e filtros não executam filtragem real.

# Issue #12 — Design: Prototipar cadastro de turmas
Estado: OPEN · atualizada 2026-11-17

## HU14 — Cadastro de turmas

### ATIVIDADES

- [ ] Criar tela de cadastro de turmas.

### CRITÉRIOS DE NEGÓCIO

- [ ] Campos: nome (obrigatório), instituição, nome do responsável, contato e situação (ativa/inativa).
- [ ] Turma inativa não pode ser usada em novos agendamentos, mas continua no histórico.
- [ ] A lista permite buscar por nome e instituição.
- [ ] A responsividade deve estar contemplada.
- [ ] A acessibilidade deve estar contemplada.

### BDD

**Cenário: Cadastrar turma**

- Dado que sou Controlador
- Quando cadastro uma turma com nome, instituição e responsável
- Então a turma aparece na lista de turmas ativas

**Cenário: Inativar turma**

- Dado que a turma já tem consumo registrado
- Quando eu a inativo
- Então ela não aparece para novos agendamentos
- E o consumo dela continua no histórico


## Comentário na #kauankelvin7 2026-11-11

## STAR — HU14 | Cadastro de Turmas

**Situação:** Necessidade de criar uma forma de cadastrar e gerenciar as turmas do Sesi Lab, permitindo consultar as turmas e controlar quais estão ativas ou inativas.

**Tarefa:** Criar no Penpot o protótipo de cadastro e listagem de turmas, seguindo os requisitos da HU14 e o padrão visual que já estava sendo utilizado no projeto.

**Ação:** Consultei as histórias de usuário e o design system do projeto para entender os requisitos. Utilizei o Penpot com integração MCP para montar e organizar as telas, configurar as navegações e representar os cenários de cadastro e inativação de turmas.

Também revisei os componentes e fiz testes no protótipo para conferir as interações.

**Resultado:** Foram organizadas 31 telas e estados de interface para desktop e mobile, incluindo cadastro, listagem, busca, validação de campos e inativação de turmas. Os dois cenários BDD da HU14 também foram representados no protótipo.

**Protótipo:** (https://penpot.brunorozendo.dev/#/workspace?team-id=b409253d-7829-81c1-8008-cfb9ba11e947&file-id=b3dcdfd3-2f61-8141-8008-cfbffc3acefe&page-id=b3dcdfd3-2f61-8141-8008-cfbffc3aceff)

**Versão final:** `11/11/2026 · Issue #12 · HU14 · FINAL · CORREÇÃO CONTRASTE BORDAS FORMULÁRIO`

Deixei o protótipo preparado para revisão. Se puderem dar uma olhada e me passar um feedback, agradeço!

## Comentário na #kauankelvin7 2026-11-17

## STAR — HU14 | Cadastro de Turmas

**Situação:** Foi necessário criar um protótipo para o cadastro e gerenciamento de turmas do Sesi Lab. Após a primeira entrega, a equipe avaliou que havia muitas telas para essa etapa do projeto.

**Tarefa:** Simplificar o protótipo, deixando as telas mais objetivas e mantendo os requisitos da HU14.

**Ação:** Revisei as telas com base no feedback recebido e reduzi a apresentação para 3 telas desktop e 1 mobile. Também organizei melhor o espaçamento, ajustei a navegação e mantive os cenários de cadastro e inativação de turmas.

**Resultado:** O protótipo ficou mais simples e fácil de apresentar, sem perder os requisitos principais. As navegações foram verificadas e as telas dos outros participantes foram preservadas.

**Protótipo:** https://penpot.brunorozendo.dev/#/workspace?team-id=b409253d-7829-81c1-8008-cfb9ba11e947&file-id=b3dcdfd3-2f61-8141-8008-cfbffc3acefe&page-id=b3dcdfd3-2f61-8141-8008-cfbffc3aceff

**Versão:** `17-11-2026 · Issue #12 · HU14 · AJUSTE ALINHAMENTO`

Ajustes realizados conforme o feedback da equipe. Deixo para uma nova revisão.

# Issue #13 — Design: Prototipar cadastro de Itens Consumaveis e Patrimonial
Estado: OPEN · atualizada 2026-11-18

## HU11 E HU12 — Cadastro de Itens

### ATIVIDADES

- [ ] Criar tela de cadastro de Itens.

### CRITÉRIOS DE NEGÓCIO

- [ ] Campos: Devem abranger todos os campos de todas as tabelas, sendo os campos em comum como obrigatorio
- [ ]  corrigir o saldo de um item ou dar baixa por perda, avaria ou vencimento, sempre informando o motivo
- [ ] o saldo fique correto e toda correção tenha justificativa registrada
- [ ] O saldo nunca é editado diretamente: correção vira ajuste com motivo. A baixa tira material do estoque por perda, avaria ou vencimento. No patrimônio, é a baixa patrimonial (P11). Uso interno da equipe fora de oficina também é registrado aqui, sem turma (F2).
- [ ]
CRITÉRIOS DE NEGÓCIO
 Tipo da operação (obrigatório): Ajuste ou Baixa.
 Campos: item (obrigatório), local (obrigatório), quantidade (obrigatória), motivo (obrigatório) e observação (opcional) e demais campos de todas as tabelas.
 Motivos de baixa: perda, avaria, vencimento e uso interno da equipe. A lista de motivos pode ser ampliada pelo Administrador (a confirmar).
 O ajuste pode aumentar ou diminuir o saldo, conforme a opção definida na observação acima.
 A baixa só diminui o saldo e não pode passar do saldo do local. O saldo nunca fica negativo.
 A quantidade respeita a regra de fração da unidade (HU08).
 Sem motivo, a operação não é salva.
 Usuário e data/hora são gravados automaticamente.
 A responsividade deve estar contemplada.
 A acessibilidade deve estar contemplada.

### BDD
Cenário: Baixa por avaria

Dado que o item tem saldo 10 no local B07
Quando registro baixa de 2 com motivo "avaria"
Então o saldo no B07 passa a 8
E a baixa fica registrada com motivo, usuário e data/hora
Cenário: Sem motivo

Dado que estou registrando um ajuste
Quando salvo sem motivo
Então o sistema não salva e indica que o motivo é obrigatório
Cenário: Baixa maior que o saldo

Dado que o item tem saldo 3 no local
Quando tento dar baixa de 5
Então o sistema impede e mostra o saldo disponível

## Comentário na #abreuwilliam 2026-11-18


situação: Necessidade de criar protótipo da tela de cadastro de itens consumíveis e patrimonial
Tarefa: Desenvolver protótipo de tela de cadastro de itens consumável e patrimonial, utilizando o Penpot
Ação:Criação de interatividade do protótipo
criar tela de cadastro de itens consumável
criar tela de cadastro de itens patrimonial
resultado: foram criado 9 telas de cadastro de itens


# Issue #14 — Design: Prototipar Cadastro de Oficinas
Estado: OPEN · atualizada 2026-11-18

## HU15 — Cadastro de oficinas

### ATIVIDADES

- [ ] Criar tela de cadastro de oficinas

### DESCRIÇÃO

- **Como:** Controlador de estoque ou Administrador
- **Desejo:** cadastrar as oficinas com seu ambiente e a lista de materiais prevista por realização
- **Para que:** eu saiba quanto material cada oficina costuma usar e possa planejar a reposição

### DEFINIÇÃO DE NEGÓCIO

A oficina (ex.: "Robô Treme-Treme", "Light Play") acontece em um ambiente. A lista de materiais prevista (item + quantidade) é a base para avisar quando o estoque não cobre uma oficina agendada (P10). A lista pode começar vazia e ser preenchida aos poucos (T41).

### REFERÊNCIA

- P10; T41.

### PROTÓTIPOS / TELAS

- T41 — Cadastro de oficinas

### AS IS → TO BE

| Agora | Depois |
| --- | --- |
| Materiais das oficinas guardados em caixas sem lista ("Caixa organizadora com materiais da oficina Insetos Elétricos", E13) | Oficina cadastrada com lista de materiais prevista |

### CRITÉRIOS DE NEGÓCIO

- [ ] Campos:
- nome (obrigatório e único);
- descrição (opcional);
- ambiente (obrigatório, lista da HU04, só ambientes internos);
- lista de materiais prevista (opcional) — itens consumíveis (HU11) com quantidade por realização.
- [ ] A quantidade da lista respeita a regra de fração da unidade do item (HU08).
- [ ] O mesmo item não pode aparecer duas vezes na lista da mesma oficina.
- [ ] Patrimônio e caixa de oficina não entram na lista (não são consumidos — P11, P14).
- [ ] A responsividade deve estar contemplada.
- [ ] A acessibilidade deve estar contemplada.

### BDD

**Cenário: Cadastrar oficina com materiais**

- Dado que sou Controlador
- Quando cadastro a oficina "Robô Treme-Treme" no ambiente Maker com 2 itens na lista de materiais
- Então a oficina é salva com a lista prevista

**Cenário: Oficina sem lista**

- Dado que ainda não sei os materiais da oficina "Light Play"
- Quando cadastro a oficina sem lista de materiais
- Então ela é salva normalmente

**Cenário: Item repetido na lista**

- Dado que a oficina já tem "Motor 3v" na lista
- Quando tento adicionar "Motor 3v" de novo
- Então o sistema impede e sugere alterar a quantidade existente

## Comentário na #yuri-sl 2026-11-18

## STAR — HU15 | Cadastro de Oficinas

**Situação:** Necessidade de criar uma forma de cadastrar e gerenciar as oficinas do Sesi Lab, permitindo consultar as oficinas e controlar as situações de cada uma delas seguindo a especificação.

**Tarefa:** Criar no Penpot o protótipo de oficinas, seguindo os requisitos da HU15 e o padrão visual que já estava sendo utilizado no projeto.

**Ação:**  Usei as histórias de usuário e o design system já presentes no projeto do penpot como referência, em seguida, através da integração com o Penpot MCP através do VsCode, consegui estruturar a criação dos protótipos referentes das telas com suas devidas interações.

Também revisei os componentes e fiz testes no protótipo para conferir as interações.

**Resultado:** Foram criadas telas e estados de interface das telas referentes à oficina para desktop e mobile, incluindo interatividade em seus componentes.

**Versão final:** ` 11-11-2026 * Issue #14 * HU15 * Prototipação de cadastro de turmas

# Issue #15 — Design: Prototipar cadastro de locais
Estado: OPEN · atualizada 2026-11-23

## HU09 — Cadastro de locais

### DESCRIÇÃO

- **Como:** Controlador de estoque ou Administrador
- **Desejo:** cadastrar cada local de armazenamento (armário, gaveta, carrinho, prateleira, posição, depósito) com código, ambiente, tipo, categoria e ícone
- **Para que:** todo material tenha um endereço físico conhecido e a etiqueta do local seja padronizada

### DEFINIÇÃO DE NEGÓCIO

O local é o último nível da hierarquia Ambiente → Tipo de local → Local. Ele substitui a aba Etiquetas e o nome das abas (M01, BG05, E12…). Pela seção 2, são 115 locais: Maker 58, Biomaker 25, Educativo 14, Estoque Educativo 16 e Depósitos 2.

### REFERÊNCIA

- Seção 2 — Ambientes e locais / Etiquetas; T23; resposta 3 do produto.

### PROTÓTIPOS / TELAS

T23 — Cadastro de local — protótipo concluído (em revisão).

### AS IS → TO BE

| Agora | Depois |
| --- | --- |
| Local = nome da aba + linha na aba Etiquetas, em três arquivos | Cadastro único de locais |
| Estoque Educativo e Depósitos não têm aba Etiquetas | Todos os locais no mesmo cadastro |
| Etiqueta MS16 sem aba correspondente; aba Etiquetas fora de sincronia com as abas | O local existe uma vez só |

### CRITÉRIOS DE NEGÓCIO

- [ ] Campos:
- código (obrigatório e único — ex.: M01, BG05, E12, Experimento 33, Guará);
- ambiente (obrigatório, lista da HU04);
- tipo de local (obrigatório, lista da HU05);
- categoria (lista da HU06; obrigatoriedade a confirmar);
- ícone (lista da HU07; obrigatoriedade a confirmar);
- resumo do conteúdo (texto, opcional);
- observação (texto, opcional — ex.: "Chave no claviculário");
- link de conteúdo (opcional, reservado para uso futuro — P5).
- [ ] Não é permitido dois locais com o mesmo código.
- [ ] A lista de locais permite filtrar por ambiente, tipo e categoria.
- [ ] A responsividade deve estar contemplada.
- [ ] A acessibilidade deve estar contemplada.

### BDD

**Cenário: Cadastrar gaveta**

- Dado que existem o ambiente "Maker" e o tipo "Gaveta"
- Quando cadastro o local "MG02" no ambiente Maker, tipo Gaveta, categoria Eletrônica
- Então o local passa a aparecer no mapa de ambientes (HU10)

**Cenário: Código repetido**

- Dado que já existe o local "M01"
- Quando tento cadastrar outro local "M01"
- Então o sistema impede e informa que o código já existe

**Cenário: Campo obrigatório**

- Dado que estou cadastrando um local
- Quando salvo sem informar o ambiente
- Então o sistema não salva e indica que o ambiente é obrigatório

## Comentário na #amandavieiraesilva 2026-11-23

**Situação:** Necessidade do cliente Sesi Lab de centralizar o cadastro e a consulta dos 115 locais físicos de armazenamento (armários, gavetas, prateleiras, depósitos, etc.), substituindo o controle fragmentado por abas de etiquetas e garantindo endereços padronizados no estoque.

**Tarefa:** Desenvolver o protótipo da tela de cadastro e listagem de locais (HU09 · T23) de alta fidelidade e responsivo no Penpot, mantendo a identidade visual do sistema.

**Ação:** 
- Analisar os requisitos de negócio e cenários BDD da HU09 no Notion/repositório;
- Configurar a integração com o MCP do Penpot no VS Code (Codex) e consultar as telas existentes para manter o padrão de componentes e layout sem alterar o trabalho da equipe;
- Estruturar os campos obrigatórios (`Código`, `Ambiente` e `Tipo de local`), os campos com obrigatoriedade a confirmar (`Categoria` e `Ícone`) e os campos opcionais (`Resumo do conteúdo`, `Observações` e `Link de conteúdo`), além dos filtros e da validação visual de código único.

**Resultado:** Foram criadas 02 telas independentes na página "Telas" do Penpot (`HU09 · T23 · Cadastro de locais · Desktop (v2)` e `HU09 · T23 · Cadastro de locais · Mobile`), contemplando o formulário completo, a listagem filtrável de locais cadastrados, o alerta de código duplicado e a responsividade para desktop e dispositivos móveis.

### ATIVIDADES

- [x] Criar tela de cadastro de locais.

### Protótipo concluído — HU09 · T23 (Cadastro de locais)

O protótipo da tela **T23 — Cadastro de locais** foi criado no Penpot (página **Telas**), seguindo o padrão visual do sistema SESI Lab:

- **Quadros criados:**
  - `HU09 · T23 · Cadastro de locais · Desktop (v2)`
  - `HU09 · T23 · Cadastro de locais · Mobile`
- **Link do Penpot:** https://penpot.brunorozendo.dev/?screen=viewer&file-id=b3dcdfd3-2f61-8141-8008-cfbffc3acefe&page-id=b3dcdfd3-2f61-8141-8008-cfbffc3aceff&section=interactions&index=0&share-id=7999b323-f41d-4b21-ab7d-78a39db2aab0

#### O que foi contemplado:
- Formulário com os campos obrigatórios (`Código *`, `Ambiente *`, `Tipo de local *`), os campos `Categoria` e `Ícone`, e os campos opcionais (`Resumo do conteúdo`, `Observações` e `Link de conteúdo` reservado para uso futuro).
- Listagem de locais cadastrados com busca por código/conteúdo, filtros por **Ambiente**, **Tipo** e **Categoria**, botão de limpar filtros e paginação.
- Responsividade contemplada com a versão **Mobile** e exemplo de validação visual para código duplicado (`Código já cadastrado`).

#### Ponto para alinhamento com o produto:
- Conforme os critérios de negócio, os campos **Categoria** (HU06) e **Ícone** (HU07) foram mantidos neutros no protótipo aguardando confirmação se serão obrigatórios ou opcionais.


# Issue #17 — Design: Ajustar Caixas de Oficina
Estado: OPEN · atualizada 2026-12-19

##  AJustar caixas de Oficinas 

### ATIVIDADES

- [ ] Remover a tela de Caixas de Oficina, Caixas vai pertencer a Locais e mapa

### DESCRIÇÃO

- **Como:** Controlador de estoque ou Administrador
- **Desejo:**  Remover a tela caixas de Oficina, as caixas ira permentecer a Tipo igualmente Ex: Armário
- **Para que:** Caixas e utlizado para armazenar itens 


| Agora 
Existe uma tela de cadastro de Caixas de Oficina

| Depois 
Não ira existir a tela de Cadastro de Caixas de Oficina, ira pertencer a locais e mapa

### CRITÉRIOS DE NEGÓCIO

- [ ] Campos:
- Local
- Tipo
- Categoria
- resumo



# Issue #18 — Design: Remover a tela Patrimônio
Estado: OPEN · atualizada 2026-12-22

## — Remover a tela Patrimônio

### ATIVIDADES

- [x] Remover a tela de Patrimônio, patrimonio pertence a um tipo de Item

### DESCRIÇÃO
somente remover a tela Patrimônio, pois na tela catálogo de itens, Patriminio ja pertence como um tipo de Item


<img width="876" height="601" alt="image" src="https://github.com/user-attachments/assets/ed1e0150-6aef-4a7f-ab71-4da22fff5a1a" />




## Comentário na #annestefanie 2026-12-22

# Issue #18 (Remoção da tela de Patrimônio)

## Situação (S)

No Penpot, o menu ainda tinha "Patrimônio" como uma tela separada. Mas, como definido na issue, patrimônio deve ser tratado como tipo de item no catálogo, e não como uma tela própria.

## Tarefa (T)

Remover a tela/menu de Patrimônio do protótipo.

## Ação (A)

- Removi o item "Patrimônio" do menu lateral nas páginas Telas, Componentes e Cadastro de usuários (108 lugares no total).
- Ajustei o espaçamento do menu nesses lugares para os itens abaixo subirem e não ficar um espaço vazio.
- Atualizei o texto nas telas HU03 · Administrador · Desktop e HU03 · Controlador de estoque · Desktop:
  - Antes: Operação: visão geral, locais e mapa, itens consumíveis, patrimônio, caixas de oficina, turmas e oficinas.
  - Depois: Operação: visão geral, locais e mapa, itens consumíveis, caixas de oficina, turmas e oficinas.
- Removi as 8 telas do fluxo HU12:
  - HU12 · Cadastro de item patrimonial · Maker / Biomaker · Desktop
  - HU12 · Cadastro de item patrimonial · Maker / Biomaker · Mobile
  - HU12 · Cadastro de item patrimonial · Estoque Educativo · Desktop
  - HU12 · Cadastro de item patrimonial · Estoque Educativo · Mobile
  - [Substituído] HU12 · Cadastro de item patrimonial · Depósito · Desktop
  - [Substituído] HU12 · Cadastro de item patrimonial · Depósito · Mobile
  - HU12 · Item patrimonial · Salvo · Desktop
  - HU12 · Item patrimonial · Possível duplicidade · Mobile

## Resultado (R)

- O menu não mostra mais a opção "Patrimônio".
- As telas HU12 de cadastro de patrimônio foram removidas do protótipo.
- O texto do HU03 (Administrador e Controlador) foi atualizado, sem citar "patrimônio" como área do menu.

# Issue #19 — Design:T20 Ajustar Tela Catálogo de Itens.Desktop E T20.Expotação.Desktop
Estado: CLOSED · atualizada 2026-12-19

## HU15 — AJustar a Tela de catálogo de itens

### ATIVIDADES

- [ ] Adionar Botão de Importar CSV.filtrados na tela de catalogo de Itens, e na tela de tranferencia de Item
- [ ] A tela de tranferencia de item encontra navegando em Novo Item -> tranferir

### DESCRIÇÃO

O sistema irá conter tanto botão para Exportar quanto para Importar dados, o intuito que ao importar o usuário possa cadastrar novos itens e realizar tranferencia de Local ou Ambiente





# Issue #20 — Design: Ajustar A Tela  Catálogo de Itens  E Tranferência de Item
Estado: OPEN · atualizada 2026-12-19

## HU15 — AJustar a Tela de catálogo de itens

### ATIVIDADES
  Ajustar A Tela T20 . Catálogo de Itens.Desktop E T20.Expotação.Desktop
- [ ] Adionar Botão de Importar CSV.filtrados na tela de catalogo de Itens, e na tela de tranferência de Item
- [ ] A tela de tranferencia de item encontra navegando em Novo Item -> tranferir

### DESCRIÇÃO

O sistema irá conter tanto botão para Exportar quanto para Importar dados, o intuito que ao importar o usuário possa cadastrar novos itens e realizar tranferencia de Local ou Ambiente





# Issue #21 — Design: Ajustar Tela Cadastro Auxiliares - Categoria de Item
Estado: OPEN · atualizada 2026-12-19

##  Ajustar Tela Cadastro Auxiliares - Categoria de Item

### ATIVIDADES

- [ ] Remover a coluna estoque mínimo na tela cadastro auxiliares na Aba Categorias de itens

### DESCRIÇÃO
 Remover Estoque mínimo foi alinhado que não tem a necessidade de estoque mínimo nessa tela



<img width="899" height="609" alt="image" src="https://github.com/user-attachments/assets/e71e84ba-38f3-4049-a2c4-e7e242a6b46e" />


# Issue #22 — Design: Criar tela de Cadastro de Novo Item
Estado: OPEN · atualizada 2026-12-20

## T20 — Criar tela de Cadastro de Novo Item

### ATIVIDADES

- [ ] Criar tela de Criar um novo item

### DESCRIÇÃO

- **Como:** Controlador de estoque ou Administrador
- **Desejo:** criar a tela de cadastro de um novo item, essa tela deve estar no fluxo de Catalago de Itens- 
- **Para que:** para cadastro de um novo Item

**CRITÉRIOS DE NEGÓCIO**

Campos:
- nome (obrigatório);
- Tipo Do item (Consimivel, patrimonial)
- Data de Validade (caso o item for nao perecivel será validade Indefinido)
- unidade (obrigatória, lista da HU08);
- descrição (opcional — especificação, marca, conteúdo da embalagem, dimensões);
- foto (opcional);
- Local
- Etiqueta
- Data do Ultimo Inventario
- Cód. Protheus  (opcionais).
- [ ]  O item não tem saldo próprio no cadastro: o saldo nasce só pela entrada de material (HU17).
- [ ]  O catálogo permite buscar por nome e ver o saldo total e o saldo por local.

### REFERÊNCIA

- P10; T41. HU11

### PROTÓTIPOS / TELAS

- T41 — Cadastro de Novo Item
- 
### BDD

**Cenário: Cadastrar um novo Item*

- Dado que sou Controlador
- possa cadastrar um novo item no sistema
- Então o item é salvo com um item

A nova tela Deve estar nesse  fluxo de telas
<img width="871" height="591" alt="image" src="https://github.com/user-attachments/assets/5e7131ae-52f3-4b62-8b4d-238b9e590d44" />


# Issue #23 — Definir template frontend
Estado: OPEN · atualizada 2026-12-22




# Issue #24 — Revisar docs/
Estado: OPEN · atualizada 2026-12-22




# Issue #25 — Definição dos token no penpot, para normalização dos atributos
Estado: OPEN · atualizada 2026-12-22




# Issue #26 — Discovery Login
Estado: OPEN · atualizada 2026-12-22

- Salt database
- ataque vía html/js

Bonus
- oauth2 + PKCE

