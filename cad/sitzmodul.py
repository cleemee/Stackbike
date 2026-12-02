#!/usr/bin/env python3
"""
Stackbike Sitzmodul v0.1, parametrisches Modell (Issue #2)

ACHTUNG: Erster Entwurf. Alle Maße sind ungeprüfte Startwerte, abgeleitet aus
der Überschlagsrechnung in docs/berechnung/modulflansch.md. Nicht bauen und
fahren.

Erzeugt mit CadQuery (https://cadquery.readthedocs.io):
  cad/export/sitzmodul.step            Baugruppe als STEP (öffnet in FreeCAD)
  cad/export/modulflansch_vorn.dxf     Laserkontur Flansch vorn (Bohrung + Langloch)
  cad/export/modulflansch_hinten.dxf   Laserkontur Flansch hinten (Stiftbohrungen)
  cad/export/seitenblech.dxf           Laserkontur Seitenblech (2x)

Aufruf:   pip install cadquery
          python3 cad/sitzmodul.py

In FreeCAD: Datei > Importieren > sitzmodul.step. Das Skript läuft auch im
FreeCAD-Python, wenn dort CadQuery installiert ist (CadQuery-Workbench).

Koordinaten: x längs nach hinten, 0 = Vorderseite Flansch vorn.
y quer (links positiv), z nach oben, 0 = Flanschmitte (STARTWERT: 345 mm über Boden,
so läuft die Kette durch die Flanschtaille, siehe docs/berechnung/solorad-geometrie.md).
"""

from math import tan, sin, cos, radians
from pathlib import Path
import cadquery as cq

# ---------------------------------------------------------------------------
# Parameter (alle STARTWERT, siehe docs/berechnung/modulflansch.md)
# ---------------------------------------------------------------------------
P = dict(
    # Modulflansch (Schnittstelle, NORM 4.1)
    fl_b=110.0,        # Breite
    fl_h=220.0,        # Höhe
    fl_t=8.0,          # Blechstärke, Duplex 1.4462
    fl_taille_b=60.0,  # Breite in der Taille (zwischen den Rohren)
    fl_taille_h=110.0, # Höhe der Taille
    fl_r=8.0,          # Eckenradius
    bolt_y=40.0, bolt_z=90.0, bolt_hole=9.0,   # 4x M8, Durchgangsloch mittel (ISO 273)
    pin_z=40.0, pin_d=8.0, pin_slot=10.0,      # 2x Passstift Ø8 bei (0, ±40)
    kabel_d=25.0,      # Kabeldurchführung in Flanschmitte

    # Modul
    laenge=600.0,      # Flansch-Außenseite bis Flansch-Außenseite
    rohr_d=42.4, rohr_t=2.0,   # Hauptrohre, Lean-Duplex 1.4162
    rohr_e=75.0,       # Rohrmitten bei z = ±75
    sb_t=3.0,          # Seitenblech
    sb_fenster=True,   # Erleichterungsfenster in den Seitenblechen

    # Tretlager-Aufnahme (Gehäuse für tauschbaren Einsatz, NORM 9)
    tl_x=250.0, tl_z=-20.0,
    tl_d=60.3, tl_t=2.9, tl_l=68.0,  # Innen 54,5: passt für Tandem-Exzenter (OFFEN)

    # Sattelrohr zwischen den hochgezogenen Seitenblechen
    sr_winkel=73.0,    # Grad zur Waagrechten, Achse durch Tretlagermitte
    sr_z_unten=108.0,  # Achspunkt unteres Rohrende (über dem Oberrohr)
    sr_z_oben=330.0,   # Oberkante Turm
    sr_ueberstand=10.0,

    # Lochleiste Akku (NORM 4.3: M6 im 25-mm-Raster)
    ll_b=30.0, ll_t=5.0, ll_x0=40.0, ll_x1=240.0, ll_raster=25.0, ll_loch=6.6,
)

RHO = 7.8e-6  # kg/mm³ (Duplex ca. 7,8)
OUT = Path(__file__).resolve().parent / "export"


def x_sattelrohr(z):
    """x der Sattelrohrachse in Höhe z (Achse geht durch die Tretlagermitte)."""
    return P["tl_x"] + (z - P["tl_z"]) / tan(radians(P["sr_winkel"]))


# ---------------------------------------------------------------------------
# Flachteile, jeweils flach in der XY-Ebene erzeugt (für DXF), dann platziert
# ---------------------------------------------------------------------------
def flansch_flach(hinten: bool, ohren=()):
    """Flanschplatte flach: u = y, v = z, Dicke in +Z.
    ohren: zusätzliche Rechtecke (y0, y1, z0, z1) außerhalb der Normkontur, z. B. am Heck
    für weiter außen liegende Rohre. Die Normkontur selbst bleibt immer gleich."""
    b, h, t = P["fl_b"], P["fl_h"], P["fl_t"]
    tb, th = P["fl_taille_b"], P["fl_taille_h"]
    w = cq.Workplane("XY").rect(b, h).extrude(t)
    # Taille seitlich ausschneiden (hier läuft die Kette durch, Kettenlinie 47 bis 50 mm)
    for s in (1, -1):
        w = w.cut(cq.Workplane("XY").center(s * (tb / 2 + (b - tb) / 4 + 1), 0)
                  .rect((b - tb) / 2 + 2, th).extrude(t))
    for y0, y1, z0, z1 in ohren:
        w = w.union(cq.Workplane("XY").center((y0 + y1) / 2, (z0 + z1) / 2)
                    .rect(abs(y1 - y0), abs(z1 - z0)).extrude(t))
    w = w.edges("|Z").fillet(P["fl_r"])
    # Schraubenlöcher
    pts = [(sy * P["bolt_y"], sz * P["bolt_z"]) for sy in (1, -1) for sz in (1, -1)]
    w = w.copyWorkplane(cq.Workplane("XY", origin=(0, 0, t))).pushPoints(pts).hole(P["bolt_hole"])
    # Kabeldurchführung
    w = w.copyWorkplane(cq.Workplane("XY", origin=(0, 0, t))).hole(P["kabel_d"])
    # Passstifte: hinten 2 Bohrungen für eingepresste Stifte,
    # vorn 1 Bohrung (z = +40) und 1 Langloch in z-Richtung (z = -40)
    w = w.copyWorkplane(cq.Workplane("XY", origin=(0, 0, t))).center(0, P["pin_z"]).hole(P["pin_d"])
    if hinten:
        w = w.copyWorkplane(cq.Workplane("XY", origin=(0, 0, t))).center(0, -P["pin_z"]).hole(P["pin_d"])
    else:
        w = w.cut(cq.Workplane("XY").center(0, -P["pin_z"])
                  .slot2D(P["pin_slot"], P["pin_d"], angle=90).extrude(t))
    return w


def seitenblech_flach():
    """Seitenblech flach: u = x, v = z, Dicke in +Z. Kasten zwischen den Flanschen,
    Turm für das Sattelrohr, Loch für das Tretlagergehäuse."""
    t, fl_t, L, e = P["sb_t"], P["fl_t"], P["laenge"], P["rohr_e"]
    x0, x1 = fl_t, L - fl_t
    zt = P["sr_z_oben"]
    xa, xb = x_sattelrohr(e), x_sattelrohr(zt)
    pts = [(x0, -e), (x1, -e), (x1, e),
           (xa + 75, e), (xb + 28, zt), (xb - 28, zt), (xa - 75, e),
           (x0, e)]
    w = cq.Workplane("XY").polyline(pts).close().extrude(t)
    # Tretlagergehäuse
    w = w.copyWorkplane(cq.Workplane("XY", origin=(0, 0, t))).center(P["tl_x"], P["tl_z"]).hole(P["tl_d"] + 0.4)
    # Erleichterungsfenster (Abstand 40 mm zu Flanschen, Tretlager und Turm)
    if P["sb_fenster"]:
        hz = 2 * (e - P["rohr_d"] / 2 - 14)  # Steg oben/unten zum Rohr
        wins = [(x0 + 40, P["tl_x"] - P["tl_d"] / 2 - 25),
                (xa + 75 + 15, x1 - 40)]
        for a, b in wins:
            if b - a > 30:
                w = w.cut(cq.Workplane("XY").center((a + b) / 2, 0)
                          .rect(b - a, hz).extrude(t).edges("|Z").fillet(min(15, hz / 2 - 1)))
    # Entwässerung unten an beiden Enden
    for xx in (x0 + 15, x1 - 15):
        w = w.copyWorkplane(cq.Workplane("XY", origin=(0, 0, t))).center(xx, -e + 8).hole(6)
    return w


def stelle_flansch(w, x):
    """Flach erzeugte Flanschplatte (u=y, v=z, Dicke z) in die Ebene YZ legen, Dicke in +x."""
    return w.rotate((0, 0, 0), (1, 1, 1), 120).translate((x, 0, 0))


def passstifte(x_flansch_innen):
    """2 Stifte ISO 2338 Ø8 x 16 in einem nach hinten zeigenden Flansch, 7 mm überstehend."""
    st = None
    for sz in (1, -1):
        s = cq.Workplane("YZ").center(0, sz * P["pin_z"]).circle(P["pin_d"] / 2).extrude(16) \
            .translate((x_flansch_innen - 1, 0, 0))
        st = s if st is None else st.union(s)
    return st


def stelle_seitenblech(sb, y_innen, t):
    """Flach erzeugtes Blech (u=x, v=z) in die Ebene XZ legen, Dicke von y_innen nach außen."""
    w = sb.rotate((0, 0, 0), (1, 0, 0), 90)  # Dicke jetzt in -y
    return w.translate((0, y_innen + t, 0)) if y_innen > 0 else w.translate((0, y_innen, 0))


def lochleiste_flach():
    n = int((P["ll_x1"] - P["ll_x0"] - 2 * 12.5) // P["ll_raster"]) + 1
    w = cq.Workplane("XY").center((P["ll_x0"] + P["ll_x1"]) / 2, 0) \
        .rect(P["ll_x1"] - P["ll_x0"], P["ll_b"]).extrude(P["ll_t"])
    pts = [(P["ll_x0"] + 12.5 + i * P["ll_raster"], 0) for i in range(n)]
    return w.faces(">Z").workplane(origin=(0, 0, P["ll_t"])).pushPoints(pts).hole(P["ll_loch"])


def rohr(d, t, laenge):
    return cq.Workplane("XY").circle(d / 2).circle(d / 2 - t).extrude(laenge)


# ---------------------------------------------------------------------------
# Baugruppe
# ---------------------------------------------------------------------------
def baugruppe():
    L, ft, e = P["laenge"], P["fl_t"], P["rohr_e"]
    r = P["rohr_d"] / 2
    teile = {}

    teile["flansch_vorn"] = stelle_flansch(flansch_flach(False), 0)
    teile["flansch_hinten"] = stelle_flansch(flansch_flach(True), L - ft)

    teile["passstifte"] = passstifte(L - ft)

    # Hauptrohre
    for name, z in (("oberrohr", e), ("unterrohr", -e)):
        teile[name] = cq.Workplane("YZ").center(0, z).circle(r).circle(r - P["rohr_t"]) \
            .extrude(L - 2 * ft).translate((ft, 0, 0))

    # Seitenbleche: flach (u=x, v=z, Dicke z) -> Ebene XZ bei y = r ... r+t
    sb = seitenblech_flach()
    # (u,v,w) -> (u, w, v): Drehung um x um +90° bildet (x,y,z)->(x,-z,y)
    teile["seitenblech_links"] = stelle_seitenblech(sb, r, P["sb_t"])
    teile["seitenblech_rechts"] = stelle_seitenblech(sb, -r, P["sb_t"])

    # Tretlagergehäuse quer
    teile["tretlagergehaeuse"] = cq.Workplane("XZ").center(P["tl_x"], P["tl_z"]) \
        .circle(P["tl_d"] / 2).circle(P["tl_d"] / 2 - P["tl_t"]) \
        .extrude(P["tl_l"] / 2, both=True)

    # Sattelrohr 42,4 x 2 (gleiches Rohr wie Hauptrohre), tangential zwischen den Seitenblechen
    a = radians(P["sr_winkel"])
    lsr = (P["sr_z_oben"] - P["sr_z_unten"]) / sin(a) + P["sr_ueberstand"]
    p0 = (x_sattelrohr(P["sr_z_unten"]), 0, P["sr_z_unten"])
    sr = cq.Workplane("XY").circle(r).circle(r - P["rohr_t"]).extrude(lsr)
    sr = sr.rotate((0, 0, 0), (0, 1, 0), 90 - P["sr_winkel"]).translate(p0)
    teile["sattelrohr"] = sr

    # Lochleiste Akku auf dem Oberrohr
    teile["lochleiste_akku"] = lochleiste_flach().translate((0, 0, e + r))
    return teile, sb


def main():
    OUT.mkdir(exist_ok=True)
    teile, sb = baugruppe()

    blau, rohr, blech = (0.27, 0.51, 0.71), (0.75, 0.75, 0.78), (0.83, 0.83, 0.83)
    farben = dict(flansch_vorn=blau, flansch_hinten=blau, passstifte=(0.1, 0.1, 0.1),
                  oberrohr=rohr, unterrohr=rohr, sattelrohr=rohr,
                  seitenblech_links=blech, seitenblech_rechts=blech,
                  tretlagergehaeuse=(0.5, 0.5, 0.5), lochleiste_akku=(0.95, 0.6, 0.1))
    asm = cq.Assembly(name="sitzmodul_v0_1")
    gesamt = 0.0
    print(f"{'Teil':22s} {'Masse kg':>8s}")
    for name, w in teile.items():
        m = w.val().Volume() * RHO
        gesamt += m
        print(f"{name:22s} {m:8.2f}")
        asm.add(w, name=name, color=cq.Color(*farben.get(name, (0.5, 0.5, 0.5))))
    print(f"{'Summe':22s} {gesamt:8.2f}")

    asm.save(str(OUT / "sitzmodul.step"))
    for name, w in (("modulflansch_vorn", flansch_flach(False)),
                    ("modulflansch_hinten", flansch_flach(True)),
                    ("seitenblech", sb)):
        cq.exporters.export(w.section(), str(OUT / f"{name}.dxf"))
    print(f"Exportiert nach {OUT}")


if __name__ == "__main__":
    main()
