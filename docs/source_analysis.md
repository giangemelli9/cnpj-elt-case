# Análise da Fonte de Dados

## Origem

Receita Federal do Brasil - Cadastro Nacional da Pessoa Jurídica (CNPJ)

## Competência Selecionada

2026-10

## Arquivo Utilizado

Empresas0.zip

## Justificativa

O documento do case delimita explicitamente o escopo para o arquivo Empresas0.zip da competência 2026-10.

## Observações Iniciais

- Arquivo compactado: aproximadamente 544 MB.
- Arquivo descompactado: aproximadamente 2,3 GB.
- Os dados são disponibilizados em formato texto delimitado pela Receita Federal.

## Estratégia de Inspeção Inicial

Devido ao volume do arquivo descompactado (aproximadamente 2,3 GB), a inspeção inicial foi realizada via PowerShell utilizando a leitura parcial do arquivo:

```powershell
gc .\K3241.K03200Y0.D61010.EMPRECSV -Head 5
```

Essa abordagem permitiu identificar a estrutura dos registros, delimitadores e formatos dos dados sem a necessidade de carregar integralmente o arquivo em memória.

## Estrutura Identificada

O arquivo não possui cabeçalho e utiliza ponto e vírgula (`;`) como delimitador.

Campos identificados:

1. CNPJ_BASICO
2. RAZAO_SOCIAL
3. NATUREZA_JURIDICA
4. QUALIFICACAO_RESPONSAVEL
5. CAPITAL_SOCIAL
6. PORTE_EMPRESA
7. ENTE_FEDERATIVO_RESPONSAVEL

### Observações

- Valores textuais são armazenados entre aspas duplas.
- O campo CAPITAL_SOCIAL utiliza vírgula como separador decimal.
- O arquivo possui volume superior a 2 GB após descompressão.
- O arquivo não possui cabeçalho.

## Decisões Tomadas

- O arquivo será obtido diretamente da fonte oficial da Receita Federal durante a execução do pipeline.
- O arquivo bruto não será versionado no GitHub devido ao seu volume.
- A arquitetura adotará o padrão de camadas Raw → Bronze → Silver → Gold.
- A inspeção inicial foi realizada por amostragem para evitar carregamento desnecessário de grandes volumes de dados.
- O processamento será realizado utilizando Python e Pandas devido à simplicidade da solução, facilidade de execução no GitHub Codespaces e aderência ao escopo do case.
- A camada Bronze será utilizada para estruturar os dados brutos através da aplicação dos nomes das colunas identificadas durante a análise da fonte, preservando integralmente os valores originais.