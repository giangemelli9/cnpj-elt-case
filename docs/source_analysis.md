
# Análise da Fonte de Dados

## 1. Origem

Fonte: Receita Federal do Brasil  
Conjunto de dados: Cadastro Nacional da Pessoa Jurídica (CNPJ)  
Competência utilizada: outubro de 2026  
Arquivo: `Empresas0.zip`

O arquivo contém informações cadastrais das empresas brasileiras.

## 2. Arquivo analisado

Arquivo CSV extraído:

`K3241.K03200Y0.D61010.EMPRECSV`

Características identificadas:

- Arquivo sem cabeçalho.
- Separador: ponto e vírgula (`;`).
- Codificação: Latin-1.
- Campos textuais delimitados por aspas duplas.
- Capital social representado com vírgula decimal.
- Aproximadamente 2,2 GB descompactado.
- Aproximadamente 545 MB compactado.

## 3. Estrutura dos dados

O arquivo possui sete campos:

| Campo | Descrição |
|---|---|
| CNPJ_BASICO | Identificador básico do CNPJ |
| RAZAO_SOCIAL | Nome empresarial |
| NATUREZA_JURIDICA | Código da natureza jurídica |
| QUALIFICACAO_RESPONSAVEL | Código da qualificação do responsável |
| CAPITAL_SOCIAL | Capital social da empresa |
| PORTE_EMPRESA | Código do porte empresarial |
| ENTE_FEDERATIVO_RESPONSAVEL | Identificação do ente federativo responsável |

## 4. Particularidades identificadas

### Ausência de cabeçalho

O arquivo original não possui nomes de colunas. Por isso, os nomes foram definidos explicitamente durante a ingestão na camada Bronze.

### Codificação

A leitura do arquivo original utiliza Latin-1. Os arquivos materializados nas camadas processadas são gravados em UTF-8.

### Capital social

O campo `CAPITAL_SOCIAL` utiliza vírgula como separador decimal.

Na camada Silver, a vírgula é substituída por ponto e o campo é convertido para formato numérico.

### Campos vazios

Foram identificados campos vazios em:

- `RAZAO_SOCIAL`: 3 registros.
- `PORTE_EMPRESA`: 4.109 registros.
- `ENTE_FEDERATIVO_RESPONSAVEL`: 30.043.522 registros.

Os campos vazios são preservados durante o processamento.

### Registros anômalos

Foram identificados três registros com:

- `RAZAO_SOCIAL` vazia.
- `NATUREZA_JURIDICA` igual a `0000`.

Esses registros foram preservados na camada Silver. O significado do código `0000` ainda precisa ser confirmado por consulta ao domínio oficial da Receita Federal.

## 5. Testes de processamento

Foram realizados testes com diferentes tamanhos de lote:

| Tamanho do lote | Quantidade aproximada de lotes |
|---|---:|
| 100.000 registros | 301 |
| 500.000 registros | 61 |

Foi adotado o processamento de 500.000 registros por lote.

## 6. Resultado da validação

A rotina de qualidade analisou as camadas Bronze e Silver.

| Verificação | Bronze | Silver |
|---|---:|---:|
| Total de registros | 30.063.698 | 30.063.698 |
| Identificadores duplicados | 0 | 0 |
| Razões sociais vazias | 3 | 3 |
| Portes empresariais vazios | 4.109 | 4.109 |
| Capitais ausentes | 0 | 0 |
| Capitais inválidos | 0 | 0 |
| Capitais negativos | 0 | 0 |
| Registros anômalos preservados | 3 | 3 |

Resultado: validação aprovada.

Os volumes das duas camadas são iguais e os registros anômalos identificados na Bronze foram preservados na Silver.

## 7. Limitações conhecidas

- A ingestão do arquivo é manual.
- Os códigos cadastrais ainda não foram integralmente confrontados com os domínios oficiais.
- A análise foi realizada sobre o arquivo de empresas da competência selecionada.
- As agregações para responder às perguntas de negócio ainda serão desenvolvidas na camada Gold.
