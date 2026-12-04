# Arquitetura da Solução

## Objetivo

Construir um pipeline ELT para ingestão, tratamento e disponibilização dos dados do Cadastro Nacional da Pessoa Jurídica (CNPJ), utilizando o arquivo Empresas0.zip disponibilizado pela Receita Federal.

## Decisões Iniciais

### GitHub

Utilizado para versionamento de código, documentação e compartilhamento da solução.

### GitHub Codespaces

Utilizado como ambiente de desenvolvimento para garantir reprodutibilidade e evitar dependências locais.

### DuckDB

Escolhido como banco analítico por sua simplicidade operacional, baixa necessidade de infraestrutura e excelente desempenho para consultas analíticas.

## Estrutura do Projeto

- docs: documentação técnica
- data: armazenamento dos dados
- src: código-fonte da solução

## Fluxo de Dados (visão inicial)