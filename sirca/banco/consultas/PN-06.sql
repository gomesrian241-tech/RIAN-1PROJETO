-- Ocupacao observada por encontro = presencas / capacidade ofertada.
-- Sem matriculas, esta e uma medida de uso das vagas. Oficinas sem encontro sao indeterminadas.
WITH parametros AS (
    SELECT DATE '2025-07-01' AS inicio, DATE '2025-10-01' AS fim_exclusivo
), ocupacao AS (
    SELECT o.id_oficina, o.nome, COUNT(DISTINCT e.data_encontro)::integer AS encontros,
           COUNT(f.id_participante) FILTER (WHERE f.presenca = 'presente')::integer AS presencas,
           COUNT(DISTINCT e.data_encontro)::integer * o.vagas AS vagas_ofertadas
    FROM oficina o CROSS JOIN parametros p
    JOIN encontro e ON e.id_oficina = o.id_oficina
        AND e.data_encontro >= p.inicio AND e.data_encontro < p.fim_exclusivo
    LEFT JOIN frequencia f ON f.id_oficina = e.id_oficina AND f.data_encontro = e.data_encontro
    GROUP BY o.id_oficina, o.nome, o.vagas
)
SELECT *, ROUND(100.0 * presencas / vagas_ofertadas, 2) AS ocupacao_percentual
FROM ocupacao
WHERE presencas * 100 < vagas_ofertadas * 60
ORDER BY ocupacao_percentual, id_oficina;
