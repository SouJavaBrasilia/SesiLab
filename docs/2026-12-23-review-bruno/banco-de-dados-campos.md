# SesiLab · Campos das telas → banco de dados

23/12/2026 · lido do arquivo **web** do Penpot: 275 telas e 58 janelas; contando uma vez as versões desktop, mobile e tablet, são 209.

O modelo tem 26 tabelas e 197 colunas. Os diagramas estão no servidor UML, projeto "SesiLab · Banco de dados"; o `.puml` de cada um está em [diagrams/](diagrams/). As tabelas e as regras em PostgreSQL estão em [banco-de-dados.sql](banco-de-dados.sql).

## 1. Campo por campo

| Tela | Onde aparece | Campo | Tipo | Coluna do banco |
|---|---|---|---|---|
| 00 | 00 · Login | Usuário | campo | `usuario.login` |
| 00 | 00 · Login | Senha | campo | `usuario.senha_hash` |
| 00 | 00 · Recuperar acesso · Nova senha | Nova senha * | campo | `usuario.senha_hash` |
| 00 | 00 · Recuperar acesso · Nova senha | Confirmar nova senha * | campo | `usuario.senha_hash` |
| Caixas de oficina | Caixas de oficina · Detalhe | Local | coluna de tabela | `local.codigo` |
| Caixas de oficina | Caixas de oficina · Detalhe | Ambiente | coluna de tabela | `ambiente.nome` |
| Caixas de oficina | Caixas de oficina · Detalhe | Quantidade | coluna de tabela | `saldo.quantidade` |
| Caixas de oficina | Caixas de oficina · Detalhe | Ações | coluna de tabela | *só da tela, não gravado* |
| Caixas de oficina | Caixas de oficina · Lista | Caixa | coluna de tabela | `item.nome` |
| Caixas de oficina | Caixas de oficina · Lista | Ambiente · tipo | coluna de tabela | `ambiente.nome` |
| Caixas de oficina | Caixas de oficina · Nova caixa | Nome da caixa * | campo | `item.nome` |
| Caixas de oficina | Caixas de oficina · Nova caixa | Unidade * | campo | `item.unidade_id` |
| Caixas de oficina | Caixas de oficina · Nova caixa | Descrição (opcional) | campo | `item.descricao` |
| Caixas de oficina | Caixas de oficina · Transferir | Origem (somente leitura) | campo | `movimentacao.local_origem_id` |
| Caixas de oficina | Caixas de oficina · Transferir | Local de destino * | campo | `movimentacao.local_destino_id` |
| Caixas de oficina | Caixas de oficina · Transferir | Quantidade de caixas * | campo | `movimentacao.quantidade` |
| T23 | Cadastro de locais | Local | coluna de tabela | `local.codigo` |
| T23 | Cadastro de locais | Tipo | coluna de tabela | `local.tipo_local_id` |
| T23 | Cadastro de locais | Categoria · ícone | coluna de tabela | `local.categoria_local_id`, `local.icone_id` |
| T23 | Cadastro de locais | Resumo | coluna de tabela | `local.resumo_conteudo` |
| T23 | Cadastro de locais | Ações | coluna de tabela | *só da tela, não gravado* |
| T23 | Editar local | Código * | campo | `local.codigo` |
| T23 | Editar local | Ambiente * | campo | `local.ambiente_id` |
| T23 | Editar local | Tipo de local * | campo | `local.tipo_local_id` |
| T23 | Editar local | Acesso * | campo | `local.acesso` |
| T23 | Editar local | Categoria * | campo | `local.categoria_local_id` |
| T23 | Editar local | Ícone * | campo | `local.icone_id` |
| T23 | Editar local | Resumo do conteúdo (opcional) | campo | `local.resumo_conteudo` |
| T23 | Editar local | Observações (opcional) | campo | `local.observacoes` |
| T23 | Editar local | Link de conteúdo (opcional) | campo | `local.link_conteudo` |
| T21 | Novo item · Campos obrigatórios | Nome do item * | campo | `item.nome` |
| T21 | Novo item · Campos obrigatórios | Unidade * | campo | `item.unidade_id` |
| T21 | Novo item · Campos obrigatórios | Categoria (opcional) | campo | `item.categoria_item_id` |
| T21 | Novo item · Campos obrigatórios | Validade * | campo | `item.perecivel` |
| T21 | Novo item · Campos obrigatórios | Estoque mínimo (opcional) | campo | `item.estoque_minimo` |
| T21 | Novo item · Campos obrigatórios | Local sugerido (opcional) | campo | `item.local_sugerido_id` |
| T21 | Novo item · Campos obrigatórios | Último inventário | campo | *calculado, não gravado* |
| T21 | Novo item · Campos obrigatórios | Descrição (opcional) | campo | `item.descricao` |
| T21 | Novo item · Campos obrigatórios | Foto (opcional) | campo | `item.foto` |
| T21 | Novo item · Campos obrigatórios | Situação * | campo | `item.ativo` |
| T21 | Novo item · Campos obrigatórios | Cód. Protheus (opcional) | campo | `item.cod_protheus` |
| T21 | Novo item · Campos obrigatórios | Referência (opcional) | campo | `item.referencia` |
| T21 | Novo item · Patrimônio | Nº de patrimônio | campo | *só da tela, não gravado* |
| T40 | 01 · Lista de turmas | Turma | coluna de tabela | `turma.nome` |
| T40 | 01 · Lista de turmas | Instituição | coluna de tabela | `turma.instituicao` |
| T40 | 01 · Lista de turmas | Responsável | coluna de tabela | `turma.responsavel` |
| T40 | 01 · Lista de turmas | Último consumo | coluna de tabela | *calculado, não gravado* |
| T40 | 01 · Lista de turmas | Ações | coluna de tabela | *só da tela, não gravado* |
| T40 | 02 · Cadastro de turma | Nome da turma * | campo | `turma.nome` |
| T40 | 02 · Cadastro de turma | Instituição (opcional) | campo | `turma.instituicao` |
| T40 | 02 · Cadastro de turma | Responsável (opcional) | campo | `turma.responsavel` |
| T40 | 02 · Cadastro de turma | E-mail de contato (opcional) | campo | `turma.email_contato` |
| T41 | A0 · Selecionar ambiente | Nome da oficina * | campo | `oficina.nome` |
| T41 | A0 · Selecionar ambiente | Ambiente * | campo | `oficina.ambiente_id` |
| T41 | A0 · Selecionar ambiente | Descrição (opcional) | campo | `oficina.descricao` |
| T41 | E1 · Item repetido | Material e quantidade | campo | `oficina_material.item_id`, `oficina_material.quantidade_prevista` |
| T41 | L1 · Oficinas após salvar | Oficina · ambiente | coluna de tabela | `oficina.nome`, `oficina.ambiente_id` |
| T41 | L1 · Oficinas após salvar | Materiais por realização | coluna de tabela | `oficina_material.item_id` |
| T41 | L1 · Oficinas após salvar | Próxima realização | coluna de tabela | *calculado, não gravado* |
| T41 | L1 · Oficinas após salvar | Ações | coluna de tabela | *só da tela, não gravado* |
| Inventário | Inventário · Conferência do local | Item | coluna de tabela | `inventario_item.item_id` |
| Inventário | Inventário · Conferência do local | Lote | coluna de tabela | `inventario_item.lote_id` |
| Inventário | Inventário · Conferência do local | No sistema | coluna de tabela | `inventario_item.quantidade_sistema` |
| Inventário | Inventário · Conferência do local | Contado | coluna de tabela | `inventario_item.quantidade_contada` |
| Inventário | Inventário · Conferência do local | Diferença | coluna de tabela | *calculado, não gravado* |
| Inventário | Inventário · Conferência do local | Situação | coluna de tabela | *calculado, não gravado* |
| T61 | Janela · Ambientes · Editar | Nome * | campo | `ambiente.nome` |
| T61 | Janela · Ambientes · Editar | Tipo * | campo | `ambiente.tipo` |
| T61 | Janela · Ambientes · Editar | Prefixo (opcional) | campo | `ambiente.prefixo` |
| Caixas de oficina | Janela · Baixa de caixas | Local * | campo | `movimentacao.local_origem_id` |
| Caixas de oficina | Janela · Baixa de caixas | Motivo * | campo | `movimentacao.motivo` |
| T61 | Janela · Categorias de item · Editar | Nome * | campo | `categoria_item.nome` |
| T61 | Janela · Categorias de local · Editar | Nome * | campo | `categoria_local.nome` |
| T34 | Janela · Estornar movimentação | Motivo * | campo | `movimentacao.motivo_estorno` |
| T11 | Janela · Nova turma | Nome da turma * | campo | `turma.nome` |
| T11 | Janela · Nova turma | Instituição (opcional) | campo | `turma.instituicao` |
| T11 | Janela · Nova turma | Responsável (opcional) | campo | `turma.responsavel` |
| T11 | Janela · Nova turma | E-mail de contato (opcional) | campo | `turma.email_contato` |
| T61 | Janela · Tipos de local · Editar | Nome * | campo | `tipo_local.nome` |
| T63 | Janela · Totens · Editar | Nome do totem * | campo | `totem.nome` |
| T63 | Janela · Totens · Editar | Ambiente * | campo | `totem.ambiente_id` |
| T61 | Janela · Unidades · Editar | Nome * | campo | `unidade.nome` |
| T61 | Janela · Unidades · Editar | Sigla * | campo | `unidade.sigla` |
| T61 | Janela · Unidades · Editar | Permite fração * | campo | `unidade.permite_fracao` |
| T61 | Janela · Ícones · Editar | Nome * | campo | `icone.nome` |
| T61 | Janela · Ícones · Editar | Arquivo SVG * | campo | `icone.arquivo_svg` |
| Movimentações | Movimentações · Início | Data e hora | coluna de tabela | `movimentacao.registrada_em` |
| Movimentações | Movimentações · Início | Tipo | coluna de tabela | `movimentacao.tipo` |
| Movimentações | Movimentações · Início | Item | coluna de tabela | `movimentacao.item_id` |
| Movimentações | Movimentações · Início | Quantidade | coluna de tabela | `movimentacao.quantidade` |
| Movimentações | Movimentações · Início | Local | coluna de tabela | `movimentacao.local_origem_id`, `movimentacao.local_destino_id` |
| Movimentações | Movimentações · Início | Usuário | coluna de tabela | `movimentacao.usuario_id` |
| T01 | Formulário de retirada · Estoque insuficiente | Quantidade * | campo | `movimentacao.quantidade`, `tentativa_bloqueada.quantidade_solicitada` |
| T10 | Agenda · Lista | Data e horário | coluna de tabela | `agendamento.data`, `agendamento.hora_inicio`, `agendamento.hora_fim` |
| T10 | Agenda · Lista | Turma e oficina | coluna de tabela | `agendamento.turma_id`, `agendamento.oficina_id` |
| T10 | Agenda · Lista | Ambiente | coluna de tabela | `agendamento.ambiente_id` |
| T10 | Agenda · Lista | Totem | coluna de tabela | `agendamento.totem_id` |
| T10 | Agenda · Lista | Materiais | coluna de tabela | *calculado, não gravado* |
| T10 | Agenda · Lista | Status | coluna de tabela | `agendamento.status` |
| T10 | Agenda · Lista | Ações | coluna de tabela | *só da tela, não gravado* |
| T11 | Agendar oficina · Hora de fim inválida | Turma * | campo | `agendamento.turma_id` |
| T11 | Agendar oficina · Hora de fim inválida | Oficina * | campo | `agendamento.oficina_id` |
| T11 | Agendar oficina · Hora de fim inválida | Ambiente * | campo | `agendamento.ambiente_id` |
| T11 | Agendar oficina · Hora de fim inválida | Data * | campo | `agendamento.data` |
| T11 | Agendar oficina · Hora de fim inválida | Hora de início * | campo | `agendamento.hora_inicio` |
| T11 | Agendar oficina · Hora de fim inválida | Hora de fim * | campo | `agendamento.hora_fim` |
| T11 | Agendar oficina · Hora de fim inválida | Totem | campo | `agendamento.totem_id` |
| T11 | Agendar oficina · Hora de fim inválida | Situação | campo | `agendamento.status` |
| T12 | Liberar e encerrar realização · Encerrar e revisar consumo | Turma | campo | `agendamento.turma_id` |
| T12 | Liberar e encerrar realização · Encerrar e revisar consumo | Oficina | campo | `agendamento.oficina_id` |
| T12 | Liberar e encerrar realização · Encerrar e revisar consumo | Ambiente e totem | campo | `agendamento.ambiente_id`, `agendamento.totem_id` |
| T12 | Liberar e encerrar realização · Encerrar e revisar consumo | Status | campo | `agendamento.status` |
| T12 | Liberar e encerrar realização · Encerrar e revisar consumo | Liberado por | campo | `agendamento.liberado_por_id`, `agendamento.liberado_em` |
| T12 | Liberar e encerrar realização · Encerrar e revisar consumo | Horário | campo | `agendamento.hora_inicio`, `agendamento.hora_fim` |
| T12 | Liberar e encerrar realização · Liberar formulário | Ambiente | campo | `agendamento.ambiente_id` |
| T12 | Liberar e encerrar realização · Liberar formulário | Data | campo | `agendamento.data` |
| T12 | Liberar e encerrar realização · Liberar formulário | Totem de destino | campo | `agendamento.totem_id` |
| T12 | Liberar e encerrar realização · Liberar formulário | Formulário | campo | *só da tela, não gravado* |
| T13 | Acompanhamento ao vivo | Hora | coluna de tabela | `movimentacao.registrada_em`, `tentativa_bloqueada.registrada_em` |
| T13 | Acompanhamento ao vivo | Item e local | coluna de tabela | `movimentacao.item_id`, `movimentacao.local_origem_id` |
| T13 | Acompanhamento ao vivo | Quantidade | coluna de tabela | `movimentacao.quantidade`, `tentativa_bloqueada.quantidade_solicitada` |
| T13 | Acompanhamento ao vivo | Situação | coluna de tabela | *calculado, não gravado* |
| T13 | Acompanhamento ao vivo | Saldo do local | coluna de tabela | `saldo.quantidade`, `tentativa_bloqueada.saldo_no_momento` |
| T14 | Painel de alertas · Estoque + oficinas + validade | Prioridade | coluna de tabela | *calculado, não gravado* |
| T14 | Painel de alertas · Estoque + oficinas + validade | Alerta | coluna de tabela | *calculado, não gravado* |
| T14 | Painel de alertas · Estoque + oficinas + validade | Ambiente / local | coluna de tabela | *calculado, não gravado* |
| T14 | Painel de alertas · Estoque + oficinas + validade | Oficina / período | coluna de tabela | *calculado, não gravado* |
| T14 | Painel de alertas · Estoque + oficinas + validade | Situação | coluna de tabela | *calculado, não gravado* |
| T20 | Catálogo de itens | Item · código | coluna de tabela | `item.nome`, `item.codigo` |
| T20 | Catálogo de itens | Categoria | coluna de tabela | `item.categoria_item_id` |
| T20 | Catálogo de itens | Tipo | coluna de tabela | `item.tipo` |
| T20 | Catálogo de itens | Saldo total | coluna de tabela | *calculado, não gravado* |
| T20 | Catálogo de itens | Locais | coluna de tabela | *calculado, não gravado* |
| T20 | Catálogo de itens | Situação | coluna de tabela | *calculado, não gravado* |
| T20 | Catálogo de itens | Cadastro | coluna de tabela | `item.ativo` |
| T20 | Catálogo de itens | Ações | coluna de tabela | *só da tela, não gravado* |
| T20 | Detalhe do item | Local · ambiente | coluna de tabela | `saldo.local_id` |
| T20 | Detalhe do item | Quantidade | coluna de tabela | `saldo.quantidade` |
| T20 | Detalhe do item | Lotes / validade | coluna de tabela | `saldo.lote_id`, `lote.validade` |
| T20 | Detalhe do item | Situação do item | coluna de tabela | *calculado, não gravado* |
| T20 | Detalhe do item | Data | coluna de tabela | `movimentacao.registrada_em` |
| T20 | Detalhe do item | Movimentação | coluna de tabela | `movimentacao.tipo` |
| T20 | Detalhe do item | Local | coluna de tabela | `saldo.local_id` |
| T20 | Detalhe do item | Usuário | coluna de tabela | `movimentacao.usuario_id` |
| T20 | Detalhe do patrimônio | Nº de patrimônio | coluna de tabela | `bem_patrimonial.numero_patrimonio` |
| T20 | Detalhe do patrimônio | Local | coluna de tabela | `bem_patrimonial.local_id` |
| T20 | Detalhe do patrimônio | Situação | coluna de tabela | `bem_patrimonial.situacao` |
| T20 | Detalhe do patrimônio | Última movimentação | coluna de tabela | *calculado, não gravado* |
| T20 | Importar CSV · Arquivo | Arquivo CSV * | campo | `importacao_arquivo.nome` |
| T20 | Importar CSV · Conferência | Linha | coluna de tabela | `importacao_linha.numero` |
| T20 | Importar CSV · Conferência | Item | coluna de tabela | `importacao_linha.dados_originais`, `importacao_linha.item_id` |
| T20 | Importar CSV · Conferência | Ação | coluna de tabela | `importacao_linha.acao` |
| T20 | Importar CSV · Conferência | De → para | coluna de tabela | `importacao_linha.dados_originais` |
| T20 | Importar CSV · Conferência | Resultado | coluna de tabela | `importacao_linha.status` |
| T20 | Importar CSV · Conferência | Detalhe | coluna de tabela | `importacao_linha.problema` |
| T22 | Conteúdo do local | Item | coluna de tabela | `saldo.item_id` |
| T22 | Conteúdo do local | Tipo | coluna de tabela | `item.tipo` |
| T22 | Conteúdo do local | Categoria | coluna de tabela | `item.categoria_item_id` |
| T22 | Conteúdo do local | Quantidade | coluna de tabela | `saldo.quantidade` |
| T22 | Conteúdo do local | Próxima validade · lotes | coluna de tabela | `lote.validade` |
| T22 | Conteúdo do local | Situação do item | coluna de tabela | *calculado, não gravado* |
| T22 | Conteúdo do local | Ações | coluna de tabela | *só da tela, não gravado* |
| T22 | Etiqueta do local | Quantidade de etiquetas | campo | *só da tela, não gravado* |
| T30 | Entrada de caixa de oficina | Caixa * | campo | `movimentacao.item_id` |
| T30 | Entrada de caixa de oficina | Local * | campo | `movimentacao.local_destino_id` |
| T30 | Entrada de caixa de oficina | Quantidade de caixas * | campo | `movimentacao.quantidade` |
| T30 | Entrada de caixa de oficina | Observação (opcional) | campo | `movimentacao.observacao` |
| T30 | Entrada de material | Quantidade * | campo | `movimentacao.quantidade` |
| T30 | Entrada de material | Validade (opcional) | campo | `lote.validade` |
| T30 | Entrada de material | Observação | campo | `movimentacao.observacao` |
| T30 | Entrada de material | Nome do item * | campo | `movimentacao.item_id` |
| T30 | Entrada de patrimônio | Quantidade de peças * | campo | *calculado, não gravado* |
| T30 | Entrada de patrimônio | Nº de patrimônio · peça 1 * | campo | `bem_patrimonial.numero_patrimonio` |
| T30 | Entrada de patrimônio | Nº de patrimônio · peça 2 * | campo | `bem_patrimonial.numero_patrimonio` |
| T30 | Entrada · Sucesso | Local | coluna de tabela | `saldo.local_id` |
| T30 | Entrada · Sucesso | Ambiente | coluna de tabela | `local.ambiente_id` |
| T30 | Entrada · Sucesso | Quantidade | coluna de tabela | `saldo.quantidade` |
| T30 | Entrada · Sucesso | Lotes/validade | coluna de tabela | `saldo.lote_id`, `lote.validade` |
| T30 | Entrada · Sucesso | Data | coluna de tabela | `movimentacao.registrada_em` |
| T30 | Entrada · Sucesso | Movimentação | coluna de tabela | `movimentacao.tipo` |
| T30 | Entrada · Sucesso | Usuário | coluna de tabela | `movimentacao.usuario_id` |
| T31 | Transferência de patrimônio | Item * | campo | `movimentacao.item_id` |
| T31 | Transferência de patrimônio | Nº de patrimônio * | campo | `movimentacao.bem_patrimonial_id` |
| T31 | Transferência de patrimônio | Local de origem | campo | `movimentacao.local_origem_id` |
| T31 | Transferência de patrimônio | Local de destino * | campo | `movimentacao.local_destino_id` |
| T31 | Transferência de patrimônio | Observação (opcional) | campo | `movimentacao.observacao` |
| T31 | Transferência entre locais · Formulário + resumo | Lote | campo | `movimentacao.lote_id` |
| T31 | Transferência entre locais · Formulário + resumo | Local de origem * | campo | `movimentacao.local_origem_id` |
| T31 | Transferência entre locais · Formulário + resumo | Quantidade * | campo | `movimentacao.quantidade` |
| T32 | Ajuste e baixa · Ajuste de contagem | Item * | campo | `movimentacao.item_id` |
| T32 | Ajuste e baixa · Ajuste de contagem | Local * | campo | `movimentacao.local_origem_id`, `movimentacao.local_destino_id` |
| T32 | Ajuste e baixa · Ajuste de contagem | Lote * | campo | `movimentacao.lote_id` |
| T32 | Ajuste e baixa · Ajuste de contagem | Quantidade contada * | campo | `movimentacao.quantidade_contada` |
| T32 | Ajuste e baixa · Ajuste de contagem | Motivo * | campo | `movimentacao.motivo` |
| T32 | Ajuste e baixa · Ajuste de contagem | Observação (opcional) | campo | `movimentacao.observacao` |
| T32 | Ajuste e baixa · Baixa com motivo | Quantidade * | campo | `movimentacao.quantidade` |
| T32 | Ajuste e baixa · Baixa patrimonial | Nº de patrimônio * | campo | `movimentacao.bem_patrimonial_id` |
| T34 | Detalhe da movimentação | Data e hora | coluna de tabela | `movimentacao.registrada_em` |
| T34 | Detalhe da movimentação | Tipo | coluna de tabela | `movimentacao.tipo` |
| T34 | Detalhe da movimentação | Item | coluna de tabela | `movimentacao.item_id` |
| T34 | Detalhe da movimentação | Quantidade | coluna de tabela | `movimentacao.quantidade` |
| T34 | Detalhe da movimentação | Origem → destino | coluna de tabela | `movimentacao.local_origem_id`, `movimentacao.local_destino_id` |
| T34 | Detalhe da movimentação | Turma / agendamento | coluna de tabela | `movimentacao.agendamento_id` |
| T34 | Detalhe da movimentação | Usuário | coluna de tabela | `movimentacao.usuario_id` |
| T50 | Consumo por turma e agendamento · C-014 | Hora | coluna de tabela | `movimentacao.registrada_em` |
| T50 | Consumo por turma e agendamento · C-014 | Item | coluna de tabela | `movimentacao.item_id` |
| T50 | Consumo por turma e agendamento · C-014 | Categoria | coluna de tabela | `item.categoria_item_id` |
| T50 | Consumo por turma e agendamento · C-014 | Quantidade | coluna de tabela | `movimentacao.quantidade` |
| T50 | Consumo por turma e agendamento · C-014 | Local | coluna de tabela | `movimentacao.local_origem_id` |
| T50 | Consumo por turma e agendamento · C-014 | Registro | coluna de tabela | `movimentacao.usuario_id` |
| T51 | Consumo por oficina | Oficina | coluna de tabela | *calculado, não gravado* |
| T51 | Consumo por oficina | Realizações | coluna de tabela | *calculado, não gravado* |
| T51 | Consumo por oficina | Itens por realização | coluna de tabela | *calculado, não gravado* |
| T51 | Consumo por oficina | Material mais usado | coluna de tabela | *calculado, não gravado* |
| T51 | Consumo por oficina | Previsto × real | coluna de tabela | *calculado, não gravado* |
| T51 | Consumo por oficina | Ações | coluna de tabela | *só da tela, não gravado* |
| T52 | Posição de estoque · Por ambiente e local | Item | coluna de tabela | `saldo.item_id` |
| T52 | Posição de estoque · Por ambiente e local | Ambiente / local | coluna de tabela | `saldo.local_id`, `local.ambiente_id` |
| T52 | Posição de estoque · Por ambiente e local | Unidade | coluna de tabela | `item.unidade_id` |
| T52 | Posição de estoque · Por ambiente e local | Saldo | coluna de tabela | `saldo.quantidade` |
| T52 | Posição de estoque · Por ambiente e local | Mínimo | coluna de tabela | `item.estoque_minimo` |
| T52 | Posição de estoque · Por ambiente e local | Próxima validade | coluna de tabela | `lote.validade` |
| T52 | Posição de estoque · Por ambiente e local | Situação no local | coluna de tabela | *calculado, não gravado* |
| T53 | Tentativas bloqueadas por período | Item e local | coluna de tabela | *calculado, não gravado* |
| T53 | Tentativas bloqueadas por período | Tentativas | coluna de tabela | *calculado, não gravado* |
| T53 | Tentativas bloqueadas por período | Pedido | coluna de tabela | *calculado, não gravado* |
| T53 | Tentativas bloqueadas por período | Disponível | coluna de tabela | *calculado, não gravado* |
| T53 | Tentativas bloqueadas por período | Oficina e turma | coluna de tabela | *calculado, não gravado* |
| T53 | Tentativas bloqueadas por período | Situação hoje | coluna de tabela | *calculado, não gravado* |
| T54 | Auditoria · Eventos + responsáveis | Data e hora | coluna de tabela | `evento_auditoria.ocorrido_em` |
| T54 | Auditoria · Eventos + responsáveis | Usuário | coluna de tabela | `evento_auditoria.usuario_id` |
| T54 | Auditoria · Eventos + responsáveis | Ação | coluna de tabela | `evento_auditoria.acao` |
| T54 | Auditoria · Eventos + responsáveis | Objeto | coluna de tabela | `evento_auditoria.entidade`, `evento_auditoria.entidade_id` |
| T54 | Auditoria · Eventos + responsáveis | Contexto | coluna de tabela | `evento_auditoria.contexto`, `evento_auditoria.ambiente_id` |
| T54 | Auditoria · Eventos + responsáveis | Origem | coluna de tabela | `evento_auditoria.origem`, `evento_auditoria.totem_id` |
| T60 | Cadastro de usuário · Após salvar | Nome / login | coluna de tabela | `usuario.nome`, `usuario.login` |
| T60 | Cadastro de usuário · Após salvar | Perfil | coluna de tabela | `usuario.perfil` |
| T60 | Cadastro de usuário · Após salvar | Situação | coluna de tabela | `usuario.ativo` |
| T60 | Cadastro de usuário · Após salvar | Ações | coluna de tabela | *só da tela, não gravado* |
| T60 | Cadastro de usuário · Login repetido | Nome completo * | campo | `usuario.nome` |
| T60 | Cadastro de usuário · Login repetido | Login * | campo | `usuario.login` |
| T60 | Cadastro de usuário · Login repetido | Perfil * | campo | `usuario.perfil` |
| T60 | Editar usuário · Após salvar | Nome | coluna de tabela | `usuario.nome` |
| T60 | Editar usuário · Após salvar | Login | coluna de tabela | `usuario.login` |
| T61 | Cadastros auxiliares · Ambientes | Nome | coluna de tabela | `ambiente.nome` |
| T61 | Cadastros auxiliares · Ambientes | Tipo | coluna de tabela | `ambiente.tipo` |
| T61 | Cadastros auxiliares · Ambientes | Prefixo | coluna de tabela | `ambiente.prefixo` |
| T61 | Cadastros auxiliares · Ambientes | Locais | coluna de tabela | *calculado, não gravado* |
| T61 | Cadastros auxiliares · Ambientes | Ações | coluna de tabela | *só da tela, não gravado* |
| T61 | Cadastros auxiliares · Categorias de item | Nome | coluna de tabela | `categoria_item.nome` |
| T61 | Cadastros auxiliares · Categorias de item | Itens | coluna de tabela | *calculado, não gravado* |
| T61 | Cadastros auxiliares · Categorias de local | Nome | coluna de tabela | `categoria_local.nome` |
| T61 | Cadastros auxiliares · Tipos de local | Nome | coluna de tabela | `tipo_local.nome` |
| T61 | Cadastros auxiliares · Unidades | Nome | coluna de tabela | `unidade.nome` |
| T61 | Cadastros auxiliares · Unidades | Sigla | coluna de tabela | `unidade.sigla` |
| T61 | Cadastros auxiliares · Unidades | Permite fração | coluna de tabela | `unidade.permite_fracao` |
| T61 | Cadastros auxiliares · Unidades | Em uso | coluna de tabela | *calculado, não gravado* |
| T61 | Configuração de campos do item | Tipo de item * | campo | `item.tipo` |
| T61 | Configuração de campos do item | Nome do item | campo | `item.nome` |
| T61 | Configuração de campos do item | Categoria | campo | `item.categoria_item_id` |
| T61 | Configuração de campos do item | Unidade | campo | `item.unidade_id` |
| T61 | Configuração de campos do item | Descrição / especificação | campo | `item.descricao` |
| T61 | Configuração de campos do item | Foto | campo | `item.foto` |
| T61 | Configuração de campos do item | Cód. Protheus / Referência | campo | `item.cod_protheus`, `item.referencia` |
| T61 | Configuração de campos do item | Nome do item * | campo | `item.nome` |
| T61 | Configuração de campos do item | Categoria * | campo | `item.categoria_item_id` |
| T61 | Configuração de campos do item | Unidade * | campo | `item.unidade_id` |
| T62 | Importação · 2 Validação | Arquivo | coluna de tabela | `importacao_arquivo.nome` |
| T62 | Importação · 2 Validação | Linhas | coluna de tabela | *calculado, não gravado* |
| T62 | Importação · 2 Validação | Prontas | coluna de tabela | *calculado, não gravado* |
| T62 | Importação · 2 Validação | Pendências | coluna de tabela | *calculado, não gravado* |
| T62 | Importação · 2 Validação | Próxima ação | coluna de tabela | *só da tela, não gravado* |
| T62 | Importação · 3 Ignorar linha | Motivo da exclusão * | campo | `importacao_linha.motivo_exclusao` |
| T62 | Importação · 3 Pendências | Origem · item · local | coluna de tabela | `importacao_linha.arquivo_id`, `importacao_linha.numero`, `importacao_linha.dados_originais` |
| T62 | Importação · 3 Pendências | Problema | coluna de tabela | `importacao_linha.problema` |
| T62 | Importação · 3 Pendências | Correção / decisão | coluna de tabela | `importacao_linha.correcao` |
| T62 | Importação · 3 Pendências | Ações | coluna de tabela | *só da tela, não gravado* |
| T63 | Totens · Lista | Nome | coluna de tabela | `totem.nome` |
| T63 | Totens · Lista | Ambiente | coluna de tabela | `totem.ambiente_id` |
| T63 | Totens · Lista | Conexão | coluna de tabela | `totem.ultima_conexao_em` |
| T63 | Totens · Lista | Situação | coluna de tabela | `totem.ativo` |
| T63 | Totens · Lista | Ações | coluna de tabela | *só da tela, não gravado* |
| T21 | Novo item | Tipo do item * (Consumível / Patrimônio) | campo | `item.tipo` |
| T20 | Importar CSV · Arquivo | O que importar * | campo | `importacao.conteudo` |

## 2. Colunas que não vêm de um campo

Existem porque um texto ou uma ação da tela precisa delas.

| Motivo na tela | Colunas |
|---|---|
| Ações Inativar, Reativar e Desativar local (T23, T40, T60, T61, T63) | `ambiente.ativo`, `tipo_local.ativo`, `categoria_local.ativo`, `icone.ativo`, `local.ativo`, `categoria_item.ativo`, `unidade.ativo`, `turma.ativa` |
| Ligação entre tabelas | `bem_patrimonial.item_id`, `lote.item_id`, `inventario_item.inventario_id`, `oficina_material.oficina_id`, `importacao_arquivo.importacao_id` |
| "L-2026-10" (T14, T31, T32) | `lote.codigo` |
| "MV-2026-1024" (T31, T32, T54) | `movimentacao.codigo` |
| Origem "Totem MK-01" (T54) | `movimentacao.totem_id` |
| Estorno e "Desfazer" (T01, T30 a T32) | `movimentacao.estorno_de_id` |
| "Aguarde a conexão voltar e toque em Retirar de novo" (T01 · Sem conexão) | `movimentacao.chave_idempotente` |
| "Tentativa bloqueada" com item, local e turma (T01, T13, T53) | `tentativa_bloqueada.agendamento_id`, `tentativa_bloqueada.item_id`, `tentativa_bloqueada.local_id`, `tentativa_bloqueada.totem_id` |
| "Continuar depois", "Feita por Ana Souza · 24/11 às 09:40" (Inventário) | `inventario.local_id`, `inventario.status`, `inventario.feito_por_id`, `inventario.iniciado_em`, `inventario.concluido_em` |
| "1 diferença virou ajuste" (Inventário) | `inventario_item.movimentacao_id` |
| "Código de pareamento", "O código vale por 15 minutos" (T63 · Totem cadastrado) | `totem.codigo_pareamento`, `totem.codigo_expira_em`, `totem.token_hash` |
| "AG-2026-041" (T10, T34, T50) | `agendamento.codigo` |
| "consumo C-014" (T12, T50) | `agendamento.codigo_consumo` |
| "Agendado por" e "Última alteração" (T10 · Detalhe) | `agendamento.criado_por_id`, `agendamento.criado_em`, `agendamento.alterado_por_id`, `agendamento.alterado_em` |
| Ação "Encerrar realização" (T12) | `agendamento.encerrado_por_id`, `agendamento.encerrado_em` |
| "Cancelado por" (T10 · Cancelado) | `agendamento.cancelado_por_id`, `agendamento.cancelado_em` |
| Link de uso único, válido por 24 h; "Última solicitação" (00, T60) | `link_acesso.usuario_id`, `link_acesso.token_hash`, `link_acesso.solicitado_em`, `link_acesso.gerado_por_id`, `link_acesso.gerado_em`, `link_acesso.expira_em`, `link_acesso.usado_em`, `link_acesso.invalidado_em` |
| Lote "IMP-2026-11-001", chave idempotente, responsáveis e fechamento (T62); "CSV-2026-012" (T20) | `importacao.codigo`, `importacao.tipo`, `importacao.conteudo`, `importacao.status`, `importacao.chave_idempotente`, `importacao.enviado_por_id`, `importacao.criada_em`, `importacao.fechada_em` |
| Tamanho, "Pronto" ou "Erro" por arquivo (T62) | `importacao_arquivo.tamanho_bytes`, `importacao_arquivo.status`, `importacao_arquivo.mensagem_erro` |
| Quem corrigiu e o que a linha gerou (T62) | `importacao_linha.movimentacao_id`, `importacao_linha.tratada_por_id`, `importacao_linha.tratada_em` |
