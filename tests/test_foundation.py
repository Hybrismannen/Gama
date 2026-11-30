import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
def read(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))

class Foundation(unittest.TestCase):
    def test_anchor(self):
        a = read(".cdx/anchor.json")
        self.assertEqual(a["governed_surface"]["repository"], "Hybrismannen/Gama")
        self.assertEqual(a["local_enforcement"]["owner"], "Hybrismannen/Gama")
        self.assertEqual(a["binding_state"], "ANCHOR_DECLARED")
        self.assertEqual(a["verification"]["verification_state"], "NOT_VERIFIED")
        self.assertTrue(a["local_enforcement"]["fail_closed_for_consequential_effects"])
        self.assertEqual(a["local_enforcement"]["points"], [])
        self.assertEqual(a["policy_pin"]["digest"], "git-blob-sha1:55dbcdac2f822b59a5a5f0f19eeadfa61d2c7ed0")
        self.assertTrue(a["authority_context"]["authority_ref_required"])
        self.assertTrue(a["authority_context"]["mandate_ref_required"])
    def test_passive_hook(self):
        h = read(".ffos/devops-hook.json")
        self.assertEqual(h["repository"], "Hybrismannen/Gama")
        self.assertFalse(h["activation"]["automatic_activation"])
        self.assertFalse(h["cdx_review"]["automatic_authorization"])
        self.assertFalse(any(h["capabilities"].values()))
    def test_brand(self):
        a = read(".ff-brand/anchor.json")
        self.assertEqual(a["governed_surface"]["repository"], "Hybrismannen/Gama")
        self.assertEqual(a["local_enforcement_state"], "NOT_VERIFIED")
    def test_request_result(self):
        for name in ("request", "result"):
            s = read(f"schemas/simulation-{name}.schema.json")
            self.assertFalse(s["additionalProperties"])
            self.assertTrue(set(s["required"]) <= set(s["properties"]))
            self.assertEqual(s["properties"]["epistemic_state"]["const"], "SCENARIO_CALCULATED")
        req = read("schemas/simulation-request.schema.json")
        self.assertTrue({"authority_ref", "mandate_ref", "random_seeds", "model", "runtime"} <= set(req["required"]))
        self.assertEqual(read("registry/models.json")["status"], "CANDIDATE")
        for model in read("registry/models.json")["models"]:
            self.assertEqual(model["state"], "CANDIDATE")
            self.assertTrue((ROOT / model["source"]).is_file())

if __name__ == "__main__":
    unittest.main()
