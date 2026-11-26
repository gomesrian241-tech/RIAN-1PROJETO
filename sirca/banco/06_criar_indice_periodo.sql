-- Indice para consultas por intervalo de datas. PK ja indexa a busca por participante.
CREATE INDEX IF NOT EXISTS ix_frequencia_data ON frequencia (data_encontro);
