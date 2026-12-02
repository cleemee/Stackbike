# Modulflansch: erste Überschlagsrechnung (Issue #1)

Stand: 2. Dezember 2026, Version 0.1.

> **Ungeprüfte erste Schätzung.** Alle Lastannahmen sind selbst gesetzt und nicht gemessen.
> Die Rechnung ist ein Überschlag mit Handformeln, keine FEM und keine Prüfung.
> Sie soll zeigen, in welcher Größenordnung der Flansch liegt und wo die Engstellen sind.
> **Nichts davon bauen und fahren.** Fachleute bitte gegenrechnen und in Issue #1 widersprechen.

Die Rechnung steht als Skript in [modulflansch.py](modulflansch.py) und läuft mit
`python3 docs/berechnung/modulflansch.py` (nur Standardbibliothek). Alle Zahlen hier kommen aus diesem Skript.
Wer eine Annahme ändert, ändert sie im Skript und lässt es neu laufen.

## Ergebnis in Kürze

| Größe | Vorschlag (STARTWERT v0.2) | Bisher |
|---|---|---|
| Flanschplatte | 110 × 220 × 8 mm, Duplex 1.4462, mit Taille 60 mm breit | 150 bis 200 mm hoch, OFFEN |
| Schrauben | 4 × M8 ISO 4762, A4-80, mit Scheibe und Mutter | M8 oder M10 |
| Lochbild Schrauben | Rechteck 80 × 180 mm, also (±40, ±90) um die Flanschmitte | OFFEN |
| Durchgangsloch | Ø 9,0 mm (ISO 273, mittel) | OFFEN |
| Anzugsmoment | 24 Nm mit Montagepaste (μ ≈ 0,12); trocken nie | OFFEN |
| Passstifte | 2 × Ø 8 m6 (ISO 2338 A1) bei (0, ±40) | Durchmesser OFFEN |
| Kabeldurchführung | Ø 25 in Flanschmitte | neu |
| Flanschmitte über Boden | 330 mm | neu |
| Auslegungsfall Dauer | Tandem und Lastenrad mit Standardrohr, Ausnutzung ca. 80 % | Tridem |
| Tridem | nur mit Sitzmodulen aus 42,4 × 3,2 und gestrahlten Flanschflächen | |

Die Tridem-Frage ist eine Entscheidung und liegt bei der Projektleitung (siehe unten, "Offene Entscheidung").

## 1. Lastannahmen

Gerechnet wird ein ebenes Modell: Fahrrad als Balken auf zwei Rädern, Fahrer und Ladung als Punktmassen.
Am Flansch interessieren Biegemoment um die Querachse, Querkraft, Torsion und Seitenbiegung.

**Geometrie (STARTWERTE):** Vorderachse bis erster Flansch 550 mm, Sitzmodul 600 mm, Lademodul 800 mm,
letzter Flansch bis Hinterachse 450 mm. Flanschmitte 330 mm über Boden.

**Massen:** Fahrer 100 kg (wie ISO 4210), Schwerpunkt 1,0 m hoch, in Sitzmodulmitte.
Lastenrad mit 100 kg Ladung. 20 kg Gepäck am Heck in jeder Konfiguration. Vierrad-Strang mit 50 kg
(halbe Ladung zwischen den Hinterrädern). Eigengewicht der Module 4 bis 9 kg.

**Lastfälle:**

| Lastfall | Annahme | Prüfung |
|---|---|---|
| D: Dauer | senkrecht 1,0 g ± 0,5 g, unbegrenzt viele Lastwechsel | Dauerfestigkeit der Naht, kein Klaffen, kein Rutschen |
| B: Bordstein | 3 g senkrecht, einmalig | kein Fließen von Rohr, Blech und Schraube |
| V: Vollbremsung | 0,7 g, nur Vorderradbremse, dazu 1 g | Moment am Flansch |
| T: Torsion | ± 150 Nm im Betrieb (Pedalkraft), 600 Nm extrem | Rutschen, Stifte |
| S: Seitenbiegung | 800 Nm extrem (Seitenkraft Vierrad in der Kurve) | Schraube |

Die Dauerlast ± 0,5 g ist die wichtigste und unsicherste Annahme. Sie folgt E4 (Spannungen unter der
Dauerfestigkeit). Gemessene Lastkollektive von Lastenrädern würden hier am meisten bringen.

## 2. Schnittlasten

Moment in Nm bei 1 g, Bordstein 3 g und Vollbremsung, dazu die Spannungsschwingbreite an der Naht Rohr/Flansch
und die Ausnutzung gegen die zulässige Schwingbreite (21,8 MPa, siehe Abschnitt 4).

| Konfiguration | Flansch bei x | M 1 g | M 3 g | M Bremse | Δσ Naht | Ausnutzung |
|---|---|---|---|---|---|---|
| Solo | 550 | 278 | 833 | 243 | 5,7 | 26 % |
| Solo | 1150 | 257 | 771 | 69 | 5,3 | 24 % |
| Lastenrad | 1350 | 872 | 2617 | 846 | 18,1 | **83 %** |
| Tandem | 1150 | 828 | 2483 | 607 | 17,1 | **78 %** |
| Tridem | 1150 | 1405 | 4216 | 1065 | 29,1 | **133 %** |
| Tridem | 1750 | 1372 | 4115 | 1045 | 28,4 | **130 %** |
| Vierrad-Strang | 1150 | 363 | 1088 | 173 | 7,5 | 34 % |

Die vollständige Tabelle mit allen Flanschen gibt das Skript aus. Das Tridem hat in der Mitte fast
das doppelte Moment eines Tandems, weil drei Fahrer auf einem langen Balken sitzen.

## 3. Schrauben

M8 A4-80, Anziehen mit Drehmomentschlüssel (Anziehfaktor 1,6), Montagepaste im Gewinde und unter dem Kopf:

- Montagevorspannkraft höchstens 17,5 kN bei **24 Nm**
- Mindestvorspannkraft nach Setzen 8,9 kN
- Streckgrenzkraft 22,0 kN

| Prüfung | Ohne Tridem | Mit Tridem |
|---|---|---|
| Kein Klaffen bei Dauerlast (Restklemmkraft) | 6,0 kN, hält | 4,2 kN, hält |
| Kein Rutschen der Fuge (μ = 0,2, blank) | 0,80 ≤ 1,19 kN, hält | 0,98 > 0,83 kN, **rutscht** |
| Schraubenausschlag σ_a | 3 MPa | 5 MPa |
| Extrem: Bordstein + Seitenbiegung, Eckschraube inkl. 20 % Abstützkraft | | 17,7 kN, 81 % von F_0,2 |

**M8 reicht**, M10 ist nicht nötig. M8 steht schon in der Norm (Abschnitt 5) und passt aufs Multitool.
Beim Tridem rutscht die Fuge im Betrieb. Abhilfe: Flanschflächen gestrahlt (μ ≈ 0,35 bis 0,5), dann hält sie.

Passstifte Ø 8: Im Extremfall 9,9 kN je Stift, Scherspannung 197 MPa bei einer Scherfestigkeit von rund
300 MPa (A1). Ausreichend, aber nicht üppig. Ø 10 wäre eine Option, falls Prüfer das verlangen.

Verschraubung: ISO 4762 M8 × 30 A4-80, 2 Scheiben ISO 7089 8 A4, Mutter ISO 4032 M8 A4-80.
Klemmlänge 2 × 8 mm + 2 Scheiben. Keine Gewinde im Flansch (NORM 4.3).

## 4. Ermüdung der Schweißnaht Rohr/Flansch

Das ist die eigentliche Engstelle, nicht die Schraube.

- Kerbfall nach EN 1993-1-9, Tabelle 8.6: Rundhohlprofil mit Kehlnaht an Zwischenplatte, t ≤ 8 mm: **Δσ_C = 40 MPa**
- Dauerfestigkeit bei konstanter Amplitude Δσ_D = 0,737 × 40 = 29,5 MPa
- Teilsicherheit γ_Mf = 1,35 (sicherheitsrelevant, Bruch nicht rechtzeitig erkennbar)
- **zulässige Schwingbreite 21,8 MPa**
- Nach NORM 6 hängt das kaum von der Stahlsorte ab. Lean-Duplex hilft hier nicht.

Querschnitt am Flansch: 2 Rohre 42,4 × 2 übereinander bei z = ± 75 mm, dazu 2 Seitenbleche 3 mm, die mit an
den Flansch geschweißt sind: W = 48 300 mm³.

Was der Kasten fürs Tridem bräuchte (W ≥ 64 400 mm³):

| Rohr | Rohrabstand | Flanschhöhe |
|---|---|---|
| 42,4 × 2,0 | ± 95 mm | ca. 260 mm |
| **42,4 × 3,2** | **± 75 mm** | **220 mm, also der vorgeschlagene Flansch** |
| 48,3 × 2,6 | ± 85 mm | ca. 245 mm |

Mit 200 mm Flanschhöhe (Rohre bei ± 65) lägen Lastenrad und Tandem bei 103 % und 98 %. Deshalb der Vorschlag 220 mm.

## 5. Blechstärke

T-Stummel-Modell nach EN 1993-1-8, Versagensmodus 1, Abstand Schraube bis Nahtfuß m = 18,5 mm, wirksame Länge 50 mm:

| Blech | Tragfähigkeit | Ausnutzung im Extremfall |
|---|---|---|
| 5 mm | 28,2 kN | 63 % |
| **8 mm** | 72,3 kN | 24 % |

5 mm würde für die Festigkeit reichen. **8 mm** werden trotzdem vorgeschlagen, weil der Flansch steif bleiben muss,
damit die Fuge nicht klafft und die Naht keine Zusatzbiegung bekommt, und weil beim Schweißen weniger Verzug entsteht.
Das kostet Gewicht (siehe Abschnitt 7).

## 6. Lochbild und Toleranzen

Ansicht auf die Trennfuge, Mitte des Flanschs = (0, 0), y quer, z nach oben:

| Element | Lage | Maß | Toleranz |
|---|---|---|---|
| Außenkontur | | 110 × 220, Ecken R 8 | ± 0,5 |
| Taille | z = −55 … +55 | 60 breit | ± 0,5 |
| 4 Schraubenlöcher | (±40, ±90) | Ø 9,0 | Position Ø 0,4 |
| Passstift-Bohrung | (0, +40) | Ø 8 H7 | Position Ø 0,05 zur Lehre |
| Passstift: Flansch **hinten** am Modul | (0, −40) | Ø 8 H7, Stift eingepresst, 7 mm überstehend | |
| Passstift: Flansch **vorn** am Modul | (0, −40) | Langloch 8 H7 × 10, in z-Richtung | |
| Kabeldurchführung | (0, 0) | Ø 25 | ± 0,5 |
| Ebenheit Trennfläche | | | 0,1 mm |
| Rechtwinkligkeit zur Modulachse | | | 0,2 mm über 220 mm |

Regel für die Stifte: Jeder Flansch, der in Fahrtrichtung nach hinten zeigt, trägt die Stifte. Jeder Flansch,
der nach vorn zeigt, hat Bohrung und Langloch. So passt jedes Modul an jedes.

**Freihaltezonen** (gelten für jedes Modul, egal welches Rohr dahinter steckt):

- um jede Schraube Ø 20 mm frei, und hinter dem Flansch ein Zylinder Ø 20 × 120 mm für Schlüssel und Inbus
- um jede Stiftbohrung Ø 14 mm frei
- Schweißnähte und Rohre nur innerhalb der Kontur, Abstand zur Außenkante mindestens 10 mm

**Fertigung:** Laser schneidet Ø 9 genau genug. Die Stiftbohrungen werden mit Ø 7,6 vorgelasert und erst
**nach dem Schweißen** mit einer gemeinsamen Bohrlehre auf Ø 8 H7 gerieben. Sonst passt nach dem Verzug nichts mehr.
Die Trennfläche nach dem Schweißen prüfen und bei Bedarf planschleifen. Eine Lehre für Selbstbauer gehört in den Bausatz.

## 7. Was dabei herauskommt, und was nicht passt

- Das parametrische Modell [cad/sitzmodul.py](../../cad/sitzmodul.py) wiegt mit diesen Werten **rund 9,5 kg** (Sitzmodul allein,
  Duplex, ohne Schrauben). Davon Flansche 2,2 kg, Seitenbleche 4,0 kg, Rohre 2,8 kg.
  **Das Gewichtsziel 4 bis 6 kg pro Strang (NORM 6) ist damit klar verfehlt.**
  Hebel: größere Fenster in den Seitenblechen, Seitenbleche nur nahe den Flanschen, Flansch 5 mm statt 8 mm.
  Jeder Hebel kostet Steifigkeit oder Dauerfestigkeit und muss nachgerechnet werden.
- Das Tridem passt nicht in denselben Kasten wie Solo und Tandem.

## 8. Offene Entscheidung

**Wie hoch wird der Flansch, und gehört das Tridem dazu?** Vorgeschlagen ist 220 mm; das Tridem bekommt
dickwandige Sitzmodule (42,4 × 3,2), aber denselben Flansch. Alternativen: 200 mm ohne Tridem, oder 260 mm
mit Tridem aus Standardrohr (dann wird auch jedes Solo-Rad größer und schwerer).

## 9. Was noch fehlt

- FEM des Flanschs mit Naht (Kerbspannungen, Abstützkräfte, Klaffen)
- gemessene Lastkollektive statt ± 0,5 g
- Prüfung gegen DIN 79010 / EN 17860 (Lastenrad) und ISO 4210
- Reibwert der Trennfuge Edelstahl/Edelstahl messen
- Seitliches Lochbild (Issue #3) und Querträgerlasten im Vierrad
- Fahrversuch, Bauteilversuch auf dem Prüfstand
