-- Situacao cadastral da carga em 22/10/2026. Qualquer marca valida e um registro.
-- Quem nunca teve registro so entra apos 30 dias desde a entrada.
WITH parametros AS (SELECT DATE '2026-10-22' AS referencia),
ultima AS (
    SELECT p.id_participante, p.data_entrada, t.referencia,
           MAX(f.data_encontro) AS ultimo_registro
    FROM participante p CROSS JOIN parametros t
    LEFT JOIN frequencia f ON f.id_participante = p.id_participante
        AND f.data_encontro <= t.referencia
    WHERE p.situacao = 'ativo' AND p.data_entrada <= t.referencia
    GROUP BY p.id_participante, p.data_entrada, t.referencia
)
SELECT id_participante, data_entrada, ultimo_registro,
       referencia - COALESCE(ultimo_registro, data_entrada) AS dias_sem_registro
FROM ultima
WHERE referencia - COALESCE(ultimo_registro, data_entrada) > 30
ORDER BY dias_sem_registro DESC, id_participante;
