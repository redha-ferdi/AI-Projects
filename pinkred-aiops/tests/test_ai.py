# Project: pinkred-aiops
# Author: Redha Ferdi | Brand: pinkred
# Copyright: 2026 Redha Ferdi
# GitHub: https://github.com/redha-ferdi

import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from aitools.classifier import Classifier,load_dataset,evaluate
from aitools.retrieval import load_knowledge,search,answer
from aitools.local_llm import generate,validate_response
from aitools.__main__ import main

ROOT=Path(__file__).resolve().parents[1]

class Tests(unittest.TestCase):
    def setUp(self):
        self.model=Classifier(load_dataset(ROOT/"examples/train.json"))
        self.docs=load_knowledge(ROOT/"knowledge/runbooks.json")
    def test_classifier(self):self.assertEqual(self.model.predict("VPN tunnel réseau")["label"],"Réseau")
    def test_classifier_security(self):self.assertEqual(self.model.predict("alerte EDR malware suspect")["label"],"Sécurité")
    def test_unknown(self):self.assertEqual(self.model.predict("recette tarte aux pommes")["label"],"ABSTAIN")
    def test_ambiguous(self):self.assertEqual(self.model.predict("VPN stockage")["label"],"ABSTAIN")
    def test_evaluate(self):
        r=evaluate(self.model,load_dataset(ROOT/"examples/eval.json",True))
        self.assertEqual(r["count"],10);self.assertGreaterEqual(r["correct"],8)
    def test_retrieval(self):self.assertEqual(search("sauvegarde restauration",self.docs)[0]["id"],"KB-004")
    def test_empty_retrieval(self):self.assertFalse(answer("recette tarte pommes",self.docs)["found"])
    def test_reference_validation(self):
        self.assertEqual(validate_response('{"answer":"Vérifier la sauvegarde.","citations":["KB-004"]}',{"KB-004"})["citations"],["KB-004"])
    def test_bad_reference(self):
        with self.assertRaises(ValueError):validate_response('{"answer":"test","citations":["KB-999"]}',{"KB-004"})
    def test_no_generation_without_context(self):
        with self.assertRaises(ValueError):generate("test",[],"local-model")
    def test_explicit_cloud_model_rejected(self):
        with self.assertRaises(ValueError):generate("test",search("vpn",self.docs),"remote:cloud")
    def test_mock_local_llm(self):
        class Fake:
            def __enter__(self):return self
            def __exit__(self,*args):pass
            def read(self,size):return json.dumps({"done":True,"response":json.dumps({"answer":"Vérifier le tunnel.","citations":["KB-001"]})}).encode()
        with patch("aitools.local_llm.build_opener") as factory:
            factory.return_value.open.return_value=Fake()
            result=generate("VPN",search("vpn",self.docs),"local-model")
            self.assertTrue(result["review_required"])
            req=factory.return_value.open.call_args.args[0]
            self.assertEqual(req.full_url,"http://127.0.0.1:11434/api/generate")
    def test_triage_no_action(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"result.json"
            args=["triage","VPN tunnel réseau","--output",str(p)]
            self.assertEqual(main(args),0)
            r=json.loads(p.read_text())
            self.assertFalse(r["actions_executed"])
            self.assertTrue(r["classification"]["review_required"])
            with self.assertRaises(SystemExit) as exc:main(args)
            self.assertEqual(exc.exception.code,2)

if __name__=="__main__":unittest.main()
