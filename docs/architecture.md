
# Arquitetura do Pipeline

## 1. Objetivo

Construir um pipeline ELT para processar os dados públicos de empresas da Receita Federal, utilizando a competência de outubro de 2026.

O objetivo é transformar os dados cadastrais em informações estruturadas para análises relacionadas à natureza jurídica, porte empresarial e capital social.

## 2. Visão geral

O projeto adota a arquitetura Medallion, dividida em quatro camadas:

```text
Arquivo de origem
      |
      v
     RAW
      |
      v
   EXTRAÇÃO
      |
      v
   BRONZE
      |
      v
   SILVER
      |
      v
    GOLD
      |
      v
Indicadores de negócio
```

## 3. Camadas

### Raw

Armazena o arquivo ZIP original disponibilizado pela Receita Federal e o arquivo CSV extraído.

O arquivo de origem é disponibilizado manualmente no diretório `data/raw/`.

Essa decisão mantém a ingestão simples nesta primeira versão, sem dependência de serviços externos ou credenciais.

### Bronze

Realiza a leitura do CSV original e atribui nomes às sete colunas do conjunto de dados.

Características:

- Separador de campos: ponto e vírgula.
- Codificação de origem: Latin-1.
- Arquivo de origem sem cabeçalho.
- Valores preservados durante a ingestão.
- Materialização em CSV com codificação UTF-8.
- Processamento em lotes de 500.000 registros.

### Silver

Responsável pelo tratamento inicial dos dados.

Características:

- Leitura dos campos como texto para evitar inferências inadequadas.
- Conversão de `CAPITAL_SOCIAL` para formato numérico.
- Conversão da vírgula decimal para ponto decimal.
- Preservação dos campos vazios.
- Materialização dos dados tratados em CSV.

Os campos identificadores e códigos cadastrais permanecem como texto durante o processamento, preservando zeros à esquerda e evitando interpretações numéricas indevidas.

### Gold

Camada planejada para disponibilizar os dados agregados para consumo analítico.

Indicadores previstos:

- Quantidade de empresas por natureza jurídica.
- Capital social total por natureza jurídica.
- Capital social médio por natureza jurídica.
- Distribuição do capital social por porte empresarial.
- Empresas com maiores capitais sociais em cada porte.

## 4. Processamento em lotes

A base possui aproximadamente 30 milhões de registros.

Para reduzir o consumo de memória, a leitura é realizada utilizando Pandas com `chunksize=500000`.

Durante os testes, foram avaliadas diferentes quantidades de registros por lote:

- 100.000 registros: aproximadamente 301 lotes.
- 500.000 registros: aproximadamente 61 lotes.

Foi adotado o lote de 500.000 registros considerando o ambiente disponível no GitHub Codespaces e o resultado dos testes realizados.

## 5. Qualidade dos dados

A rotina `src/quality/data_quality.py` realiza verificações nas camadas Bronze e Silver.

Verificações implementadas:

- Volume total de registros.
- Identificadores duplicados.
- Quantidade de campos vazios por coluna.
- Capital social ausente, inválido ou negativo.
- Identificação de registros sem razão social e com natureza jurídica `0000`.
- Comparação do volume de registros entre Bronze e Silver.
- Comparação da quantidade de registros anômalos entre as camadas.

A validação é considerada aprovada quando os volumes e registros anômalos são preservados, não existem identificadores duplicados e a Silver não apresenta capital inválido ou negativo.

## 6. Decisões arquiteturais

### Pandas

Foi escolhido pela facilidade de manipulação de arquivos CSV, leitura em lotes e disponibilidade de recursos para tratamento dos dados.

### CSV como formato intermediário

As camadas Bronze e Silver são materializadas em CSV para manter o processo simples, transparente e fácil de inspecionar.

Como limitação, o CSV não armazena metadados de tipos de dados. Por isso, os tipos são definidos explicitamente durante a leitura.

### Ingestão manual

A disponibilização do arquivo ZIP é manual nesta versão. Isso evita adicionar uma etapa de download e dependências externas antes de consolidar o fluxo principal de transformação.

### Processamento em lotes

A leitura em lotes evita carregar toda a base na memória de uma só vez e permite processar o conjunto de dados em um ambiente com recursos limitados.

## 7. Limitações e evoluções futuras

- Automatizar o download da competência mais recente.
- Implementar processamento incremental.
- Implementar a camada Gold.
- Avaliar Parquet como formato de armazenamento analítico.
- Implementar orquestração e histórico de execução.
- Adicionar logs estruturados e métricas de execução.
- Ampliar as regras de validação com os domínios oficiais da Receita Federal.
- Disponibilizar execução reproduzível em containers.