# SIRCA Equipe E Ciclo 3

O Ciclo 3 acrescenta PN-06 a PN-10, relatório trimestral com RN-05, demonstração da FK, intercâmbio com o PostgreSQL, gráfico de escala e estudo econômico. Use Python 3.11+, PostgreSQL 16+ para SQL direto e Node.js para os testes embarcados. Todos os caminhos são relativos a esta pasta.

## Carga e conferência

Os arquivos originais pertencem ao ambiente restrito. Coloque os três arquivos operacionais em `dados/brutos/` para regenerar CSV e dump ou use os derivados do pacote restrito.

```sh
python -m pip install -r requirements.txt
python scripts/tratar_dados.py
npm ci
python -m pytest componente/testes -q
npm run test:banco
python scripts/conferir_resultados.py
python scripts/conferir_ciclo3.py
python scripts/conferir_amostra_frequencia.py
```

Restaure o dump em banco vazio e execute os scripts pelo `psql`.

```sh
psql -v ON_ERROR_STOP=1 -d semear -f banco/dumps/semear_ciclo3.sql
psql -v ON_ERROR_STOP=1 -d semear -f banco/03_consultas_de_negocio.sql
psql -v ON_ERROR_STOP=1 -d semear -f banco/05_demonstrar_fk.sql
psql -v ON_ERROR_STOP=1 -d semear -f banco/04_relatorio_trimestral.sql
```

## Componente

Abra `python componente/src/main.py`. Use 2 para código, 3 para nome completo e 5–7 para lançar, desfazer e refazer. As opções 8, 9 e 12 controlam a fila. A opção 11 exporta JSON. A opção 13 exporta lote SQL dos lançamentos ainda vigentes na sessão. Aplique o lote em outro terminal após conferência, com `psql -v ON_ERROR_STOP=1 -d semear_ensaio -f CAMINHO_DO_LOTE`. O banco confirma todos os lançamentos ou reverte todo o lote. Após aplicar, encerre a sessão para evitar reaplicar o lote.

Para abrir uma nova sessão já com a frequência do banco, crie a pasta `dados/retrato/` e faça a exportação no banco que recebeu os lançamentos.

```sh
psql -v ON_ERROR_STOP=1 -d semear_ensaio -f banco/07_exportar_retrato_componente.psql
python componente/src/main.py --dados-banco dados/retrato
```

Os encontros e as frequências são lidos do retrato exportado. Os demais cadastros continuam nos CSV tratados da mesma carga. O relatório oficial é gerado em SQL.

## Medição

```sh
python componente/medicao/executar_medicao.py
python componente/medicao/gerar_grafico.py
```

Os tempos brutos, as medianas, o ambiente e o gráfico ficam em `evidencias/`. A planilha preenchida fica em `estudo/Estudo_Quantitativo_Ciclo_3.xlsx`.

## Publicação

O repositório público serve para código e documentos sem registros do caso. Base, tratados, carga, dump, resultados e planilha preenchida ficam no local institucional autorizado. Confira a autoria, o branch, os caminhos e as permissões antes da entrega.

O PDF e os editáveis fazem parte do pacote de trabalho da equipe. A declaração de IA e os registros de validação, inspeção, devolutiva e autoria devem ser conferidos por quem participou das atividades.
