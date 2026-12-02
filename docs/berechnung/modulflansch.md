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
| Flanschmitte über Boden | 345 mm (Kette läuft durch die Taille) | neu |
| Auslegungsfall Dauer | Vierrad in der Kurve (87 %), Tandem und Lastenrad (ca. 75 %) mit Standardrohr | Tridem |
| Gurtrohre am Flansch | 42,4 × 3,2, Rohrrahmen ohne Seitenbleche (v0.2, E14) | |
| Tridem | nur mit Sitzmodulen aus 48,3 × 4,0 und gestrahlten Flanschflächen | |

Die Tridem-Frage ist entschieden, siehe Abschnitt 8 und E13.

## 1. Lastannahmen

Gerechnet wird ein ebenes Modell: Fahrrad als Balken auf zwei Rädern, Fahrer und Ladung als Punktmassen.
Am Flansch interessieren Biegemoment um die Querachse, Querkraft, Torsion und Seitenbiegung.

**Geometrie (STARTWERTE):** Vorderachse bis erster Flansch 450 mm, Sitzmodul 600 mm, Lademodul 800 mm,
letzter Flansch bis Hinterachse 450 mm. Flanschmitte 345 mm über Boden (siehe [solorad-geometrie.md](solorad-geometrie.md)).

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
| Solo | 450 | 242 | 727 | 157 | 5,0 | 23 % |
| Solo | 1050 | 242 | 726 | 36 | 5,0 | 23 % |
| Vierrad-Strang, geradeaus | 1050 | 345 | 1035 | 128 | 7,1 | 33 % |
| **Vierrad-Strang, kurvenäußerer, 0,3 g** | 1050 | | | | | **87 %** |
| Lastenrad | 1250 | 828 | 2484 | 765 | 17,1 | 79 % |
| Tandem | 1050 | 778 | 2333 | 509 | 16,1 | 74 % |
| Tridem | 1050 | 1314 | 3941 | 900 | 27,2 | 125 % |

Beim Vierrad kommt in der Kurve zusätzliche Last über die Querträger in den kurvenäußeren Strang
(Radlastverlagerung, 0,3 g, Schwerpunkt 0,8 m, Spur 0,7 m: 1270 N). Links- und Rechtskurven wechseln sich ab,
die Schwingbreite ist deshalb doppelt so groß. **Damit ist das Vierrad, nicht das Tandem, der bemessende Fall
für das Sitzmodul mit Standardrohr.** Werte für Schwerpunkt und Kurvenbeschleunigung kommen später aus Issue #5.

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

Querschnitt am Flansch (Rohrrahmen v0.2, E14): 2 Rohre **42,4 × 3,2** übereinander bei z = ± 75 mm, keine
Seitenbleche: W = 47 700 mm³. (v0.1 hatte 42,4 × 2 plus 2 Seitenbleche 3 mm mit fast demselben W, war aber schwerer.)
Am Heck tragen 4 Streben 26,9 × 2,6 (z = +60 und −75): W = 45 400 mm³, Ausnutzung im Vierrad 92 %.

Was das Tridem in der Mitte bräuchte (W ≥ 60 200 mm³):

| Rohr | Rohrabstand | Flanschhöhe |
|---|---|---|
| 42,4 × 3,2 | ± 95 mm | ca. 260 mm |
| 48,3 × 3,2 | ± 85 mm | ca. 245 mm |
| **48,3 × 4,0** | **± 75 mm** | **220 mm, also der beschlossene Flansch** |

Mit 200 mm Flanschhöhe (Rohre bei ± 65) lägen Lastenrad und Tandem bei rund 100 %, das Vierrad in der Kurve darüber. Deshalb 220 mm.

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

- Als Rohrrahmen (v0.2) wiegt das Sitzmodul **7,3 kg**, der ganze Solo-Rahmen **17,0 kg**
  (v0.1 mit Seitenblechen: 9,5 und 23,7 kg). Details in [solorad-geometrie.md](solorad-geometrie.md).
  **Das Gewichtsziel 4 bis 6 kg pro Strang (NORM 6) ist weiter klar verfehlt.** Allein die 4 Flansche wiegen 5,2 kg.
- Das Tridem braucht in der Mitte dickere Rohre als Solo und Tandem.
- Torsion im Sitzmodul beim Vierrad (starrer Querträger) ist im Rohrfachwerk noch nicht nachgewiesen, siehe solorad-geometrie.md.

## 8. Entscheidung

Entschieden am 2. Dezember 2026 ([E13](../../ENTSCHEIDUNGEN.md)): **Flansch 220 mm**, das Tridem bekommt dickwandige
Sitzmodule und gestrahlte Flanschflächen, aber denselben Flansch. Mit dem Rohrrahmen (E14) heißt das 48,3 × 4,0.

## 9. Was noch fehlt

- FEM des Flanschs mit Naht (Kerbspannungen, Abstützkräfte, Klaffen)
- gemessene Lastkollektive statt ± 0,5 g
- Prüfung gegen DIN 79010 / EN 17860 (Lastenrad) und ISO 4210
- Reibwert der Trennfuge Edelstahl/Edelstahl messen
- Seitliches Lochbild (Issue #3) und Querträgerlasten im Vierrad
- Fahrversuch, Bauteilversuch auf dem Prüfstand
