-- Demonstra a recusa da FK em PostgreSQL. Execute sobre a base do caso.
-- A mensagem esperada e SQLSTATE 23503. A transacao e desfeita.
BEGIN;
DO $$
DECLARE motivo text;
BEGIN
    IF EXISTS (SELECT 1 FROM participante WHERE id_participante = 'P999')
       OR NOT EXISTS (SELECT 1 FROM frequencia) THEN
        RAISE EXCEPTION 'Massa incorreta para a demonstracao';
    END IF;
    BEGIN
        INSERT INTO frequencia
            (id_participante, id_oficina, data_encontro, presenca, id_registrador, registrado_em, origem)
        SELECT 'P999', id_oficina, data_encontro, 'presente', id_registrador, CURRENT_TIMESTAMP, 'sessao'
        FROM frequencia ORDER BY id_oficina, data_encontro LIMIT 1;
        RAISE EXCEPTION 'O banco aceitou participante inexistente';
    EXCEPTION WHEN foreign_key_violation THEN
        GET STACKED DIAGNOSTICS motivo = CONSTRAINT_NAME;
        IF motivo <> 'frequencia_id_participante_fkey' THEN RAISE; END IF;
        RAISE NOTICE 'Presença recusada. SQLSTATE %. Restrição %.', SQLSTATE, motivo;
    END;
END $$;
SELECT COUNT(*) AS presencas_orfas FROM frequencia WHERE id_participante = 'P999';
ROLLBACK;
