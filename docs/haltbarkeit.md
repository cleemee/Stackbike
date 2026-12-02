# Ein Rahmen für 1000 Jahre

Stand: 2. Dezember 2026. Ziel nach [E15](../ENTSCHEIDUNGEN.md): ein Rahmen, auf den man 1000 Jahre Garantie geben könnte.

> Niemand kann 1000 Jahre testen. Was man tun kann: den Rahmen so bauen, dass es **keinen eingebauten Grund** gibt,
> warum er je kaputtgeht, und das mit Versuchen belegen. Das heißt: keine Ermüdung, keine Korrosion,
> alles Verschleißende tauschbar, und jede Stelle prüfbar.
> Diese Liste ist ein Plan, kein Nachweis. Bisher ist nichts davon geprüft.

## 1. Ermüdung: unterhalb der Dauerfestigkeit bleiben

Stahl ermüdet unterhalb einer bestimmten Spannungsschwingbreite nicht, egal wie viele Lastwechsel kommen (E4).
In 1000 Jahren fährt ein Rad grob 10⁹ bis 10¹⁰ Lastwechsel. Nur ein Rahmen, der überall unter dieser Grenze bleibt, überlebt das.

| Stelle | Stand | Status |
|---|---|---|
| Naht Rohr/Flansch, Sitzmodul und Front | 64 % im Vierrad, 58 % Lastenrad, 17 % Solo | **erfüllt** (Ziel ≤ 70 %) |
| Naht Strebe/Flansch, Heck | 69 % im Vierrad | **erfüllt** |
| Naht Rohr/Flansch beim Tridem | 91 % | dauerfest, aber ohne Reserve |
| Flanschschrauben M8 | Ausschlag 3 bis 5 MPa, kein Klaffen | **erfüllt** |
| Ausgeklinkte Knoten im Sitzmodul (Torsion im Vierrad) | nicht gerechnet | **offen**, Vorschlag: Querträger am Tretlagerknoten (Issue #3) |
| Steuerrohrknoten, Hinterbau, Ausfallplatten | nicht gerechnet | **offen** |
| Lastannahme ± 0,5 g Dauer | geschätzt | **offen**: Lasten am echten Rad messen (Dehnmessstreifen), daraus ein Kollektiv |

**Achtung bei sehr vielen Lastwechseln:** Bei geschweißten Stählen sinkt die Dauerfestigkeit oberhalb von 10⁸ Lastwechseln
noch etwas weiter (Gigacycle-Bereich). Die Grenze von 70 % ist auch dafür gedacht.

Was die Dauerfestigkeit an Schweißnähten verbessert (unabhängig von der Stahlsorte, NORM 6):

- Nähte mit sauberem Übergang, Nahtübergang beschleifen oder mit WIG nachglätten (TIG dressing). Das kann den Kerbfall deutlich anheben.
- Keine Nahtenden, Zündstellen oder Spritzer in hochbelasteten Zonen.
- Jede Naht prüfen: Sichtprüfung und Farbeindringprüfung (PT) bei jedem Rahmen.

## 2. Korrosion: kein Rost, auch nicht in Spalten

| Thema | Maßnahme |
|---|---|
| Werkstoff Bleche | Duplex 1.4462 (PREN ca. 35): auch bei Streusalz sehr beständig |
| Werkstoff Rohre | Lean-Duplex 1.4162 (PREN ca. 26) ist bei Streusalz **grenzwertig für Lochfraß**. Für 1000 Jahre besser 1.4462 auch für die Rohre, wenn bezahlbar (Issue #11) |
| Anlauffarben nach dem Schweißen | **immer** beizen und passivieren, innen und außen. Anlauffarben sind die häufigste Rostursache an Edelstahl |
| Wurzelschutz | beim Schweißen der Rohre innen mit Formiergas spülen |
| Spalte | Flanschfuge, Passstifte und Schraubenlöcher sind Spalte. Fuge plan und sauber, Montagepaste mit Korrosionsschutz, Fuge außen nicht abdichten, sondern trocknen lassen |
| Rohrinneres | jedes geschlossene Rohr bekommt an der tiefsten Stelle ein Ablaufloch, damit kein Wasser steht |
| Fremdmetall | keine Stahlbürsten oder Schleifscheiben, die vorher an Baustahl waren (Fremdrost) |
| Kontakt zu Aluminium | Teile aus Aluminium (Gabelschaft, Lenker, Akkuplatte) isolieren, sonst frisst das Aluminium |

## 3. Verschleiß: alles Verschleißende ist angeschraubt

NORM 9 sagt es schon: Der Rahmen selbst trägt nur Schnittstellen. Tauschbar sind:

| Teil | Wie |
|---|---|
| Schrauben, Muttern, Scheiben, Passstifte am Flansch | Normteile A4-80, Stifte ISO 2338 |
| Ausfallenden | angeschraubt an die Ausfallplatte (3 × M6) |
| Tretlager | Einsatz im Gehäuse 60,3 × 2,9 (Exzenter, BSA) |
| Steuersatz | Schalen EC49, eingepresst in das Steuerrohr 60,3 × 5 |
| Sattelstütze | Reduzierhülse im Sattelrohr |
| Gewinde | keine Gewinde im Rahmen (NORM 4.3), nur Durchgangslöcher und Muttern |

Offen: Die Bohrung im Steuerrohr (49,6) und die Stiftbohrungen im Flansch nutzen sich beim häufigen Tauschen ab.
Vorschlag: Übermaß-Stifte und eine Übermaß-Schalengröße als genormte Reparaturstufe.

## 4. Prüfen und reparieren können

- Jeder Rahmen bekommt eine Nummer und ein Protokoll (Material-Zeugnisse, Schweißer, PT-Prüfung).
- Inspektion alle paar Jahre: Sichtprüfung aller Nähte, bei Verdacht Farbeindringprüfung.
- Ein beschädigtes Modul wird getauscht, nicht der ganze Rahmen. Das ist ein Vorteil der Module.
- Schweißanweisung so, dass ein Rahmenbauer in 50 oder 500 Jahren eine Naht nachschweißen kann: Normwerkstoffe, Normrohre, offene Pläne (E12).

## 5. Beweisen

Eine Rechnung reicht für so ein Versprechen nicht. Nötig sind:

1. **Lasten messen** am Prototyp, über Monate, Solo und Vierrad.
2. **Dauerversuch** am Prüfstand mit mindestens 10⁷ Lastwechseln bei der gemessenen Schwingbreite mal Sicherheitsfaktor, an mehreren Modulen und Flanschen.
3. **Salzsprühtest** an geschweißten, gebeizten Proben aus genau den Werkstoffen und Nähten.
4. **Normprüfung** nach ISO 4210 und DIN 79010 / EN 17860 (Issue #14).

Erst danach lässt sich ehrlich sagen, wie lange die Garantie sein kann.
