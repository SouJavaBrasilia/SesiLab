---
type: indice
---

# Fluxos

Cada página conta um caminho de ponta a ponta: os passos, as telas que aparecem no caminho, as regras que decidem o comportamento e o que ainda está em aberto. Leia o fluxo antes de mexer em uma tela ou regra que ele atravessa.

## Fluxos principais

| Fluxo | Quando usar | Começa em |
|---|---|---|
| [F1 — Oficina com turma](oficina-com-turma.md) | Agendar uma oficina com turma, liberar o formulário, retirar no totem e encerrar. | Agenda e painel de insuficiência. |
| [F3 — Entrada e reposição](entrada-reposicao.md) | Material chega ao estoque, entrada, lote e saldo atualizado. | Entrada de estoque. |
| [F3a — Estoque baixo](estoque-baixo.md) | Do alerta à reposição de item abaixo do mínimo ou zerado. | Painel de alertas. |
| [Transferência entre locais](transferencia.md) | Mover material entre locais, avulso ou em massa. | Transferência. |
| [Carga inicial pelas planilhas](importacao-planilhas.md) | Envio, validação, correção de pendências e confirmação do lote. | Importação das planilhas. |
| [Login](login.md) | Entrar, errar a senha, recuperar o acesso e usuário inativo. | Tela de login. |
| [F4 — Inventário](inventario.md) | Conferência periódica de um local e ajuste das divergências. | Inventário (fase 2). |

## Como ler um fluxo

- Os passos apontam para a tela e para a regra que vale em cada etapa.
- O diagrama resume a ordem e os desvios.
- O que as fontes ainda não responderam fica em `Em aberto` e não deve ser decidido na implementação.

## Relacionados

- [Telas](../telas/index.md): catálogo das telas do Penpot.
- [Fluxo de trabalho](../fluxo-de-trabalho.md): como a wiki e o projeto se organizam.
- [Decisões](../decisoes.md): o que já está decidido e o que está em aberto.
