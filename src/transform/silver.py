
from pathlib import Path
import pandas as pd


def create_silver():

    arquivo = Path("data/processed/bronze/empresas.csv")
    destino = Path("data/processed/silver/empresas.csv")

    tipos = {
        "CNPJ_BASICO": "string",
        "RAZAO_SOCIAL": "string",
        "NATUREZA_JURIDICA": "string",
        "QUALIFICACAO_RESPONSAVEL": "string",
        "CAPITAL_SOCIAL": "string",
        "PORTE_EMPRESA": "string",
        "ENTE_FEDERATIVO_RESPONSAVEL": "string"
    }

    destino.parent.mkdir(parents=True, exist_ok=True)

    total_ausentes = 0
    total_invalidos = 0

    for i, lote in enumerate(
        pd.read_csv(
            arquivo,
            sep=";",
            dtype=tipos,
            keep_default_na=False,
            chunksize=500000
        )
    ):

        capital = lote["CAPITAL_SOCIAL"].str.replace(
            ",", ".", regex=False
        )

        ausentes = capital.eq("")
        valores_numericos = pd.to_numeric(
            capital.mask(ausentes, pd.NA),
            errors="coerce"
        )

        invalidos = (~ausentes) & valores_numericos.isna()

        total_ausentes += ausentes.sum()
        total_invalidos += invalidos.sum()

        lote["CAPITAL_SOCIAL"] = valores_numericos.astype("Float64")

        lote.to_csv(
            destino,
            sep=";",
            index=False,
            encoding="utf-8",
            mode="w" if i == 0 else "a",
            header=i == 0
        )

        print(f"Lote {i + 1} processado.")

    print("Camada Silver criada com sucesso!")
    print(f"Capitais ausentes: {total_ausentes}")
    print(f"Capitais inválidos: {total_invalidos}")
