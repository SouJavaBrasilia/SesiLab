---
type: dominio
dominio: cadastros
---

# Cadastros

[Índice](../index.md)

## Comece aqui

| Tipo de tarefa | Hub |
|---|---|
| Mudar ambiente: nome, tipo (interno ou depósito externo), prefixo ou inativação | [Ambientes](ambientes/ambientes.md) |
| Mudar local, tipo de local, categoria de local ou ícone | [Locais, tipos, categorias e mapa](locais/locais.md) |
| Mudar o mapa, a etiqueta com QR Code ou as caixas de oficina | [Locais, tipos, categorias e mapa](locais/locais.md) |
| Mudar unidade de medida, permissão de fração ou categoria de item | [Unidades de medida e categorias de item](unidades-categorias/unidades-categorias.md) |
| Mudar totem (tablet): ambiente vinculado, pareamento, situação ou conexão | [Totens](totens/totens.md) |

## Funcionalidades

| Funcionalidade | O que é |
|---|---|
| [Ambientes](ambientes/ambientes.md) | Primeiro nível onde ficam os locais, como Maker, Biomaker e Depósito externo. |
| [Locais, tipos, categorias e mapa](locais/locais.md) | Cadastro dos locais físicos de armazenamento, com lista filtrável, etiqueta e mapa de ambientes. |
| [Unidades de medida e categorias de item](unidades-categorias/unidades-categorias.md) | Unidades com sigla opcional e permissão de fração, e categorias que agrupam os itens. |
| [Totens](totens/totens.md) | Tablets dos ambientes, usados pelos participantes para registrar retiradas, sem login. |

## Como funciona

Os locais seguem a hierarquia Ambiente → Tipo de local → Local. Todo local pertence a um [ambiente](ambientes/ambientes.md), e o [local](locais/locais.md) é o último nível. O Administrador mantém ambientes, tipos, categorias de local e ícones. O Controlador de estoque e o Administrador cadastram os locais. Caixas de oficina são locais do tipo Caixa, sem tela própria.

As [unidades e categorias de item](unidades-categorias/unidades-categorias.md) são mantidas pelo Administrador e usadas no [cadastro de itens](../estoque/itens/itens.md). A permissão de fração da unidade define o formato das quantidades nas entradas e movimentações. A categoria de item não tem estoque mínimo desde a #21.

O ambiente também vale fora do estoque. O Administrador vincula cada [totem](totens/totens.md) a um ambiente, e isso define quais itens aparecem na retirada. O formulário só abre com uma oficina liberada nesse ambiente. Depósitos externos não recebem oficinas.
