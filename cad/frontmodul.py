#!/usr/bin/env python3
"""
Stackbike Frontmodul v0.1, parametrisches Modell

ACHTUNG: Erster Entwurf, ungeprüft. Alle Maße sind Startwerte. Nicht bauen und fahren.

Steuerrohr 1 1/8 Zoll gerade (NORM 5) zwischen zwei hochgezogenen Seitenblechen,
kurzer Kasten aus 2 Rohren 42,4 x 2 bis zum Modulflansch hinten.
Kein Rohr wird auf ein anderes Rohr geschweißt; alle Rohre liegen tangential an Blechen.

Koordinaten: x längs nach hinten, 0 = Vorderachse. z = 0 Flanschmitte (345 mm über Boden).
Erzeugt cad/export/frontmodul.step und cad/export/seitenblech_front.dxf.
"""

from math import sin, cos, radians
import cadquery as cq
from sitzmodul import P as PS, RHO, OUT, flansch_flach, stelle_flansch, passstifte, stelle_seitenblech

H_FLANSCH = 345.0
R_RAD = 253.0  # Laufrad 20 Zoll (ETRTO 406) mit Reifen ca. 50 mm: Radius über Reifen

F = dict(
    laenge=450.0,       # Vorderachse bis Flansch-Außenseite (hinten)
    lenkwinkel=70.0,    # Grad zur Waagrechten (STARTWERT, Issue #4)
    vorlauf=40.0,       # Gabelvorbiegung (Offset)
    einbauhoehe=340.0,  # Gabel Achse bis Krone, 20 Zoll
    steuersatz_unten=15.0,
    st_l=120.0, st_d=42.4, st_t=5.0,  # Steuerrohr aus 42,4 x 5, innen auf 34,0 ausgedreht (EC34, OFFEN)
    kasten_x0=300.0,    # Beginn des Kastens (Freigang Vorderrad)
    sb_t=5.0,           # Seitenbleche 5 mm wegen Bremskräften am Steuerrohr
    freigang=35.0,      # Mindestabstand Blech zu Reifen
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


def seitenblech_flach():
    e, L, ft = PS["rohr_e"], F["laenge"], PS["fl_t"]
    u, o, d = steuerrohr_punkte()
    nr = (d[1], -d[0])  # senkrecht zur Achse, nach hinten unten
    w = 28.0
    ur, orr = (u[0] + w * nr[0], u[1] + w * nr[1]), (o[0] + w * nr[0], o[1] + w * nr[1])
    uf, of = (u[0] - w * nr[0], u[1] - w * nr[1]), (o[0] - w * nr[0], o[1] - w * nr[1])
    x0 = F["kasten_x0"]
    pts = [(x0, -e), (L - ft, -e), (L - ft, e), (x0 + 80, e), orr, of, uf,
           (x0 - 50, 130.0), (x0, 40.0)]
    blech = cq.Workplane("XY").polyline(pts).close().extrude(F["sb_t"])
    # Fenster im Kasten
    blech = blech.cut(cq.Workplane("XY").center((x0 + L - ft) / 2 + 10, 0)
                      .rect(L - ft - x0 - 80, 2 * (e - PS["rohr_d"] / 2 - 14)).extrude(F["sb_t"])
                      .edges("|Z").fillet(15))
    return blech


def freigang_pruefen(blech):
    """Mindestabstand der Blechkontur zum Vorderrad (geradeaus)."""
    import math
    bb = blech.val()
    achse = (0.0, R_RAD - H_FLANSCH)
    dmin = min(math.hypot(v.X - achse[0], v.Y - achse[1]) for v in bb.Vertices())
    return dmin - R_RAD


def baugruppe():
    L, ft, e = F["laenge"], PS["fl_t"], PS["rohr_e"]
    r = PS["rohr_d"] / 2
    teile = {}
    teile["flansch_hinten"] = stelle_flansch(flansch_flach(True), L - ft)
    teile["passstifte"] = passstifte(L - ft)
    for name, z in (("oberrohr", e), ("unterrohr", -e)):
        teile[name] = cq.Workplane("YZ").center(0, z).circle(r).circle(r - PS["rohr_t"]) \
            .extrude(L - ft - F["kasten_x0"]).translate((F["kasten_x0"], 0, 0))
    sb = seitenblech_flach()
    teile["seitenblech_links"] = stelle_seitenblech(sb, r, F["sb_t"])
    teile["seitenblech_rechts"] = stelle_seitenblech(sb, -r, F["sb_t"])
    u, o, d = steuerrohr_punkte()
    ang = 90 - F["lenkwinkel"]
    st = cq.Workplane("XY").circle(F["st_d"] / 2).circle(34.0 / 2).extrude(F["st_l"])
    teile["steuerrohr"] = st.rotate((0, 0, 0), (0, 1, 0), ang).translate((u[0], 0, u[1]))
    return teile, sb


def main():
    OUT.mkdir(exist_ok=True)
    teile, sb = baugruppe()
    asm = cq.Assembly(name="frontmodul_v0_1")
    ges = 0.0
    for n, w in teile.items():
        m = w.val().Volume() * RHO
        ges += m
        print(f"{n:22s} {m:8.2f}")
        asm.add(w, name=n)
    print(f"{'Summe':22s} {ges:8.2f}")
    print(f"Freigang Blech zu Vorderrad (geradeaus): {freigang_pruefen(sb):.0f} mm")
    u, o, d = steuerrohr_punkte()
    print(f"Steuerrohr unten x={u[0]:.0f}, Höhe {u[1]+H_FLANSCH:.0f} mm; oben x={o[0]:.0f}, Höhe {o[1]+H_FLANSCH:.0f} mm")
    asm.save(str(OUT / "frontmodul.step"))
    cq.exporters.export(sb.section(), str(OUT / "seitenblech_front.dxf"))


if __name__ == "__main__":
    main()
