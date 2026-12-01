import csv, hashlib, json, tempfile, unittest
from pathlib import Path
from studio.prepare import validate, install, FILES
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def fixture(b):
    b.mkdir()
    (b/"parameters.csv").write_text("249726,125\n")
    (b/"r-parameters.csv").write_text("municipality_code,population,year,agent_scale,agents\n0380,249726,2025,2000,125\n")
    (b/"municipality.gpkg").write_bytes(b"fixture only, not a GIS test")
    p={"municipality_code":"0380","municipality_name":"Uppsala","population_context":249726,"population_year":2025,"boundary_year":2017,"model_agents":125,"role":"CARTOGRAPHIC_CONTEXT_ONLY"}
    d={"type":"FeatureCollection","features":[{"type":"Feature","properties":p,"geometry":{"type":"Polygon","coordinates":[[[18,59],[18.1,59],[18,59.1],[18,59]]]}}]}
    (b/"municipality.geojson").write_text(json.dumps(d))
    m={"schema":"spatial-studio-input/v1","scope":"PUBLIC_CONTEXT_SYNTHETIC_AGENTS","geography_role":"CARTOGRAPHIC_CONTEXT_ONLY","crs":"EPSG:4326","production_authorization":False,"municipality_code":"0380","municipality_name":"Uppsala","population":249726,"population_year":2025,"boundary_year":2017,"agents":125,"agent_scale":2000,"sources":{"population":{"indicator":"N01951","provider":"Kolada"}},"r_parameters_sha256":sha(b/"r-parameters.csv"),"artifacts":{n:sha(b/n) for n in FILES}}
    (b/"manifest.json").write_text(json.dumps(m))
class Bundle(unittest.TestCase):
    def test_install_and_archive(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);b=root/"source";fixture(b)
            self.assertEqual(validate(b)["agents"],125)
            install(b,root);install(b,root)
            self.assertEqual(len(list((root/"outputs/studio-input-archive").iterdir())),1)
    def test_tamper(self):
        with tempfile.TemporaryDirectory() as d:
            b=Path(d)/"source";fixture(b)
            (b/"parameters.csv").write_text("249726,250\n")
            with self.assertRaises(ValueError):validate(b)
    def test_wrong_join(self):
        with tempfile.TemporaryDirectory() as d:
            b=Path(d)/"source";fixture(b)
            p=b/"municipality.geojson";x=json.loads(p.read_text());x["features"][0]["properties"]["municipality_code"]="0180";p.write_text(json.dumps(x))
            m=b/"manifest.json";o=json.loads(m.read_text());o["artifacts"]["municipality.geojson"]=sha(p);m.write_text(json.dumps(o))
            with self.assertRaises(ValueError):validate(b)
if __name__=="__main__":unittest.main()
