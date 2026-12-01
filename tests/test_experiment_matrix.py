import json
import unittest
from pathlib import Path
from runtime.experiment_matrix import plan,coverage
class Matrix(unittest.TestCase):
    def test_reference(self):
        c=json.loads((Path(__file__).resolve().parents[1]/"experiments/reference.json").read_text())
        m=plan(c)
        self.assertEqual(len(m["cases"]),8)
        self.assertEqual(m["budget"]["cycles"],160)
        self.assertEqual(m,plan(c))
        self.assertEqual(len({x["id"] for x in m["cases"]}),8)
    def test_coverage(self):
        self.assertIsNone(coverage(0,0))
        self.assertEqual(coverage(10,8),0.8)
        with self.assertRaises(ValueError): coverage(1,2)
