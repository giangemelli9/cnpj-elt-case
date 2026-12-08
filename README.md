# CNPJ ELT Case

Projeto de Engenharia de Dados desenvolvido como solução para um case técnico utilizando dados públicos do Cadastro Nacional da Pessoa Jurídica (CNPJ), disponibilizados pela Receita Federal.

## Objetivo

Construir um pipeline ELT para ingestão, processamento e disponibilização de dados empresariais, permitindo análises sobre natureza jurídica, capital social e porte das empresas.

## Fonte de Dados

Receita Federal do Brasil.

Competência: 2026-10

Arquivo: Empresas0.zip

O arquivo deve ser disponibilizado previamente em:

```text
data/raw/Empresas0.zip
```

## Tecnologias

- Python
- Pandas
- Git e GitHub
- GitHub Codespaces
- Docker (implementação em andamento)

## Arquitetura

A solução utiliza uma arquitetura baseada em camadas:

```text
Raw → Bronze → Silver → Gold
```

- Raw: armazenamento da fonte original.
- Bronze: estruturação inicial dos registros.
- Silver: limpeza e padronização.
- Gold: disponibilização dos dados para análises de negócio.

## Estrutura do Projeto

```text
cnpj-elt-case/
├── data/
│   ├── raw/
│   └── processed/
│       ├── bronze/
│       ├── silver/
│       └── gold/
├── docs/
├── src/
│   ├── extract/
│   ├── transform/
│   ├── quality/
│   └── main.py
├── requirements.txt
└── README.md
```

## Configuração do Ambiente

Instale as dependências:

```bash
pip install -r requirements.txt
```

## Execução Atual

A extração do arquivo ZIP pode ser executada com:

```bash
python src/main.py
```

A geração da camada Bronze pode ser executada com:

```bash
python -c "from src.transform.bronze import create_bronze; create_bronze()"
```

O resultado será materializado em:

```text
data/processed/bronze/empresas.csv
```

## Processamento

A leitura dos dados utiliza Pandas com processamento em lotes de 500.000 registros, reduzindo o consumo de memória durante a transformação.

## Perguntas de Negócio

A solução deverá permitir responder:

1. Quais naturezas jurídicas possuem maior quantidade de empresas e qual o capital social total e médio por natureza?
2. Como o capital social está distribuído por porte empresarial e quais empresas possuem os maiores capitais em cada porte?

## Documentação

Consulte:

- `docs/architecture.md`: arquitetura e decisões técnicas.
- `docs/source_analysis.md`: análise da fonte de dados.

## Status do Projeto

Em desenvolvimento.

As camadas Raw e Bronze foram implementadas. As transformações Silver e Gold, validações de qualidade, execução integrada e containerização ainda serão desenvolvidas.

## Limitações e Próximas Etapas

- Implementar as transformações Silver e Gold.
- Criar validações de qualidade.
- Integrar as etapas em um único pipeline.
- Implementar execução em Docker.
- Expandir os testes automatizados.