#!/usr/bin/env python3
"""
Stackbike: Überschlagsrechnung Modulflansch (Issue #1)

ACHTUNG: Erste Schätzung, nicht geprüft. Alle Lastannahmen sind Annahmen
(siehe Abschnitt "Annahmen" unten und docs/berechnung/modulflansch.md).
Das ersetzt keine FEM-Rechnung, keine Prüfung durch eine Fachperson und
keinen Versuch. Nichts davon bauen und fahren.

Aufruf:  python3 docs/berechnung/modulflansch.py
Nur Python-Standardbibliothek, keine weiteren Pakete.

Koordinaten: x längs nach hinten (vom Vorderrad-Aufstandspunkt), z nach oben,
y quer. Einheiten im Code: N, mm, MPa, sofern nicht anders angegeben.
"""

from math import pi, sqrt, hypot

G = 9.81  # m/s²

# ---------------------------------------------------------------------------
# Annahmen: Geometrie der Module (STARTWERTE)
# ---------------------------------------------------------------------------
L_FRONT = 450   # mm, Vorderachse bis Flansch Front/nächstes Modul
L_SITZ = 600    # mm, Flansch bis Flansch
L_LADE = 800    # mm, Flansch bis Flansch
L_HECK = 450    # mm, Flansch bis Hinterachse
H_FLANSCH = 345  # mm, Höhe der Flanschmitte über Boden

RIDER_KG = 100   # Auslegungsgewicht pro Fahrer (wie ISO 4210)
RIDER_H = 1000   # mm, Schwerpunkthöhe Fahrer
CARGO_LADE_KG = 100   # Lastenrad: Ladung auf dem Lademodul
CARGO_LADE_H = 550
GEPAECK_HECK_KG = 20  # Gepäckträger am Heck, alle Konfigurationen
GEPAECK_H = 650

# Eigengewichte der Module inkl. Anbauteile (grob)
M_FRONT, M_SITZ, M_LADE, M_HECK = 6.0, 4.0, 5.0, 9.0  # kg (Heck mit Nabenmotor)


def config(name, modules, extra=()):
    """modules: Liste wie ['F', 'S', 'L', 'S', 'H']. Gibt Massenpunkte,
    Flanschpositionen und Radstand zurück. extra: zusätzliche Massen (kg, x, h)."""
    x = 0.0
    masses = []
    flanges = []
    for i, m in enumerate(modules):
        if m == 'F':
            masses.append((M_FRONT, L_FRONT * 0.5, 450))
            x = L_FRONT
        elif m == 'S':
            masses.append((M_SITZ, x + L_SITZ / 2, 450))
            masses.append((RIDER_KG, x + L_SITZ / 2, RIDER_H))
            x += L_SITZ
        elif m == 'L':
            masses.append((M_LADE, x + L_LADE / 2, 450))
            masses.append((CARGO_LADE_KG, x + L_LADE / 2, CARGO_LADE_H))
            x += L_LADE
        elif m == 'H':
            masses.append((M_HECK, x + L_HECK * 0.7, 350))
            masses.append((GEPAECK_HECK_KG, x + L_HECK, GEPAECK_H))
            x += L_HECK
        if i < len(modules) - 1:
            flanges.append(x)
    for e in extra:
        masses.append(e)
    return dict(name=name, masses=masses, flanges=flanges, L=x)


CONFIGS = [
    config("Solo", list("FSH")),
    config("Lastenrad", list("FLSH")),
    config("Tandem", list("FSSH")),
    config("Tridem", list("FSSSH")),
    # Vierrad, ein Strang: Fahrer + halbe Ladung (50 kg) zwischen den Hinterrädern
    config("Vierrad-Strang", list("FSH"), extra=[(50, L_FRONT + L_SITZ + 150, 450)]),
]


def section_loads(cfg, xs, nz=1.0, ax=0.0):
    """Schnittlasten am Flansch x = xs (Rückwärtiger Freischnitt).
    nz: Vertikal-Lastvielfaches, ax: Verzögerung in g (nur Vorderradbremse).
    Gibt (M_sag [Nmm], V [N], N [N]) zurück. M > 0 = Durchbiegung nach unten."""
    L = cfg["L"]
    ms = cfg["masses"]
    # Hinterrad-Aufstandskraft aus Momentengleichgewicht um Vorderrad-Aufstandspunkt
    Rr = (sum(m * G * nz * x for m, x, h in ms) - sum(m * G * ax * h for m, x, h in ms)) / L
    Rr = max(Rr, 0.0)  # Hinterrad hebt nicht ab (sonst Grenzfall)
    M = Rr * (L - xs)
    V = Rr
    N = 0.0
    for m, x, h in ms:
        if x > xs:
            M -= m * G * nz * (x - xs)
            M += m * G * ax * (h - H_FLANSCH)   # Trägheitskraft nach vorn, oberhalb des Flanschs
            V -= m * G * nz
            N -= m * G * ax                      # Druck im Flansch
    return M, V, N


# ---------------------------------------------------------------------------
# Querschnitt am Flansch: 2 Rohre übereinander + 2 Seitenbleche (Kasten)
# ---------------------------------------------------------------------------
def tube(D, t):
    A = pi / 4 * (D**2 - (D - 2 * t)**2)
    I = pi / 64 * (D**4 - (D - 2 * t)**4)
    return A, I


def box_section(D=48.3, t=4.0, e=75.0, t_side=0.0, h_side=None):
    """Zwei Rohre bei z = ±e in y = 0, Seitenbleche tangential (y = ±D/2),
    Höhe h_side (Standard 2e), an den Flansch geschweißt."""
    if h_side is None:
        h_side = 2 * e
    A_t, I_t = tube(D, t)
    I = 2 * (I_t + A_t * e**2) + 2 * t_side * h_side**3 / 12
    A = 2 * A_t + 2 * t_side * h_side
    z_max = e + D / 2
    return dict(A=A, I=I, W=I / z_max, z_max=z_max)


# ---------------------------------------------------------------------------
# Flansch und Schrauben
# ---------------------------------------------------------------------------
FL_B, FL_H, FL_T = 110.0, 220.0, 8.0       # Flanschplatte B x H x t
BOLT_Y, BOLT_Z = 40.0, 90.0                 # Schrauben bei (±40, ±90)
PIN_Z = 40.0                                # Passstifte bei (0, ±40)

# Schraube M8, A4-80 (ISO 3506), Feingewinde nein
M8 = dict(d=8.0, P=1.25, d2=7.188, d3=6.466, As=36.6, Rp=600.0, dw=13.0, dh=9.0)
MU_G = MU_K = 0.12    # mit Montagepaste; trocken frisst Edelstahl (NORM 6)
MU_T = 0.20           # Reibung in der Trennfuge Edelstahl/Edelstahl, blank, trocken
ALPHA_A = 1.6         # Anziehfaktor Drehmomentschlüssel
NU = 0.9              # Ausnutzung der Streckgrenze beim Anziehen
F_Z_EMBED = 2000.0    # N, Setzverlust (ca. 8 µm bei ~4 µm/kN Nachgiebigkeit)
PHI_N = 0.10          # Kraftverhältnis, konservativ


def preload(s=M8, muG=MU_G, muK=MU_K):
    d0 = (s["d2"] + s["d3"]) / 2
    k = 1.5 * s["d2"] / d0 * (s["P"] / (pi * s["d2"]) + 1.155 * muG)
    F_Mzul = s["As"] * NU * s["Rp"] / sqrt(1 + 3 * k**2)
    D_Km = (s["dw"] + s["dh"]) / 2
    M_A = F_Mzul * (0.16 * s["P"] + 0.58 * s["d2"] * muG + D_Km / 2 * muK)  # Nmm
    return F_Mzul, M_A


# Ermüdung Schweißnaht Rohr/Flansch: EN 1993-1-9, Tab. 8.6,
# Rundhohlprofil mit Kehlnaht an Zwischenplatte, t <= 8 mm: Kerbfall 40
DS_C = 40.0
DS_D = 0.737 * DS_C    # Dauerfestigkeit bei 5e6 Lastwechseln (konstante Amplitude)
GAMMA_MF = 1.35        # sicherheitsrelevant, nicht schadenstolerant
ZIEL_AUSNUTZUNG = 0.70 # E15: zusätzliche Reserve über γ_Mf hinaus
FY_ROHR = 450.0        # 1.4162 Rp0.2 (Rohr, Annahme)
FY_BLECH = 460.0       # 1.4462 Rp0.2 Warmband/Blech
GAMMA_M = 1.1

# Lastfälle (Annahmen, siehe .md)
LF_DAUER_AMPL = 0.5    # Dauer: 1,0 g ± 0,5 g, also Schwingbreite = Moment bei 1 g
LF_BORD_NZ = 3.0       # Bordsteinkante: 3 g senkrecht
LF_BREMS = dict(nz=1.0, ax=0.7)   # Vollbremsung vorn
MX_DAUER = 150e3       # Nmm, Torsion Wechsel (Pedalkraft, Querversatz), ±
MX_EXTREM = 600e3      # Nmm, Torsion extrem (seitlich hängende Last, Schlagloch)
MZ_EXTREM = 800e3      # Nmm, Seitenbiegung extrem (Seitenkraft Vierrad in Kurve)


# ---------------------------------------------------------------------------
# Vierrad: Radlastverlagerung in der Kurve (Issue #5 liefert später echte Werte)
# ---------------------------------------------------------------------------
SPUR = 700.0          # mm, Abstand der Stränge
H_SP_VIERRAD = 800.0  # mm, Schwerpunkthöhe des ganzen Fahrzeugs (Annahme)
AY_DAUER = 0.3        # g, häufige Kurvenfahrt, links und rechts im Wechsel
AY_EXTREM = 0.6       # g, nahe der Kippgrenze
# Querträger am Sitzmodul: vorn starr, hinten Drehgelenk (NORM 8)
X_QT = (L_FRONT + 50, L_FRONT + L_SITZ - 50)


def vierrad_kurve(cfg, xs, ay):
    """Zusatzmoment am Flansch xs im kurvenäußeren Strang durch Radlastverlagerung.
    Die Zusatzkraft kommt über die beiden Querträger je zur Hälfte ins Sitzmodul."""
    m_ges = 2 * sum(m for m, x, h in cfg["masses"])
    dF = m_ges * G * ay * H_SP_VIERRAD / SPUR
    L = cfg["L"]
    Rr = sum(dF / 2 * x for x in X_QT) / L
    M = Rr * (L - xs) - sum(dF / 2 * (x - xs) for x in X_QT if x > xs)
    return M, dF


def main():
    out = []
    p = out.append
    sec = box_section()
    p("=== Querschnitt am Flansch, Rohrrahmen v0.3: 2 Rohre 48,3x4,0 bei z=±75 ===")
    p(f"Ziel E15 (1000-Jahre-Rahmen): Ausnutzung jeder Flanschnaht höchstens {ZIEL_AUSNUTZUNG*100:.0f} %")
    p(f"A = {sec['A']:.0f} mm²,  I = {sec['I']/1e6:.3f}e6 mm⁴,  W = {sec['W']:.0f} mm³")
    p(f"Zulässige Schwingbreite Naht: Δσ_D/γ_Mf = {DS_D:.1f}/{GAMMA_MF} = {DS_D/GAMMA_MF:.1f} MPa")
    p("")

    F_Mzul, M_A = preload()
    F_Vmin = F_Mzul / ALPHA_A - F_Z_EMBED
    F_02 = M8["As"] * M8["Rp"]
    p("=== Schraube M8 A4-80, μ = 0,12 mit Montagepaste ===")
    p(f"Montagevorspannkraft max F_M,zul = {F_Mzul/1e3:.1f} kN, Anzugsmoment M_A = {M_A/1e3:.1f} Nm")
    p(f"Mindest-Vorspannkraft nach Setzen F_V,min = {F_Vmin/1e3:.1f} kN (α_A = {ALPHA_A})")
    p(f"Streckgrenzkraft F_0,2 = {F_02/1e3:.1f} kN")
    p("")

    lever_my = BOLT_Z + FL_H / 2      # Kippkante Unterkante -> obere Schrauben
    lever_mz = BOLT_Y + FL_B / 2
    r_bolt = hypot(BOLT_Y, BOLT_Z)

    worst = {}
    p("=== Schnittlasten je Flansch (Moment in Nm, Querkraft in N) ===")
    p(f"{'Konfiguration':16s} {'Flansch x':>9s} {'M 1g':>7s} {'V 1g':>6s} {'M 3g':>7s} {'M Bremse':>8s} "
      f"{'Δσ Naht':>8s} {'Ausn.':>6s}")
    for cfg in CONFIGS:
        for xs in cfg["flanges"]:
            M1, V1, _ = section_loads(cfg, xs, 1.0)
            M3, V3, _ = section_loads(cfg, xs, LF_BORD_NZ)
            Mb, Vb, Nb = section_loads(cfg, xs, **LF_BREMS)
            dM = 2 * LF_DAUER_AMPL * M1
            ds = dM / sec["W"]
            util = ds / (DS_D / GAMMA_MF)
            p(f"{cfg['name']:16s} {xs:9.0f} {M1/1e3:7.0f} {V1:6.0f} {M3/1e3:7.0f} {Mb/1e3:8.0f} "
              f"{ds:7.1f}  {util*100:5.0f}%")
            for k, v in (("M1", abs(M1)), ("V1", abs(V1)), ("M3", abs(M3)), ("Mb", abs(Mb)),
                         ("V3", abs(V3)), ("Nb", abs(Nb))):
                if v > worst.get(k, (0,))[0]:
                    worst[k] = (v, cfg["name"], xs)
    p("")

    # --- Schrauben: Dauerlast, ohne Klaffen
    for label, names in (("alle Konfigurationen", None), ("ohne Tridem", ("Solo", "Lastenrad", "Tandem", "Vierrad-Strang"))):
        M1max = max(abs(section_loads(c, xs, 1.0)[0]) for c in CONFIGS for xs in c["flanges"]
                    if names is None or c["name"] in names)
        Mmax_dauer = (1 + LF_DAUER_AMPL) * M1max
        FA = Mmax_dauer / (2 * lever_my)
        F_KR = F_Vmin - (1 - PHI_N) * FA
        dFS = PHI_N * 2 * LF_DAUER_AMPL * M1max / (2 * lever_my)
        sa = dFS / 2 / M8["As"]
        p(f"=== Schraube, Dauerlast, {label}: M_max = {Mmax_dauer/1e3:.0f} Nm ===")
        p(f"Zusatzkraft obere Schraube F_A = {FA/1e3:.2f} kN, Restklemmkraft F_KR = {F_KR/1e3:.2f} kN "
          f"({'kein Klaffen' if F_KR > 0 else 'KLAFFT'})")
        p(f"Spannungsausschlag Schraube σ_a = {sa:.1f} MPa (Dauerfestigkeit gerollt, A4 ca. 40 MPa)")
        # Rutschen: Querkraft + Torsion
        V_d = (1 + LF_DAUER_AMPL) * max(abs(section_loads(c, xs, 1.0)[1]) for c in CONFIGS for xs in c["flanges"]
                                        if names is None or c["name"] in names)
        Q_bolt = V_d / 4 + MX_DAUER / (4 * r_bolt)
        R_bolt = MU_T * F_KR
        p(f"Rutschen: Querkraft je Schraube {Q_bolt/1e3:.2f} kN <= μ·F_KR = {R_bolt/1e3:.2f} kN "
          f"({'hält' if Q_bolt <= R_bolt else 'RUTSCHT, Stifte tragen'})")
        p("")

    # --- Schrauben: Extremlast, Klaffen erlaubt, Schraube darf nicht fließen
    M3 = worst["M3"][0]
    FA_my = M3 / (2 * lever_my)
    FA_mz = MZ_EXTREM / (2 * lever_mz)
    F_bolt = 1.2 * (FA_my + FA_mz)   # +20 % Abstützkraft (Prying)
    p(f"=== Schraube, Extremlast: Bordstein 3 g ({worst['M3'][1]}) + Seitenbiegung {MZ_EXTREM/1e6:.1f} kNm ===")
    p(f"Eckschraube {F_bolt/1e3:.1f} kN (inkl. 20 % Prying) vs. F_0,2 = {F_02/1e3:.1f} kN "
      f"-> Ausnutzung {F_bolt/F_02*100:.0f} %")
    p("")

    # --- Passstifte (tragen, wenn die Fuge rutscht)
    V3 = worst["V3"][0]
    Q_pin = (V3 + MX_EXTREM / PIN_Z) / 2  # grob: Torsion über Stiftabstand, ungünstig
    A_pin = pi / 4 * 8**2
    tau = Q_pin / A_pin
    p(f"=== Passstifte Ø8 (ISO 2338 A1, τ_B ca. 300 MPa) ===")
    p(f"Extrem: Querkraft 3g {V3:.0f} N, Torsion {MX_EXTREM/1e6:.1f} kNm -> {Q_pin/1e3:.1f} kN je Stift, τ = {tau:.0f} MPa")
    p("")

    # --- Flanschblech: T-Stummel, Modus 1 (Fließgelenke mit Abstützung)
    m = hypot(BOLT_Y, BOLT_Z - 75.0) - 48.3 / 2 - 3.0   # Schraube bis Nahtfuß Rohr
    l_eff = 50.0
    for t in (5.0, 8.0):
        FRd = 4 * (0.25 * l_eff * t**2 * FY_BLECH / GAMMA_M) / m
        p(f"Flanschblech t = {t:.0f} mm: m = {m:.1f} mm, l_eff = {l_eff:.0f} mm, F_Rd,Modus1 = {FRd/1e3:.1f} kN "
          f"vs. Extrem {F_bolt/1e3:.1f} kN -> {F_bolt/FRd*100:.0f} %")
    p("")

    # --- Extrem: Rohrspannung
    sig3 = M3 / sec["W"]
    p(f"Extrem Bordstein 3 g: σ = {sig3:.0f} MPa vs. f_y/γ_M = {FY_ROHR/GAMMA_M:.0f} MPa -> {sig3/(FY_ROHR/GAMMA_M)*100:.0f} %")
    Mb = worst["Mb"][0]
    p(f"Vollbremsung 0,7 g vorn: max. Moment {Mb/1e3:.0f} Nm ({worst['Mb'][1]})")
    p("")

    # --- Welcher Rohrabstand/Flanschhöhe wäre fürs Tridem nötig?
    M1_tri = max(abs(section_loads(c, xs, 1.0)[0]) for c in CONFIGS if c["name"] == "Tridem" for xs in c["flanges"])
    W_req = 2 * LF_DAUER_AMPL * M1_tri / (DS_D / GAMMA_MF)
    vs = [c for c in CONFIGS if c["name"] == "Vierrad-Strang"][0]
    p("=== Vierrad, kurvenäußerer Strang (Radlastverlagerung, Querträger am Sitzmodul) ===")
    for xs in vs["flanges"]:
        M1 = section_loads(vs, xs, 1.0)[0]
        Mt, dF = vierrad_kurve(vs, xs, AY_DAUER)
        Mte, dFe = vierrad_kurve(vs, xs, AY_EXTREM)
        dM = 2 * LF_DAUER_AMPL * M1 + 2 * Mt   # ±0,5 g plus Kurve links/rechts
        util = dM / sec["W"] / (DS_D / GAMMA_MF)
        p(f"Flansch x={xs:.0f}: Zusatzlast {dF:.0f} N bei {AY_DAUER} g -> Zusatzmoment {Mt/1e3:.0f} Nm; "
          f"Schwingbreite {dM/1e3:.0f} Nm, Ausnutzung Naht {util*100:.0f} %; "
          f"extrem {AY_EXTREM} g + 1 g: {(M1+Mte)/1e3:.0f} Nm")
    p("")

    # Heck v0.3: 4 Streben 26,9x2,6 bei z = +85 und -90
    A_s, I_s = tube(26.9, 2.6)
    zc = (85 - 90) / 2
    I_h = 4 * I_s + 2 * A_s * ((85 - zc)**2 + (-90 - zc)**2)
    W_h = I_h / (85 - zc + 26.9 / 2)
    M_h = max(abs(section_loads(c, xs, 1.0)[0]) for c in CONFIGS if c["name"] != "Tridem" for xs in c["flanges"][-1:])
    Mt_h = vierrad_kurve(vs, vs["flanges"][-1], AY_DAUER)[0]
    dM_h = 2 * LF_DAUER_AMPL * section_loads(vs, vs["flanges"][-1], 1.0)[0] + 2 * Mt_h
    p(f"Heckflansch, 4 Streben 26,9x2,6 bei +85/-90: W = {W_h:.0f} mm³; Vierrad-Kurve Schwingbreite {dM_h/1e3:.0f} Nm -> "
      f"Ausnutzung {dM_h/W_h/(DS_D/GAMMA_MF)*100:.0f} %; größtes 1-g-Moment am Heck ohne Tridem {M_h/1e3:.0f} Nm")
    p("")
    s32 = box_section(48.3, 4.0)
    p(f"Tridem mit Sitzmodulen aus 48,3x4,0 (gleicher Flansch): W = {s32['W']:.0f} mm³, "
      f"Ausnutzung Naht {2*LF_DAUER_AMPL*M1_tri/s32['W']/(DS_D/GAMMA_MF)*100:.0f} %")
    p("")
    p(f"=== Tridem dauerfest: nötiges W = {W_req:.0f} mm³ ===")
    for D, t in ((42.4, 3.2), (48.3, 3.2), (48.3, 4.0)):
        for e in range(65, 136, 10):
            s = box_section(D, t, e)
            if s["W"] >= W_req:
                hfl = 2 * (e + D / 2 + 3 + 11)  # Naht + Rand
                p(f"Rohr {D}x{t}: Rohrabstand ±{e} mm reicht (W = {s['W']:.0f}), Flanschhöhe ca. {hfl:.0f} mm")
                break
        else:
            p(f"Rohr {D}x{t}: bis ±135 mm nicht ausreichend")
    print("\n".join(out))


if __name__ == "__main__":
    main()
