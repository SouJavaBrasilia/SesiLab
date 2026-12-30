### Resumo da reunião – Projeto SESILAB

10/12/2026 | Requisitos funcionais e alinhamentos para desenvolvimento do sistema

A reunião teve como principal objetivo validar as funcionalidades do sistema de gestão de estoque do SESILAB, apresentar as telas já desenhadas e aprofundar as regras de negócio relacionadas ao controle de materiais, locais de armazenamento, movimentações e utilização dos recursos nas oficinas.

Abaixo, consolidei os pontos relevantes para a equipe de desenvolvimento, removendo conversas paralelas, comentários sobre apresentação das telas e assuntos sem impacto direto no software.

### 1\. Objetivo principal do sistema

O SESILAB precisa de um sistema que permita controlar o estoque de ponta a ponta, proporcionando:

* Visibilidade da quantidade de materiais disponíveis.

* Histórico de entradas, saídas e movimentações.

* Identificação de onde cada material está armazenado.

* Controle de materiais consumíveis, perecíveis e patrimoniados.

* Previsibilidade de consumo e necessidade de compras.

* Controle dos materiais utilizados nas oficinas.

* Redução da dependência de planilhas e controles manuais.

Um dos principais problemas atuais é não saber exatamente quanto material existe, quanto é consumido e quando será necessário realizar novas aquisições.

### 2\. Perfis de acesso

Foram discutidos três perfis principais:

| Perfil                 | Responsabilidades                                                          |

| ---------------------- | -------------------------------------------------------------------------- |

| Administrador          | Gerenciamento geral, usuários e configurações do sistema.                  |

| Controlador de estoque | Gestão de materiais, entradas, saídas, movimentações e inventários.        |

| Usuário                | Consulta de materiais e registro de retiradas/saídas, conforme permissões. |

Também foi mencionada a necessidade de diferenciar as informações apresentadas na tela inicial de acordo com o perfil.

### 3\. Gestão de locais e ambientes

Requisito importante

Esse foi um dos assuntos de maior relevância da reunião.

O sistema deverá permitir cadastrar e gerenciar diferentes locais de armazenamento.

Exemplos apresentados:

* Sala educativa.

* Estoque educativo.

* Depósitos externos.

* Armários.

* Gavetas.

* Caixas.

* Carrinhos.

Requisitos identificados:

* Permitir cadastrar novos locais e ambientes.

* Permitir alterar as informações dos locais.

* Permitir desativar locais sem simplesmente excluir os registros.

* Antes de desativar um local, verificar se existem materiais vinculados a ele.

* Permitir movimentar materiais de um local para outro.

* Identificar locais destinados ao estoque e locais destinados ao uso contínuo.

* Permitir visualizar os materiais existentes em cada local.

Um ponto importante: o SESILAB está reorganizando seus depósitos e poderá alterar a estrutura atual. Portanto, a estrutura de locais não deve ser fixa no sistema.

### Etiquetas e QR Code

Foi discutida a possibilidade de gerar etiquetas para identificação dos locais.

A etiqueta deverá conter:

* Identificação ou sigla do local.

* Ícone representativo.

* Código de identificação.

* QR Code.

Ao realizar a leitura do QR Code pelo celular, o usuário deverá conseguir consultar os materiais existentes naquele local.

Também foi solicitada diferenciação visual entre locais de acesso restrito e locais de acesso livre.

A identificação atual utiliza cores:

* Vermelho: restrito.

* Preto: livre.

O SESILAB ficou de disponibilizar o modelo de etiquetas e a biblioteca de ícones utilizados atualmente.

### 4\. Cadastro e classificação dos materiais

O cadastro de materiais precisa ser flexível, pois existem diferentes tipos de itens e informações específicas para cada categoria.

Foram identificadas três classificações importantes:

| Classificação            | Comportamento                                                                 |

| ------------------------ | ----------------------------------------------------------------------------- |

| Patrimônio               | Bem permanente, com controle próprio e possibilidade de empréstimo/devolução. |

| Consumível perecível     | Material consumível que possui data de validade.                              |

| Consumível não perecível | Material consumível sem necessidade de controle de validade.                  |

Campos e funcionalidades discutidos:

* Nome e descrição do material.

* Categoria.

* Tipo do item.

* Unidade de medida.

* Quantidade.

* Local de armazenamento.

* Código utilizado pelo SESILAB nas compras (código Proteus).

* Data de validade, quando aplicável.

* Data do último inventário.

* Identificação de material restrito ou livre.

Atenção ao desenvolvimento: foi discutida a necessidade de permitir configurar os campos do cadastro de acordo com o tipo de material.

A ideia é que o administrador consiga configurar campos auxiliares, definindo:

* Nome do campo.

* Tipo de dado (texto, numérico, decimal etc.).

* Obrigatoriedade.

* Quais informações devem ser exibidas para cada tipo de item.

Isso evita criar um cadastro engessado e permite adaptar o sistema às necessidades do SESILAB.

### 5\. Controle de estoque e movimentações

Funcionalidade central

O sistema deverá registrar as movimentações dos materiais, mantendo histórico das operações.

Foram discutidos os seguintes processos:

Entrada de estoque

* Cadastro individual de novos materiais.

* Possibilidade de importação em massa.

* Registro da quantidade recebida.

* Registro da data de entrada.

Saída de estoque

* Registro de retirada de materiais.

* Identificação do usuário responsável.

* Registro da data da saída.

* Atualização automática do saldo.

Transferência entre locais

* Movimentação de materiais entre depósitos, armários e outros ambientes.

* Registro do local de origem e destino.

* Preservação do histórico da movimentação.

Um requisito importante é diferenciar materiais armazenados para reposição daqueles disponibilizados para uso contínuo.

Exemplo: existem materiais no estoque principal e materiais nos armários de utilização. Quando o armário precisar ser reabastecido, deverá ocorrer uma transferência do estoque para o local de uso.

### Retirada por QR Code

Foi discutida uma possibilidade de facilitar a retirada de materiais:

* Usuário realiza a leitura do QR Code do local.

* O sistema identifica o local.

* O usuário realiza a autenticação.

* O usuário registra a retirada do material.

O objetivo é simplificar o processo e evitar que as pessoas esqueçam de registrar as saídas.

A forma definitiva de implementar esse fluxo ainda precisa ser validada.

### 6\. Inventário

Foi destacada a importância de controlar a data do último inventário realizado para cada material.

Requisitos:

* Armazenar a data do último inventário.

* Permitir atualizar essa informação durante as conferências.

* Disponibilizar essa informação na consulta dos materiais.

* Permitir identificar materiais que estão há muito tempo sem conferência.

Foi comentado que o SESILAB realiza conferências periódicas, aproximadamente anuais.

### 7\. Importação, exportação e movimentação em massa

Requisito importante

O SESILAB possui uma quantidade significativa de materiais, tornando inviável realizar determinadas operações individualmente.

Foi solicitada a possibilidade de trabalhar com arquivos CSV.

Funcionalidades necessárias:

* Importar materiais em massa.

* Exportar materiais de um determinado local.

* Atualizar informações de diversos materiais por meio de planilha.

* Alterar o local de armazenamento de vários materiais.

* Importar novamente os dados atualizados.

* Preservar um identificador único de cada material para reconhecer registros existentes.

Também foi discutida a possibilidade de utilizar arquivos para transferir materiais entre locais.

Exemplo de fluxo:

* Selecionar os materiais de determinado local.

* Exportar os registros para CSV.

* Alterar o local de destino.

* Importar os registros no sistema.

* Registrar a movimentação com origem e destino.

A movimentação em massa deve evitar a necessidade de transferir cada item individualmente.

### 8\. Controle de oficinas e montagem de kits

Nova frente funcional

Esse foi outro assunto importante da reunião.

O SESILAB realiza oficinas e precisa preparar previamente os materiais necessários para cada atividade.

A proposta é criar uma funcionalidade específica para gerenciamento de oficinas e preparação dos kits.

### Cadastro de oficinas

Cada oficina deverá possuir uma lista de materiais necessários.

Exemplo:

* Oficina de robótica.

* Quantidade de pilhas.

* Quantidade de componentes eletrônicos.

* Materiais de consumo individual.

* Materiais de utilização coletiva.

O sistema deverá permitir informar a quantidade necessária de cada material.

### Templates de oficinas

Foi discutida a possibilidade de salvar uma oficina como modelo.

Assim, quando uma oficina semelhante for realizada novamente, o responsável poderá reutilizar o modelo e alterar apenas o que for necessário.

Isso evita cadastrar novamente todos os materiais e quantidades.

### Integração com agendamento

O SESILAB já possui ou está implantando um sistema de agendamento de oficinas.

Foi discutida a possibilidade de importar os agendamentos para o sistema de estoque.

Informações relevantes:

* Data da oficina.

* Horário.

* Tipo de oficina.

* Quantidade prevista de participantes.

A partir dessas informações, o sistema poderá gerar tarefas para preparação dos kits.

Exemplo:

Uma oficina de robótica foi agendada para 40 participantes.

O sistema identifica os materiais necessários e permite ao responsável iniciar a preparação dos kits.

### Preparação e consumo dos kits

O fluxo discutido foi:

* Identificar a oficina agendada.

* Consultar os materiais necessários.

* Verificar a disponibilidade no estoque.

* Separar os materiais.

* Transferir os itens para uma caixa temporária ou de preparação.

* Bloquear as quantidades reservadas para evitar que sejam utilizadas em outra atividade.

* Registrar a conclusão da preparação.

Após a oficina, o responsável deverá informar a quantidade efetivamente utilizada e o que retornou.

É importante considerar que a quantidade real de participantes pode ser diferente da quantidade inicialmente prevista.

O sistema não deverá presumir automaticamente que todos os materiais foram consumidos.

### Oficinas itinerantes

Também foram mencionadas atividades externas que não necessariamente possuem agendamento no sistema.

Para esses casos, deverá existir a possibilidade de preparar kits manualmente, utilizando modelos previamente cadastrados.

O material poderá ficar reservado até a realização da atividade.

### 9\. Regras específicas de consumo

Durante a reunião, houve uma discussão importante sobre a dificuldade de controlar individualmente materiais de utilização contínua.

Exemplo: cola quente, papelão e outros materiais que são utilizados parcialmente.

A sugestão discutida foi:

* No primeiro momento, não controlar individualmente cada unidade disponibilizada nos armários de uso contínuo.

* Realizar a baixa quando o material sair do estoque principal e for disponibilizado para consumo.

* Manter o controle da quantidade existente no estoque principal.

* Permitir que o responsável solicite reposição quando o material estiver acabando.

Essa decisão evita exigir que cada usuário registre pequenas retiradas de materiais durante as atividades.

O controle mais detalhado do consumo poderá ser avaliado posteriormente.

### 10\. Dashboard, alertas e relatórios

Foi discutida a necessidade de apresentar informações relevantes na tela inicial, principalmente para os administradores e responsáveis pelo estoque.

Informações sugeridas:

* Quantidade de materiais disponíveis.

* Materiais com estoque baixo.

* Materiais com estoque crítico.

* Materiais próximos do vencimento.

* Materiais sem inventário recente.

* Histórico de movimentações.

Também foram sugeridos alertas visuais utilizando cores:

* Vermelho: situação crítica.

* Amarelo: atenção.

* Verde: situação normal.

O objetivo é ajudar o SESILAB a antecipar necessidades de reposição e compras.

### 11\. Pontos pendentes de definição

Alguns assuntos foram discutidos, mas precisam de validação antes de serem tratados como regras definitivas.

| Assunto               | Pendência                                                                                              |

| --------------------- | ------------------------------------------------------------------------------------------------------ |

| QR Code               | Definir o fluxo definitivo de autenticação e retirada de materiais.                                    |

| Etiquetas             | SESILAB disponibilizar modelo e biblioteca de ícones.                                                  |

| Cadastro de materiais | Validar os campos específicos de cada tipo de item.                                                    |

| Agendamento           | Disponibilizar o formato de exportação ou documentação da integração.                                  |

| Kits                  | Definir regras de reserva, devolução e atualização das quantidades efetivamente utilizadas.            |

| Caixas                | Consolidar a diferença entre caixas de estoque, preparação e kits itinerantes.                         |

| Consumo               | Definir quais materiais terão baixa individual e quais terão baixa ao serem disponibilizados para uso. |

| Alertas               | Definir os limites que caracterizam estoque baixo e crítico.                                           |

### 12\. Priorização sugerida para desenvolvimento

Considerando o que foi discutido, sugiro organizar o backlog da seguinte maneira. Esta priorização é uma recomendação técnica, não uma ordem de execução formalmente aprovada na reunião.

Prioridade 1 — Estrutura fundamental

Alta

* Cadastro e configuração de tipos de materiais.

* Cadastro de locais e ambientes.

* Cadastro de materiais.

* Controle de entrada e saída.

* Histórico de movimentações.

* Transferência entre locais.

* Controle de permissões e perfis.

Prioridade 2 — Operação e controle

Média-alta

* Inventário e data da última conferência.

* Importação e exportação CSV.

* Movimentação em massa.

* Etiquetas e QR Code.

* Alertas de estoque baixo e vencimento.

* Separação entre estoque e locais de uso contínuo.

Prioridade 3 — Gestão de oficinas

Média-alta

* Cadastro de oficinas.

* Cadastro de materiais por oficina.

* Templates de oficinas.

* Importação dos agendamentos.

* Geração de tarefas para montagem de kits.

* Reserva de materiais.

* Registro de consumo e devolução.

Prioridade 4 — Evoluções

Posterior

* Indicadores de consumo histórico.

* Previsibilidade de compras.

* Relatórios gerenciais avançados.

* Controle mais detalhado de consumo individual.

### 13\. Conclusão e direcionamento técnico

A reunião deixou claro que o sistema não deve ser apenas um cadastro de estoque com operações de entrada e saída.

O SESILAB precisa de uma solução que contemple três grandes frentes:

* Gestão de estoque: cadastro, localização, inventário, movimentações, histórico e compras.

* Gestão operacional: utilização dos materiais, controle de acesso, reservas e transferências.

* Gestão de oficinas: planejamento, montagem de kits, consumo e devolução de materiais.

O ponto que merece maior atenção na arquitetura é a modelagem das movimentações e dos estados dos materiais.

É importante distinguir:

* Material disponível no estoque.

* Material disponibilizado para uso contínuo.

* Material reservado para uma oficina.

* Material em preparação em um kit.

* Material efetivamente consumido.

* Material devolvido ao estoque.

Essa distinção será fundamental para evitar inconsistências de saldo e permitir a evolução do sistema sem precisar refazer sua estrutura posteriormente.
