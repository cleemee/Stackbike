# Stackbike-Norm v0.1

Stand: 2. Dezember 2026. Konzeptstand, nichts berechnet oder geprüft.

## 0. Wie dieses Dokument zu lesen ist

| Wort | Bedeutung |
|---|---|
| **FEST** | Entschieden. Änderungen nur mit Begründung in [ENTSCHEIDUNGEN.md](ENTSCHEIDUNGEN.md). |
| **STARTWERT** | Geschätzt, um anfangen zu können. Muss durch Rechnung oder Versuch bestätigt oder ersetzt werden. |
| **OFFEN** | Noch nicht entschieden. Es gibt dazu einen Eintrag in [ISSUES.md](ISSUES.md). |

## 1. Grundprinzip

**FEST:** Genormt werden die Schnittstellen, nicht das Material dazwischen.

Wer Flansch, Lochbilder und Raster einhält, baut ein kompatibles Modul. Welches Rohr dahinter steckt, entscheidet, wer baut. So bleibt der Rahmen überall auf der Welt herstellbar, auch dort, wo es andere Rohrmaße gibt.

## 2. Module

### 2.1 Standardmodule

| Modul | Enthält | Schnittstellen |
|---|---|---|
| **Front** | Steuerrohr, Gabel, Vorderrad, Lenker | 1 Modulflansch hinten, Frontträger-Aufnahme am Steuerrohr |
| **Sitzmodul** | Sattelrohr, Tretlager, Akkuplatz | 2 Modulflansche (vorn, hinten), seitliches Lochbild beidseitig |
| **Heck** | Ausfallenden, Hinterrad, Bremsaufnahme | 1 Modulflansch vorn |
| **Lademodul** | Ladefläche zwischen Front und Sitzmodul | 2 Modulflansche |

Das Sitzmodul ist der Kern. Es trägt alle Schnittstellen und ist das Teil, das gestapelt wird.

### 2.2 Zusatzteile fürs Vierrad

| Teil | Aufgabe | Sitzt an |
|---|---|---|
| **Querträger starr** | Hält Spur und Abstand der beiden Stränge | seitliches Lochbild der Sitzmodule, vorn |
| **Querträger mit Drehgelenk** | Lässt die Stränge um die Längsachse gegeneinander pendeln | seitliches Lochbild der Sitzmodule, hinten |
| **Spurstange** | Koppelt die beiden Lenkungen | beide Fronten, ohne Werkzeug aushängbar |
| **Frontkorbträger** | Trägt einen Korb über den Vorderrädern; kann den starren Querträger ersetzen | Frontträger-Aufnahme beider Steuerrohre |

## 3. Konfigurationen

| Fahrzeug | Aufbau |
|---|---|
| Solo | Front + Sitz + Heck |
| Lastenrad | Front + Lademodul + Sitz + Heck |
| Tandem, Tridem | Front + 2 oder 3 Sitz + Heck |
| Vierrad (zwei Fahrer nebeneinander) | 2 × (Front + Sitz + Heck) + Querträger + Spurstange |

**FEST:** Das Vierrad ist die bevorzugte Mehrpersonen-Variante. Jeder Fahrer hat sein eigenes Hinterrad und seine eigene Kette, durch keine Schnittstelle muss ein Antrieb laufen.

Zum Tandem siehe Issue "Antrieb durch mehrere Sitzmodule".

## 4. Schnittstellen

### 4.1 Modulflansch

Verbindet Front, Sitzmodul, Lademodul und Heck.

- **FEST:** Senkrechte, ebene Platte. Jedes Rohr endet gerade abgesägt an einer Flanschplatte. Über die Schnittstelle hinweg werden Rohre nie aufeinander geschweißt. Innerhalb eines Moduls sind ausgeklinkte Rohrverbindungen wie beim Fahrradrahmen erlaubt (E14).
- **FEST:** 4 Schrauben möglichst weit außen, dazu 2 Passstifte für die Lage.
- **FEST (E13):** Flanschhöhe 220 mm. Ausgelegt bis Tandem und Lastenrad mit Standardrohr; Tridem mit gestrahlten Flanschflächen; es erreicht die Reserve aus E15 nicht (91 % statt höchstens 70 %). (Ersetzt den Startwert 150 bis 200 mm.)
- **STARTWERT v0.2, Vorschlag aus der Überschlagsrechnung** ([docs/berechnung/modulflansch.md](docs/berechnung/modulflansch.md), ungeprüft):
  - Flanschplatte 110 × 220 × 8 mm, Duplex 1.4462, Taille 60 mm breit zwischen z = −55 und +55
  - 4 × M8 A4-80 (ISO 4762, Scheibe, Mutter) bei (±40, ±90) mm um die Flanschmitte, Durchgangsloch Ø 9, 24 Nm mit Montagepaste
  - 2 Passstifte Ø 8 m6 bei (0, ±40). Nach hinten zeigende Flansche tragen die Stifte, nach vorn zeigende haben Bohrung (oben) und Langloch (unten)
  - Kabeldurchführung Ø 25 in der Mitte, Flanschmitte 345 mm über Boden
  - Freihaltezone Kette: In der Taille (|y| = 30 bis 55, z = −45 bis +33) hat kein Modul Material, dort läuft der obere Kettenstrang durch ([solorad-geometrie.md](docs/berechnung/solorad-geometrie.md))
  - Ein Flansch darf außerhalb der Normkontur größer sein (z. B. Heck), die Normkontur selbst bleibt eben und frei
  - Freihaltezonen: Ø 20 um jede Schraube plus Ø 20 × 120 mm Schlüsselraum dahinter, Ø 14 um jeden Stift
- **OFFEN:** Bestätigung der Werte oben durch FEM und Versuch.
- **FEST:** Der Flansch wird für die größte Konfiguration ausgelegt, die je gebaut werden soll. Er lässt sich nachträglich nicht verstärken.

### 4.2 Seitliches Lochbild am Sitzmodul

Tragende Anschraubpunkte links und rechts für Querträger, Ladeflächen, Sitzbank.

- **FEST:** Sitzt nur am Sitzmodul, nicht an Front oder Heck.
- **FEST:** Jeder tragende Punkt bekommt eine angegebene Maximallast.
- **OFFEN:** Lochbild mit Maßen, Schraubengröße, Maximallasten.

### 4.3 Zubehör-Raster

Für alles Leichte, das Selbstbauer anbringen wollen.

- **FEST:** M6 im Abstand von 25 mm.
- **FEST:** Das Raster sitzt auf eigenen, aufgeschweißten Lochleisten und nie im tragenden Rohr. Ein Loch im tragenden Rohr ist ein Startpunkt für Ermüdungsrisse.
- **STARTWERT:** Lochleiste aus Flachstahl 30 × 5 mm.
- **FEST:** Durchgangslöcher mit Mutter oder tauschbare Einnietmuttern, keine ins Rahmenmaterial geschnittenen Gewinde.

### 4.4 Fahrrad-Anbauteile

- **FEST:** Zusätzlich M5 im Abstand von 64 mm (Flaschenhalter-Standard) an geeigneten Stellen.

### 4.5 Frontträger-Aufnahme

- **FEST:** Rahmenfest am Steuerrohr, nicht an Gabel oder Lenker. Die Last dreht beim Lenken nicht mit.
- **FEST:** Dieselbe Aufnahme für den Solo-Frontträger und für den Korbträger des Vierrads.
- **OFFEN:** Lochbild und Maximallast.

### 4.6 Stromabgang

- **STARTWERT:** Ein abgesicherter Abgang für Zubehör, 12 V oder USB-C.
- **OFFEN:** Stecker, Absicherung, Position.

### 4.7 Zonen ohne Anbaupunkte

- **FEST:** Keine Lochleisten im Bereich von Lenkung, Bremsen und Antrieb.

## 5. Standardmaße

Gewählt ist jeweils der verbreitetste und günstigste Standard, nicht der neueste.

| Bereich | Maß | Status |
|---|---|---|
| Schrauben | M5, M6, M8, Innensechskant, Edelstahl A4 | FEST |
| Zubehör-Raster | M6 / 25 mm | FEST |
| Fahrrad-Anbauteile | M5 / 64 mm | FEST |
| Hauptrohre | rund 48,3 × 4,0 mm an den Flanschen, 42,4 × 2 Sattelrohr, 60,3 × 5 Steuerrohr, 26,9 × 2,6 Hinterbau, 26,9 × 2 Diagonalen | STARTWERT (E14, E15) |
| Lochleisten | Flachstahl 30 × 5 mm | STARTWERT |
| Bleche | 3, 5 und 8 mm | STARTWERT |
| Steuerrohr | 1 1/8 Zoll, gerade; Schalen EC49 (STARTWERT) | FEST |
| Tretlager | BSA-Gewinde, 68 mm | FEST |
| Sattelstütze | 27,2 mm | FEST |
| Achse hinten | 135 mm | FEST |
| Achse vorn | 100 mm | FEST |
| Bremse | Scheibe, IS2000-Aufnahme, 6-Loch-Scheibe | FEST |
| Laufräder | 20 Zoll (ETRTO 406) rundum | OFFEN, Alternative 26 Zoll hinten |

Ziel: Alles am Rahmen lässt sich mit einem normalen Fahrrad-Multitool lösen.

## 6. Material

- **FEST:** Rostfreier Stahl, unlackiert.
- **STARTWERT, Referenzrahmen:** Rohre aus Lean-Duplex 1.4162, Flansche und Knotenbleche aus Duplex 1.4462.
- **FEST, zulässig für Nachbau:** V4A (1.4404). Auch V2A (1.4301), dann mit mehr Wandstärke und Verbindungen, in denen kein Salzwasser stehen bleibt.
- **FEST:** Edelstahl auf Edelstahl frisst in Gewinden und Passungen. Montagepaste verwenden oder Materialpaarung wechseln.
- **FEST (E15):** Haltbarkeit geht vor Gewicht. Es gibt kein Gewichtsziel mehr; das Rahmengewicht wird nur berichtet (Solo-Rahmen v0.3: 19,4 kg). Jede Schweißnaht an einem Flansch bleibt bei höchstens 70 % ihrer zulässigen Dauerschwingbreite. Siehe [docs/haltbarkeit.md](docs/haltbarkeit.md).

Hinweise zur Auslegung:

- Die Steifigkeit ist bei jedem Stahl gleich. Höhere Festigkeit erlaubt keine beliebig dünneren Wände.
- An Schweißnähten hängt die Dauerfestigkeit kaum von der Stahlsorte ab. Dort helfen Querschnitt, saubere Nahtgeometrie und Nähte außerhalb der höchstbelasteten Zonen.
- Übergänge von dick zu dünn auslaufen lassen, keine harten Sprünge.
- Die Längsnaht geschweißter Rohre dorthin legen, wo am wenigsten Biegung anliegt.

## 7. Antrieb und Elektrik

- **FEST:** Nabenmotor im Hinterrad. Der Rahmen bleibt unabhängig vom Motorhersteller, das Tretlager bleibt BSA.
- **FEST:** Ein Mittelmotor ist nur über eine angeschraubte Aufnahmeplatte möglich.
- **FEST:** Der Akku ist nicht genormt. Er sitzt auf einer Trägerplatte am Lochraster.
- **STARTWERT:** 36 V Systemspannung.
- **FEST für v1:** Zugekaufter, geprüfter Akku. Kein selbst entwickelter Akku.
- **FEST bis zur rechtlichen Klärung:** Im gekoppelten Betrieb ist nur ein Motor aktiv. Siehe Issue "Mehrere Motoren im Verbund".

## 8. Vierrad

- **FEST:** Vorderer Querträger starr, hinterer mit Drehgelenk. Alle vier Räder bleiben am Boden, und die Verwindung kommt nicht im Rahmen an.
- **FEST:** Eine Ladefläche darf die beiden Stränge nicht starr verbinden, wenn das Drehgelenk wirken soll. Hinten hängt sie an einem Strang fest und liegt am anderen lose auf.
- **STARTWERT:** Abstand der Stränge rund 70 cm, Gesamtbreite 1,10 bis 1,20 m.
- **STARTWERT:** Frontkorb rund 110 cm breit und 40 bis 50 cm tief, über den Vorderrädern.
- **OFFEN:** Schwerpunkthöhe und Kippgrenze, Lenkgeometrie, zulässige Breite.
- Schwere Last gehört nach hinten unten zwischen die Hinterräder, leichte und sperrige in den Frontkorb.

## 9. Tauschteile

**FEST:** Alles, was verschleißt oder veraltet, ist angeschraubt: Gewindeeinsätze, Ausfallenden, Tretlagergehäuse, Bremsaufnahme, Motoraufnahme. Der Rahmen selbst trägt nur die Stackbike-Schnittstellen. Alles Zeitgebundene hängt an Adaptern.

## 10. Für spätere Versionen

- **Akku im Rahmenrohr:** Rundzellen in einem Einschub mit festen Kontakten und Messleitungen zu jedem Zellübergang, eingeschoben in ein Rahmenrohr. Nicht als lose Zellen mit Federkontakt. Das Rohr braucht eine Sollöffnung zum Abblasen. Bevorzugt LiFePO4.
- **Kettenloser Antrieb:** Tretgenerator im Sitzmodul, Motor im Heck, über die Schnittstelle nur ein Stecker. Würde das Tandem stark vereinfachen.
