
# Pipeline de Dados CNPJ

Pipeline de engenharia de dados para processamento da base pública de empresas disponibilizada pela Receita Federal do Brasil.

O projeto utiliza a competência **outubro de 2026** e implementa um fluxo ELT baseado na arquitetura Medallion, organizando os dados nas camadas Raw, Bronze e Silver. A camada Gold será responsável por disponibilizar os indicadores para análise de negócio.

## Objetivo

Preparar os dados cadastrais das empresas para responder às seguintes perguntas:

1. Quais naturezas jurídicas possuem o maior número de empresas? Qual é o capital social total e médio por natureza?
2. Como o capital social está distribuído por porte empresarial? Quais empresas possuem os maiores capitais em cada porte?

## Tecnologias

- Python
- Pandas
- Git e GitHub
- GitHub Codespaces
- Docker (estrutura de execução em container a implementar)

## Arquitetura

O projeto segue o padrão Medallion:

- **Raw:** armazenamento do arquivo ZIP original e dos dados extraídos.
- **Bronze:** leitura do CSV original, definição dos nomes das colunas e materialização dos dados em CSV.
- **Silver:** tratamento dos tipos de dados e conversão do capital social para formato numérico.
- **Gold:** camada planejada para agregações e indicadores de negócio.

## Estrutura do projeto

```text
.
├── data/
│   ├── raw/
│   └── processed/
│       ├── bronze/
│       └── silver/
├── docs/
│   ├── architecture.md
│   └── source_analysis.md
├── src/
│   ├── extract/
│   │   └── extract_zip.py
│   ├── transform/
│   │   ├── bronze.py
│   │   └── silver.py
│   ├── quality/
│   │   └── data_quality.py
│   └── main.py
├── requirements.txt
└── README.md
```

## Fonte de dados

Os dados são provenientes dos arquivos públicos do Cadastro Nacional da Pessoa Jurídica (CNPJ), disponibilizados pela Receita Federal.

Arquivo utilizado:

- `Empresas0.zip`
- Competência: outubro de 2026

O arquivo deve ser disponibilizado manualmente no diretório `data/raw/`.

O ZIP e os arquivos processados não devem ser versionados no Git.

## Execução

### 1. Instalar dependências

```bash
pip install -r requirements.txt
```

### 2. Extrair o arquivo de origem

```bash
python -c "from src.extract.extract_zip import extract_zip; extract_zip()"
```

### 3. Gerar a camada Bronze

```bash
python -c "from src.transform.bronze import create_bronze; create_bronze()"
```

### 4. Gerar a camada Silver

```bash
python -c "from src.transform.silver import create_silver; create_silver()"
```

### 5. Executar as verificações de qualidade

```bash
python -m src.quality.data_quality
```

## Processamento

Devido ao tamanho da base, o processamento é realizado em lotes de 500.000 registros, reduzindo a necessidade de carregar todo o arquivo na memória.

A camada Bronze preserva os valores originais dos campos, enquanto a Silver converte o campo `CAPITAL_SOCIAL` para formato numérico, mantendo os demais campos como texto durante a leitura.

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

## Documentação adicional

- [Arquitetura](docs/architecture.md)
- [Análise da fonte de dados](docs/source_analysis.md)

## Status do projeto

- [x] Análise da fonte de dados.
- [x] Extração do arquivo ZIP.
- [x] Implementação da camada Bronze.
- [x] Implementação da camada Silver.
- [x] Verificações de qualidade Bronze e Silver.
- [ ] Implementação da camada Gold.
- [ ] Consultas e indicadores de negócio.
- [ ] Orquestração do pipeline.
- [ ] Execução completa em containers.

## Limitações e próximos passos

- A disponibilização do arquivo de origem é manual.
- O pipeline ainda não possui orquestração automatizada.
- A camada Gold e os indicadores de negócio ainda serão implementados.
- A execução em containers será adicionada para facilitar a reprodução do ambiente.
- A validação de códigos cadastrais poderá ser ampliada com os respectivos domínios oficiais da Receita Federal.
