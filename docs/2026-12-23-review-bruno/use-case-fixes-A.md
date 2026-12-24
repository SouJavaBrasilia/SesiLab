# Correções de casos de uso — worker A

> **Relatório antigo, só como histórico. Não é requisito.** Parte do que está aqui foi desfeita depois (por exemplo, as telas de Caixas de oficina, pela #17). Antes de mudar algo, leia [DECISOES.md](../DECISOES.md).

Arquivo Penpot: `44a908ac-e72e-813b-8008-fe93705d8415` · página **Telas**.
Escopo: boards existentes e estados desses fluxos. Telas novas de produto atribuídas ao worker B ficam apenas referenciadas nos pontos de origem.

## Decisões de produto aplicadas

- **Saldo e validade:** saldo é sempre item + local; o total é uma soma separada. Validade usa mês/ano e expira no último dia do mês; a entrada cria um lote. Quantidades são apresentadas com plural e sem conversão implícita de unidade.
- **Primeiro acesso:** link de configuração de uso único, sem exibição de senha; recuperação neutra, sem revelar se o login existe. Inativação exige confirmação e protege o próprio usuário e o último administrador ativo.
- **Campos do item:** campos personalizados por ambiente ficam fora do MVP. O formulário canônico usa nome, categoria, unidade, descrição, tipo, foto e campos reservados; Nº de patrimônio só aparece em Patrimônio. O seletor visível **Ambiente de referência (modelo de campos)** serve apenas à prévia dos campos e não salva dono nem afiliação exclusiva. Quantidade/local pertencem a Entrada/Saldo; validade/data pertencem a Lote/Movimentação.
- **Mínimo:** o número da categoria é interpretado na unidade de cada item e pode ser verificado no formulário. O status de estoque é calculado no contexto filtrado; sem filtro, é identificado como situação no total.
- **Importação:** carga parcial e retomável. As linhas válidas entram primeiro; pendências ficam numa fila com responsável, correção global explícita, resolução de conflitos e motivo/restauração para ignoradas. Um lote já confirmado não pode ser executado novamente.
- **Duplicidade de item:** nome + especificação + unidade normalizados orientam a revisão; divergência de categoria/unidade exige decisão humana antes de gerar saldo.
- **Caixas:** unidades inteiras `caixa`/`maleta`; transferência imediata entre quaisquer locais, inclusive ambientes internos e retorno ao depósito. O conteúdo interno nunca é rastreado.
- **Turmas:** contato é opcional nos dois dispositivos e não promete notificações. Inativação é bloqueada quando há agendamento futuro ou liberado, com datas e atalho para Agenda.
- **QR/etiqueta:** deep link autenticado para Admin/Controlador, fase 2; participantes não veem estoque detalhado.
- **Estorno:** correção por nova movimentação auditada com motivo; nenhuma movimentação é apagada.

## Achados e alterações

### Resumo 3 / §9 T30 — saldo local e total — done
- **T30 · Entrada de material · Desktop:** M01 `14 → 24 unidades`; total `24 → 34 unidades`; seleção de origem, rótulo Nome do item e validade mensal.
- **T30 · Entrada de material · Mobile:** mesmo resumo antes da ação e validade mensal.
- **T30 · Entrada · Erro quantidade · Desktop:** exemplo corrigido para `2,5 caixa`, sem sugestão de conversão e sem link admin para Controlador.
- **T30 · Entrada · Sucesso · Desktop:** toast com os dois saldos, plural, situação por local no lugar de “Em trânsito” e estorno auditado.
- **T30 · Entrada · Sucesso · Mobile:** estado novo com toast, lote, saldos, Ver item/Nova entrada e estorno.
- Exports: `penpot/exports/uc/t30-entrada-desktop.png`, `t30-entrada-mobile.png`, `t30-erro-quantidade-desktop.png`, `t30-sucesso-desktop.png`, `t30-sucesso-mobile.png`.

### Resumo 4 / §3 T61 — esquema canônico de campos — done
- **T61 · Configuração de campos do item · Desktop/Mobile:** reconstruídos em torno do catálogo único e do tipo de item; Quantidade/Local ficam em Entrada/Saldo e Validade/Data em Lote/Movimentação. A prévia segue HU11/HU12, Nº de patrimônio só aparece em Patrimônio e campos personalizados por ambiente ficam fora do MVP.
- Barra de salvamento com contagem, Cancelar/descarte e confirmação ao sair com alterações.
- Exports: `penpot/exports/uc/t61-configuracao-desktop.png`, `t61-configuracao-mobile.png`.

### Resumo 5 / §2 T60 — primeiro acesso, recuperação e inativação — done
- Formulários e edição usam link de configuração de uso único, sem exibir senha; redefinição administrativa tem confirmação e auditoria. Sucesso volta à lista com toast/destaque e informa o resultado do acesso.
- Inativação mobile usa bottom sheet com nome e consequência; regras de próprio usuário/último administrador e conta inativa estão explícitas.
- Exports: `penpot/exports/uc/t60-cadastro-desktop.png`, `t60-cadastro-mobile.png`, `t60-apos-salvar-desktop.png`, `t60-mobile-sucesso.png`, `t60-editar-desktop.png`, `t60-confirmar-redefinicao-desktop.png`, `t60-mobile-confirmar-inativacao.png`.

### §1 Login — recuperação e wording — done (já aplicado; não alterado nesta retomada)
- Helper único de perfis/participantes e cinco estados mobile de recuperação: solicitar, confirmação neutra, nova senha, sucesso e link expirado.
- Exports: `penpot/exports/uc/login-desktop.png`, `login-mobile.png`, `00-recuperar-acesso-mobile-solicitar.png`, `00-recuperar-acesso-mobile-confirmacao.png`, `00-recuperar-acesso-mobile-nova-senha.png`, `00-recuperar-acesso-mobile-sucesso.png`, `00-recuperar-acesso-mobile-link-expirado.png`.

### Resumo 6 / §6 HU11 — cadastro de item consumível — done
- **Estoque Educativo e Maker / Biomaker, Desktop/Mobile:** `Nome do item *`; Ambiente somente como modelo de campos, sem propriedade; mínimo herdado visível na unidade do item; sem entrada antes de salvar, Situação/timestamps, código de fabricante/fornecedor ou link de conteúdo.
- Formulário mantém somente o esquema canônico e campos reservados; o detalhe após salvar é o destino da entrada T30.
- Exports: `penpot/exports/uc/hu11-item-consumivel-educativo-desktop.png`, `hu11-item-consumivel-educativo-mobile.png`, `hu11-item-consumivel-maker-desktop.png`, `hu11-item-consumivel-maker-mobile.png`.

### §7 HU12 — cadastro de item patrimonial — done
- Mesma limpeza canônica de HU11 nos quatro boards; `Nº de patrimônio` aparece somente neste tipo e `Localização do patrimônio` substitui o texto de consumo.
- Notas pós-salvamento apontam `Transferir → T31`, `Baixa → T32`, `Histórico → T34` e entrada/localização → T30.
- Exports: `penpot/exports/uc/hu12-item-patrimonial-educativo-desktop.png`, `hu12-item-patrimonial-educativo-mobile.png`, `hu12-item-patrimonial-maker-desktop.png`, `hu12-item-patrimonial-maker-mobile.png`.

### Resumo 7 / §10 T62 — importação parcial e retomável — done
- **1 Enviar / 2 Validação / 3 Pendências / 4 Concluída / Mobile:** 1.189 linhas válidas entram primeiro; 184 pendências ficam fora do saldo e são retomáveis. Administrador envia/confirma e Controlador trata o domínio; correção global explícita, chave idempotente, conflito de item e caixa em unidade inteira `caixa`.
- Novos estados na mesma linha: início vazio com cinco slots, erro de arquivo preservando os válidos, resolução de duplicidade, ignorar com motivo/restauração, retomada e guarda de carga já realizada.
- Exports: `penpot/exports/uc/t62-importacao-enviar-desktop.png`, `t62-importacao-validacao-desktop.png`, `t62-importacao-pendencias-desktop.png`, `t62-importacao-concluida-desktop.png`, `t62-importacao-mobile.png`, `t62-importacao-inicio-vazio-desktop.png`, `t62-importacao-erro-arquivo-desktop.png`, `t62-importacao-conflito-item-desktop.png`, `t62-importacao-ignorar-linha-desktop.png`, `t62-importacao-retomada-desktop.png`, `t62-importacao-carga-realizada-desktop.png`.

### Resumo 9 / §5 HU09/T22 — locais, conteúdo e etiqueta — done
- **HU09 Desktop/Mobile:** entrada find-first com busca por código/resumo, filtros, Ambiente → Locais, contagens e ação separada `Novo local`.
- Novos boards: Novo local Desktop/Mobile, Editar local Desktop, Código duplicado Desktop/Mobile e Local salvo Desktop/Mobile. Formulários incluem Ícone e Link de conteúdo opcional/fase 2, requisitos de etiqueta, Cancelar/descarte e feedback com código.
- **T22 Conteúdo Desktop/Mobile:** busca/filtros/paginação, Tipo e patrimônio, situação em M01, próxima validade/lotes e baixa T32 para vencido. LED reconciliado em 120 unidades; papel demonstra status local diferente do total. E12 pré-preenche somente o local em T30.
- **Etiqueta Desktop/Mobile:** QR fase 2 com deep link autenticado Admin/Controlador, requisitos de impressão e orientação PDF/desktop.
- Exports HU09: `penpot/exports/uc/hu09-locais-desktop.png`, `hu09-locais-mobile.png`, `hu09-novo-local-desktop.png`, `hu09-novo-local-mobile.png`, `hu09-editar-local-desktop.png`, `hu09-novo-local-codigo-duplicado-desktop.png`, `hu09-novo-local-codigo-duplicado-mobile.png`, `hu09-local-salvo-desktop.png`, `hu09-local-salvo-mobile.png`.
- Exports T22: `penpot/exports/uc/t22-conteudo-local-desktop.png`, `t22-conteudo-local-mobile.png`, `t22-conteudo-local-vazio-desktop.png`, `t22-etiqueta-local-desktop.png`, `t22-etiqueta-local-mobile.png`.

### §8 T20 — catálogo, detalhe e estados — done
- Catálogo Desktop/Mobile com filtros Ambiente → Local, Tipo, Categoria e Cadastro (ativo/inativo) separados da situação de estoque; código visível; KPIs "no total"; Patrimônio com ação própria.
- Detalhe do item Desktop/Mobile e Detalhe do patrimônio Desktop; sem "Em trânsito"; histórico e baixa por nome de ação.
- Estados novos: Vazio inicial (exportação desabilitada), Busca sem resultado, Falha de carga, Exportação sucesso/falha.
- Scripts 921 (+926 passo); exports `penpot/exports/uc/t20-*.png`.

### §6/§7 HU11/HU12 — estados após salvar — done
- HU11 Salvo Desktop, HU11 Possível duplicidade Mobile, HU12 Salvo Desktop, HU12 Possível duplicidade Mobile (script 927).

### §11 HU14 Turmas — done
- Listagem Desktop/Mobile com Editar/Agendar/Inativar, coluna Consumo com data · oficina · quantidade (nova turma: "Sem consumo"), toast pós-cadastro; mesmos obrigatórios no desktop e no mobile; contato opcional sem prometer avisos.
- Novos: Editar turma, Cadastro com erros, Estado inicial vazio Desktop/Mobile; confirmação e resultado da inativação (script 923). Revisados visualmente: Listagem Desktop; os demais conforme o script.
- Pendência visual menor: na listagem desktop "Inativar" fica 28 px abaixo de Editar/Agendar.

### §12 HU15 Oficinas — done
- L0 vazio real, L1 após salvar com busca/filtro de ambiente e Ver detalhe/Editar/Agendar; F1 com materiais; A2 item repetido marca o existente; S1–S3 renomeados para D1–D3 (detalhe somente leitura) Desktop/Mobile (script 925). Revisado visualmente: L1 Desktop; os demais conforme o script.

### §13 Caixas de oficina — done (orquestrador)
- 9 boards (script 909): Lista, Transferir, Sucesso, Nova caixa (Desktop/Mobile) e Transferir · Erro Desktop. Destino único "Local de destino"; contagem "5 posições · 18 caixas · 4 tipos".
- Ajustes: Origem somente leitura sem chevron e com fundo cinza; "transferência atômica" → "transferidas juntas"; ajuda "O nome deve ser único no catálogo."; ícone pacote no menu.
- Correção de infraestrutura: a variante do Menu lateral é `Perfil: Controlador` (901 e 909/911 usavam "Controlador de estoque").

### Medium restantes — done (orquestrador)
- §1 Login: novo **00 · Login · Erro · Mobile**; o erro desktop usa o mesmo texto de acesso do mobile (sem "Use Sair na barra superior") — script 930.
- §4 Unidades: "Permite fração" na tabela vira texto Sim/Não (alteração só em Editar); nota sobre saldo fracionado, arquivar sem uso e mesclar duplicadas — script 931.
- §4 Ícones: origem do novo ícone (biblioteca aprovada, SVG monocromático, preto na etiqueta) — 931.
- §3 Ambientes: prefixo duplicado com borda e mensagem de erro (prefixo continua opcional: Estoque Educativo não tem) — 931/932.

### Polimento — códigos de tela fora da interface — done (orquestrador)
- ~95 textos visíveis ao usuário citavam códigos (T11, T30, T50/T34…). Substituídos por nomes de ações/telas em todo o page Telas e nos scripts-fonte (script 933, lista de substituições no próprio arquivo) e 22 rótulos de botão "Ação · T##" (script 934). Varredura final: 0 ocorrências.

### Layout — done (orquestrador)
- Snapshot Penpot "Antes do layout dos casos de uso 2026-11-26". Regra web → mobile(s) por linha, agora com 13 grupos novos (Dashboard, T14, T52, T31, T32, T34, T01, T10, T11, T12, T50, T54, T63) antes do Arquivo; tablet tratado como par do desktop.
- Geradores em `penpot/logs-uc-layout/` (cópias de logs-task8 com grupos novos); scripts 805 (apply), 806 (rótulos), 807 (remove rótulos por linha antigos). Verificação: 192 boards, 30 linhas, 28 rótulos, 0 sobreposições.

## Encaminhamentos para worker B

- **T20 · Detalhe do item:** `Transferir` → T31; `Ver histórico` / `Ver histórico de movimentações` → T34, com item/local e origem de retorno pré-preenchidos.
- **HU12:** transferência → T31; baixa patrimonial → T32; histórico → T34.
- **HU14:** `Agendar oficina` → T11 com turma pré-preenchida; consumo → T50/T34.
- **HU15:** aba/ações `Agenda` e `Agendar realização` → T10/T11; liberação → T12; formulário → T01; insuficiência planejada → T14 e T31/T30.
- **HU03 / Visão geral:** dashboard operacional e T14/T52 são telas novas do worker B; as explicações de permissões permanecem como ajuda.

## Estado dos achados

| Seção | High | Medium | Low |
|---|---|---|---|
| §1 Login + HU03 | done | done | partially (texto de permissões mantido como ajuda) |
| §2 T60 Usuários | done | done | not done |
| §3 T61 Ambientes/campos | done | done | not done |
| §4 Cadastros auxiliares | — | done | not done |
| §5 HU09/T22 | done | done | partially |
| §6 HU11 | done | done | partially |
| §7 HU12 | done | done | partially |
| §8 T20 | done | done | partially |
| §9 T30 | done | done | partially |
| §10 T62 | done | done | partially |
| §11 HU14 | done | done | partially |
| §12 HU15 | done | done | partially |
| §13 Caixas | done | done | partially |
| Telas faltantes (T01, T10–T12, T14, T31, T32, T34, T50, T52, T54, T63, Dashboard) | done (worker B) | — | — |

Low: aplicados quando faziam parte do mesmo board; os demais Low do relatório ficam como lista para decisão do produto.
