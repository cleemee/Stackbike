#!/usr/bin/env python3
"""
Stackbike Solo-Rad v0.3: Front + Sitzmodul + Heck zusammengesetzt

ACHTUNG: Erster Entwurf, ungeprüft. Nicht bauen und fahren.

- setzt die drei Module an ihren Flanschen zusammen
- prüft, ob Kette (44 Zähne vorn, 11 bis 32 Zähne hinten, Kettenlinie 47,5 mm,
  Schaltwerk) und Laufräder irgendwo am Rahmen anstoßen
- gibt die Rahmenmasse und die wichtigsten Geometriemaße aus
- schreibt cad/export/solorad.step (Rahmen plus Laufräder als Hüllkörper)

Koordinaten: x nach hinten, 0 = Vorderachse; y nach links; z nach oben, 0 = Boden.
"""

from math import hypot, tan, radians, asin, cos, sin, atan2
import cadquery as cq
import sitzmodul as S
import frontmodul as F
import heckmodul as Hk

H_FL = 345.0
X_SITZ = F.F["laenge"]                     # Flansch Front/Sitz
X_HECK = X_SITZ + S.P["laenge"]            # Flansch Sitz/Heck
X_HA = X_HECK + Hk.H["laenge"]             # Hinterachse
Z_ACHSE = F.R_RAD
KETTENLINIE = 47.5


def rahmen():
    teile = {}
    for prefix, mod, dx in (("front", F, 0.0), ("sitz", S, X_SITZ), ("heck", Hk, X_HECK)):
        t = mod.baugruppe()
        t = t[0] if isinstance(t, tuple) else t
        for n, w in t.items():
            teile[f"{prefix}_{n}"] = w.translate((dx, 0, H_FL))
    return teile


def zahnrad_r(z):
    return 12.7 / (2 * sin(radians(180 / z)))


def kette(ritzel):
    """Kettenstränge als dünne Quader (10 mm breit, 8 mm hoch) auf der rechten Seite."""
    bb = (X_SITZ + S.P["tl_x"], H_FL + S.P["tl_z"])
    ha = (X_HA, Z_ACHSE)
    rv, rh = zahnrad_r(44), zahnrad_r(ritzel)
    jockey = (X_HA - 10, Z_ACHSE - 90)   # unteres Schaltwerksröllchen (Annahme)
    straenge = [((bb[0], bb[1] + rv), (ha[0], ha[1] + rh)),
                ((bb[0] + 20, bb[1] - rv), jockey)]
    solids = []
    for (x0, z0), (x1, z1) in straenge:
        L = hypot(x1 - x0, z1 - z0)
        ang = atan2(z1 - z0, x1 - x0)
        b = cq.Workplane("XY").box(L, 10, 8, centered=(False, True, True)) \
            .rotate((0, 0, 0), (0, 1, 0), -ang * 180 / 3.14159265) \
            .translate((x0, -KETTENLINIE, z0))
        solids.append(b)
    return solids


def laufraeder():
    r = []
    for x in (0.0, X_HA):
        r.append(cq.Workplane("XZ").center(x, Z_ACHSE).circle(F.R_RAD).extrude(28, both=True))
    return r


def main():
    S.OUT.mkdir(exist_ok=True)
    teile = rahmen()
    masse = {"front": 0.0, "sitz": 0.0, "heck": 0.0}
    for n, w in teile.items():
        masse[n.split("_")[0]] += w.val().Volume() * S.RHO
    print("Rahmenmasse (Duplex, ohne Schrauben, ohne Gabel):")
    for k, v in masse.items():
        print(f"  {k:6s} {v:5.1f} kg")
    print(f"  Summe  {sum(masse.values()):5.1f} kg")

    rahmen_c = cq.Compound.makeCompound([w.val() for w in teile.values()])
    print("Kollisionsprüfung (Schnittvolumen in mm³, 0 = frei):")
    for z in (11, 28, 32):
        for i, k in enumerate(kette(z)):
            v = k.val().intersect(rahmen_c).Volume()
            print(f"  Kette {'oben' if i == 0 else 'unten'}, Ritzel {z} Z.: {v:.0f}")
    for i, rad in enumerate(laufraeder()):
        v = rad.val().intersect(rahmen_c).Volume()
        print(f"  Laufrad {'vorn' if i == 0 else 'hinten'} (Hüllkörper 56 mm breit): {v:.0f}")

    sr_a = radians(S.P["sr_winkel"])
    bb = (X_SITZ + S.P["tl_x"], H_FL + S.P["tl_z"])
    u, o, d = F.steuerrohr_punkte()
    print("Geometrie:")
    print(f"  Radstand {X_HA:.0f} mm, Tretlagerhöhe {bb[1]:.0f} mm, Flanschmitte {H_FL:.0f} mm über Boden")
    print(f"  Lenkwinkel {F.F['lenkwinkel']:.0f}°, Sitzwinkel {S.P['sr_winkel']:.0f}°")
    print(f"  Steuerrohr oben: x = {o[0]:.0f}, Höhe {o[1] + H_FL:.0f} mm")
    print(f"  Sattelrohr oben: {(S.P['sr_z_oben'] - S.P['tl_z']) / sin(sr_a):.0f} mm ab Tretlagermitte")
    print(f"  Tretlager hinter Vorderachse {bb[0]:.0f} mm, vor Hinterachse {X_HA - bb[0]:.0f} mm")

    asm = cq.Assembly(name="solorad_v0_3")
    for n, w in teile.items():
        asm.add(w, name=n)
    for i, rad in enumerate(laufraeder()):
        asm.add(rad, name=f"laufrad_huelle_{'vorn' if i == 0 else 'hinten'}", color=cq.Color(0.2, 0.2, 0.2, 0.3))
    asm.save(str(S.OUT / "solorad.step"))


if __name__ == "__main__":
    main()
