# Stackbike (Arbeitstitel / working title)

**Open-source modular e-bike frame platform. One interface, a handful of modules, many vehicles.**

> **Status: concept, v0.1.** Nothing here has been calculated, built or tested yet.
> Dimensions marked as starting values are guesses to be replaced by engineering.
> Do not build and ride anything from this repository as it stands.

![Top view of the four-wheeler made from two bike strands](docs/vierrad-draufsicht.svg)

---

## English

### What this is

Stackbike is a frame platform, not a single bike. A frame is made of three kinds of segments that all share one bolted interface:

- **Front** module: steering and front wheel
- **Seat** module: saddle, bottom bracket, battery; this is the part you stack
- **Rear** module: rear wheel and drive

From these you get a solo bike, a cargo bike, a tandem, and a side-by-side four-wheeler made from two complete strands joined by cross members. Unbolt the cross members and you have two normal bikes again: ride there together, ride home separately.

### Design goals

1. **One interface everywhere.** The flange and hole patterns are the standard. The tube between them is not.
2. **Built to last.** Stainless steel, unpainted, deliberately overbuilt. Wear parts (threads, dropouts, bearing seats) are bolt-on and replaceable.
3. **Made for DIY.** A fixed hole grid on dedicated rails so people can attach wild things without drilling into structure.
4. **Buy parts anywhere.** Common metric screws, the most widespread bicycle standards, stock tube sizes.
5. **Open.** Plans are free under a reciprocal open hardware licence.

### What exists so far

| File | Content |
|---|---|
| [NORM.md](NORM.md) | The standard v0.1: modules, interfaces, standard sizes, materials (German) |
| [ENTSCHEIDUNGEN.md](ENTSCHEIDUNGEN.md) | Design decisions so far and the reasons (German) |
| [ISSUES.md](ISSUES.md) | First open questions, ready to be filed as issues (German) |
| [CONTRIBUTING.md](CONTRIBUTING.md) | How to take part |

### Who we are looking for

Frame builders, mechanical engineers, cargo-bike tinkerers, welders, people who know bicycle steering geometry, people who know e-bike regulation, and students looking for a thesis topic. Pick one issue and answer just that. You do not need to understand the whole project.

The documents are in German for now. Translations are welcome.

---

## Deutsch

### Was das ist

Stackbike ist eine Rahmenplattform und kein einzelnes Fahrrad. Ein Rahmen besteht aus drei Arten von Segmenten, die alle dieselbe geschraubte Schnittstelle haben:

- **Front**: Lenkung und Vorderrad
- **Sitzmodul**: Sattel, Tretlager, Akku; das ist das Teil, das gestapelt wird
- **Heck**: Hinterrad und Antrieb

Daraus entstehen Solo-Rad, Lastenrad, Tandem und ein Vierrad, bei dem zwei komplette Stränge nebeneinander über Querträger verbunden sind. Schraubt man die Querträger ab, stehen wieder zwei normale Räder da: zu zweit hinfahren, getrennt heimfahren.

### Ziele

1. **Eine Schnittstelle überall.** Genormt sind Flansch und Lochbilder, nicht das Rohr dazwischen.
2. **Gebaut für sehr lange.** Edelstahl, unlackiert, bewusst überdimensioniert. Verschleißteile (Gewinde, Ausfallenden, Lagersitze) sind angeschraubt und tauschbar.
3. **Für Selbstbauer.** Ein festes Lochraster auf eigenen Lochleisten, damit man wilde Sachen anbauen kann, ohne in die tragende Struktur zu bohren.
4. **Teile überall kaufbar.** Gängige metrische Schrauben, die verbreitetsten Fahrradstandards, Rohrmaße von der Stange.
5. **Offen.** Die Pläne sind frei, unter einer Open-Hardware-Lizenz mit Weitergabepflicht.

### Stand

**Konzept, v0.1.** Nichts ist berechnet, gebaut oder geprüft. Maße, die als Startwert markiert sind, sind Schätzungen und müssen durch Rechnung und Versuch ersetzt werden. Bitte nichts aus diesem Repository in diesem Zustand bauen und fahren.

### Wen wir suchen

Rahmenbauer, Maschinenbauer, Lastenrad-Bastler, Schweißer, Leute mit Ahnung von Lenkgeometrie oder von E-Bike-Zulassung, und Studierende, die ein Thema für eine Abschlussarbeit suchen. Such dir eine Frage aus [ISSUES.md](ISSUES.md) aus und beantworte nur die. Das ganze Projekt musst du dafür nicht kennen.

---

## Licence / Lizenz

- Hardware design (drawings, CAD, the standard): [CERN-OHL-S v2](LICENSE), strongly reciprocal. Derivatives must stay open.
- Text and images: CC BY-SA 4.0.

The project name is not part of the licence. / Der Projektname ist nicht Teil der Lizenz.
