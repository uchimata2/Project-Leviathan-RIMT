#!/usr/bin/env python3
"""
critique_checks.py — independent re-derivations for the RIMT adversarial critique
=================================================================================

Companion to `critique/RIMT-adversarial-critique.md`. Re-derives the load-bearing
RIMT numbers FROM SCRATCH (standard library only; this script deliberately does
NOT import rimt_simulation.py), then runs the conservation-law cross-checks the
whitepaper does not perform.

The point is not to reproduce the project's simulation. It is to test whether the
paper's two independent routes to the same physical thrust agree (they disagree by
~100x — see §2.1 of the critique), and to probe the tuned_performance() circularity
by sweeping the coupling factor alpha down to the only first-principles estimate the
paper offers (the linear two-capacitor divider — see §2.2).

Run:  python critique/critique_checks.py
"""
import math

# ---- physical constants (CODATA) ----
EPS0 = 8.854_187_817e-12      # F/m
KB   = 1.380_649e-23          # J/K
QE   = 1.602_176_634e-19      # C
NA   = 6.022_140_76e23        # /mol
MU0  = 4 * math.pi * 1e-7     # H/m

# ---- seawater / design parameters (WP §3.5, §4) ----
EPS_W  = 80.0                 # rel. permittivity of water
MU_W   = 1.08e-3              # Pa·s  viscosity
SIGMA  = 4.8                  # S/m   conductivity
MOL    = 0.6                  # mol/L NaCl
T      = 293.0                # K
ZETA   = 0.030               # |zeta| [V]
RHO_W  = 1025.0              # kg/m³ seawater density

EPS_C  = 20.0                # Ta2O5 rel. permittivity (conservative end)
D_DIEL = 0.5e-6              # m   dielectric thickness
GAP    = 5.0e-6             # m   inter-electrode gap
FC     = 2.0e6             # Hz  carrier
K_FORM = math.sqrt(1/0.2 + 1/0.8)   # sawtooth RMS form factor = 2.5
ALPHA  = 0.005            # phenomenological coupling (Model 3 default)
VSLIP  = 0.2             # m/s wave–fluid slip (Model 3)
FA_TGT = 50.0          # N/m² target thrust density
VSHIP  = 10.0         # m/s


def hr(t):
    print("\n" + "=" * 70 + f"\n  {t}\n" + "=" * 70)


# ---------------------------------------------------------------------------
hr("1. Debye length (independent)")
n0 = MOL * 1e3 * NA                              # ions/m³
lam_D = math.sqrt(EPS0 * EPS_W * KB * T / (2 * n0 * QE**2))
print(f"  Debye length kappa^-1 = {lam_D*1e9:.3f} nm   (WP: 0.39 nm)")

# ---------------------------------------------------------------------------
hr("2. Model-3 voltage inversion + ohmic loss (independent of project code)")
# F/A = 0.5 * eps_c * alpha / d^2 * V^2  ->  solve V for FA_TGT
coeff = 0.5 * EPS0 * EPS_C * ALPHA / D_DIEL**2
V = math.sqrt(FA_TGT / coeff)
sigma_surf = EPS0 * EPS_C * V / D_DIEL
E_water = ALPHA * V / D_DIEL
FA_chk = 0.5 * sigma_surf * E_water
j_rms = K_FORM * sigma_surf * FC
p_ohm = j_rms**2 * GAP / SIGMA
p_visc = FA_TGT * VSLIP
eta = (FA_TGT * VSHIP) / (FA_TGT * VSHIP + p_ohm + p_visc)
print(f"  V_drive         = {V:.3f} V        (WP: 5.31 V)")
print(f"  sigma_surf      = {sigma_surf*1e3:.3f} mC/m^2  (WP: 1.88)")
print(f"  F/A (check)     = {FA_chk:.2f} N/m^2   (target 50)")
print(f"  j_rms           = {j_rms:.1f} A/m^2   (WP: ~9400)")
print(f"  P_ohm           = {p_ohm:.1f} W/m^2   (WP: 92)")
print(f"  P_visc          = {p_visc:.1f} W/m^2   (WP: 10)")
print(f"  eta (tile)      = {eta*100:.1f} %     (WP: 83)")

# ---------------------------------------------------------------------------
hr("3. CONSERVATION CHECK: two independent routes to the SAME thrust (critique §2.1)")
# Route A — Smoluchowski EO velocity, then momentum-flux thrust of the jet.
E_par_peak = V / GAP                              # peak tangential field (WP §4.1)
v_eo_peak = EPS0 * EPS_W * ZETA * E_par_peak / MU_W
v_eo_avg = 0.5 * v_eo_peak                        # sawtooth duty (WP §4.1)
FA_routeA_peak = RHO_W * v_eo_peak**2             # F/A ~ rho * v^2 (jet momentum flux)
FA_routeA_avg = RHO_W * v_eo_avg**2
print("  Route A (Smoluchowski EO -> jet momentum flux):")
print(f"    v_eo peak = {v_eo_peak*1e3:.2f} mm/s ; v_eo avg = {v_eo_avg*1e3:.2f} mm/s (WP ~21 / ~10)")
print(f"    => F/A = rho*v_eo^2 = {FA_routeA_peak:.3f} N/m^2 (peak), {FA_routeA_avg:.4f} N/m^2 (avg)")
print(f"  Route B (Maxwell stress 0.5*sigma_surf*E_water) = {FA_chk:.2f} N/m^2")
print(f"  --> Route B / Route A(peak) = {FA_chk/FA_routeA_peak:.0f}x  ;  /(avg) = {FA_chk/FA_routeA_avg:.0f}x")
v_jet_implied = math.sqrt(FA_TGT / RHO_W)
print(f"  Jet velocity implied by 50 N/m^2 = {v_jet_implied*1e3:.1f} mm/s "
      f"(= {v_jet_implied/v_eo_peak:.1f}x the Smoluchowski peak; ~ assumed v_slip={VSLIP})")

# ---------------------------------------------------------------------------
hr("4. Froude (jet) propulsive efficiency implied by v_slip")
eta_froude = VSHIP / (VSHIP + 0.5 * VSLIP)
print(f"  eta_Froude = v_ship/(v_ship+0.5*v_slip) = {eta_froude*100:.1f} %")
print("  -> the model's high eta is ohmic-limited; the propulsive (Froude) loss")
print("     is assumed tiny only because v_slip is assumed tiny.")

# ---------------------------------------------------------------------------
hr("5. CIRCULARITY PROBE: eta vs alpha down to the linear-divider floor (critique §2.2)")
C_diel = EPS0 * EPS_C / D_DIEL
C_dl = EPS0 * EPS_W / lam_D
alpha_divider = C_diel / (C_diel + C_dl)
print(f"  Linear two-cap divider coupling = {alpha_divider:.3e}  (WP §1.3: ~1.95e-4)")
print(f"  {'alpha':>10} {'V[V]':>9} {'P_ohm[W/m2]':>12} {'eta[%]':>8}")
for a in (alpha_divider, 1e-3, 5e-3, 1e-2, 5e-2):
    Va = math.sqrt(FA_TGT / (0.5 * EPS0 * EPS_C * a / D_DIEL**2))
    ss = EPS0 * EPS_C * Va / D_DIEL
    po = (K_FORM * ss * FC)**2 * GAP / SIGMA
    et = (FA_TGT * VSHIP) / (FA_TGT * VSHIP + po + FA_TGT * VSLIP)
    print(f"  {a:>10.3e} {Va:>9.2f} {po:>12.1f} {et*100:>8.1f}")
print("  -> headline 83% needs alpha ~25x above the only first-principles estimate;")
print("     at the divider value, eta ~ 17% (below the propeller ceiling).")

# ---------------------------------------------------------------------------
hr("6. Faradaic-margin vs coupling consistency (critique §2.4)")
print(f"  V_dl (linear divider, V={V:.2f}) = {alpha_divider*V*1e3:.3f} mV (WP: ~1.0 mV)")
print(f"  V_dl if the 25x thrust-coupling enhancement also applied = {ALPHA*V*1e3:.1f} mV")
print("  Both << 1230 mV water-split threshold -> Faradaic margin survives either way.")

# ---------------------------------------------------------------------------
hr("7. Ship-scale force / drag closure sanity (critique §1.2, §2.1)")
print(f"  F_total = 50 N/m^2 x 30 m^2 = {FA_TGT*30:.0f} N ; P_useful = {FA_TGT*30*VSHIP/1e3:.1f} kW")
print(f"  10 m hull 'hull speed' ~1.34*sqrt(29.5 ft) = {1.34*math.sqrt(29.5):.1f} kn")
print(f"  operating point 10 m/s = {10/0.5144:.1f} kn (well above hull speed)")
