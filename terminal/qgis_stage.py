"""Actual QGIS Python API: input geometry join and output GIS readback."""
import csv,json,sys,os
from pathlib import Path
os.environ.setdefault("QT_QPA_PLATFORM","offscreen")
from qgis.core import (Qgis,QgsApplication,QgsVectorLayer,QgsFeature,QgsField,QgsVectorFileWriter,QgsProject,QgsWkbTypes)
from qgis.PyQt.QtCore import QVariant
def save(layer,dest,name):
    opts=QgsVectorFileWriter.SaveVectorOptions()
    opts.driverName="GPKG";opts.layerName=name
    result=QgsVectorFileWriter.writeAsVectorFormatV3(layer,str(dest),QgsProject.instance().transformContext(),opts)
    if result[0]!=QgsVectorFileWriter.NoError:raise RuntimeError(str(result))
    out=QgsVectorLayer(str(dest)+"|layername="+name,name,"ogr")
    if not out.isValid() or out.featureCount()!=1 or out.crs().authid()!="EPSG:4326":raise ValueError("QGIS output readback failed")
    return out
def main():
    mode,base=sys.argv[1:];w=Path(base)
    if mode=="input":
        pop=json.loads((w/"population.json").read_text())
        layer=QgsVectorLayer(str(w/"swe-adm2.geojson"),"source","ogr")
        if not layer.isValid() or layer.featureCount()!=290 or layer.crs().authid()!="EPSG:4326":raise ValueError("invalid input geography")
        fs=[f for f in layer.getFeatures() if str(f["shapeName"]).strip().casefold() in ("uppsala","uppsala kommun")]
        if len(fs)!=1 or fs[0].geometry().isEmpty() or not fs[0].geometry().isGeosValid():raise ValueError("invalid municipality geometry")
        g=QgsVectorLayer(QgsWkbTypes.displayString(fs[0].geometry().wkbType())+"?crs=EPSG:4326","municipality","memory")
        p=g.dataProvider();p.addAttributes([QgsField("municipality_code",QVariant.String),QgsField("population",QVariant.Int),QgsField("population_year",QVariant.Int),QgsField("boundary_year",QVariant.Int)]);g.updateFields()
        f=QgsFeature(g.fields());f.setGeometry(fs[0].geometry());f.setAttributes([pop["municipality_code"],pop["population"],pop["year"],2017])
        if not p.addFeatures([f])[0]:raise ValueError("feature write failed")
        g.updateExtents()
        out=save(g,w/"qgis-input.gpkg","municipal_context")
        row=next(out.getFeatures())
        with (w/"qgis-input.csv").open("w",newline="") as s:
            writer=csv.writer(s);writer.writerow(["municipality_code","population","population_year","boundary_year"]);writer.writerow([row[n] for n in ("municipality_code","population","population_year","boundary_year")])
    elif mode=="output":
        layer=QgsVectorLayer(str(w/"simulation/uppsala-scenario-context.geojson"),"scenario","ogr")
        if not layer.isValid() or layer.featureCount()!=1:raise ValueError("invalid scenario output")
        f=next(layer.getFeatures())
        if f["scenario_epistemic_state"]!="SCENARIO_CALCULATED" or int(f["population_context_2025"])!=json.loads((w/"population.json").read_text())["population"]:raise ValueError("wrong scenario context")
        save(layer,w/"qgis-results.gpkg","simulation_context")
    else:raise ValueError("unknown mode")
    print("Actual QGIS",Qgis.QGIS_VERSION,"stage",mode,"PASS")
if __name__=="__main__":
    QgsApplication.setPrefixPath("/usr",True)
    app=QgsApplication([],False);app.initQgis()
    try:main()
    finally:app.exitQgis()
