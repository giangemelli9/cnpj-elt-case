from pathlib import Path
from zipfile import ZipFile


def extract_zip():
    zip_path = Path("data/raw/Empresas0.zip")

    if not zip_path.exists():
        raise FileNotFoundError(
            "Arquivo Empresas0.zip não encontrado em data/raw"
        )

    print("Iniciando extração do arquivo ZIP...")

    with ZipFile(zip_path, "r") as zip_ref:
        zip_ref.extractall("data/raw")

    print("Extração concluída com sucesso.")