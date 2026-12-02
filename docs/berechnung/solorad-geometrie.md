# Solo-Rad v0.1: Geometrie, Kettenführung, Gewicht

Stand: 2. Dezember 2026.

> **Erster Entwurf, ungeprüft.** Alle Maße sind Startwerte. Nicht bauen und fahren.

## Reihenfolge

1. **Ein Solo-Rad, das man normal fahren kann:** Front + Sitzmodul + Heck.
2. **Zwei Solo-Räder zum Vierrad koppeln.** Deshalb muss schon das Sitzmodul des Solo-Rads die Vierrad-Lasten tragen.
3. Tandem, Tridem und Lastenrad kommen später. Der Flansch ist trotzdem schon für sie ausgelegt (E13),
   weil er sich nachträglich nicht verstärken lässt.

![Solo-Rad v0.1](../solorad-v0.1.png)

Modelle: [cad/frontmodul.py](../../cad/frontmodul.py), [cad/sitzmodul.py](../../cad/sitzmodul.py),
[cad/heckmodul.py](../../cad/heckmodul.py), zusammengesetzt und geprüft in [cad/solorad.py](../../cad/solorad.py).

## Geometrie (STARTWERTE)

| Maß | Wert | Bemerkung |
|---|---|---|
| Laufräder | 20 Zoll (ETRTO 406), Reifen bis ca. 2,15 Zoll | NORM 5, noch OFFEN (Issue #10) |
| Radstand | 1500 mm | Front 450 + Sitz 600 + Heck 450 |
| Flanschmitte über Boden | 345 mm | folgt aus der Kettenführung, s. u. |
| Tretlagerhöhe | 325 mm | bei 170-mm-Kurbeln 155 mm Bodenfreiheit am Pedal |
| Lenkwinkel | 70° | Gabel 20 Zoll, Einbauhöhe 340 mm, Vorlauf 40 mm; Issue #4 |
| Sitzwinkel | 73° | Sattelrohr 42,4 × 2, Achse durch Tretlagermitte |
| Steuerrohr | 1 1/8 Zoll gerade, 120 mm lang, aus 42,4 × 5 innen auf 34,0 | Steuersatz EC34, OFFEN |
| Steuerrohr oben | 686 mm über Boden | |
| Sattelstütze | 27,2 × 580 (Faltrad-Länge) in Reduzierhülse | Sattelrohr endet 366 mm über Tretlagermitte |
| Einbaubreite hinten | 135 mm, Nabenmotor | Ausfallenden angeschraubt, Achsschlitz nach unten |
| Antrieb | Kettenblatt 44 Z., Kettenlinie 47,5 mm, Schaltwerk, Ritzel 11 bis 32 Z. | |

## Warum die Flanschmitte 345 mm über dem Boden liegt

Die Kette muss am Flansch zwischen Sitzmodul und Heck vorbei. Der Flansch ist 110 mm breit, die Kettenlinie
liegt bei 47,5 mm, also **innerhalb** der Flanschbreite. Frei ist nur die **Taille** des Flanschs (60 mm breit,
z = −55 … +55) und der Raum unterhalb des Flanschs.

- Der obere Kettenstrang (Zugtrum) läuft durch die Taille. Bei 345 mm liegt er dort je nach Ritzel 9 bis 24 mm über der Flanschmitte.
- Der untere Strang läuft über das Schaltwerk tief unter dem Flansch durch.
- Am Heck liegen die rechten Rohre über und unter dem oberen Strang. Die Ohren am Heckflansch lassen die Taille dafür frei.

`cad/solorad.py` prüft das: Kette mit 11, 28 und 32 Zähnen hinten und beide Laufräder schneiden den Rahmen nirgends.

**Vorschlag für die Norm:** Die Taille wird Freihaltezone für die Kette. Kein Modul darf dort zwischen |y| = 30 und 55 mm
und z = −45 … +33 mm Material haben. Ohne Schaltwerk (Single-Speed, Nabenschaltung) braucht es einen Kettenspanner,
der den unteren Strang unter dem Flansch hält.

## Belastung: Was das Solo-Rad tragen muss

Aus [modulflansch.md](modulflansch.md), Ausnutzung der Schweißnaht Rohr/Flansch gegen Dauerfestigkeit:

| Fall | Ausnutzung |
|---|---|
| Solo | 23 % |
| Vierrad-Strang geradeaus | 33 % |
| Vierrad-Strang, kurvenäußerer Strang, 0,3 g Querbeschleunigung | **87 %** |

Als Solo-Rad allein wäre das Sitzmodul stark überdimensioniert. Sobald zwei Räder gekoppelt werden, bekommt aber der
kurvenäußere Strang über die Querträger bis zu 1270 N zusätzlich, abwechselnd in Links- und Rechtskurven.
**Darum kann das Sitzmodul nicht für das Solo-Rad allein leichter gemacht werden, wenn es später ins Vierrad soll.**

## Gewicht

| Modul | Masse (Duplex, ohne Schrauben, Gabel, Anbauteile) |
|---|---|
| Front | 5,7 kg |
| Sitzmodul | 9,5 kg |
| Heck | 8,5 kg |
| **Rahmen gesamt** | **23,7 kg** |

**Das Ziel 4 bis 6 kg pro Strang (bis 8 kg akzeptiert) ist um das Drei- bis Vierfache verfehlt.** Mit Gabel, Laufrädern,
Nabenmotor, Akku und Anbauteilen läge das Rad bei rund 40 kg. Für ein Solo-Rad ist das zu schwer.

Woher das Gewicht kommt:

- 4 Flansche à 1,1 bis 2,0 kg (8 mm Duplex): 5,3 kg
- Seitenbleche aus 3 und 5 mm mit kleinen Fenstern: rund 7 kg
- Ausfall- und Endplatten 8 mm am Heck: rund 5 kg

Hebel, ungefähr nach Wirkung sortiert (jeder muss nachgerechnet werden):

1. Seitenbleche als Fachwerk mit großen Fenstern statt als volle Platten; Ausfallplatten 5 mm statt 8 mm.
2. Turm für Sattelrohr und Steuerrohr kleiner, z. B. Sattelrohr kürzer mit langer Stütze.
3. Flansch-Außenkontur weiter ausschneiden: Material nur um Schrauben, Stifte und Rohre.
4. Grundsätzlich: weniger Trennstellen. Ein Solo-Rad hat 2 Flansche; jedes weitere Modul kostet 2 Flansche, also 2 bis 3 kg.
5. Dauerlast ± 0,5 g durch gemessene Lastkollektive ersetzen. Vermutlich ist das die größte Reserve.

## Noch nicht drin

- Gabel, Lenker, Vorbau, Frontträger-Aufnahme (NORM 4.5)
- Bremsaufnahme IS2000 am linken Ausfallende, Schaltauge rechts, Drehmomentstütze
- Seitliches Lochbild für die Querträger (Issue #3)
- Fersen- und Kurbelfreiheit, Sitzposition mit echten Körpermaßen
- Rechnung für Steuerrohr-Knoten, Heck und Ausfallplatten (bisher nur der Flansch)
