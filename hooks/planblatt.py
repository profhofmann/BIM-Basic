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

    return IMG.sub(ersetze, inhalt)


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


def on_page_content(inhalt, page, config, files):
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


def on_files(files, config):
    """Getrennte Kursform-Builds: Die Übersicht der Kursform wird zur Startseite.

    In mkdocs-kurzform.yml und mkdocs-langform.yml steht extra.kursform.
    Ohne diesen Wert entsteht die Gesamtfassung mit beiden Übersichten.
    """
    kursform = (config.get("extra") or {}).get("kursform")
    if not kursform:
        return files
    if kursform not in KURSFORM_DATEI:
        raise ValueError(f"extra.kursform muss kurz oder lang sein, nicht {kursform!r}")
    weg = list(KURSFORM_DATEI.values()) + ["_vorlage.md"]
    if kursform == "lang":
        weg.append("projekt/foundation.md")
    for name in weg:
        datei = files.get_file_from_path(name)
        if datei:
            files.remove(datei)
    return files


def on_page_markdown(markdown, page, config, files):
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
