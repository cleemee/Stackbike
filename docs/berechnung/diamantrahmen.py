#!/usr/bin/env python3
"""
Stackbike Solo-Rahmen klassisch (Diamantrahmen) v0.1: Stabwerksrechnung.

ACHTUNG: Erste Schätzung, nicht geprüft. Lastannahmen sind Annahmen, siehe
docs/berechnung/diamantrahmen.md. Ersetzt keine FEM mit Schalenelementen, keine
Prüfung durch eine Fachperson und keinen Versuch. Nicht bauen und fahren.

Aufruf:  python3 docs/berechnung/diamantrahmen.py
Braucht numpy. Geometrie und Rohrsatz kommen aus cad/diamantrahmen_geometrie.py.

Modell: räumliches Stabwerk (Balken mit 6 Freiheitsgraden je Knoten).
Ausgewertet wird die Nennspannung am Rohrende, also an der Schweißnaht.
Kerbfall 40 wie beim Modulflansch (EN 1993-1-9, konservativ für ausgeklinkte
Rohrknoten ohne Nachbehandlung), γ_Mf = 1,35 und Ziel 70 % (E15).
"""

import os
import sys
from math import pi, sin, sqrt

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "cad"))
import diamantrahmen_geometrie as g  # noqa: E402

E_STAHL = 200e3   # MPa (Duplex ca. 200, Austenit 195)
G_STAHL = 77e3

# ---------------------------------------------------------------------------
# Lastannahmen
# ---------------------------------------------------------------------------
# Dauer (für "1000 Jahre", soll unter der Dauerfestigkeit bleiben, ~10^9 Lastwechsel)
SATTEL_1G = 650.0      # N, Fahrer 100 kg sitzend: Anteil Sattel
LENKER_1G = 250.0      # N, Anteil Lenker
DAUER_VERT = 0.5       # ± 0,5 g  -> Schwingbreite = 1 g
PEDAL_DAUER = 700.0    # N, Pedalkraft im Wechsel links/rechts (kräftiges Treten, Annahme)
HORIZ_DAUER = 200.0    # N, ± an der Vorderachse längs (Schlaglöcher, Bremsen), Annahme

# Prüflasten Rahmen nach ISO 4210-6 (City/Trekking). Werte aus der Erinnerung,
# vor dem Versuch gegen den Normtext prüfen (Issue #14).
ISO_PEDAL = (1000.0, 100_000)        # N, Lastwechsel
ISO_HORIZ = (450.0, 100_000)         # ± N an der Vorderachse
ISO_VERT = (1200.0, 50_000)          # N auf die Sattelstütze

KURBEL = 170.0
PEDAL_Y = 135.0                       # Pedalmitte seitlich
KETTENBLATT_Z = 40
RITZEL_Z = 18
KETTENLINIE = 47.5

# Dauerfestigkeit
DS_C = 40.0
DS_D = 0.737 * DS_C
GAMMA_MF = 1.35
ZIEL = 0.70
DS_ZUL = ZIEL * DS_D / GAMMA_MF       # 15,3 MPa


def teilkreis_r(z):
    return 12.7 / (2 * sin(pi / z))


# ---------------------------------------------------------------------------
# Querschnitte
# ---------------------------------------------------------------------------
def rohr_qs(D, t):
    d = D - 2 * t
    A = pi / 4 * (D**2 - d**2)
    I = pi / 64 * (D**4 - d**4)
    return dict(A=A, I=I, J=2 * I, W=I / (D / 2), Wt=2 * I / (D / 2), D=D, t=t)


STARR = rohr_qs(60, 10)      # starre Kopplungen (Sattelrohrradius, Steuersatz)


def qs(name):
    D, t, _ = g.ROHRSATZ[name]
    return rohr_qs(D, t)


# ---------------------------------------------------------------------------
# Modell aufbauen
# ---------------------------------------------------------------------------
def modell(rohrsatz=None):
    if rohrsatz:
        g.ROHRSATZ.update(rohrsatz)
    P = g.punkte()
    knoten = {}

    def k(name, xyz=None):
        if name not in knoten:
            knoten[name] = np.array(xyz if xyz is not None else P[name], float)
        return name

    k("TL_l", (0, g.KETTENSTREBE_Y_TRETLAGER, 0))
    k("TL_r", (0, -g.KETTENSTREBE_Y_TRETLAGER, 0))
    elem = []  # (a, b, qs, rohrname, auswerten)

    def e(a, b, q, name, auswerten=True):
        k(a)
        k(b)
        elem.append((a, b, q, name, auswerten))

    # Hauptrahmen
    e("SR_unten", "UR_vorn", qs("Steuerrohr"), "Steuerrohr")
    e("UR_vorn", "OR_vorn", qs("Steuerrohr"), "Steuerrohr")
    e("OR_vorn", "SR_oben", qs("Steuerrohr"), "Steuerrohr")
    e("OR_hinten", "OR_vorn", qs("Oberrohr"), "Oberrohr")
    e("TL", "UR_vorn", qs("Unterrohr"), "Unterrohr")
    e("TL", "SS_knoten", qs("Sattelrohr"), "Sattelrohr")
    e("SS_knoten", "OR_hinten", qs("Sattelrohr"), "Sattelrohr")
    e("OR_hinten", "ST_oben", qs("Sattelrohr"), "Sattelrohr")
    e("ST_oben", "SATTEL", rohr_qs(27.2, 2.0), "Sattelstütze", False)
    e("TL_l", "TL", qs("Tretlager"), "Tretlager")
    e("TL", "TL_r", qs("Tretlager"), "Tretlager")
    for s in "lr":
        e(f"TL_{s}", f"AF_{s}", qs("Kettenstrebe"), f"Kettenstrebe {s}")
        e("SS_knoten", f"SS_ST_{s}", STARR, "Kopplung", False)
        e(f"SS_ST_{s}", f"AF_{s}", qs("Sitzstrebe"), f"Sitzstrebe {s}")
        e(f"AF_{s}", "HA", rohr_qs(17, 3), "Achse", False)
    # Gabel (Stahl): Krone starr am Steuerrohr unten, Schaft im Steuerrohr
    e("SR_unten", "Krone", STARR, "Steuersatz", False)
    e("SR_oben", "SR_unten", rohr_qs(28.6, 2.0), "Gabelschaft", False)
    gabel = rohr_qs(28.0, 1.5)
    gabel2 = dict(gabel, A=2 * gabel["A"], I=2 * gabel["I"], J=2 * gabel["J"])
    e("Krone", "VA", gabel2, "Gabel", False)
    return knoten, elem


def lokale_achsen(a, b):
    x = b - a
    L = np.linalg.norm(x)
    x = x / L
    ref = np.array([0, 0, 1.0]) if abs(x[2]) < 0.9 else np.array([1.0, 0, 0])
    y = np.cross(ref, x)
    y /= np.linalg.norm(y)
    z = np.cross(x, y)
    return np.vstack([x, y, z]), L


def k_lokal(q, L):
    A, I, J = q["A"], q["I"], q["J"]
    E, G = E_STAHL, G_STAHL
    k = np.zeros((12, 12))
    ea, gj = E * A / L, G * J / L
    k[0, 0] = k[6, 6] = ea
    k[0, 6] = k[6, 0] = -ea
    k[3, 3] = k[9, 9] = gj
    k[3, 9] = k[9, 3] = -gj
    for (v, r, sgn) in ((1, 5, 1), (2, 4, -1)):
        c1, c2, c3, c4 = 12 * E * I / L**3, 6 * E * I / L**2, 4 * E * I / L, 2 * E * I / L
        v2, r2 = v + 6, r + 6
        k[v, v] = k[v2, v2] = c1
        k[v, v2] = k[v2, v] = -c1
        k[v, r] = k[r, v] = sgn * c2
        k[v, r2] = k[r2, v] = sgn * c2
        k[v2, r] = k[r, v2] = -sgn * c2
        k[v2, r2] = k[r2, v2] = -sgn * c2
        k[r, r] = k[r2, r2] = c3
        k[r, r2] = k[r2, r] = c4
    return k


def loese(knoten, elem, lasten):
    """lasten: dict knoten -> (Fx,Fy,Fz,Mx,My,Mz). Gibt Schnittkräfte je Element zurück."""
    namen = list(knoten)
    idx = {n: i for i, n in enumerate(namen)}
    ndof = 6 * len(namen)
    K = np.zeros((ndof, ndof))
    cache = []
    for a, b, q, _, _ in elem:
        R3, L = lokale_achsen(knoten[a], knoten[b])
        T = np.kron(np.eye(4), R3)
        kl = k_lokal(q, L)
        kg = T.T @ kl @ T
        dofs = np.r_[6 * idx[a]:6 * idx[a] + 6, 6 * idx[b]:6 * idx[b] + 6]
        K[np.ix_(dofs, dofs)] += kg
        cache.append((T, kl, dofs))
    F = np.zeros(ndof)
    for n, f in lasten.items():
        F[6 * idx[n]:6 * idx[n] + 6] += f
    # Lager: Hinterachse x,y,z,rx fest (Achse im Prüfstand eingespannt), Vorderachse y,z
    fest = [6 * idx["HA"] + i for i in (0, 1, 2, 3)] + [6 * idx["VA"] + i for i in (1, 2)]
    frei = np.setdiff1d(np.arange(ndof), fest)
    u = np.zeros(ndof)
    u[frei] = np.linalg.solve(K[np.ix_(frei, frei)], F[frei])
    return [kl @ (T @ u[dofs]) for T, kl, dofs in cache]


def kraft_moment(punkt, kraft, bezug):
    r = np.asarray(punkt, float) - np.asarray(bezug, float)
    f = np.asarray(kraft, float)
    return np.r_[f, np.cross(r, f)]


def lastfall_pedal(knoten, F, seite):
    """Pedal vorn waagerecht, Kraft F senkrecht nach unten; Kette hält gegen."""
    sg = 1 if seite == "r" else -1
    TL = knoten["TL"]
    last = kraft_moment((KURBEL, -sg * PEDAL_Y, 0), (0, 0, -F), TL)
    # Kettenzug: Kurbelmoment / Kettenblattradius, oberer Strang
    T = F * KURBEL / teilkreis_r(KETTENBLATT_Z)
    last += kraft_moment((0, -KETTENLINIE, teilkreis_r(KETTENBLATT_Z)), (-T, 0, 0), TL)
    # Gegenkraft am Ritzel (Laufrad als starr mit der Achse verbunden betrachtet)
    HA = knoten["HA"]
    last_ha = kraft_moment((HA[0], -KETTENLINIE, HA[2] + teilkreis_r(RITZEL_Z)), (T, 0, 0), HA)
    return {"TL": last, "HA": last_ha}


def lastfall_vertikal(knoten, sattel, lenker):
    return {"SATTEL": np.r_[0, 0, -sattel, 0, 0, 0], "SR_oben": np.r_[0, 0, -lenker, 0, 0, 0]}


def lastfall_horizontal(knoten, F):
    return {"VA": np.r_[F, 0, 0, 0, 0, 0]}


def spannungen(elem, kraefte):
    """Nennspannungen an beiden Enden: (σ aus N und M, τ aus Torsion) je Element."""
    out = []
    for (a, b, q, name, ausw), f in zip(elem, kraefte):
        res = []
        for off, sg in ((0, -1), (6, 1)):
            N = sg * f[off]
            T = f[off + 3]
            M = np.hypot(f[off + 4], f[off + 5])
            res.append((N / q["A"], M / q["W"], abs(T) / q["Wt"]))
        out.append(res)
    return out


def schwingbreite(elem, faelle_kraefte):
    """Größte Schwingbreite je Rohrende über alle Paare von Zuständen.
    Vektoriell: Differenz der Schnittkräfte zwischen zwei Zuständen."""
    br = []
    for i, (a, b, q, name, ausw) in enumerate(elem):
        best = [0.0, 0.0]
        for j, off in enumerate((0, 6)):
            for f1 in faelle_kraefte:
                for f2 in faelle_kraefte:
                    d = f1[i] - f2[i]
                    ds = abs(d[off]) / q["A"] + np.hypot(d[off + 4], d[off + 5]) / q["W"]
                    dt = abs(d[off + 3]) / q["Wt"]
                    best[j] = max(best[j], sqrt(ds**2 + 3 * dt**2))
        br.append(best)
    return br


def null(elem):
    return [np.zeros(12) for _ in elem]


def auswertung(rohrsatz=None, ausgabe=True):
    knoten, elem = modell(rohrsatz)
    kr = lambda last: loese(knoten, elem, last)  # noqa: E731

    # --- Dauer: Schwingbreiten der drei Anteile addieren (gleichzeitig möglich)
    vert = kr(lastfall_vertikal(knoten, SATTEL_1G * 2 * DAUER_VERT, LENKER_1G * 2 * DAUER_VERT))
    pr = kr(lastfall_pedal(knoten, PEDAL_DAUER, "r"))
    pl = kr(lastfall_pedal(knoten, PEDAL_DAUER, "l"))
    hp = kr(lastfall_horizontal(knoten, HORIZ_DAUER))
    hm = kr(lastfall_horizontal(knoten, -HORIZ_DAUER))
    b_vert = schwingbreite(elem, [vert, null(elem)])
    b_ped = schwingbreite(elem, [pr, pl, null(elem)])
    b_hor = schwingbreite(elem, [hp, hm])

    # --- ISO-Prüflasten: Lebensdauer an der Naht (Wöhlerlinie m = 3)
    iso = {}
    for name, faelle, n in (
        ("Treten", [kr(lastfall_pedal(knoten, ISO_PEDAL[0], "r")), kr(lastfall_pedal(knoten, ISO_PEDAL[0], "l"))], ISO_PEDAL[1]),
        ("Horizontal", [kr(lastfall_horizontal(knoten, ISO_HORIZ[0])), kr(lastfall_horizontal(knoten, -ISO_HORIZ[0]))], ISO_HORIZ[1]),
        ("Vertikal", [kr(lastfall_vertikal(knoten, ISO_VERT[0], 0)), null(elem)], ISO_VERT[1]),
    ):
        iso[name] = (schwingbreite(elem, faelle), n)

    zeilen = {}
    for i, (a, b, q, name, ausw) in enumerate(elem):
        if not ausw:
            continue
        for j, ende in enumerate((a, b)):
            d = b_vert[i][j] + b_ped[i][j] + b_hor[i][j]
            schl = name.replace(" l", "").replace(" r", "")
            key = (schl, ende.replace("_l", "").replace("_r", ""))
            iso_max = 0.0
            for nm, (br, n) in iso.items():
                ds_n = DS_C * (2e6 / n) ** (1 / 3) / GAMMA_MF
                iso_max = max(iso_max, br[i][j] / ds_n)
            alt = zeilen.get(key)
            neu = (d, b_vert[i][j], b_ped[i][j], b_hor[i][j], iso_max)
            if alt is None or neu[0] > alt[0]:
                zeilen[key] = neu

    if ausgabe:
        print("Stackbike Diamantrahmen v0.1, Stabwerk. ERSTE SCHÄTZUNG, ungeprüft.")
        print(f"Zulässige Dauer-Schwingbreite Naht: {ZIEL:.0%} x {DS_D:.1f}/{GAMMA_MF} = {DS_ZUL:.1f} MPa (Kerbfall {DS_C:.0f})")
        print(f"Dauerlasten: Sattel {SATTEL_1G:.0f} N + Lenker {LENKER_1G:.0f} N ±{DAUER_VERT} g, "
              f"Pedal {PEDAL_DAUER:.0f} N links/rechts, Vorderachse ±{HORIZ_DAUER:.0f} N")
        print()
        print(f"{'Rohr':14s} {'Ende':10s} {'Δσ vert':>8s} {'Δσ Treten':>9s} {'Δσ horiz':>8s} {'Δσ ges':>7s} {'Dauer':>6s} {'ISO':>5s}")
        for (rohr, ende), (d, v, p, h, im) in sorted(zeilen.items(), key=lambda kv: -kv[1][0]):
            print(f"{rohr:14s} {ende:10s} {v:8.1f} {p:9.1f} {h:8.1f} {d:7.1f} {d / DS_ZUL:6.0%} {im:5.0%}")
        print()
        print("Dauer: Anteil an der zulässigen Dauer-Schwingbreite (Ziel ≤ 100 %, also ≤ 70 % von Δσ_D/γ_Mf).")
        print("ISO: höchster Anteil an der zulässigen Schwingbreite für die Lastwechselzahl der ISO-Prüfung.")
        masse = 0.0
        laengen = {}
        for a, b, q, name, ausw in elem:
            if ausw:
                schl = name.replace(" l", "").replace(" r", "")
                laengen[schl] = laengen.get(schl, 0) + np.linalg.norm(knoten[b] - knoten[a])
        print()
        print("Rohrlängen (Achsmaß, ohne Brücken) und Masse:")
        for schl, L in laengen.items():
            m = g.rohr_masse(schl, L)
            masse += m
            print(f"  {schl:14s} {L:6.0f} mm  {m:5.2f} kg")
        print(f"  Rohre zusammen ca. {masse:.1f} kg, mit Ausfallplatten, Brücken, Hülse, Sockeln ca. {masse + 0.7:.1f} kg")
    return zeilen


if __name__ == "__main__":
    auswertung()
