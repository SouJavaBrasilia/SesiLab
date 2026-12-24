# Resumo dos ajustes de casos de uso — protótipo SesiLab (Penpot)

> **Relatório antigo, só como histórico. Não é requisito.** Parte do que está aqui foi desfeita depois (por exemplo, as telas de Caixas de oficina, pela #17). Antes de mudar algo, leia [DECISOES.md](../DECISOES.md).

Data: 26/11/2026 · Arquivo: cópia do protótipo no Penpot, página "Telas"
Base: relatório de avaliação de casos de uso (report-use-cases.md). Detalhes no log `docs/2026-12-23-review-bruno/use-case-fixes-A.md` e `docs/2026-12-23-review-bruno/use-case-fixes-B.md`.

## Visão geral

- Todos os achados de impacto **Alto** e **Médio** foram corrigidos.
- **13 telas novas** foram criadas para completar a jornada do usuário.
- As telas foram **reorganizadas** no canvas: cada tela web fica ao lado da versão mobile.
- Os achados de impacto **Baixo** ficaram, na maior parte, para decisão do produto.
- Antes de cada etapa grande foi salvo um snapshot no Penpot, para permitir voltar atrás.

## Ajustes nas telas existentes

| Fluxo | O que mudou |
|---|---|
| Login e acesso | Nova tela de erro de login no mobile; mensagens de erro revisadas; fluxo "Recuperar acesso" no mobile (5 telas). |
| Ambientes e cadastros auxiliares (T61) | Tabela de unidades mostra "Sim/Não" em vez de botões ativos; nota sobre arquivar e mesclar unidades; orientação sobre como enviar novos ícones; erro de prefixo duplicado (o prefixo continua opcional). |
| Item consumível (HU11) | "Item" passou a "Nome do item"; removidos campos sem uso (código do fabricante/fornecedor, link do conteúdo, situação e datas no cadastro); "Registrar entrada" só depois de salvar; estoque mínimo herdado da categoria; novos estados "Salvo" e "Possível duplicidade". |
| Item patrimonial (HU12) | Mesma limpeza; nº de patrimônio só aqui; ações Transferir, Baixa e Histórico ligadas às telas novas; estados "Salvo" e "Possível duplicidade". |
| Importação das planilhas (T62) | Importação parcial e retomável. |
| Locais e conteúdo do local / etiqueta | Ajustes de campos e textos. |
| Catálogo de itens (T20) | Situação do cadastro (Ativo/Inativo) separada da situação do estoque; filtro por local; estados de catálogo vazio, sem resultados, erro de carregamento e sucesso/falha na exportação. |
| Turmas (HU14) | Telas de edição, erro no formulário e lista vazia; consumo exibido como data · oficina · quantidade. |
| Oficinas (HU15) | Lista vazia real, lista após salvar, tela de detalhe somente leitura, correção de item repetido. |
| Caixas de oficina | 9 telas montadas; origem somente leitura na transferência, textos mais claros e ícone correto. |

## Telas novas

Login/recuperar acesso, Dashboard, Alertas (T14), Posição de estoque (T52), Transferência (T31), Saída/ajuste/baixa (T32), Histórico de movimentações (T34) e as telas T01, T10, T11, T12, T50, T54 e T63.

## Textos da interface

Códigos internos de tela (por exemplo "Agendar · T11" ou "entrada em T30") apareciam em cerca de 117 textos e botões. Agora aparecem os nomes das ações e das telas. Uma verificação final não encontrou nenhum código restante.

## Organização do canvas

- 192 telas em 30 linhas, com 28 rótulos de grupo e nenhuma sobreposição.
- Cada tela web vem seguida da versão mobile (ou tablet).
- As telas novas ganharam grupos próprios, antes da área de arquivo.

## Pendências

1. A maior parte dos achados de impacto Baixo, para decisão do produto.
2. Na lista de Turmas (desktop), o botão "Inativar" está 28 px abaixo das outras ações.
3. A pasta de exportações (`penpot/exports/uc/`) ainda tem algumas imagens antigas duplicadas. A versão mais recente de cada tela é a válida.
