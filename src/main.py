
from src.extract.extract_zip import extract_zip
from src.transform.bronze import create_bronze
from src.transform.silver import create_silver
from src.transform.gold import create_gold
from src.quality.data_quality import validate_data_quality


def main():
    print("Iniciando pipeline CNPJ...")

    print("\nETAPA 1: EXTRAÇÃO")
    extract_zip()

    print("\nETAPA 2: BRONZE")
    create_bronze()

    print("\nETAPA 3: SILVER")
    create_silver()

    print("\nETAPA 4: GOLD")
    create_gold()

    print("\nETAPA 5: QUALIDADE")
    validate_data_quality()

    print("\nPipeline CNPJ finalizado com sucesso!")


if __name__ == "__main__":
    main()
