# Changelog

Todas as mudanças relevantes deste projeto são registradas neste arquivo.

O formato segue [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/) e o
versionamento segue [Versionamento Semântico](https://semver.org/lang/pt-BR/).

## [1.0.0] - 2026-12-03

### Adicionado
- Pipeline completo de **RAG (Retrieval-Augmented Generation)** sobre documentos do **SharePoint Online** (`src/index_documents.py`, `src/indexer_api.py`, `src/search_query.py`, `src/chat.py`, `src/keyvault_client.py` e `src/upload_docs_to_sharepoint.py`).
- Integração com **Microsoft Graph** via `CertificateCredential`, **Azure Key Vault**, **Azure OpenAI** (`text-embedding-3-small`) e **Azure AI Search** (índice híbrido via LangChain).
- Scripts de provisionamento em PowerShell (`infra/`), corpus de exemplo em domínio público (`docs/`), material de apresentação (`slides/`) e `Dockerfile`.
- Suite de testes unitários (`tests/test_graph4spo.py`), workflow de CI (`.github/workflows/ci.yml`), diagrama Mermaid do pipeline RAG no README e política de segurança (`SECURITY.md`).
