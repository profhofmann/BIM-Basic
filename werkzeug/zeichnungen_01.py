"""Erzeugt die Zeichnungen der Seite 01. Aufruf: python werkzeug/zeichnungen_01.py"""
import math
import os

ZIEL = os.path.join(os.path.dirname(__file__), "..", "docs", "a-grundlagen", "abb")


def svg(name, breite, hoehe, inhalt, vb=None):
    vb = vb or f"0 0 {breite} {hoehe}"
    text = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" font-size="14">\n{inhalt.strip()}\n</svg>\n'
    with open(os.path.join(ZIEL, name), "w", encoding="utf-8") as datei:
        datei.write(text)


def r(x):
    return f"{x:.1f}".rstrip("0").rstrip(".")


# ---------- Titelzeichnung: Linie, Körper, Objekt ----------
svg("01-linie-koerper-objekt.svg", 735, 250, '''
<g>
<line class="z-linie" x1="70" y1="175" x2="173.9" y2="235"/>
<line class="z-linie" x1="49.2" y1="187" x2="153.1" y2="247"/>
<line class="z-strich" x1="70" y1="175" x2="49.2" y2="187"/>
<line class="z-strich" x1="173.9" y1="235" x2="153.1" y2="247"/>
<text class="z-eng" x="112" y="292" font-size="17" text-anchor="middle">Linie</text>
<text class="z-klein" x="112" y="311" text-anchor="middle">CAD 2D, ab 1990</text>
</g>
<g class="schritt">
<polygon class="z-linie f-papier" points="265,85 368.9,145 348.1,157 244.2,97"/>
<polygon class="z-linie f-papier" points="244.2,187 348.1,247 348.1,157 244.2,97"/>
<polygon class="z-linie f-papier" points="368.9,235 348.1,247 348.1,157 368.9,145"/>
<polyline class="z-strich" points="244.2,187 265,175 368.9,235"/>
<line class="z-strich" x1="265" y1="175" x2="265" y2="85"/>
<text class="z-eng" x="307" y="292" font-size="17" text-anchor="middle">Körper</text>
<text class="z-klein" x="307" y="311" text-anchor="middle">CAD 3D, 1998 bis 2006</text>
</g>
<g class="schritt">
<polygon class="z-linie f-1" points="460,85 563.9,145 543.1,157 439.2,97"/>
<polygon class="z-linie f-2" points="439.2,187 543.1,247 543.1,157 439.2,97"/>
<polygon class="z-linie f-3" points="563.9,235 543.1,247 543.1,157 563.9,145"/>
<text class="z-eng" x="501" y="292" font-size="17" text-anchor="middle">Objekt</text>
<text class="z-klein" x="501" y="311" text-anchor="middle">BIM, ab 2003</text>
</g>
<g class="schritt">
<polyline class="z-rot" points="553,190 600,150 612,150" stroke-width="1.5"/>
<circle class="f-rot" cx="553" cy="190" r="4"/>
<rect class="z-rot f-papier" x="612" y="88" width="146" height="124" stroke-width="1.5"/>
<text class="z-fett" x="622" y="110">IfcWall</text>
<text x="622" y="132">Stahlbeton C30/37</text>
<text x="622" y="152">Dicke 24 cm</text>
<text x="622" y="172">REI 90</text>
<text x="622" y="192">tragend</text>
</g>
''', vb="30 70 735 250")

# ---------- Grundriss 2. Obergeschoss ----------
M = 22  # Pixel je Meter
X0, Y0 = 20, 20
oben = [("2.01", "Büro", 4), ("2.02", "Büro", 4), ("2.03", "Büro", 5), ("2.04", "Besprechung", 7)]
unten = [("2.06", "Büro", 6), ("2.07", "Besprechung", 5), ("2.08", "Teeküche", 3), ("2.09", "Büro", 6)]
T_OBEN, T_FLUR, T_UNTEN = 5.0, 2.0, 4.5
y1 = Y0 + T_OBEN * M
y2 = y1 + T_FLUR * M
y3 = y2 + T_UNTEN * M
teile = []


def flaeche(b, t):
    return f"{b * t:.2f}".replace(".", ",") + " m²"


def reihe(raeume, ya, yb, tiefe, tuer_oben):
    x = X0
    for nr, name, b in raeume:
        xa, xb = x, x + b * M
        bespr = name == "Besprechung"
        if bespr:
            teile.append(f'<rect class="f-rot-hell" x="{r(xa)}" y="{r(ya)}" width="{r(xb - xa)}" height="{r(yb - ya)}"/>')
        mx, my = (xa + xb) / 2, (ya + yb) / 2
        kl = "z-rot-t" if bespr else "z-klein"
        teile.append(f'<text class="z-klein" x="{r(mx)}" y="{r(my - 14)}" font-size="12" text-anchor="middle">{nr}</text>')
        teile.append(f'<text class="{"z-fett" if bespr else ""}" x="{r(mx)}" y="{r(my + 3)}" font-size="13" text-anchor="middle">{name}</text>')
        teile.append(f'<text class="{kl}" x="{r(mx)}" y="{r(my + 20)}" font-size="13" text-anchor="middle">{flaeche(b, tiefe)}</text>')
        if xb < X0 + 20 * M - 1:
            teile.append(f'<line class="z-linie" x1="{r(xb)}" y1="{r(ya)}" x2="{r(xb)}" y2="{r(yb)}" stroke-width="2"/>')
        x = xb
    return


reihe(oben, Y0, y1, T_OBEN, True)
reihe(unten, y2, y3, T_UNTEN, False)
teile.append(f'<text class="z-klein" x="{r(X0 + 10 * M)}" y="{r((y1 + y2) / 2 + 4)}" font-size="12" text-anchor="middle">2.05 Flur, 40,00 m²</text>')
teile.append(f'<line class="z-linie" x1="{X0}" y1="{r(y1)}" x2="{X0 + 20 * M}" y2="{r(y1)}" stroke-width="2"/>')
teile.append(f'<line class="z-linie" x1="{X0}" y1="{r(y2)}" x2="{X0 + 20 * M}" y2="{r(y2)}" stroke-width="2"/>')
# Türen: Öffnung, Türblatt, Aufschlagbogen
for tx in (70, 158, 266, 320):
    teile.append(f'<line x1="{tx}" y1="{r(y1)}" x2="{tx + 20}" y2="{r(y1)}" stroke="#FFFFFF" stroke-width="4"/>')
    teile.append(f'<path class="z-duenn" d="M {tx} {r(y1)} L {tx} {r(y1 - 20)} A 20 20 0 0 1 {tx + 20} {r(y1)}"/>')
for tx in (110, 164, 276, 342):
    teile.append(f'<line x1="{tx}" y1="{r(y2)}" x2="{tx + 20}" y2="{r(y2)}" stroke="#FFFFFF" stroke-width="4"/>')
    teile.append(f'<path class="z-duenn" d="M {tx} {r(y2)} L {tx} {r(y2 + 20)} A 20 20 0 0 0 {tx + 20} {r(y2)}"/>')
teile.append(f'<rect class="z-dick" x="{X0}" y="{Y0}" width="{20 * M}" height="{r(y3 - Y0)}"/>')
# Maßstabsleiste
ym = y3 + 26
teile.append(f'<line class="z-linie" x1="{X0}" y1="{r(ym)}" x2="{X0 + 5 * M}" y2="{r(ym)}"/>')
for i in range(6):
    teile.append(f'<line class="z-duenn" x1="{X0 + i * M}" y1="{r(ym - 4)}" x2="{X0 + i * M}" y2="{r(ym + 4)}"/>')
teile.append(f'<text class="z-klein" x="{X0 + 5 * M + 8}" y="{r(ym + 4)}" font-size="12">5 m</text>')
teile.append(f'<text class="z-klein" x="{X0 + 20 * M}" y="{r(ym + 4)}" font-size="12" text-anchor="end">Grundriss 2. Obergeschoss, Planstand unbekannt</text>')
svg("01-grundriss.svg", 480, round(ym + 16), "\n".join(teile))

# ---------- Zeitband ----------
XA, XE, J0, J1 = 170, 940, 1960, 2030
pj = (XE - XA) / (J1 - J0)
baender = [("Zeichenstift", 1960, 1995, "f-tusche"), ("CAD 2D", 1990, 2026, "f-tusche"),
           ("CAD 3D", 1998, 2006, "f-tusche"), ("BIM, 3D-Modell mit Datenbank", 2003, 2026, "f-tusche"),
           ("BIM, durchgängiger Prozess", 2007, 2026, "f-rot")]
t = []
for j in range(J0, J1 + 1, 10):
    x = XA + (j - J0) * pj
    t.append(f'<line class="z-hilfs" x1="{r(x)}" y1="14" x2="{r(x)}" y2="196"/>')
    t.append(f'<text class="z-klein" x="{r(x)}" y="216" font-size="13" text-anchor="middle">{j}</text>')
t.append(f'<line class="z-linie" x1="{XA}" y1="196" x2="{XE}" y2="196"/>')
xh = XA + (2026 - J0) * pj
t.append(f'<line class="z-strich" x1="{r(xh)}" y1="14" x2="{r(xh)}" y2="196"/>')
t.append(f'<text class="z-klein" x="{r(xh + 6)}" y="24" font-size="13">heute</text>')
for i, (name, a, e, kl) in enumerate(baender):
    y = 30 + i * 33
    xa, xe = XA + (a - J0) * pj, XA + (e - J0) * pj
    fett = ' class="z-fett"' if kl == "f-rot" else ""
    t.append(f'<g class="schritt"><text{fett} x="0" y="{y + 17}" font-size="15">{name}</text>'
             f'<rect class="{kl}" x="{r(xa)}" y="{y}" width="{r(xe - xa)}" height="24"/></g>')
svg("01-zeitband.svg", 960, 226, "\n".join(t))

# ---------- Produktivität ----------
svg("01-produktivitaet.svg", 520, 176, '''
<text class="z-fett" x="0" y="16">Wachstum der Arbeitsproduktivität je Jahr</text>
<text class="z-klein" x="0" y="36" font-size="13">weltweit, 1995 bis 2014</text>
<rect class="f-rot" x="0" y="56" width="125" height="38"/>
<text class="z-eng" x="137" y="83" font-size="24">1,0 %</text>
<text x="214" y="82">Bauwirtschaft</text>
<rect class="f-tusche" x="0" y="110" width="350" height="38"/>
<text class="z-eng" x="362" y="137" font-size="24">2,8 %</text>
<text x="439" y="136" font-size="13">Gesamt-</text>
<text x="439" y="152" font-size="13">wirtschaft</text>
<line class="z-linie" x1="0" y1="50" x2="0" y2="154"/>
''')

# ---------- Verbreitung ----------
def balken(y, name, wert, text, kl):
    return (f'<text x="0" y="{y + 17}">{name}</text>'
            f'<rect class="{kl}" x="150" y="{y}" width="{r(wert * 3)}" height="24"/>'
            f'<text class="z-eng" x="{r(150 + wert * 3 + 10)}" y="{y + 19}" font-size="19">{text}</text>')


svg("01-verbreitung.svg", 520, 236, f'''
<text class="z-fett" x="0" y="16">BIM ist bekannt, Architekten und Ingenieure, 2007</text>
{balken(30, "Deutschland", 12, "12 %", "f-rot")}
{balken(62, "Finnland", 60, "60 %", "f-tusche")}
<text class="z-fett" x="0" y="134">Betriebe arbeiten mit BIM, Deutschland, 2025</text>
{balken(148, "Alle Betriebe", 20, "rund 20 %", "f-rot")}
{balken(180, "Handwerk", 9, "unter 10 %", "f-rot")}
<line class="z-linie" x1="150" y1="24" x2="150" y2="92"/>
<line class="z-linie" x1="150" y1="142" x2="150" y2="210"/>
<line class="z-hilfs" x1="450" y1="24" x2="450" y2="210"/>
<text class="z-klein" x="450" y="228" font-size="12" text-anchor="middle">100 %</text>
''')

# ---------- Informationsfluss ----------
namen = ["Bauherr", "Architektur", "TGA-Planung", "Ausführung", "Tragwerksplanung"]
CX, CY, R = 260, 150, 112
punkte = []
for i in range(5):
    w = math.radians(-90 + i * 72)
    punkte.append((CX + R * 1.55 * math.cos(w), CY + R * math.sin(w)))


def knoten():
    aus = []
    for (x, y), name in zip(punkte, namen):
        b = 132
        aus.append(f'<rect class="z-linie f-papier" x="{r(x - b / 2)}" y="{r(y - 17)}" width="{b}" height="34"/>')
        aus.append(f'<text class="z-fett" x="{r(x)}" y="{r(y + 5)}" text-anchor="middle">{name}</text>')
    return "\n".join(aus)


linien = []
for i in range(5):
    for j in range(i + 1, 5):
        (xa, ya), (xb, yb) = punkte[i], punkte[j]
        linien.append(f'<line class="z-duenn" x1="{r(xa)}" y1="{r(ya)}" x2="{r(xb)}" y2="{r(yb)}"/>')
# Dateipakete, die über die Linien wandern (SVG-Animation, bei reduzierter Bewegung ausgeblendet)
def paket(weg, dauer, start, fuellung, halt=0.15):
    """Ein Dokumentsymbol läuft den Weg ab, bleibt kurz am Ziel und blendet aus."""
    pfad = "M" + " L".join(f"{r(x)},{r(y)}" for x, y in weg)
    ende = 1 - halt
    return (
        f'<g class="paket" opacity="0">'
        f'<path class="z-linie {fuellung}" d="M-7,-9 h9 l5,5 v13 h-14 z"/>'
        f'<path class="z-duenn" d="M2,-9 v5 h5"/>'
        f'<animateMotion dur="{dauer}s" begin="{start}s" repeatCount="indefinite" path="{pfad}"'
        f' keyPoints="0;1;1" keyTimes="0;{ende:.2f};1" calcMode="linear"/>'
        f'<animate attributeName="opacity" dur="{dauer}s" begin="{start}s" repeatCount="indefinite"'
        f' values="0;1;1;0" keyTimes="0;0.08;{ende:.2f};1"/>'
        f'</g>'
    )


BH, AR, TGA, AF, TW = range(5)
# Ohne gemeinsame Datengrundlage: Pakete laufen kreuz und quer, jedes in einem anderen Stand.
pakete_direkt = "\n".join([
    paket([punkte[AR], punkte[TGA]], 3.2, 0.0, "f-papier"),
    paket([punkte[TW], punkte[AR]], 2.6, 0.8, "f-2"),
    paket([punkte[BH], punkte[AF]], 3.6, 1.5, "f-rot-hell"),
    paket([punkte[TGA], punkte[TW]], 3.0, 2.1, "f-papier"),
    paket([punkte[AF], punkte[AR]], 3.4, 0.4, "f-2"),
    paket([punkte[AR], punkte[BH]], 2.8, 2.7, "f-rot-hell"),
])
# Mit gemeinsamer Datengrundlage: Jedes Paket läuft über die Mitte, alle im selben Stand.
pakete_mitte = "\n".join(
    paket([punkte[i], (CX, CY), punkte[j]], 4.0, k * 0.8, "f-rot-hell", halt=0.1)
    for k, (i, j) in enumerate([(AR, TGA), (TW, AR), (TGA, AF), (AF, BH), (BH, TW)])
)

svg("01-uebergaben.svg", 520, 300, "\n".join(linien) + "\n" + pakete_direkt + "\n" + knoten() +
    '\n<text class="z-klein" x="260" y="292" text-anchor="middle">5 Beteiligte, 10 Verbindungen, je Verbindung ein eigener Stand</text>')

speichen = []
for (x, y) in punkte:
    speichen.append(f'<line class="z-rot" x1="{r(x)}" y1="{r(y)}" x2="{CX}" y2="{CY}"/>')
svg("01-datengrundlage.svg", 520, 300, "\n".join(speichen) + "\n" + pakete_mitte + "\n" + knoten() +
    f'\n<rect class="f-rot" x="{CX - 92}" y="{CY - 26}" width="184" height="52"/>'
    f'\n<text class="z-fett z-weiss" x="{CX}" y="{CY - 3}" text-anchor="middle">Gemeinsame</text>'
    f'\n<text class="z-fett z-weiss" x="{CX}" y="{CY + 15}" text-anchor="middle">Datengrundlage</text>'
    '\n<text class="z-klein" x="260" y="292" text-anchor="middle">5 Beteiligte, 5 Verbindungen, ein abgestimmter Stand</text>')

# ---------- Lüftungsschacht ----------
def schacht(kollision):
    t = ['<rect class="z-linie f-papier" x="10" y="10" width="500" height="250"/>',
         '<rect class="f-1" x="10" y="150" width="500" height="40"/>',
         '<line class="z-strich" x1="10" y1="150" x2="510" y2="150"/>',
         '<line class="z-strich" x1="10" y1="190" x2="510" y2="190"/>',
         '<text x="24" y="175">Unterzug 40/60</text>',
         '<text class="z-klein" x="24" y="34" font-size="13">Deckenaufsicht, Ebene +2</text>']
    if not kollision:
        t += ['<rect class="z-strich f-papier" x="250" y="55" width="80" height="60"/>',
              '<text class="z-klein" x="340" y="80" font-size="13">Schacht alt</text>',
              '<text class="z-klein" x="340" y="97" font-size="13">80/60</text>']
    t += ['<rect class="z-rot" x="250" y="115" width="80" height="60" fill="none"/>',
          '<line class="z-rot" x1="250" y1="115" x2="330" y2="175" stroke-width="1"/>',
          '<line class="z-rot" x1="330" y1="115" x2="250" y2="175" stroke-width="1"/>']
    if not kollision:
        t += ['<text class="z-rot-t" x="340" y="136">Schacht neu</text>',
              '<line class="z-duenn" x1="225" y1="55" x2="225" y2="115"/>',
              '<line class="z-duenn" x1="219" y1="55" x2="231" y2="55"/>',
              '<line class="z-duenn" x1="219" y1="115" x2="231" y2="115"/>',
              '<text x="216" y="90" text-anchor="end">60</text>']
    else:
        t += ['<rect class="f-rot" x="250" y="150" width="80" height="25"/>',
              '<polyline class="z-rot" points="330,162 372,220 384,220" stroke-width="1.5"/>',
              '<rect class="z-rot f-papier" x="384" y="200" width="128" height="50" stroke-width="1.5"/>',
              '<text class="z-fett" x="394" y="221">Kollision</text>',
              '<text x="394" y="240" font-size="13">25 cm im Unterzug</text>',
              '<text class="z-rot-t" x="340" y="136">Schacht neu</text>']
    return "\n".join(t)


svg("01-schacht.svg", 520, 270, schacht(False))
svg("01-kollision.svg", 520, 270, schacht(True))
print("Zeichnungen geschrieben:", sorted(os.listdir(ZIEL)))
