# Comparação de desempenho das buscas

O experimento mede a consulta com as estruturas já preparadas. A busca por código usa um dicionário. A busca por nome usa uma lista ordenada e busca binária. O gráfico também compara as duas estratégias com buscas lineares.

![Medianas de tempo para as estratégias de busca em quatro volumes](desempenho_buscas.png)

A coleta de 25/11/2026 usou Python 3.12.14 em Linux. Foram 31 lotes válidos de 64 consultas por estratégia, cinco lotes de aquecimento e semente 26. O volume inicial foi de 186 cadastros tratados. Os volumes de 1.000, 5.000 e 10.000 usaram entradas geradas para o experimento. O gráfico apresenta medianas em milissegundos por consulta em escala logarítmica.

Em 186 cadastros, a busca por código via dicionário ficou em cerca de 0,16 µs por consulta e a busca binária por nome ficou em cerca de 1,66 µs. A comparação se refere ao tempo medido no componente e nas condições do ensaio.

No ambiente autorizado com a carga tratada, execute a partir da pasta `sirca/`.

```sh
python componente/medicao/executar_medicao.py
python componente/medicao/gerar_grafico.py
```

Os scripts geram tempos por lote, medianas, metadados do ambiente e o gráfico em `evidencias/`.
