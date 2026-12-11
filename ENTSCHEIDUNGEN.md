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

## E16: Der 0815-Solorahmen wird nach ISO-Prüflasten mit Reserve ausgelegt

**Entscheidung (11. Dezember 2026):** Zuerst wird ein ganz normaler Diamantrahmen ohne Module gebaut ([Berechnung](docs/berechnung/diamantrahmen.md)). Er muss die Prüflasten nach ISO 4210-6 an jeder Naht mit Reserve halten, die Nähte werden beschliffen und geprüft. Die strenge Dauergrenze aus E15 (jede Naht höchstens 70 % der zulässigen Dauerschwingbreite) gilt für diesen Rahmen nicht als Auslegungsregel. Ob er dauerhaft hält, wird mit Lasten gezeigt, die am Prototyp gemessen werden; erst danach wird gezielt verstärkt.

**Warum:** Mit runden Normrohren liegen die Hauptnähte eines normalen Rahmens beim 2,5- bis 4-Fachen der E15-Grenze, wenn man mit geschätzten Lasten rechnet. Die Kettenstreben lassen sich zwischen Reifen und Kettenblatt nicht dicker machen. E15 würde aus dem 0815-Rahmen einen 12- bis 15-kg-Sonderrahmen machen, bevor überhaupt bekannt ist, wie groß die echten Lasten sind.

**Gilt neben:** E15 (aus PR #16) bleibt für die Modulflansche bestehen.
