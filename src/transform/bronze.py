from pathlib import Path
import pandas as pd


def create_bronze():

    arquivo = Path("data/raw/K3241.K03200Y0.D61010.EMPRECSV")
    destino = Path("data/processed/bronze/empresas.csv")

    colunas = [
        "CNPJ_BASICO",
        "RAZAO_SOCIAL",
        "NATUREZA_JURIDICA",
        "QUALIFICACAO_RESPONSAVEL",
        "CAPITAL_SOCIAL",
        "PORTE_EMPRESA",
        "ENTE_FEDERATIVO_RESPONSAVEL"
    ]

    destino.parent.mkdir(parents=True, exist_ok=True)

    for i, lote in enumerate(
        pd.read_csv(
            arquivo,
            sep=";",
            header=None,
            encoding="latin1",
            dtype="string",
            keep_default_na=False,
            chunksize=500000
        )
    ):
        lote.columns = colunas

        lote.to_csv(
            destino,
            sep=";",
            index=False,
            encoding="utf-8",
            mode="w" if i == 0 else "a",
            header=i == 0
        )

        print(f"Lote {i + 1} processado.")

    print("Camada Bronze criada com sucesso!")