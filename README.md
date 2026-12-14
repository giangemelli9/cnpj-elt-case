# Pipeline de Dados CNPJ

Pipeline de engenharia de dados para processamento da base pública de empresas disponibilizada pela Receita Federal do Brasil.

O projeto utiliza a competência **outubro de 2026** e implementa um fluxo ELT baseado na arquitetura Medallion, organizando os dados nas camadas Raw, Bronze, Silver e Gold.

O objetivo é disponibilizar uma base estruturada e tratada para consumo analítico, permitindo que os usuários desenvolvam suas próprias consultas e análises.

## Objetivo

Preparar os dados cadastrais das empresas para permitir análises que respondam às seguintes perguntas de negócio:

1. Quais naturezas jurídicas concentram mais empresas e qual é o capital social total e médio de cada uma?
2. Como o capital social se distribui por porte empresarial e quais empresas possuem os maiores capitais em cada porte?

As consultas de negócio não fazem parte do escopo de implementação. O foco é disponibilizar uma base confiável, tratada e estruturada para que os consumidores possam desenvolvê-las.

## Tecnologias

- Python
- Pandas
- Git e GitHub
- GitHub Codespaces
- Docker

## Arquitetura

O projeto segue o padrão Medallion, com as seguintes camadas:

- **Raw:** armazenamento do arquivo ZIP original e dos dados extraídos.
- **Bronze:** leitura do CSV original, definição dos nomes das colunas e materialização dos dados em CSV.
- **Silver:** tratamento dos dados e conversão do capital social para formato numérico, mantendo os demais campos como texto.
- **Gold:** disponibilização da base tratada e estruturada para consumo analítico.

### Fluxo de processamento

```mermaid
flowchart TD
    A["Receita Federal<br/>Empresas0.zip"] --> B["Raw<br/>Arquivo original e extraído"]
    B --> C["Bronze<br/>Estruturação dos dados"]
    C --> D["Silver<br/>Tratamento e tipagem"]
    D --> E["Gold<br/>Base para consumo analítico"]
    E --> F["Consultas e análises de negócio"]
```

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

**Observação:** os diretórios de dados e seus arquivos não são versionados no Git devido ao tamanho dos arquivos. Portanto, a estrutura de diretórios deve ser criada localmente antes da execução do pipeline.

## Fonte de dados

Os dados são provenientes dos arquivos públicos do Cadastro Nacional da Pessoa Jurídica (CNPJ), disponibilizados pela Receita Federal do Brasil.

- **Órgão responsável:** Receita Federal do Brasil.
- **Conjunto de dados:** Cadastro Nacional da Pessoa Jurídica (CNPJ).
- **Arquivo utilizado:** `Empresas0.zip`.
- **Competência:** outubro de 2026.

### Obtenção do arquivo

O arquivo de origem deve ser obtido manualmente por meio dos canais oficiais:

- [Repositório oficial de arquivos do CNPJ - Receita Federal](https://arquivos.receitafederal.gov.br/index.php/s/YggdBLfdninEJX9)
- [Portal Brasileiro de Dados Abertos](https://dados.gov.br/)

Procedimento:

1. Acesse o repositório oficial de arquivos.
2. Localize a pasta referente à competência `2026-10`.
3. Baixe o arquivo `Empresas0.zip`, correspondente aos dados de empresas.
4. Disponibilize o arquivo no diretório `data/raw/` do projeto.

O caminho esperado é:

```text
data/raw/Empresas0.zip
```

O arquivo ZIP e os dados processados não são versionados no Git devido ao seu tamanho.

## Execução do projeto

### Pré-requisitos

- Git.
- Docker instalado e em execução.
- Arquivo `Empresas0.zip` disponibilizado em `data/raw/`.

### 1. Clonar o repositório

```bash
git clone https://github.com/giangemelli9/cnpj-elt-case.git
cd cnpj-elt-case
```

### 2. Criar a estrutura de diretórios

Como os diretórios de dados não são versionados no Git, é necessário criá-los localmente após clonar o repositório.

Na raiz do projeto, execute:

```bash
mkdir -p data/raw \
         data/processed/bronze \
         data/processed/silver \
         data/processed/gold
```

O comando `mkdir -p` cria os diretórios necessários e não gera erro caso eles já existam.

A estrutura esperada será:

```text
data/
├── raw/
│   └── Empresas0.zip
└── processed/
    ├── bronze/
    ├── silver/
    └── gold/
```

### 3. Disponibilizar o arquivo de origem

Coloque manualmente o arquivo `Empresas0.zip` no diretório:

```text
data/raw/Empresas0.zip
```

Antes de prosseguir, confirme se o arquivo está disponível:

```bash
ls -lh data/raw/Empresas0.zip
```

### 4. Construir a imagem Docker

Na raiz do projeto, execute:

```bash
docker build -t cnpj-elt-case .
```

### 5. Executar o pipeline

```bash
docker run --rm \
  -v "$(pwd)/data:/app/data" \
  cnpj-elt-case
```

O volume disponibiliza a pasta `data/` do projeto dentro do container, permitindo acessar os arquivos de entrada e persistir os resultados das transformações.

Ao final da execução, o pipeline apresenta os resultados das verificações de qualidade.

### Execução local (alternativa)

Também é possível executar o projeto diretamente em um ambiente Python:

```bash
pip install -r requirements.txt
python -m src.main
```

A estrutura de diretórios e o arquivo de origem também devem estar disponíveis para essa modalidade de execução.

## Processamento

Devido ao tamanho da base, o processamento é realizado em lotes de **500.000 registros**, reduzindo a necessidade de carregar todo o arquivo na memória.

As camadas possuem as seguintes características:

- **Bronze:** preserva os valores originais dos campos, adicionando os nomes das colunas e materializando os dados em CSV.
- **Silver:** realiza o tratamento dos dados e converte o campo `CAPITAL_SOCIAL` para formato numérico, mantendo os demais campos como texto durante a leitura.
- **Gold:** disponibiliza a base tratada em um arquivo CSV próprio, preservando os registros e os sete campos da fonte.

## Qualidade dos dados

A rotina de qualidade verifica:

- Quantidade total de registros por camada.
- Identificadores duplicados.
- Campos vazios.
- Capitais sociais ausentes, inválidos ou negativos.
- Preservação de registros com razão social vazia e natureza jurídica `0000`.
- Comparação do volume de registros entre Bronze e Silver.
- Comparação do volume de registros entre Silver e Gold.

### Resultado da validação

Na execução realizada:

| Verificação | Resultado |
|---|---:|
| Registros processados | 30.063.698 |
| Identificadores duplicados | 0 |
| Capitais ausentes | 0 |
| Capitais inválidos | 0 |
| Capitais negativos | 0 |
| Registros anômalos identificados e preservados | 3 |
| Volumes Bronze e Silver | Iguais |
| Volumes Silver e Gold | Iguais |

**Resultado final da validação: APROVADO.**

## Decisões técnicas e trade-offs

- **Pandas:** escolhido pela familiaridade com manipulação de dados tabulares e capacidade de processamento em lotes.
- **Processamento em chunks:** adotado devido ao volume da fonte, evitando carregar todos os registros simultaneamente na memória.
- **Arquitetura Medallion:** utilizada para separar ingestão, estruturação, tratamento e disponibilização dos dados.
- **Arquivos CSV:** utilizados para materializar as camadas, mantendo uma solução simples e reproduzível.
- **Ingestão manual:** escolhida para manter a implementação inicial simples, sem dependência de serviços externos ou automação de download.
- **Docker:** utilizado para padronizar o ambiente de execução e reduzir dependências na máquina hospedeira.

## Limitações e próximos passos

- A disponibilização do arquivo de origem é manual.
- O pipeline realiza o processamento completo da base, sem processamento incremental.
- A camada Gold disponibiliza os dados tratados, sem agregações ou indicadores de negócio pré-calculados.
- A validação de códigos cadastrais poderá ser ampliada com os respectivos domínios oficiais da Receita Federal.
- Futuras evoluções podem incluir automatização da ingestão, monitoramento das execuções, histórico de processamento e disponibilização de formatos colunares, como Parquet.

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