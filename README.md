# graph4spo: RAG sobre SharePoint Online

[![ORCID](https://img.shields.io/badge/ORCID-0009--0006--0765--4201-A6CE39?logo=orcid&logoColor=white)](https://orcid.org/0009-0006-0765-4201)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](#)
[![Azure](https://img.shields.io/badge/Cloud-Azure-0078D4?logo=microsoftazure&logoColor=white)](#)
[![CI](https://github.com/EdneiMonteiro/graph4spo/actions/workflows/ci.yml/badge.svg)](https://github.com/EdneiMonteiro/graph4spo/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/EdneiMonteiro/graph4spo)](https://github.com/EdneiMonteiro/graph4spo/releases)
[![Last commit](https://img.shields.io/github/last-commit/EdneiMonteiro/graph4spo)](https://github.com/EdneiMonteiro/graph4spo/commits)

## Visão Geral

Este repositório contém código de exemplo e prova de conceito (PoC) que demonstra
um pipeline de **RAG (Retrieval-Augmented Generation)** sobre documentos do
**SharePoint Online**, usando **Microsoft Graph** para ingestão, **Azure AI Search**
para indexação híbrida (vetorial + textual) e **Azure OpenAI** para embeddings e
geração, orquestrado com **LangChain** e segredos no **Azure Key Vault**.

Os documentos de exemplo (`docs/`) são textos de domínio público de Machado de Assis.

## Arquitetura do Pipeline RAG

```mermaid
flowchart LR
    KV[(Azure Key Vault<br/>Segredos + Cert PFX)]
    SPO[(SharePoint Online<br/>Biblioteca doc4index)]
    Graph[Microsoft Graph API<br/>Service Principal + Cert]
    Idx[index_documents.py<br/>Chunking 800/100]
    AOAI[Azure OpenAI<br/>Embeddings + Chat]
    AIS[(Azure AI Search<br/>Índice Híbrido)]
    App[search_query.py / chat.py<br/>LangChain RAG]

    KV -->|Certificado e chaves| Idx
    KV -->|Chaves| App
    Idx -->|Token .default| Graph
    Graph -->|Download .txt| SPO
    Idx -->|text-embedding-3-small| AOAI
    Idx -->|Upload batches| AIS
    App -->|Busca híbrida| AIS
    App -->|Geração fundamentada| AOAI
```

## Aviso Importante

Este repositório contém **código de exemplo e não é destinado para uso em produção**.

Antes de utilizar qualquer parte deste projeto em um ambiente produtivo ou crítico,
revise, valide, proteja e adapte o código conforme os requisitos da sua organização
(segurança, escalabilidade, confiabilidade, observabilidade, custos e conformidade).
Consulte também [DISCLAIMER.md](./DISCLAIMER.md), [SECURITY.md](./SECURITY.md),
[SUPPORT.md](./SUPPORT.md) e [CHANGELOG.md](./CHANGELOG.md).

## O que este exemplo demonstra

- Autenticação no Microsoft Graph via **Service Principal** com `CertificateCredential`
- Ingestão de arquivos de uma biblioteca do SharePoint Online
- Chunking com `RecursiveCharacterTextSplitter` (800 caracteres, overlap 100)
- Embeddings com **Azure OpenAI** (`text-embedding-3-small`, 1536 dimensões)
- Índice híbrido no **Azure AI Search** via LangChain
- Consulta simples (`search_query.py`) e **chat multi-turn** com memória (`chat.py`)
- Segredos e certificado armazenados no **Azure Key Vault**

## Pré-requisitos

- Python 3.10+
- Azure CLI autenticado (`az login`)
- Recursos Azure: OpenAI, AI Search, Key Vault
- Service Principal com permissão de leitura no SharePoint (Sites/Files via Graph)

## Como iniciar

1. Provisione a infraestrutura (scripts em `infra/`):
   ```powershell
   ./infra/01_azure_resources.ps1
   ./infra/02_create_cert.ps1
   ./infra/03_register_sp.ps1
   ./infra/04_grant_sharepoint.ps1
   ```
2. Instale as dependências:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   cp .env.example .env
   ```
3. Indexe os documentos do SharePoint:
   ```bash
   python src/index_documents.py
   ```
4. Consulte o índice:
   ```bash
   python src/search_query.py      # consulta única
   python src/chat.py              # chat multi-turn com memória
   ```

## Testes automatizados

Os testes unitários em `tests/test_graph4spo.py` validam a compilação dos módulos Python,
a integridade UTF-8 do corpus de exemplo em `docs/` e a lógica de resolução de site e drive
do Microsoft Graph sem depender de credenciais em nuvem:

```bash
python -m unittest discover -s tests -v
```

## Estrutura

```text
src/
  index_documents.py          # pipeline SharePoint -> AI Search
  search_query.py             # consulta RAG simples
  chat.py                     # chat multi-turn com memória
  indexer_api.py              # API de indexação
  keyvault_client.py          # acesso a segredos e certificados
  upload_docs_to_sharepoint.py # carga inicial do corpus no SharePoint
tests/                        # testes unitários (unittest)
infra/                        # scripts de provisionamento (PowerShell)
docs/                         # documentos de exemplo (domínio público)
slides/                       # material de apresentação
```

## Suporte, Licença e Aviso Legal

Distribuído sob a licença [MIT](LICENSE). Este projeto **não possui SLA nem suporte oficial**
(veja [SUPPORT.md](./SUPPORT.md)) e está sujeito aos termos de [DISCLAIMER.md](./DISCLAIMER.md).
Os nomes e serviços da Microsoft são utilizados apenas para fins descritivos, sem afiliação,
endosso ou suporte oficial.

## 🤝 Contributing

Issue and pull request creation is restricted to collaborators. See [CONTRIBUTING.md](CONTRIBUTING.md) for details.
