# RIMT — Industry & Investor Brief

**A solid-state marine propulsion concept at Technology Readiness Level 2 (analytical proof-of-concept).**
**Author:** Gábor Szabó (independent researcher)<br>
**Version:** 1.2 · **Date:** 2026-06-02<br>
**License:** CC BY-SA 4.0 International<br>
**DOI (concept, always-latest):** [10.5281/zenodo.20361267](https://doi.org/10.5281/zenodo.20361267)<br>
**Full disclosure:** [whitepaper](../whitepaper/RIMT-whitepaper.md) · [adversarial critique](../critique/RIMT-adversarial-critique.md) · [comparison](../comparison/RIMT-vs-conventional-comparison.md)

> **Read this first.** RIMT is an openly-published *hypothesis*, not a product or a validated result. No laboratory prototype has been built. The headline efficiency and thrust-density figures are first-order analytical upper bounds, conditional on parameters that have **not** been measured in seawater. This brief exists so a commercial reader can weigh the opportunity *and* the falsification risk honestly — and decide whether the one cheap experiment that would settle it is worth funding. We red-teamed our own idea (the companion critique) and will publish a negative result if the measurement goes against us.

---

## 1. What it is, in one paragraph

Resonant Ionic Momentum Transfer (RIMT) proposes turning the entire wetted hull of a vessel into a distributed, **solid-state engine with no moving parts**. A MHz-frequency asymmetric travelling-wave voltage, applied through a sub-surface micro-electrode lattice and driven by GaN wide-bandgap power electronics, "ratchets" the seawater's natural Na⁺/Cl⁻ ions along the hull; their viscous coupling to the water generates thrust. Operating in a ~2–5 MHz *Faradaic-suppression* band, plus an intact 500 nm dielectric overcoat, is intended to inhibit electrolysis without the heavy magnets of a magnetohydrodynamic (MHD) drive — the architecture that limited the Yamato-1 demonstrator (design max 8 kn, achieved 6.6 kn).

## 2. Why a marine reader might care

| Market driver | Figure |
|---|---|
| Biofouling fuel-cost burden, industry-wide | **~$30 B/yr**; up to **40 %** fuel penalty, up to **55 %** emissions rise on heavily-fouled hulls |
| Shipping's share of global CO₂ | **~3 %**; IMO net-zero target **≈ 2050** |
| Conventional screw-propeller efficiency ceiling | **~70–72 %** (open-water, best case) |

A no-moving-parts hull drive promises a possible step-change on three axes at once — efficiency, radiated noise, and a *hypothesised* anti-fouling co-benefit — which is why the concept is worth a careful, sceptical look rather than dismissal.

## 3. The numbers — with their caveats attached

| Quantity | Modelled value | Honest status |
|---|---|---|
| Efficiency η (optimised, Model 3) | **83 %** tile-boundary at the assumed coupling α = 0.005 | Upper bound, **conditional on α**. Band 52–96 % across α ∈ [0.001, 0.05]; unenhanced first-principles **floor ≈ 17 %**; full battery-to-thrust chain ≈ 80 % |
| Efficiency η (un-tuned, Model 2) | 3 % | Shows fixed-voltage drive is non-viable; adaptive control is essential |
| Thrust density | **50 N/m²** (Maxwell-stress route) | A momentum cross-check gives ~0.1–1 N/m² — an **unresolved 1–2 order-of-magnitude gap** (WP §4.4.4) |
| Dielectric loss (tan δ) | not in the headline budget | A disclosed sensitivity that alone could pull η toward **≈ 41 %** (WP §4.4.3) |

These are not marketing numbers. The adversarial critique rates the headline thrust-density and efficiency claims **unsupported pending direct measurement** (2 "Fatal-risk" findings of 13), and this brief endorses that reading.

## 4. The investment thesis is the *cheapness of falsification*

The single most valuable action this disclosure enables is **one bench experiment** that resolves the two most load-bearing unknowns at once:

> A 10 cm × 10 cm dielectric-coated electrode array in 0.6 M salt water, driven by a commercial GaN evaluation board at 2 MHz, with thrust read on a ±10 mN torsion balance. The design thrust density would produce ≈ 0.5 N on the plate; the concentration-suppression counter-hypothesis predicts 5–50 mN. **The two outcomes are an order of magnitude apart — the result is dispositive either way.**

A well-instrumented version of this bench programme is informally costed at **order $0.2 M** (WP Appendix D.0). That is a decisive go/no-go gate for a fraction of a seed round — the asymmetry a technical investor looks for: small, bounded spend to convert a TRL-2 hypothesis into either a fundable result or a clean, publishable kill.

## 5. Cost trajectory (speculative, flagged)

The two cost drivers at production scale are (i) sub-15 µm electrode patterning on flexible substrate and (ii) 500 nm large-area ALD dielectric — both gated on the maturity of roll-to-roll flexible-electronics and ALD lines now in industrial development. GaN modules are a secondary, already-commoditising cost. A conventional diesel-mechanical drivetrain for a mid-range 20 m vessel runs **~$50 k–$120 k installed**; an order-of-magnitude plausibility figure for a mature-scale SSIH installation is **$\mathcal{O}(10^5)$ USD** — *consistent* with that range but with **no bottom-up bill of materials yet performed**. First-of-kind units would cost substantially more.

## 6. What would kill it (and we say so up front)

- **Coupling collapse in real seawater.** Induced-charge electrokinetics weakens at high ionic strength; 0.6 M seawater is ~600× past where dilute theory departs. If the effective α sits at the floor, η falls toward ~17 % and thrust density toward the low end of the gap (WP §4.1, §4.4.4).
- **Manufacturing yield.** A defect-free 500 nm ALD film at hull scale may demand pinhole densities orders of magnitude beyond what large-area ALD currently reports (WP §3.4).
- **Durability & environment.** Dielectric MTBF under marine cycling is unquantified; the baseline design is **not ice-class** (ice abrasion is an area-wide threat).
- **Regulatory.** The 2 MHz band sits just below the 2.1875 MHz GMDSS distress frequency — a SOLAS Chapter IV compatibility constraint requiring engineered mitigation (WP §5.4).

## 7. How to engage

The work is a **defensive publication** (CC BY-SA 4.0) — free to build on, with attribution and share-alike. The author has no laboratory and explicitly invites partners who do: electrokinetics groups, RF/dielectric metrology labs, marine-materials teams, or an investor willing to fund the **$0.2 M decisive bench test** in Appendix D. The most useful next contribution is a *measurement* — favourable or not.

---

*All quantitative claims trace to the published whitepaper v1.2 and its data-sync registry; this brief introduces no new numbers. Prepared as an audience-tailored summary of the open RIMT disclosure — see the [whitepaper](../whitepaper/RIMT-whitepaper.md) for derivations, assumptions, and references.*
