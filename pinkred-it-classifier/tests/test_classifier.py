# Project: pinkred-it-classifier
# Author: Redha Ferdi | Brand: pinkred
# Copyright: 2026 Redha Ferdi
# GitHub: https://github.com/redha-ferdi

import unittest
from pathlib import Path
from aitools.classifier import Classifier,load_dataset,evaluate
ROOT=Path(__file__).resolve().parents[1]
class Tests(unittest.TestCase):
    def setUp(self):self.m=Classifier(load_dataset(ROOT/"examples/train.json"))
    def test_vpn(self):self.assertEqual(self.m.predict("VPN tunnel réseau")["label"],"Réseau")
    def test_abstain(self):self.assertEqual(self.m.predict("tarte pommes")["label"],"ABSTAIN")
    def test_reference(self):self.assertEqual(evaluate(self.m,load_dataset(ROOT/"examples/eval.json",True))["correct"],10)
    def test_challenge(self):self.assertEqual(evaluate(self.m,load_dataset(ROOT/"examples/challenge.json",True))["correct"],20)
