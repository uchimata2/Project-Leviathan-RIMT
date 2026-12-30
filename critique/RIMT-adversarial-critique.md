# RIMT — An Adversarial Critique: A Falsification Attempt

**Project Leviathan · Companion red-team analysis to the RIMT Technical Disclosure**<br>
**Author:** Gábor Szabó + AI research collaborators<br>
**Date:** 2026-12-30<br>
**Version:** 2.1 (text unchanged from 2.0 except the §7.1 v2.1 log entry)<br>
**License:** CC BY-SA 4.0 International<br>
**Concept DOI (parent work):** [10.5281/zenodo.20361267](https://doi.org/10.5281/zenodo.20361267) (concept, always-latest)

**Status.** No electrokinetics expert was available; the adopted mitigation was *disclose, don't resolve*: every framing/hygiene correction **and** every Fatal/Fatal-risk physics disclosure (§2.1 momentum cross-check, §2.3 concentration-suppression, the ≈17% first-principles floor, §3.1 defect budget, §3.3 dielectric-loss) went into the paper, with the decisive experiments gathered into WP Appendix D. **Update (2026-06-12):** the project's own first-principles audit subsequently resolved both Fatal-risk findings *analytically — against viability*. §2.1 and §2.3 are now **Confirmed analytically** (see WP v2.0, *Proposal and Analytical Falsification*, §4.4.4 and §4.1); the planned data-gated v1.3 was cancelled and the correction shipped as v2.0. No Verdict below was edited at any point — this critique's permanent judgments were vindicated by the project that commissioned it. See the resolution log (§7.1).

**Reviewed against:** RIMT Technical Disclosure **v1.1** (GitHub commit `817f534`); the Status / resolution-log columns track the **v1.2** disclosure response. Every reference below to a published RIMT *number* remains a *v1.1* claim (the **Verdicts** are permanent and version-independent), so a later corrected paper cannot make this document read as if it were attacking a claim that no longer exists.

---

## Purpose and method

This document is a deliberate attempt to **break** Resonant Ionic Momentum Transfer (RIMT). It is not a summary of the whitepaper's strengths, not a marketing piece, and not a defence. It is written against the project's own interest: the author has no stake in RIMT being correct and would rather publish a sound refutation than an unsound endorsement. Where RIMT survives an attack, that is stated; where it does not, that is stated more loudly.

The standard applied throughout is **steelmanning**: each objection is put in its strongest defensible form, supported by independent calculation or external literature, *before* RIMT is given its best rebuttal. An objection that only defeats a weak strawman is worthless here and is omitted. Three methods do the work:

1. **Independent re-derivation.** The load-bearing numbers were recomputed from first principles in a separate script (`critique/critique_checks.py`), *not* by importing the project's own formulas, so that an error shared between the paper and its simulation cannot hide. That script reproduces the published numbers exactly, which means the critique below attacks the *physics and the modelling choices*, not arithmetic slips.
2. **Conservation-law cross-checks.** Momentum and energy balances are run independently of the paper's chosen route, because the most dangerous errors in a propulsion concept are the ones that satisfy the author's preferred equation while violating a conservation law.
3. **Citation-integrity audit.** The external references that the coupling factor and the net-thrust mechanism rest on were read against what they actually claim, with particular attention to the electrolyte regime in which they were established.

### How to read each objection: Verdict, Status, Confidence

Every objection below closes with three separate labels. They are kept distinct on purpose, so that this critique stays valid even after the whitepaper is corrected.

**Verdict — the physics judgment (permanent).** This is the analysis's standing conclusion about the *claim itself*, independent of how any version of the paper happens to word it. It does not change when the paper is reworded; only new physics or a measurement changes it.

- **Survives** — the objection fails; RIMT's position is sound as stated.
- **Wounded** — the objection lands; a specific caveat, scope limit, or correction is required, but the concept is not destroyed.
- **Fatal / Fatal-risk** — the objection forces a headline claim to be retracted or fundamentally restated.

**Status — the disclosure state (versioned against the paper).** This tracks whether the *current published paper* addresses the finding. It is the only label that moves when the paper is corrected.

- **Undisclosed (v1.1)** — the finding is absent from the paper; the paper does not flag the issue at all.
- **Disclosed-in-body-only (v1.1)** — the body concedes it, but the headline / abstract / README do not.
- **Flagged-open (v1.1)** — the paper already lists it as an explicit open question.
- **Sound (v1.1)** — the paper handles it correctly; no change needed.
- *(after the v1.2 corrections land, statuses flip to)* **Disclosed**, **Reframed**, **Fixed**, or **Resolved** — see the resolution log (§7.1).

A crucial asymmetry: **correcting the paper does not erase the physics verdicts.** *Hygiene* findings (e.g. a citation read backwards, an unconditional headline) genuinely **Resolve** when the wording is fixed. *Physics* findings (the §2.1 momentum gap, the §2.3 concentration suppression) do **not** resolve on rewording — the paper merely stops hiding them; only a bench measurement (§9) moves those verdicts. After the v1.2 corrections this document therefore becomes "the project's own red-team of v1.1, what it found, how v1.2 responded, and what is still open."

**Confidence — how strongly the critique itself stands behind the finding (High / Medium / Low).** Stated so a reviewer (or the author) sees exactly where to push. Where the *direction* of an effect is solid but its *magnitude* is not, that is said explicitly rather than hidden behind a single precise-looking number.

A consolidated scorecard (§7), the resolution log (§7.1), an honest overall verdict (§8), and the experiments that would actually settle each open question (§9) appear at the end.

The reference design point under attack is the whitepaper's Model 3: a 500 nm Ta₂O₅ ALD dielectric, $f_c = 2$ MHz asymmetric sawtooth, solved drive voltage $V \approx 5.31$ V, coupling factor $\alpha = 0.005$, wave–fluid slip $v_\mathrm{slip} = 0.2$ m/s, delivering thrust density $50$ N m⁻² at tile-boundary efficiency $\eta \approx 83\%$ (full chain $\approx 80\%$). All numerical values are quoted consistently with the whitepaper and its data-sync registry.

---

## 1. Conceptual / first-principles objections

### 1.1 Does the asymmetric sawtooth produce *net* thrust, or does it time-average to zero?

**Steelman.** A reactive, purely capacitive system driven by a periodic field stores and returns energy each cycle and exerts no net force: the time-average of a force that is *linear* in the applied field $E(t)$ over a symmetric or zero-mean drive is zero. The "grab and release" narrative — fast-rise displaces ions one way, slow-fall lets them relax back — is exactly the kind of story that sounds directional but integrates to nothing, because whatever momentum the fast edge injects, the slow edge and the inter-cycle reset must remove if the system is linear and returns to its initial state every period. If RIMT's net thrust is an artefact of confusing instantaneous force with cycle-averaged force, the entire concept is stillborn.

**RIMT's rebuttal.** The thrust does not come from the linear-in-$E$ term. Electro-osmotic body force on the induced double layer is **quadratic** in the field: the surface charge $\sigma_\mathrm{surf} \propto V$ is itself induced by the same drive that supplies the tangential field $E_\parallel \propto V$, so the force density $\sigma_\mathrm{surf} E_\parallel \propto V^2$ does **not** reverse sign when the drive reverses. This is precisely the "time-independent zero mode" that Shrestha, Kirkinis & Olvera de la Cruz [1] derive for traveling-wave electro-osmosis: a unidirectional, time-averaged velocity component arising from the quadratic nonlinearity in the Stokes equations. The whitepaper's thrust law $F/A = \tfrac{1}{2}\,\varepsilon_0 \varepsilon_r \alpha\, V^2/d^2$ has exactly this quadratic form, and the spatial symmetry-breaking needed to pick a direction is supplied by the traveling phase pattern, not by the temporal sawtooth asymmetry alone. The mechanism that generates net flow is established physics, demonstrated experimentally at microfluidic scale.

**Verdict (physics, permanent): Survives.** The "averages to zero" objection fails. Net time-averaged flow from a quadratic zero mode under a traveling wave is real and independently published [1, 5]. Note, however, that this rebuttal quietly *demotes* the sawtooth asymmetry from "the source of thrust" to "a second-order enhancement," which matters for §1.3 and §2.2: the directionality is carried mainly by the traveling wave, and the literature value for the mobility-asymmetry contribution that the sawtooth exploits [3] is a *small correction*, not the main term. The whitepaper's framing of the 1:4 sawtooth as the defining mechanism overstates its role.

**Status (v1.1 → v1.2): Resolved (framing applied).** v1.1 named the 1:4 sawtooth as the defining mechanism; v1.2 §3.3 (prose ×2 + Figure-2 caption) demotes it to a *second-order enhancement* of the travelling-wave zero mode and ion-mobility asymmetry (§2) (item 1). **Confidence: High** — the quadratic zero mode is established physics with independent publication [1, 5].

### 1.2 Newton's third law: where does the reaction momentum go?

**Steelman.** Thrust requires expelling momentum. A propeller throws a column of water astern; a rocket throws mass. If RIMT merely recirculates ions back and forth within a double layer that is bonded to the hull, the internal forces cancel and there is no net momentum flux to the surrounding ocean — the hull pushes on its own boundary layer and goes nowhere, like pushing on the dashboard of your own car.

**RIMT's rebuttal.** In steady state the tangential electro-osmotic force drives a near-wall fluid jet; the momentum carried away in that jet (or, equivalently, the momentum deficit/surplus convected downstream in the boundary layer) is the reaction that thrusts the hull forward. This is the same momentum bookkeeping as any wall-jet or boundary-layer-control thruster, and it does close *in principle*.

**Verdict (physics, permanent): Survives in principle — but the bookkeeping only closes if §2.1 closes.** The objection does not defeat the concept conceptually, but it exposes the load-bearing quantitative question: *is the momentum flux of the achievable jet actually equal to the claimed 50 N m⁻²?* That is not a conceptual question; it is the calculation in §2.1, where RIMT runs into serious trouble.

**Status (vs WP v1.1): Contingent on §2.1.** No standalone disclosure fix; this resolves only when the §2.1 thrust-density question resolves. **Confidence: Medium** — the in-principle momentum closure is sound; the verdict is hostage to the §2.1 magnitude. *(v2.0 update: §2.1 has since been resolved analytically — against the design figure; the bookkeeping closes, at the small wake-export value. See §2.1's v2.0 Status and §7.1.)*

### 1.3 Is "solid-state engine" a new mechanism, or a rebranding of known electrokinetics?

**Steelman.** Strip away the nomenclature — "Resonant Ionic Momentum Transfer," "solid-state ionic hull," "IC-TWEO" — and what remains is traveling-wave electro-osmosis (TWEO) over a dielectric-coated electrode array: induced-charge electro-osmosis [5] with a traveling phase pattern [1, 3, 4]. None of these is new. The word "resonant" appears in the name but no resonance is identified anywhere in the physics (there is no resonant frequency, no $Q$, no driven oscillator near an eigenfrequency; $f_c$ is chosen for Faradaic suppression and ohmic economy, not resonance). "Solid-state engine" is an evocative label for a pump that has been demonstrated in capillaries since the 2000s. A skeptic is entitled to ask whether the contribution is physics or branding.

**RIMT's rebuttal.** The whitepaper is, to its credit, fairly candid here: §4.5 explicitly states that "IC-TWEO is introduced here as a convenience tag … and is not a term of art," and that the constituent mechanisms are covered separately in [1, 5] and [3, 4]. The claimed novelty (§2, and the prior-art file) is **not** a new mechanism but a new *application and regime*: TWEO applied to a macroscopic hull surface as distributed primary propulsion, in seawater, with a Faradaic-blocking dielectric and a modular GaN tile architecture. That synthesis does appear to be unprecedented.

**Verdict (physics, permanent): Wounded.** The novelty is real but narrower than the rhetoric. "Resonant" is unjustified and should be dropped or defined — there is no resonance in the model. "Solid-state engine" is defensible as a description of the architecture but not as a claim of new physics. The contribution is *engineering synthesis and regime extrapolation*, and the critique's most important consequence is this: **extrapolating a microfluidic mechanism into a new regime is exactly where hidden physics bites — see §2.3.** A concept whose only novelty is "the same mechanism, but at hull scale in seawater" lives or dies on whether the mechanism actually survives the regime change. It largely does not.

**Status (v1.1 → v1.2): Resolved (framing applied).** v1.1 §4.5 conceded "IC-TWEO … is not a term of art," but the title and abstract retained "Resonant" undefined. v1.2 §1.3 adds an explicit clarifier that *resonant* denotes frequency-matched ratcheting (matching $f_c$ to the EDL-charging and ion-transit time scales), **not** a sharp high-$Q$ LC or eigenfrequency resonance; "solid-state" is retained as an architecture descriptor only (item 1). **Confidence: High** — that no resonance ($Q$, eigenfrequency, driven oscillator) appears anywhere in the model is a matter of definitional fact, not interpretation.

---

## 2. Physics / calculation objections

This is where RIMT is most exposed, and where the independent re-derivation does the most damage.

### 2.1 The thrust density does not survive a momentum cross-check (a 1–2 order-of-magnitude inconsistency)

**Steelman.** The whitepaper computes thrust two different ways and never reconciles them. On the simplest accounting they disagree by one to two orders of magnitude.

- **Route A — what the fluid can actually carry.** §4.1 computes the Smoluchowski electro-osmotic velocity at the peak tangential field ($E_\parallel \approx 1.06$ MV m⁻¹): $v_\mathrm{eo}^\mathrm{peak} \approx 21$ mm s⁻¹, time-averaged $\approx 10$ mm s⁻¹. The thrust a near-wall jet can deliver is bounded by its momentum flux, $F/A \sim \rho\, v_\mathrm{eo}^2$. With $\rho = 1025$ kg m⁻³, this gives **$F/A \approx 0.45$ N m⁻² at peak velocity, $\approx 0.11$ N m⁻² time-averaged.** Equivalently, to carry $50$ N m⁻² of momentum flux the jet must move at $v_\mathrm{jet} = \sqrt{(F/A)/\rho} \approx 0.22$ m s⁻¹ — about **ten times faster** than the EO velocity §4.1 itself computes.

- **Route B — what the model asserts.** §4.4 uses the Maxwell-stress form $F/A = \tfrac{1}{2}\sigma_\mathrm{surf} E_\mathrm{water} = 50$ N m⁻², where $\sigma_\mathrm{surf} = \varepsilon_0\varepsilon_r V/d \approx 1.88$ mC m⁻² is the **full induced charge on the dielectric capacitor**.

On the simplest momentum estimate, Route B exceeds Route A by a factor of **≈ 110× (peak) to ≈ 450× (time-averaged)**, independently reproduced in `critique_checks.py`. Those exact multipliers should not be over-read — the $\rho\,v_\mathrm{eo}^2$ form is a *thin-jet lower bound* on deliverable momentum flux (see the rebuttal below), so the defensible, version-robust statement is that the two routes disagree by **one to two orders of magnitude**, not by a precise 112×. Model 1 makes the overcount even starker: at the 1 MV m⁻¹ pulsed field it reports a "thrust density" of $\approx 54{,}000$ N m⁻² and claims a "$1081\times$ headroom" over the requirement — a figure obtained by multiplying the *entire* Gouy–Chapman surface charge ($\approx 0.054$ C m⁻²) by the full field, as if every charge in the double layer were rigidly and losslessly coupled to the bulk water at the peak instantaneous field, continuously. It is not. The binding constraint on a propulsion device is the momentum flux of the fluid it can actually move, not the electrostatic force on charge that is screened within $0.39$ nm of a wall.

**RIMT's rebuttal (steelmanned).** The Maxwell-stress force *is* physically real — it is the force on the induced charge — and the factor $\tfrac{1}{2}$ and the coupling factor $\alpha$ are meant to discount it down to the deliverable fraction. More importantly, Route A's $\rho\,v_\mathrm{eo}^2$ bound is *not* tight. It treats deliverable thrust as the momentum flux of a thin sheet moving at the Smoluchowski slip velocity, but a real near-wall electro-osmotic flow is a *wall jet*: it has a finite momentum thickness, it entrains and accelerates surrounding fluid, and the relevant thrust is the momentum-flux integral $\int \rho\,u^2\,\mathrm{d}y$ across the whole jet, not $\rho\,v_\mathrm{slip}^2$ evaluated at a point. A jet that is, say, an order of magnitude thicker than the bare slip layer, or that drives a pressure-coupled recirculation, carries proportionally more momentum than the crude estimate credits. So a determined defender can argue that Route A *understates* deliverable thrust, and the whitepaper itself flags, in §4.5, that "whether the released ion sheath transfers its acquired momentum to bulk water with the efficiency assumed in §4.4 or back-scatters a fraction of it … is identified as an … open question." The gap is, in a weak sense, acknowledged.

**Why the rebuttal is insufficient.** Grant the wall-jet argument its strongest form and it still does not close the gap — it narrows it. The $\alpha$ in Route B multiplies the *field*, not the *momentum-transfer efficiency*, so nothing in the model reconciles the force on the charge (Route B) with the momentum flux of the jet that force can produce (Route A); a thicker-jet or entrainment correction might recover an order of magnitude, but recovering *two* would require the effective momentum-bearing layer to be hundreds of times the bare slip layer, for which the paper offers no mechanism and no integral. The two routes describe the same physical thrust and must agree; they do not, and the paper presents only the larger one as the design thrust while presenting the smaller one (the EO velocity) as supporting narrative in an adjacent subsection. A reader who computes Route A independently finds an achievable thrust density of **order 0.1–1 N m⁻²** on the simplest accounting — even a generous wall-jet correction leaves it well short of 50, and at sub-10 N m⁻² the reference vessel's thrust budget does not close without a large multiple of the assumed wetted area. The §4.5 "open question" framing understates this: it is not a second-order momentum-transfer-efficiency correction, it is a **one-to-two-order-of-magnitude inconsistency** at the centre of the thrust budget, and the paper must either supply the wall-jet momentum integral that closes it or retract the figure.

**Verdict (physics, permanent): Fatal to the $50$ N m⁻² thrust-density claim as derived.** The thrust density is not established by a consistent momentum balance. Either (a) the Smoluchowski EO velocity of §4.1 is a gross underestimate of the true near-wall slip — in which case §4.1 is wrong and must be redone — or (b) the Maxwell-stress thrust of §4.4 is a gross overestimate of deliverable thrust — in which case the headline $50$ N m⁻² and everything scaled from it (1500 N, 15 kW, the propeller comparison) must be retracted. One of the two must give. The whitepaper cannot keep both.

**Status (v1.1 → v1.2): Disclosed (not resolved).** v1.1 reconciled the two routes nowhere. v1.2 adds §4.4.4 ("Momentum cross-check: an unresolved thrust-density discrepancy"), which presents both routes, states the one-to-two-order-of-magnitude gap explicitly, declines to validate 50 N m⁻² or to adopt 0.1–1 N m⁻² as the answer, and flags the reconciliation as the decisive open question (Appendix D / D.1). The Verdict is unchanged: this is a *disclosure*, not a resolution — closing the gap (a wall-jet momentum integral, or a direct thrust measurement) is deferred to a data-gated v1.3. **Confidence: High that an unreconciled gap exists; Medium on its size.** That the two routes disagree is robust and arithmetic-checked; the exact factor is soft — the simple $\rho v^2$ estimate is a thin-jet lower bound and a fuller wall-jet/boundary-layer accounting could narrow it, so the defensible statement is **"1–2 orders of magnitude," not a precise 112×** (see the magnitude discussion above).

**Status (v1.2 → v2.0): Confirmed analytically.** The wall-jet / control-volume analysis this objection demanded was carried out by the project's own audit (2026-06-12) and resolves the discrepancy **in favour of the momentum-flux route**: electro-osmosis imposes a *velocity* boundary condition, deliverable thrust is the momentum flux exported into the wake, and a hard self-propulsion speed ceiling $U_\mathrm{max} \approx 2\,v_\mathrm{slip}$ follows — see WP v2.0 §4.4.4 *(the factor is corrected to 1 in v2.1; see §7.1)*. Of the Verdict's two alternatives, (b) gave: the Maxwell-stress figure was the gross overestimate, and the design thrust density and everything scaled from it is withdrawn in v2.0. The Verdict above is unchanged — and vindicated.

### 2.2 Efficiency rides on a coupling factor that is, by the paper's own admission, nearly a free parameter

**Steelman.** The headline $\eta \approx 83\%$ is not a prediction; it is a consequence of *choosing* $\alpha = 0.005$. The model inverts a target thrust density to solve for drive voltage, so the ohmic loss — the dominant loss term — scales as $V^2 \propto \alpha^{-1}$. The efficiency is therefore a direct function of an unmeasured input. The only first-principles estimate the paper offers for $\alpha$ is the linear two-capacitor divider, which gives $\alpha \approx 2\times10^{-4}$ — and at that value the independent re-derivation gives **$\eta \approx 17\%$, far below the ~70–72% propeller ceiling the paper claims to beat.** The headline figure requires $\alpha$ to be **25× larger** than the only value the paper actually derives. Choosing the "geometric mid-point of the literature range" is curve-selection, not physics. The efficiency figure has already been revised sharply downward once before, under a waveform form-factor correction; a number that mobile is a fitted output, not a result.

**RIMT's rebuttal.** This is the one major weakness the whitepaper confronts head-on. §4.1 states plainly that $\alpha$ "is treated as a phenomenological coupling-efficiency parameter that must be characterised experimentally; it is not derived." §4.4.1 publishes the full $\eta(\alpha)$ sensitivity table (52–96% across $\alpha \in [0.001, 0.05]$), explicitly warns that "the headline $\eta \approx 83\%$ is not robust against an order-of-magnitude downward revision in $\alpha$," and names measuring $\alpha$ as the first prototype deliverable. Appendix C.1 repeats the concession. This is unusually honest for a disclosure document.

**Verdict (physics, permanent): Wounded (and the honesty is genuine — but the framing is not consistent across the document).** The body of the paper is candid; the *headline* is not. The abstract, the README table, and the §7 conclusion all assert that RIMT "exceeds the practical efficiency ceiling of mechanical propulsion by approximately ten percentage points," presenting the $\alpha = 0.005$ figure as the result. A reader who stops at the abstract or the repository front page is told RIMT beats propellers; only a reader who reaches §4.4.1 learns this requires a 25× upward revision of the sole first-principles estimate. The fix is not more disclaimers in §4.4.1 — they are already excellent — it is to **demote the 83% from headline to conditional** everywhere it appears, and to lead with the honest statement: *first-principles coupling gives $\eta \approx 17\%$; reaching propeller-competitive efficiency requires an experimentally-demonstrated 25× coupling enhancement that has not been shown for this interface.* See §2.3 for why that enhancement is unlikely in seawater specifically.

**Status (v1.1 → v1.2): Reframed + floor disclosed.** v1.1's abstract / README / §7 led with the unconditional 83%; v1.2 demotes it to a modelled value *conditional on α* (52–96% band) across the abstract, §4.4, §7, README, comparison, and infographic, **and now also discloses the ≈17% unenhanced first-principles floor explicitly** (abstract, §4.1, §4.4.1, Appendix C.1) — stating that 83% requires an unproven ~25× coupling enhancement, with the seawater-concentration literature (§2.3) pointing toward the floor. The ≈17% is disclosed as the *floor*, not asserted as the single *resolved* expected value; pinning a single resolved headline is the data-gated v1.3 step. **Confidence: High** — the $\eta(\alpha)$ dependence and the $\alpha \approx 2\times10^{-4}$ linear-divider floor are reproduced independently in `critique_checks.py`; this is the paper's own concession sharpened, not a contested claim.

### 2.3 At seawater ionic strength, the coupling mechanism is expected to be *suppressed*, not enhanced — and a key citation is read backwards

**Steelman.** This is the deepest objection, and it is independent of §2.1 and §2.2. The coupling-factor range $\alpha \in [0.001, 0.05]$ is borrowed from TWEO/ICEO demonstrations in **microfluidic devices using dilute electrolytes** — typically deionised water or sub-millimolar buffers. Seawater is $0.6$ M NaCl, with a Debye length of $\kappa^{-1} \approx 0.39$ nm. Induced-charge electrokinetic flow is well documented to **decay strongly with increasing electrolyte concentration**. Bazant, Kilic, Storey & Ajdari (2009) [C1] review exactly this and call it the "universal decay of ICEO flow with increasing salt concentration," noting that experiments depart significantly from theory already above $c \gtrsim 1$ mM and that linear theory "predicts unrealistically high magnitudes of ICEO slip velocities." Seawater at $0.6$ M is **≈ 600× past the concentration where the discrepancy sets in.** The physical mechanisms are ion crowding (which lowers double-layer differential capacitance) and a steric/viscosity increase near the surface that throttles electro-osmotic mobility. In other words, the literature predicts that the effective coupling in seawater should sit at or below the linear-divider floor ($\alpha \sim 10^{-4}$), **not** at the dilute-solution mid-point of $5\times10^{-3}$ — which by §2.2 means $\eta \approx 17\%$, *below propellers*.

The whitepaper compounds this by **citing the relevant paper backwards.** §4.1 lists "the steric saturation of the Stern layer at the drive voltages of interest [6]" among the effects that "act to *increase* the effective coupling above the linear-divider lower bound." But reference [6] (Olesen, Bazant & Bruus, 2010) finds the opposite: steric effects "act to **suppress** the strongly nonlinear regime in the limit of concentrated electrolytes." A concentrated electrolyte is precisely the seawater regime RIMT operates in. The citation that is invoked to *raise* $\alpha$ is, read correctly, an argument to *lower* it.

**RIMT's rebuttal.** Two partial defences exist. First, RIMT is *dielectric-blocked* induced-charge electro-osmosis, not bare-electrode ACEO; the 500 nm Ta₂O₅ overcoat changes the impedance picture and the device is not identical to the Janus-particle and bare-electrode experiments in [C1]. Second, the relevant slip is driven by the *lateral* field component, and the geometry (tight 5 µm pitch, herringbone fingers) is optimised to maximise lateral coupling. So the dilute-solution scaling is not guaranteed to apply verbatim.

**Why the rebuttal is insufficient.** Both defences cut the wrong way on the central question. The dielectric overcoat does not rescue coupling — it is the very element that *enforces* the small linear-divider voltage division ($\approx 2\times10^{-4}$) that §1.3 itself uses to argue Faradaic safety. You cannot simultaneously claim the dielectric divides the EDL voltage down by 5000× (for safety, §1.3) and that the coupling to the EDL is 25× *better* than that divider (for thrust, §4.1) without a physical mechanism that does both — and the mechanism offered (steric/induced-charge nonlinearity) is the one that [C1] and [6] say is *suppressed* at $0.6$ M. The concentration dependence is not a fine correction; it is a documented effect whose *onset* (departure from dilute theory above $\sim 1$ mM) seawater clears by $\sim 600\times$. Two honest caveats bound how hard this lands, though. First, [C1]'s universal-decay evidence is **bare-electrode / Janus-particle**, while RIMT is **dielectric-blocked**; the *direction* (suppression at high salt) should carry over, but the *quantitative* decay law for a 500 nm-Ta₂O₅-blocked interface is not established by that work. Second, the relevant slip here is lateral-field-driven over an optimised geometry, which the dilute scaling was not derived for. So the correct statement is **expected suppression of unknown magnitude — measurement required (§9)**: the headline coupling is more likely an over-estimate than not, but "exactly at the linear-divider floor" is an expectation, not a derived result.

**Verdict (physics, permanent): Fatal-risk to the headline efficiency; the burden of proof is now firmly on RIMT.** The *direction* is well-supported: on the best available physics the effective $\alpha$ in $0.6$ M seawater is expected to fall well below the dilute-solution mid-point of $5\times10^{-3}$, plausibly toward the linear-divider floor, where $\eta \approx 17\%$ — *not* 83%, and *not* propeller-beating. The *magnitude* of that suppression is genuinely uncertain for this specific device, because the universal-decay literature is **bare-electrode / Janus-particle** ACEO and ICEO, whereas RIMT is **dielectric-blocked** — a materially different impedance picture (see the rebuttal above). So the honest claim is *expected suppression of unknown magnitude; measurement required* — not a pinned 17%. What is *not* uncertain is that the whitepaper does not disclose the concentration-dependence problem at all (it is absent from §4.1, §4.4.1, §5.2, and Appendix C), and that it cites [6] in the wrong direction. This must be corrected: the disclosure should (a) state the concentration-suppression risk explicitly, (b) fix the [6] citation, and (c) reframe the propeller-beating claim as contingent on disproving the universal-decay expectation for this specific interface — which is a high bar.

**Status (v1.1 → v1.2): Disclosed (not resolved) + citation fixed.** The concentration dependence appeared nowhere in v1.1; v1.2 §4.1 now discloses the universal-decay risk explicitly (citing Bazant et al. 2009 as WP ref [12]), states that the direction points the effective α toward — or below — the linear-divider floor (η ≈ 17 %) in 0.6 M seawater, and carries the magnitude as unmeasured for the dielectric-blocked geometry (Appendix D.2). The backwards [6] citation was already corrected in the v1.2 framing pass (§4.1 now reads [6] as a *bound on*, not a booster of, coupling). The Verdict is unchanged: disclosure, not resolution — the magnitude is settled only by measurement. **Confidence: Medium overall — High on direction and on the citation bug, Low on the magnitude for the dielectric-blocked geometry.** Bazant et al. 2009 [C1] unambiguously establishes decay with salt; whether the suppression for a 500 nm-Ta₂O₅-blocked interface reaches the linear-divider floor is not settled by that bare-electrode body of work and can only be measured (§9, experiment 1–2).

**Status (v1.2 → v2.0): Confirmed analytically.** The project's own audit (2026-06-12) showed that conduction screening enforces the suppression this objection predicted, by a mechanism upstream of the concentration effects it cited: at 2 MHz seawater behaves as a conductor (charge relaxation is GHz-scale), the tangential field is current-limited, and the physically consistent coupling **is** the two-capacitor divider value — see WP v2.0 §4.1. The concentration-suppression literature [C1] now argues the true value sits, if anything, *below* that; the magnitude question this Status previously carried as open is thereby settled in direction and bounded from above, with the bench measurement (§9 exp. 1–2) remaining as the empirical null-confirmation. The Verdict above is unchanged — and vindicated.

### 2.4 Faradaic suppression at 2 MHz and at dielectric defects

**Steelman.** Driving at $5.31$ V (Model 3) or $200$ V (Model 2) above a thin film in a conductive electrolyte invites electrolysis. The 1.23 V water-splitting threshold is exceeded by the drive voltage in both models, and any pinhole in the dielectric exposes bare electrode directly to seawater, where local fields can drive Faradaic reactions, gas evolution, electrode corrosion, and pitting that propagates.

**RIMT's rebuttal.** This objection is well answered. Two independent suppressions apply. (a) *Capacitive division:* the intact dielectric drops almost all of the voltage, leaving $V_\mathrm{dl} \approx 1.0$ mV at the double layer (Model 3) — ~1200× below threshold — confirmed by the independent re-derivation. (b) *Kinetic suppression at MHz:* even where the instantaneous voltage is non-trivial, Faradaic charge transfer is slow compared to the 250 ns half-period, so the per-cycle Faradaic charge is negligible relative to the capacitive charge. For defects, §5.3's per-tile GaN fault isolation de-energises a shorted tile within microseconds.

**Verdict (physics, permanent): Survives — with one consistency caveat.** The Faradaic margin is large and the defence is sound. The caveat: §1.3 computes $V_\mathrm{dl}$ using the *linear divider* ($\alpha \approx 2\times10^{-4}$), while §4.1 claims the effective coupling is 25× larger for thrust. If the larger coupling were physically real (it probably is not — see §2.3), $V_\mathrm{dl}$ would rise toward $\sim 26$ mV — still ~50× below threshold, so the margin holds even then, but the document should use one consistent coupling picture rather than the convenient value in each place. The defect case is honestly handled but note the brutal area arithmetic in §3.1.

**Status (vs WP v1.1): Sound, with a minor internal-consistency note.** The Faradaic defence needs no change; the "use one coupling picture, not the convenient value in each place" note is optional hygiene that rides along with #83's coupling reframing. **Confidence: High** — both $V_\mathrm{dl}$ values are well below the 1.23 V threshold and are reproduced in `critique_checks.py`; the margin holds under either coupling assumption.

### 2.5 Smoluchowski applicability, Péclet number, and double-layer charging time at MHz

**Steelman.** The Smoluchowski slip formula and the $Pe \approx 65$ Péclet argument are quasi-steady, thin-double-layer results imported wholesale into a 2 MHz, traveling-wave context. The Péclet number uses the inter-electrode gap ($5$ µm) as the length scale, which is generous; a length scale tied to the actual ion excursion ($\sim 12$ nm per half-cycle, by the paper's own §4.5) would give $Pe \ll 1$, i.e. diffusion dominates at the scale the ions actually move. And ACEO/ICEO flow has a characteristic roll-off frequency set by the double-layer RC charging time; operating well above it kills the flow.

**RIMT's rebuttal.** The Péclet objection partly misfires: the relevant convective length for *deterministic transport of the pattern* is indeed the electrode-scale geometry, and the wave-speed Péclet number is enormous, so the traveling pattern is convectively imprinted without diffusive smearing — the $Pe \approx 65$ claim is defensible for its stated purpose. On charging time: because the device is *dielectric-blocked*, the series capacitance is dominated by the small dielectric capacitance, which charges fast (its RC frequency is hundreds of MHz), so 2 MHz is comfortably below the dielectric charging roll-off. The bare-electrode ACEO roll-off (~100 kHz for this geometry) does not directly apply.

**Verdict (physics, permanent): Wounded (mild).** The Péclet and charging-time objections do not land cleanly — the paper's choices are defensible. But the rebuttal on charging time reinforces §2.3: the reason 2 MHz is "fine" for the dielectric is that the dielectric dominates the series capacitance, which is the same fact that divides the EDL voltage down to the linear-divider floor. The frequency objection converts into the coupling objection. The residual wound is that the quasi-steady Smoluchowski slip is applied without a frequency-dependent correction for the finite double-layer response, which would further reduce, not increase, the effective coupling.

**Status (vs WP v1.1): Disclosed-in-body-only.** v1.1 defends $Pe$ and charging time adequately; the missing frequency-dependent slip correction is not flagged. It is a minor addition that, if made, only strengthens §2.3 — captured as a residual note, not a separate #83 line. **Confidence: Medium** — the direction (a finite-response correction lowers, not raises, coupling) is sound; its size is not quantified here.

---

## 3. Materials / engineering objections

### 3.1 Hull-scale defect-free ALD is the unacknowledged showstopper of the materials case

**Steelman.** The entire Faradaic-safety and reliability argument rests on a "pinhole-free" 500 nm Ta₂O₅ film. ALD produces excellent films on *wafers* — areas of $\sim 0.07$ m² (300 mm). A 20 m vessel has hundreds of m² of wetted hull; a container ship has thousands. Pinhole densities in production ALD are small but nonzero (order $10^{-2}$–$10^0$ cm⁻²); at, say, $0.1$ cm⁻², a single $30 \times 30$ cm tile ($900$ cm²) carries $\sim 90$ defects, and a $300$ m² hull carries $\sim 3\times10^5$ defects. The paper's own §1.3 concedes "where the ALD dielectric is locally absent (pinhole defects), this voltage shielding is lost and Faradaic margin collapses at that site." Fault isolation de-energises a *tile* per defect event; if defects are dense, the system de-energises itself. And §6 admits the sub-15 µm electrode lithography and large-area ALD both require roll-to-roll processes that "are in active industrial development but not yet available."

**RIMT's rebuttal.** Tiling bounds the blast radius: a defect kills one $0.09$ m² tile, not the hull, and the design targets ~15% tile attrition tolerance. A bench prototype can use a cheaper dielectric (Parylene-C, ceramic dip-coat) to validate the *mechanism* without solving hull-scale ALD first; manufacturing maturity is a development trajectory, not a physics barrier.

**Verdict (physics, permanent): Wounded — and arguably the binding engineering constraint.** This is not a physics objection (defect-free large-area dielectrics are a manufacturing problem, not a law of nature), but it is the constraint most likely to make RIMT impractical even if the physics worked. The 15% attrition tolerance assumes *sparse* failures; a realistic hull-scale pinhole density could exceed that on day one. The whitepaper is honest that ALD-at-scale is immature but does not connect that immaturity to a quantitative defect-density-versus-tile-attrition budget. That budget should exist and does not. Until it does, "pinhole-free at hull scale" is an assumption carrying the whole reliability case.

**Status (v1.1 → v1.2): Disclosed (defect budget added).** v1.1 §1.3 and §6 conceded ALD-at-scale immaturity but provided no budget. v1.2 §3.4 now adds a defect-density-vs-tile-attrition budget grounded in the ALD pinhole-density literature (WP refs [13, 14]): a 900 cm² tile carries many pinhole sites at reported large-area densities, and (under a condemn-whole-tile reading) the 15 % attrition budget would require a hull-scale defect density two-to-four orders of magnitude below what that literature reports. The Verdict (binding constraint) is unchanged; whether a defect de-rates or condemns a tile is put to the community (Appendix D.4) and remains live until measured. **Confidence: Medium-High** — production-ALD pinhole densities are order-of-magnitude literature values, so the *arithmetic risk* (a single tile carrying tens of defects) is solid; the exact hull-scale density for a marine flexible substrate is not pinned.

### 3.2 GaN switching losses over the entire hull are asserted at 3%, not derived

**Steelman.** The energy chain (Figure 3) assigns a flat 3% loss to the GaN PEM stage. But switching loss scales with the total capacitive load and the frequency: every tile presents the dielectric capacitance $C_\mathrm{diel} \approx 0.35$ mF m⁻², switched at 2 MHz, across the whole wetted hull. For a 300 m² hull that is $\sim 0.1$ F of capacitance cycled $2\times10^6$ times per second. The gate-drive and hard-switching losses integrated over thousands of tiles, plus the reactive power circulating to charge and discharge that capacitance, are not obviously 3%. The single GaN datasheet cited [11] establishes that *one* transistor can switch at MHz with low gate charge; it does not establish the *aggregate* efficiency of a hull-scale distributed inverter network.

**RIMT's rebuttal.** The displacement-current ohmic loss (the dominant electrical loss) is already counted inside the 83% tile figure; the 3% PEM number is only the *converter* loss, and modern resonant/soft-switching GaN converters do achieve 97%+ at these power levels. Reactive power can be recovered with resonant tank design rather than dissipated.

**Verdict (physics, permanent): Wounded.** The 3% is plausible for a well-designed converter but is asserted, not derived, and the hull-scale aggregate (gate drive across thousands of modules, interconnect losses, reactive-power handling, thermal management of distributed inverters) is not modelled. This is a smaller wound than §2.1–§2.3 but it sits in the *full-chain* 80% figure, so it inherits all the upstream uncertainty plus its own.

**Status (vs WP v1.1): Disclosed-in-body-only.** v1.1 quotes 3% from a single-transistor datasheet [11] without a hull-scale aggregate model. A derived aggregate-converter budget is a v1.2 improvement (tracked with the loss-budget work, not gated). **Confidence: Medium** — soft-switching GaN at 97%+ is realistic, so the figure is plausible; the absence of an aggregate derivation is the wound, not a demonstrated error.

### 3.3 Dielectric-loss heating, biofouling, corrosion, and the rest of the environment

**Steelman.** Ta₂O₅ has a non-zero loss tangent ($\tan\delta \sim 10^{-2}$); at 2–5 MHz the volumetric heating $\propto \tan\delta \cdot \omega \cdot \varepsilon \cdot E^2$ could be significant and is *not* in the loss budget (it is deferred to backlog item #44). Biofouling — the stated "most significant operational threat" — has its proposed mitigation (MHz-field anti-adhesion) flagged by the paper itself as unvalidated. Electrode corrosion is dismissed because electrodes are buried, but any breached tile exposes them.

**RIMT's rebuttal.** Dielectric-loss heating is bounded and is being quantified separately (#44); the operating window's upper frequency bound (≤ 5 MHz, ideally 2 MHz) is set partly by this very effect, so it is not ignored, merely not yet integrated. Biofouling and corrosion are explicitly listed as open experimental questions in §6, not claimed as solved.

**Verdict (physics, permanent): Open / Wounded.** These are correctly flagged as unresolved in the whitepaper, so they are not *hidden* failures — but the loss budget that produces "83%" omits dielectric-loss heating entirely, which means the 83% is an upper bound even on its own terms. The cross-reference to #44 is appropriate; this critique does not re-derive the heating bound but notes that until #44 lands, the efficiency figure is missing a known loss channel.

**Status (v1.1 → v1.2): Disclosed / quantified.** The dielectric-loss channel is no longer deferred to backlog: v1.2 §4.4.3 (with Figure 6 and a sensitivity table) discloses it explicitly — $P_\mathrm{diel} = \pi f \varepsilon_0 \varepsilon_r \tan\delta\,V^2/d$, which at the literature-nominal $\tan\delta \approx 0.01$ is ≈6.8× the counted ohmic loss and pulls tile-boundary η from 83% toward ≈41% on its own terms. It is exposed in the simulation as an optional, **default-off** channel (`tan_delta = 0`), so the headline η is unchanged, and a *measured* nominal is folded in only at v1.3 (Appendix D.3). Biofouling and corrosion remain §6 open questions. The Verdict (the 83% omits a known loss channel and is an upper bound even on its own terms) is unchanged and now quantified. **Confidence: Medium** — that the 83% omits a known loss channel is certain; the channel's *size* awaits a measured $\tan\delta$.

---

## 4. Empirical / validation objections

### 4.1 There is no prototype, and the simulation validates algebra, not physics

**Steelman.** Everything above is theory. No RIMT device has been built. The "59 passing unit tests" and the simulation validate that the *code* faithfully implements the *equations* — they are a machine-checked specification of the author's chosen model, nothing more. They cannot validate that the equations describe reality, and in light of §2.1–§2.3 there is specific reason to think they do not. A reader could mistake "59/59 tests passing" for empirical support; it is not. Zero of the load-bearing claims (the coupling factor, the thrust density, the seawater behaviour, the biofouling suppression, the drag reduction) has been measured.

**RIMT's rebuttal.** The whitepaper states this without equivocation: §6 opens "The analysis presented in this disclosure is theoretical and computational; no laboratory prototype … has been constructed or tested," lists the idealisations, and the Data Availability statement describes the test suite accurately as "a machine-checked specification of the numerical results" — not as evidence. The document never claims empirical validation.

**Verdict (physics, permanent): Not yet evidence (honestly labelled).** This is not a flaw in the claims; it is the status of the work, and the whitepaper represents that status accurately. The critique's only sharpening: the gap between "internally consistent first-order model" and "validated physics" is *total*, and §2.1–§2.3 give concrete reasons to expect the model to fail when measured. The single highest-value action for the entire project is the §6(a) bench cell measuring $\alpha$ for a dielectric-coated electrode array in real seawater — because that one measurement would resolve §2.2 and §2.3 at once, and could falsify the headline efficiency in an afternoon.

**Status (vs WP v1.1): Sound.** v1.1 §6 and the Data Availability statement label the empirical status accurately (no false claim of validation); no change required. **Confidence: High** — this is a statement about the work's status, not a contestable physics claim.

---

## 5. Comparison-document objections

### 5.1 The Figure-3 energy chain compares different system boundaries

**Steelman.** Figure 3 (and the comparison document) put "Fuel chemical energy – 100%" at the head of the conventional chain and "Battery electric – 100%" at the head of the RIMT chain, then debit the conventional chain 50% for combustion. This is a tank-to-thrust comparison on one side and a battery-to-thrust comparison on the other. The 50% combustion loss is a *fuel*-side (thermodynamic, Carnot-limited) loss; the RIMT chain simply *starts after* the equivalent loss by beginning at stored electricity, silently excluding the generation losses incurred to produce that electricity (grid generation at ~40–60% if fossil, plus battery charge/discharge losses). On a consistent well-to-thrust basis — counting how the electricity was made — the RIMT advantage narrows substantially, and against renewable charging the conventional chain should arguably also be re-based. The comparison flatters RIMT by choice of boundary.

**RIMT's rebuttal.** Comparing an electric drivetrain to a combustion drivetrain at their respective stored-energy carriers (fuel tank vs battery) is a standard and not unreasonable convention, and the figure footnote does label the boundaries. The combustion loss is genuinely intrinsic to thermal engines and genuinely absent from electric drives.

**Verdict (physics, permanent): Wounded.** The comparison is defensible *if* the boundary asymmetry is made explicit and the well-to-thrust caveat is stated. As drawn, it overstates the RIMT advantage to any reader who does not notice that one chain pays its generation loss on-screen and the other pays it off-screen. The honest framing is "tank-to-thrust vs battery-to-thrust; upstream generation excluded on both sides," with a note that including it changes the picture.

**Status (v1.1 → v1.2): Resolved (hygiene fixed).** v1.1's figure footnote labelled the boundaries but stated no explicit well-to-thrust caveat. v1.2 adds that caveat to the Figure-3 caption (both chains run store-to-thrust; upstream generation excluded on both sides), with an α-conditionality note (item 1). **Confidence: High** — the boundary asymmetry is a structural fact of the figure, not a contested estimate.

### 5.2 "Beats the 70–72% propeller ceiling" mixes efficiency boundaries

**Steelman.** The propeller ceiling of ~70–72% is the *open-water propeller efficiency* — a single component. RIMT's 83% is *tile-boundary* efficiency. Comparing them is component-to-subsystem. The apples-to-apples comparison is either RIMT-tile vs propeller-only, or RIMT-full-chain (80%) vs conventional-full-chain (~33%). The paper sometimes uses the favourable mismatch ("exceeds the propeller ceiling by ~10 points") when the honest full-chain comparison (80% vs 33%) is *more* favourable but also *more* dependent on the contested 83%.

**RIMT's rebuttal.** Figure 3 does present the full-chain-to-full-chain comparison (80% vs 33%) correctly, and the text labels the 83% as tile-boundary. The "beats the propeller ceiling" line is rhetorical shorthand, not the core quantitative claim.

**Verdict (physics, permanent): Wounded.** The full-chain comparison in Figure 3 is the right one and is internally labelled. The repeated "beats the 70–72% propeller ceiling" framing in the abstract and conclusion is a boundary mismatch and should be dropped in favour of the full-chain statement — which is correct *arithmetically* but inherits the entire §2 problem: 80% full-chain is only real if the 83% tile figure is real, and §2.1–§2.3 argue it is not.

**Status (v1.1 → v1.2): Resolved — framing (substance still rides on §2).** v1.1's abstract and conclusion recurrently used the "beats the 70–72% propeller ceiling" shorthand; v1.2 demotes it to a *conditional* statement (the 52–96% α-band straddles the ceiling) across the abstract, §4.4, §7, README, and the comparison scorecard (item 1). **Confidence: High** — component-vs-subsystem boundary mismatch is definitional; the downstream dependence on the contested 83% is the substantive part, covered under §2.2–§2.3.

---

## 6. What the whitepaper already gets right (steelman discipline cuts both ways)

A brutal critique that refused to credit the document's genuine strengths would itself be a strawman. For the record:

- **The net-thrust mechanism is sound** and correctly attributed to a real, published nonlinear zero mode (§1.1).
- **The α-as-free-parameter weakness is confronted, not hidden** — §4.1, §4.4.1, and Appendix C.1 are unusually candid, and the $\eta(\alpha)$ sensitivity table is exactly the right disclosure (§2.2).
- **The empirical status is represented honestly** — no false claim of validation (§4.1).
- **The Faradaic-safety argument holds** (§2.4).
- **Freshwater collapse, planing-speed inapplicability, EMI/GMDSS risk, ice abrasion, and dielectric MTBF are all disclosed** as limitations rather than buried (Appendix C.3–C.8, §5).
- **The arithmetic is correct** — the independent re-derivation reproduces every published number.

The problem is not dishonesty. It is that the two deepest objections — the 1–2 order-of-magnitude thrust-route inconsistency (§2.1) and the concentration-suppression of the coupling factor in seawater (§2.3) — are **not in the document at all**, and the headline framing is calibrated to the optimistic interior values rather than to the first-principles floor.

---

## 7. Scorecard

**Verdict** is the permanent physics judgment; **Status** is the disclosure state — tracked against WP v1.2, with the 2026-06-12 v2.0 flips shown inline (it is the only column that moves when the paper is corrected — see the resolution log, §7.1); **Confidence** is how strongly this critique stands behind the finding.

| # | Objection | Axis | Verdict (permanent) | Status (as of v1.2) | Confidence |
|---|---|---|---|---|---|
| 1.1 | Net thrust averages to zero | Conceptual | **Survives** | Resolved (v1.2 framing) | High |
| 1.2 | Reaction-momentum bookkeeping | Conceptual | **Survives (conditional)** | Contingent on §2.1 → closed against the claim (v2.0) | Medium |
| 1.3 | "Resonant" / "solid-state engine" overstate novelty | Conceptual | **Wounded** | Resolved (v1.2 framing) | High |
| 2.1 | Thrust density: Maxwell-stress vs momentum-flux disagree by 1–2 orders of magnitude | Physics | **Fatal** (50 N m⁻² as derived) | Disclosed v1.2 → **Confirmed analytically (v2.0 §4.4.4)** | High (gap) / Medium (size) |
| 2.2 | η rides on a near-free coupling factor (25× above first-principles floor) | Physics | **Wounded** | Reframed + floor disclosed (v1.2) | High |
| 2.3 | Coupling suppressed at seawater ionic strength; ref [6] cited backwards | Physics | **Fatal-risk** (headline η likely false) | Disclosed v1.2; citation fixed → **Confirmed analytically (v2.0 §4.1)** | Medium (High dir / Low magnitude) |
| 2.4 | Faradaic leakage at 2 MHz / at defects | Physics | **Survives** (coupling-consistency caveat) | Sound | High |
| 2.5 | Smoluchowski/Pe/charging-time at MHz | Physics | **Wounded (mild)** | Disclosed-in-body | Medium |
| 3.1 | Hull-scale defect-free ALD; defect-density vs attrition budget | Materials | **Wounded** (binding constraint) | Disclosed v1.2 (§3.4 budget) | Medium-High |
| 3.2 | GaN switching loss over whole hull asserted at 3% | Engineering | **Wounded** | Disclosed-in-body (asserted) | Medium |
| 3.3 | Dielectric-loss heating omitted; biofouling/corrosion unvalidated | Engineering | **Open / Wounded** | Disclosed/quantified v1.2 (§4.4.3) | Medium |
| 4.1 | No prototype; tests validate code not physics | Empirical | **Not yet evidence** (status) | Sound | High |
| 5.1 | Figure-3 energy chain mixes system boundaries | Comparison | **Wounded** | Resolved (v1.2 hygiene) | High |
| 5.2 | "Beats propeller ceiling" mixes efficiency boundaries | Comparison | **Wounded** | Resolved (v1.2 framing) | High |

Tally (by Verdict): **2 Fatal/Fatal-risk, 8 Wounded, 3 Survives, 1 status.** No objection was a strawman that collapsed on contact; the three "Survives" verdicts are genuine and were attacked at full strength. The two Fatal/Fatal-risk findings were both **Undisclosed** in v1.1, became **disclosed (not resolved)** in v1.2, and are now **Confirmed analytically (v2.0)**: the project's own 2026-06-12 first-principles audit resolved both — against viability — and the paper was rewritten as *Proposal and Analytical Falsification* (the planned data-gated v1.3 was cancelled in its favour). The Verdicts are unchanged throughout — this scorecard was vindicated, not revised.

---

## 7.1 Resolution log (how the paper responds to each finding)

This table is the bridge between this critique and the whitepaper. It records, per finding, whether it is a **hygiene** matter (resolves when the paper's wording is fixed) or a **physics** matter (stays live until a measurement settles it — §9), the planned v1.2 response, and the residual status once that response lands.

**As of this revision the full v1.2 disclosure subset has been applied** (pending release). No electrokinetics expert was available; the author-accepted mitigation is **disclose, don't resolve** — so both the framing/hygiene corrections *and* the physics/engineering disclosures are now in the paper (§2.1 momentum cross-check → WP §4.4.4; §2.3 concentration-suppression → WP §4.1; ≈17% first-principles floor → WP abstract/§4.1/§4.4.1/Appendix C.1; §3.1 defect budget → WP §3.4; §3.3 dielectric-loss → WP §4.4.3 + Figure 6), together with the WP Appendix D call for validation. Every Fatal/Fatal-risk finding is now stated openly in the body, but *resolving* any one into a single corrected number (a defensible thrust density, a measured α/η, a measured tan δ) is **deferred to a data-gated v1.3**, answered by the Appendix D / §9 experiments. The Status column accordingly reads **Disclosed** (not Resolved) for the physics rows. Crucially, the *Verdict* columns do **not** change.

**v2.0 update (2026-06-12).** The project's own first-principles audit subsequently *resolved* the two Fatal-risk physics rows analytically — **against viability** — and the whitepaper was rewritten as **v2.0, *Proposal and Analytical Falsification***: conduction screening pins the coupling at the two-capacitor divider value (WP v2.0 §4.1), and a wall-jet / control-volume momentum balance shows deliverable thrust is the wake momentum export, with a hard speed ceiling $U_\mathrm{max} \approx 2\,v_\mathrm{slip}$ (WP v2.0 §4.4.4). The data-gated v1.3 this log previously pointed to was **cancelled** — the resolution arrived analytically rather than experimentally, and the bench experiments (§9 / WP Appendix D.0) remain only as *null-confirmations* of the now-predicted ≪ mN result. The two physics rows below carry the flip inline; the v1.2-era wording elsewhere in the table is preserved as the historical record of that release. The Verdict columns, as always, did not move.

**v2.1 update (2026-12-30).** A second audit, by later models (the first of them of a different family), re-derived the v2.0 resolution and corrected two of its numbers in the whitepaper; this critique's text is unchanged. *(i)* The speed ceiling quoted in the v2.0 paragraph above, and in the v2.0 Status line of §2.1, is $U_\mathrm{max} = v_\mathrm{slip}$, not $2\,v_\mathrm{slip}$ (WP v2.1 §4.4.4): the §2.1 finding is confirmed with a factor of two to spare. *(ii)* **§1.1 is vindicated a second time.** That section objected that a waveform with zero time average produces no net first-order electro-osmotic flow. Versions 1.2 and 2.0 accepted the objection in words, and then quoted a slip computed from exactly that first-order term (≈21 mm s$^{-1}$ in v1.2, ≈40 µm s$^{-1}$ in v2.0) as if it were steady. Version 2.1 applies the objection to the paper's own arithmetic: the net slip is the quadratic term, ≈0.7–2 µm s$^{-1}$ (WP v2.1 §4.1). §1.1's Status of *Resolved (framing applied)* described the wording correctly; the number that should have followed from it arrived only now. No Verdict moves, and no row of the table below changes.

| Finding | Type | v1.2 response (applied) | Residual status after v1.2 |
|---|---|---|---|
| §2.1 momentum-route gap | Physics | Added the thrust-density momentum cross-check (WP §4.4.4) presenting both routes and the 1–2 order gap; neither route asserted as the answer | **Disclosed (v1.2) → Confirmed analytically (v2.0 §4.4.4)** — the momentum-flux route wins; §9 exp. 1 / D.0 remains as the empirical null-confirmation |
| §2.2 η rides on near-free α | Framing | Demoted 83% to conditional in abstract/README/§7 **and** disclosed the ≈17% first-principles floor + ~25× enhancement requirement (item 1) | **Reframed + floor disclosed**; single resolved headline → v1.3 |
| §2.3 seawater concentration-suppression | Physics | Disclosed the universal-decay risk explicitly in WP §4.1 (ref [12]) + Appendix C.1, D.2 (item 3a) | **Disclosed (v1.2) → Confirmed analytically (v2.0 §4.1)** — conduction screening pins α at the divider; §9 exp. 1–2 remains as null-confirmation |
| §2.3 ref [6] cited backwards | Hygiene | Corrected the [6] citation in §4.1 (suppression, not enhancement) (item 3b) | **Resolved** |
| §1.1 sawtooth over-credited | Framing | Demoted the 1:4 sawtooth from "defining mechanism" to "second-order enhancement" (item 1) | **Resolved** |
| §1.3 "resonant" unjustified | Framing | Defined "resonant" as frequency-matched ratcheting; "solid-state" as architecture only (item 1) | **Resolved** |
| §5.2 "beats propeller ceiling" | Framing | Dropped the boundary-mismatched shorthand; full-chain statement used (item 1) | **Resolved** (substance still rides on §2) |
| §5.1 Figure-3 boundary asymmetry | Hygiene | Added the explicit well-to-thrust caveat to the energy-chain figure/footnote (item 1) | **Resolved** |
| §3.1 ALD defect budget | Physics/Eng | Added the defect-density-vs-tile-attrition budget at literature hull-scale pinhole densities (WP §3.4, refs [13,14]) (item 4) | **Disclosed (WP §3.4)**; engineering risk live until §9 exp. 4 |
| §3.3 missing dielectric-loss channel | Engineering | Integrated the dielectric-loss (tan δ) bound as a disclosed sensitivity (WP §4.4.3 + Figure 6; optional default-off sim channel) (item 5) | **Disclosed/quantified (WP §4.4.3)**; 83% labelled an upper bound until tan δ measured |

**Data-sync note (registry consumer).** This critique is a *read-only consumer* of the project data-sync registry numbers (η = 83%/17%, $V$ = 5.31 V, $\alpha$ = 0.005, $\kappa^{-1}$ = 0.39 nm, 50 N m⁻², 0.6 M, etc.); it must never become a source that drives them. Two consequences for whoever applies #83: (1) every number quoted here is tagged to **WP v1.1**, so when #83 changes a published value the critique's mention is updated *only* by flipping the relevant Status line and resolution-log row, not by silently restating the new number as if the critique had attacked it; (2) **watch-out** — if a future version ever *fully retires* a value into `validate_all.py` `STALE_STRINGS`, this document's *historical* mention of it (e.g. "v1.1's headline of 83%") must be version-tagged or exempted so the stale-string sweep does not trip on a deliberately-preserved historical figure. As of this revision no number is fully retired — 83% remains a valid *conditional* value at $\alpha = 0.005$ (registry row 1) — so the sweep is clean today. *(v2.0 re-tag, 2026-06-12: the performance rows are now flagged **historical model values** in the registry — quotable only version-tagged, which is exactly how this document quotes them — and the sweep exempts the frozen `archive/` tree, so the watch-out above is resolved by design.)*

---

## 8. Honest overall verdict

*Status note (2026-06-12): the verdict below is preserved verbatim as written against v1.1. The performance claims it labels "falsified-pending-measurement" have since been falsified **analytically** by the project's own audit — see the v2.0 whitepaper and the §7.1 resolution log.*

**RIMT is not falsified as a mechanism. Its headline performance claims are falsified-pending-measurement, and on the best available physics they are more likely false than true in seawater.**

Disaggregating, because a single label would be dishonest:

- **As physics** — *survives.* Traveling-wave / induced-charge electro-osmosis produces real, net, time-averaged thrust via a published nonlinear mechanism [1, 5]. Nothing here violates a conservation law in principle. RIMT is not a perpetual-motion claim, not a reactionless drive, not pseudoscience.

- **As a quantitative performance claim** — *does not survive in its current form.* Two independent, document-internal problems break the headline:
  1. The $50$ N m⁻² thrust density fails a momentum cross-check by one to two orders of magnitude (§2.1). The paper's own Smoluchowski velocity implies order 0.1–1 N m⁻² of deliverable thrust on the simplest accounting, and even a generous wall-jet correction leaves it well short of 50.
  2. The $83\%$ efficiency requires a coupling factor 25× above the only first-principles estimate (§2.2), and the seawater regime is expected to push that factor *down* toward the floor, not up (§2.3) — where efficiency is ≈17%, below propellers.
  Either problem alone forces a retraction of the propeller-beating claim. Together they indicate the optimistic case is not the expected case.

- **As an engineering proposal** — *premature.* Even granting the physics, hull-scale defect-free ALD (§3.1) and the unmodelled hull-scale converter and dielectric-loss budgets (§3.2–§3.3) are unsolved, and there is no hardware (§4.1).

**Recommended corrective actions** (originally staged as registry-governed follow-up tasks so this critique need not edit the whitepaper itself; **all five are now applied as *disclosures* in WP v1.2** — see the resolution log §7.1 — with their *resolution* into single corrected numbers deferred to a data-gated v1.3 answered by the §9 / WP Appendix D experiments; *2026-06-12: superseded — §2.1/§2.3 were resolved analytically against viability and shipped as WP v2.0, and v1.3 was cancelled*):

1. **Reframe the efficiency claim** from "83%, beats propellers" to "first-principles coupling gives ≈17%; propeller-competitive efficiency is contingent on an unproven 25× coupling enhancement for this interface." (Touches WP abstract, §4.4, §7, README, comparison doc, infographic — all data-sync-registry locations.)
2. **Add a thrust-density momentum-consistency section** reconciling §4.1 (EO velocity) with §4.4 (Maxwell-stress thrust), or retract the $50$ N m⁻² figure.
3. **Disclose the concentration-suppression risk** explicitly (new §4.x / Appendix C item) and **correct the [6] citation** in §4.1, which currently cites a suppression result as if it were an enhancement.
4. **Add a defect-density-versus-tile-attrition budget** (§3.4/§5.3) tied to realistic hull-scale ALD pinhole densities.
5. **Integrate the dielectric-loss (tan δ) heating bound** into the loss budget as a disclosed sensitivity.

None of this requires abandoning the project. It requires demoting RIMT from "an efficient propulsion architecture" to "a research hypothesis whose central coupling parameter must be measured before any performance claim is credible" — which is, in fact, close to what §4.1 and §6 already say in the body, just not what the headline says.

---

## 9. What would settle it — falsification experiments

Every objection above is decidable by experiment. In priority order:

1. **Measure $\alpha$ in real seawater (the decisive test).** A 10 cm × 10 cm dielectric-coated interdigitated electrode array in $0.6$ M NaCl, driven by a GaN board at 2 MHz, thrust measured on a torsion balance (≥ ±10 mN resolution; design thrust on a $0.01$ m² plate ≈ $0.5$ N if 50 N m⁻² is real). *Predicted outcomes:* if measured thrust is ≈ 0.5 N → §2.1 and §2.3 are wrong and RIMT is vindicated; if it is ≈ 5–50 mN (the §2.3 expectation) → the headline efficiency is falsified. **This single experiment resolves the two Fatal findings.**
2. **Sweep thrust vs electrolyte concentration** (1 mM → 0.6 M) on the same cell to test the universal-decay prediction [C1] directly. A measured decay of $\alpha$ with concentration toward the linear-divider floor confirms §2.3.
3. **Measure $\alpha$ vs carrier frequency** (0.1–10 MHz) to locate the actual coupling roll-off and test §2.5.
4. **Map ALD pinhole density** on a representative large-area flexible substrate and convert to a tile-attrition rate to test §3.1.
5. **Bench the hull-scale converter aggregate efficiency** on a multi-tile panel to test the 3% PEM assumption (§3.2).
6. **Long-duration seawater immersion** of a driven tile to measure dielectric MTBF, corrosion at engineered defects, and biofouling suppression (§3.3, Appendix C.5).

Experiment 1 is cheap, fast, and dispositive. The most valuable thing the project could do is run it and **publish the result whichever way it falls** — a measured falsification of the headline would be a more useful contribution than the disclosure itself, and is fully in the spirit in which this critique was commissioned.

---

## References

[C1] Bazant, M. Z., Kilic, M. S., Storey, B. D., & Ajdari, A. (2009). *Towards an understanding of induced-charge electrokinetics at large applied voltages in concentrated solutions.* Advances in Colloid and Interface Science, 152(1–2), 48–88. https://doi.org/10.1016/j.cis.2009.10.001 (arXiv:0903.4790). — Establishes the universal decay of induced-charge electro-osmotic flow with increasing salt concentration and the breakdown of dilute-solution theory above ~1 mM. Keystone of §2.3.

The following are cited as numbered in the parent whitepaper (`whitepaper/RIMT-whitepaper.md`, References):

[1] Shrestha, A., Kirkinis, E., & Olvera de la Cruz, M. (2025). *Universal behaviour in boundary-driven electrokinetic flows.* Journal of Fluid Mechanics, 1010, A50. https://doi.org/10.1017/jfm.2025.288 (preprint arXiv:2401.15426). — Net-flow zero-mode mechanism; supports §1.1.

[3] González, A., Ramos, A., García-Sánchez, P., & Castellanos, A. (2008). *Effect of the difference in ion mobilities on traveling-wave electro-osmosis.* arXiv:0803.1055. — Mobility-asymmetry contribution to TWEO; a small correction, per §1.1.

[4] Hrdlička, J., Patel, N. S., & Snita, D. (2014). *Traveling wave electroosmosis: the influence of electrode array geometry.* Electrophoresis, 35(12–13), 1790–1794. https://doi.org/10.1002/elps.201300614.

[5] Bazant, M. Z., & Squires, T. M. (2004). *Induced-charge electrokinetic phenomena: theory and microfluidic applications.* Physical Review Letters, 92(6), 066101. https://doi.org/10.1103/PhysRevLett.92.066101.

[6] Olesen, L. H., Bazant, M. Z., & Bruus, H. (2010). *Strongly nonlinear dynamics of electrolytes in large AC voltages.* Physical Review E, 82(1), 011501. https://doi.org/10.1103/PhysRevE.82.011501 (arXiv:0908.3501). — Finds steric effects **suppress** the strongly nonlinear regime in concentrated electrolytes; cited in the wrong direction by WP §4.1 (see §2.3).

[10] Carlton, J. S. (2018). *Marine Propellers and Propulsion* (4th ed.). Butterworth-Heinemann. — Propeller efficiency ceiling and hull-resistance context (§5).

---

*Reproducibility: the independent re-derivations and conservation cross-checks in this document are implemented in `critique/critique_checks.py` and can be re-run with `python critique/critique_checks.py`. The script is self-contained (standard library only) and imports none of the project's own formulas. All RIMT numerical values are quoted consistently with the parent whitepaper and the project data-sync registry.*

*Companion red-team analysis published under CC BY-SA 4.0 · Project Leviathan · concept DOI [10.5281/zenodo.20361267](https://doi.org/10.5281/zenodo.20361267)*
