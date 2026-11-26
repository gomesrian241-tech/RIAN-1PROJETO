-- Valores conhecidos. Uma categoria completamente sem valores tem total NULL.
WITH parametros AS (
    SELECT DATE '2025-07-01' AS inicio, DATE '2025-10-01' AS fim_exclusivo
)
SELECT d.tipo, COUNT(*)::integer AS doacoes,
       COUNT(*) FILTER (WHERE d.valor_estimado IS NULL)::integer AS sem_valor,
       SUM(d.valor_estimado) AS valor_estimado_reais
FROM doacao d CROSS JOIN parametros p
WHERE d.data_doacao >= p.inicio AND d.data_doacao < p.fim_exclusivo
GROUP BY d.tipo ORDER BY d.tipo;
