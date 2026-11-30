import tempfile
import unittest
from pathlib import Path
from runtime.reference import prepare, parse_outputs, load_fixture, FIELDS
import xml.etree.ElementTree as ET

class Reference(unittest.TestCase):
    def test_prepare(self):
        with tempfile.TemporaryDirectory() as d:
            w = Path(d)/"run"
            request,cases = prepare(w,"gamaplatform/gama@sha256:"+"a"*64)
            self.assertEqual(len(cases),8)
            self.assertEqual(len(ET.parse(w/"plan.xml").getroot()),8)
            self.assertEqual(request["epistemic_state"],"SCENARIO_CALCULATED")
            self.assertEqual(load_fixture()["area_id"],"SYN-001")
            with self.assertRaises(ValueError): parse_outputs(w,request,cases)
    def test_reject_mutable_image(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError): prepare(Path(d)/"run","gamaplatform/gama:latest")
    def test_parser_fixture_and_invariant(self):
        # Fabricated XML tests parser only; never represents GAMA execution evidence.
        with tempfile.TemporaryDirectory() as d:
            w = Path(d)/"run"
            req,cases = prepare(w,"gamaplatform/gama@sha256:"+"a"*64)
            (w/"raw").mkdir()
            for c in cases:
                root=ET.Element("Simulation",id=c["id"])
                for step in range(req["steps"]):
                    elem=ET.SubElement(root,"Step",id=str(step))
                    vals=(1,1,0,step+1,step+1)
                    for k,v in zip(FIELDS,vals):
                        ET.SubElement(elem,"Variable",name=k,type="INT").text = str(v)
                ET.ElementTree(root).write(w/"raw"/("simulation-outputs"+c["id"]+".xml"))
            self.assertEqual(parse_outputs(w,req,cases)["verification_state"],"PASS")
            p=w/"raw/simulation-outputs0.xml"
            tree=ET.parse(p)
            tree.getroot().find(".//Variable[@name='backlog']").text = "99"
            tree.write(p)
            with self.assertRaises(ValueError): parse_outputs(w,req,cases)
