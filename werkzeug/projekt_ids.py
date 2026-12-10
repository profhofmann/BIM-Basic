"""Erzeugt die IDS-Datei der Projektaufgabe und prüft Modelle dagegen.

Aufruf: python3 werkzeug/projekt_ids.py docs/projekt/unterlagen/gs-grundanforderungen.ids [Modell.ifc ...]
Voraussetzung: pip install ifcopenshell ifctester
"""
import sys, ifcopenshell
from ifctester import ids
out=sys.argv[1]; modelle=sys.argv[2:]
s=ids.Ids(title="GS Grundanforderungen Projektaufgabe", version="1.0", description="Grundanforderungen des Lehrprojekts GS (Grundschule mit Sporthalle) an das Architekturmodell", purpose="Projektaufgabe BIM Basic, Meilenstein 5")
def spec(name, ifcv="IFC4", mn=0, desc=None):
    sp=ids.Specification(name=name, ifcVersion=[ifcv], minOccurs=mn, maxOccurs="unbounded", description=desc); s.specifications.append(sp); return sp
a=spec("ARC-01 Prüfwürfel vorhanden", mn=1, desc="Das Modell enthält den Prüfwürfel, einem Geschoss zugeordnet.")
a.applicability.append(ids.Entity(name="IFCBUILDINGELEMENTPROXY"))
a.applicability.append(ids.Attribute(name="ObjectType", value="Pruefwuerfel"))
a.requirements.append(ids.PartOf(name="IFCBUILDINGSTOREY", relation="IFCRELCONTAINEDINSPATIALSTRUCTURE"))
b=spec("ARC-02 Raumnummer", desc="Jeder Raum trägt eine Raumnummer.")
b.applicability.append(ids.Entity(name="IFCSPACE"))
b.requirements.append(ids.Property(propertySet="Pset_SpaceCommon", baseName="Reference", dataType="IFCIDENTIFIER", cardinality="required"))
c=spec("ARC-03 Nutzungsart nach DIN 277", desc="Jeder Raum trägt die Nutzungsart nach DIN 277.")
c.applicability.append(ids.Entity(name="IFCSPACE"))
r=ids.Restriction(options={"enumeration":["NUF 1","NUF 2","NUF 3","NUF 4","NUF 5","NUF 6","NUF 7","TF","VF"]}, base="string")
c.requirements.append(ids.Property(propertySet="GS_Raum", baseName="Nutzungsart_DIN277", dataType="IFCLABEL", value=r, cardinality="required"))
d=spec("ARC-04 Feuerwiderstand Außenwand", desc="Jede Außenwand trägt eine Feuerwiderstandsklasse.")
d.applicability.append(ids.Entity(name="IFCWALL"))
d.applicability.append(ids.Property(propertySet="Pset_WallCommon", baseName="IsExternal", value="TRUE", dataType="IFCBOOLEAN"))
d.requirements.append(ids.Property(propertySet="Pset_WallCommon", baseName="FireRating", dataType="IFCLABEL", cardinality="required"))
e=spec("ARC-05 Geschosszuordnung Wand", desc="Jede Wand ist einem Geschoss zugeordnet.")
e.applicability.append(ids.Entity(name="IFCWALL"))
e.requirements.append(ids.PartOf(name="IFCBUILDINGSTOREY", relation="IFCRELCONTAINEDINSPATIALSTRUCTURE"))
f=spec("ARC-06 Basismenge Wandfläche", desc="Jede Wand trägt die Basismenge NetSideArea für die Kostenermittlung.")
f.applicability.append(ids.Entity(name="IFCWALL"))
f.requirements.append(ids.Property(propertySet="Qto_WallBaseQuantities", baseName="NetSideArea", dataType="IFCAREAMEASURE", cardinality="required"))
s.to_xml(out)
for m in modelle:
    s2=ids.open(out); s2.validate(ifcopenshell.open(m))
    print("==",m)
    for sp in s2.specifications:
        print(f"  {sp.name}: {'erfüllt' if sp.status else 'nicht erfüllt'}; anwendbar {len(sp.applicable_entities)}, fehlerhaft {len(sp.failed_entities)}")
