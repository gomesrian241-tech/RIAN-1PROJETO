"""Gera o gráfico exclusivamente a partir das medianas de tempos.csv."""
import csv
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

raiz = Path(__file__).resolve().parents[2] / "evidencias"
with (raiz / "tempos.csv").open(encoding="utf-8") as fh:
    dados = list(csv.DictReader(fh))

series = [
    ("codigo_hash", "Código · dicionário", "o", "#076778"),
    ("nome_binaria", "Nome · busca binária", "s", "#995107"),
    ("codigo_linear", "Código · varredura", "^", "#314878"),
    ("nome_linear", "Nome · varredura", "D", "#874a75"),
]
fig, ax = plt.subplots(figsize=(8.2, 4.6), layout="constrained")
for chave, legenda, marcador, cor in series:
    linhas = [r for r in dados if r["algoritmo"] == chave]
    ax.plot([int(r["volume"]) for r in linhas], [float(r["mediana_ms"]) for r in linhas],
            label=legenda, marker=marcador, color=cor, linewidth=2)
ax.set(xlabel="Registros de participantes", ylabel="Mediana em ms por consulta",
       xscale="log", yscale="log", title="Tempo de busca por código e por nome")
volumes = sorted({int(r["volume"]) for r in dados})
ax.set_xticks(volumes, [f"{v:,}".replace(",", ".") for v in volumes])
ax.grid(True, which="major", color="#dbe3e8")
ax.legend(loc="upper left", ncol=2, fontsize=9)
fig.savefig(raiz / "desempenho_buscas.png", dpi=192)
