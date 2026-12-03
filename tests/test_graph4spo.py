"""Unit and structural tests for graph4spo (stdlib-only, offline)."""

from __future__ import annotations

import importlib.util
import py_compile
import sys
import types
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
DOCS = ROOT / "docs"


def load_index_documents_with_stubs():
    """Import src/index_documents.py with lightweight stubs for optional cloud SDKs."""
    stub_names = [
        "requests",
        "dotenv",
        "azure",
        "azure.core",
        "azure.core.credentials",
        "azure.identity",
        "azure.keyvault",
        "azure.keyvault.secrets",
        "azure.keyvault.certificates",
        "azure.search",
        "azure.search.documents",
        "azure.search.documents.indexes",
        "azure.search.documents.indexes.models",
        "langchain_text_splitters",
        "langchain_community",
        "langchain_community.vectorstores",
        "langchain_core",
        "langchain_core.documents",
        "langchain_openai",
        "keyvault_client",
    ]
    stubs: dict[str, types.ModuleType] = {}
    for name in stub_names:
        mod = types.ModuleType(name)
        stubs[name] = mod

    stubs["requests"].get = MagicMock()
    stubs["dotenv"].load_dotenv = lambda *a, **k: None
    stubs["azure.core.credentials"].AzureKeyCredential = object
    stubs["azure.identity"].CertificateCredential = object
    stubs["azure.search.documents.indexes"].SearchIndexClient = object
    for attr in ("SearchFieldDataType", "SimpleField", "SearchableField", "SearchField"):
        setattr(stubs["azure.search.documents.indexes.models"], attr, object)
    stubs["langchain_text_splitters"].RecursiveCharacterTextSplitter = object
    stubs["langchain_community.vectorstores"].AzureSearch = object
    stubs["langchain_core.documents"].Document = object
    stubs["langchain_openai"].AzureOpenAIEmbeddings = object
    stubs["keyvault_client"].build_kv_client = MagicMock()

    with patch.dict(sys.modules, stubs):
        spec = importlib.util.spec_from_file_location("index_documents_under_test", SRC / "index_documents.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module


class Graph4SpoTests(unittest.TestCase):
    def test_all_python_sources_compile(self):
        py_files = sorted(SRC.glob("*.py"))
        self.assertGreaterEqual(len(py_files), 5)
        for path in py_files:
            with self.subTest(file=path.name):
                py_compile.compile(str(path), doraise=True)

    def test_sample_corpus_documents_are_valid_utf8(self):
        txt_files = sorted(DOCS.glob("*.txt"))
        self.assertGreaterEqual(len(txt_files), 10)
        for path in txt_files:
            with self.subTest(doc=path.name):
                content = path.read_text(encoding="utf-8")
                self.assertGreater(len(content.strip()), 100)

    def test_get_site_id_root_and_subsite(self):
        mod = load_index_documents_with_stubs()
        fake_resp = MagicMock()
        fake_resp.json.return_value = {"id": "site-123", "displayName": "Portal"}

        mod.requests.get = MagicMock(return_value=fake_resp)
        site_id = mod.get_site_id("tok", "https://contoso.sharepoint.com/")
        self.assertEqual(site_id, "site-123")
        called_url = mod.requests.get.call_args[0][0]
        self.assertEqual(called_url, "https://graph.microsoft.com/v1.0/sites/contoso.sharepoint.com:/?$select=id,displayName")

        mod.requests.get.reset_mock()
        mod.get_site_id("tok", "https://contoso.sharepoint.com/sites/eng/")
        called_sub = mod.requests.get.call_args[0][0]
        self.assertEqual(called_sub, "https://graph.microsoft.com/v1.0/sites/contoso.sharepoint.com:/sites/eng?$select=id,displayName")

    def test_find_drive_id_matches_or_raises(self):
        mod = load_index_documents_with_stubs()
        fake_resp = MagicMock()
        fake_resp.json.return_value = {"value": [{"id": "drv-1", "name": "doc4index"}]}
        mod.requests.get = MagicMock(return_value=fake_resp)

        self.assertEqual(mod.find_drive_id("tok", "site-123", "doc4index"), "drv-1")
        with self.assertRaisesRegex(ValueError, "doc4index"):
            mod.find_drive_id("tok", "site-123", "inexistente")


if __name__ == "__main__":
    unittest.main()
