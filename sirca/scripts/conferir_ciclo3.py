"""Reconcilia as novas consultas usando os registros tratados, sem SQL."""
import json
from collections import Counter, defaultdict
from datetime import date
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

raiz = Path(__file__).resolve().parents[1]
dados = json.loads((raiz / "evidencias/dados_modelo.json").read_text())
banco = json.loads((raiz / "evidencias/banco.json").read_text())
sql = banco["resultados"]
inicio, fim = "2025-07-01", "2025-10-01"
referencia = "2026-10-22"
frequencias = [f for f in dados["frequencia"] if inicio <= f["data_encontro"] < fim]
presentes = [f for f in frequencias if f["presenca"] == "presente"]

encontros = Counter(e["id_oficina"] for e in dados["encontro"]
                   if inicio <= e["data_encontro"] < fim)
presencas = Counter(f["id_oficina"] for f in presentes)
ocupacao = {}
for oficina in dados["oficina"]:
    codigo = oficina["id_oficina"]
    vagas = encontros[codigo] * oficina["vagas"]
    if vagas and presencas[codigo] * 100 < vagas * 60:
        pct = (Decimal(100 * presencas[codigo]) / vagas).quantize(Decimal(".01"), ROUND_HALF_UP)
        ocupacao[codigo] = (encontros[codigo], presencas[codigo], vagas, pct)
res6 = {r["id_oficina"]: (r["encontros"], r["presencas"], r["vagas_ofertadas"],
                         Decimal(r["ocupacao_percentual"])) for r in sql["PN-06"]}
orgaos = {r["id_orgao"]: r["nome"] for r in dados["orgao"]}
encaminhamentos = Counter((orgaos[e["id_orgao"]], e["situacao"] or "nao informado")
                          for e in dados["encaminhamento"])
res7 = {(r["orgao"], r["situacao"]): r["encaminhamentos"] for r in sql["PN-07"]}
doacoes = defaultdict(list)
for linha in dados["doacao"]:
    if inicio <= linha["data_doacao"] < fim:
        doacoes[linha["tipo"]].append(linha["valor_estimado"])
valores = {}
for tipo, itens in doacoes.items():
    conhecidos = [Decimal(str(v)) for v in itens if v is not None]
    valores[tipo] = (len(itens), len(itens) - len(conhecidos), sum(conhecidos) if conhecidos else None)
res8 = {r["tipo"]: (r["doacoes"], r["sem_valor"], None if r["valor_estimado_reais"] is None
                    else Decimal(r["valor_estimado_reais"])) for r in sql["PN-08"]}
ultimos = {}
for f in dados["frequencia"]:
    codigo, data = f["id_participante"], f["data_encontro"]
    if data <= referencia:
        ultimos[codigo] = max(ultimos.get(codigo, ""), data)
alertas = {}
for p in dados["participante"]:
    if p["situacao"] != "ativo" or p["data_entrada"] > referencia:
        continue
    codigo = p["id_participante"]
    ultima = ultimos.get(codigo)
    dias = (date.fromisoformat(referencia) - date.fromisoformat(ultima or p["data_entrada"])).days
    if dias > 30:
        alertas[codigo] = (ultima, dias)
res9 = {r["id_participante"]: (r["ultimo_registro"][:10] if r["ultimo_registro"] else None,
                              r["dias_sem_registro"]) for r in sql["PN-09"]}
mensal = {mes: 0 for mes in ("2025-07", "2025-08", "2025-09")}
for f in presentes:
    mensal[f["data_encontro"][:7]] += 1
res10 = {r["mes"][:7]: r["atendimentos"] for r in sql["PN-10"]}
esperado = [ocupacao, encaminhamentos, valores, alertas, mensal]
resultado = [res6, res7, res8, res9, res10]
conferencia = {f"PN-{i:02}": a == b for i, (a, b) in enumerate(zip(esperado, resultado), 6)}
(raiz / "evidencias/conferencia_ciclo3.json").write_text(json.dumps(conferencia, indent=2))
print(conferencia)
if not all(conferencia.values()):
    raise SystemExit(1)
