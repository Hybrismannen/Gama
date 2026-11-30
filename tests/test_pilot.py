import tempfile,unittest,xml.etree.ElementTree as ET
from pathlib import Path
from pilot.run import get_config,build_plan,select_boundary
class Pilot(unittest.TestCase):
    def test_plan(self):
        with tempfile.TemporaryDirectory() as d:
            w=Path(d);cfg=get_config();cases=build_plan(w,cfg)
            self.assertEqual(len(cases),90)
            self.assertEqual(len(ET.parse(w/"plan.xml").getroot()),90)
            self.assertEqual(len({(c["probability"],c["capacity"],c["seed"]) for c in cases}),90)
    def test_wrong_boundary(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"wrong.json";p.write_text("{}")
            with self.assertRaises(ValueError):select_boundary(p,get_config())
if __name__=="__main__":unittest.main()
