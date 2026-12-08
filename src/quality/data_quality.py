
from pathlib import Path
import pandas as pd


COLUNAS = [
    "CNPJ_BASICO",
    "RAZAO_SOCIAL",
    "NATUREZA_JURIDICA",
    "QUALIFICACAO_RESPONSAVEL",
    "CAPITAL_SOCIAL",
    "PORTE_EMPRESA",
    "ENTE_FEDERATIVO_RESPONSAVEL",
]


def analisar_camada(nome, arquivo, capital_com_virgula=False):
    if not arquivo.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {arquivo}")

    total_registros = 0
    campos_vazios = {coluna: 0 for coluna in COLUNAS}
    identificadores = set()
    duplicados = 0
    capitais_ausentes = 0
    capitais_invalidos = 0
    capitais_negativos = 0
    registros_anomalos = 0

    for lote in pd.read_csv(
        arquivo,
        sep=";",
        dtype="string",
        keep_default_na=False,
        chunksize=500000,
    ):
        total_registros += len(lote)

        for coluna in COLUNAS:
            campos_vazios[coluna] += lote[coluna].eq("").sum()

        # Verifica identificadores duplicados
        for cnpj in lote["CNPJ_BASICO"]:
            if cnpj in identificadores:
                duplicados += 1
            else:
                identificadores.add(cnpj)

        # Verifica o capital social
        capital = lote["CAPITAL_SOCIAL"]

        if capital_com_virgula:
            capital = capital.str.replace(",", ".", regex=False)

        ausentes = capital.eq("")
        valores = pd.to_numeric(
            capital.mask(ausentes, pd.NA),
            errors="coerce",
        )

        capitais_ausentes += ausentes.sum()
        capitais_invalidos += ((~ausentes) & valores.isna()).sum()
        capitais_negativos += (valores < 0).sum()

        # Acompanha registros sem razão social e com natureza 0000
        anomalos = (
            lote["RAZAO_SOCIAL"].eq("")
            & lote["NATUREZA_JURIDICA"].eq("0000")
        )
        registros_anomalos += anomalos.sum()

        print(f"{nome}: {total_registros:,} registros analisados.")

    return {
        "nome": nome,
        "total_registros": total_registros,
        "campos_vazios": campos_vazios,
        "duplicados": duplicados,
        "capitais_ausentes": capitais_ausentes,
        "capitais_invalidos": capitais_invalidos,
        "capitais_negativos": capitais_negativos,
        "registros_anomalos": registros_anomalos,
    }


def exibir_relatorio(resultado):
    print(f"\n========== {resultado['nome'].upper()} ==========")
    print(f"Total de registros: {resultado['total_registros']:,}")
    print(f"Identificadores duplicados: {resultado['duplicados']:,}")

    print("\nCampos vazios:")
    for coluna, quantidade in resultado["campos_vazios"].items():
        print(f"{coluna}: {quantidade:,}")

    print("\nCapital social:")
    print(f"Ausentes: {resultado['capitais_ausentes']:,}")
    print(f"Inválidos: {resultado['capitais_invalidos']:,}")
    print(f"Negativos: {resultado['capitais_negativos']:,}")

    print(
        "Registros sem razão social e com natureza 0000: "
        f"{resultado['registros_anomalos']:,}"
    )


def validate_data_quality():
    bronze = analisar_camada(
        "Bronze",
        Path("data/processed/bronze/empresas.csv"),
        capital_com_virgula=True,
    )

    silver = analisar_camada(
        "Silver",
        Path("data/processed/silver/empresas.csv"),
    )

    exibir_relatorio(bronze)
    exibir_relatorio(silver)

    print("\n========== COMPARAÇÃO BRONZE x SILVER ==========")

    volumes_iguais = (
        bronze["total_registros"] == silver["total_registros"]
    )
    anomalias_preservadas = (
        bronze["registros_anomalos"] == silver["registros_anomalos"]
    )

    print(f"Volumes iguais: {'SIM' if volumes_iguais else 'NÃO'}")
    print(
        "Registros anômalos preservados: "
        f"{'SIM' if anomalias_preservadas else 'NÃO'}"
    )

    validacao_ok = (
        volumes_iguais
        and anomalias_preservadas
        and bronze["duplicados"] == 0
        and silver["duplicados"] == 0
        and silver["capitais_invalidos"] == 0
        and silver["capitais_negativos"] == 0
    )

    print("\n==============================================")
    print(
        "RESULTADO FINAL: "
        + ("APROVADO" if validacao_ok else "REVISAR")
    )

    if not validacao_ok:
        raise ValueError("A validação de qualidade encontrou problemas.")


if __name__ == "__main__":
    validate_data_quality()
