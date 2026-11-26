# SIRCA — Equipe E · Ciclo 3

O SIRCA organiza cadastros, frequências e filas do caso de ensino Instituto Semear. Permite localizar participantes, exportar lançamentos de uma sessão para PostgreSQL e emitir o resumo trimestral.

## Artefatos do Ciclo 3

| Artefato | Localização |
|---|---|
| Preparação do ambiente, carga em local autorizado, ensaio e testes | [Guia de execução](sirca/README_CICLO_3.md) |
| Casos de uso, classes conceituais e atividades | [Modelos UML](sirca/documentos/ciclo-3/uml/) |
| Esquema, consultas PN-01 a PN-10 e relatório trimestral da RN-05 | [Banco e SQL](sirca/banco/) |
| Demonstração da rejeição de presença para participante inexistente | [Teste SQL da chave estrangeira](sirca/banco/05_demonstrar_fk.sql) |
| Código, testes e instrumentação de busca por código e nome | [Componente](sirca/componente/) |
| Método, gráfico de escala e interpretação dos tempos | [Comparação de desempenho](sirca/documentos/ciclo-3/desempenho.md) |
| Cálculo quantitativo | [Scripts de estudo](sirca/estudo/) |

O notebook do [Ciclo 2](sirca/SIRCA_Equipe_E_Ciclo_2.ipynb) documenta a etapa anterior.

## Entrega acadêmica

O repositório público contém código, modelos e material técnico sem registros individuais do caso. A base, os dados tratados, o SQL de carga, o dump, os resultados identificáveis e a planilha preenchida ficam no repositório institucional autorizado pela disciplina. O dossiê da entrega registra o endereço e o commit que o professor deve consultar.

Equipe E · Arthur Fellipy Melo de Souza, Guilherme Henrique Peixoto Queiroz e Rian Gomes Machado. ChatGPT/Codex apoiou a preparação e a revisão de código e documentação. A equipe registra suas contribuições e a validação no dossiê.
