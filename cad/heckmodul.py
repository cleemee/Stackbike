#!/usr/bin/env python3
"""
Stackbike Heckmodul v0.1, parametrisches Modell

ACHTUNG: Erster Entwurf, ungeprüft. Alle Maße sind Startwerte. Nicht bauen und fahren.

Modulflansch vorn (Normkontur plus seitliche "Ohren"), je Seite zwei Rohre 42,4 x 2
neben dem Hinterrad, Endplatte, Ausfallplatte 8 mm. Die eigentlichen Ausfallenden
sind angeschraubt und tauschbar (NORM 9) und hier nur als Platzhalter mit Achsschlitz
dargestellt. Einbaubreite 135 mm (NORM 5), Nabenmotor.

Die rechten Rohre liegen so hoch bzw. tief, dass der obere Kettenstrang zwischen
ihnen durchläuft (Kettenlinie 47 bis 50 mm, Schaltwerk hinten). Siehe
docs/berechnung/solorad-geometrie.md.

Koordinaten: x längs nach hinten, 0 = Vorderseite Flansch. z = 0 Flanschmitte (345 mm über Boden).
Erzeugt cad/export/heckmodul.step und DXF für Flansch, Endplatte und Ausfallplatte.
"""

import cadquery as cq
from sitzmodul import P as PS, RHO, OUT, flansch_flach, stelle_flansch, stelle_seitenblech

H_FLANSCH = 345.0
R_RAD = 253.0

H = dict(
    laenge=450.0,       # Flansch-Vorderseite bis Hinterachse
    rohr_y=70.0,        # Rohrmitten seitlich (Reifen bis 2,15 Zoll, Kette dazwischen)
    rohr_z_oben=60.0,
    rohr_z_unten=-75.0,
    rohr_x1=250.0,      # Rohrende an der Endplatte
    ep_t=8.0,           # Endplatte
    ap_t=8.0,           # Ausfallplatte
    einbaubreite=135.0,
    ae_t=6.0,           # Ausfallende (Tauschteil), außen angeschraubt
)


def flansch_heck():
    # Ohren schließen an die Taille an. Zwischen den Ohren (z = -46 ... +33) bleibt die
    # Taille frei, dort läuft der obere Kettenstrang durch (Ritzel bis 32 Zähne).
    y0 = PS["fl_taille_b"] / 2
    y1 = H["rohr_y"] + PS["rohr_d"] / 2 + 10
    zo0, zo1 = 33.0, PS["fl_h"] / 2
    zu0, zu1 = -PS["fl_h"] / 2, H["rohr_z_unten"] + 29
    ohren = [(s * y0, s * y1, zo0, zo1) for s in (1, -1)] + [(s * y0, s * y1, zu0, zu1) for s in (1, -1)]
    return flansch_flach(False, ohren)


def endplatte_flach():
    """Endplatte je Seite (Ebene YZ), u = |y|, v = z. Zwei Teile (oben, unten), damit
    der obere Kettenstrang zwischen ihnen durchläuft."""
    r = PS["rohr_d"] / 2
    y0, y1 = H["rohr_y"] - r - 8, H["rohr_y"] + r + 8
    w = None
    for z in (H["rohr_z_oben"], H["rohr_z_unten"]):
        p = cq.Workplane("XY").center((y0 + y1) / 2, z).rect(y1 - y0, 2 * r + 16) \
            .extrude(H["ep_t"]).edges("|Z").fillet(6)
        w = p if w is None else w.union(p)
    return w


def ausfallplatte_flach():
    """Ausfallplatte je Seite (Ebene XZ), u = x, v = z. Achse bei (laenge, z_achse)."""
    xa, za = H["laenge"], R_RAD - H_FLANSCH
    x0 = H["rohr_x1"] + H["ep_t"]
    zo = H["rohr_z_oben"] + PS["rohr_d"] / 2 + 8
    zu = H["rohr_z_unten"] - PS["rohr_d"] / 2 - 8
    pts = [(x0, zu), (xa - 30, za - 35), (xa + 35, za - 35), (xa + 35, za + 35), (x0, zo)]
    w = cq.Workplane("XY").polyline(pts).close().extrude(H["ap_t"])
    # Fenster und Aufnahme für das tauschbare Ausfallende (3 x M6)
    w = w.cut(cq.Workplane("XY").center(xa, za).circle(22).extrude(H["ap_t"]))
    w = w.faces(">Z").workplane(origin=(0, 0, H["ap_t"])) \
        .pushPoints([(xa - 40, za + 20), (xa - 40, za - 20), (xa + 25, za + 25)]).hole(6.6)
    w = w.cut(cq.Workplane("XY").center((x0 + xa) / 2 - 20, (zo + zu) / 2 + 5)
              .rect(70, 50).extrude(H["ap_t"]).edges("|Z").fillet(15))
    return w


def ausfallende_flach():
    """Platzhalter Ausfallende 6 mm mit Achsschlitz 10,5 mm nach unten offen (Nabenmotor mit Drehmomentstütze)."""
    xa, za = H["laenge"], R_RAD - H_FLANSCH
    w = cq.Workplane("XY").center(xa - 10, za).rect(80, 70).extrude(H["ae_t"]).edges("|Z").fillet(8)
    w = w.cut(cq.Workplane("XY").center(xa, za - 25).rect(10.5, 50).extrude(H["ae_t"]))
    w = w.faces(">Z").workplane(origin=(0, 0, H["ae_t"])) \
        .pushPoints([(xa - 40, za + 20), (xa - 40, za - 20), (xa + 25, za + 25)]).hole(6.6)
    return w


def baugruppe():
    ft = PS["fl_t"]
    r = PS["rohr_d"] / 2
    teile = {}
    teile["flansch_vorn"] = stelle_flansch(flansch_heck(), 0)
    for s, seite in ((1, "links"), (-1, "rechts")):
        for zn, z in (("oben", H["rohr_z_oben"]), ("unten", H["rohr_z_unten"])):
            teile[f"rohr_{zn}_{seite}"] = cq.Workplane("YZ").center(s * H["rohr_y"], z) \
                .circle(r).circle(r - PS["rohr_t"]).extrude(H["rohr_x1"] - ft).translate((ft, 0, 0))
        ep = endplatte_flach()
        if s < 0:
            ep = ep.mirror("YZ")
        teile[f"endplatte_{seite}"] = stelle_flansch(ep, H["rohr_x1"])
        y_innen = s * H["einbaubreite"] / 2
        teile[f"ausfallplatte_{seite}"] = stelle_seitenblech(ausfallplatte_flach(), y_innen, H["ap_t"])
        teile[f"ausfallende_{seite}"] = stelle_seitenblech(
            ausfallende_flach(), s * (H["einbaubreite"] / 2 + H["ap_t"]), H["ae_t"])
    return teile


def main():
    OUT.mkdir(exist_ok=True)
    teile = baugruppe()
    asm = cq.Assembly(name="heckmodul_v0_1")
    ges = 0.0
    for n, w in teile.items():
        m = w.val().Volume() * RHO
        ges += m
        print(f"{n:22s} {m:8.2f}")
        asm.add(w, name=n)
    print(f"{'Summe':22s} {ges:8.2f}")
    asm.save(str(OUT / "heckmodul.step"))
    for n, w in (("flansch_heck", flansch_heck()), ("endplatte_heck", endplatte_flach()),
                 ("ausfallplatte_heck", ausfallplatte_flach()), ("ausfallende_heck", ausfallende_flach())):
        cq.exporters.export(w.section(), str(OUT / f"{n}.dxf"))


if __name__ == "__main__":
    main()
