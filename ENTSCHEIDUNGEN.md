# Entscheidungen

Was festgelegt wurde und warum. Neue Entscheidungen unten anhängen, alte nicht löschen, sondern als ersetzt markieren.

## E1: Segmente statt ganzer Räder

**Entscheidung:** Der Rahmen besteht aus Front, Sitzmodul und Heck mit überall derselben Schnittstelle. Gestapelt wird das Sitzmodul.

**Warum:** Wer ganze Räder koppelt, schleppt immer alle Räder und Lenkungen mit. Mit Segmenten ergeben sich Solo, Lastenrad, Tandem und Vierrad aus wenigen Teilen.

## E2: Vierrad aus zwei Strängen als Mehrpersonen-Variante

**Entscheidung:** Zwei komplette Stränge nebeneinander, verbunden durch Querträger. Kein Dreirad mit Y-Stück.

**Warum:** Leute wollen nebeneinander fahren und reden. Das Vierrad steht stabiler als ein Dreirad, braucht kein Sondermodul, und nach dem Abschrauben der Querträger sind es wieder zwei normale Räder. Außerdem hat jeder Fahrer sein eigenes Hinterrad, es muss kein Antrieb durch eine Schnittstelle.

## E3: Ein Querträger starr, einer mit Drehgelenk

**Entscheidung:** Vorn starr, hinten pendelnd um die Längsachse.

**Warum:** Ein starres Vierrad hebt auf unebenem Boden ein Rad ab und verdreht bei jeder Unebenheit den Rahmen. Mit Gelenk bleiben alle Räder am Boden, und die Verwindung entsteht gar nicht erst. Für die Lebensdauer bringt das mehr als Wandstärke.

## E4: Überdimensionieren, 6 kg Rahmen sind in Ordnung

**Entscheidung:** Der Rahmen wird so ausgelegt, dass die Spannungen unter der Dauerfestigkeit bleiben, auch an den Schweißnähten.

**Warum:** Stahl ermüdet unterhalb einer bestimmten Spannung nicht. Bei einem E-Bike mit 22 bis 28 kg Gesamtgewicht fallen 3 kg mehr Rahmen kaum auf.

## E5: Edelstahl, unlackiert

**Entscheidung:** Rostfreier Stahl ohne Beschichtung. Referenz ist Lean-Duplex 1.4162 für Rohre und Duplex 1.4462 für Bleche. V4A und V2A sind für den Nachbau zulässig.

**Warum:** Kein Beschichtungsschritt, keine Lackschäden an Schnittstellen, an denen ständig geschraubt wird, und nachträglich gebohrte Löcher rosten nicht. Lean-Duplex hat etwa die doppelte Streckgrenze von V2A bei wenig Nickel. Volles Duplex als Rohr ist in kleinen Maßen sehr teuer, als Blech aber normale Handelsware. Deshalb sitzt es in den Flanschen und Knoten, wo die Last ankommt.

**Verworfen:** 25CrMo4 (fester und ähnlich teuer, muss aber lackiert werden), verzinkter Baustahl (am billigsten, hält aber nicht ewig), Titan (teuer, schwer zu schweißen, bringt bei diesem Gewichtsziel nichts).

## E6: Schnittstellen normen, nicht das Rohr

**Entscheidung:** Die Norm legt Flansch, Lochbilder und Raster fest. Das Rohrmaß ist eine Empfehlung.

**Warum:** Rohrmaße sind regional verschieden. Mit genormten Schnittstellen bleibt der Rahmen überall baubar.

## E7: Rundrohr mit flachen Flanschen und Lochleisten

**Entscheidung:** Tragende Rohre rund, 42,4 × 2 mm. Alles, woran geschraubt wird, ist flach.

**Warum:** Rundrohr ist steifer gegen Verdrehen und hat keine Ecken, in denen Spannungsspitzen sitzen. 42,4 mm ist das Handlaufmaß und überall zu bekommen, mit viel fertigem Zubehör. Die flachen Flansche lösen das Problem, dass Rundrohr auf Rundrohr passend ausgeklinkt werden müsste. Die Lochleisten lösen das Problem, dass am Rundrohr sonst jeder Anbau eine Schelle bräuchte.

## E8: Lochraster auf eigenen Leisten

**Entscheidung:** M6 im 25-mm-Raster auf aufgeschweißten Flachstahl-Streifen. Zwei Klassen: tragende Punkte mit Lastangabe, Zubehörpunkte für Leichtes. Keine Punkte an Lenkung, Bremsen, Antrieb.

**Warum:** Der Rahmen soll für Selbstbauer sein. Gebohrt und gebastelt wird an den Leisten, die Struktur bleibt unberührt.

## E9: Nabenmotor, Akku ungenormt

**Entscheidung:** Nabenmotor im Hinterrad, Akku auf einer Trägerplatte am Raster.

**Warum:** Jeder Mittelmotor-Hersteller hat eine eigene Rahmenaufnahme, und für Akkus gibt es keinen echten Standard. So bleibt der Rahmen von beidem unabhängig.

## E10: Pedelec-Status halten

**Entscheidung:** Jede Standardkonfiguration bleibt unter der Pedelec-Schwelle (250 W Nenndauerleistung, Unterstützung bis 25 km/h). Mehr Leistung ist höchstens eine optionale Ausbaustufe.

**Warum:** Ohne Typgenehmigung, Versicherung und Kennzeichen kann jeder das Rad einfach fahren. Das ist das Wertvollste an der Fahrzeugklasse.

## E11: Lasten tief, Korb rahmenfest

**Entscheidung:** Schwere Last zwischen die Hinterräder, leichter Frontkorb über den Vorderrädern, befestigt an den Steuerrohren.

**Warum:** Ein Vierrad legt sich nicht in die Kurve, der Schwerpunkt muss niedrig bleiben. Ein rahmenfester Korb macht die Lenkung nicht schwer.

## E12: Open Source, erstes Produkt ist ein Rahmenkit

**Entscheidung:** Pläne unter CERN-OHL-S, der Name bleibt geschützt. Die erste Kampagne verkauft Laserteile, Rohre und Pläne, kein fertiges E-Bike.

**Warum:** Wer ein fertiges Elektrofahrzeug verkauft, braucht Konformitätsprüfungen für Rahmen, Elektrik und Akku. Ein Bausatz aus Rahmenteilen hat eine viel niedrigere Einstiegshürde und passt zur Selbstbau-Zielgruppe. Ein selbst entwickelter Akku kommt aus demselben Grund frühestens später.

## E13: Flansch 220 mm hoch, Tridem nur mit dickwandigen Sitzmodulen

**Entscheidung (2. Dezember 2026):** Der Modulflansch wird 220 mm hoch (Vorschlag 110 × 220 × 8 mm, 4 × M8). Ausgelegt ist er dauerfest für Solo, Lastenrad, Tandem und Vierrad mit Standardrohr 42,4 × 2. Ein Tridem nutzt denselben Flansch, braucht aber Sitzmodule aus 42,4 × 3,2 und gestrahlte Flanschflächen.

**Warum:** Laut [Überschlagsrechnung](docs/berechnung/modulflansch.md) ist die Ermüdung der Naht Rohr/Flansch die Engstelle. Mit 200 mm lägen Tandem und Lastenrad an der Grenze, mit 260 mm würde jedes Modul größer und schwerer, nur damit das seltene Tridem passt. So bleibt die Schnittstelle kompakt, und nur wer ein Tridem baut, zahlt mit Gewicht (passt zu E6).

**Verworfen:** 200 mm ohne Tridem, 260 mm mit Tridem aus Standardrohr.

**Ersetzt:** Startwert Flanschhöhe 150 bis 200 mm in NORM 4.1. Die Einzelmaße bleiben STARTWERTE, bis FEM und Versuch sie bestätigen.

## E14: Module als Rohrrahmen aus runden Standardrohren

**Entscheidung (2. Dezember 2026):** Die Module werden wie Fahrradrahmen aus runden Edelstahl-Standardrohren gebaut (42,4, 26,9, 60,3 mm nach EN 10220). Bleche gibt es nur noch für die Modulflansche und die Ausfallplatten. Innerhalb eines Moduls werden Rohre ausgeklinkt aufeinander geschweißt. Am Flansch enden Rohre weiter gerade abgesägt auf der Platte.

**Warum:** Wunsch der Projektleitung: mit den runden Standardrohren aus der Beschreibung bauen. Der Kasten aus Seitenblechen (v0.1) war schwer: der Rahmen wiegt als Rohrrahmen 17,0 statt 23,7 kg.

**Ersetzt:** In NORM 4.1 den Satz "Rohre werden nie direkt aufeinander geschweißt" (gilt jetzt nur über die Schnittstelle hinweg) und in E7 die Begründung, dass flache Flansche das Ausklinken ersparen; das gilt nur noch am Flansch. In E13 die Rohrgröße fürs Tridem: 48,3 × 4,0 statt 42,4 × 3,2.

**Kosten:** Ausklinken braucht eine Lochsäge mit Lehre oder lasergeschnittene Rohre. Die Gurtrohre an den Flanschen werden 42,4 × 3,2 statt 42,4 × 2, weil die Seitenbleche als Querschnitt fehlen.

## E15: Ein Rahmen für 1000 Jahre: Haltbarkeit vor Gewicht

**Entscheidung (2. Dezember 2026):** Ziel ist ein Rahmen, auf den man 1000 Jahre Garantie geben könnte. Haltbarkeit geht vor Gewicht. Das Gewichtsziel von 4 bis 6 kg pro Strang entfällt. Jede Schweißnaht an einem Modulflansch bleibt im ungünstigsten Standardfall (Solo, Vierrad, Tandem, Lastenrad) bei höchstens 70 % ihrer zulässigen Dauerschwingbreite, also mit Reserve über die Teilsicherheit 1,35 hinaus.

**Warum:** Wunsch der Projektleitung. Stahl ermüdet unterhalb der Dauerfestigkeit nicht (E4), Edelstahl rostet nicht (E5), und alles, was verschleißt, ist angeschraubt (NORM 9). Ein Rahmen, der so gebaut ist, hat keinen eingebauten Grund, je kaputtzugehen. Die Reserve fängt ab, dass die Lastannahmen bisher geschätzt sind.

**Folgen:** Gurtrohre an den Flanschen 48,3 × 4,0 statt 42,4 × 3,2, Steuerrohr 60,3 × 5 mit EC49-Schalen, Hinterbaustreben am Flansch weiter auseinander. Solo-Rahmen 19,4 kg. Das Tridem erreicht die Reserve nicht (91 %); es bleibt rechnerisch dauerfest, aber ohne Reserve. Was sonst noch für 1000 Jahre nötig ist, steht in [docs/haltbarkeit.md](docs/haltbarkeit.md).

**Ersetzt:** Startwert Zielgewicht 4 bis 6 kg in NORM 6. In E13 die Rohrgröße fürs Tridem; das Tridem nutzt jetzt dieselben Sitzmodule.
