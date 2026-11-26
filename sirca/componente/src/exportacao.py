"""Exportação de presenças da sessão para execução por SQL direto."""


def _literal(valor):
    return "'" + valor.replace("'", "''") + "'"


def exportar_sql(presencas):
    """Gera um lote atômico. Uma frequência repetida aborta todo o lote."""
    if not presencas:
        raise ValueError("A sessão não tem presenças para exportar")

    linhas = ["BEGIN;", "SET LOCAL standard_conforming_strings = on;"]
    encontros = sorted({(p["id_oficina"], p["data_encontro"]) for p in presencas})
    for oficina, data in encontros:
        valores = ", ".join(map(_literal, (oficina, data)))
        linhas.append(
            f"INSERT INTO encontro (id_oficina, data_encontro) VALUES ({valores}) "
            "ON CONFLICT (id_oficina, data_encontro) DO NOTHING;"
        )
    campos = ("id_participante", "id_oficina", "data_encontro", "presenca",
              "id_registrador", "registrado_em")
    for presenca in presencas:
        valores = ", ".join(_literal(presenca[campo]) for campo in campos)
        linhas.append(
            f"INSERT INTO frequencia ({', '.join(campos)}, origem) "
            f"VALUES ({valores}, 'sessao');"
        )
    return "\n".join([*linhas, "COMMIT;", ""])
