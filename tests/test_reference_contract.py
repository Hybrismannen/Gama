import copy
import json
import unittest
from pathlib import Path
from runtime.reference_contract import validate_reference, validate_run_label

class ReferenceContract(unittest.TestCase):
    def setUp(self):
        self.cfg=json.loads((Path(__file__).resolve().parents[1]/"experiments/reference.json").read_text())
    def test_fixture(self):
        self.assertEqual(validate_reference(self.cfg),{"runs":8,"cycles":160})
    def test_bad_values(self):
        for key,value in [("steps",True),("steps",101),("population",0),("seeds",[]),("seeds",[1,1]),("seeds",[True]),("capacities",[-1]),("demand_probability",float("nan")),("scope","LIVE"),("id","unknown")]:
            with self.subTest(key=key,value=value):
                cfg=copy.deepcopy(self.cfg); cfg[key]=value
                with self.assertRaises(ValueError): validate_reference(cfg)
    def test_labels(self):
        self.assertEqual(validate_run_label("run-42"),"run-42")
        for s in ["../run","/tmp/x","","a/b","a\\b","a"*65]:
            with self.assertRaises(ValueError): validate_run_label(s)
