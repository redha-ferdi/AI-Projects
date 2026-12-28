# Project: pinkred-aiops
# Author: Redha Ferdi | Brand: pinkred
# Copyright: 2026 Redha Ferdi
# GitHub: https://github.com/redha-ferdi

import json
import threading
import unittest
from pathlib import Path
from unittest.mock import patch
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
from aitools.classifier import Classifier, load_dataset, evaluate
from aitools.retrieval import BM25Index, load_knowledge
from aitools.webapp import Service, make_server
from aitools.local_llm import generate

ROOT=Path(__file__).resolve().parents[1]
class V2(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.service=Service()
        cls.server=make_server(0)
        cls.thread=threading.Thread(target=cls.server.serve_forever,daemon=True)
        cls.thread.start()
        cls.url=f"http://127.0.0.1:{cls.server.server_port}"
    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown();cls.server.server_close();cls.thread.join()
    def post(self,data,headers=None):
        h={"Content-Type":"application/json","X-Local-Client":"ai-projects"}
        if headers:h.update(headers)
        with urlopen(Request(self.url+"/api/analyze",data=json.dumps(data).encode(),headers=h),timeout=3) as r:
            return json.load(r)
    def test_expanded_data(self):
        self.assertEqual(self.service.info()["training_count"],48)
        self.assertEqual(self.service.info()["documents"],13)
    def test_probabilities(self):
        p=self.service.model.predict("VPN tunnel réseau")
        self.assertAlmostEqual(sum(x["score"] for x in p["probabilities"]),1,places=3)
        self.assertTrue(p["evidence"])
    def test_coverage_gate(self):
        p=self.service.model.predict("VPN licorne banane chocolat groseille")
        self.assertEqual(p["label"],"ABSTAIN")
        self.assertEqual(p["reason"],"Low vocabulary coverage")
    def test_evaluation_totals(self):
        v=self.service.evaluation
        self.assertEqual(sum(sum(row.values()) for row in v["confusion_matrix"].values()),v["count"])
        self.assertEqual(v["count"],10)
    def test_challenge_data_separate(self):
        a=load_dataset(ROOT/"examples/train.json")
        b=load_dataset(ROOT/"examples/challenge.json",True)
        self.assertFalse({x["text"].casefold() for x in a}&{x["text"].casefold() for x in b})
        self.assertEqual(evaluate(self.service.model,b)["count"],20)
    def test_bm25_explained(self):
        r=self.service.index.search("sauvegarde restauration")
        self.assertEqual(r[0]["id"],"KB-004")
        self.assertEqual(r[0]["matched_terms"],["restauration","sauvegarde"])
        self.assertEqual(r[0]["coverage"],1)
    def test_empty_index(self):
        self.assertEqual(BM25Index([]).search("vpn"),[])
    def test_invalid_limit(self):
        with self.assertRaises(ValueError):self.service.index.search("vpn",0)
    def test_http_assets_and_info(self):
        for path in ("/","/app.js","/style.css","/pinkred.webp","/api/info"):
            with urlopen(self.url+path,timeout=3) as r:
                self.assertEqual(r.status,200);self.assertTrue(r.read())
    def test_http_triage(self):
        r=self.post({"text":"VPN tunnel réseau","mode":"triage"})
        self.assertEqual(r["classification"]["label"],"Réseau")
        self.assertTrue(r["knowledge"]["found"]);self.assertFalse(r["actions_executed"])
    def test_http_modes(self):
        self.assertNotIn("knowledge",self.post({"text":"VPN","mode":"classify"}))
        self.assertNotIn("classification",self.post({"text":"VPN","mode":"ask"}))
    def test_http_invalid(self):
        with self.assertRaises(HTTPError) as err:self.post({"text":" "})
        self.assertEqual(err.exception.code,400)
    def test_http_cross_origin(self):
        with self.assertRaises(HTTPError) as err:self.post({"text":"VPN"},{"Origin":"https://example.invalid"})
        self.assertEqual(err.exception.code,403)
    def test_http_host(self):
        with self.assertRaises(HTTPError) as err:self.post({"text":"VPN"},{"Host":"evil.example"})
        self.assertEqual(err.exception.code,403)
    def test_rag_fallback(self):
        with patch("aitools.webapp.generate",side_effect=URLError("offline")):
            r=self.post({"text":"VPN","mode":"ask","ollama_model":"local-model"})
        self.assertIn("generation_error",r["knowledge"])
        self.assertTrue(r["knowledge"]["sources"])
    def test_rag_no_sources(self):
        with patch("aitools.webapp.generate") as fake:
            r=self.post({"text":"recette tarte pommes","mode":"ask","ollama_model":"local-model"})
        fake.assert_not_called();self.assertIn("generation_error",r["knowledge"])
    def test_rag_success_mock(self):
        with patch("aitools.webapp.generate",return_value={"answer":"Procédure fictive","citations":["KB-001"],"review_required":True}):
            r=self.post({"text":"VPN","mode":"ask","ollama_model":"local-model"})
        self.assertEqual(r["knowledge"]["mode"],"rag_local")
    def test_hybrid_http(self):
        with patch("aitools.hybrid.embed",side_effect=OSError("offline")):
            r=self.post({"text":"VPN","mode":"ask","embedding_model":"local-model"})
            self.assertIn("retrieval_warning",r["knowledge"])
            self.assertEqual(r["brand"],"pinkred")
    def test_cloud_suffix(self):
        with self.assertRaises(ValueError):generate("VPN",self.service.index.search("VPN"),"model:7b-cloud")

if __name__=="__main__":unittest.main()
