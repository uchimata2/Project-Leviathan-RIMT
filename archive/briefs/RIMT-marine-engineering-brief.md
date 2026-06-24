# RIMT — Marine & Naval Engineering Brief

**Engineering caveats first: what would have to be true for a solid-state ionic hull drive to work.**
**Author:** Gábor Szabó (independent researcher)<br>
**Version:** 1.2 · **Date:** 2026-06-02<br>
**License:** CC BY-SA 4.0 International<br>
**DOI (concept, always-latest):** [10.5281/zenodo.20361267](https://doi.org/10.5281/zenodo.20361267)<br>
**Full disclosure:** [whitepaper](../whitepaper/RIMT-whitepaper.md) · [adversarial critique](../critique/RIMT-adversarial-critique.md) · [comparison](../comparison/RIMT-vs-conventional-comparison.md)

> **Posture.** This is a Technology Readiness Level 2 analytical disclosure — no prototype, no tank test. The numbers below are first-order upper bounds conditional on unmeasured parameters. This brief deliberately leads with the *engineering objections* a marine practitioner would raise, because those objections are the work that matters next. The companion adversarial critique rates the headline thrust-density and efficiency claims unsupported pending direct measurement, and this brief agrees.

---

## 1. The mechanism, briefly

An interdigitated micro-electrode lattice is embedded beneath the wetted hull and overcoated with a thin solid dielectric. A MHz asymmetric "sawtooth" travelling-wave potential drives a directional electro-osmotic slip in the seawater Electrical Double Layer (EDL); the viscous coupling of that slip to the bulk produces a distributed thrust over the hull area, with no propeller, shaft, or moving part. Operation in a ~2–5 MHz *Faradaic-suppression* band plus the intact dielectric is intended to suppress electrolysis (no gas evolution, no electrode corrosion at the design point).

## 2. Baseline engineering parameters (optimised "Model 3" design point)

| Parameter | Value | Note |
|---|---|---|
| Electrode geometry | w = 10 µm, g = 5 µm, λ = 30 µm | finger / gap / wavelength = 2(w+g) |
| Dielectric (optimised) | Ta₂O₅, 500 nm ALD, ε_r ≈ 20–25 | pinhole-free assumption; Al₂O₃ 1 µm PECVD is the baseline |
| Active tile | 30 cm × 30 cm = 0.09 m² | per-tile thrust ≈ 5 N at the design thrust density |
| Carrier frequency | 2 MHz (band 2–5 MHz) | Faradaic-suppression band |
| Drive voltage (tuned) | 5.31 V | vs 200 V fixed on the non-viable baseline |
| Seawater conductivity | σ = 4.8 S/m (0.6 M NaCl, ≈ 35 ppt) | EM skin depth δ ≈ 16 cm at 2 MHz |
| Debye length | κ⁻¹ ≈ 0.39 nm | EDL thickness; Péclet number Pe ≈ 65 |
| Thrust density (headline) | 50 N/m² | **see §3 — unresolved by a momentum cross-check** |

## 3. The physics that gates everything (resolve before engineering)

Two open questions sit upstream of any structural or systems design — if they break unfavourably, the rest is moot:

- **Momentum reconciliation.** The Maxwell-stress route gives 50 N/m²; a Smoluchowski-velocity momentum-flux route gives ~0.1–1 N/m² — a **1–2 order-of-magnitude gap** (WP §4.4.4). The defensible thrust density for this *dielectric-blocked* geometry is not yet established.
- **Coupling at seawater ionic strength.** The phenomenological coupling factor **α = 0.005 is assumed, not derived**. Induced-charge electrokinetics decays with concentration; 0.6 M seawater is ~600× past the onset of departure from dilute theory. The headline 83 % efficiency requires ~25× enhancement over a simple linear divider; the unenhanced first-principles **floor is η ≈ 17 %** (WP §4.1, §4.4.1).

## 4. The hard engineering caveats

**4.1 Dielectric integrity & MTBF.** The 500 nm Ta₂O₅ overcoat is the most mechanically vulnerable element of the system, and it must stay intact for *both* Faradaic suppression and the field profile. Long-term durability under continuous electrochemical cycling, thermal cycling, and turbulent/mechanical stress in seawater is **unquantified**. Per-tile fault isolation (PEM controller) bounds *point* failures, but MTBF is an open experimental question (WP §5.3, §6).

**4.2 ALD defect / pinhole budget.** A single pinhole in a 900 cm² tile may either locally de-rate it or condemn it — unknown. The §3.4 manufacturing-yield budget suggests the required areal defect density may sit **orders of magnitude beyond what large-area ALD currently reports** (refs to ALD defect-decoration studies, WP [13], [14]). This is a yield/cost risk as much as a reliability one.

**4.3 EMI / GMDSS / SOLAS Chapter IV.** The binding RF constraint is **not** far-field radiation (the dielectric keeps fields tangential; seawater skin depth ~15.9 cm attenuates emissions fast) but **in-hull conducted/near-field coupling to the vessel's own MF/HF antenna feeds**. The 2 MHz lower band edge sits immediately below the **2.1875 MHz GMDSS DSC distress frequency**; the 4–5 MHz upper band overlaps the maritime mobile HF allocation — a safety-of-life watch-keeping concern. Three mitigations (WP §5.4), individually or combined:
- (a) Faraday-cage segregation of SSIH wiring from antenna runs, per **IEC 60945**;
- (b) masthead/stern-rail antenna placement for physical separation;
- (c) carrier shift to ≥ 6 MHz — at an efficiency cost (η ≈ 46 % at 5 MHz vs ≈ 83 % at 2 MHz).

**4.4 Salinity & freshwater transit.** Performance is conductivity-dependent; estuarine and freshwater operation needs salinity-adaptive control algorithms (development item, WP §6).

**4.5 Ice and abrasion.** Ice contact is an **area-wide** threat that tile-level fault isolation cannot contain. The baseline design is **not ice-class** without sacrificial/protective overcoats not yet specified (WP Appendix C.7).

**4.6 Thermal vs efficiency.** The previously-omitted dielectric-loss (tan δ) channel is a disclosed sensitivity — on its own terms it could pull η toward ≈ 41 % and adds a hull-surface heat load that must be budgeted (WP §3.3, §4.4.3).

## 5. How to validate — the decisive bench test

A 10 cm × 10 cm dielectric-coated interdigitated array in 0.6 M NaCl, GaN-driven at 2 MHz, thrust read on a **±10 mN torsion balance**: the design thrust density gives ≈ 0.5 N on the plate, while the concentration-suppression expectation gives 5–50 mN — an order-of-magnitude-separated, dispositive result. A simpler dielectric (Parylene-C or ceramic dip-coat) suffices for this bench stage, deferring full ALD cost. The full programme is informally costed at **order $0.2 M** (WP Appendix D.0); the complete set of open questions — momentum, coupling, tan δ, defect density — is gathered as an explicit **call for validation** in WP Appendix D.

---

*All quantitative claims trace to the published whitepaper v1.2 and its data-sync registry; this brief introduces no new numbers. Prepared as an audience-tailored summary of the open RIMT disclosure — see the [whitepaper](../whitepaper/RIMT-whitepaper.md) for derivations, assumptions, and references.*
