# Solo-Rad v0.2: Geometrie, Kettenführung, Gewicht

Stand: 2. Dezember 2026.

> **Erster Entwurf, ungeprüft.** Alle Maße sind Startwerte. Nicht bauen und fahren.

## Reihenfolge

1. **Ein Solo-Rad, das man normal fahren kann:** Front + Sitzmodul + Heck.
2. **Zwei Solo-Räder zum Vierrad koppeln.** Deshalb muss schon das Sitzmodul des Solo-Rads die Vierrad-Lasten tragen.
3. Tandem, Tridem und Lastenrad kommen später. Der Flansch ist trotzdem schon für sie ausgelegt (E13),
   weil er sich nachträglich nicht verstärken lässt.

![Solo-Rad v0.2](../solorad-v0.2.png)

Modelle: [cad/frontmodul.py](../../cad/frontmodul.py), [cad/sitzmodul.py](../../cad/sitzmodul.py),
[cad/heckmodul.py](../../cad/heckmodul.py), zusammengesetzt und geprüft in [cad/solorad.py](../../cad/solorad.py).

## Bauweise (v0.2, E14)

Rohrrahmen aus runden Edelstahl-Standardrohren nach EN 10220, wie ein Fahrradrahmen. Bleche nur für die
Modulflansche und die Ausfallplatten.

| Teil | Rohr | Wozu |
|---|---|---|
| Ober- und Unterrohr (Gurte), Front und Sitzmodul | 42,4 × 3,2 | tragen die Biegung über die Flansche; die Wand ist dicker, weil die Naht am Flansch auf Dauer hält |
| Sattelrohr | 42,4 × 2,0 | vom Tretlager nach oben, Sattelstütze über Reduzierhülse |
| Steuerrohr | 42,4 × 5,0, innen auf 34,0 | 1 1/8 Zoll gerade, Steuersatz EC34 |
| Tretlagergehäuse | 60,3 × 2,9 | tauschbarer Einsatz, z. B. Exzenter mit BSA-Gewinde |
| Diagonalen im Sitzmodul | 26,9 × 2,0 | machen aus dem Rechteck zwei Dreiecke |
| Hinterbaustreben | 26,9 × 2,6 | je Seite oben und unten, am Ende geschlitzt für die Ausfallplatte |
| Strebenbrücke | 26,9 × 2,0 | verbindet die oberen Streben |

Rohre treffen sich ausgeklinkt (Fischmaul). Am Flansch enden sie gerade abgesägt.

## Geometrie (STARTWERTE)

| Maß | Wert | Bemerkung |
|---|---|---|
| Laufräder | 20 Zoll (ETRTO 406), Reifen bis ca. 2,15 Zoll | NORM 5, noch OFFEN (Issue #10) |
| Radstand | 1500 mm | Front 450 + Sitz 600 + Heck 450 |
| Flanschmitte über Boden | 345 mm | folgt aus der Kettenführung, s. u. |
| Tretlagerhöhe | 290 mm | Unterrohr läuft ins Tretlagergehäuse; 120 mm Bodenfreiheit am Pedal bei 170-mm-Kurbeln |
| Lenkwinkel | 70° | Gabel 20 Zoll, Einbauhöhe 340 mm, Vorlauf 40 mm; Issue #4 |
| Sitzwinkel | 73° | Achse durch Tretlagermitte |
| Steuerrohr oben | 686 mm über Boden | |
| Sattelrohr | endet 403 mm über Tretlagermitte | Sattelstütze 27,2 × 580 (Faltrad-Länge) |
| Einbaubreite hinten | 135 mm, Nabenmotor | Ausfallenden angeschraubt, Achsschlitz nach unten |
| Antrieb | Kettenblatt 44 Z., Kettenlinie 47,5 mm, Schaltwerk, Ritzel 11 bis 32 Z. | |

## Warum die Flanschmitte 345 mm über dem Boden liegt

Die Kette muss am Flansch zwischen Sitzmodul und Heck vorbei. Der Flansch ist 110 mm breit, die Kettenlinie
liegt bei 47,5 mm, also **innerhalb** der Flanschbreite. Frei ist nur die **Taille** des Flanschs (60 mm breit)
und der Raum unterhalb des Flanschs.

- Der obere Kettenstrang läuft durch die Taille, der untere über das Schaltwerk tief unter dem Flansch durch.
- Am Heck liegen die Streben seitlich außerhalb der Kette (Strebe innen ab 58 mm, Kette bis ca. 52 mm).

`cad/solorad.py` prüft das: Kette mit 11, 28 und 32 Zähnen hinten und beide Laufräder schneiden den Rahmen nirgends.

**Vorschlag für die Norm:** Die Taille wird Freihaltezone für die Kette. Ohne Schaltwerk (Single-Speed, Nabenschaltung)
braucht es einen Kettenspanner, der den unteren Strang unter dem Flansch hält.

## Belastung

Aus [modulflansch.md](modulflansch.md), Ausnutzung der Schweißnaht Rohr/Flansch gegen Dauerfestigkeit:

| Fall | Ausnutzung |
|---|---|
| Solo | 23 % |
| Vierrad-Strang geradeaus | 33 % |
| Vierrad-Strang, kurvenäußerer Strang, 0,3 g Querbeschleunigung | **88 %** (Heck: 92 %) |

Als Solo-Rad allein wären die Rohre stark überdimensioniert. Gekoppelt bekommt aber der kurvenäußere Strang über die
Querträger bis zu 1270 N zusätzlich, abwechselnd in Links- und Rechtskurven. Deshalb 42,4 × 3,2 an den Flanschen.

**Noch nicht nachgewiesen: Torsion im Sitzmodul beim Vierrad.** Der starre vordere Querträger leitet das Kippmoment
des Strangs (rund 440 Nm bei 0,3 g) ins Sitzmodul. Im Kasten v0.1 trugen das die Seitenbleche, im Rohrfachwerk tragen es
die Gurtrohre auf Torsion. Grob überschlagen gibt das an den ausgeklinkten Knoten Schubspannungen, die auf Dauer zu hoch
sein könnten. Vorschlag für Issue #3: Die Querträger am Knoten Tretlager/Sattelrohr anschließen, also dort, wo das
Fahrergewicht sitzt. Dann ist der Torsionsweg kurz.

## Gewicht

| Modul | v0.1 (Seitenbleche) | **v0.2 (Rohrrahmen)** |
|---|---|---|
| Front | 5,7 kg | **3,8 kg** |
| Sitzmodul | 9,5 kg | **7,3 kg** |
| Heck | 8,5 kg | **5,9 kg** |
| **Rahmen gesamt** | 23,7 kg | **17,0 kg** |

Duplex, ohne Schrauben, Gabel und Anbauteile. Davon: Rohre 10,3 kg, Flansche 5,2 kg, Ausfallplatten und -enden 1,3 kg.

**Das Ziel 4 bis 6 kg pro Strang (bis 8 kg akzeptiert) ist weiter verfehlt, jetzt etwa um den Faktor 2 bis 3.**
Mit Gabel, Laufrädern, Nabenmotor, Akku und Anbauteilen läge das Rad bei rund 33 kg.

Die nächsten Hebel:

1. **Flansche** (5,2 kg, fast ein Drittel): Kontur weiter ausschneiden, Material nur um Schrauben, Stifte und Rohre.
2. **Lastannahme**: ± 0,5 g Dauerlast durch gemessene Lastkollektive ersetzen. Dann könnten die Gurte zurück auf 42,4 × 2.
   Das ist vermutlich die größte Reserve (rund 1,5 kg).
3. Sitzmodul kürzer als 600 mm, wenn die Sitzposition das zulässt.
4. Grundsätzlich: Jede Trennstelle kostet 2 Flansche, also 2 bis 3 kg.

## Noch nicht drin

- Gabel, Lenker, Vorbau, Frontträger-Aufnahme (NORM 4.5)
- Bremsaufnahme IS2000 am linken Ausfallende (Bremsscheibe läuft ca. 5 mm innen an der linken Strebe vorbei), Schaltauge rechts, Drehmomentstütze
- Seitliches Lochbild für die Querträger (Issue #3), Torsionsnachweis
- Fersen- und Kurbelfreiheit, Sitzposition mit echten Körpermaßen
- Rechnung für Steuerrohr-Knoten und Hinterbau (bisher nur die Flansche)
