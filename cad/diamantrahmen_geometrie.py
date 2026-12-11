"""Stackbike Solo-Rahmen klassisch (Diamantrahmen) v0.1: Geometrie und Rohrsatz.

Ein ganz normaler Trekking-Rahmen ohne Module und Flansche. Zuerst muss ein
Solo-Rad gut fahren, die Koppelbarkeit kommt danach.

ACHTUNG: Erster Entwurf, ungeprüft. Nicht bauen und fahren.

Koordinaten (mm): Ursprung Tretlagermitte, x nach vorn, y nach links, z nach oben.
Aus diesem Modul lesen das CAD-Skript (cad/diamantrahmen.py) und die
Festigkeitsrechnung (docs/berechnung/diamantrahmen.py) dieselben Zahlen.
"""

from math import radians, sin, cos, tan, sqrt, pi

# ---------------------------------------------------------------------------
# Eingabe: Geometrie (STARTWERTE, Größe M, Körpergröße ca. 172 bis 185 cm)
# ---------------------------------------------------------------------------
LAUFRAD_ETRTO = 622          # 28 Zoll
REIFEN_BREIT = 42            # mm, Freigang geprüft bis 42 mm (47 mm nur 2 mm Luft)
RAD_R = LAUFRAD_ETRTO / 2 + REIFEN_BREIT   # Radius mit Reifen ca. 353 mm

TRETLAGER_ABSENKUNG = 70     # Tretlager unter Achshöhe
KETTENSTREBE = 460           # Tretlager bis Hinterachse (lang genug für 42er Reifen neben runden Streben)
SITZWINKEL = 73.5            # Grad zur Waagerechten
SATTELROHR_CT = 530          # Tretlagermitte bis Oberkante Sattelrohr
LENKWINKEL = 71.0
STEUERROHR_L = 170
REACH = 390                  # Tretlager bis Oberkante Steuerrohr, waagerecht
GABEL_EINBAU = 410           # Achse bis Gabelkrone (Achs-Kronen-Maß), Starrgabel 1 1/8 Zoll mit Schutzblech
GABEL_VORLAUF = 45           # Offset
STEUERSATZ_UNTEN = 13        # Bauhöhe untere Schale + Konus (EC44)
# Stack folgt daraus, dass beide Achsen gleich hoch liegen:
STACK = (TRETLAGER_ABSENKUNG
         + sin(radians(LENKWINKEL)) * (STEUERROHR_L + STEUERSATZ_UNTEN + GABEL_EINBAU)
         - cos(radians(LENKWINKEL)) * GABEL_VORLAUF)

OBERROHR_UNTER_SATTELROHR_OBEN = 60   # Oberrohrachse unter Sattelrohr-Oberkante
OBERROHR_UNTER_STEUERROHR_OBEN = 28
UNTERROHR_UEBER_STEUERROHR_UNTEN = 32
SITZSTREBE_UNTER_OBERROHR = 18        # Sitzstreben treffen das Sattelrohr knapp unter dem Oberrohr

EINBAUBREITE_HINTEN = 135
KETTENSTREBE_Y_TRETLAGER = 22         # Strebenmitte am Tretlagergehäuse (seitlich), Optimum Reifen/Kettenblatt
SITZSTREBE_Y_SATTELROHR = 20
AUSFALL_Y = EINBAUBREITE_HINTEN / 2 + 4   # Mitte Ausfallplatte 8 mm

TRETLAGER_BREITE = 68        # BSA

# ---------------------------------------------------------------------------
# Rohrsatz: runde Edelstahlrohre nach EN 10220 (geschweißt EN 10217-7 oder
# nahtlos EN 10216-5). Werkstoff Referenz 1.4162, Nachbau 1.4404 (NORM 6).
# ---------------------------------------------------------------------------
ROHRSATZ = {
    # Name: (Außendurchmesser, Wand, Bemerkung)
    "Steuerrohr":     (48.3, 4.0, "Enden innen auf 44,0 für Steuersatz EC44/28,6, Gabel 1 1/8 Zoll gerade"),
    "Oberrohr":       (33.7, 2.6, ""),
    "Unterrohr":      (42.4, 2.6, "Hauptrohrmaß nach NORM 5, Wand 2,6 wegen ISO-Prüflast am Steuerrohr"),
    "Sattelrohr":     (42.4, 2.0, "ungeschlitzt; oben Hülse 38,4/27,2 x 140 aus Rundstab, 25 mm überstehend und dort geschlitzt"),
    "Tretlager":      (48.3, 8.0, "nahtlos EN 10216-5, 68 lang, innen BSA 1,37 x 24 tpi geschnitten"),
    "Kettenstrebe":   (21.3, 2.6, "je Seite, gerade; Kettenblatt höchstens 40 Z."),
    "Sitzstrebe":     (21.3, 2.0, "je Seite"),
    "Strebenbrücke":  (17.2, 2.0, "Sitz- und Kettenstrebenbrücke, Schutzblechbefestigung"),
}

RHO = 7.85e-6  # kg/mm³ (Duplex/Austenit 7,8 bis 8,0)


def rohr_flaeche(D, t):
    return pi / 4 * (D**2 - (D - 2 * t) ** 2)


def rohr_masse(name, L):
    D, t, _ = ROHRSATZ[name]
    return rohr_flaeche(D, t) * L * RHO


# ---------------------------------------------------------------------------
# Abgeleitete Punkte
# ---------------------------------------------------------------------------
def _p(x, z, y=0.0):
    return (float(x), float(y), float(z))


def punkte():
    """Alle Knotenpunkte des Rahmens (Achsmitten der Rohre), Dict name -> (x, y, z)."""
    P = {}
    P["TL"] = _p(0, 0)
    achs_z = TRETLAGER_ABSENKUNG
    hx = -sqrt(KETTENSTREBE**2 - TRETLAGER_ABSENKUNG**2)
    P["HA"] = _p(hx, achs_z)                      # Hinterachse Mitte

    a_s = radians(SITZWINKEL)
    us = (-cos(a_s), sin(a_s))                    # Sattelrohr-Richtung nach oben
    P["ST_oben"] = _p(us[0] * SATTELROHR_CT, us[1] * SATTELROHR_CT)

    a_h = radians(LENKWINKEL)
    uh = (-cos(a_h), sin(a_h))                    # Lenkachse nach oben
    nh = (sin(a_h), cos(a_h))                     # senkrecht dazu nach vorn
    P["SR_oben"] = _p(REACH, STACK)
    sr_u = (REACH - uh[0] * STEUERROHR_L, STACK - uh[1] * STEUERROHR_L)
    P["SR_unten"] = _p(*sr_u)
    # Vorderachse aus Gabel: Kronenpunkt minus Einbauhöhe längs der Achse, plus Vorlauf
    k = (sr_u[0] - uh[0] * STEUERSATZ_UNTEN, sr_u[1] - uh[1] * STEUERSATZ_UNTEN)
    P["Krone"] = _p(*k)
    # Achs-Kronen-Maß wird längs der Lenkachse gemessen (Näherung, üblich bei Starrgabeln):
    ax = k[0] - uh[0] * GABEL_EINBAU + nh[0] * GABEL_VORLAUF
    az = k[1] - uh[1] * GABEL_EINBAU + nh[1] * GABEL_VORLAUF
    P["VA"] = _p(ax, az)

    # Oberrohr: an Sattelrohr und Steuerrohr
    st_len_ot = SATTELROHR_CT - OBERROHR_UNTER_SATTELROHR_OBEN
    P["OR_hinten"] = _p(us[0] * st_len_ot, us[1] * st_len_ot)
    P["OR_vorn"] = _p(REACH - uh[0] * OBERROHR_UNTER_STEUERROHR_OBEN,
                      STACK - uh[1] * OBERROHR_UNTER_STEUERROHR_OBEN)
    # Unterrohr: Tretlager bis Steuerrohr
    P["UR_vorn"] = _p(sr_u[0] + uh[0] * UNTERROHR_UEBER_STEUERROHR_UNTEN,
                      sr_u[1] + uh[1] * UNTERROHR_UEBER_STEUERROHR_UNTEN)
    # Sitzstreben-Knoten am Sattelrohr
    ss = st_len_ot - SITZSTREBE_UNTER_OBERROHR
    P["SS_knoten"] = _p(us[0] * ss, us[1] * ss)

    # Seitliche Punkte (links +y, rechts -y)
    for s, sg in (("l", 1), ("r", -1)):
        P[f"KS_TL_{s}"] = (0.0, sg * KETTENSTREBE_Y_TRETLAGER, 0.0)  # auf der Gehäuseachse
        P[f"AF_{s}"] = (P["HA"][0], sg * AUSFALL_Y, achs_z)
        P[f"SS_ST_{s}"] = (P["SS_knoten"][0] - 8, sg * SITZSTREBE_Y_SATTELROHR, P["SS_knoten"][2] - 5)
    P["VA_l"] = (P["VA"][0], 50.0, P["VA"][2])
    P["VA_r"] = (P["VA"][0], -50.0, P["VA"][2])
    P["SATTEL"] = _p(us[0] * (SATTELROHR_CT + 190), us[1] * (SATTELROHR_CT + 190))  # Sitzhöhe ca. 720 ab TL
    return P


def kennzahlen():
    P = punkte()
    a_h = radians(LENKWINKEL)
    radstand = P["VA"][0] - P["HA"][0]
    frontcenter = sqrt(P["VA"][0] ** 2 + (P["VA"][2]) ** 2)
    nachlauf = (RAD_R * cos(a_h) - GABEL_VORLAUF) / sin(a_h)
    return dict(
        Radstand=radstand,
        Frontcenter=frontcenter,
        Nachlauf=nachlauf,
        Oberrohr_effektiv=REACH + STACK / tan(radians(SITZWINKEL)),
        Tretlagerhoehe=RAD_R - TRETLAGER_ABSENKUNG,
        Ueberstandshoehe_ca=RAD_R - TRETLAGER_ABSENKUNG + (P["OR_hinten"][2] + P["OR_vorn"][2]) / 2 + 17,
        Vorderachse_z=P["VA"][2],
    )


if __name__ == "__main__":
    for k, v in punkte().items():
        print(f"{k:10s} x={v[0]:8.1f} y={v[1]:7.1f} z={v[2]:8.1f}")
    for k, v in kennzahlen().items():
        print(f"{k:22s} {v:8.1f}")
