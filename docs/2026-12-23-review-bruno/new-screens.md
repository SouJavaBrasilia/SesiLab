# SESI LAB · Gestão de estoque — Telas novas (T20, T22, T30, T61, T62, Caixas de oficina e HU14)

> **Relatório antigo, só como histórico. Não é requisito.** Parte do que está aqui foi desfeita depois (por exemplo, as telas de Caixas de oficina, pela #17). Antes de mudar algo, leia [DECISOES.md](../DECISOES.md).

Especificação de execução dos boards que faltam no arquivo `bruno-review-Web`
(`44a908ac-e72e-813b-8008-fe93705d8415`). Documento **offline**: nenhum board foi criado
nesta tarefa; a criação acontece na tarefa de execução, com os scripts de
`penpot/scripts/build/`.

## 1. Convenções

- **Desktop:** board 1440 × H. Sidebar 240 px; cabeçalho 1200 × 64 em x=240; coluna de
  conteúdo x=280 → 1400 (largura 1120). Título 28/700 em y=88; subtítulo 14/400 em y=130;
  conteúdo a partir de y=172 (ou y=148 quando não há subtítulo).
- **Mobile:** board 390 × H. Cabeçalho mobile 390 × 64. Conteúdo x=18 → 372 (largura 354).
  Com “voltar”: breadcrumb em y=76, título 24/700 em y=128, subtítulo em y=166, conteúdo em
  y=204. Sem “voltar”: migalha em y=84, título em y=112, subtítulo em y=150, conteúdo em y=188.
- **Tipografia:** somente Inter; 11 px é o mínimo. Títulos de card 16/600; seção 18/600;
  corpo 13–14; helper 12; KPI 28/600.
- **Cores:** somente a paleta de `docs/2026-12-23-review-bruno/design-system-penpot.md` fora dos componentes.
- **Cards:** raio 10, fundo `#FFFFFF`, borda 1 px `#E2E8F0`; sombra só em painéis e modais.
- **Tabelas:** cabeçalho 42 px (`#F1F5F9`, texto 12/600 `#52627A`), linhas de 56 px
  (`#FFFFFF`, divisória inferior 1 px `#E2E8F0`), padding lateral 16. As tabelas desta
  especificação usam o componente `Exibição / Tabela · Cabeçalho` + `Exibição / Tabela · Linha`
  como base visual; os textos “Coluna 1…6” são ocultados e as células reais são
  posicionadas por cima, porque as telas têm de 3 a 8 colunas.
- **Estados:** não há hover no protótipo. Campos usam as variantes `Padrão`, `Foco`, `Erro` e
  `Desabilitado`; botões usam `Padrão` e `Desabilitado`.

### 1.1 Shell, perfil, menu e breadcrumb por board

| Board | Perfil | Item de menu selecionado | Breadcrumb |
|---|---|---|---|
| T20 · Catálogo de itens · Desktop | Controlador de estoque | Itens consumíveis | Operação › Itens consumíveis › Catálogo de itens |
| T20 · Catálogo de itens · Mobile | Controlador de estoque | Itens consumíveis (menu fechado) | Operação › Itens consumíveis |
| T20 · Detalhe do item · Desktop | Controlador de estoque | Itens consumíveis | Operação › Itens consumíveis › Cola bastão 40 g |
| T22 · Conteúdo do local · Desktop | Controlador de estoque | Locais e mapa | Operação › Locais e mapa › M01 · Maker · Armário |
| T22 · Conteúdo do local · Mobile | Controlador de estoque | Locais e mapa (menu fechado) | Voltar para locais |
| T22 · Conteúdo do local · Vazio · Desktop | Controlador de estoque | Locais e mapa | Operação › Locais e mapa › E12 · Educativo · Armário |
| T22 · Etiqueta do local · Desktop | Controlador de estoque | Locais e mapa | Operação › Locais e mapa › M01 · Maker · Armário › Etiqueta |
| T30 · Entrada de material · Desktop | Controlador de estoque | Movimentações | Operação › Movimentações › Entrada de material |
| T30 · Entrada de material · Mobile | Controlador de estoque | Movimentações (menu fechado) | Voltar para movimentações |
| T30 · Entrada · Erro quantidade · Desktop | Controlador de estoque | Movimentações | Operação › Movimentações › Entrada de material |
| T30 · Entrada · Sucesso · Desktop | Controlador de estoque | Itens consumíveis | Operação › Itens consumíveis › Cola bastão 40 g |
| T62 · Importação · 1 Enviar planilhas · Desktop | Administrador | Importação | Administração › Importação |
| T62 · Importação · 2 Validação · Desktop | Administrador | Importação | Administração › Importação › Validação |
| T62 · Importação · 3 Pendências · Desktop | Administrador | Importação | Administração › Importação › Pendências |
| T62 · Importação · 4 Concluída · Desktop | Administrador | Importação | Administração › Importação › Concluída |
| T62 · Importação · Mobile | Administrador | Importação (menu fechado) | Voltar para o início |
| T61 · Cadastros auxiliares · Unidades · Desktop | Administrador | Cadastros auxiliares | Administração › Cadastros auxiliares › Unidades |
| T61 · Cadastros auxiliares · Unidades · Mobile | Administrador | Cadastros auxiliares (menu fechado) | Voltar para cadastros |
| T61 · Cadastros auxiliares · Categorias de item · Desktop | Administrador | Cadastros auxiliares | Administração › Cadastros auxiliares › Categorias de item |
| T61 · Cadastros auxiliares · Categorias de local · Desktop | Administrador | Cadastros auxiliares | Administração › Cadastros auxiliares › Categorias de local |
| T61 · Cadastros auxiliares · Tipos de local · Desktop | Administrador | Cadastros auxiliares | Administração › Cadastros auxiliares › Tipos de local |
| T61 · Cadastros auxiliares · Ícones · Desktop | Administrador | Cadastros auxiliares | Administração › Cadastros auxiliares › Ícones |
| T61 · Cadastro de ambientes · Nome repetido · Desktop | Administrador | Cadastros auxiliares | Administração › Cadastros auxiliares › Ambientes |
| Caixas de oficina · Lista · Desktop | Controlador de estoque | Caixas de oficina | Operação › Caixas de oficina |
| Caixas de oficina · Lista · Mobile | Controlador de estoque | Caixas de oficina (menu fechado) | Voltar para o início |
| Caixas de oficina · Transferir · Desktop | Controlador de estoque | Caixas de oficina | Operação › Caixas de oficina › Transferir |
| HU14 · T40 · 02 · Cadastro de turma · Mobile | Controlador de estoque | Turmas (menu fechado) | Voltar para turmas |
| HU14 · T40 · 03 · Resultado da inativação · Mobile | Controlador de estoque | Turmas (menu fechado) | Voltar para turmas |
| HU14 · T40 · B0 · Busca sem resultado · Mobile | Controlador de estoque | Turmas (menu fechado) | Voltar para turmas |
| HU14 · T40 · 05 · Confirmar inativação · Desktop | Controlador de estoque | Turmas | Operação › Turmas |
| HU14 · T40 · 05 · Confirmar inativação · Mobile | Controlador de estoque | Turmas (menu fechado) | Voltar para turmas |

Usuário do cabeçalho: **Ana Souza · Controlador de estoque · AS** para o Controlador;
**Maria Silva · Administrador · MS** para o Administrador. O item ativo do menu é trocado
para a variante `Estado=Selecionado`; o ícone permanece o do item.

### 1.2 Mapa do canvas

Todos os boards novos ficam em x ≥ 32000. Dentro de cada grupo, as linhas ficam a 1400 px
de distância e o mobile fica ao lado do desktop (x do desktop + 1500).

| Grupo | Desktop x | Mobile x | Linhas y | Script |
|---|---:|---:|---|---|
| T20 | 32000 | 33500 | 32000 (catálogo), 33400 (detalhe) | `t20-catalogo.js` |
| T22 | 36000 | 37500 | 36000 (conteúdo), 37400 (vazio), 38800 (etiqueta) | `t22-locais.js` |
| T30 | 40000 | 41500 | 40000 (entrada), 41400 (erro), 42800 (sucesso) | `t30-entrada.js` |
| T62 | 44000 | 45500 | 44000 (1), 45400 (2), 46800 (3), 48200 (4) | `t62-importacao.js` |
| T61 | 48000 | 49500 | 48000 (unidades), 49400 (cat. item), 50800 (cat. local), 52200 (tipos), 53600 (ícones), 55000 (ambientes) | `t61-cadastros.js` |
| Caixas | 52000 | 53500 | 52000 (lista), 53400 (transferir) | `caixas-oficina.js` |
| HU14 | 56000 | 57500 | 56000 (05 desktop); mobile 56000 (02), 57400 (03), 58800 (B0), 60200 (05) | `hu14-inativacao.js` |

Nenhum board ultrapassa 1400 px de altura; logo as linhas de 1400 px não se sobrepõem.

### 1.3 Dados de exemplo usados em todas as telas

**Locais**

| Código | Ambiente | Tipo | Categoria | Ícone | Resumo |
|---|---|---|---|---|---|
| M01 | Maker | Armário | Eletrônica | Caixa | Componentes eletrônicos, placas, sensores e jumpers. |
| M02 | Maker | Prateleira | Papelaria | Pacote | Papéis, colas e materiais de desenho. |
| MG13 | Maker | Gaveta | Ferramentas | Caixa | Chaves, brocas e parafusos. |
| MS04 | Maker | Armário suspenso | EPIs | Pacote | Luvas, óculos e protetores auriculares. |
| MC02 | Maker | Carrinho | Robótica | Ajustes | Arduínos, sensores e jumpers. |
| B05 | Biomaker | Armário | Vidraria | Etiqueta | Provetas, béqueres e pipetas. |
| BG07 | Biomaker | Gaveta | Reagentes | Caixa | Reagentes e corantes. |
| E03 | Educativo | Armário | Papelaria | Pacote | Papéis e materiais de desenho. |
| E12 | Educativo | Armário | Papelaria | Pacote | Papéis, colas e materiais de desenho. |
| Experimento 36 | Estoque Educativo | Posição | Kits | Caixa | Kit de circuitos. |
| Guará | Depósito externo | Depósito | Caixas de oficina | Pacote | Caixas de oficina. |
| SAAN | Depósito externo | Depósito | Caixas de oficina | Pacote | Caixas de oficina. |

**Itens**

| Item | Categoria | Tipo | Unidade | Saldo total | Locais | Situação |
|---|---|---|---|---:|---:|---|
| Cola bastão 40 g | Papelaria | Consumível | unidade | 24 | 2 | OK |
| Fio flexível 1 mm | Eletrônica | Consumível | rolo | 3 | 1 | Abaixo do mínimo |
| LED 5 mm vermelho | Eletrônica | Consumível | unidade | 0 | 0 | Zerado |
| Papel A4 75 g | Papelaria | Consumível | resma | 12 | 2 | OK |
| Luva nitrílica M | EPIs | Consumível | caixa | 2 | 1 | Abaixo do mínimo |
| Proveta 250 ml | Vidraria | Patrimônio | unidade | 6 | 1 | OK |
| Motor 3 V | Robótica | Patrimônio | unidade | 8 | 2 | OK |
| Barbante de algodão | Papelaria | Consumível | rolo | 5 | 2 | OK |
| Filamento PLA 1,75 mm | Impressão 3D | Consumível | bobina | 2 | 1 | Abaixo do mínimo |
| Kit robótica básica | Robótica | Caixa de oficina | caixa | 4 | 1 | OK |

**Unidades** — unidade (un.), caixa (cx.), pacote (pct.), rolo (rl.), pote (pt.), kit (kt.),
lata (lt.), bobina (bb.), placa (pl.), resma (rs.), carretel (cr.), centímetro (cm, permite
fração). As demais não permitem fração.

### 1.4 Componentes e nomes de camada assumidos

O script procura os componentes por `path + name` na biblioteca local. Se um nome não existir,
ele lança um erro listando todos os componentes disponíveis. Para os textos internos, os nomes
abaixo são os usados pelos scripts da biblioteca em construção; a execução deve confirmá-los.

| Componente | Variantes usadas | Camadas de texto procuradas |
|---|---|---|
| Navegação / Menu lateral | Perfil: Administrador, Controlador | “Rótulo” em cada item; “Iniciais”, “Nome do usuário”, “Perfil do usuário” |
| Navegação / Item de menu | Estado: Padrão, Selecionado | “Rótulo”; board de ícone “Ícone · <nome>” |
| Navegação / Cabeçalho | — | “Migalha de pão” (fallback “Breadcrumb”), “Nome do usuário”, “Perfil do usuário”, “Iniciais” |
| Navegação / Cabeçalho mobile | — | fixo; não sobrescrito |
| Navegação / Breadcrumb voltar | — | “Rótulo” |
| Ação / Botão | Tipo: Primário, Secundário, Destrutivo, Link; Estado: Padrão, Desabilitado | “Rótulo”; ícone oculto “Ícone · …” |
| Ação / Botão de ícone | Tipo: Neutro, Primário, Perigo | ícone “Ícone · …” |
| Formulário / Campo de texto | Estado: Padrão, Foco, Erro, Desabilitado | “Rótulo”, “Valor”, “Texto de ajuda”, “Texto de erro” |
| Formulário / Campo de seleção | Estado: Padrão, Foco, Erro, Desabilitado | “Rótulo”, “Valor”, “Texto de ajuda” |
| Formulário / Área de texto | Estado: Padrão, Foco, Erro, Desabilitado | “Rótulo”, “Valor”, “Texto de ajuda” |
| Formulário / Campo de busca | — | “Placeholder” |
| Formulário / Toggle | Ativo: Sim, Não | “Rótulo”, “Descrição”, “Textos”, “Trilho” |
| Formulário / Checkbox | Marcado: Sim, Não | “Rótulo” |
| Formulário / Rádio | Marcado: Sim, Não | “Rótulo” |
| Formulário / Campo de quantidade | — | “Rótulo”, “Valor”, “Unidade”, “Texto de ajuda”, “Caixa” |
| Exibição / Badge | Tipo: Ativo, Inativo, Perfil, Atenção, Perigo, Info | “Rótulo” |
| Exibição / Avatar | — | “Iniciais” |
| Exibição / Card KPI | — | “Rótulo”, “Valor”, “Legenda” |
| Exibição / Tabela · Cabeçalho | — | “Coluna 1”…“Coluna 6” (ocultadas; células desenhadas por cima) |
| Exibição / Tabela · Linha | — | “Coluna 1”…“Coluna 6” (ocultadas; células desenhadas por cima) |
| Exibição / Paginação | Tamanho: Desktop, Mobile | “Resumo”, “Rótulo” (números), “Reticências” |
| Exibição / Estado vazio | — | “Título”, “Texto”, botão “Ação · …” com “Rótulo” |
| Feedback / Alerta | Tipo: Sucesso, Erro, Atenção, Info | “Mensagem” |
| Feedback / Toast | Tipo: Sucesso, Erro | “Título”, “Texto” |
| Feedback / Modal de confirmação | Tipo: Neutro, Destrutivo | “Título”, “Texto”; os dois botões têm “Rótulo” (Cancelar, depois confirmar) |
| Feedback / Fundo do modal | — | retângulo; opacidade 0.5 |
| Feedback / Bottom sheet | — | “Puxador”, “Título”, “Texto”, botão; o script oculta os filhos e desenha o conteúdo por cima |
| Ícone / <nome> | — | 30 ícones: casa, mapa, caixa, etiqueta, pacote, usuarios, turmas, calendario, setas, relogio, usuario, sliders, tablet, upload, busca, chevron-baixo, chevron-direita, chevron-esquerda, x, menu, sair, check, alerta, info, mais, lapis, lixeira, olho, filtro, entrada |

**Pontos que a execução deve verificar:** (1) a assinatura de `switchVariant(instância, {Estado:
“Selecionado”})` — o script tenta `component.switchVariant` e, se falhar, troca pelo componente
da variante com `swapComponent`; (2) os nomes “Coluna 1…6” da tabela; (3) o nome “Ação · …” do
botão embutido no estado vazio; (4) a ordem dos dois “Rótulo” dentro do modal; (5) se
“Fundo do modal” é uma instância de retângulo redimensionável.

Alturas naturais observadas nos componentes de formulário: `Campo de texto` 83 px,
`Campo de seleção` 67 px, `Área de texto` 119 px, `Campo de quantidade` 83 px,
`Campo de busca` 44 px. Os scripts posicionam pelo topo; onde a altura é 67 px sobra um
pequeno intervalo antes do próximo campo, de propósito, para manter a grade de 44 px.

---

## 2. Boards

### T20 · Catálogo de itens · Desktop

- **Tamanho/posição:** 1440 × 1080 em (32000, 32000).
- **Shell:** Controlador · Itens consumíveis · breadcrumb da tabela 1.1.
- **Ações de topo:** `Exportar` (Secundário, ícone upload, 136×44) em x=1096, y=84;
  `Novo item` (Primário, ícone mais, 160×44) em x=1240, y=84.

De cima para baixo:

1. **Título** “Catálogo de itens” 28/700 (280, 88); **subtítulo** “Todos os itens cadastrados,
   com saldo por local e situação de estoque.” 14/400 (280, 130).
2. **Card de filtros** x=280, y=172, 1120×104, raio 10. Dentro:
   - `Formulário / Campo de busca` 420×44 em (304, 202), placeholder “Buscar por nome,
     categoria ou código”.
   - `Campo de seleção` compacto 180×44 em (748, 202), valor “Todos os ambientes” (Maker,
     Biomaker, Educativo, Estoque Educativo, Depósito externo).
   - `Campo de seleção` compacto 180×44 em (944, 202), valor “Todas as categorias” (Eletrônica,
     Papelaria, EPIs, Vidraria, Robótica, Limpeza, Ferramentas, Impressão 3D, Reagentes,
     Aviamentos).
   - `Campo de seleção` compacto 160×44 em (1140, 202), valor “Todos os tipos” (Consumível,
     Patrimônio, Caixa de oficina).
   - Link “Limpar filtros” 13/600 em (1316, 214).
3. **Linha de KPIs** em y=300, três `Card KPI` 360×112, x=280, 660 e 1040:
   - “Itens no catálogo” **1.264**, legenda “Itens ativos no catálogo”.
   - “Abaixo do mínimo” **37**, legenda “Precisam de reposição”.
   - “Zerados” **12**, legenda “Sem saldo em nenhum local”.
4. **Card da tabela** x=280, y=436, 1120×554. Título “Itens” 16/600 em (304, 456);
   contagem “1.264 itens encontrados” 13/400 em (1228, 459).
   Tabela em (280, 500), 1120×490, colunas:
   Item 240 · Categoria 150 · Tipo 120 · Unidade 100 · Saldo total 110 (direita) ·
   Locais 70 (direita) · Situação 150 · Ações 148.
   Linhas (8):

   | Item | Categoria | Tipo | Unidade | Saldo total | Locais | Situação | Ações |
   |---|---|---|---|---:|---:|---|---|
   | Cola bastão 40 g | Papelaria | Consumível | unidade | 24 | 2 | Badge OK (Ativo) | Ver · Editar |
   | Fio flexível 1 mm | Eletrônica | Consumível | rolo | 3 | 1 | Badge Abaixo do mínimo (Atenção) | Ver · Editar |
   | LED 5 mm vermelho | Eletrônica | Consumível | unidade | 0 | 0 | Badge Zerado (Inativo) | Ver · Editar |
   | Papel A4 75 g | Papelaria | Consumível | resma | 12 | 2 | Badge OK | Ver · Editar |
   | Luva nitrílica M | EPIs | Consumível | caixa | 2 | 1 | Badge Abaixo do mínimo | Ver · Editar |
   | Proveta 250 ml | Vidraria | Patrimônio | unidade | 6 | 1 | Badge OK | Ver · Editar |
   | Motor 3 V | Robótica | Patrimônio | unidade | 8 | 2 | Badge OK | Ver · Editar |
   | Filamento PLA 1,75 mm | Impressão 3D | Consumível | bobina | 2 | 1 | Badge Abaixo do mínimo | Ver · Editar |

   Nome do item em 13/600; as demais células em 13/400. Saldo e locais alinhados à direita.
5. **Paginação** `Tamanho=Desktop`, 1120×44 em (280, 1004): resumo “Mostrando 1–8 de 1.264 itens”;
   páginas 1, 2, 3, 158.

**Estados vizinhos (não são boards separados):** busca sem resultado substitui o card da
tabela por `Estado vazio` com título “Nenhum item encontrado”, texto “Ajuste os filtros ou
limpe a busca para ver todos os itens.” e botão “Limpar filtros”; filtros aplicados mantêm a
contagem “N itens encontrados” no card.

### T20 · Catálogo de itens · Mobile

- **Tamanho/posição:** 390 × 1360 em (33500, 32000).
- **Shell:** Controlador · menu fechado · migalha “Operação › Itens consumíveis”.
- **Topo:** migalha em y=84; título “Catálogo de itens” em y=112; subtítulo “Saldo por local e
  situação de estoque.” em y=150.

De cima para baixo:

1. `Campo de busca` 354×44 em (18, 188), placeholder “Buscar por nome ou categoria”.
2. Dois `Campo de seleção` compactos 171×44 em (18, 244) e (201, 244): “Ambiente: todos” e
   “Categoria: todas”; um terceiro 354×44 em (18, 300), “Tipo: todos”. As opções são as mesmas
   do desktop. Link “Limpar filtros” 13/600 em (18, 356).
3. Três `Card KPI` 354×80 em (18, 384), (18, 476) e (18, 568):
   “Itens no catálogo 1.264”, “Abaixo do mínimo 37”, “Zerados 12”. Sem legenda.
4. Quatro cards de item 354×128 em y=664, 804, 944 e 1084. Estrutura do card:
   nome 14/600 em (16, 15); “Categoria · Tipo” 12/400 em (16, 38); badge de situação no canto
   superior direito; “Saldo total N unidade · N locais” 13/400 em (16, 63); link “Ver item” e
   chevron em (16, 94).
   - Cola bastão 40 g · Papelaria · Consumível · OK · 24 unidade · 2 locais
   - Fio flexível 1 mm · Eletrônica · Consumível · Abaixo do mínimo · 3 rolo · 1 local
   - LED 5 mm vermelho · Eletrônica · Consumível · Zerado · 0 unidade · 0 locais
   - Papel A4 75 g · Papelaria · Consumível · OK · 12 resma · 2 locais
5. **Paginação** `Tamanho=Mobile` 354×100 em (18, 1244), resumo “Mostrando 1–4 de 1.264 itens”,
   páginas 1, 2, 3, 316.

### T20 · Detalhe do item · Desktop

- **Tamanho/posição:** 1440 × 1100 em (32000, 33400).
- **Shell:** Controlador · Itens consumíveis · breadcrumb “Operação › Itens consumíveis › Cola
  bastão 40 g”.
- **Ações de topo:** `Editar` (Secundário, ícone lapis, 110×44) em x=964; `Transferir`
  (Secundário, ícone setas, 130×44) em x=1082; `Registrar entrada` (Primário, ícone entrada,
  180×44) em x=1220; todas em y=84.

De cima para baixo:

1. Título “Cola bastão 40 g” (280, 88); subtítulo “Papelaria · Consumível · unidade” (280, 130).
2. **Card do item** x=280, y=172, 1120×168:
   - Foto 96×96 em (304, 208), fundo `#F1F5F9`, ícone caixa 40.
   - Nome 22/600 em (424, 202).
   - Badge “Consumível” (Info) em (424, 238); badge “OK” (Ativo) ao lado.
   - “Código interno IT-0042 · Cód. Protheus — · Referência —” 13/400 em (424, 276).
   - “Cola em bastão 40 g, sem solvente, para papel e cartolina.” 13/400 em (424, 300).
3. **KPIs** em y=364, três cards 360×96:
   “Saldo total” **24 unidade** (legenda “Soma de todos os locais”);
   “Estoque mínimo” **10 unidade** (legenda “Definido pela categoria Papelaria”);
   “Locais com saldo” **2** (legenda “M01 e M02”).
4. **Card “Saldo por local”** x=280, y=484, 720×222. Título em (304, 504). Tabela em
   (280, 548), 720×154, colunas Local 220 · Ambiente 150 · Quantidade 130 (direita) ·
   Lotes/validade 188:
   - M01 · Armário · Maker · 14 unidade · “Lote 2026-08 · 08/2026”
   - M02 · Prateleira · Maker · 10 unidade · “Sem lote”
5. **Card “Resumo”** x=1024, y=484, 376×222: Lotes ativos 1; Última entrada 22/11/2026;
   Em trânsito 0 unidade; link “Ver histórico de movimentações” em (1048, 656).
6. **Card “Últimas movimentações”** x=280, y=730, 1120×274. Título em (304, 750); link “Ver
   histórico” em (1278, 753). Tabela em (280, 794), 1120×210, colunas Data 180 ·
   Movimentação 180 · Quantidade 160 (direita) · Local 220 · Usuário 348:
   - 22/11/2026 · 14:32 · Entrada · +10 unidade · M01 · Maker · Armário · Maria Silva
   - 18/11/2026 · 09:15 · Transferência · −4 unidade · M02 → M01 · Ana Souza
   - 15/11/2026 · 16:40 · Entrada · +14 unidade · M01 · Maker · Armário · Maria Silva

---

### T22 · Conteúdo do local · Desktop

- **Tamanho/posição:** 1440 × 1080 em (36000, 36000).
- **Shell:** Controlador · Locais e mapa · breadcrumb “Operação › Locais e mapa › M01 · Maker ·
  Armário”.
- **Ações de topo:** `Editar local` (Secundário, lapis, 136×44) em x=1072; `Gerar etiqueta (QR)`
  (Secundário, etiqueta, 190×44) em x=1210; y=84.

De cima para baixo:

1. Título “M01 · Maker · Armário” (280, 88); subtítulo “Maker · Armário · Eletrônica” (280, 130).
2. **Card do local** x=280, y=172, 1120×160:
   - Quadrado 72×72 em (304, 200) com ícone caixa 32.
   - “M01” 24/600 em (400, 194); “Maker · Armário” 14/400 em (400, 228).
   - Badge “Eletrônica” (Info) em (400, 256); ícone pequeno + “Caixa” 13/400 ao lado.
   - Coluna direita em x=920: “Resumo do conteúdo” 12/600 `#64748B` em (920, 196); resumo
     13/400 em (920, 214), largura 440; “Observação” 12/600 em (920, 254); observação 13/400
     em (920, 272), largura 440.
3. **KPIs** y=356, 360×96: “Itens no local” 42; “Abaixo do mínimo” 3; “Zerados” 1.
4. **Card “Itens no local”** x=280, y=476, 1120×554. Título em (304, 496); contagem “42 itens”
   em (1092, 499); botão `Registrar entrada` (Primário, entrada, 176×44) em (1200, 488).
   Tabela em (280, 540), colunas Item 280 · Categoria 170 · Quantidade 120 (direita) ·
   Unidade 120 · Validade 230 · Ações 168. Linhas:

   | Item | Categoria | Quantidade | Unidade | Validade | Ações |
   |---|---|---:|---|---|---|
   | Cola bastão 40 g | Papelaria | 14 | unidade | — | Ver item |
   | Fio flexível 1 mm | Eletrônica | 3 | rolo | — | Ver item |
   | LED 5 mm vermelho | Eletrônica | 120 | unidade | — | Ver item |
   | Proveta 250 ml | Vidraria | 2 | unidade | — | Ver item |
   | Papel A4 75 g | Papelaria | 4 | resma | — | Ver item |
   | Luva nitrílica M | EPIs | 2 | caixa | 05/2027 | Ver item |
   | Motor 3 V | Robótica | 4 | unidade | — | Ver item |
   | Álcool 70% | Limpeza | 3 | lata | 03/2027 | Ver item |

### T22 · Conteúdo do local · Mobile

- **Tamanho/posição:** 390 × 1220 em (37500, 36000).
- **Shell:** Controlador · menu fechado · “Voltar para locais”; título em y=128, subtítulo em
  y=166.

De cima para baixo:

1. **Card do local** x=18, y=204, 354×220:
   - Quadrado 48×48 em (34, 220) com ícone caixa 24; “M01” 18/600 em (94, 220);
     “Maker · Armário” 12/400 em (94, 246); badge “Eletrônica” em (94, 268).
   - “Resumo do conteúdo” 11/600 em (34, 302); texto 12/400 em (34, 318), largura 322.
   - “Observação” 11/600 em (34, 356); texto 12/400 em (34, 372), largura 322.
2. `Gerar etiqueta (QR)` (Secundário, etiqueta, 354×44) em (18, 436);
   `Registrar entrada` (Primário, entrada, 354×44) em (18, 492).
3. Resumo “42 itens · 3 abaixo do mínimo” 13/600 em (18, 548).
4. Quatro cards de item 354×112 em y=584, 708, 832 e 956:
   nome 14/600 em (16,14); categoria 12/400 em (16,36); quantidade 14/600 em (16,62);
   validade 12/400 em (16,86) quando houver; “Ver item” + chevron à direita.
   - Cola bastão 40 g · Papelaria · 14 unidade
   - Fio flexível 1 mm · Eletrônica · 3 rolo
   - LED 5 mm vermelho · Eletrônica · 120 unidade
   - Proveta 250 ml · Vidraria · 2 unidade
5. Link “Ver mais 38 itens” 13/600 em (18, 1092).

### T22 · Conteúdo do local · Vazio · Desktop

- **Tamanho/posição:** 1440 × 900 em (36000, 37400).
- **Shell:** Controlador · Locais e mapa · “Operação › Locais e mapa › E12 · Educativo ·
  Armário”.
- **Ações de topo:** as mesmas de T22 (Editar local; Gerar etiqueta), y=84.

1. Título “E12 · Educativo · Armário” (280, 88); subtítulo “Educativo · Armário · Papelaria”.
2. **Card do local** 1120×160 em (280, 172), com ícone pacote, badge “Papelaria”, resumo
   “Papéis, colas e materiais de desenho.” e observação “Armário preparado para a carga inicial
   do Estoque Educativo.”.
3. **KPIs** y=356: Itens no local **0**; Abaixo do mínimo **0**; Zerados **0**.
4. **Card do estado vazio** x=280, y=476, 1120×380. `Exibição / Estado vazio` 560×300 centrado
   em (560, 516), com:
   - título “Este local ainda não tem itens”;
   - texto “Registre uma entrada de material para começar a preencher o local. Você também pode
     gerar a etiqueta e imprimir o QR code.”;
   - botão “Registrar entrada” (Secundário, com ícone entrada).
   Link “Voltar para locais” 13/600 centrado em (792, 820).

### T22 · Etiqueta do local · Desktop

- **Tamanho/posição:** 1440 × 900 em (36000, 38800).
- **Shell:** Controlador · Locais e mapa · “Operação › Locais e mapa › M01 · Maker · Armário ›
  Etiqueta”.
- **Ações de topo:** `Voltar` (Secundário, 110×44) em x=1080; `Imprimir etiqueta` (Primário,
  190×44) em x=1210; y=84.

1. Título “Etiqueta do local” (280, 88); subtítulo “Prévia de impressão da etiqueta com QR
   code.” (280, 130).
2. **Card “Prévia”** x=280, y=172, 720×620. Título em (304, 192); subtítulo “Tamanho 100 ×
   70 mm · etiqueta de demonstração” 12/400 em (304, 218).
3. **Etiqueta** 480×380 em (400, 256), fundo branco, borda `#CBD5E1`, raio 6, sombra suave:
   - “M01” 44/700 em (428, 276).
   - Badge “Eletrônica” (Info) em (428, 340); “Maker · Armário” 14/400 em (428, 374).
   - Ícone caixa 36 em (814, 284); “Caixa” 11/400 em (805, 324).
   - **QR placeholder** 140×140 em (428, 420): módulos escuros `#1E293B` sobre branco, legenda
     “QR de demonstração” 11/400 em (428, 566).
   - “Conteúdo” 12/600 em (596, 420); resumo “Componentes eletrônicos, placas, sensores e
     jumpers.” 14/400 em (596, 440), largura 250.
   - “SESI LAB · Gestão de estoque” 11/400 em (428, 602).
4. Links “A etiqueta abre o conteúdo do local ao ler o QR.” e “Baixar prévia em PDF” em
   (304, 664) e (304, 692).
5. **Card “Configurações de impressão”** x=1024, y=172, 376×620:
   - Título 16/600 em (1048, 192).
   - “Tamanho da etiqueta” 13/600 em (1048, 234); select compacto 328×44 “100 × 70 mm” em
     (1048, 256).
   - “Quantidade” 13/600 em (1048, 320); `Campo de quantidade` 328 em (1048, 342), valor 1,
     unidade “etiqueta”.
   - Toggle “Incluir resumo do conteúdo” (Sim) + descrição “Imprime o resumo do local abaixo do
     QR.” em (1048, 440).
   - Toggle “Incluir ícone do local” (Sim) + descrição “Imprime o ícone no canto superior
     direito.” em (1048, 492).
   - Alerta Info “A impressão abre a caixa de diálogo do navegador. Confira o tamanho do papel
     antes de imprimir.” 328 em (1048, 556).
   - Botão `Imprimir etiqueta` (Primário, 328×44) em (1048, 656).

---

### T30 · Entrada de material · Desktop

- **Tamanho/posição:** 1440 × 980 em (40000, 40000).
- **Shell:** Controlador · Movimentações · “Operação › Movimentações › Entrada de material”.

1. Título “Entrada de material” (280, 88); subtítulo “Registre a entrada de um item em um local.
   O saldo é atualizado na hora.” (280, 130).
2. **Card do formulário** x=280, y=172, 720×720:
   - “Dados da entrada” 18/600 em (304, 192); “O saldo do item no local será atualizado ao
     registrar.” 13/400 em (304, 220).
   - “Item *” 13/600 em (304, 258); `Campo de busca` 672×44 em (304, 280), placeholder “Buscar
     item por nome, categoria ou código”.
   - **Item selecionado** 672×64 em (304, 336), fundo `#EFF6FF`, borda `#005CA9`, raio 8:
     ícone caixa 24; “Cola bastão 40 g” 14/600; “Papelaria · unidade · Estoque mínimo 10
     unidade” 12/400; badge “Selecionado” (Info) à direita.
   - `Campo de seleção` “Local *” 672 em (304, 420), valor “M01 · Maker · Armário”, ajuda
     “Selecione o local que receberá a entrada.”.
   - `Campo de quantidade` “Quantidade *” 320 em (304, 520), valor 10, unidade “unidade”, ajuda
     “Informe a quantidade na unidade do item.”.
   - `Campo de texto` “Validade (opcional)” 336 em (640, 520), valor “08/2026”, ajuda “Cria um
     lote com validade. Deixe em branco se não se aplicar.”.
   - `Área de texto` “Observação” 672 em (304, 624), valor “Compra do fornecedor Papelaria
     Central, nota fiscal 4821.”.
   - Ícone info 20 + “Data, hora e usuário são registrados automaticamente.” 12/400 em
     (304, 772).
   - `Cancelar` (Secundário, 120×44) em (304, 812); `Registrar entrada` (Primário, 190×44) em
     (762, 812).
3. **Card “Resumo do saldo”** x=1024, y=172, 376×360:
   - Título 16/600 em (1048, 192); item “Cola bastão 40 g” 14/600 em (1048, 228); local 12/400
     em (1048, 250).
   - Divisória em y=282. “Saldo atual” 13/400 em (1048, 300); “24 unidade” 24/600 em
     (1048, 320).
   - “Após a entrada” em (1048, 364); “34 unidade” 28/600 `#005CA9` em (1048, 384).
   - Divisória em y=436; “Estoque mínimo” em (1048, 452) e “10 unidade” alinhado à direita em
     (1200, 452); “Situação após a entrada” em (1048, 478) e badge OK em (1240, 478).

### T30 · Entrada de material · Mobile

- **Tamanho/posição:** 390 × 1000 em (41500, 40000).
- **Shell:** Controlador · menu fechado · “Voltar para movimentações”; título em y=128,
  subtítulo “Registre a entrada em um local.” em y=166.

1. **Card do formulário** x=18, y=204, 354×740:
   - “Item *” 13/600 em (42, 224); `Campo de busca` 318×44 em (42, 246), placeholder “Buscar
     item por nome ou código”.
   - Item selecionado 318×64 em (42, 302): “Cola bastão 40 g” 14/600; “Papelaria · unidade”
     12/400; badge “Selecionado” à direita.
   - `Campo de seleção` “Local *” 318 em (42, 382), valor “M01 · Maker · Armário”, ajuda
     oculta.
   - `Campo de quantidade` 318 em (42, 474), valor 10, unidade “unidade”, ajuda “Não permite
     fração.”.
   - `Campo de texto` “Validade (opcional)” 318 em (42, 566), valor “08/2026”, ajuda “Cria um
     lote com validade.”.
   - `Área de texto` “Observação” 318 em (42, 658), valor “Compra do fornecedor Papelaria
     Central.”.
   - Ícone info + “Data e usuário são automáticos.” em (42, 796).
   - `Cancelar` 318×44 em (42, 828); `Registrar entrada` 318×44 em (42, 880).

### T30 · Entrada · Erro quantidade · Desktop

- **Tamanho/posição:** 1440 × 1000 em (40000, 41400).
- **Shell:** Controlador · Movimentações · mesmo breadcrumb da entrada.
- **Estado:** formulário preenchido com item “Luva nitrílica M”, local “MS04 · Maker · Armário
  suspenso”, quantidade “2,5”, unidade “unidade”.

1. Título/subtítulo iguais aos da entrada.
2. **Alerta Erro** 1120 em (280, 172): “Não foi possível registrar a entrada. Corrija o campo
   destacado e tente novamente.” (fundo `#FEE2E2`, texto `#B91C1C`).
3. **Card do formulário** x=280, y=228, 720×720, deslocado 56 px para baixo em relação à entrada.
   Campos iguais, com:
   - item selecionado “Luva nitrílica M” / “EPIs · caixa · Estoque mínimo 4 caixa”;
   - `Campo de quantidade` com **borda `#B91C1C`** e ajuda em vermelho:
     “A unidade ‘unidade’ não permite fração. Informe um número inteiro.”;
   - validade vazia; observação “Ajuste manual após contagem.”.
4. **Card “Sobre esta unidade”** x=1024, y=228, 376×250:
   - título 16/600 em (1048, 248);
   - texto “A unidade ‘unidade’ não permite fração. Informe um número inteiro ou selecione uma
     unidade que permita fração, como ‘cm’.” 13/400 em (1048, 280);
   - link “Ver cadastro de unidades” em (1048, 388);
   - nota “A quantidade não foi enviada ao estoque.” 12/400 em (1048, 424).

### T30 · Entrada · Sucesso · Desktop

- **Tamanho/posição:** 1440 × 1100 em (40000, 42800).
- **Shell:** Controlador · Itens consumíveis · “Operação › Itens consumíveis › Cola bastão 40 g”.
- **Estado:** retorno ao detalhe do item, com toast e saldo atualizado.

1. Título/subtítulo iguais ao T20 Detalhe; ações de topo `Editar`, `Transferir`, `Registrar
   entrada` em y=84.
2. **Toast** 440×~80 em (940, 140): título “Entrada registrada” 14/600; texto “10 unidade de Cola
   bastão 40 g em M01 · Maker. Novo saldo: 34 unidade.” 12/400; borda esquerda verde.
3. Card do item, KPIs e cards iguais ao T20 Detalhe, com:
   - Saldo total **34 unidade**; estoque mínimo **10 unidade**; locais **2**.
   - Saldo por local: **M01 · Armário 24 unidade** (lote 2026-08) e **M02 · Prateleira 10
     unidade**.
   - Últimas movimentações com a nova linha no topo: 24/11/2026 · 10:12 · Entrada · +10
     unidade · M01 · Maker · Armário · Ana Souza; depois as três linhas do T20 Detalhe.

---

### T62 · Importação · 1 Enviar planilhas · Desktop

- **Tamanho/posição:** 1440 × 900 em (44000, 44000).
- **Shell:** Administrador · Importação · “Administração › Importação”.

1. Título “Importação das planilhas” (280, 88); subtítulo “Carregue as cinco planilhas da carga
   inicial. Você poderá revisar os problemas antes de confirmar.” (280, 130).
2. **Stepper** 1120×48 em (280, 172), 4 etapas com 268 px de intervalo:
   1 Enviar planilhas (ativa, círculo azul) · 2 Validar · 3 Pendências · 4 Concluída.
3. **Alerta Info** 1120 em (280, 236): “A importação é uma carga única. Depois dela, o saldo
   passa a ser atualizado apenas por movimentações.”
4. **Área de envio** x=280, y=300, 720×260, borda tracejada `#CBD5E1`, fundo branco:
   - ícone upload 36 em (304, 324);
   - “Arraste as planilhas aqui” 18/600 em (304, 384);
   - “ou selecione os arquivos no computador” 13/400 em (304, 414);
   - `Selecionar arquivos` (Secundário, upload, 200×44) em (304, 448);
   - “Formatos .xlsx ou .csv · até 10 MB por arquivo” 12/400 em (304, 512).
5. **Card “Planilhas selecionadas”** x=1024, y=300, 376×400:
   título 16/600 em (1048, 320); contagem “5 de 5” em (1324, 323).
   Cinco linhas de 56 px a partir de y=364, com check verde, nome 13/600, tamanho 11/400 e
   badge “Pronto” (Ativo):
   maker.xlsx (248 KB), biomaker.xlsx (96 KB), educativo.xlsx (64 KB),
   estoque-educativo.xlsx (182 KB), depositos.xlsx (58 KB).
6. **Card “O que será criado”** x=280, y=584, 720×180:
   “115 locais”, “1.264 itens”, “1.373 entradas de carga inicial” em 22/600 `#005CA9`, com
   rótulos 12/400.
7. Link “Cancelar” em (280, 816); `Validar planilhas` (Primário, 200×44) em (1200, 800).

### T62 · Importação · 2 Validação · Desktop

- **Tamanho/posição:** 1440 × 900 em (44000, 45400).
- **Shell:** Administrador · Importação · “Administração › Importação › Validação”.

1. Título “Validação das planilhas”; subtítulo “Confira o que será importado. As linhas com
   problema ficam separadas em Pendências.”
2. Stepper com a etapa 2 ativa.
3. **KPIs** y=236, quatro cards 268×112 em x=280, 564, 848, 1132:
   Linhas **1.373**; Prontas **1.189**; Pendências **184**; Planilhas **5**.
4. **Card “Resumo por planilha”** x=280, y=372, 1120×386. Tabela em (280, 436), colunas
   Arquivo 300 · Linhas 140 (direita) · Prontas 140 (direita) · Pendências 160 (direita) ·
   Situação 180 · Ações 168:
   - maker.xlsx · 512 · 462 · 50 · badge “Com pendências” (Atenção) · Revisar
   - biomaker.xlsx · 188 · 184 · 4 · badge “Com pendências” · Revisar
   - educativo.xlsx · 134 · 13 · 121 · badge “Com pendências” · Revisar
   - estoque-educativo.xlsx · 421 · 414 · 7 · badge “Com pendências” · Revisar
   - depositos.xlsx · 118 · 116 · 2 · badge “Com pendências” · Revisar
5. Ações em y=800: `Voltar` (Secundário, 110×44) em x=280; `Revisar pendências` (Primário,
   210×44) em x=1190.

### T62 · Importação · 3 Pendências · Desktop

- **Tamanho/posição:** 1440 × 960 em (44000, 46800).
- **Shell:** Administrador · Importação · “Administração › Importação › Pendências”.

1. Título “Pendências da importação”; subtítulo “Corrija os valores destacados ou ignore a
   linha. Nada é importado enquanto houver pendências não tratadas.”
2. Stepper com a etapa 3 ativa.
3. **Card de filtros** x=280, y=236, 1120×104:
   busca 360 em (304, 266), placeholder “Buscar item, local ou valor”;
   selects compactos 170 “Todos os arquivos” em (676, 266), 210 “Todos os problemas” em
   (862, 266), 170 “Todas as pendências” em (1088, 266); link “Limpar filtros” em (1274, 278).
4. **Chips de resumo** em y=356: “Unidade vazia · 121”, “Qtd. e unidade trocadas · 50”,
   “Qtd. não numérica · 6”, “Categoria divergente · 5”, “Ícone divergente · 2” (badges
   Atenção/Perigo).
5. **Card da tabela** x=280, y=400, 1120×442. Tabela em (280, 464), colunas
   Planilha · linha 130 · Item 180 · Local 90 · Problema 180 · Valor original 170 ·
   Valor corrigido 210 · Ações 128:

   | Planilha · linha | Item | Local | Problema | Valor original | Valor corrigido | Ações |
   |---|---|---|---|---|---|---|
   | maker.xlsx · 48 | Fio flexível 1 mm | M01 | Unidade vazia | — | select “rolo” | Corrigir · Ignorar |
   | maker.xlsx · 72 | Barbante de algodão | MG13 | Qtd. e un. trocadas | Pacote / 3 | input 3 + select “pacote” | Corrigir · Ignorar |
   | educativo.xlsx · 15 | Papel A4 75 g | E03 | Qtd. não numérica | ½ | input “0,5” | Corrigir · Ignorar |
   | maker.xlsx · 91 | Luva nitrílica M | MS04 | Categoria divergente | Aviamento | select “Aviamentos” | Corrigir · Ignorar |
   | biomaker.xlsx · 22 | Proveta 250 ml | B05 | Ícone divergente | Proveta Inclinado | select “Proveta inclinado” | Corrigir · Ignorar |
   | depositos.xlsx · 7 | Caixa · Oficina Robô Treme-Treme | Guará | Unidade fora do cadastro | UN | select “unidade” | Corrigir · Ignorar |

   “Corrigir” é link primário; “Ignorar” é link secundário. Os valores corrigidos são
   componentes compactos (select/input) com 44 px de altura e borda `#CBD5E1`.
6. Rodapé em y=850: “184 pendências restantes” 13/400 em (280, 866); `Salvar correções`
   (Secundário, 170×44) em x=830; `Voltar` (Secundário, 110×44) em x=1016; `Concluir
   importação` (Primário **Desabilitado**, 200×44) em x=1200.

### T62 · Importação · 4 Concluída · Desktop

- **Tamanho/posição:** 1440 × 950 em (44000, 48200).
- **Shell:** Administrador · Importação · “Administração › Importação › Concluída”.

1. Título “Importação concluída”; subtítulo “A carga inicial criou os locais, os itens e as
   entradas de material.”
2. Stepper com a etapa 4 ativa.
3. **Alerta Sucesso** 1120 em (280, 236): “Importação concluída com sucesso. 1.373 linhas
   processadas e 184 pendências corrigidas.”
4. **KPIs** y=300, quatro cards 268×112: Locais criados **115**; Itens criados **1.264**;
   Entradas geradas **1.373**; Pendências corrigidas **184**.
5. **Card “Resumo por planilha”** x=280, y=436, 1120×386. Tabela em (280, 500), colunas
   Arquivo 300 · Linhas 160 · Importadas 160 · Ignoradas 160 · Situação 308:
   maker.xlsx 512/512/0; biomaker.xlsx 188/188/0; educativo.xlsx 134/134/0;
   estoque-educativo.xlsx 421/421/0; depositos.xlsx 118/118/0 — todas com badge “Concluída”
   (Ativo).
6. Nota “Carga inicial registrada por Maria Silva em 24/11/2026 10:42.” 12/400 em
   (280, 856).
7. `Baixar relatório` (Secundário, 170×44) em x=1016; `Ver catálogo de itens` (Primário,
   200×44) em x=1200; y=840.

### T62 · Importação · Mobile

- **Tamanho/posição:** 390 × 844 em (45500, 44000).
- **Shell:** Administrador · menu fechado · “Voltar para o início”; título “Importação das
  planilhas” em y=128; subtítulo “Carga inicial do estoque.” em y=166.

1. **Card “Aviso de desktop”** x=18, y=204, 354×440:
   - círculo 72×72 `#EFF6FF` em (159, 236) com ícone tablet 36 `#005CA9`;
   - “Disponível apenas no computador” 18/600 centralizado em (42, 332), largura 306;
   - texto “A importação das planilhas precisa de uma tela maior para revisar as pendências com
     segurança. Continue em um computador com acesso ao sistema.” 13/400 centralizado em
     (42, 388), largura 306;
   - `Voltar para o início` (Primário, 306×44) em (42, 514);
   - link “Falar com o administrador” 13/600 centralizado em (126, 576).

---

### T61 · Cadastros auxiliares · Unidades · Desktop

- **Tamanho/posição:** 1440 × 980 em (48000, 48000).
- **Shell:** Administrador · Cadastros auxiliares · “Administração › Cadastros auxiliares ›
  Unidades”.
- **Sub-navegação:** abas em (280, 172), 1120×44: Ambientes · **Unidades** · Categorias de item ·
  Categorias de local · Tipos de local · Ícones · Campos dos itens. Aba ativa em `#005CA9` com
  indicador de 2 px.

1. Título da seção “Unidades” 18/600 em (280, 236); ajuda “Unidades de medida usadas nos itens e
   nas entradas.” 13/400 em (280, 264).
2. `Nova unidade` (Primário, mais, 160×44) em (1240, 228).
3. **Card da tabela** x=280, y=300, 720×554. Tabela em (280, 364), colunas
   Nome 240 · Sigla 110 · Permite fração 180 · Em uso 90 (direita) · Ações 68:
   - Unidade · un. · toggle Não · 768 · Editar
   - Caixa · cx. · toggle Não · 72 · Editar
   - Pacote · pct. · toggle Não · 144 · Editar
   - Rolo · rl. · toggle Não · 96 · Editar
   - Pote · pt. · toggle Não · 12 · Editar
   - Kit · kt. · toggle Não · 52 · Editar
   - Lata · lt. · toggle Não · 12 · Editar
   - Centímetro · cm · toggle Sim · 108 · Editar
4. **Painel lateral “Nova unidade”** x=1024, y=300, 376×560, fundo branco, raio 12, sombra:
   - título 18/600 em (1048, 320); botão de ícone “x” 32 em (1344, 316);
   - `Campo de texto` “Nome *” 328 em (1048, 364), valor “Metro”, ajuda “Como a unidade aparece
     no catálogo.”;
   - `Campo de texto` “Sigla *” 160 em (1048, 456), valor “m”, ajuda “Abreviação exibida nas
     tabelas.”;
   - `Toggle` “Permite fração” (Sim) + “Permite quantidades decimais, como 1,5 m.” em
     (1048, 548);
   - nota “Unidades em uso não podem ser excluídas.” 12/400 em (1048, 600);
   - `Cancelar` (Secundário, 120×44) em (1048, 780); `Salvar unidade` (Primário, 180×44) em
     (1196, 780).

### T61 · Cadastros auxiliares · Unidades · Mobile

- **Tamanho/posição:** 390 × 844 em (49500, 48000).
- **Shell:** Administrador · menu fechado · “Voltar para cadastros”; título “Unidades” em
  y=128; subtítulo “Unidades de medida do estoque.” em y=166.
- **Sub-navegação:** abas em duas linhas em (18, 204), 354×72, com texto 11/600:
  linha 1 “Ambientes · **Unidades** · Categorias de item”; linha 2 “Categorias de local ·
  Tipos de local · Ícones · Campos dos itens”. Aba ativa em `#005CA9` com indicador de 2 px.

1. `Nova unidade` (Primário, mais, 354×44) em (18, 288).
2. Duas linhas de unidade 354×76 em y=352 e 440 (a segunda fica parcialmente coberta pelo
   bottom sheet): nome 14/600; “Sigla un. · 768 itens em uso” 12/400; toggle à direita; legenda
   “Não permite fração” 11/400.
3. **Fundo do modal** 390×844 em (0, 0), opacidade 0.5.
4. **Bottom sheet** 390×404 em (0, 440), raio superior 16, fundo branco:
   - puxador 40×4 em (175, 452);
   - “Nova unidade” 18/600 em (24, 468); botão “x” 32 em (334, 464);
   - `Campo de texto` “Nome *” 342 em (24, 500), valor “Metro”;
   - `Campo de texto` “Sigla *” 160 em (24, 592), valor “m”;
   - `Toggle` “Permite fração” (Sim) em (24, 684);
   - `Cancelar` (Secundário, 160×44) em (24, 740); `Salvar unidade` (Primário, 176×44) em
     (190, 740).

### T61 · Cadastros auxiliares · Categorias de item · Desktop

- **Tamanho/posição:** 1440 × 1020 em (48000, 49400).
- **Shell:** Administrador · Cadastros auxiliares · “Administração › Cadastros auxiliares ›
  Categorias de item”; abas com “Categorias de item” ativa.
- Título “Categorias de item” em (280, 236); ajuda “O estoque mínimo é aplicado a cada item da
  categoria.” em (280, 264); `Nova categoria` (Primário, mais, 170×44) em (1230, 228).
- **Card da tabela** x=280, y=300, 1120×666. Tabela em (280, 364), colunas Nome 420 ·
  Estoque mínimo 240 · Itens 200 (direita) · Ações 228:

  | Nome | Estoque mínimo | Itens | Ações |
  |---|---:|---:|---|
  | Eletrônica | 5 un. | 318 | Editar |
  | Papelaria | 10 un. | 266 | Editar |
  | EPIs | 4 cx. | 88 | Editar |
  | Vidraria | 2 un. | 116 | Editar |
  | Robótica | 3 un. | 142 | Editar |
  | Limpeza | 2 un. | 64 | Editar |
  | Ferramentas | 3 un. | 127 | Editar |
  | Impressão 3D | 2 un. | 42 | Editar |
  | Reagentes | 2 un. | 61 | Editar |
  | Aviamentos | 3 un. | 40 | Editar |

### T61 · Cadastros auxiliares · Categorias de local · Desktop

- **Tamanho/posição:** 1440 × 1020 em (48000, 50800).
- **Shell:** Administrador · “Administração › Cadastros auxiliares › Categorias de local”.
- Título “Categorias de local” em (280, 236); ajuda “Classifique os locais por assunto para
  facilitar a busca.” em (280, 264); `Nova categoria` (Primário, 170×44) em (1230, 228).
- **Card da tabela** 1120×666 em (280, 300); colunas Nome 420 · Locais 240 (direita) · Ações 428:
  Eletrônica 24; Ferramentas 18; EPIs 12; Vidraria 9; Reagentes 8; Papelaria 22; Kits 12;
  Aviamentos 6; Caixas de oficina 2; Depósito 2. Ações “Editar”.

### T61 · Cadastros auxiliares · Tipos de local · Desktop

- **Tamanho/posição:** 1440 × 850 em (48000, 52200).
- **Shell:** Administrador · “Administração › Cadastros auxiliares › Tipos de local”.
- Título “Tipos de local” em (280, 236); ajuda “Tipos disponíveis no cadastro de locais. Cada
  local tem exatamente um tipo.” em (280, 264); `Novo tipo` (Primário, 140×44) em (1260, 228).
- **Card da tabela** 1120×498 em (280, 300); colunas Nome 420 · Locais 240 (direita) · Ações 428:
  Armário 42; Gaveta 28; Armário suspenso 9; Carrinho 6; Prateleira 18; Posição 9; Depósito 3.
- Nota “Total: 115 locais distribuídos em 7 tipos.” 12/400 em (280, 820).

### T61 · Cadastros auxiliares · Ícones · Desktop

- **Tamanho/posição:** 1440 × 1000 em (48000, 53600).
- **Shell:** Administrador · “Administração › Cadastros auxiliares › Ícones”.
- Título “Ícones” em (280, 236); ajuda “Ícones usados para identificar rapidamente o conteúdo
  dos locais.” em (280, 264); `Novo ícone` (Primário, mais, 150×44) em (1250, 228).
- `Campo de busca` 420×44 em (280, 300), placeholder “Buscar ícone”.
- **Grade 5 × 3** de tiles 200×150, x=280 + coluna×230, y=364 + linha×174. Cada tile:
  quadrado 48×48 `#F1F5F9`, ícone 24, nome 14/600 em (16,76), “Em uso: N locais” 12/400 em
  (16,98), link “Editar” em (16,120).
  Ícones: Caixa 32; Pacote 18; Etiqueta 12; Mapa 8; Ajustes 7; Lápis 6; Olho 5; Relógio 4;
  Usuário 3; Check 2; Alerta 2; Info 6; Filtro 2; Entrada 3; Tablet 5 (soma 115).

### T61 · Cadastro de ambientes · Nome repetido · Desktop

- **Tamanho/posição:** 1440 × 920 em (48000, 55000).
- **Shell:** Administrador · Cadastros auxiliares · “Administração › Cadastros auxiliares ›
  Ambientes”; aba “Ambientes” ativa.
- Título “Ambientes” em (280, 236); ajuda “O nome do ambiente é único. O prefixo identifica os
  locais, como M01.” em (280, 264); `Novo ambiente` (Primário, mais, 170×44) em (1230, 228).

1. **Card “Ambientes cadastrados”** x=280, y=300, 660×386. Tabela em (280, 364), colunas
   Nome 260 · Tipo 180 · Prefixo 100 · Locais 88 (direita):
   Maker · Interno · M · 58; Biomaker · Interno · B · 25; Educativo · Interno · E · 14;
   Estoque Educativo · Interno · — · 16; Depósito externo · Depósito externo · — · 2.
   Nota “Total: 115 locais em 5 ambientes.” 12/400 em (280, 710).
2. **Painel “Novo ambiente”** x=964, y=300, 436×560, fundo branco, raio 12, sombra:
   - “Novo ambiente” 18/600 em (988, 320); botão “x” 32 em (1344, 316);
   - `Campo de texto` “Nome *” 388 em (988, 364), **Estado=Erro**, valor “Maker”, mensagem
     **“Este nome já existe. Informe outro nome.”** em vermelho `#B91C1C`;
   - `Campo de seleção` “Tipo *” 388 em (988, 484), valor “Interno”, ajuda “Ambiente interno ou
     depósito externo.”;
   - `Campo de texto` “Prefixo” 180 em (988, 576), valor “M”, ajuda “Usado nos códigos dos
     locais, como M01.”;
   - Alerta Info “O nome do ambiente é único. O prefixo não pode ser alterado depois que houver
     locais cadastrados.” 388 em (988, 680);
   - `Cancelar` (Secundário, 120×44) em (988, 780); `Salvar ambiente` (Primário, 180×44) em
     (1116, 780).

---

### Caixas de oficina · Lista · Desktop

- **Tamanho/posição:** 1440 × 1000 em (52000, 52000).
- **Shell:** Controlador · Caixas de oficina · “Operação › Caixas de oficina”.

1. Título “Caixas de oficina” (280, 88); subtítulo “Kits de oficina armazenados nos depósitos
   externos, contados em caixas.” (280, 130).
2. **Alerta Info** 1120 em (280, 172): “Caixas de oficina são contadas em caixas e ficam nos
   depósitos externos. O saldo de itens não é alterado.”
3. **Card de filtros** x=280, y=232, 1120×104: busca 420 em (304, 262), placeholder “Buscar
   caixa ou oficina”; select compacto 200 “Todos os depósitos” em (748, 262), opções Todos,
   Guará e SAAN; link “Limpar filtros” em (980, 274).
4. **KPIs** y=360, 360×112: “Caixas em estoque” **18** (legenda “Somadas nos dois depósitos”);
   “Depósitos” **2** (legenda “Guará e SAAN”); “Última movimentação” **21/11/2026** (legenda
   “Entrada de 6 caixas em Guará”).
5. **Card “Caixas cadastradas”** x=280, y=496, 1120×442. Título em (304, 516); contagem
   “18 caixas” em (1292, 519). Tabela em (280, 560), colunas Caixa 320 · Depósito 160 ·
   Quantidade (caixas) 160 (direita) · Última movimentação 220 · Ações 228:

   | Caixa | Depósito | Quantidade | Última movimentação | Ações |
   |---|---|---:|---|---|
   | Caixa · Oficina Robô Treme-Treme | Guará | 6 caixas | 21/11/2026 · 14:20 | Transferir (Secundário) |
   | Caixa · Oficina Light Play | Guará | 4 caixas | 19/11/2026 · 10:05 | Transferir |
   | Caixa · Oficina Circuito Maluco | SAAN | 3 caixas | 18/11/2026 · 16:40 | Transferir |
   | Caixa · Oficina Robô Treme-Treme | SAAN | 2 caixas | 12/11/2026 · 09:30 | Transferir |
   | Caixa · Oficina Jardim de Ideias | Guará | 3 caixas | 08/11/2026 · 15:10 | Transferir |

### Caixas de oficina · Lista · Mobile

- **Tamanho/posição:** 390 × 1100 em (53500, 52000).
- **Shell:** Controlador · menu fechado · “Voltar para o início”; título em y=128, subtítulo
  “Kits de oficina nos depósitos externos.” em y=166.
- **Alerta Info** 354 em (18, 204): “Contadas em caixas. O saldo de itens não muda.”
- `Campo de busca` 354 em (18, 260), placeholder “Buscar caixa ou oficina”; select compacto
  354 “Todos os depósitos” em (18, 316), opções Todos, Guará e SAAN.
- Quatro cards 354×150 em y=376, 538, 700 e 862:
  nome 14/600 em (16,16), largura 220; badge do depósito no canto superior direito; quantidade
  “6 caixas” 20/600 em (16,44); “Última movimentação” 11/600 em (16,84); data 12/400 em
  (16,102); `Transferir` (Secundário, 128×36) em (202, 96).
  - Caixa · Oficina Robô Treme-Treme · Guará · 6 caixas · 21/11/2026 · 14:20
  - Caixa · Oficina Light Play · Guará · 4 caixas · 19/11/2026 · 10:05
  - Caixa · Oficina Circuito Maluco · SAAN · 3 caixas · 18/11/2026 · 16:40
  - Caixa · Oficina Robô Treme-Treme · SAAN · 2 caixas · 12/11/2026 · 09:30

### Caixas de oficina · Transferir · Desktop

- **Tamanho/posição:** 1440 × 1000 em (52000, 53400).
- **Shell:** Controlador · Caixas de oficina · “Operação › Caixas de oficina › Transferir”.
- **Fundo:** lista de caixas (card de filtros em y=172; tabela com três linhas em y=300),
  coberta pelo `Feedback / Fundo do modal` 1440×1000 com opacidade 0.5.

**Modal** 560×600 em (440, 200), fundo branco, raio 12, sombra:

1. “Transferir caixa” 18/600 em (464, 220); botão “x” 32 em (944, 216); “Caixa · Oficina
   Robô Treme-Treme · Guará” 13/400 em (464, 252).
2. `Campo de texto` “Origem” 512 em (464, 288), **Desabilitado**, valor “Guará”.
3. `Campo de seleção` “Destino *” 512 em (464, 384), valor “SAAN”, ajuda “Depósito que receberá
   a caixa.”.
4. `Campo de seleção` “Local de destino *” 512 em (464, 480), valor “SAAN · Depósito externo”,
   ajuda “Local cadastrado no depósito de destino.”.
5. `Campo de quantidade` “Quantidade de caixas *” 240 em (464, 576), valor 2, unidade “caixas”,
   ajuda “Disponível: 6 caixas em Guará.”.
6. `Alerta Info` 512 em (464, 672): “O saldo de itens não é alterado; apenas a localização das
   caixas.”.
7. `Cancelar` (Secundário, 120×44) em (464, 736); `Transferir caixas` (Primário, 200×44) em
   (776, 736).

---

### HU14 · T40 · 02 · Cadastro de turma · Mobile

- **Tamanho/posição:** 390 × 844 em (57500, 56000).
- **Shell:** Controlador · menu fechado · “Voltar para turmas”; título “Nova turma” em y=128;
  subtítulo “Cadastre a turma para vinculá-la às oficinas.” em y=166.

**Card do formulário** x=18, y=204, 354×540:

1. `Campo de texto` “Nome da turma *” 318 em (42, 228), valor “Turma Aurora”, sem ajuda.
2. `Campo de texto` “Instituição *” 318 em (42, 320), valor “Escola Horizonte”.
3. `Campo de texto` “Responsável *” 318 em (42, 412), valor “Marina Costa”.
4. `Campo de texto` “E-mail de contato *” 318 em (42, 504), valor
   “marina.costa@horizonte.example”, ajuda “Usado para avisos sobre as oficinas.”.
5. Ícone info + “A turma é criada como ativa e pode ser inativada depois.” 12/400 em (42, 600).
6. `Cancelar` (Secundário, 318×44) em (42, 628); `Cadastrar turma` (Primário, 318×44) em
   (42, 680).

### HU14 · T40 · 03 · Resultado da inativação · Mobile

- **Tamanho/posição:** 390 × 844 em (57500, 57400).
- **Shell:** Controlador · menu fechado · “Voltar para turmas”; título “Turmas” em y=128;
  subtítulo “3 turmas cadastradas.” em y=166.

1. **Alerta Sucesso** 354 em (18, 204): “Turma Aurora inativada. Ela não aparece em novos
   agendamentos; o consumo C-014 continua no histórico.”
2. `Campo de busca` 354 em (18, 288), placeholder “Buscar por nome ou instituição”.
3. Três cards de turma 354×140 em y=344, 496 e 648:
   - Turma Aurora · Escola Horizonte · “Marina Costa · consumo C-014” · badge **Inativa**
     (Inativo) · botão `Reativar` (Secundário, 120×36) em (16, 92).
   - Turma Ipê · Escola Horizonte · Paulo Lima · badge Ativa · link “Inativar”.
   - Turma Girassol · Instituto Saber · Ana Souza · badge Ativa · link “Inativar”.
   Cada card tem chevron à direita.

### HU14 · T40 · B0 · Busca sem resultado · Mobile

- **Tamanho/posição:** 390 × 844 em (57500, 58800).
- **Shell:** Controlador · menu fechado · “Voltar para turmas”; título “Turmas” em y=128;
  subtítulo “3 turmas cadastradas.” em y=166.

1. `Campo de busca` 354 em (18, 204), placeholder “Buscar por nome ou instituição”.
2. “Busca por ‘robótica’” 13/400 em (18, 260).
3. **Estado vazio** 354×300 em (18, 296): título “Nenhuma turma encontrada”; texto “Não
   encontramos turmas para ‘robótica’. Verifique a grafia ou limpe a busca.”; botão “Limpar
   busca” (Secundário).
4. `Cadastrar turma` (Primário, mais, 354×44) em (18, 620).

### HU14 · T40 · 05 · Confirmar inativação · Desktop

- **Tamanho/posição:** 1440 × 1000 em (56000, 56000).
- **Shell:** Controlador · Turmas · “Operação › Turmas”.
- **Fundo:** título “Turmas”, subtítulo “Gerencie as turmas e acompanhe o consumo das oficinas.”;
  card de filtros em y=172; tabela “Turmas cadastradas” em y=300 com Turma Aurora, Turma Ipê e
  Turma Girassol, todas com badge Ativa e link “Inativar”.
- **Fundo do modal** 1440×1000, opacidade 0.5.

**Modal de confirmação** `Tipo=Destrutivo` 480×260 em (480, 360):

1. Título **“Inativar Turma Aurora?”** 18/600.
2. Texto “A turma deixará de aparecer em novos agendamentos. O consumo C-014 continua no
   histórico. Você poderá reativá-la depois.” 14/400.
3. Ações à direita: `Cancelar` (Secundário) e **`Inativar turma` (Destrutivo, vermelho)**.

### HU14 · T40 · 05 · Confirmar inativação · Mobile

- **Tamanho/posição:** 390 × 844 em (57500, 60200).
- **Shell:** Controlador · menu fechado · “Voltar para turmas”; título “Turmas” e subtítulo
  “3 turmas cadastradas.”.
- **Fundo:** busca + card da Turma Aurora (badge Ativa), coberto pelo `Fundo do modal` 390×844
  com opacidade 0.5.
- **Bottom sheet** 390×360 em (0, 484), raio superior 16, fundo branco:
  - puxador 40×4 em (175, 496);
  - título **“Inativar Turma Aurora?”** 18/600 em (24, 516);
  - texto “A turma deixará de aparecer em novos agendamentos. O consumo C-014 continua no
    histórico. Você poderá reativá-la depois.” 13/400 em (24, 556), largura 342;
  - `Cancelar` (Secundário, 160×44) em (24, 774);
  - `Inativar turma` (**Destrutivo**, 160×44) em (190, 774).

---

## 3. Execução

Os scripts em `penpot/scripts/build/` são agrupados assim:

| Script | Boards |
|---|---|
| `t20-catalogo.js` | T20 Catálogo Desktop, T20 Catálogo Mobile, T20 Detalhe Desktop |
| `t22-locais.js` | T22 Conteúdo Desktop, T22 Conteúdo Mobile, T22 Vazio Desktop, T22 Etiqueta Desktop |
| `t30-entrada.js` | T30 Entrada Desktop, T30 Entrada Mobile, T30 Erro quantidade Desktop, T30 Sucesso Desktop |
| `t62-importacao.js` | T62 1 Enviar, 2 Validação, 3 Pendências, 4 Concluída, T62 Mobile |
| `t61-cadastros.js` | T61 Unidades Desktop/Mobile, Categorias de item, Categorias de local, Tipos de local, Ícones, Ambientes Nome repetido |
| `caixas-oficina.js` | Caixas Lista Desktop/Mobile, Caixas Transferir Desktop |
| `hu14-inativacao.js` | HU14 02 Mobile, 03 Mobile, B0 Mobile, 05 Desktop, 05 Mobile |

Cada script:

1. confere `penpot.currentFile.id === '44a908ac-e72e-813b-8008-fe93705d8415'`;
2. abre a página **Telas**;
3. remove boards com o mesmo nome antes de recriar (idempotente);
4. usa somente instâncias de componentes da biblioteca para controles, tabelas, feedback e shell;
5. devolve `{ boards: [{ name, id }], warnings: [] }`.

O bundle é gerado com `python3 tools/bundle.py`, que concatena `_lib.js` + cada script em
`penpot/scripts/build/dist/<nome>.js` e roda `node --check` em todos. O arquivo de `dist` é o
código único que deve ser passado ao `execute_code` na tarefa de execução.

**Fora de escopo:** navegação real entre boards, dados reais de planilhas, geração de QR real,
impressão real e backend. Os QR codes são placeholders desenhados com a paleta.
