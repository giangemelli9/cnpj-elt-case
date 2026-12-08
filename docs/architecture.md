# Arquitetura da Solução

## Objetivo

Construir um processo ELT de ponta a ponta para ingestão, tratamento e disponibilização dos dados do Cadastro Nacional da Pessoa Jurídica (CNPJ), utilizando o arquivo Empresas0.zip disponibilizado pela Receita Federal.

## Visão Geral da Arquitetura

Receita Federal
↓
Download Automático
↓
Raw
↓
Bronze
↓
Silver
↓
Gold

## Estrutura do Projeto

```text
cnpj-elt-case
│
├── data
│   ├── raw
│   └── processed
│       ├── bronze
│       ├── silver
│       └── gold
│
├── docs
│
└── src
    ├── extract
    ├── transform
    ├── quality
    └── main.py
```

## Tecnologias Escolhidas

### GitHub

Utilizado para versionamento do código, documentação e compartilhamento da solução.

### GitHub Codespaces

Utilizado como ambiente de desenvolvimento para garantir reprodutibilidade e evitar dependências locais.

### Python

Utilizado como linguagem principal para implementação do pipeline.

### Pandas

Utilizado para leitura, transformação e materialização dos dados nas camadas Bronze, Silver e Gold.

## Arquitetura de Camadas

### Raw

Armazena os arquivos originais obtidos diretamente da Receita Federal sem qualquer alteração.

Objetivos:

- Preservar a rastreabilidade do dado.
- Permitir reprocessamentos futuros.
- Garantir que a fonte original permaneça disponível.

### Bronze

Representa a primeira estruturação dos dados.

Nesta camada os registros recebem nomes de colunas e passam a possuir formato tabular consistente, preservando os valores originais da fonte.

Principais ações:

- Aplicação dos nomes das colunas.
- Padronização da estrutura tabular.
- Nenhuma regra de negócio aplicada.

### Silver

Responsável pelo tratamento e padronização dos dados.

Principais ações:

- Conversão de tipos.
- Tratamento de valores nulos.
- Padronização dos formatos.
- Conversão do campo CAPITAL_SOCIAL para formato numérico.

### Gold

Camada orientada ao consumo analítico.

Responsável por disponibilizar os dados de forma simples para responder às perguntas de negócio propostas pelo case.

## Decisões Arquiteturais

### Download Automático

O pipeline realiza automaticamente a obtenção do arquivo Empresas0.zip diretamente da fonte oficial da Receita Federal.

### Materialização das Camadas

As camadas Bronze, Silver e Gold são materializadas em arquivos dentro da estrutura do projeto.

Essa abordagem foi escolhida por reduzir a complexidade da solução e atender adequadamente ao escopo do case.

### Não Utilização de Banco Analítico

A utilização de um banco analítico (como DuckDB ou PostgreSQL) foi avaliada durante a fase de desenho da solução.

Entretanto, considerando o escopo reduzido do case, a necessidade de simplicidade operacional e a execução integral dentro do GitHub Codespaces, optou-se por uma abordagem baseada em Python e Pandas.

## Evoluções Futuras

- Identificação automática da competência mais recente publicada pela Receita Federal.
- Download incremental apenas para competências ainda não processadas.
- Controle histórico de execuções.
- Materialização em banco analítico para suportar volumes maiores de dados.
- Implementação de orquestração dedicada para execução recorrente.