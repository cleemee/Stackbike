# CAD

> **Erster Entwurf, ungeprüft.** Alle Maße sind Startwerte. Nicht bauen und fahren.

## Solo-Rad v0.3: Rohrrahmen aus runden Standardrohren, ausgelegt für 1000 Jahre

![Solo-Rad v0.3](../docs/solorad-v0.3.png)

Das erste Ziel ist ein Solo-Rad (Front + Sitzmodul + Heck), das später mit einem zweiten zum Vierrad gekoppelt wird.
Gebaut wie ein Fahrradrahmen aus runden Edelstahlrohren nach EN 10220 (E14), Bleche nur für die Flansche und die Ausfallplatten.
Haltbarkeit geht vor Gewicht (E15, [docs/haltbarkeit.md](../docs/haltbarkeit.md)). Geometrie, Rohrgrößen, Kettenführung und Gewicht: [docs/berechnung/solorad-geometrie.md](../docs/berechnung/solorad-geometrie.md).

| Datei | Inhalt |
|---|---|
| [solorad.py](solorad.py) | Setzt die drei Module zusammen, prüft Kette und Laufräder auf Kollision, gibt Masse und Geometrie aus |
| [sitzmodul.py](sitzmodul.py) | Sitzmodul: Ober- und Unterrohr 48,3 × 4,0, Sattelrohr 42,4 × 2, Tretlagergehäuse 60,3 × 2,9, 2 Diagonalen 26,9 × 2. Enthält auch den Modulflansch |
| [frontmodul.py](frontmodul.py) | Frontmodul: Steuerrohr 60,3 × 5 mit EC49-Schalen für Gabel 1 1/8 Zoll, Ober- und Unterrohr 48,3 × 4,0 zum Flansch |
| [heckmodul.py](heckmodul.py) | Heck: je Seite 2 Streben 26,9 × 2,6, Strebenbrücke, geschlitzte Streben mit Ausfallplatte 8 mm, tauschbare Ausfallenden |
| [rohr.py](rohr.py) | Hilfsfunktionen: Rohr zwischen zwei Punkten, Ausklinken, Liste der verwendeten Rohrgrößen |
| export/*.step | Baugruppen als STEP, öffnen in FreeCAD (Datei > Importieren) |
| export/*.dxf | Laserkonturen: Modulflansch vorn/hinten, Heckflansch, Ausfallplatte, Ausfallende |

Neu erzeugen:

```
pip install cadquery
cd cad && python3 sitzmodul.py && python3 frontmodul.py && python3 heckmodul.py && python3 solorad.py
```

![Sitzmodul v0.3](../docs/sitzmodul-v0.3.png)

### Noch nicht drin

- Gabel, Lenker, Vorbau, Frontträger-Aufnahme
- Seitliches Lochbild für Querträger (Issue #3). Achtung NORM 4.7: In Kurbelnähe sind keine Anbaupunkte erlaubt.
- Bremsaufnahme, Schaltauge, Drehmomentstütze
- Reduzierhülse 38,4 auf 27,2 für die Sattelstütze, Einsatz fürs Tretlagergehäuse (beide OFFEN)
- Schweißnahtvorbereitung, Ausklinklehren, Schweißreihenfolge
- Native FreeCAD-Datei (.FCStd). Bis dahin ist das Python-Skript die Quelle und STEP der Austausch.
