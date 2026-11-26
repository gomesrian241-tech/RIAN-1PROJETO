-- Todos os encaminhamentos admitidos, por orgao e situacao. Nulos ficam explicitos.
SELECT o.nome AS orgao, COALESCE(e.situacao, 'nao informado') AS situacao,
       COUNT(*)::integer AS encaminhamentos
FROM encaminhamento e JOIN orgao o USING (id_orgao)
GROUP BY o.nome, COALESCE(e.situacao, 'nao informado')
ORDER BY o.nome COLLATE "C", COALESCE(e.situacao, 'nao informado') COLLATE "C";
