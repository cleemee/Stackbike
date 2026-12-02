#!/usr/bin/env python3
"""
Stackbike Frontmodul v0.3, parametrisches Modell

ACHTUNG: Erster Entwurf, ungeprüft. Alle Maße sind Startwerte. Nicht bauen und fahren.

v0.2: wie ein klassischer Fahrradrahmen aus Rundrohr. Steuerrohr 1 1/8 Zoll gerade
(NORM 5) in Steuerrohr 60,3 x 5 mit EC49-Schalen, Ober- und Unterrohr 48,3 x 4,0 vom
Steuerrohr (ausgeklinkt) zum Modulflansch.

Koordinaten: x längs nach hinten, 0 = Vorderachse. z = 0 Flanschmitte (345 mm über Boden).
Erzeugt cad/export/frontmodul.step.
"""

from math import sin, cos, radians
import cadquery as cq
from sitzmodul import P as PS, RHO, OUT, flansch_flach, stelle_flansch, passstifte
import rohr as R

H_FLANSCH = 345.0
R_RAD = 253.0  # Laufrad 20 Zoll (ETRTO 406) mit Reifen ca. 50 mm: Radius über Reifen

F = dict(
    laenge=450.0,       # Vorderachse bis Flansch-Außenseite (hinten)
    lenkwinkel=70.0,    # Grad zur Waagrechten (STARTWERT, Issue #4)
    vorlauf=40.0,       # Gabelvorbiegung (Offset)
    einbauhoehe=340.0,  # Gabel Achse bis Krone, 20 Zoll
    steuersatz_unten=15.0,
    st_l=120.0, st_d=60.3, st_t=5.0,  # Steuerrohr 60,3 x 5, innen auf 49,6 für EC49-Schalen, Gabel 1 1/8 gerade
    oberrohr_an=0.75,   # Oberrohr trifft das Steuerrohr bei 75 % seiner Länge
    unterrohr_an=0.2,   # Unterrohr bei 20 %
)


def steuerrohr_punkte():
    """Unten- und Obenmitte des Steuerrohrs in (x, z_lokal)."""
    a = radians(F["lenkwinkel"])
    d = (cos(a), sin(a))            # Achsrichtung nach oben, nach hinten geneigt
    n_vor = (-sin(a), cos(a))       # senkrecht dazu, nach vorn oben
    achse = (0.0, R_RAD - H_FLANSCH)
    # Lenkachse liegt um den Vorlauf hinter der Radachse
    p0 = (achse[0] - F["vorlauf"] * n_vor[0], achse[1] - F["vorlauf"] * n_vor[1])
    s = F["einbauhoehe"] + F["steuersatz_unten"]
    unten = (p0[0] + s * d[0], p0[1] + s * d[1])
    oben = (unten[0] + F["st_l"] * d[0], unten[1] + F["st_l"] * d[1])
    return unten, oben, d


def baugruppe():
    L, ft, e = F["laenge"], PS["fl_t"], PS["rohr_e"]
    teile = {}
    teile["flansch_hinten"] = stelle_flansch(flansch_flach(True), L - ft)
    teile["passstifte"] = passstifte(L - ft)
    u, o, d = steuerrohr_punkte()
    st0, st1 = (u[0], 0.0, u[1]), (o[0], 0.0, o[1])
    st_voll = R.voll(st0, st1, "60,3x5,0", 40)
    st = cq.Workplane("XY").add(cq.Solid.makeCylinder(
        F["st_d"] / 2, F["st_l"], cq.Vector(*st0), cq.Vector(d[0], 0, d[1])).cut(
        cq.Solid.makeCylinder(49.6 / 2, F["st_l"], cq.Vector(*st0), cq.Vector(d[0], 0, d[1]))))
    teile["steuerrohr"] = st
    hinten = R.halbraum_x(L - ft, +1)

    def punkt(frac):
        return (u[0] + frac * F["st_l"] * d[0], 0.0, u[1] + frac * F["st_l"] * d[1])

    teile["oberrohr"] = R.rohr(punkt(F["oberrohr_an"]), (L, 0, e), PS["gurt"]).cut(hinten).cut(st_voll)
    teile["unterrohr"] = R.rohr(punkt(F["unterrohr_an"]), (L, 0, -e), PS["gurt"]).cut(hinten).cut(st_voll)
    return teile, None


def main():
    OUT.mkdir(exist_ok=True)
    teile, sb = baugruppe()
    asm = cq.Assembly(name="frontmodul_v0_3")
    ges = 0.0
    for n, w in teile.items():
        m = w.val().Volume() * RHO
        ges += m
        print(f"{n:22s} {m:8.2f}")
        asm.add(w, name=n)
    print(f"{'Summe':22s} {ges:8.2f}")
    u, o, d = steuerrohr_punkte()
    print(f"Steuerrohr unten x={u[0]:.0f}, Höhe {u[1]+H_FLANSCH:.0f} mm; oben x={o[0]:.0f}, Höhe {o[1]+H_FLANSCH:.0f} mm")
    asm.save(str(OUT / "frontmodul.step"))


if __name__ == "__main__":
    main()
