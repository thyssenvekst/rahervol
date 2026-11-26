#!/usr/bin/env python3
"""Setzt die statischen Seiten aus Kopf, Fuß und Seiteninhalt zusammen.
Aufruf: python3 _quellen/build.py   (Inhalte: _quellen/seiten/*.html)
Die fertigen .html-Dateien sind reines statisches HTML."""
from pathlib import Path
import html

WURZEL = Path(__file__).resolve().parent.parent
QUELLE = Path(__file__).resolve().parent / "seiten"

TEL, TEL_LINK, MAIL = "089 1278966-0", "tel:+498912789660", "kanzlei@hervol.eu"

NAV = [("index.html", "Start"), ("rechtsgebiete.html", "Rechtsgebiete"), ("kontakt.html", "Kontakt"),
       ("anfahrt.html", "Anfahrt"), ("links.html", "Links")]

SEITEN = [
    ("index.html", "Uta Hervol – Rechtsanwältin in München-Allach, Fachanwältin für Erbrecht",
     "Rechtsanwältin Uta Hervol, Fachanwältin für Erbrecht, München-Allach: Erbrecht, Testamentsvollstreckung, Gesellschaftsrecht, Zivil- und Wirtschaftsrecht. Telefon 089 1278966-0."),
    ("rechtsgebiete.html", "Rechtsgebiete – Uta Hervol, Rechtsanwältin",
     "Erbrecht (Fachanwältin seit 2012), Testamentsvollstreckung, Gesellschaftsrecht, Zivil- und Wirtschaftsrecht: die Tätigkeitsschwerpunkte der Kanzlei Uta Hervol in München-Allach."),
    ("kontakt.html", "Kontakt – Uta Hervol, Rechtsanwältin",
     "Kanzlei Uta Hervol, Eversbuschstraße 114, 80999 München. Telefon 089 1278966-0, E-Mail kanzlei@hervol.eu."),
    ("anfahrt.html", "Anfahrt – Uta Hervol, Rechtsanwältin",
     "Anfahrt zur Kanzlei in der Eversbuschstraße 114, München-Allach: S-Bahn S2 bis Allach, A99 Ausfahrt Karlsfeld/Ludwigsfeld."),
    ("links.html", "Links – Uta Hervol, Rechtsanwältin",
     "Zusammenarbeit mit der Steuerkanzlei Oswald und Links zu Bundesgerichten, Bayerischer Justiz und DVEV."),
    ("impressum.html", "Impressum – Uta Hervol, Rechtsanwältin", "Impressum der Kanzlei Uta Hervol, Rechtsanwältin, München."),
    ("datenschutz.html", "Datenschutz – Uta Hervol, Rechtsanwältin", "Datenschutzerklärung der Kanzlei Uta Hervol. Keine Cookies, kein Tracking."),
    ("404.html", "Seite nicht gefunden – Uta Hervol, Rechtsanwältin", "Diese Seite gibt es nicht."),
]


def kopf(datei, titel, beschreibung):
    aktuell = ' aria-current="page"'
    nav = "\n".join(f'          <li><a href="{h}"{aktuell if h == datei else ""}>{n}</a></li>' for h, n in NAV)
    menue = "\n".join(f'      <li><a href="{h}"{aktuell if h == datei else ""}>{n}</a></li>' for h, n in NAV)
    return f"""<!doctype html>
<html lang="de">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(titel)}</title>
  <meta name="description" content="{html.escape(beschreibung)}">
  <meta name="theme-color" content="#f6f2ea">
  <meta property="og:title" content="{html.escape(titel)}">
  <meta property="og:description" content="{html.escape(beschreibung)}">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="de_DE">
  <link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
  <link rel="preload" href="assets/fonts/bodoni-moda-latin-opsz-normal.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="assets/fonts/hanken-grotesk-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="assets/css/site.css">
</head>
<body>
<a class="skip" href="#inhalt">Zum Inhalt springen</a>

<header class="kopf" data-kopf>
  <div class="wrap kopf-innen">
    <a class="wortmarke" href="index.html" aria-label="Uta Hervol, Rechtsanwältin – Startseite" translate="no">
      <span class="wortmarke-name">Uta Hervol<i>.</i></span>
      <span class="wortmarke-zusatz">Rechtsanwältin</span>
    </a>
    <nav class="hauptnav" aria-label="Hauptnavigation">
      <ul>
{nav}
      </ul>
    </nav>
    <a class="kopf-tel" href="{TEL_LINK}">{TEL}</a>
    <button class="menue-knopf" type="button" aria-expanded="false" aria-controls="menue" data-menue-knopf>
      <span data-menue-text>Menü</span><span class="striche" aria-hidden="true"></span>
    </button>
  </div>
</header>

<div class="menue" id="menue" hidden data-menue>
  <nav aria-label="Hauptnavigation mobil">
    <ul>
{menue}
    </ul>
  </nav>
  <div class="menue-fuss">
    <a href="{TEL_LINK}">{TEL}</a>
    <a href="mailto:{MAIL}">{MAIL}</a>
    <span>Eversbuschstraße 114, 80999 München</span>
  </div>
</div>
"""


FUSS = f"""
<footer class="fuss">
  <div class="wrap">
    <p class="fuss-marke" translate="no">Uta Hervol<i>.</i></p>
    <div class="fuss-spalten">
      <div>
        <h2>Kanzlei</h2>
        <p>Rechtsanwältin Uta Hervol<br>Fachanwältin für Erbrecht</p>
        <p>Eversbuschstraße 114<br>80999 München</p>
      </div>
      <div>
        <h2>Seiten</h2>
        <ul>
          <li><a href="rechtsgebiete.html">Rechtsgebiete</a></li>
          <li><a href="kontakt.html">Kontakt</a></li>
          <li><a href="anfahrt.html">Anfahrt</a></li>
          <li><a href="links.html">Links</a></li>
        </ul>
      </div>
      <div>
        <h2>Kontakt</h2>
        <p><a href="{TEL_LINK}">{TEL}</a></p>
        <p>Telefax 089 1278966-2</p>
        <p><a href="mailto:{MAIL}">{MAIL}</a></p>
      </div>
      <div>
        <h2>Berufsrecht</h2>
        <p>Rechtsanwaltskammer München</p>
        <p>Mitglied im DAV, MAV und in der DVEV</p>
      </div>
    </div>
    <div class="fuss-unten">
      <span>© 2026 Uta Hervol, Rechtsanwältin</span>
      <ul>
        <li><a href="impressum.html">Impressum</a></li>
        <li><a href="datenschutz.html">Datenschutz</a></li>
      </ul>
    </div>
  </div>
</footer>

<script src="assets/js/lib/gsap.min.js" defer></script>
<script src="assets/js/lib/ScrollTrigger.min.js" defer></script>
<script src="assets/js/site.js" defer></script>
</body>
</html>
"""


def baue():
    for datei, titel, beschreibung in SEITEN:
        inhalt = (QUELLE / datei).read_text(encoding="utf-8")
        inhalt = inhalt.replace("{{TEL}}", TEL).replace("{{TEL_LINK}}", TEL_LINK).replace("{{MAIL}}", MAIL)
        (WURZEL / datei).write_text(kopf(datei, titel, beschreibung) + "\n" + inhalt.strip() + "\n" + FUSS, encoding="utf-8")
        print("gebaut:", datei)


if __name__ == "__main__":
    baue()
