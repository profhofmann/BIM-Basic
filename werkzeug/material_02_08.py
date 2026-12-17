"""Erzeugt die IFC-Übungsmodelle für die Seiten 02 bis 08.

Aufruf: python3 werkzeug/material_02_08.py
Voraussetzung: pip install ifcopenshell (getestet mit 0.8/0.9)

Ergebnis in docs/material/modelle/:
- GS-ARC-ZZ-ZZ-M3-A-0001.ifc  Architektur: Geschosse, Wände, Decken, Räume mit Merkmalen, Türen, Prüfwürfel
- GS-TWP-ZZ-ZZ-M3-S-0001.ifc  Tragwerk: Stützen, Unterzug Achse C–D (h = 450 mm), Prüfwürfel
- GS-TGA-ZZ-ZZ-M3-M-0001.ifc  TGA: Zuluftkanal 800 x 500 mm quer zum Unterzug (Kollision), Lüftungsgerät, Brandschutzklappen
- fehlerbild-lage/GS-TGA-ZZ-ZZ-M3-M-0001.ifc  wie oben, aber mit Landeskoordinaten in der Platzierung
                                    und leerer IfcMapConversion (Fehlerbild Seite 03 und 08)
Benennung nach Projekt-Urheber-Bereich-Ebene-Typ-Disziplin-Nummer; Status und Revision stehen nur in der CDE.

Alle Modelle sind Lehrmodelle mit stark vereinfachter Geometrie. Sie bilden keine reale Planung ab.
"""
import os
import ifcopenshell
import ifcopenshell.api as api

# Projektdaten. Abgestimmt mit der Projektaufgabe des Kurses (siehe docs/material/README.md).
PROJEKT = "GS"
PROJEKTNAME = "Neubau Grundschule mit Sporthalle (Lehrprojekt)"
EASTING, NORTHING, HOEHE = 566500.0, 5517800.0, 245.5   # Projektbasispunkt, EPSG:25832, DHHN2016
EPSG = "EPSG:25832"
ZIEL = os.path.join(os.path.dirname(__file__), "..", "docs", "material", "modelle")

GESCHOSSE = [("EG", 0.0), ("1.OG", 3.6)]
GESCHOSSHOEHE = 3.6
DECKE = 0.25
# Achsen: A–F in x (0, 6, 12, 18, 24 m), 1–3 in y (0, 6, 12 m). Achse C–D liegt zwischen x = 12 und x = 18.
XS = [0, 6, 12, 18, 24]
VERSATZ = [0.0, 0.0, 0.0]   # wird für das Fehlerbild Lage auf die Landeskoordinaten gesetzt
YS = [0, 6, 12]


def neu(disziplin, autor):
    f = api.run("project.create_file", version="IFC4")
    projekt = api.run("root.create_entity", f, ifc_class="IfcProject", name=f"{PROJEKT} {PROJEKTNAME}")
    einheiten = [api.run("unit.add_si_unit", f, unit_type=u) for u in ("LENGTHUNIT", "AREAUNIT", "VOLUMEUNIT")]
    api.run("unit.assign_unit", f, units=einheiten)
    ctx = api.run("context.add_context", f, context_type="Model")
    body = api.run("context.add_context", f, context_type="Model", context_identifier="Body",
                   target_view="MODEL_VIEW", parent=ctx)
    site = api.run("root.create_entity", f, ifc_class="IfcSite", name="Grundstück")
    bau = api.run("root.create_entity", f, ifc_class="IfcBuilding", name="Schulgebäude")
    api.run("aggregate.assign_object", f, relating_object=projekt, products=[site])
    api.run("aggregate.assign_object", f, relating_object=site, products=[bau])
    geschosse = {}
    for name, z in GESCHOSSE:
        g = api.run("root.create_entity", f, ifc_class="IfcBuildingStorey", name=name)
        g.Elevation = z
        api.run("aggregate.assign_object", f, relating_object=bau, products=[g])
        geschosse[name] = (g, z)
    for o in [site, bau] + [g for g, _ in geschosse.values()]:
        api.run("geometry.edit_object_placement", f, product=o)
    return f, projekt, ctx, body, site, bau, geschosse


def georeferenz(f, ctx, richtig=True):
    crs = f.create_entity("IfcProjectedCRS", Name=EPSG, GeodeticDatum="ETRS89",
                          VerticalDatum="DHHN2016", MapProjection="UTM", MapZone="32N")
    if richtig:
        f.create_entity("IfcMapConversion", SourceCRS=ctx, TargetCRS=crs, Eastings=EASTING,
                        Northings=NORTHING, OrthogonalHeight=HOEHE, XAxisAbscissa=1.0,
                        XAxisOrdinate=0.0, Scale=1.0)
    else:
        f.create_entity("IfcMapConversion", SourceCRS=ctx, TargetCRS=crs, Eastings=0.0,
                        Northings=0.0, OrthogonalHeight=0.0, XAxisAbscissa=1.0,
                        XAxisOrdinate=0.0, Scale=1.0)


def quader(f, body, klasse, name, x, y, z, dx, dy, dz, geschoss, predefined=None, objtyp=None):
    e = api.run("root.create_entity", f, ifc_class=klasse, name=name, predefined_type=predefined)
    if objtyp:
        e.ObjectType = objtyp
    import numpy as np
    m = np.eye(4)
    m[0][3], m[1][3], m[2][3] = x + VERSATZ[0], y + VERSATZ[1], z + VERSATZ[2]
    api.run("geometry.edit_object_placement", f, product=e, matrix=m)
    profil = f.create_entity("IfcRectangleProfileDef", ProfileType="AREA",
                             Position=f.create_entity("IfcAxis2Placement2D",
                                                      Location=f.create_entity("IfcCartesianPoint", (dx / 2, dy / 2))),
                             XDim=dx, YDim=dy)
    solid = f.create_entity("IfcExtrudedAreaSolid", SweptArea=profil,
                            Position=f.create_entity("IfcAxis2Placement3D",
                                                     Location=f.create_entity("IfcCartesianPoint", (0.0, 0.0, 0.0))),
                            ExtrudedDirection=f.create_entity("IfcDirection", (0.0, 0.0, 1.0)), Depth=dz)
    rep = f.create_entity("IfcShapeRepresentation", ContextOfItems=body, RepresentationIdentifier="Body",
                          RepresentationType="SweptSolid", Items=[solid])
    api.run("geometry.assign_representation", f, product=e, representation=rep)
    if klasse == "IfcSpace":
        api.run("aggregate.assign_object", f, relating_object=geschoss, products=[e])
    else:
        api.run("spatial.assign_container", f, relating_structure=geschoss, products=[e])
    return e


def pset(f, e, name, werte):
    p = api.run("pset.add_pset", f, product=e, name=name)
    api.run("pset.edit_pset", f, pset=p, properties=werte)


def wuerfel(f, body, geschosse):
    # Prüfwürfel 1 x 1 x 1 m von (-1, -1, 0) bis (0, 0, 1) nach AIA der Projektaufgabe
    w = quader(f, body, "IfcBuildingElementProxy", f"{PROJEKT}_Pruefwuerfel", -1, -1, 0, 1, 1, 1,
               geschosse["EG"][0], predefined="USERDEFINED", objtyp="Pruefwuerfel")
    return w


def speichern(f, name):
    pfad = os.path.join(ZIEL, name)
    os.makedirs(os.path.dirname(pfad), exist_ok=True)
    f.write(pfad)
    print("geschrieben:", os.path.normpath(pfad))


def arc():
    f, projekt, ctx, body, site, bau, gs = neu("ARC", "Architektur")
    georeferenz(f, ctx)
    breite, tiefe = XS[-1], YS[-1]
    for name, (g, z) in gs.items():
        # Außenwände 30 cm
        for (x, y, dx, dy) in [(0, 0, breite, 0.3), (0, tiefe - 0.3, breite, 0.3), (0, 0, 0.3, tiefe), (breite - 0.3, 0, 0.3, tiefe)]:
            w = quader(f, body, "IfcWall", "Außenwand", x, y, z, dx, dy, GESCHOSSHOEHE - DECKE, g, predefined="STANDARD")
            pset(f, w, "Pset_WallCommon", {"IsExternal": True, "LoadBearing": False, "FireRating": "F90"})
        # Flurwand bei y = 6
        w = quader(f, body, "IfcWall", "Innenwand Flur", 0.3, 5.9, z, breite - 0.6, 0.2, GESCHOSSHOEHE - DECKE, g, predefined="STANDARD")
        pset(f, w, "Pset_WallCommon", {"IsExternal": False, "LoadBearing": False, "FireRating": "F30"})
        d = quader(f, body, "IfcSlab", "Decke", 0, 0, z + GESCHOSSHOEHE - DECKE, breite, tiefe, DECKE, g, predefined="FLOOR")
        # Räume
        nr = 1
        for i in range(4):
            x0 = XS[i]
            for (y0, y1, nutzung, belag) in [(0.3, 5.9, "Klassenraum" if z > 0 else "Verwaltung", "Linoleum"), (6.1, 11.7, "Klassenraum", "Linoleum")]:
                r = quader(f, body, "IfcSpace", f"{name[0]}.{nr:02d}", x0 + 0.15, y0, z, 5.7, y1 - y0, GESCHOSSHOEHE - DECKE, g, predefined="INTERNAL")
                r.LongName = nutzung
                pset(f, r, "Pset_SpaceCommon", {"Reference": f"{name[0]}.{nr:02d}"})
                pset(f, r, f"{PROJEKT}_Raum", {"Nutzungsart_DIN277": "NUF 5" if nutzung == "Klassenraum" else "NUF 2",
                                                "Bodenbelag": belag})
                nr += 1
        for i in range(4):
            t = quader(f, body, "IfcDoor", f"Tür {name} {i + 1}", XS[i] + 2.5, 5.9, z, 1.0, 0.2, 2.135, g, predefined="DOOR")
            pset(f, t, "Pset_DoorCommon", {"FireRating": "T30" if i == 0 else "", "IsExternal": False})
    wuerfel(f, body, gs)
    speichern(f, f"{PROJEKT}-ARC-ZZ-ZZ-M3-A-0001.ifc")


def twp():
    f, projekt, ctx, body, site, bau, gs = neu("TWP", "Tragwerksplanung")
    georeferenz(f, ctx)
    g, z = gs["1.OG"]
    for x in XS[1:-1]:
        for y in [6]:
            s = quader(f, body, "IfcColumn", "Stütze", x - 0.15, y - 0.15, z, 0.3, 0.3, GESCHOSSHOEHE - DECKE, g, predefined="COLUMN")
            pset(f, s, "Pset_ColumnCommon", {"LoadBearing": True})
    # Unterzug Achse C–D: x 12 bis 18, unter der Decke des 1.OG, Breite 30 cm, Höhe 45 cm
    uk = z + GESCHOSSHOEHE - DECKE - 0.45
    u = quader(f, body, "IfcBeam", "Unterzug Achse C-D", 12, 5.85, uk, 6.0, 0.3, 0.45, g, predefined="BEAM")
    pset(f, u, "Pset_BeamCommon", {"LoadBearing": True})
    d = quader(f, body, "IfcSlab", "Decke über 1.OG", 0, 0, z + GESCHOSSHOEHE - DECKE, XS[-1], YS[-1], DECKE, g, predefined="FLOOR")
    wuerfel(f, body, gs)
    speichern(f, f"{PROJEKT}-TWP-ZZ-ZZ-M3-S-0001.ifc")


def tga(falsche_lage=False):
    f, projekt, ctx, body, site, bau, gs = neu("TGA", "TGA-Planung")
    georeferenz(f, ctx, richtig=not falsche_lage)
    # Fehlerbild „Gemeinsam genutzte Koordinaten“: Landeskoordinaten stecken in den Koordinaten der Bauteile
    VERSATZ[:] = [EASTING, NORTHING, HOEHE] if falsche_lage else [0.0, 0.0, 0.0]
    g, z = gs["1.OG"]
    # Zuluftkanal 800 x 500 mm quer zum Unterzug, Oberkante 10 cm unter der Decke -> schneidet den Unterzug (UK bei 450 mm)
    ok = z + GESCHOSSHOEHE - DECKE - 0.10
    k = quader(f, body, "IfcDuctSegment", "Zuluftkanal 800x500", 14.6, 0.5, ok - 0.5, 0.8, 11.0, 0.5, g, predefined="RIGIDSEGMENT")
    pset(f, k, "Pset_DuctSegmentTypeCommon", {"Reference": "ZUL-1OG-01"})
    lg = quader(f, body, "IfcUnitaryEquipment", "Lüftungsgerät RLT-01", 20, 7, gs["EG"][1], 3.0, 1.5, 2.0, gs["EG"][0], predefined="AIRHANDLER")
    pset(f, lg, "Pset_ManufacturerTypeInformation", {"Manufacturer": "Musterhersteller", "ModelLabel": "RLT 4000"})
    pset(f, lg, f"{PROJEKT}_Betrieb", {"Wartungsintervall_Monate": 6})
    for i, x in enumerate([3, 9, 21]):
        bk = quader(f, body, "IfcDamper", f"Brandschutzklappe BSK-{i + 1:02d}", x, 5.85, ok - 0.4, 0.4, 0.3, 0.4, g, predefined="FIREDAMPER")
        if i < 2:   # BSK-03 ohne Wartungsintervall: Befund für die Prüfung gegen die Anforderungen
            pset(f, bk, f"{PROJEKT}_Betrieb", {"Wartungsintervall_Monate": 12})
    wuerfel(f, body, gs)
    name = f"{PROJEKT}-TGA-ZZ-ZZ-M3-M-0001.ifc"
    speichern(f, os.path.join("fehlerbild-lage", name) if falsche_lage else name)


if __name__ == "__main__":
    arc()
    twp()
    tga()
    tga(falsche_lage=True)
