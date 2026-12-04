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

- Arquivo compactado: aproximadamente 544 MB
- Arquivo descompactado: aproximadamente 2,3 GB
- Os dados são disponibilizados em formato texto pela Receita Federal.
- O volume do arquivo exige processamento por ferramenta analítica adequada, não sendo apropriado para manipulação via Excel.

## Próximos Passos

1. Identificar estrutura do arquivo.
2. Identificar delimitador e codificação.
3. Definir estratégia de carga no DuckDB.
4. Construir pipeline ELT.