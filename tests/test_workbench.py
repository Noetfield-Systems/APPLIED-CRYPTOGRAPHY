import unittest,copy,json
from pathlib import Path
from workbench import evaluate
FIXTURE=json.loads((Path(__file__).resolve().parents[1]/"fixtures/workbench.json").read_text())
class WorkbenchTests(unittest.TestCase):
    def test_negative(self):
        r=evaluate(FIXTURE); self.assertEqual(r["mismatches"][0]["id"],"bad"); self.assertEqual(r["missing"],["missing"]); self.assertFalse(r["corpus_matches"])
    def test_duplicate(self):
        d=copy.deepcopy(FIXTURE); d["observed"]*=2
        with self.assertRaises(ValueError): evaluate(d)
    def test_complete(self):
        d=copy.deepcopy(FIXTURE); d["observed"]=[{"id":r["id"],"actual":r["expected"]} for r in d["vectors"]]
        self.assertTrue(evaluate(d)["corpus_matches"]); self.assertFalse(evaluate(d)["independently_verified"])
