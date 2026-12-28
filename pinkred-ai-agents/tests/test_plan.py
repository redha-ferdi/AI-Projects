# Project: pinkred-ai-agents
# Author: Redha Ferdi | Brand: pinkred
# Copyright: 2026 Redha Ferdi
# GitHub: https://github.com/redha-ferdi

import unittest
from aitools.__main__ import plan
class Tests(unittest.TestCase):
    def test_plan(self):
        result=plan("VPN tunnel réseau")
        self.assertEqual(result["classification"]["label"],"Réseau")
        self.assertFalse(result["actions_executed"])
        self.assertTrue(result["approval_required"])
    def test_abstain(self):
        self.assertEqual(plan("tarte pommes")["classification"]["label"],"ABSTAIN")
    def test_empty(self):
        with self.assertRaises(ValueError):plan("")
