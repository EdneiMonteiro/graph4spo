# Política de Segurança

## Reportando uma vulnerabilidade

Este repositório é uma prova de conceito educacional. Caso encontre uma
vulnerabilidade de segurança ou exposição acidental de credenciais, não abra
uma issue pública.

Reporte o problema de forma privada usando **Report a vulnerability** na aba
**Security** deste repositório no GitHub (GitHub Private Vulnerability Reporting).

## Boas práticas de uso

- Nunca versione arquivos `.env`, certificados `.pfx`, chaves de API do Azure OpenAI ou chaves do Azure AI Search.
- Em produção, utilize **Managed Identity** com RBAC no Azure Key Vault, Azure AI Search e Azure OpenAI, e aplique *document-level security* (ACLs do SharePoint) nos filtros de busca.
- Consulte [DISCLAIMER.md](DISCLAIMER.md) antes de qualquer adaptação para produção.
