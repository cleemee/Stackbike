# CAD

> **Erster Entwurf, ungeprüft.** Alle Maße sind Startwerte. Nicht bauen und fahren.

## Solo-Rad v0.1

![Solo-Rad v0.1](../docs/solorad-v0.1.png)

Das erste Ziel ist ein Solo-Rad (Front + Sitzmodul + Heck), das später mit einem zweiten zum Vierrad gekoppelt wird.
Geometrie, Kettenführung und Gewicht: [docs/berechnung/solorad-geometrie.md](../docs/berechnung/solorad-geometrie.md).

| Datei | Inhalt |
|---|---|
| [solorad.py](solorad.py) | Setzt die drei Module zusammen, prüft Kette und Laufräder auf Kollision, gibt Masse und Geometrie aus |
| [frontmodul.py](frontmodul.py) | Frontmodul: Steuerrohr 1 1/8 Zoll zwischen Seitenblechen 5 mm, Kasten bis zum Flansch |
| [heckmodul.py](heckmodul.py) | Heck: je Seite 2 Rohre neben dem Hinterrad, geteilte Endplatten, Ausfallplatten, tauschbare Ausfallenden |
| [export/solorad.step](export/solorad.step), [frontmodul.step](export/frontmodul.step), [heckmodul.step](export/heckmodul.step) | STEP für FreeCAD |
| export/*_heck.dxf, seitenblech_front.dxf | Laserkonturen |

Neu erzeugen: `cd cad && python3 sitzmodul.py && python3 frontmodul.py && python3 heckmodul.py && python3 solorad.py`

## Sitzmodul v0.1 (Issue #2)

![Sitzmodul v0.1](../docs/sitzmodul-v0.1.png)

| Datei | Inhalt |
|---|---|
| [sitzmodul.py](sitzmodul.py) | Parametrisches Modell (CadQuery, Python). Alle Maße oben im Skript im Block `P`. |
| [export/sitzmodul.step](export/sitzmodul.step) | Baugruppe als STEP, öffnet in FreeCAD (Datei > Importieren) |
| [export/modulflansch_vorn.dxf](export/modulflansch_vorn.dxf) | Laserkontur Flansch, nach vorn zeigend (Stiftbohrung + Langloch) |
| [export/modulflansch_hinten.dxf](export/modulflansch_hinten.dxf) | Laserkontur Flansch, nach hinten zeigend (Bohrungen für eingepresste Stifte) |
| [export/seitenblech.dxf](export/seitenblech.dxf) | Laserkontur Seitenblech 3 mm (2 Stück, gespiegelt identisch) |

Neu erzeugen:

```
pip install cadquery
cd cad && python3 sitzmodul.py
```

Das Skript gibt dabei eine Massenliste aus. Stand v0.1: rund 9,5 kg (Duplex, ohne Schrauben).

### Aufbau

- Kasten aus zwei Rohren 42,4 × 2 übereinander (z = ±75 mm) und zwei Seitenblechen 3 mm, die tangential an den Rohren
  anliegen. Der geschlossene Kasten ist verdrehsteif (E7).
- Zwei Modulflansche 110 × 220 × 8 nach [NORM 4.1](../NORM.md) und [Rechnung](../docs/berechnung/modulflansch.md).
- Tretlagergehäuse quer durch beide Seitenbleche, Rohr 60,3 × 2,9 (innen 54,5). Darin sitzt ein tauschbarer Einsatz
  (NORM 9), zum Beispiel ein Exzenter mit BSA-Gewinde wie beim Tandem. Welcher Einsatz: OFFEN.
- Sattelrohr aus demselben Rohr 42,4 × 2, eingeklemmt zwischen den hochgezogenen Seitenblechen, 73°, Achse durch
  die Tretlagermitte. Für die Sattelstütze 27,2 braucht es eine Reduzierhülse 38,4 auf 27,2 (Tauschteil, OFFEN).
  Kein Rohr wird auf ein anderes Rohr geschweißt.
- Lochleiste 30 × 5 mit M6 im 25-mm-Raster auf dem Oberrohr, für die Akku-Trägerplatte (NORM 4.3, 7).
- Entwässerungslöcher Ø 6 unten an beiden Enden der Seitenbleche, Kabel laufen durch die Flanschmitte.

### Noch nicht drin

- Seitliches Lochbild für Querträger (Issue #3). Achtung NORM 4.7: In Kurbelnähe sind keine Anbaupunkte erlaubt.
- Schweißnahtvorbereitung, Fasen, Schweißreihenfolge
- Prüfung der Fersenfreiheit am hinteren Flansch und der Kurbelfreiheit
- Native FreeCAD-Datei (.FCStd). Bis dahin ist das Python-Skript die Quelle und STEP der Austausch.
