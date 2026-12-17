# mobil-koeln/.github

Quelle der Organisationsseite [github.com/mobil-koeln](https://github.com/mobil-koeln).

| Pfad | Inhalt |
| :--- | :--- |
| [`profile/README.md`](profile/README.md) | Text der Organisationsseite |
| [`profile/assets/banner.svg`](profile/assets/banner.svg) | Titelbild, erzeugt aus dem Haltestellen-Datensatz |
| [`scripts/banner.py`](scripts/banner.py) | Erzeugt das Titelbild neu |

## Pflege

* **Neues öffentliches Repository:** Zeile in der Tabelle in `profile/README.md` ergänzen, bei Bedarf einen eigenen Abschnitt.
* **Live-Karten:** Sie kommen direkt aus den `images`-Branches von `kvb-rad-analyse`, `koeln-parkhaus-belegung` und `kvb-aufzug-monitor` sowie aus `main` von `koeln-falschparker-atlas`. Hier läuft dafür kein Workflow.
* **Titelbild:** `python3 scripts/banner.py` lädt die Haltestellen und schreibt das SVG neu. Es braucht nur die Standardbibliothek.

Die roten Linien im Titelbild sind eine Skizze: Der Datensatz kennt keine Reihenfolge der Haltestellen, deshalb verbindet das Skript die Haltestellen je Linie auf kürzestem Weg.
