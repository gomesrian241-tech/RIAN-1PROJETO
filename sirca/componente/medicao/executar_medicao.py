"""Mede o custo das quatro buscas, com alvos pareados e preparação separada."""
import csv
import json
import os
import platform
import random
import statistics
import sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from time import perf_counter_ns

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "componente/src"))
from busca import buscar_nome, preparar_nomes
from carregador import carregar_modelo, chave_texto
from indice import buscar_em_lista, buscar_no_indice, indexar_por_chave

SEMENTE = 26
AQUECIMENTO = 5
REPETICOES = 31


def medir(funcao, *args):
    inicio = perf_counter_ns()
    saida = funcao(*args)
    return saida, (perf_counter_ns() - inicio) / 1e6


def nome_linear(nomes, nome):
    alvo = chave_texto(nome)
    return [codigo for chave, codigo in nomes if chave == alvo]


def escrever_csv(destino, linhas):
    with destino.open("w", newline="", encoding="utf-8") as arquivo:
        writer = csv.DictWriter(arquivo, fieldnames=list(linhas[0]))
        writer.writeheader()
        writer.writerows(linhas)


def main():
    dados, carga = medir(carregar_modelo)
    base = dados["participante"]
    rng = random.Random(SEMENTE)
    amostras, resumo, preparo = [], [], []
    for volume in (len(base), 1000, 5000, 10000):
        itens = base if volume == len(base) else [
            {"id_participante": f"SIM{i:06}", "nome": f"Pessoa sintética {i:06}"}
            for i in range(volume)
        ]
        esperados = defaultdict(list)
        sem_ordem = []
        for item in itens:
            chave, codigo = chave_texto(item["nome"]), item["id_participante"]
            esperados[chave].append(codigo)
            sem_ordem.append((chave, codigo))
        indice, hash_ms = medir(indexar_por_chave, itens, "id_participante")
        ordenados, sort_ms = medir(preparar_nomes, itens)
        preparo.append(dict(volume=volume, carga_csv_ms=carga if itens is base else None,
                            indice_ms=hash_ms, ordenacao_ms=sort_ms))
        alvos = [(itens[0], "primeiro"), (itens[-1], "ultimo")]
        alvos.extend((rng.choice(itens), "sorteado") for _ in range(61))
        alvos.append(({"id_participante": "INEXISTE", "nome": "Nome fora da base"}, "ausente"))
        codigos = [r["id_participante"] for r, _ in alvos]
        nomes = [r["nome"] for r, _ in alvos]
        for codigo, nome in zip(codigos, nomes):
            assert buscar_em_lista(itens, "id_participante", codigo) == buscar_no_indice(indice, codigo)
            assert sorted(nome_linear(sem_ordem, nome)) == buscar_nome(ordenados, nome)
            assert buscar_nome(ordenados, nome) == sorted(esperados[chave_texto(nome)])
        algoritmos = [
            ("codigo_linear", lambda alvo: buscar_em_lista(itens, "id_participante", alvo), codigos),
            ("codigo_hash", lambda alvo: buscar_no_indice(indice, alvo), codigos),
            ("nome_linear", lambda alvo: nome_linear(sem_ordem, alvo), nomes),
            ("nome_binaria", lambda alvo: buscar_nome(ordenados, alvo), nomes),
        ]
        tempos = defaultdict(list)
        ordem = algoritmos[:]
        for repeticao in range(AQUECIMENTO + REPETICOES):
            rng.shuffle(ordem)
            for algoritmo, busca, alvos_busca in ordem:
                inicio = perf_counter_ns()
                for alvo in alvos_busca:
                    busca(alvo)
                ms = (perf_counter_ns() - inicio) / len(alvos_busca) / 1e6
                if repeticao >= AQUECIMENTO:
                    tempos[algoritmo].append(ms)
                    amostras.append(dict(volume=volume, algoritmo=algoritmo,
                                         lote=repeticao - AQUECIMENTO + 1, ms_por_consulta=ms))
        for nome, valores in tempos.items():
            resumo.append(dict(volume=volume, fonte="base tratada" if itens is base else "sintética",
                               algoritmo=nome, mediana_ms=statistics.median(valores),
                               minimo_ms=min(valores), maximo_ms=max(valores),
                               media_ms=statistics.mean(valores)))
    destino = RAIZ / "evidencias"
    destino.mkdir(exist_ok=True)
    for nome, linhas in [("tempos", resumo), ("tempos_brutos", amostras), ("preparacao", preparo)]:
        escrever_csv(destino / f"{nome}.csv", linhas)
    cpu = platform.processor()
    if not cpu and Path("/proc/cpuinfo").exists():
        for linha in Path("/proc/cpuinfo").read_text().splitlines():
            if linha.startswith("model name"):
                cpu = linha.split(":", 1)[1].strip()
                break
    ambiente = dict(data_coleta=datetime.now().astimezone().isoformat(),
                    python=platform.python_version(), so=platform.platform(), cpu=cpu,
                    nucleos_logicos=os.cpu_count(), semente=SEMENTE, consultas_por_lote=64,
                    repeticoes_validas=REPETICOES, aquecimento=AQUECIMENTO)
    (destino / "ambiente_medicao.json").write_text(json.dumps(ambiente, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
