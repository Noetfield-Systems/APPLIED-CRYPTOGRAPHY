import copy
import json
import unittest
from pathlib import Path
from engine import analyze
FIXTURE=json.loads((Path(__file__).resolve().parents[1]/"fixtures"/"example.json").read_text())
class SpecialistTests(unittest.TestCase):
    def test_quantiles(self):
        r=analyze(FIXTURE); self.assertEqual((r["p50_ns"],r["p95_ns"]),(30,50)); self.assertFalse(r["independently_verified"])
    def test_failed_vector(self):
        d=copy.deepcopy(FIXTURE); d["vectors_passed"]=1
        self.assertFalse(analyze(d)["vectors_all_reported_passed"])
    def test_bad_sample(self):
        d=copy.deepcopy(FIXTURE); d["samples_ns"]=[0]
        with self.assertRaises(ValueError): analyze(d)
