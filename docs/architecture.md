# Arquitetura da Solução

## 1. Objetivo

Construir um processo ELT para ingestão, transformação e disponibilização dos dados públicos do Cadastro Nacional da Pessoa Jurídica (CNPJ), utilizando o arquivo Empresas0.zip da competência 2026-10, disponibilizado pela Receita Federal.

## 2. Visão Geral

Arquivo fornecido pela Receita Federal
↓
Raw
↓
Extração do ZIP
↓
Bronze
↓
Silver
↓
Gold

As etapas Silver e Gold estão em desenvolvimento.

## 3. Estrutura do Projeto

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
├── .gitignore
├── requirements.txt
└── README.md
```

## 4. Tecnologias Escolhidas

### Python
Linguagem principal utilizada na implementação do pipeline.

### Pandas
Biblioteca utilizada para leitura, processamento e transformação dos dados.

### Git e GitHub
Utilizados para versionamento do código e documentação.

### GitHub Codespaces
Ambiente de desenvolvimento utilizado para garantir consistência e facilitar a execução da solução.

### Docker
Previsto para empacotamento da aplicação e suas dependências, garantindo execução em containers.

## 5. Arquitetura de Camadas

### Raw

Armazena o arquivo original Empresas0.zip e o arquivo extraído, sem transformações de negócio.

O arquivo ZIP é disponibilizado previamente na pasta data/raw.

Objetivos:
- Preservar a fonte original.
- Permitir reprocessamentos.
- Manter rastreabilidade.

### Bronze

Primeira estruturação dos dados.

Responsabilidades:
- Leitura do arquivo CSV.
- Aplicação dos nomes das sete colunas.
- Preservação dos valores originais.
- Materialização em arquivo CSV.

O processamento utiliza Pandas com leitura em lotes de 500.000 registros, reduzindo a necessidade de carregar todo o arquivo em memória.

### Silver

Responsável pela limpeza e padronização dos dados.

Transformações planejadas:
- Conversão de tipos.
- Tratamento de valores ausentes.
- Conversão do CAPITAL_SOCIAL para formato numérico.
- Padronização dos campos utilizados nas análises.

### Gold

Camada orientada ao consumo analítico.

Deverá disponibilizar informações para responder às perguntas de negócio:
- Quantidade de empresas por natureza jurídica.
- Capital social total e médio por natureza jurídica.
- Distribuição do capital social por porte empresarial.
- Empresas com maior capital social dentro de cada porte.

## 6. Decisões Arquiteturais

### Ingestão da fonte

Optou-se por disponibilizar o arquivo Empresas0.zip previamente na pasta data/raw, em vez de implementar o download automático nesta versão.

Essa decisão reduz a complexidade inicial de ingestão e mantém o escopo concentrado no processamento e transformação dos dados.

### Processamento em lotes

O arquivo descompactado possui aproximadamente 2,2 GB.

Foi adotado o processamento em lotes para controlar o consumo de memória.

Após testes com lotes de 100.000 e 500.000 registros, a configuração de 500.000 foi utilizada com sucesso, reduzindo a quantidade de lotes de aproximadamente 301 para 61.

### Materialização das camadas

As camadas Bronze, Silver e Gold serão armazenadas em arquivos.

Essa abordagem reduz a complexidade operacional e atende ao escopo inicial do case.

### Não utilização de banco analítico

A utilização de DuckDB ou PostgreSQL foi considerada, mas optou-se inicialmente por Python e Pandas, priorizando simplicidade e execução em containers.

## 7. Evoluções Futuras

- Download automático da competência mais recente.
- Processamento incremental.
- Histórico de execuções.
- Persistência em banco analítico.
- Orquestração dedicada.
- Monitoramento e observabilidade.