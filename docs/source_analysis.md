# Análise da Fonte de Dados

## 1. Origem

Receita Federal do Brasil - Cadastro Nacional da Pessoa Jurídica (CNPJ).

## 2. Competência Selecionada

2026-10.

## 3. Arquivo Utilizado

Empresas0.zip.

Arquivo extraído:

K3241.K03200Y0.D61010.EMPRECSV

## 4. Características da Fonte

- Arquivo compactado: aproximadamente 545 MB.
- Arquivo descompactado: aproximadamente 2,2 GB.
- Formato: texto delimitado.
- Delimitador: ponto e vírgula (;).
- Não possui cabeçalho.
- Valores textuais utilizam aspas duplas.
- CAPITAL_SOCIAL utiliza vírgula como separador decimal.

## 5. Inspeção Inicial

A inspeção foi realizada por leitura parcial do arquivo, evitando carregar integralmente os dados em memória.

Comando utilizado inicialmente:

```powershell
gc .\K3241.K03200Y0.D61010.EMPRECSV -Head 5
```

Posteriormente, foi realizada uma leitura de amostra utilizando Pandas, confirmando a existência de sete colunas.

## 6. Estrutura Identificada

| Campo | Descrição |
|---|---|
| CNPJ_BASICO | Identificador básico do CNPJ |
| RAZAO_SOCIAL | Razão social da empresa |
| NATUREZA_JURIDICA | Código da natureza jurídica |
| QUALIFICACAO_RESPONSAVEL | Código da qualificação do responsável |
| CAPITAL_SOCIAL | Capital social declarado |
| PORTE_EMPRESA | Código do porte empresarial |
| ENTE_FEDERATIVO_RESPONSAVEL | Ente federativo responsável |

## 7. Decisões de Processamento

- Utilização de Python e Pandas.
- Leitura do CSV sem cabeçalho.
- Utilização de ponto e vírgula como delimitador.
- Definição explícita dos nomes das colunas.
- Preservação inicial dos valores como texto.
- Processamento em lotes para controle de memória.
- Materialização da camada Bronze em CSV.

## 8. Testes Realizados

A leitura inicial com Pandas confirmou sete colunas.

Foram realizados testes com diferentes tamanhos de lote:

| Tamanho do lote | Lotes processados |
|---|---:|
| 100.000 registros | 301 |
| 500.000 registros | 61 |

A configuração de 500.000 registros por lote foi executada com sucesso.

O arquivo Bronze gerado apresentou aproximadamente 1,8 GB.

## 9. Limitações e Observações

A competência foi definida previamente pelo escopo do case.

O download automático da fonte não faz parte da implementação atual.

O processamento e as transformações das camadas Silver e Gold ainda estão em desenvolvimento.