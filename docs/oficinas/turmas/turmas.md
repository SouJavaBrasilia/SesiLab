---
type: hub
dominio: oficinas
funcionalidade: turmas
titulo: "Turmas"
resumo: "Cadastro das turmas que participam das oficinas: criar, editar, buscar, inativar e reativar, sem perder o histórico de consumo."
palavras_chave: [turma, cadastro de turma, instituição, responsável, contato, inativar turma, reativar turma, agendamento, T40, HU14]
---

# Turmas

[Índice](../../index.md) · domínio [oficinas](../oficinas.md)

## O que faz

O Controlador de estoque ou o Administrador cadastra as turmas que participam das oficinas ([HU14](../../HISTORIA-DE-USUARIO.md#hu14--cadastro-de-turmas), [#12](https://github.com/SouJavaBrasilia/SesiLab/issues/12), tela T40). A turma é um cadastro, não um usuário, e não faz login. Ela é ligada ao agendamento da oficina, e o consumo de material do dia é atribuído a ela. A situação (ativa ou inativa) decide se a turma pode entrar em novos agendamentos. Agendamentos futuros ou formulário liberado impedem a inativação.

## Regras

| Id | Regra | Fonte |
|---|---|---|
| <a id="rn-ofi-turmas-01"></a>RN-OFI-TURMAS-01 | O Controlador de estoque e o Administrador cadastram turmas. | [HU14](../../HISTORIA-DE-USUARIO.md#hu14--cadastro-de-turmas) «Controlador de estoque ou Administrador» |
| <a id="rn-ofi-turmas-02"></a>RN-OFI-TURMAS-02 | A turma não é usuário e não tem login. | [HU14](../../HISTORIA-DE-USUARIO.md#hu14--cadastro-de-turmas) «A turma não é usuário e não tem login (P2).» |
| <a id="rn-ofi-turmas-03"></a>RN-OFI-TURMAS-03 | O que sair do estoque no dia da oficina é atribuído à turma agendada. | [HU14](../../HISTORIA-DE-USUARIO.md#hu14--cadastro-de-turmas) «Tudo o que sair do estoque no dia da oficina será atribuído à turma agendada» |
| <a id="rn-ofi-turmas-04"></a>RN-OFI-TURMAS-04 | Campos: nome (obrigatório), instituição, nome do responsável, contato e situação (ativa/inativa). | [#12](https://github.com/SouJavaBrasilia/SesiLab/issues/12) «Campos: nome (obrigatório), instituição, nome do responsável, contato e situação (ativa/inativa).» |
| <a id="rn-ofi-turmas-05"></a>RN-OFI-TURMAS-05 | Contato da turma é livre e opcional. O banco não exige e-mail. A tela pede e-mail: ver [Em aberto](#em-aberto). | [DECISOES §2](../../DECISOES.md#2-decidido-não-desfazer) «Contato da turma é livre e opcional.» |
| <a id="rn-ofi-turmas-06"></a>RN-OFI-TURMAS-06 | Sem nome, a turma não é salva. | [Penpot T40](../../telas/index.md#t40) «Informe o nome da turma.» |
| <a id="rn-ofi-turmas-07"></a>RN-OFI-TURMAS-07 | Toda turma nova é criada como ativa. | [Penpot T40](../../telas/index.md#t40) «A turma é criada como ativa.» |
| <a id="rn-ofi-turmas-08"></a>RN-OFI-TURMAS-08 | Turma inativa não pode ser usada em novos agendamentos, mas continua no histórico. | [HU14](../../HISTORIA-DE-USUARIO.md#hu14--cadastro-de-turmas) «Turma inativa não pode ser usada em novos agendamentos, mas continua no histórico.» |
| <a id="rn-ofi-turmas-09"></a>RN-OFI-TURMAS-09 | Não se inativa turma com agendamento futuro ou formulário liberado. É preciso antes cancelar ou concluir na agenda. A tela acrescentou este bloqueio à HU14. | [Penpot T40](../../telas/index.md#t40) «Não é possível inativar uma turma com agendamento futuro ou formulário liberado.» |
| <a id="rn-ofi-turmas-10"></a>RN-OFI-TURMAS-10 | A turma inativa pode ser reativada e volta a poder ser agendada. | [Penpot T40](../../telas/index.md#t40) «O consumo continua no histórico. Você pode reativar quando quiser.» |
| <a id="rn-ofi-turmas-11"></a>RN-OFI-TURMAS-11 | Editar a turma mantém os agendamentos e o consumo ligados a ela. | [Penpot T40](../../telas/index.md#t40) «Agendamentos e consumo continuam ligados à turma.» |
| <a id="rn-ofi-turmas-12"></a>RN-OFI-TURMAS-12 | A lista permite buscar por nome e instituição. | [HU14](../../HISTORIA-DE-USUARIO.md#hu14--cadastro-de-turmas) «A lista permite buscar por nome e instituição.» |
| <a id="rn-ofi-turmas-13"></a>RN-OFI-TURMAS-13 | Dá para criar a turma durante um agendamento. Ela já fica escolhida nele. | [Penpot](../../telas/index.md) «Ela já fica escolhida neste agendamento.» |

## Valores

| O que | Valor | Fonte |
|---|---|---|
| Nome da turma | Obrigatório (`*`) | [HU14](../../HISTORIA-DE-USUARIO.md#hu14--cadastro-de-turmas), tela T40 |
| Instituição | Opcional | Tela T40, SQL |
| Responsável | Opcional | Tela T40, SQL |
| Contato | Opcional e livre. A tela chama de "E-mail de contato" e valida o formato | [DECISOES §2 e §3](../../DECISOES.md#2-decidido-não-desfazer), tela T40 |
| Situação | Ativa ou inativa | HU14, SQL |
| Situação ao criar | Ativa | Tela T40 |
| Inativação | Bloqueada com agendamento futuro ou formulário liberado | Tela T40 |

## Dados

Proposta em revisão: [banco-de-dados.sql](../../2026-12-23-review-bruno/banco-de-dados.sql). Tabela `turma`.

| Coluna | O que guarda | Aceita vazio? |
|---|---|---|
| `turma.id` | Identificador gerado pelo banco (chave primária) | Não |
| `turma.nome` | Nome da turma, usado no agendamento | Não |
| `turma.instituicao` | Escola ou instituição da turma | Sim |
| `turma.responsavel` | Pessoa de referência da turma | Sim |
| `turma.contato` | Contato do responsável, como texto | Sim |
| `turma.ativa` | Situação: ativa ou inativa | Não |

## Telas

| Tela | O que mostra |
|---|---|
| `HU14 · T40 · 01 · Lista de turmas` ([T40](../../telas/index.md#t40)) | Busca por nome ou instituição, filtro de instituições e "Limpar filtros". Colunas Turma, Instituição, Responsável, Último consumo e Ações. Situação "Ativa" ou "Inativa". Ações: "Nova turma", "Editar", "Agendar", "Inativar", "Reativar". |
| `HU14 · T40 · 02 · Cadastro de turma` ([T40](../../telas/index.md#t40)) | "Nome da turma *", "Instituição (opcional)", "Responsável (opcional)", "E-mail de contato (opcional)". Aviso de que turmas não fazem login. Botões "Cancelar" e "Cadastrar turma". |
| `HU14 · T40 · Cadastro · Erros` ([T40](../../telas/index.md#t40)) | "Não foi possível salvar a turma. Corrija os campos destacados." Erros: "Informe o nome da turma." e "Informe um e-mail válido ou deixe em branco." |
| `HU14 · T40 · Editar turma` ([T40](../../telas/index.md#t40)) | Os mesmos campos, preenchidos. Avisa que agendamentos e consumo continuam ligados. Botões "Cancelar" e "Salvar alterações". |
| `HU14 · T40 · 05 · Confirmar inativação` ([T40](../../telas/index.md#t40)) | Estado "Inativação bloqueada": lista os agendamentos da turma, com data, oficina e situação. Manda cancelar ou concluir na agenda. Botões "Cancelar", "Ver agenda" e "Inativar turma". |
| `HU14 · T40 · 03 · Resultado da inativação` ([T40](../../telas/index.md#t40)) | Mensagem de turma inativada, com o consumo mantido no histórico. A linha passa a oferecer "Reativar". |
| `HU14 · T40 · B0 · Busca sem resultado` ([T40](../../telas/index.md#t40)) | "Nenhuma turma encontrada", com "Limpar busca" e "Cadastrar turma". |
| `HU14 · T40 · Estado inicial vazio` ([T40](../../telas/index.md#t40)) | "Nenhuma turma cadastrada." e o botão "Cadastrar turma". |
| `Janela · Nova turma` | Cadastro dentro do agendamento, com os mesmos campos. Botões "Cancelar" e "Salvar e escolher". |
| `Janela · Turma reativada` | Confirma que a turma já pode ser agendada. Botão "Fechar". |

## Em aberto

| Questão | Fonte | O que fazer |
|---|---|---|
| Contato da turma só aceita e-mail na tela? A tela pede e-mail e valida o formato. A decisão diz que o contato é livre, e o banco aceita texto. | [DECISOES §3](../../DECISOES.md#3-em-aberto-não-inventar), [#12](https://github.com/SouJavaBrasilia/SesiLab/issues/12) | Pergunte ao time na issue |
| Pode haver duas turmas com o mesmo nome? As fontes não dizem, e a definição da tabela `turma` não impede. | [#12](https://github.com/SouJavaBrasilia/SesiLab/issues/12), [SQL](../../2026-12-23-review-bruno/banco-de-dados.sql) | Pergunte ao time na issue |

## Checklist de mudança

- Telas: conferir os estados da T40 e as duas janelas. O cadastro completo e a `Janela · Nova turma` têm os mesmos campos.
- Banco: conferir a tabela `turma` e o que se liga a ela (agendamento e consumo).
- Regras: não exigir e-mail no banco. Não apagar o histórico ao inativar. Manter o bloqueio de inativação.
- Outras funcionalidades: conferir agendamento, agenda, liberação do formulário e histórico.
- Acessibilidade e responsividade: são critérios da HU14.
- Rodar `python3 scripts/verificar_decisoes.py`.

## Relacionados

- [Oficinas](../oficinas.md): domínio desta funcionalidade.
- [HU21, agendamento de oficina](../../HISTORIA-DE-USUARIO.md#hu21--cadastro-de-agendamento-de-oficina): onde a turma é escolhida.
- [HU22, agenda de oficinas](../../HISTORIA-DE-USUARIO.md#hu22--agenda-de-oficinas): onde se veem os agendamentos que bloqueiam a inativação.
- [HU20, histórico de movimentações](../../HISTORIA-DE-USUARIO.md#hu20--histórico-de-movimentações): onde o consumo permanece.
- [Decisões em vigor](../../DECISOES.md#2-decidido-não-desfazer): regra do contato da turma.
