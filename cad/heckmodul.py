#!/usr/bin/env python3
"""
Stackbike Heckmodul v0.3, parametrisches Modell

ACHTUNG: Erster Entwurf, ungeprüft. Alle Maße sind Startwerte. Nicht bauen und fahren.

v0.2: Hinterbau wie beim Fahrrad aus Rundrohr. Je Seite eine obere und eine untere Strebe
26,9 x 2,6 vom Modulflansch (Normkontur plus seitliche "Ohren") zur Ausfallplatte.
Die Streben sind am Ende geschlitzt, die Ausfallplatte 8 mm steckt im Schlitz.
Strebenbrücke 26,9 x 2,0 zwischen den oberen Streben.
Die eigentlichen Ausfallenden sind angeschraubt und tauschbar (NORM 9), hier nur
Platzhalter mit Achsschlitz. Einbaubreite 135 mm (NORM 5), Nabenmotor.

Die Streben liegen seitlich außerhalb der Kette (Kettenlinie 47,5 mm, Strebe innen ab 58 mm).

Koordinaten: x längs nach hinten, 0 = Vorderseite Flansch. z = 0 Flanschmitte (345 mm über Boden).
Erzeugt cad/export/heckmodul.step und DXF für Flansch, Ausfallplatte und Ausfallende.
"""

import cadquery as cq
from sitzmodul import P as PS, RHO, OUT, flansch_flach, stelle_flansch, stelle_seitenblech
import rohr as R

H_FLANSCH = 345.0
R_RAD = 253.0

H = dict(
    laenge=450.0,        # Flansch-Vorderseite bis Hinterachse
    strebe="26,9x2,6",
    strebe_y=71.5,       # Mitte der Ausfallplatte (135/2 + 8/2)
    strebe_z_oben=85.0, strebe_z_unten=-90.0,   # am Flansch, weit auseinander (E15)
    ende_oben=(425.0, -68.0), ende_unten=(420.0, -108.0),  # Strebenenden an der Ausfallplatte (x, z)
    bruecke_x=80.0, bruecke="26,9x2,0",
    ap_t=8.0,            # Ausfallplatte
    einbaubreite=135.0,
    ae_t=6.0,            # Ausfallende (Tauschteil), außen angeschraubt
)


def flansch_heck():
    # Ohren verlängern nur die Bänder oben und unten nach außen. Die Taille (z = -55 ... +55)
    # bleibt ganz frei, dort läuft der obere Kettenstrang durch.
    y0 = PS["fl_taille_b"] / 2
    y1 = H["strebe_y"] + R.ROHRE[H["strebe"]][0] / 2 + 10
    zo0, zo1 = PS["fl_taille_h"] / 2, PS["fl_h"] / 2
    zu0, zu1 = -PS["fl_h"] / 2, -PS["fl_taille_h"] / 2
    ohren = [(s * y0, s * y1, zo0, zo1) for s in (1, -1)] + [(s * y0, s * y1, zu0, zu1) for s in (1, -1)]
    return flansch_flach(False, ohren)


def ausfallplatte_flach():
    """Ausfallplatte je Seite (Ebene XZ), u = x, v = z. Achse bei (laenge, z_achse).
    Steckt in den geschlitzten Strebenenden."""
    xa, za = H["laenge"], R_RAD - H_FLANSCH
    pts = [(385, -45), (385, -128), (xa + 10, -132), (xa + 35, za - 30), (xa + 35, za + 30), (xa - 10, -42)]
    w = cq.Workplane("XY").polyline(pts).close().extrude(H["ap_t"]).edges("|Z").fillet(8)
    w = w.cut(cq.Workplane("XY").center(xa, za).circle(22).extrude(H["ap_t"]))
    w = w.copyWorkplane(cq.Workplane("XY", origin=(0, 0, H["ap_t"]))) \
        .pushPoints([(xa - 40, za + 20), (xa - 40, za - 20), (xa + 25, za + 25)]).hole(6.6)
    return w


def ausfallende_flach():
    """Platzhalter Ausfallende 6 mm mit Achsschlitz 10,5 mm nach unten offen (Nabenmotor mit Drehmomentstütze)."""
    xa, za = H["laenge"], R_RAD - H_FLANSCH
    w = cq.Workplane("XY").center(xa - 10, za).rect(80, 70).extrude(H["ae_t"]).edges("|Z").fillet(8)
    w = w.cut(cq.Workplane("XY").center(xa, za - 25).rect(10.5, 50).extrude(H["ae_t"]))
    w = w.copyWorkplane(cq.Workplane("XY", origin=(0, 0, H["ae_t"]))) \
        .pushPoints([(xa - 40, za + 20), (xa - 40, za - 20), (xa + 25, za + 25)]).hole(6.6)
    return w


def baugruppe():
    ft = PS["fl_t"]
    teile = {}
    teile["flansch_vorn"] = stelle_flansch(flansch_heck(), 0)
    vorn = R.halbraum_x(ft, -1)
    y = H["strebe_y"]
    oben_voll = []
    for s, seite in ((1, "links"), (-1, "rechts")):
        ap = stelle_seitenblech(ausfallplatte_flach(), s * H["einbaubreite"] / 2, H["ap_t"])
        teile[f"ausfallplatte_{seite}"] = ap
        teile[f"ausfallende_{seite}"] = stelle_seitenblech(
            ausfallende_flach(), s * (H["einbaubreite"] / 2 + H["ap_t"]), H["ae_t"])
        for zn, z0, (x1, z1) in (("oben", H["strebe_z_oben"], H["ende_oben"]),
                                 ("unten", H["strebe_z_unten"], H["ende_unten"])):
            p0, p1 = (0, s * y, z0), (x1, s * y, z1)
            teile[f"strebe_{zn}_{seite}"] = R.rohr(p0, p1, H["strebe"]).cut(vorn).cut(ap)  # Schlitz
            if zn == "oben":
                oben_voll.append(R.voll(p0, p1, H["strebe"], 20))
    # Strebenbrücke zwischen den oberen Streben
    zb = H["strebe_z_oben"] + (H["ende_oben"][1] - H["strebe_z_oben"]) * H["bruecke_x"] / H["ende_oben"][0]
    br = R.rohr((H["bruecke_x"], y, zb), (H["bruecke_x"], -y, zb), H["bruecke"])
    for v in oben_voll:
        br = br.cut(v)
    teile["strebenbruecke"] = br
    return teile


def main():
    OUT.mkdir(exist_ok=True)
    teile = baugruppe()
    asm = cq.Assembly(name="heckmodul_v0_3")
    ges = 0.0
    for n, w in teile.items():
        m = w.val().Volume() * RHO
        ges += m
        print(f"{n:22s} {m:8.2f}")
        asm.add(w, name=n)
    print(f"{'Summe':22s} {ges:8.2f}")
    asm.save(str(OUT / "heckmodul.step"))
    for n, w in (("flansch_heck", flansch_heck()),
                 ("ausfallplatte_heck", ausfallplatte_flach()), ("ausfallende_heck", ausfallende_flach())):
        cq.exporters.export(w.section(), str(OUT / f"{n}.dxf"))


if __name__ == "__main__":
    main()
