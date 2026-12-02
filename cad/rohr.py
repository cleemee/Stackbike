"""Hilfsfunktionen für Rundrohre zwischen zwei Punkten (Stackbike CAD).

Rohre werden zu lang erzeugt und dann an Flanschen (Halbräume) und an anderen Rohren
(Vollzylinder, "Fischmaul") beschnitten. So entspricht die Masse ungefähr dem
zugeschnittenen Rohr.
"""

from math import sqrt, acos, degrees
import cadquery as cq

# Rundrohre nach EN 10220 / EN 10217-7 (Edelstahl), die im Rahmen vorkommen
ROHRE = {
    "48,3x4,0": (48.3, 4.0),   # Gurtrohre an den Flanschen (Naht höchstens 70 % der Dauerfestigkeit, E15)
    "42,4x3,2": (42.4, 3.2),
    "42,4x2,0": (42.4, 2.0),   # Sattelrohr, Handlaufmaß
    "42,4x5,0": (42.4, 5.0),   # Steuerrohr, innen auf 34,0 ausgedreht
    "60,3x2,9": (60.3, 2.9),   # Tretlagergehäuse (Exzenter-Einsatz)
    "60,3x5,0": (60.3, 5.0),   # Steuerrohr, innen auf 49,6 für Steuersatzschalen EC49
    "26,9x2,6": (26.9, 2.6),   # Hinterbaustreben
    "26,9x2,0": (26.9, 2.0),   # Diagonalen, Strebenbrücke
}


def _richtung(p0, p1):
    d = [p1[i] - p0[i] for i in range(3)]
    L = sqrt(sum(c * c for c in d))
    return [c / L for c in d], L


def _zylinder(p0, p1, r, verl=0.0):
    (dx, dy, dz), L = _richtung(p0, p1)
    start = cq.Vector(p0[0] - dx * verl, p0[1] - dy * verl, p0[2] - dz * verl)
    return cq.Solid.makeCylinder(r, L + 2 * verl, start, cq.Vector(dx, dy, dz))


def rohr(p0, p1, groesse, verl=0.0):
    """Hohles Rundrohr von p0 nach p1 (Achspunkte), optional an beiden Enden verlängert."""
    d, t = ROHRE[groesse]
    aussen = _zylinder(p0, p1, d / 2, verl)
    innen = _zylinder(p0, p1, d / 2 - t, verl + 1)
    return cq.Workplane("XY").add(aussen.cut(innen))


def voll(p0, p1, groesse, verl=0.0):
    """Vollzylinder mit Außendurchmesser, zum Ausklinken anderer Rohre."""
    d, _ = ROHRE[groesse]
    return cq.Workplane("XY").add(_zylinder(p0, p1, d / 2, verl))


def halbraum_x(x, richtung):
    """Großer Quader für x < x0 (richtung=-1) oder x > x0 (richtung=+1)."""
    g = 5000
    return cq.Workplane("XY").box(g, g, g).translate((x + richtung * g / 2, 0, 0))


def laenge(p0, p1):
    return _richtung(p0, p1)[1]
