"""Stackbike Solo-Rahmen klassisch (Diamantrahmen) v0.1, CadQuery-Modell.

ACHTUNG: Erster Entwurf, ungeprüft. Nicht bauen und fahren.

Aufruf:  python3 cad/diamantrahmen.py
Erzeugt cad/export/diamantrahmen.step
und docs/diamantrahmen-v0.1.png (Seitenansicht mit Hauptmaßen).

Rohre werden ausgeklinkt (Fischmaul): jedes Rohr wird am aufnehmenden Rohr
als Vollzylinder beschnitten. Geometrie und Rohrsatz: diamantrahmen_geometrie.py.
"""

import os
from math import radians, cos, sin

import cadquery as cq

import diamantrahmen_geometrie as g

HIER = os.path.dirname(os.path.abspath(__file__))
EXPORT = os.path.join(HIER, "export")
DOCS = os.path.join(HIER, "..", "docs")


def _vec(p):
    return cq.Vector(*p)


def _zyl(p0, p1, r, verl=0.0):
    a, b = _vec(p0), _vec(p1)
    d = (b - a).normalized()
    L = (b - a).Length
    return cq.Solid.makeCylinder(r, L + 2 * verl, a - d * verl, d)


def rohr(p0, p1, name, verl=0.0):
    D, t, _ = g.ROHRSATZ[name]
    return _zyl(p0, p1, D / 2, verl).cut(_zyl(p0, p1, D / 2 - t, verl + 1))


def voll(p0, p1, name, verl=0.0):
    D, _, _ = g.ROHRSATZ[name]
    return _zyl(p0, p1, D / 2, verl)


def _huelle(pts):
    """Konvexe Hülle (monotone chain), gegen den Uhrzeigersinn."""
    pts = sorted(set(pts))

    def kreuz(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    unten, oben = [], []
    for p in pts:
        while len(unten) >= 2 and kreuz(unten[-2], unten[-1], p) <= 0:
            unten.pop()
        unten.append(p)
    for p in reversed(pts):
        while len(oben) >= 2 and kreuz(oben[-2], oben[-1], p) <= 0:
            oben.pop()
        oben.append(p)
    return unten[:-1] + oben[:-1]


def ausfallplatte(seite):
    """Ausfallplatte 8 mm (Duplex 1.4462, Laser), Achsschlitz nach unten, IS2000 links."""
    P = g.punkte()
    ha = P["HA"]
    sg = 1 if seite == "l" else -1
    ks = P[f"KS_TL_{seite}"]
    ss = P[f"SS_ST_{seite}"]
    # Platte in der Ebene durch die Achse, liegt in x-z, Dicke in y
    pkt_k = (ha[0] + 0.12 * (ks[0] - ha[0]), ha[2] + 0.12 * (ks[2] - ha[2]))
    pkt_s = (ha[0] + 0.12 * (ss[0] - ha[0]), ha[2] + 0.12 * (ss[2] - ha[2]))
    pts = []
    for (cx, cz), r in (((ha[0], ha[2]), 24), (pkt_k, 14), (pkt_s, 13)):
        pts += [(cx + r * cos(radians(w)), cz + r * sin(radians(w))) for w in range(0, 360, 6)]
    huelle = _huelle(pts)
    sk = (cq.Sketch()
          .polygon(huelle + [huelle[0]])
          .push([(ha[0], ha[2] - 14)]).rect(10.2, 28, mode="s")
          .push([(ha[0], ha[2])]).circle(5.1, mode="s"))
    wp = cq.Workplane("XZ", origin=(0, sg * g.AUSFALL_Y + 4, 0)).placeSketch(sk).extrude(8)
    return wp.val()


def bauen():
    P = g.punkte()
    teile = {}
    # Steuerrohr und Tretlager zuerst (sie werden nicht beschnitten)
    sr = rohr(P["SR_unten"], P["SR_oben"], "Steuerrohr")
    sr_v = voll(P["SR_unten"], P["SR_oben"], "Steuerrohr", 50)
    tl_a = (0, g.TRETLAGER_BREITE / 2, 0)
    tl_b = (0, -g.TRETLAGER_BREITE / 2, 0)
    tl = rohr(tl_a, tl_b, "Tretlager")
    tl_v = voll(tl_a, tl_b, "Tretlager", 0)
    st = rohr(P["TL"], P["ST_oben"], "Sattelrohr", 0).cut(tl_v)
    st_v = voll(P["TL"], P["ST_oben"], "Sattelrohr", 0)
    ur = rohr(P["TL"], P["UR_vorn"], "Unterrohr", 40).cut(sr_v).cut(tl_v).cut(st_v)
    ur_v = voll(P["TL"], P["UR_vorn"], "Unterrohr", 0)
    orr = rohr(P["OR_hinten"], P["OR_vorn"], "Oberrohr", 40).cut(sr_v).cut(st_v)
    teile.update(Steuerrohr=sr, Tretlager=tl, Sattelrohr=st, Unterrohr=ur, Oberrohr=orr)

    for s in "lr":
        af = ausfallplatte(s)
        ks = rohr(P[f"KS_TL_{s}"], P[f"AF_{s}"], "Kettenstrebe", 30).cut(tl_v).cut(st_v).cut(ur_v)
        ks = ks.cut(af)  # Platte steckt im geschlitzten Strebenende
        ss = rohr(P[f"SS_ST_{s}"], P[f"AF_{s}"], "Sitzstrebe", 30).cut(st_v).cut(af)
        # Strebenenden hinter der Platte abschneiden
        box = cq.Solid.makeBox(200, 200, 200, cq.Vector(P["HA"][0] - 200, -100, P["HA"][2] - 100))
        ks = ks.cut(box)
        ss = ss.cut(box)
        teile[f"Kettenstrebe_{s}"] = ks
        teile[f"Sitzstrebe_{s}"] = ss
        teile[f"Ausfallplatte_{s}"] = af

    # Strebenbrücken
    def auf(a, b, f):
        return tuple(a[i] + f * (b[i] - a[i]) for i in range(3))
    sb_l = auf(P["SS_ST_l"], P["AF_l"], 0.12)
    sb_r = auf(P["SS_ST_r"], P["AF_r"], 0.12)
    teile["Sitzstrebenbruecke"] = rohr(sb_l, sb_r, "Strebenbrücke", 0)
    kb_l = auf(P["KS_TL_l"], P["AF_l"], 0.13)
    kb_r = auf(P["KS_TL_r"], P["AF_r"], 0.13)
    teile["Kettenstrebenbruecke"] = rohr(kb_l, kb_r, "Strebenbrücke", 0)
    return teile


def masse(teile):
    return sum(s.Volume() for s in teile.values()) * g.RHO


def bild(pfad):
    """Seitenansicht (von rechts) mit Laufrädern, Gabel und Hauptmaßen."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Circle, Polygon

    P = g.punkte()
    k = g.kennzahlen()
    fig, ax = plt.subplots(figsize=(12, 7.2), dpi=110)
    xz = lambda n: (P[n][0], P[n][2])  # noqa: E731

    for n in ("HA", "VA"):
        ax.add_patch(Circle(xz(n), g.RAD_R, fill=False, lw=6, color="#bbbbbb"))
        ax.add_patch(Circle(xz(n), g.LAUFRAD_ETRTO / 2, fill=False, lw=1, color="#999999"))
    rohre = [("TL", "ST_oben", "Sattelrohr"), ("TL", "UR_vorn", "Unterrohr"),
             ("OR_hinten", "OR_vorn", "Oberrohr"), ("SR_unten", "SR_oben", "Steuerrohr"),
             ("KS_TL_r", "AF_r", "Kettenstrebe"), ("SS_ST_r", "AF_r", "Sitzstrebe")]
    farbe = "#3b5b7a"
    def balken(p0, p1, D, **kw):
        import numpy as np
        a, b = np.array(p0, float), np.array(p1, float)
        d = (b - a) / np.linalg.norm(b - a)
        n = np.array([-d[1], d[0]]) * D / 2
        ax.add_patch(Polygon([a + n, b + n, b - n, a - n], closed=True, **kw))
    for a, b, name in rohre:
        balken(xz(a), xz(b), g.ROHRSATZ[name][0], color=farbe, alpha=0.9)
    ax.add_patch(Circle(xz("TL"), g.ROHRSATZ["Tretlager"][0] / 2, color=farbe))
    # Gabel und Sattelstütze
    balken(xz("Krone"), xz("VA"), 26, color="#999999")
    balken(xz("SR_oben"), (P["SR_oben"][0] - 0.33 * 40, P["SR_oben"][2] + 40), 28.6, color="#999999")
    balken(xz("ST_oben"), xz("SATTEL"), 27.2, color="#999999")
    balken((P["SATTEL"][0] - 150, P["SATTEL"][2] + 15), (P["SATTEL"][0] + 120, P["SATTEL"][2] + 15), 22, color="#444444")
    # Kurbel und Kettenblatt
    ax.add_patch(Circle((0, 0), 12.7 / (2 * sin(3.14159 / 40)), fill=False, lw=1.5, color="#555555"))
    ax.plot([0, 170 * cos(radians(-20))], [0, 170 * sin(radians(-20))], lw=4, color="#555555")
    ax.plot([-700, 1100], [-g.TRETLAGER_ABSENKUNG - g.RAD_R + g.TRETLAGER_ABSENKUNG * 0 + 0] * 2, color="k", lw=0.8)

    # Maße
    def mass(p0, p1, text, off=(0, 0), **kw):
        ax.annotate("", p1, p0, arrowprops=dict(arrowstyle="<->", lw=0.8, color="#c0392b"))
        ax.text((p0[0] + p1[0]) / 2 + off[0], (p0[1] + p1[1]) / 2 + off[1], text, color="#c0392b",
                ha="center", va="center", fontsize=9, **kw)
    boden = -g.RAD_R + g.TRETLAGER_ABSENKUNG
    mass((P["HA"][0], boden - 60), (P["VA"][0], boden - 60), f"Radstand {k['Radstand']:.0f}", (0, -18))
    mass((g.REACH + 330, 0), (g.REACH + 330, P["SR_oben"][2]), f"Stack {g.STACK:.0f}", (22, 60), rotation=90)
    ax.plot([0, g.REACH + 345], [0, 0], color="#c0392b", lw=0.5, ls=":")
    ax.plot([g.REACH, g.REACH + 345], [P["SR_oben"][2]] * 2, color="#c0392b", lw=0.5, ls=":")
    mass((0, P["SR_oben"][2] + 40), (g.REACH, P["SR_oben"][2] + 40), f"Reach {g.REACH:.0f}", (0, 16))
    mass((P["HA"][0], -110), (0, -110), f"Kettenstrebe {g.KETTENSTREBE:.0f} (schräg)", (0, -16))
    ax.text(P["SR_unten"][0] + 40, P["SR_unten"][2] - 40, f"Lenkwinkel {g.LENKWINKEL:.0f}°\nNachlauf {k['Nachlauf']:.0f}",
            fontsize=9, color="#c0392b")
    ax.text(-10, 330, f"Sitzwinkel {g.SITZWINKEL}°".replace(".", ","), fontsize=9, color="#c0392b", ha="left")
    ax.text(-200, -80, f"Tretlager {k['Tretlagerhoehe']:.0f} über Boden", fontsize=9, color="#c0392b", ha="right")
    ax.text(-780, 300, f"Oberrohr effektiv {k['Oberrohr_effektiv']:.0f}\nÜberstandshöhe ca. {k['Ueberstandshoehe_ca']:.0f}\n"
            f"Reifen bis {g.REIFEN_BREIT} mm, Kettenblatt bis 40 Z.\nRahmen ca. 7,7 kg (Edelstahl)", fontsize=9, va="top")

    zeilen = ["Rohrsatz (Edelstahl, EN 10220):"]
    for name, (D, t, _) in g.ROHRSATZ.items():
        zeilen.append(f"  {name:14s} {D:.1f} × {t:.1f}".replace(".", ","))
    ax.text(-780, 760, "\n".join(zeilen), family="monospace", fontsize=8.5, va="top")
    ax.set_title("Stackbike Solo-Rahmen klassisch v0.1 (Diamantrahmen, 28 Zoll, Größe M)\n"
                 "Erster Entwurf, ungeprüft. Nicht bauen und fahren.", fontsize=11)
    ax.set_aspect("equal")
    ax.set_xlim(-820, 1040)
    ax.set_ylim(boden - 110, 800)
    ax.axis("off")
    fig.tight_layout()
    fig.savefig(pfad)


if __name__ == "__main__":
    os.makedirs(EXPORT, exist_ok=True)
    teile = bauen()
    ges = cq.Compound.makeCompound(list(teile.values()))
    cq.exporters.export(cq.Workplane().add(ges), os.path.join(EXPORT, "diamantrahmen.step"))
    for name, s in sorted(teile.items()):
        print(f"{name:22s} {s.Volume() * g.RHO:6.2f} kg  gültig={s.isValid()}")
    print(f"Rahmen gesamt (Modell, ohne Sockel/Gewindeteile): {masse(teile):.2f} kg")
    # Durchdringungen prüfen: Hinterrad und Kettenblatt dürfen den Rahmen nicht schneiden
    P = g.punkte()
    rc = g.LAUFRAD_ETRTO / 2 + g.REIFEN_BREIT / 2
    reifen = cq.Solid.makeTorus(rc, g.REIFEN_BREIT / 2, _vec(P["HA"]), cq.Vector(0, 1, 0))
    blatt = cq.Solid.makeCylinder(12.7 / (2 * sin(3.14159265 / 40)) + 5, 4,
                                  cq.Vector(0, -g.KETTENSTREBE_Y_TRETLAGER * 0 - 47.5 - 2, 0), cq.Vector(0, 1, 0))
    for n, koerper in (("Hinterreifen 42", reifen), ("Kettenblatt 40 Z. mit Kette", blatt)):
        v = sum(s.intersect(koerper).Volume() for s in teile.values())
        print(f"Durchdringung {n}: {v:.1f} mm³")
    bild(os.path.join(DOCS, "diamantrahmen-v0.1.png"))
    print("geschrieben: cad/export/diamantrahmen.step, docs/diamantrahmen-v0.1.png")
