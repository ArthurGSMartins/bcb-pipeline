"""Baixa séries do SGS (Banco Central) e grava a camada bruta no DuckDB."""
from datetime import date
from pathlib import Path

import duckdb
import pandas as pd
import requests

SERIES = {1: "Dólar (venda)", 432: "Meta Selic", 433: "IPCA mensal"}
ANO_INICIAL = 2015
BANCO = Path(__file__).parent / "data" / "bcb.duckdb"
URL = "https://api.bcb.gov.br/dados/serie/bcdata.sgs.{}/dados"


def buscar(codigo: int) -> list[dict]:
    """Consulta em blocos de 5 anos (a API limita séries diárias a 10)."""
    linhas = []
    hoje = date.today()
    for ano in range(ANO_INICIAL, hoje.year + 1, 5):
        params = {
            "formato": "json",
            "dataInicial": f"01/01/{ano}",
            "dataFinal": min(date(ano + 4, 12, 31), hoje).strftime("%d/%m/%Y"),
        }
        r = requests.get(URL.format(codigo), params=params,
                         headers={"Accept": "application/json"}, timeout=30)
        if r.status_code == 404:  # bloco sem dados publicados
            continue
        r.raise_for_status()
        linhas += [{"codigo": codigo, **item} for item in r.json()]
    if not linhas:
        raise RuntimeError(f"Série {codigo} não retornou dados")
    return linhas


def main() -> None:
    df = pd.DataFrame([linha for codigo in SERIES for linha in buscar(codigo)])
    df = df[["codigo", "data", "valor"]]
    BANCO.parent.mkdir(exist_ok=True)
    with duckdb.connect(str(BANCO)) as con:
        con.execute("create schema if not exists raw")
        con.execute("create or replace table raw.series as "
                    "select *, current_timestamp as carregado_em from df")
    print(f"{len(df)} linhas gravadas em raw.series")


if __name__ == "__main__":
    main()
