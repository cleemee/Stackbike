# Solo-Rahmen klassisch v0.1: ein ganz normaler Diamantrahmen

Stand: 11. Dezember 2026.

> **Erster Entwurf, ungeprüft.** Alle Maße sind Startwerte, die Lasten sind geschätzt. Nicht bauen und fahren.

## Warum dieser Rahmen

Erst muss **ein normales Rad** gut fahren. Deshalb hier bewusst ein 0815-Rahmen: Diamantrahmen, 28 Zoll, Trekking-Geometrie,
keine Module, keine Flansche. Die Koppelbarkeit (Vierrad, Sitzmodul, Flansch aus PR #16) kommt erst, wenn dieses Rad fährt.
Geblieben ist, was das Projekt schon festgelegt hat: runde Edelstahl-Normrohre (E14), unlackiert (NORM 6) und die
Fahrrad-Standards aus NORM 5.

![Diamantrahmen v0.1](../diamantrahmen-v0.1.png)

Dateien:

| Datei | Inhalt |
|---|---|
| [cad/diamantrahmen_geometrie.py](../../cad/diamantrahmen_geometrie.py) | alle Maße und der Rohrsatz an einer Stelle |
| [cad/diamantrahmen.py](../../cad/diamantrahmen.py) | CadQuery-Modell, prüft Freigang zu Reifen und Kettenblatt, schreibt STEP und das Bild |
| [cad/export/diamantrahmen.step](../../cad/export/diamantrahmen.step) | 3D-Modell |
| [diamantrahmen.py](diamantrahmen.py) | räumliche Stabwerksrechnung (numpy) |

## Geometrie (Größe M, etwa 172 bis 185 cm)

| Maß | Wert | Bemerkung |
|---|---|---|
| Laufräder | 28 Zoll (ETRTO 622) | Reifen bis 42 mm, Freigang am Rahmen mind. 3,9 mm |
| Stack / Reach | 616 / 390 mm | aufrecht, Trekking |
| Oberrohr effektiv | 572 mm | |
| Sattelrohr | 530 mm (Mitte Tretlager bis Oberkante) | |
| Steuerrohr | 170 mm | |
| Lenkwinkel | 71° | Starrgabel 1 1/8 Zoll, Einbauhöhe 410 mm, Vorlauf 45 mm, Nachlauf 74 mm |
| Sitzwinkel | 73,5° | |
| Kettenstrebe | 460 mm | so lang, damit runde Streben neben Reifen und Kettenblatt passen |
| Tretlagerabsenkung | 70 mm | Tretlager 283 mm über Boden |
| Radstand | 1080 mm | |
| Überstandshöhe | ca. 820 mm | |
| Hinterbau | 135 mm, Schnellspanner, Ausfall senkrecht (Schlitz nach unten) | NORM 5 |
| Bremse | Scheibe, IS2000 links | NORM 5 |
| Antrieb | 1-fach, Kettenblatt bis 40 Zähne, Kettenlinie 47,5 mm; oder Nabenschaltung/Nabenmotor | siehe unten |

## Rohrsatz

Runde Edelstahlrohre nach EN 10220, Werkstoff wie NORM 6 (Referenz Lean-Duplex 1.4162, Nachbau 1.4404).

| Rohr | Maß | Bemerkung |
|---|---|---|
| Steuerrohr | 48,3 × 4,0 | Enden innen auf 44,0 für Steuersatz EC44/28,6 |
| Oberrohr | 33,7 × 2,6 | |
| Unterrohr | 42,4 × 2,6 | Wand 2,6 statt 2,0 wegen der ISO-Horizontalprüfung am Steuerrohr |
| Sattelrohr | 42,4 × 2,0 | ungeschlitzt. Oben steckt eine Hülse 38,4/27,2 × 140 aus Rundstab, sie steht 25 mm über und ist nur dort geschlitzt. Der Schlitz im Rahmen, an dem viele Stahlrahmen reißen, entfällt |
| Tretlagergehäuse | 48,3 × 8,0, nahtlos | 68 mm lang, BSA-Gewinde innen geschnitten |
| Kettenstreben | 21,3 × 2,6 | gerade, am Tretlager 22 mm aus der Mitte |
| Sitzstreben | 21,3 × 2,0 | |
| Strebenbrücken | 17,2 × 2,0 | oben über dem Reifen, unten vor dem Reifen; Schutzblechbefestigung |
| Ausfallplatten | Blech 8 mm, Duplex 1.4462, Laser | Strebenenden geschlitzt, Platte steckt darin |

Gewicht im Modell: **ca. 7,7 kg** (ohne Gabel, Sockel und Kleinteile). Ein Stahl-Trekkingrahmen aus CrMo wiegt etwa 2,5 bis 3 kg.
Der Unterschied kommt von den Normrohren: Sie haben überall die volle Wand, Fahrradrohre sind konifiziert und dünner.

### Warum Kettenblatt höchstens 40 Zähne

Runde Kettenstreben müssen am Tretlager zwischen Reifen und Kettenblatt durch. Mit 21,3 mm Rohr, 460 mm Strebenlänge,
42-mm-Reifen und 40er-Blatt bleiben auf beiden Seiten nur etwa 4 mm (das CAD-Skript prüft das). Ein Dreifach-Kettenblatt
(48 Zähne) passt nicht, ein 47-mm-Reifen nur mit 1 mm Luft. Fahrradrahmen lösen das mit gequetschten oder gebogenen
Kettenstreben oder mit einem Blech-Joch am Tretlager. Das wäre der nächste Schritt, wenn breitere Reifen gewünscht sind.

### Abweichung von der bisherigen Regel "keine Gewinde im Rahmen"

Das Tretlagergehäuse hat ein BSA-Gewinde, wie jeder normale Rahmen. Es trägt keine Rahmenlast. Wenn es verschlissen ist,
kann man auf ein Tretlager mit Presshülse im glatt ausgedrehten Gehäuse ausweichen. Der Exzenter aus v0.3 bleibt möglich,
braucht aber ein größeres Gehäuse (60,3 × 2,9).

## Festigkeit

Räumliches Stabwerk, alle Rohre als Balken, Gabel und Achsen vereinfacht. Ausgewertet wird die **Nennspannung am Rohrende**,
also dort, wo die Schweißnaht sitzt. Lager wie am Prüfstand: Hinterachse eingespannt, Vorderachse auf einer Rolle.

### Lastannahmen

| Fall | Dauerlast (soll ewig halten) | ISO 4210-6 Prüfung City/Trekking (Werte vor dem Versuch gegen die Norm prüfen) |
|---|---|---|
| Sitzen | Sattel 650 N, Lenker 250 N, ± 0,5 g (Schwingbreite = 1 g) | 1200 N senkrecht auf die Sattelstütze, 50 000 Lastwechsel |
| Treten | 700 N am vorderen Pedal, links und rechts im Wechsel, Kette hält dagegen | 1000 N, 100 000 Lastwechsel |
| Längs | ± 200 N an der Vorderachse (Schlaglöcher, Bremsen) | ± 450 N, 100 000 Lastwechsel |

Naht: Kerbfall 40 wie beim Modulflansch, γ_Mf = 1,35. Für Rohrknoten aus gleich dicken Rohren nennt EN 1993-1-9 einen
ähnlichen Wert (45), das ist also nicht übertrieben streng.

### Ergebnis

`python3 docs/berechnung/diamantrahmen.py`:

| Knoten | Δσ Dauer | Anteil an der E15-Grenze (15,3 MPa) | ISO-Prüfung |
|---|---|---|---|
| Sitzstrebe am Ausfallende | 63 MPa | 412 % | 46 % |
| Sattelrohr am Tretlager | 63 MPa | 412 % | 80 % |
| Kettenstrebe am Ausfallende | 59 MPa | 383 % | 35 % |
| Kettenstrebe am Tretlager | 58 MPa | 382 % | 54 % |
| Oberrohr am Sattelrohr | 54 MPa | 350 % | 47 % |
| Unterrohr am Steuerrohr | 51 MPa | 336 % | **97 %** |
| Oberrohr am Steuerrohr | 53 MPa | 345 % | 81 % |

**Die ISO-Prüflasten hält der Rahmen rechnerisch an jeder Naht** (höchstens 97 % am Unterrohr/Steuerrohr).
Er ist damit etwa so ausgelegt wie ein guter Stahlrahmen.

**Die strenge 1000-Jahre-Regel aus E15 hält er nicht.** Jede Hauptnaht liegt beim 2,5- bis 4-Fachen der Grenze
(höchstens 70 % von Δσ_D/γ_Mf). Selbst mit zahmeren Annahmen (350 N Pedalkraft, ± 100 N längs) bleibt es beim
gut 2-Fachen. Die Grenze ist für die Flanschnähte gemacht worden, bei einem normalen Diamantrahmen erreicht man sie
mit Normrohren nur mit viel dickeren Rohren. An den Kettenstreben geht das gar nicht, weil 21,3 mm schon das
Größte ist, was zwischen Reifen und Kettenblatt passt. Dafür bräuchte es ein Blech-Joch statt runder Streben.

Was das bedeutet, steht als Entscheidung im PR. Vorschlag: Für den 0815-Rahmen gilt "ISO-Prüflasten mit Reserve,
Nähte beschliffen und geprüft". Die Dauerfestigkeit für 1000 Jahre wird nicht mit geschätzten Lasten, sondern mit
**gemessenen** Lasten nachgewiesen (Dehnmessstreifen am Prototyp, haltbarkeit.md Punkt 5). Echte Fahrlasten sind
meist viel kleiner als 700 N bei jedem Tritt; erst die Messung zeigt, ob und wo verstärkt werden muss.

## Noch nicht drin

- Gabel (zugekauft, Stahl 1 1/8 Zoll, Einbauhöhe 410 mm), Steuersatz, Sockel für Flaschenhalter (M5/64), Gepäckträger und Schutzbleche
- IS2000-Aufnahme und Schaltauge an den Ausfallplatten, Zugführung
- Ablauflöcher in jedem geschlossenen Rohr (haltbarkeit.md)
- Bremslast der Scheibenbremse hinten in der Rechnung
- Schalenmodell (FEM) der Knoten; das Stabwerk kennt keine Spannungsspitzen am Nahtübergang, nur die Nennspannung
- weitere Rahmengrößen
