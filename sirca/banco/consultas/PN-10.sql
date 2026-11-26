-- Atendimento realizado = uma presenca em um encontro (pessoa x oficina x data).
-- Meses sem ocorrencias permanecem com zero. RN-05 trata de pessoas distintas no trimestre.
WITH parametros AS (
    SELECT DATE '2025-07-01' AS inicio, DATE '2025-10-01' AS fim_exclusivo
), meses AS (
    SELECT mes::date AS mes
    FROM parametros p
    CROSS JOIN LATERAL generate_series(p.inicio, p.fim_exclusivo - INTERVAL '1 month', INTERVAL '1 month') mes
)
SELECT m.mes, COUNT(f.id_participante)::integer AS atendimentos
FROM meses m LEFT JOIN frequencia f ON f.data_encontro >= m.mes
    AND f.data_encontro < m.mes + INTERVAL '1 month' AND f.presenca = 'presente'
GROUP BY m.mes ORDER BY m.mes;
