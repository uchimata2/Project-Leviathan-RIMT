#!/usr/bin/env python3
"""
rimt_simulation.py — Resonant Ionic Momentum Transfer: First-Order Models
==========================================================================

Project Leviathan — Solid-State Ionic Hull (SSIH)

Author  : Gábor Szabó
Date    : May 2026
License : CC BY-SA 4.0  <https://creativecommons.org/licenses/by-sa/4.0/>

Three analytical models of increasing sophistication, corresponding to the
mathematical derivations in the SSIH whitepaper (Section 4):

  Model 1 — Debye Layer Fundamentals
      Establishes the physical basis: Debye screening length, surface charge
      density, and upper-bound thrust density / electro-osmotic velocity using
      the linearised Poisson–Boltzmann model and the Smoluchowski equation.
      Uses a 1 MV/m pulsed tangential field — an upper bound, not a sustained
      operating point.

  Model 2 — Parametric RIMT Performance  (baseline / untuned design)
      Evaluates a specific set of hardware parameters (1 µm alumina coating,
      200 V fixed peak, 2 MHz, 1.0 m/s wave-fluid slip).  Shows that fixed
      high-voltage drive on a thick low-k dielectric is dominated by
      displacement-current ohmic loss → η ≈ 3 %.  Illustrates that adaptive
      voltage control is essential, not optional.

  Model 3 — Tuned RIMT Performance  (optimised design — Ta₂O₅ 500 nm)
      Inverts the thrust equation: given a required thrust density, solves
      analytically for the minimum drive voltage.  With a 500 nm Ta₂O₅
      dielectric, a synchronised wave (0.2 m/s slip), and the §3.3 sawtooth
      form factor in the ohmic loss term, efficiency reaches η ≈ 83 %.

v2.0 NOTE (analytical falsification — WP §4.1 / §4.4.4)
      The propulsion concept was falsified analytically: seawater conduction
      screening pins the consistent coupling at α ≈ 1.8e-4 (= the two-capacitor
      divider; the Model-3 default α = 0.005 is ~27× above it with no
      mechanism), and a control-volume momentum balance caps deliverable
      thrust at the wake export (≈0.45 N/m² at the model's own optimistic
      slip, vs the 50 N/m² target) with a conveyor-belt speed ceiling
      U_max = v_slip ≈ cm/s. Models 1–3 are retained UNCHANGED as the
      faithful record of the v1.2 model — their η outputs are model-internal
      quantities, not performance claims. The falsification helpers near the
      end of this module (charge_relaxation_frequency, conduction_limited_*,
      smoluchowski_slip, induced_charge_net_slip, peclet_number,
      deliverable_thrust_underway, conveyor_belt_ceiling) compute the
      falsification numbers.

v2.1 NOTE (erratum — WP "Changes in Version 2.1", items E1 and E2)
      E1: the conveyor-belt ceiling is U_max = v_slip, not 2·v_slip; the
      factor 2 of v2.0 came from a linearised force balance.
      E2: the ≈40 µm/s Smoluchowski value is the AMPLITUDE of an oscillating
      slip whose time average is zero behind a blocking coating; the net
      slip is the induced-charge travelling-wave term
      (induced_charge_net_slip), ≈0.7 µm/s for the fundamental at the
      Model-3 drive. Both corrections tighten the falsification; no
      conclusion reverses.

Usage
-----
    python rimt_simulation.py

Dependencies
------------
    Python ≥ 3.9
    numpy  ≥ 1.21  (pip install numpy)
"""

from __future__ import annotations

import math
import sys
from dataclasses import dataclass

# Ensure Unicode output works on Windows consoles
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

# ---------------------------------------------------------------------------
# Physical constants  (CODATA 2018 exact values where applicable)
# ---------------------------------------------------------------------------

BOLTZMANN        : float = 1.380_649e-23     # J K⁻¹
ELEM_CHARGE      : float = 1.602_176_634e-19 # C
AVOGADRO         : float = 6.022_140_76e23   # mol⁻¹
EPSILON_0        : float = 8.854_187_817e-12 # F m⁻¹  vacuum permittivity

# Seawater physical properties at ~20 °C, 35 ppt salinity
EPSILON_R_WATER  : float = 80.0    # relative permittivity of liquid water
VISCOSITY_WATER  : float = 1.08e-3 # Pa s  dynamic viscosity of seawater (35 PSU, 20 °C)
SIGMA_SEAWATER   : float = 4.8     # S m⁻¹ electrical conductivity (3.5 % NaCl)
MOLARITY_NaCl    : float = 0.6     # mol L⁻¹  ≈ 35 ppt NaCl

# Sawtooth waveform parameters (WP §3.3 — asymmetric 1:4 rise:fall ratio)
# RMS form factor K for a sawtooth driven across a capacitive dielectric:
#   i(t) = C dV/dt  →  rectangular current (+C V_pk / t_r during rise,
#                                          −C V_pk / t_f during fall)
#   i_rms² T = (C V_pk)² (1/t_r + 1/t_f)
#   i_rms    = sigma_surf · sqrt( (1/t_r + 1/t_f) / T )
# With r = t_r / T:
#   K = sqrt( 1/r + 1/(1-r) )    so that  i_rms = K · sigma_surf · f
# For r = 0.2 (100 ns rise / 400 ns fall at 2 MHz):  K = 2.5
SAWTOOTH_RISE_FRAC   : float = 0.2  # t_r / T, fixed by WP §3.3 (100 / 500 ns)
SAWTOOTH_FORM_FACTOR : float = math.sqrt(
    1.0 / SAWTOOTH_RISE_FRAC + 1.0 / (1.0 - SAWTOOTH_RISE_FRAC)
)  # = 2.5 for r = 0.2

# Dielectric-loss (tan δ) channel — WP §4.4.3 / RIMT04 (formerly backlog #44)
# ---------------------------------------------------------------------------
# The headline Model-3 loss budget counts only seawater Joule heating (p_ohmic)
# and viscous slip (p_viscous). Dipole-relaxation / leakage loss *inside* the
# Ta₂O₅ film is a third, independent channel that the v1.1 budget omitted:
#   P_diel = π f ε₀ ε_r^coat tan δ V² / d      [W m⁻²]  (full-V convention)
# It is exposed here as an OPTIONAL, DEFAULT-OFF sensitivity (tan_delta = 0.0),
# so the published headline η is unchanged. At the literature-nominal
# tan δ ≈ 0.01 for ALD-Ta₂O₅ at MHz the channel is ≈6.8× the counted ohmic
# loss and pulls Model-3 tile-boundary η from 83 % toward ≈41 % on its own
# terms — disclosed as a sensitivity (WP §4.4.3), NOT folded into the headline
# until the actual film tan δ is measured (data-gated → v1.3). The standalone
# analysis lives in source/scripts/_dielectric_loss_check.py.
TAN_DELTA_TA2O5_BAND     : tuple[float, float] = (0.002, 0.02)  # literature band
TAN_DELTA_TA2O5_NOMINAL  : float = 0.01                         # candidate lit nominal


# ---------------------------------------------------------------------------
# Result containers
# ---------------------------------------------------------------------------

@dataclass
class DebyeLayerResult:
    """Output of the Debye layer fundamentals analysis (Model 1)."""
    debye_length_nm   : float  # λ_D  Debye screening length [nm]
    surface_charge    : float  # σ    EDL surface charge density [C m⁻²]
    thrust_density    : float  # F/A  Coulomb body force per unit area [N m⁻²]
    eo_velocity       : float  # u_eo Smoluchowski electro-osmotic velocity [m s⁻¹]
    fluid_power       : float  # P/A  upper-bound fluid power density [W m⁻²]


@dataclass
class PerformanceResult:
    """Output of a RIMT propulsive performance model (Models 2 & 3)."""
    label             : str
    drive_voltage_V   : float  # peak drive voltage [V]
    thrust_density    : float  # F/A  [N m⁻²]
    ohmic_loss_W_m2   : float  # resistive heating loss [W m⁻²]
    viscous_loss_W_m2 : float  # slip-induced viscous dissipation [W m⁻²]
    useful_power_W    : float  # P_useful = thrust_total × v_ship [W]
    total_power_W     : float  # P_total  = useful + all losses [W]
    efficiency        : float  # η = P_useful / P_total  [0–1]
    dielectric_loss_W_m2 : float = 0.0  # tan δ heating [W m⁻²]; 0 unless enabled (WP §4.4.3)


@dataclass
class SensitivityPoint:
    """Single point in a parameter sensitivity sweep (WP §4.4.2)."""
    param_name  : str    # axis identifier: "alpha", "v_slip", "sigma", "f_c"
    param_value : float  # value of the swept parameter (SI units)
    result      : PerformanceResult


# ---------------------------------------------------------------------------
# Model 1 — Debye Layer Fundamentals
# ---------------------------------------------------------------------------

def analyse_debye_layer(
    temperature_K      : float = 293.0,
    zeta_potential_V   : float = -0.030,
    tangential_field   : float = 1.0e6,
) -> DebyeLayerResult:
    """
    Compute fundamental electro-kinetic properties of the seawater/hull interface.

    This is a theoretical upper-bound analysis.  The 1 MV/m tangential field
    is the pulsed peak achievable during the fast-rise edge of the sawtooth
    waveform; it equals V_peak / g for the §3 design point (5.3 V / 5 µm
    ≈ 1.06 MV/m, rounded to 1.0 MV/m in this default).  It is not a sustained
    steady-state field.

    Parameters
    ----------
    temperature_K     : Absolute temperature [K].  Default 293 K (20 °C).
    zeta_potential_V  : Zeta potential at dielectric/electrolyte interface [V].
                        Default −30 mV (Ta₂O₅ / seawater near pH 8, literature
                        value).  The Smoluchowski / Gouy-Chapman expressions
                        below use |ζ| — the sign sets only the direction of
                        u_eo (set by E_t orientation).
    tangential_field  : Mean tangential electric field [V m⁻¹].

    Returns
    -------
    DebyeLayerResult

    Physics
    -------
    Debye screening length (linearised Poisson–Boltzmann):
        λ_D = sqrt( ε₀ ε_r k_B T / (2 n₀ e²) )

    Surface charge density (Gouy–Chapman model):
        σ = ε₀ ε_r ζ / λ_D

    Thrust density (Coulomb body force on EDL):
        F/A = σ · E_t

    Smoluchowski electro-osmotic velocity:
        u_eo = ε₀ ε_r ζ E_t / η
    """
    eps = EPSILON_0 * EPSILON_R_WATER

    # Ion number density [m⁻³]  (Na⁺ = Cl⁻ for monovalent NaCl)
    n_ions = MOLARITY_NaCl * 1_000 * AVOGADRO   # mol L⁻¹ → mol m⁻³ → ions m⁻³

    # Debye screening length [m]
    lambda_D = math.sqrt(
        (eps * BOLTZMANN * temperature_K)
        / (2.0 * n_ions * ELEM_CHARGE ** 2)
    )

    # Surface charge density magnitude [C m⁻²]  — sign drops out for force / power
    sigma = abs(eps * zeta_potential_V) / lambda_D

    # Coulomb body force per unit area [N m⁻²]  (magnitude — direction set by E_t)
    thrust_density = sigma * tangential_field

    # Smoluchowski EO velocity magnitude [m s⁻¹]
    u_eo = (eps * abs(zeta_potential_V) * tangential_field) / VISCOSITY_WATER

    # Upper-bound fluid power density [W m⁻²]  (F/A × u_eo, no loss accounted)
    fluid_power = thrust_density * u_eo

    return DebyeLayerResult(
        debye_length_nm = lambda_D * 1e9,
        surface_charge  = sigma,
        thrust_density  = thrust_density,
        eo_velocity     = u_eo,
        fluid_power     = fluid_power,
    )


# ---------------------------------------------------------------------------
# Model 2 — Parametric RIMT Performance  (baseline / untuned)
# ---------------------------------------------------------------------------

def parametric_performance(
    vessel_speed_m_s   : float,
    thrust_required_N  : float,
    hull_area_m2       : float,
    coating_thickness_m: float = 1.0e-6,   # Al₂O₃ baseline (2× thicker than Model 3)
    dielectric_er      : float = 10.0,     # Al₂O₃ (≈ half of Ta₂O₅ in Model 3)
    drive_voltage_V    : float = 200.0,    # fixed high-V baseline — V²-scaled ohmic loss is the headline failure mode
    drive_freq_Hz      : float = 2.0e6,    # §3.3 carrier
    slip_velocity_m_s  : float = 1.0,      # poorly synchronised wave (5× higher slip than Model 3)
    electrode_gap_m    : float = 10.0e-6,  # 2× looser pitch than Model 3 (longer ohmic conduction path)
    coupling_alpha     : float = 0.01,     # phenomenological EDL coupling factor — see WP §4.1; must be measured experimentally
    sigma_seawater     : float = SIGMA_SEAWATER,  # override for freshwater / brackish testing
) -> PerformanceResult:
    """
    Evaluate RIMT performance for an explicit hardware configuration.

    This model calculates available thrust and both loss channels (ohmic and
    viscous) for the supplied parameters, then derives propulsive efficiency.
    Default values represent a baseline, untuned design; they are intentionally
    sub-optimal to illustrate the importance of material and frequency selection.

    Parameters
    ----------
    vessel_speed_m_s    : Target vessel speed [m s⁻¹].
    thrust_required_N   : Total hull thrust needed to maintain vessel speed [N].
    hull_area_m2        : Active (wetted) hull area [m²].
    coating_thickness_m : Dielectric coating thickness [m].  Default 1 µm.
    dielectric_er       : Relative permittivity of coating.  Default 10 (alumina).
    drive_voltage_V     : Peak sawtooth waveform voltage [V].  Default 200 V.
    drive_freq_Hz       : Drive frequency [Hz].  Default 2 MHz (matches the
                          §3.3 sawtooth period of 500 ns).
    slip_velocity_m_s   : Absolute wave–fluid velocity slip [m s⁻¹].
                          Default 1.0 m/s — poorly synchronised wave.  Note:
                          this is the wave-to-fluid differential at the EDL,
                          not a fraction of vessel speed.
    electrode_gap_m     : Inter-electrode gap g [m] (seawater-conduction length
                          between adjacent fingers — WP §3.1 / §4.2).
                          Default 10 µm.
    coupling_alpha      : Phenomenological coupling sensitivity parameter — the
                          fraction of the drive voltage that produces useful
                          tangential field at the EDL slip plane. Default 0.01.
                          Treated as a *measured* quantity, not a derived one;
                          see WP §4.1 for the framing and §4.4.1 for the η-vs-α
                          sensitivity table over the literature-plausible range
                          α ∈ [0.001, 0.05].
    sigma_seawater      : Bulk seawater conductivity [S m⁻¹]. Default SIGMA_SEAWATER
                          (≈ 4.8 S/m at 35 PSU, 20 °C). Override for brackish
                          (~0.5–2 S/m) or freshwater (<0.1 S/m) studies (WP §5.2).

    Returns
    -------
    PerformanceResult

    Physics
    -------
    Capacitively induced surface charge:
        σ_surf = ε₀ ε_r V_peak / d

    Penetrating tangential field (Debye-screened):
        E_water = α · V_peak / d

    Time-averaged thrust density (sawtooth cycle):
        F/A = 0.5 · σ_surf · E_water

    Ohmic heating (displacement current to/from the dielectric capacitance):
        i(t) = C · dV/dt   for the §3.3 asymmetric sawtooth (rise:fall = 1:4)
        j_rms = K · σ_surf · f          with K = SAWTOOTH_FORM_FACTOR = 2.5
        P_ohm = j_rms² · pitch / σ_seawater

    Viscous slip dissipation:
        P_visc = (F/A)_required · v_slip

    Total power and efficiency:
        P_total  = P_useful + (P_ohm + P_visc) · A
        η        = P_useful / P_total
    """
    # ---- Input validation --------------------------------------------------
    if coating_thickness_m <= 0:
        raise ValueError("coating_thickness_m must be > 0")
    if dielectric_er <= 0:
        raise ValueError("dielectric_er must be > 0")
    if hull_area_m2 <= 0:
        raise ValueError("hull_area_m2 must be > 0")
    if drive_freq_Hz < 0:
        raise ValueError("drive_freq_Hz must be >= 0")
    if sigma_seawater <= 0:
        raise ValueError("sigma_seawater must be > 0")

    eps_coating = EPSILON_0 * dielectric_er

    # Capacitively induced surface charge density [C m⁻²]
    sigma_surf = eps_coating * drive_voltage_V / coating_thickness_m

    # Tangential field reaching the bulk electrolyte [V m⁻¹] — screened by EDL
    e_water = coupling_alpha * (drive_voltage_V / coating_thickness_m)

    # Available thrust density [N m⁻²]  (factor ½ for sawtooth time-average)
    thrust_density = 0.5 * sigma_surf * e_water

    # Required thrust density [N m⁻²]  (actual operating point)
    thrust_density_required = thrust_required_N / hull_area_m2

    # Ohmic heating loss per unit area [W m⁻²]
    # Displacement current through the dielectric capacitor; sawtooth form factor
    # applies for the §3.3 1:4 asymmetric waveform.  See SAWTOOTH_FORM_FACTOR.
    # Conduction-length factor is the inter-electrode gap g (WP §4.2).
    j_rms = SAWTOOTH_FORM_FACTOR * sigma_surf * drive_freq_Hz
    p_ohmic = (j_rms ** 2 * electrode_gap_m) / sigma_seawater

    # Viscous slip loss per unit area [W m⁻²]
    # Uses the *required* thrust density, not the available one.
    # v_slip is the absolute wave–fluid velocity differential at the EDL,
    # independent of vessel speed.
    p_viscous = thrust_density_required * slip_velocity_m_s

    # Power budget
    useful_power = thrust_required_N * vessel_speed_m_s
    loss_power   = (p_ohmic + p_viscous) * hull_area_m2
    total_power  = useful_power + loss_power

    return PerformanceResult(
        label           = "Model 2 — Baseline (alumina 1 µm, 200 V, 2 MHz, 1.0 m/s slip)",
        drive_voltage_V = drive_voltage_V,
        thrust_density  = thrust_density,
        ohmic_loss_W_m2 = p_ohmic,
        viscous_loss_W_m2 = p_viscous,
        useful_power_W  = useful_power,
        total_power_W   = total_power,
        efficiency      = useful_power / total_power,
    )


# ---------------------------------------------------------------------------
# Model 3 — Tuned RIMT Performance  (Ta₂O₅ 500 nm — optimised)
# ---------------------------------------------------------------------------

def tuned_performance(
    vessel_speed_m_s         : float,
    hull_area_m2             : float,
    thrust_density_N_m2      : float,
    coating_thickness_m      : float = 0.5e-6,   # Ta₂O₅ ALD (2× thinner than Model 2 baseline)
    dielectric_er            : float = 20.0,     # Ta₂O₅ (≈ 2× higher k than Model 2's Al₂O₃)
    drive_freq_Hz            : float = 2.0e6,    # §3.3 carrier
    slip_velocity_m_s        : float = 0.2,      # synchronised wave — small residual slip
    electrode_gap_m          : float = 5.0e-6,   # 2× tighter pitch than Model 2 (shorter ohmic path)
    coupling_alpha           : float = 0.005,    # phenomenological EDL coupling factor — HISTORICAL model default, retained to reproduce the v1.2 figures. The physically consistent value is ≈1.8e-4 (conduction screening, WP §4.1; see conduction_limited_alpha()), ~27× lower. See WP §4.4.1 for the η-vs-α table.
    sigma_seawater           : float = SIGMA_SEAWATER,  # override for freshwater / brackish testing
    tan_delta                : float = 0.0,      # Ta₂O₅ dielectric loss tangent — DEFAULT-OFF (0.0) so the headline η is unchanged; set > 0 to add the omitted dielectric-heating channel as a disclosed sensitivity (WP §4.4.3 / RIMT04). Literature band 0.002–0.02, candidate nominal 0.01.
) -> PerformanceResult:
    """
    Compute the minimum drive voltage and achievable efficiency for an optimised
    RIMT configuration.

    Unlike Model 2, this model is design-driven: the required thrust density is
    the input, and the drive voltage is solved analytically.  Default parameters
    represent the Ta₂O₅ 500 nm ALD design described in the SSIH whitepaper.

    Parameters
    ----------
    vessel_speed_m_s       : Target vessel speed [m s⁻¹].
    hull_area_m2           : Active hull area [m²].
    thrust_density_N_m2    : Required thrust per unit area [N m⁻²].
                             Typical 10 m boat at 20 knots: ~50 N m⁻².
    coating_thickness_m    : Dielectric thickness [m].  Default 500 nm (Ta₂O₅ ALD).
    dielectric_er          : Relative permittivity.  Default 20 (Ta₂O₅ ≈ 20–25).
    drive_freq_Hz          : Drive frequency [Hz].  Default 2 MHz.
    slip_velocity_m_s      : Absolute wave–fluid velocity slip [m s⁻¹].
                             Default 0.2 m/s — synchronised wave, small residual.
    electrode_gap_m        : Inter-electrode gap g [m].  Default 5 µm.
    coupling_alpha         : Phenomenological coupling sensitivity parameter —
                             the fraction of the drive voltage that produces
                             useful tangential field at the EDL slip plane.
                             Default 0.005 is the HISTORICAL v1.2 model value
                             (geometric mid-point of the dilute-electrolyte
                             TWEO range α ∈ [0.001, 0.05]), retained so the
                             published v1.2 figures reproduce exactly. The
                             physically consistent value at 2 MHz is ≈1.8e-4
                             — conduction screening, WP §4.1; compute it with
                             conduction_limited_alpha() — i.e. ~27× lower.
    sigma_seawater         : Bulk seawater conductivity [S m⁻¹]. Default
                             SIGMA_SEAWATER (≈ 4.8 S/m at 35 PSU, 20 °C).
                             Override for brackish (~0.5–2 S/m) or freshwater
                             (<0.1 S/m) studies (WP §5.2).

    Returns
    -------
    PerformanceResult

    Physics — voltage inversion
    ---------------------------
    From  F/A = (ε₀ ε_r α / 2d²) · V²  →  V = sqrt( F/A · 2d² / (ε₀ ε_r α) )
    """
    # ---- Input validation --------------------------------------------------
    if coating_thickness_m <= 0:
        raise ValueError("coating_thickness_m must be > 0")
    if dielectric_er <= 0:
        raise ValueError("dielectric_er must be > 0")
    if hull_area_m2 <= 0:
        raise ValueError("hull_area_m2 must be > 0")
    if thrust_density_N_m2 < 0:
        raise ValueError("thrust_density_N_m2 must be >= 0")
    if drive_freq_Hz < 0:
        raise ValueError("drive_freq_Hz must be >= 0")
    if coupling_alpha <= 0:
        raise ValueError("coupling_alpha must be > 0")
    if sigma_seawater <= 0:
        raise ValueError("sigma_seawater must be > 0")
    if tan_delta < 0:
        raise ValueError("tan_delta must be >= 0")

    eps_coating = EPSILON_0 * dielectric_er

    # Invert the thrust equation to find the required drive voltage [V]
    thrust_coeff = (0.5 * eps_coating * coupling_alpha) / (coating_thickness_m ** 2)
    drive_voltage = math.sqrt(thrust_density_N_m2 / thrust_coeff)

    # Surface charge density at the solved voltage [C m⁻²]
    sigma_surf = eps_coating * drive_voltage / coating_thickness_m

    # Ohmic heating loss [W m⁻²]
    # Displacement current with §3.3 sawtooth form factor (see module-level note).
    j_rms  = SAWTOOTH_FORM_FACTOR * sigma_surf * drive_freq_Hz
    p_ohmic = (j_rms ** 2 * electrode_gap_m) / sigma_seawater

    # Viscous slip loss [W m⁻²]  — absolute wave-fluid velocity differential
    p_viscous = thrust_density_N_m2 * slip_velocity_m_s

    # Dielectric-loss (tan δ) heating [W m⁻²]  — DEFAULT-OFF channel (WP §4.4.3).
    # P_diel = π f ε₀ ε_r^coat tan δ V² / d  (full-V convention, matching σ_surf).
    # Zero when tan_delta == 0, so the published headline budget is unchanged.
    p_dielectric = (
        math.pi * drive_freq_Hz * eps_coating * tan_delta
        * drive_voltage ** 2 / coating_thickness_m
    )

    # Power budget per unit area [W m⁻²]
    useful_per_m2 = thrust_density_N_m2 * vessel_speed_m_s
    total_per_m2  = useful_per_m2 + p_ohmic + p_viscous + p_dielectric

    efficiency = useful_per_m2 / total_per_m2

    return PerformanceResult(
        label                = "Model 3 — Optimised (Ta₂O₅ 500 nm, 2 MHz, 0.2 m/s slip)",
        drive_voltage_V      = drive_voltage,
        thrust_density       = thrust_density_N_m2,
        ohmic_loss_W_m2      = p_ohmic,
        viscous_loss_W_m2    = p_viscous,
        useful_power_W       = useful_per_m2 * hull_area_m2,
        total_power_W        = total_per_m2  * hull_area_m2,
        efficiency           = efficiency,
        dielectric_loss_W_m2 = p_dielectric,
    )


# ---------------------------------------------------------------------------
# Sensitivity sweep — WP §4.4.2
# ---------------------------------------------------------------------------

def sensitivity_sweep(
    vessel_speed_m_s    : float = 10.0,
    thrust_density_N_m2 : float = 50.0,
) -> dict[str, list[SensitivityPoint]]:
    """
    Sweep η across four parameter axes of the Model 3 tuned design.

    Each axis varies one parameter while holding the remaining three at their
    §3.5 default values (α = 0.005, v_slip = 0.2 m/s, σ = 4.8 S/m,
    f_c = 2 MHz).  Results correspond to the §4.4.2 sensitivity tables in the
    whitepaper.

    Parameters
    ----------
    vessel_speed_m_s    : Target vessel speed [m s⁻¹].  Default 10 m/s.
    thrust_density_N_m2 : Required thrust per unit area [N m⁻²].  Default 50.

    Returns
    -------
    dict with four keys, each mapping to a list of SensitivityPoint:
        "alpha"  — α ∈ {0.001, 0.005, 0.02}
        "v_slip" — v_slip ∈ {0.1, 0.2, 0.5, 1.0} m/s
        "sigma"  — σ_seawater ∈ {0.5, 1.0, 5.0} S/m
        "f_c"    — f_c ∈ {1, 2, 5} MHz
    """
    hull_area = 1.0   # per-unit-area normalisation; hull_area cancels in η

    def _pt(name: str, val: float, **kw) -> SensitivityPoint:
        r = tuned_performance(
            vessel_speed_m_s    = vessel_speed_m_s,
            hull_area_m2        = hull_area,
            thrust_density_N_m2 = thrust_density_N_m2,
            **kw,
        )
        return SensitivityPoint(param_name=name, param_value=val, result=r)

    alpha_axis  = [_pt("alpha",  a, coupling_alpha=a)
                   for a in (0.001, 0.005, 0.02)]
    v_slip_axis = [_pt("v_slip", v, slip_velocity_m_s=v)
                   for v in (0.1, 0.2, 0.5, 1.0)]
    sigma_axis  = [_pt("sigma",  s, sigma_seawater=s)
                   for s in (0.5, 1.0, 5.0)]
    fc_axis     = [_pt("f_c",    f, drive_freq_Hz=f)
                   for f in (1.0e6, 2.0e6, 5.0e6)]

    return {
        "alpha" : alpha_axis,
        "v_slip": v_slip_axis,
        "sigma" : sigma_axis,
        "f_c"   : fc_axis,
    }


# ---------------------------------------------------------------------------
# Dielectric-loss (tan δ) sweep — WP §4.4.3 / RIMT04 (DISCLOSED SENSITIVITY)
# ---------------------------------------------------------------------------

def dielectric_loss_sweep(
    vessel_speed_m_s    : float = 10.0,
    thrust_density_N_m2 : float = 50.0,
) -> list[SensitivityPoint]:
    """
    Sweep η across the Ta₂O₅ loss-tangent band, exposing the omitted
    dielectric-heating channel as a disclosed sensitivity (WP §4.4.3).

    The headline result uses tan_delta = 0 (channel off); this sweep turns it
    on across the literature band 0.002–0.02 to show the magnitude of the
    omission. At the candidate nominal tan δ ≈ 0.01 the channel is ≈6.8× the
    counted ohmic loss and η falls from 83 % toward ≈41 % on its own terms.

    All other inputs are held at the Model 3 §3.5 defaults. The channel stays
    default-off so the historical v1.2 figures remain exactly reproducible;
    the headline-revision question was mooted by the v2.0 withdrawal of the
    propulsion claims (WP §4.4.4). Cross-checks the standalone analysis in
    source/scripts/_dielectric_loss_check.py.
    """
    pts: list[SensitivityPoint] = []
    for td in (0.002, 0.005, 0.01, 0.02):
        r = tuned_performance(
            vessel_speed_m_s    = vessel_speed_m_s,
            hull_area_m2        = 1.0,   # per-unit-area; cancels in η
            thrust_density_N_m2 = thrust_density_N_m2,
            tan_delta           = td,
        )
        pts.append(SensitivityPoint(param_name="tan_delta", param_value=td, result=r))
    return pts


# ---------------------------------------------------------------------------
# v2.0 falsification helpers — WP §4.1 (conduction screening) and §4.4.4
# (wall-jet momentum resolution / conveyor-belt ceiling). RIMT09 audit,
# applied to the paper in RIMT10. These reproduce the falsification numbers
# independently re-derived in source/scripts/_rimt09_audit_checks.py.
# ---------------------------------------------------------------------------

RHO_SEAWATER : float = 1025.0   # kg m⁻³  seawater density (35 PSU, 20 °C)

# §1.3 Model-3 sawtooth-weighted displacement current density, j_rms = K σ_surf f_c.
# This is the current the dielectric capacitance can supply — the cap on any
# conduction current in the electrolyte.
J_RMS_MODEL3 : float = 9.4e3    # A m⁻²  (WP §1.3)


def charge_relaxation_frequency(
    sigma : float = SIGMA_SEAWATER,
    eps_r : float = EPSILON_R_WATER,
) -> float:
    """
    Charge-relaxation (Maxwell–Wagner) frequency of the electrolyte,
    f_relax = σ / (2π ε₀ ε_r)  [Hz].

    Above this frequency the liquid responds dielectrically; far below it
    (RIMT's 2 MHz carrier is ≈540× below) the liquid behaves as a conductor
    and screens electrostatic fields — the root cause of WP §4.1's
    conduction-screening result. Seawater: ≈1.08 GHz.
    """
    if sigma <= 0:
        raise ValueError("sigma must be > 0")
    return sigma / (2.0 * math.pi * EPSILON_0 * eps_r)


def conduction_limited_field(
    j_rms : float = J_RMS_MODEL3,
    sigma : float = SIGMA_SEAWATER,
) -> float:
    """
    Conduction-limited tangential field E∥ = j/σ  [V m⁻¹] (WP §4.1).

    A conductor supports only the field needed to carry the available
    current; with the Model-3 capacitively-capped j_rms ≈ 9,400 A m⁻² this
    is ≈2.0 kV/m — ~540× below the electrostatic V/g estimate of the
    original proposal.
    """
    if sigma <= 0:
        raise ValueError("sigma must be > 0")
    return j_rms / sigma


def conduction_limited_alpha(
    e_parallel : float | None = None,
    drive_voltage_V    : float = 5.31,    # historical Model-3 solved drive (model-internal)
    coating_thickness_m : float = 0.5e-6,
) -> float:
    """
    The physically consistent small-signal coupling α = E∥ / (V/d) (WP §4.1).

    Evaluates to ≈1.8×10⁻⁴ at the Model-3 design point — numerically the
    §1.3 two-capacitor divider (≈1.96×10⁻⁴). That agreement is a coincidence
    of seawater at 2 MHz, not an identity (v2.1 item A2): the divider is a
    frequency-independent capacitance ratio, this is a tangential-field
    ratio that falls as 1/σ (ratio 0.94 here, 9–11 in fresh water). The Model-3
    default α = 0.005 (`tuned_performance`) exceeds this ~27× with no
    identified mechanism; it is retained only to reproduce the historical
    v1.2 model.
    """
    if e_parallel is None:
        e_parallel = conduction_limited_field()
    if drive_voltage_V <= 0 or coating_thickness_m <= 0:
        raise ValueError("drive_voltage_V and coating_thickness_m must be > 0")
    return e_parallel / (drive_voltage_V / coating_thickness_m)


def smoluchowski_slip(
    e_parallel : float,
    zeta_V     : float = 0.030,
    eps_r      : float = EPSILON_R_WATER,
    viscosity  : float = VISCOSITY_WATER,
) -> float:
    """
    Smoluchowski electro-osmotic slip v_eo = ε₀ ε_r |ζ| E∥ / µ  [m s⁻¹].

    At the conduction-limited field (≈2 kV/m) this gives ≈40 µm/s, versus
    the ≈21 mm/s unscreened estimate of the original proposal. (ζ = 30 mV
    is itself a dilute-solution value; at 0.6 M it compresses further,
    WP §4.1 / ref [15].)

    v2.1 erratum (E2): with the native ζ this is the AMPLITUDE of an
    oscillating slip. Behind a blocking coating no direct current enters
    the liquid, so the time average of E∥ — and of this term — is zero.
    The net slip is `induced_charge_net_slip`.
    """
    return EPSILON_0 * eps_r * abs(zeta_V) * e_parallel / viscosity


# WP §1.3 two-capacitor divider C_diel / (C_diel + C_dl) for the 500 nm Ta₂O₅
# stack: the share of the drive voltage that appears across the diffuse layer.
COUPLING_DIVIDER_TA2O5 : float = 1.95e-4


def induced_charge_net_slip(
    drive_voltage_V : float = 5.31,    # historical Model-3 solved drive (model-internal)
    e_parallel      : float | None = None,
    divider         : float = COUPLING_DIVIDER_TA2O5,
    eps_r           : float = EPSILON_R_WATER,
    viscosity       : float = VISCOSITY_WATER,
) -> float:
    """
    Net (time-averaged) slip of the travelling wave behind a blocking
    coating, ⟨u⟩ = ½ (ε₀ ε_r / µ) ζ_ind E∥  [m s⁻¹] (WP v2.1, erratum E2).

    ζ_ind = V · divider is the diffuse-layer potential the drive itself
    induces (≈1.0 mV at 5.31 V); it oscillates in phase with the
    conduction-limited field, so their product has a non-zero mean — the
    quadratic zero mode of WP refs [1, 5]. Fundamental only: ≈0.7 µm/s at
    the Model-3 point (the sawtooth's harmonics raise it to at most
    ≈2 µm/s). It scales as V², not V.
    """
    if drive_voltage_V <= 0 or divider <= 0:
        raise ValueError("drive_voltage_V and divider must be > 0")
    if e_parallel is None:
        e_parallel = conduction_limited_field()
    zeta_induced = drive_voltage_V * divider
    return 0.5 * EPSILON_0 * eps_r * zeta_induced * e_parallel / viscosity


def peclet_number(
    v_eo : float,
    gap_m : float = 5.0e-6,
    diffusivity : float = 1.61e-9,
) -> float:
    """
    Interfacial Péclet number Pe = v_eo · L / D (WP §4.2).

    At the slip amplitude (≈40 µm/s) Pe ≈ 0.12 < 1: thermal diffusion
    dominates the directed transport, inverting the Pe ≈ 65 deterministic-
    control validation of the original proposal. At the net slip of the
    v2.1 erratum (≈0.7 µm/s) Pe ≈ 2×10⁻³ — the same conclusion, more so.
    """
    return v_eo * gap_m / diffusivity


def ittc57_friction_coefficient(
    speed_m_s : float,
    hull_length_m : float = 10.0,
    kinematic_viscosity : float = VISCOSITY_WATER / RHO_SEAWATER,
) -> float:
    """ITTC-57 flat-plate friction line c_f = 0.075 / (log₁₀ Re − 2)²."""
    if speed_m_s <= 0 or hull_length_m <= 0:
        raise ValueError("speed and hull length must be > 0")
    reynolds = speed_m_s * hull_length_m / kinematic_viscosity
    return 0.075 / (math.log10(reynolds) - 2.0) ** 2


def deliverable_thrust_underway(
    vessel_speed_m_s : float,
    v_slip_m_s       : float,
    hull_length_m    : float = 10.0,
    rho              : float = RHO_SEAWATER,
) -> float:
    """
    Deliverable thrust density of a slip-surface propulsor underway,
    F/A ≈ c_f ρ U v_slip  [N m⁻²] (WP §4.4.4, wall-jet / control-volume
    resolution: electro-osmosis is a velocity boundary condition, and only
    the wake momentum export is deliverable).

    At U = 10 m/s and the model's own optimistic (unscreened) slip of
    21 mm/s this is ≈0.45 N m⁻² — ~100× below the withdrawn 50 N m⁻²
    design target; at the ≈40 µm/s slip amplitude it is ~10⁻³ N m⁻², and
    at the net slip of the v2.1 erratum (≈0.7 µm/s) ~10⁻⁵ N m⁻².

    This is the first-order relief, valid for v_slip ≪ U. The exact relief
    is ½ c_f ρ [U² − (U − v_slip)²]; see `conveyor_belt_ceiling`.
    """
    c_f = ittc57_friction_coefficient(vessel_speed_m_s, hull_length_m)
    return c_f * rho * vessel_speed_m_s * v_slip_m_s


def conveyor_belt_ceiling(v_slip_m_s: float, other_drag_ratio: float = 0.0) -> float:
    """
    Conveyor-belt speed ceiling U_max = v_slip (WP §4.4.4, corollary 1, as
    corrected by the v2.1 erratum, item E1).

    A wall that drives the adjacent water backward at v_slip sees the
    stream at the relative speed U − v_slip, so its shear is
    ½ c_f ρ (U − v_slip)|U − v_slip|: drag above v_slip, zero at v_slip,
    thrust only below it. A pure slip surface therefore self-propels at
    U = v_slip, independent of hull area and friction coefficient. v2.0
    balanced the full drag against the first-order relief c_f ρ U v_slip
    and obtained 2·v_slip; the dropped term is a quarter of the drag there.

    `other_drag_ratio` φ is any resistance the slip does not relieve (form,
    wave, appendage) as a fraction of skin friction at equal speed; it
    lowers the ceiling to v_slip / (1 + √φ).

    At the model's optimistic slip: ≈2 cm/s. The domain is external slip
    surfaces; a ducted electro-osmotic thruster such as Hansen et al.
    (2020, 2.2 cm/s) is a different machine and is not bound by it.
    """
    if v_slip_m_s < 0:
        raise ValueError("v_slip_m_s must be >= 0")
    if other_drag_ratio < 0:
        raise ValueError("other_drag_ratio must be >= 0")
    return v_slip_m_s / (1.0 + math.sqrt(other_drag_ratio))


# ---------------------------------------------------------------------------
# Formatted output helpers
# ---------------------------------------------------------------------------

def _print_sensitivity(sweep: dict[str, list[SensitivityPoint]]) -> None:
    axes_meta = [
        ("alpha",  "alpha",  ""),
        ("v_slip", "v_slip", " m/s"),
        ("sigma",  "sigma",  " S/m"),
        ("f_c",    "f_c",    " Hz"),
    ]
    for key, _label, unit in axes_meta:
        pts = sweep[key]
        print(f"  {'Parameter':<12}  {'Value':<12}  {'eta':>6}  {'V_drive':>8}")
        print(f"  {'-'*12}  {'-'*12}  {'-'*6}  {'-'*8}")
        for pt in pts:
            val_str = f"{pt.param_value:.4g}{unit}"
            print(f"  {key:<12}  {val_str:<12}  "
                  f"{pt.result.efficiency*100:>5.1f}%  "
                  f"{pt.result.drive_voltage_V:>7.2f}V")
        print()


def _print_section(title: str) -> None:
    width = 62
    print()
    print("=" * width)
    print(f"  {title}")
    print("=" * width)


def _print_debye(r: DebyeLayerResult) -> None:
    print(f"  Debye length         λ_D = {r.debye_length_nm:.4f} nm")
    print(f"  Surface charge         σ = {r.surface_charge:.4f} C m⁻²")
    print(f"  Thrust density       F/A = {r.thrust_density:,.1f} N m⁻²")
    print(f"  EO velocity         u_eo = {r.eo_velocity*1000:.2f} mm s⁻¹")
    print(f"  Fluid power density  P/A = {r.fluid_power/1000:,.1f} kW m⁻²")


def _print_perf(r: PerformanceResult) -> None:
    print(f"  {r.label}")
    print(f"  Drive voltage          V = {r.drive_voltage_V:.2f} V")
    print(f"  Thrust density       F/A = {r.thrust_density:.1f} N m⁻²")
    print(f"  Ohmic loss         P_ohm = {r.ohmic_loss_W_m2:.2f} W m⁻²")
    print(f"  Viscous slip loss  P_vis = {r.viscous_loss_W_m2:.2f} W m⁻²")
    print(f"  Useful power      P_use  = {r.useful_power_W/1000:.2f} kW")
    print(f"  Total power       P_tot  = {r.total_power_W/1000:.2f} kW")
    print(f"  Propulsive efficiency  η = {r.efficiency*100:.1f} %")


# ---------------------------------------------------------------------------
# Main — reference scenario: 10 m boat, 30 m² hull, 10 m/s (≈ 20 knots)
# ---------------------------------------------------------------------------

def main() -> None:
    VESSEL_SPEED   = 10.0   # m/s  (~20 knots)
    HULL_AREA      = 30.0   # m²
    THRUST_TOTAL   = 1_500  # N    (to sustain cruise speed)
    THRUST_PER_M2  = THRUST_TOTAL / HULL_AREA  # = 50 N m⁻²

    print()
    print("  RIMT Simulation Suite — Project Leviathan")
    print(f"  Scenario: {HULL_AREA} m² hull, {VESSEL_SPEED} m/s, {THRUST_TOTAL} N required")

    # --- Model 1 ---
    _print_section("Model 1 — Debye Layer Fundamentals (upper-bound analysis)")
    r1 = analyse_debye_layer()
    _print_debye(r1)
    print()
    print("  NOTE: 1 MV/m is the pulsed peak field on the fast-rise edge of")
    print("  the sawtooth (≈ V_peak / electrode_gap), not a continuous level.")
    print(f"  Required for scenario:  {THRUST_PER_M2:.0f} N m⁻²  (factor {r1.thrust_density/THRUST_PER_M2:,.0f}× headroom)")

    # --- Model 2 ---
    _print_section("Model 2 — Baseline Design (untuned parameters)")
    r2 = parametric_performance(
        vessel_speed_m_s  = VESSEL_SPEED,
        thrust_required_N = THRUST_TOTAL,
        hull_area_m2      = HULL_AREA,
    )
    _print_perf(r2)
    print()
    print("  Dominant loss: displacement-current ohmic heating from the high")
    print("  fixed drive voltage on a thick low-k dielectric.  Illustrates why")
    print("  adaptive voltage control + thin high-k dielectric are required.")

    # --- Model 3 ---
    _print_section("Model 3 — Optimised Design (Ta₂O₅ 500 nm, synchronised wave)")
    r3 = tuned_performance(
        vessel_speed_m_s    = VESSEL_SPEED,
        hull_area_m2        = HULL_AREA,
        thrust_density_N_m2 = THRUST_PER_M2,
    )
    _print_perf(r3)

    # --- Comparison ---
    _print_section("Comparison Summary")
    print(f"  {'Design':<40}  {'η':>6}  {'V_drive':>9}")
    print(f"  {'-'*40}  {'-'*6}  {'-'*9}")
    print(f"  {'Baseline (Model 2)':<40}  {r2.efficiency*100:>5.1f}%  {r2.drive_voltage_V:>8.1f}V")
    print(f"  {'Optimised — Ta₂O₅ 500 nm (Model 3)':<40}  {r3.efficiency*100:>5.1f}%  {r3.drive_voltage_V:>8.2f}V")
    print()
    print("  Efficiency gain from material + synchronisation optimisation:")
    delta = (r3.efficiency - r2.efficiency) * 100
    print(f"  Δη = {delta:+.1f} percentage points")
    print()

    # --- Sensitivity sweep (WP §4.4.2) ---
    _print_section("Sensitivity Sweep — §4.4.2 (one axis varied, others at §3.5 defaults)")
    sweep = sensitivity_sweep(vessel_speed_m_s=VESSEL_SPEED,
                              thrust_density_N_m2=THRUST_PER_M2)
    _print_sensitivity(sweep)

    # --- Dielectric-loss (tan δ) disclosed sensitivity (WP §4.4.3 / RIMT04) ---
    _print_section("Dielectric-loss sensitivity — §4.4.3 (OMITTED channel; default-off)")
    print("  The headline η above counts only ohmic + viscous loss (tan δ = 0).")
    print("  Turning on the omitted Ta₂O₅ dielectric-loss channel across the")
    print("  literature band shows how much it would cost on its own terms:")
    print()
    print(f"  {'tan δ':>8}  {'P_diel':>10}  {'×ohmic':>7}  {'η':>6}")
    print(f"  {'-'*8}  {'-'*10}  {'-'*7}  {'-'*6}")
    for pt in dielectric_loss_sweep(vessel_speed_m_s=VESSEL_SPEED,
                                    thrust_density_N_m2=THRUST_PER_M2):
        pdiel = pt.result.dielectric_loss_W_m2
        ratio = pdiel / pt.result.ohmic_loss_W_m2
        print(f"  {pt.param_value:>8.3f}  {pdiel:>8.0f} W  {ratio:>6.1f}×  "
              f"{pt.result.efficiency*100:>5.0f}%")
    print()
    print("  DISCLOSED as a sensitivity, NOT a new headline (WP §4.4.3): the")
    print("  resolved nominal awaits a measured film tan δ (data-gated → v1.3).")


if __name__ == "__main__":
    main()
