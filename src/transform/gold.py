
from pathlib import Path
import pandas as pd


def create_gold():
    arquivo = Path("data/processed/silver/empresas.csv")
    destino = Path("data/processed/gold/empresas.csv")

    destino.parent.mkdir(parents=True, exist_ok=True)

    for i, lote in enumerate(
        pd.read_csv(
            arquivo,
            sep=";",
            dtype="string",
            keep_default_na=False,
            chunksize=500000,
        )
    ):
        lote.to_csv(
            destino,
            sep=";",
            index=False,
            encoding="utf-8",
            mode="w" if i == 0 else "a",
            header=i == 0,
        )

        print(f"Lote {i + 1} processado.")

    print("Camada Gold criada com sucesso!")


if __name__ == "__main__":
    create_gold()