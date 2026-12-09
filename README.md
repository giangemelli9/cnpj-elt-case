# Pipeline de Dados CNPJ

Pipeline de engenharia de dados para processamento da base pública de empresas disponibilizada pela Receita Federal do Brasil.

O projeto utiliza a competência **outubro de 2026** e implementa um fluxo ELT baseado na arquitetura Medallion, organizando os dados nas camadas Raw, Bronze, Silver e Gold.

## Objetivo

Preparar os dados cadastrais das empresas para permitir a realização de análises que respondam às seguintes perguntas:

1. Quais naturezas jurídicas possuem o maior número de empresas? Qual é o capital social total e médio por natureza?
2. Como o capital social está distribuído por porte empresarial? Quais empresas possuem os maiores capitais em cada porte?

O projeto disponibiliza uma base estruturada e tratada para que os consumidores possam desenvolver suas próprias consultas e análises.

## Tecnologias

- Python
- Pandas
- Git e GitHub
- GitHub Codespaces
- Docker

## Arquitetura

O projeto segue o padrão Medallion:

- **Raw:** armazenamento do arquivo ZIP original e dos dados extraídos.
- **Bronze:** leitura do CSV original, definição dos nomes das colunas e materialização dos dados em CSV.
- **Silver:** tratamento dos dados e conversão do capital social para formato numérico.
- **Gold:** disponibilização da base tratada e estruturada para consumo analítico.

O fluxo é coordenado pelo arquivo `src/main.py`.

## Estrutura do projeto

```text
.
├── data/
│   ├── raw/
│   └── processed/
│       ├── bronze/
│       ├── silver/
│       └── gold/
├── docs/
│   ├── architecture.md
│   └── source_analysis.md
├── src/
│   ├── extract/
│   │   └── extract_zip.py
│   ├── transform/
│   │   ├── bronze.py
│   │   ├── silver.py
│   │   └── gold.py
│   ├── quality/
│   │   └── data_quality.py
│   └── main.py
├── .dockerignore
├── .gitignore
├── Dockerfile
├── requirements.txt
└── README.md
```

## Fonte de dados

Os dados são provenientes dos arquivos públicos do Cadastro Nacional da Pessoa Jurídica (CNPJ), disponibilizados pela Receita Federal.

Arquivo utilizado:

- `Empresas0.zip`
- Competência: outubro de 2026

O arquivo deve ser disponibilizado manualmente no diretório `data/raw/`.

O ZIP e os arquivos processados não são versionados no Git.

## Execução do projeto

### Pré-requisitos

- Git
- Docker instalado e em execução
- Arquivo `Empresas0.zip` disponibilizado em `data/raw/`

### 1. Construir a imagem Docker

Na raiz do projeto, execute:

```bash
docker build -t cnpj-elt-case .
```

### 2. Executar o pipeline

```bash
docker run --rm \
  -v "$(pwd)/data:/app/data" \
  cnpj-elt-case
```

O volume disponibiliza a pasta `data/` do projeto dentro do container, permitindo acessar os arquivos de entrada e persistir os resultados das transformações.

Ao final da execução, o pipeline apresenta o resultado das verificações de qualidade.

### Execução local (alternativa)

Também é possível executar o projeto diretamente no ambiente Python:

```bash
pip install -r requirements.txt
python -m src.main
```

## Processamento

Devido ao tamanho da base, o processamento é realizado em lotes de 500.000 registros, reduzindo a necessidade de carregar todo o arquivo na memória.

A camada Bronze preserva os valores originais dos campos, enquanto a Silver converte o campo `CAPITAL_SOCIAL` para formato numérico, mantendo os demais campos como texto durante a leitura.

A camada Gold disponibiliza a base tratada em um arquivo CSV próprio, preservando os registros e os sete campos da fonte.

## Qualidade dos dados

A rotina de qualidade verifica:

- Quantidade total de registros por camada.
- Identificadores duplicados.
- Campos vazios.
- Capitais sociais ausentes, inválidos ou negativos.
- Preservação de registros com razão social vazia e natureza jurídica `0000`.
- Comparação do volume de registros entre Bronze e Silver.

### Resultado da validação

Na execução realizada:

- Registros processados: 30.063.698.
- Identificadores duplicados: 0.
- Capitais ausentes: 0.
- Capitais inválidos: 0.
- Capitais negativos: 0.
- Registros anômalos identificados e preservados: 3.
- Volumes Bronze e Silver: iguais.
- Volume Silver e Gold: iguais.

**Resultado final da validação: APROVADO.**

## Documentação adicional

- [Arquitetura](docs/architecture.md)
- [Análise da fonte de dados](docs/source_analysis.md)

## Status do projeto

- [x] Análise da fonte de dados.
- [x] Extração do arquivo ZIP.
- [x] Implementação da camada Bronze.
- [x] Implementação da camada Silver.
- [x] Implementação da camada Gold.
- [x] Verificações de qualidade.
- [x] Orquestração do pipeline.
- [x] Containerização com Docker.
- [x] Execução completa do pipeline em container.
- [x] Validação do volume de registros entre as camadas.

## Limitações e próximos passos

- A disponibilização do arquivo de origem é manual.
- O pipeline realiza o processamento completo da base, sem processamento incremental.
- A camada Gold disponibiliza os dados tratados, sem agregações ou indicadores de negócio pré-calculados.
- A validação de códigos cadastrais poderá ser ampliada com os respectivos domínios oficiais da Receita Federal.
- Futuras evoluções podem incluir automatização da ingestão, monitoramento das execuções, histórico de processamento e disponibilização de formatos colunares, como Parquet.