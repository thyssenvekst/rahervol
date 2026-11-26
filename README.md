# Website Uta Hervol, Rechtsanwältin

Statische Website (HTML, CSS, JavaScript), läuft ohne Build-Schritt auf jedem Webspace.

## Starten

Ordner entpacken und `index.html` im Browser öffnen. Oder mit lokalem Server:

```
cd uta-hervol-premium-website
python3 -m http.server 8000
```

Dann http://localhost:8000 öffnen.

## Seiten

`index.html` (Start), `rechtsgebiete.html`, `kontakt.html`, `anfahrt.html`, `links.html`, `impressum.html`, `datenschutz.html`, `404.html`.

## Pflege

Inhalte liegen in `_quellen/seiten/*.html`, Kopf, Navigation und Fuß in `_quellen/build.py`. Nach Änderungen `python3 _quellen/build.py` ausführen; die HTML-Dateien im Hauptordner werden neu geschrieben.

## Technik

- Keine Cookies, kein Tracking, keine externen Dienste oder CDNs. Karten nur als Link zu OpenStreetMap.
- Schriften lokal: Bodoni Moda und Hanken Grotesk (SIL Open Font License 1.1, über `@fontsource-variable`).
- GSAP 3.12.5 mit ScrollTrigger lokal unter `assets/js/lib/` (GreenSock Standard License). Animationen respektieren „Bewegung reduzieren“; ohne JavaScript ist alles sichtbar.

## Bilder

| Datei | Quelle | Lizenz |
|---|---|---|
| `treppe-*.jpg` | https://unsplash.com/photos/0B7ijYKaKcE | Unsplash License |
| `saeulen-*.jpg` | https://unsplash.com/photos/Rd-dd7Efxdc | Unsplash License |
| `besprechung-*.jpg` | https://unsplash.com/photos/J1rNS2qv8BQ | Unsplash License |
| `betontreppe-*.jpg` | https://unsplash.com/photos/R-wQExeiGrc | Unsplash License |
| `marmor-*.jpg` | https://unsplash.com/photos/RJFZ4WyaWRc | Unsplash License |
| `uta-hervol.jpg` | bisherige Website rahervol.de | Porträt der Kanzlei |

Die Raumfotos zeigen keine Räume der Kanzlei; sie sind gegen eigene Aufnahmen austauschbar. Das Porträt (200 × 266 px) sollte durch eine aktuelle, größere Aufnahme ersetzt werden.

## Vor einer Veröffentlichung mit der Kanzlei klären

- Gültige E-Mail-Adresse (die bisherige Datenschutzerklärung nennt kanzlei@rahervol.de, Kontakt und Impressum kanzlei@hervol.eu; verwendet wird kanzlei@hervol.eu)
- Kammer- und Versicherungsangaben (Stand der bisherigen Website: 2018), Angabe zur Verbraucherstreitbeilegung (§ 36 VSBG), Hoster und Speicherdauer für die Datenschutzerklärung
- Bezeichnung „Zertifizierte Testamentsvollstreckerin (AGT)“ (auf der bisherigen Website in Klammern)
- Sprechzeiten, falls sie genannt werden sollen
