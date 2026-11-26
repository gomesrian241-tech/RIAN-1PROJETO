"""Confere a fidelidade da conversão de presença em uma amostra reproduzível."""
import csv
import json
import random
from pathlib import Path

raiz = Path(__file__).resolve().parents[1]
with (raiz / "dados/tratados/decisoes_por_linha.csv").open(encoding="utf-8") as arquivo:
    linhas = [r for r in csv.DictReader(arquivo) if r["aba"] == "Frequencia" and r["decisao"] == "aceito"]
marcas = dict.fromkeys(("p", "x", "1", "presente"), "presente")
marcas.update(dict.fromkeys(("f", "0", "falta", "faltou"), "falta"))
marcas.update(dict.fromkeys(("j", "justificada"), "falta justificada"))
amostra = random.Random(26).sample(linhas, 40)
ok = sum(marcas.get(str(json.loads(r["bruto"])[3]).strip().lower()) == json.loads(r["tratado"])["presenca"]
         for r in amostra)
relatorio = {"populacao": len(linhas), "amostra": len(amostra), "semente": 26,
             "marcas_conferidas": ok, "linhas_xlsx": [int(r["linha"]) for r in amostra],
             "limite": "Fidelidade da conversão à fonte, sem validação do evento ocorrido."}
(raiz / "evidencias/amostra_frequencia.json").write_text(json.dumps(relatorio, ensure_ascii=False, indent=2),
                                                       encoding="utf-8")
if ok != len(amostra):
    raise SystemExit(1)
