# RIMT Active Anti-Biofouling Hull Skin — Concept Note (B-01)

**The surviving application of the RIMT hardware stack**<br>
**Author:** Gábor Szabó<br>
**Date:** 2026-06-23<br>
**Status:** Concept note — *hypothesised application, not a validated result*<br>
**Companion to:** [RIMT Whitepaper v2.0 — *Proposal and Analytical Falsification*](../whitepaper/RIMT-whitepaper.md) (§5.1, §6)<br>
**License:** CC BY-SA 4.0 International<br>
**DOI:** [10.5281/zenodo.20361267](https://doi.org/10.5281/zenodo.20361267) (concept, always-latest)

---

## Summary

The RIMT propulsion concept was falsified analytically (whitepaper §4.1, §4.4.4): at the 2 MHz carrier seawater is a conductor, so the driving field is screened to ≈ 2 kV/m and the physically consistent electrokinetic coupling is α ≈ 1.8×10⁻⁴; and even granting the model's own optimistic slip, electro-osmosis delivers only wake-export thrust (≈ 0.45 N·m⁻²) under a hull-area-independent speed ceiling U_max ≈ 2·v_slip of centimetres per second. **Propulsion at ship scale is closed.**

This note records what is *not* closed. The same engineered hardware — a dielectric-coated micro-electrode lattice driven at MHz frequencies — is, if anything, **over-specified** for a different and economically meaningful job: **actively suppressing the early stages of marine bio-fouling on the hull surface.** This application is designated **B-01** in the falsification audit (`control/audits/RIMT09-audit-report.md`). It does not depend on deliverable thrust, it operates in a **W·m⁻²** power regime rather than the **kW·m⁻²** propulsion never delivered, and the two arguments that falsified propulsion do not bear on it. It remains a hypothesis with a clearly defined, low-cost gating experiment.

## 1. The problem worth solving

Marine bio-fouling — the sequential colonisation of any submerged surface by dissolved organic conditioning films, then primary bacterial biofilm, then diatoms, then macro-foulers (barnacles, mussels) — is one of the largest avoidable energy costs in shipping. Fouling increases hull drag and imposes industry fuel costs of order **$30 billion per year**, with **up to 40 %** per-vessel fuel penalties on heavily fouled hulls. Conventional mitigations are biocidal coatings (with their own environmental and regulatory cost) and periodic mechanical cleaning or drydocking. An **active, solid-state, biocide-free hull skin that suppresses fouling at its earliest stage** is therefore a target of independent commercial value — even with no propulsion claim attached.

## 2. The proposition (B-01)

Operate the RIMT tile hardware **not as a propulsor but as an active anti-fouling surface.** The electrode lattice and its driver remain as designed; only the operating objective changes — from "ratchet ions for thrust" (falsified) to "agitate the interface enough to prevent biofilm precursors from settling" (the surviving function).

## 3. Mechanism

Two reinforcing effects, both intrinsic to the device's operating principle and both independent of net thrust:

1. **MHz tangential AC-field adhesion disruption.** High-frequency oscillating electric fields at a surface are reported to interfere with the protein-conditioning and bacterial-adhesion stages that precede stable biofilm formation. The effect is documented across the kHz–MHz range and, relevantly for RIMT, is observed at MHz frequencies: in the cited literature a 10 MHz field reduced *Staphylococcus aureus* biofilm to below 60 % of controls within hours, and AC polarisation in the kHz range outperformed DC polarisation at preventing settlement [1, 2]. RIMT's engineered carrier window (2–5 MHz) sits squarely in this regime.

2. **Interfacial micro-agitation.** The ratcheting ion sheath produces a local shear stress at the Electrical Double Layer (EDL) slip plane. Even at the conduction-screened operating point — a tangential field of order ≈ 2 kV·m⁻¹ and a slip of order ≈ 40 µm·s⁻¹ — this micro-agitation is of the right order to disturb the quiescent near-wall micro-environment that early biofilm formation requires. Crucially, **this is exactly the regime conduction screening leaves available** (whitepaper §4.1): the screening that defeats propulsion does not defeat micro-scale interfacial agitation, because agitation does not require deliverable momentum.

## 4. Why it survives the falsification

The two first-order arguments that closed the propulsion case do not touch B-01:

| Falsification argument (propulsion) | Bearing on B-01 (anti-fouling) |
|---|---|
| **Conduction screening** caps the coupling at α ≈ 1.8×10⁻⁴ and the slip at ≈ 40 µm·s⁻¹ | **Not fatal.** Adhesion disruption needs an *agitated interface*, not a large coupling. The screened field and µm·s⁻¹ slip are of the right order for the near-wall micro-environment. |
| **Conveyor-belt ceiling** caps deliverable thrust at the wake export (≈ 0.45 N·m⁻²), U_max ≈ 2·v_slip | **Irrelevant.** B-01 makes no thrust or speed claim; momentum export is not the quantity of interest. |

The decisive point is **power scale.** Propulsion required delivering of order **kW·m⁻²** of useful mechanical power across the hull — which the physics denies. Anti-fouling requires only enough interfacial electrical agitation to perturb a settling micro-organism: a **W·m⁻²-class duty**. The hardware that cannot meet the propulsion budget meets the anti-fouling budget with margin to spare.

## 5. What the existing hardware gives for free

B-01 reuses the entire engineered stack with no new components:

- **Interdigitated electrode lattice** (finger width 10 µm, gap 5 µm, pattern wavelength 30 µm) — the field applicator.
- **500 nm Ta₂O₅ ALD dielectric** — chloride-stable, Faradaic-blocking; keeps the skin biocide-free and non-electrolytic in normal operation.
- **GaN MHz drive** — already designed for the 2–5 MHz window the AC-field effect wants.
- **Tile fault isolation** (30 cm × 30 cm tiles, per-tile de-energisation) — graceful degradation across a hull-scale surface.
- **Salinity-adaptive drive** (real-time impedance sensing) — maintains the operating point from open ocean to estuary.

## 6. Honest framing and limitations

This note inherits the project's falsification posture: **B-01 is a hypothesis, not a demonstrated result.**

- The **magnitude** of AC-field fouling suppression on a Ta₂O₅ surface under realistic seawater flow has **not been characterised**; the cited literature is for other materials and quiescent or low-flow conditions.
- An intact 500 nm Ta₂O₅ dielectric **blocks Faradaic current at all operating frequencies by design** — so the skin **cannot** use electrolytic bubble generation as a cleaning mechanism through the intact dielectric. Any active electrolytic cleaning would require a dedicated sacrificial-electrode region with a thinned or deliberately permeable dielectric — a separate design this note does not specify.
- B-01 addresses **prevention of early settlement**, not removal of established macro-fouling.
- **Detachment into a standalone project is open and author-gated.** This note keeps the application in-project (per `control/PIVOT.md` decision 3); whether it becomes its own effort is the author's call.

## 7. The gating experiment

The experiment that would test B-01 is far cheaper than the propulsion bench (which the whitepaper retains as a µN-class null-confirmation):

> **Fouling-rate assay on a driven vs. undriven Ta₂O₅ coupon under marine flow.** Coat two identical electrode coupons with 500 nm ALD Ta₂O₅; drive one at the 2–5 MHz operating point, leave the other passive; expose both to the same natural-seawater flow loop (or field immersion) for a fixed colonisation period; quantify biofilm coverage and adhesion strength (e.g. by fluorescence/biomass assay and a controlled wall-shear detachment test). A statistically significant reduction on the driven coupon would support B-01; a null would close it. No thrust measurement, and no µN-class balance, is required.

## 8. Relationship to the main record

This note is a forward thread of the falsification record, not a new claim of viability. The propulsion verdict stands: RIMT cannot propel a surface vessel at design speeds. B-01 is offered in the same open posture — a specific, testable, honestly-bounded hypothesis about the one job the engineered hardware can still credibly do. All quantitative claims here are governed by the project's data-sync registry; no historical (v1.2, withdrawn) propulsion figure is asserted as achievable.

## References

The AC electric-field anti-fouling effect this note relies on is documented in the electrical-control-of-biofouling literature. Representative primary and review sources:

1. Hong, S. H. *et al.* "Electrical methods of controlling bacterial adhesion and biofilm on device surfaces." *Review of medical-device antifouling by applied electric fields; AC polarisation found more effective than DC, with MHz-range fields reducing biofilm.*
2. "Prevention of *Staphylococcus epidermidis* biofilm formation using electrical current." *Demonstration that low applied electrical current/fields suppress biofilm formation on electrode surfaces* (PMC6067010).

*(Specific DOIs to be confirmed and added to the whitepaper reference list and `validate_all.py` citation set when B-01 is developed further; the claims above are cited qualitatively pending that step, consistent with the concept-note status of this document.)*

---

*Part of the RIMT falsification record · Project Leviathan · CC BY-SA 4.0 · DOI [10.5281/zenodo.20361267](https://doi.org/10.5281/zenodo.20361267) (concept, always-latest). This is a concept note describing a hypothesised application; it makes no propulsion claim and no validated anti-fouling claim.*
