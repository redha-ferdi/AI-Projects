# Project: pinkred-knowledge-rag
# Author: Redha Ferdi | Brand: pinkred
# Copyright: 2026 Redha Ferdi
# GitHub: https://github.com/redha-ferdi

import unittest
from unittest.mock import patch
from aitools.hybrid import hybrid_answer,retrieve
from aitools.local_llm import validate_response
from aitools.retrieval import BM25Index
DOCS=[{"id":"A","title":"VPN","text":"Tunnel réseau"},{"id":"B","title":"Backup","text":"Sauvegarde restauration"}]
class Tests(unittest.TestCase):
    def test_bm25(self):self.assertEqual(BM25Index(DOCS).search("VPN")[0]["id"],"A")
    def test_no_match(self):self.assertFalse(retrieve("tarte",DOCS)["found"])
    def test_hybrid(self):
        with patch("aitools.hybrid.embed",return_value=[[1,0],[1,0],[0,1]]):
            self.assertEqual(hybrid_answer("VPN",DOCS,"mock")["sources"][0]["id"],"A")
    def test_semantic_only(self):
        with patch("aitools.hybrid.embed",return_value=[[0,1],[1,0],[0,1]]):
            self.assertEqual(hybrid_answer("copie",DOCS,"mock")["sources"][0]["id"],"B")
    def test_bad_vectors_fallback(self):
        with patch("aitools.hybrid.embed",return_value=[[1,0],[0,0],[0,1]]):
            self.assertIn("retrieval_warning",retrieve("VPN",DOCS,"mock"))
    def test_network_fallback(self):
        with patch("aitools.hybrid.embed",side_effect=OSError("offline")):
            self.assertEqual(retrieve("VPN",DOCS,"mock")["mode"],"extractive")
    def test_citations(self):
        with self.assertRaises(ValueError):validate_response('{"answer":"test","citations":["X"]}',{"A"})
