"""Planblatt-Hook für MkDocs.

Der Hook wandelt den HTML-Inhalt einer Themenseite in die Struktur der
Planblatt-Vorlage um:

1. Jede Überschrift der Ebene 2 beginnt einen Abschnitt. Ein Abschnitt ist im
   Vortragsmodus eine Folie.
2. Jeder Block ``??? punkt "Aussage"`` wird zu einem auf- und zuklappbaren
   Punkt. Ein Punkt ist im Vortragsmodus ein Schritt.
3. Bilder mit der Klasse ``abb`` und der Endung .svg werden als Zeichnung in
   die Seite eingebettet, damit sie die Schrift der Seite verwenden.
"""
import html
import os
import re

H2 = re.compile(r"<h2\b([^>]*)>(.*?)</h2>", re.S)
ATTR = re.compile(r'([\w-]+)="([^"]*)"')
IMG = re.compile(r"<p>\s*(<img\b[^>]*>)\s*</p>|(<img\b[^>]*>)", re.S)
BILDREIHE = re.compile(r'<p class="bildreihe">(.*?)</p>', re.S)
SVG_KOPF = re.compile(r"<\?xml.*?\?>|<!DOCTYPE.*?>", re.S)


def _svg_lesen(pfad):
    with open(pfad, encoding="utf-8") as datei:
        return SVG_KOPF.sub("", datei.read()).strip()


def _abbildungen(inhalt, seitenordner):
    def ersetze(treffer):
        tag = treffer.group(1) or treffer.group(2)
        attribute = dict(ATTR.findall(tag))
        quelle = attribute.get("src", "")
        klassen = attribute.get("class", "").split()
        if "zeitbild" in klassen:
            # Foto mit Jahreszahl: ![Beschreibung](bilder/x.jpg "1961"){.zeitbild}
            jahr = attribute.get("title", "")
            bild = re.sub(r'\s(?:title|class)="[^"]*"', "", tag)
            bild = bild.replace("<img", '<img loading="lazy"', 1)
            return f'<figure class="zeitbild">{bild}<figcaption>{jahr}</figcaption></figure>'
        if "abb" not in klassen or not quelle.endswith(".svg"):
            return treffer.group(0)
        pfad = os.path.normpath(os.path.join(seitenordner, quelle))
        if not os.path.isfile(pfad):
            raise FileNotFoundError(f"Zeichnung fehlt: {pfad}")
        svg = _svg_lesen(pfad)
        alt = html.escape(html.unescape(attribute.get("alt", "")), quote=True)
        svg = svg.replace("<svg", f'<svg role="img" aria-label="{alt}"', 1)
        titel = attribute.get("title", "")
        legende = f"<figcaption>{titel}</figcaption>" if titel else ""
        return f'<figure class="{" ".join(klassen)}">{svg}{legende}</figure>'

    inhalt = IMG.sub(ersetze, inhalt)
    # Ein Absatz mit {: .bildreihe } wird zur Bildreihe (figure darf nicht in p stehen).
    return BILDREIHE.sub(lambda t: f'<div class="bildreihe">{t.group(1)}</div>', inhalt)


def _punkte(inhalt):
    inhalt = re.sub(
        r'<details class="([^"]*\bpunkt\b[^"]*)"',
        lambda t: f'<details class="{t.group(1)} schritt"',
        inhalt,
    )
    inhalt = inhalt.replace("</summary>", '</summary><div class="punkt-inhalt">')
    inhalt = inhalt.replace("</details>", "</div></details>")
    return inhalt


def fuenf(minuten):
    """Rundet eine Minutenangabe auf das 5-Minuten-Raster."""
    return int((int(minuten) + 2) // 5 * 5)


def _dauer(text):
    """Minutenangaben in freiem Text auf ca.-Angaben im 5-Minuten-Raster setzen."""
    return re.sub(r"(?:ca\.\s*)?(\d+)\s*min\b", lambda t: f"ca. {max(5, fuenf(t.group(1)))} min", text)


def _abschnitte(inhalt):
    teile = H2.split(inhalt)
    # teile = [vorspann, attr1, titel1, rumpf1, attr2, titel2, rumpf2, ...]
    ausgabe = []
    vorspann = teile[0].strip()
    if vorspann:
        ausgabe.append(f'<div class="vorspann">{vorspann}</div>')
    for i in range(1, len(teile), 3):
        attribute = dict(ATTR.findall(teile[i]))
        titel, rumpf = teile[i + 1], teile[i + 2]
        klassen = ["abschnitt", "folie"] + attribute.get("class", "").split()
        kennung = attribute.get("id", "")
        zeit = attribute.get("data-zeit", "")
        art = attribute.get("data-art", "")
        dauer = attribute.get("data-dauer", "")
        # Keine Startminuten anzeigen: Zeiten nur als Dauer im 5-Minuten-Raster.
        rand = ""
        if art:
            rand += f'<span class="randtext">{art}</span>'
        if dauer:
            rand += f'<span class="randtext">{_dauer(dauer)}</span>'
        if "uebung" in klassen:
            rumpf = f'<div class="uebung-rumpf">{rumpf}</div>'
        ausgabe.append(
            f'<section class="{" ".join(klassen)}" aria-labelledby="{kennung}" '
            f'data-zeit="{zeit}" data-art="{art}">'
            f'<div class="rand">{rand}</div>'
            f'<div class="abschnitt-inhalt"><h2 id="{kennung}">{titel}</h2>{rumpf}</div>'
            f"</section>"
        )
    return "\n".join(ausgabe)


PRUEFEN = re.compile(r'\s*<span class="pruefen">.*?</span>', re.S)


def on_page_content(inhalt, page, config, files):
    # Prüfvermerke sind Arbeitsnotizen der Lehrenden. In den Kursform-Websites
    # für Studierende erscheinen sie nicht, nur in der Gesamtfassung.
    if (config.get("extra") or {}).get("kursform"):
        inhalt = PRUEFEN.sub("", inhalt)
    ordner = os.path.dirname(page.file.abs_src_path)
    inhalt = _abbildungen(inhalt, ordner)
    if "seite" not in page.meta:
        return inhalt
    inhalt = _punkte(inhalt)
    return _abschnitte(inhalt)


def on_page_context(context, page, config, nav):
    zeichnung = page.meta.get("zeichnung")
    if zeichnung:
        ordner = os.path.dirname(page.file.abs_src_path)
        pfad = os.path.normpath(os.path.join(ordner, zeichnung))
        context["zeichnung_svg"] = _svg_lesen(pfad)
    ablauf = page.meta.get("ablauf") or []
    context["ablauf_gesamt"] = sum(int(a.get("dauer", 0)) for a in ablauf)
    context["fuenf"] = fuenf
    return context


KURSFORM_DATEI = {"kurz": "kurzform.md", "lang": "langform.md"}

# Nummerierung Teil.Seite.Abschnitt, zum Beispiel A.1.3 oder B.2.4.
# Die Seiten zählen je Teil neu. Die Zuordnung entsteht aus dem Front Matter
# (teil, seite, seite_label). Dateinamen und Quelltexte behalten die alten
# laufenden Nummern („Seite 05“); der Hook schreibt sie beim Bauen um.
NUMMERN = {}
VERWEIS = re.compile(
    r"\b(Seiten|Seite|Übungen|Übung)(\s+)(\d{2}a?)\b((?:\s*(?:,|und|bis|oder|sowie|–)\s*\d{2}a?\b)*)"
)


def _alte_nummer(meta):
    return str(meta.get("seite_label") or "%02d" % int(meta["seite"]))


def _nummern_bilden(docs_dir):
    from mkdocs.utils import meta as meta_lesen
    seiten = []
    for wurzel, _, dateien in os.walk(docs_dir):
        for name in dateien:
            if not name.endswith(".md") or name.startswith("_"):
                continue
            with open(os.path.join(wurzel, name), encoding="utf-8") as f:
                _, kopf = meta_lesen.get_data(f.read())
            if "seite" in kopf and "teil" in kopf:
                seiten.append((str(kopf["teil"]), int(kopf["seite"]), _alte_nummer(kopf)))
    NUMMERN.clear()
    zaehler = {}
    for teil, _, alt in sorted(seiten):
        zaehler[teil] = zaehler.get(teil, 0) + 1
        NUMMERN[alt] = f"{teil}.{zaehler[teil]}"


def _verweise(text):
    """„Seite 05“, „Seiten 06 und 07“, „Übung 07a“ auf die neue Nummer setzen."""
    if not isinstance(text, str) or not NUMMERN:
        return text

    def ersetze(t):
        def nr(m):
            return NUMMERN.get(m.group(0), m.group(0))
        return t.group(1) + t.group(2) + nr(re.match(r".+", t.group(3))) + re.sub(r"\d{2}a?", nr, t.group(4))

    return VERWEIS.sub(ersetze, text)


def _meta_verweise(wert):
    if isinstance(wert, str):
        return _verweise(wert)
    if isinstance(wert, list):
        return [_meta_verweise(w) for w in wert]
    if isinstance(wert, dict):
        return {k: _meta_verweise(v) for k, v in wert.items()}
    return wert


def on_files(files, config):
    """Getrennte Kursform-Builds: Die Übersicht der Kursform wird zur Startseite.

    In mkdocs-kurzform.yml und mkdocs-langform.yml steht extra.kursform.
    Ohne diesen Wert entsteht die Gesamtfassung mit beiden Übersichten.
    """
    _nummern_bilden(config["docs_dir"])
    kursform = (config.get("extra") or {}).get("kursform")
    if not kursform:
        return files
    if kursform not in KURSFORM_DATEI:
        raise ValueError(f"extra.kursform muss kurz oder lang sein, nicht {kursform!r}")
    weg = list(KURSFORM_DATEI.values()) + ["_vorlage.md"]
    if kursform == "lang":
        weg.append("projekt/foundation.md")
    if kursform == "kurz":
        # Die Kurzform hat nur die begleitende Übung (projekt/foundation.md).
        weg += ["projekt/index.md", "projekt/bewertung.md"]
        weg += [f.src_uri for f in files if re.match(r"projekt/m\d-.*\.md$", f.src_uri)]
    extra = config["extra"]
    # Prüfungsvorbereitung (Teil F) erst nach Freigabe: extra.pruefung_frei: true
    if not extra.get("pruefung_frei"):
        weg += [f.src_uri for f in files if f.src_uri.startswith("f-pruefung/")]
        extra["teile"] = [t for t in extra.get("teile") or [] if t.get("ordner") != "f-pruefung/"]
    # Alte PDF-Ausdrucke (Seite und Übungsblatt) enthalten Musterlösungen und
    # Prüfvermerke. Sie erscheinen nicht auf den Kursform-Websites.
    weg += [f.src_uri for f in files if UNTERLAGEN_PDF.search(f.src_uri)]
    for name in weg:
        datei = files.get_file_from_path(name)
        if datei:
            files.remove(datei)
    return files


UNTERLAGEN_PDF = re.compile(r"(^|/)unterlagen/[^/]*-(seite|uebungsblatt)\.pdf$")

# Musterlösungen (Block ``??? punkt loesung``) erscheinen nicht auf den
# Kursform-Websites, solange extra.loesungen_frei nicht gesetzt ist. Die
# Gesamtfassung für Lehrende zeigt sie.
LOESUNG = re.compile(r'(?m)^\?\?\?\+? punkt loesung\b.*\n(?:(?:[ \t]+.*|[ \t]*)\n)*')


def _loesungen(markdown, page, config):
    extra = config.get("extra") or {}
    if not extra.get("kursform") or extra.get("loesungen_frei"):
        return markdown
    unterlagen = page.meta.get("unterlagen")
    if isinstance(unterlagen, list):
        page.meta["unterlagen"] = [
            u for u in unterlagen
            if not (isinstance(u, dict) and UNTERLAGEN_PDF.search(str(u.get("datei", ""))))
        ]
    return LOESUNG.sub('<p class="loesung-hinweis">Die Musterlösung folgt nach der Übung.</p>\n\n', markdown)


# Interne Vermerke (Prüfvermerke, Planungshinweise) erscheinen nicht auf den
# Kursform-Websites (extra.kursform). Die Gesamtfassung für Lehrende zeigt sie,
# ebenso jede Kursform mit extra.interne_vermerke: true. Die Sammelliste erzeugt
# werkzeug/vorbehalte.py.
PRUEFVERMERK = re.compile(r'[ \t]*<span class="pruefen">[^<]*</span>')


def _interne_vermerke(markdown, page, config):
    extra = config.get("extra") or {}
    if not extra.get("kursform") or extra.get("interne_vermerke"):
        return markdown
    for q in page.meta.get("quellen") or []:
        if isinstance(q, dict):
            q.pop("pruefen", None)
    f = page.meta.get("foundation")
    if isinstance(f, dict):
        f.pop("hinweis", None)
    return PRUEFVERMERK.sub("", markdown)


def on_page_markdown(markdown, page, config, files):
    markdown = _kursform(markdown, page, config)
    markdown = _interne_vermerke(markdown, page, config)
    markdown = _loesungen(markdown, page, config)
    if "seite" in page.meta:
        nr = NUMMERN.get(_alte_nummer(page.meta), "")
        page.meta["nr"] = nr
        # „## 3 Titel“ wird zu „## B.1.3 Titel“.
        markdown = re.sub(r"(?m)^## (\d+) ", lambda t: f"## {nr}.{t.group(1)} ", markdown)
    for schluessel in list(page.meta):
        if schluessel not in ("seite", "seite_label", "nr", "teil"):
            page.meta[schluessel] = _meta_verweise(page.meta[schluessel])
    return _verweise(markdown)


def _kursform(markdown, page, config):
    kursform = (config.get("extra") or {}).get("kursform")
    if kursform:
        # Absätze mit {: .nur-kurz } oder {: .nur-lang } gehören nur in diese Kursform.
        andere = "lang" if kursform == "kurz" else "kurz"
        markdown = re.sub(r"(?m)(?:^(?!\s*$).*\n)+^\{: \.nur-" + andere + r" \}\s*$\n?", "", markdown)
    if not kursform or page.file.src_uri != "index.md":
        return markdown
    from mkdocs.utils import meta as meta_lesen
    pfad = os.path.join(config["docs_dir"], KURSFORM_DATEI[kursform])
    with open(pfad, encoding="utf-8") as f:
        text, kopf = meta_lesen.get_data(f.read())
    page.meta.update(kopf)
    return text
