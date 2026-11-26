-- Primeiro e ultimo limite devem ser o primeiro dia do mes. Fim exclusivo.
WITH parametros AS (
    SELECT DATE '2025-07-01' AS inicio, DATE '2025-10-01' AS fim_exclusivo
), presencas AS (
    SELECT f.id_participante, f.data_encontro
    FROM frequencia f CROSS JOIN parametros p
    WHERE f.presenca = 'presente' AND f.data_encontro >= p.inicio
        AND f.data_encontro < p.fim_exclusivo
), meses AS (
    SELECT mes::date AS mes FROM parametros p
    CROSS JOIN LATERAL generate_series(p.inicio, p.fim_exclusivo - INTERVAL '1 month', INTERVAL '1 month') mes
), mensal AS (
    SELECT m.mes, COUNT(f.id_participante)::integer AS atendimentos
    FROM meses m LEFT JOIN presencas f ON f.data_encontro >= m.mes
        AND f.data_encontro < m.mes + INTERVAL '1 month'
    GROUP BY m.mes
)
SELECT p.inicio, p.fim_exclusivo - 1 AS fim_inclusivo,
    'RN-05: atendido = participante com pelo menos um registro de presença no trimestre. Cada participante conta uma vez. Faltas e faltas justificadas ficam fora.' AS criterio,
    (SELECT COUNT(DISTINCT id_participante)::integer FROM presencas) AS participantes_distintos,
    (SELECT COUNT(*)::integer FROM presencas) AS atendimentos_realizados,
    (SELECT json_object_agg(to_char(mes, 'YYYY-MM'), atendimentos ORDER BY mes) FROM mensal) AS por_mes
FROM parametros p;
