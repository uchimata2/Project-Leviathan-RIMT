# Solid-State Marine Propulsion via Resonant Ionic Momentum Transfer (RIMT): Proposal and Analytical Falsification

**Technical Disclosure & Whitepaper**<br>
**Author:** Gábor Szabó<br>
**Date:** 2026-12-30<br>
**Version:** 2.1<br>
**License:** CC BY-SA 4.0 International<br>
**DOI:** [10.5281/zenodo.20361267](https://doi.org/10.5281/zenodo.20361267) (concept, always-latest)

---

> **Version 2.1 — erratum and addenda (2026-12-30).** Two numbers printed in version 2.0 were wrong, both in the direction that *understated* the falsification: the conveyor-belt ceiling is $U_\mathrm{max} = v_\mathrm{slip}$, not $2\,v_\mathrm{slip}$; and the ≈40 µm s$^{-1}$ "consistent slip" is the amplitude of an oscillation whose time average is zero — the net slip is ≈0.7–2 µm s$^{-1}$. Both are corrected in place. No conclusion reverses. The complete list of changes is the section *Changes in Version 2.1* after §7. This is the final version of this record.

## Abstract

This paper records the complete life cycle of a marine-propulsion hypothesis: its proposal, its adversarial red-teaming, and its analytical falsification — carried out by the project that proposed it. Resonant Ionic Momentum Transfer (RIMT) proposed converting the entire wetted hull surface of a vessel into a distributed electrokinetic engine: a MHz-frequency asymmetric traveling-wave potential, applied through a sub-surface interdigitated electrode lattice beneath a 500 nm Ta$_2$O$_5$ ALD dielectric and driven by GaN wide-bandgap power electronics, would "ratchet" the ions of the seawater Electrical Double Layer (EDL) to generate hull-distributed thrust while suppressing electrolysis capacitively. The architecture (§3) and the first-order tile model (§4.3–§4.4) are retained in full as the record of that proposal. The central result of this version is negative, and rests on two independent first-order analyses. **First (§4.1):** seawater is a conductor at the 2 MHz carrier — its charge-relaxation frequency is $\sigma/(2\pi\varepsilon_0\varepsilon_r) \approx 1.08$ GHz, so conduction exceeds displacement by ≈540× — and therefore cannot sustain the electrostatic tangential field the proposal assumed. The field is current-limited to $E_\parallel = j/\sigma \approx 2$ kV m$^{-1}$; the physically consistent EDL coupling is $\alpha \approx 1.8\times10^{-4}$, numerically coinciding, in seawater at 2 MHz, with the two-capacitor divider that earlier versions published as a pessimistic "floor"; the electro-osmotic slip at that field oscillates with an amplitude of ≈40 µm s$^{-1}$ and a time-averaged (net) value of only ≈0.7–2 µm s$^{-1}$; and the interfacial Péclet number is ≈0.12 at the amplitude and ≈2×10$^{-3}$ for the net transport — diffusion-dominated, inverting the deterministic-transport validation of earlier versions. **Second (§4.4.4):** electro-osmosis imposes a *velocity* boundary condition, not a deliverable stress. A steady-state control-volume momentum balance shows deliverable thrust equals the momentum flux exported into the wake — ≈0.45 N m$^{-2}$ even granting the model's own optimistic slip velocity, versus the 50 N m$^{-2}$ design target — and that any external slip-surface propulsor obeys a "conveyor-belt" speed ceiling $U_\mathrm{max} = v_\mathrm{slip}$, independent of hull area: centimetres per second at the very best here — the scale at which the only electro-osmotically propelled vehicle in the literature, a ducted thruster, operates (Hansen et al. [2], 2.2 cm s$^{-1}$). The two analyses are independent (electrostatics; fluid mechanics), and a lever-by-lever sweep of the design space (carrier frequency, waveform asymmetry, electrode pitch, permittivity, film thickness, drive voltage) finds no escape within the disclosed technology envelope (§4.4.1). The headline performance figures of versions 1.0–1.2 — tile-boundary efficiency η ≈ 83 %, thrust density 50 N m$^{-2}$, and the vessel scenario scaled from them — are accordingly **withdrawn as propulsion claims** and retained only as model-internal quantities of the historical record; the previously disclosed ≈17 % "unenhanced floor" is re-identified as the physically consistent small-signal value, and the previously unresolved momentum cross-check (§4.4.4) is resolved in favour of the low estimate. The proposed bench experiment (Appendix D.0) is retained as the empirical confirmation of a now-predicted null: expected thrust ≪1 mN on the 0.01 m² test plate, requiring a µN-class balance. What survives is stated explicitly (§5.1, §6): an anti-biofouling application of the hardware — a hypothesis, which the version 2.1 review redirects from the coated, continuously driven skin towards rare strong pulses on bare electrodes; a genuine cm/s-scale micro-propulsion niche, which belongs to sealed ducted electro-osmotic thrusters and not to the coated skin; the conveyor-belt ceiling theorem as a portable screening rule for any proposed active-skin propulsor; and the closed-form loss algebra of the tile model (§4.3). Version 2.1 corrects two numerical errors of version 2.0, both in the conservative direction, and adds eleven clarifications (*Changes in Version 2.1*). This record is published under CC BY-SA 4.0 in the same falsification posture in which the concept was first disclosed: a specific, quantitative, openly derived negative result, offered so that no other team need spend hardware money to reach it.

**Keywords:** electro-osmosis, Electrical Double Layer, traveling-wave potential, marine propulsion, solid-state propulsion, analytical falsification, negative result, conduction screening, conveyor-belt ceiling, seawater electrokinetics, GaN power electronics, anti-biofouling

---

## 1. Introduction

### 1.1 The Physical Ceiling of Mechanical Propulsion

Marine vessels have been propelled by screw propellers since the mid-nineteenth century, and incremental refinements have pushed propulsive efficiency toward an empirical ceiling of approximately 70–72% for large commercial vessels under ideal conditions [10, ch. 6, 14]. The primary loss mechanisms are well understood: cavitation inception erodes thrust at high shaft speeds, turbulent vortex shedding from blade tips carries kinetic energy into the wake, and the Froude momentum relation ties energy expenditure to both the useful thrust and the wasteful acceleration of water mass in the propeller disk. Acoustic noise generated by these mechanisms is of increasing ecological concern, as low-frequency vessel noise disrupts cetacean communication and navigation across oceanic distances. These limitations are fundamental to the fluid-mechanical principle of point-source thrust generation: a propeller pushes water at a single location in the hull profile, and no geometry optimisation eliminates the underlying thermodynamic constraints.

### 1.2 Solid-State Alternatives and Their Constraints

Two classes of solid-state marine propulsion have been investigated as alternatives. Phase-change vaporisation systems, in which piezoelectric actuators generate micro-vapour jets, are thermodynamically non-viable at macroscopic scales: the latent heat of vaporisation of water (2,257 kJ/kg) places a prohibitive energy penalty on any propulsion scheme that must cyclically evaporate the working fluid. Magnetohydrodynamic (MHD) propulsion, which applies crossed magnetic and electric fields to generate Lorentz forces on conducting seawater, has been demonstrated at laboratory and vessel scale but requires superconducting magnetic coils to produce the flux densities needed for practical thrust densities, imposing mass, cryogenic infrastructure, and cost penalties that preclude commercial adoption. The Yamato-1 MHD demonstrator (Kobe, 1992) achieved approximately 6.6 knots in sea trials (design maximum 8 knots) with a propulsive efficiency well below that of contemporary diesel-driven vessels (Kan, Cheng, & Zhuang, 2023, [7] §1), confirming these constraints experimentally.

### 1.3 The RIMT Concept

Resonant Ionic Momentum Transfer bypasses the limitations of both mechanical and MHD propulsion by operating directly on the Electrical Double Layer (EDL) present at any solid–electrolyte interface. In seawater, counter-ions (predominantly Na$^+$, balanced by Cl$^-$) accumulate within a thin Debye screening length ($\kappa^{-1} \approx 0.39$ nm at 0.6 M NaCl, 20°C) of a charged surface, forming a mobile ion sheath. By imposing a traveling-wave electric potential across a micro-electrode lattice embedded below the hull surface, RIMT applies a spatially asymmetric, directional electrostatic force to this ion sheath — "ratcheting" it along the hull in the desired propulsive direction via the electro-osmotic coupling mechanism formalised by Smoluchowski. As the ion layer moves, viscous coupling transfers linear momentum to the adjacent water bulk, generating thrust distributed across the entire wetted hull area. Earlier versions additionally hypothesised that this active boundary layer manipulation would attenuate the skin-friction drag component that, for displacement-mode vessels at moderate speeds, accounts for the majority of hull resistance [10, ch. 12]. The §4.4.4 momentum analysis of this version bounds that co-benefit: the skin-friction relief is the *same expression* as the deliverable thrust itself ($c_f \rho U v_\mathrm{slip}$), amounting to ≈0.4 % of skin friction even at the model's own optimistic slip velocity — not a material drag reduction. The thrust-generator and drag-attenuator framings of this paragraph are therefore retained as the record of the original proposal; both are quantitatively closed by §4.4.4. The qualifier *resonant* in the name denotes this frequency-matched ratcheting — the carrier frequency $f_c$ is chosen to match the EDL charging and ion-transit time scales so that the traveling wave couples efficiently to the ion sheath — and is **not** a claim of a sharp, high-$Q$ LC or mechanical eigenfrequency resonance.

The principal obstacle to electro-osmotic propulsion at MHz frequencies has historically been electrolysis: conventional DC or low-frequency AC fields split water into hydrogen and oxygen at the electrode surface, wasting energy and degrading hardware. RIMT resolves this in two reinforcing ways. First, the intact Ta$_2$O$_5$ dielectric coating (§3.2) is a Faradaic blocker: in normal operation no electrode metal contacts the electrolyte, so the interfacial current is dominantly capacitive (displacement) rather than Faradaic at all frequencies. Second, AC operation at the carrier frequency $f_c$ symmetrically charges and discharges the EDL within each cycle, so that on a per-cycle basis no DC current can drive water-splitting redox reactions to completion. The two mechanisms together motivate the engineered carrier window of $f_c \approx 2$–5 MHz: the lower bound is set well above any plausible electrode-discharge or pinhole-leakage timescale (giving substantial Faradaic-current headroom in the sense formalised in [8, ch. 6] and [9, ch. 9]), and the upper bound is set by dielectric-loss heating in the Ta$_2$O$_5$ film (§3.3). The 2 MHz figure is therefore a design margin rather than a sharp Faradaic-onset frequency. The system thus remains essentially non-Faradaic while still coupling electrostatic force to ionic momentum capacitively.

To quantify this margin, consider the series-capacitor voltage divider formed by the 500 nm Ta$_2$O$_5$ dielectric ($C_\mathrm{diel} = \varepsilon_0 \varepsilon_r^\mathrm{coat}/d \approx 0.354\ \mathrm{mF\,m^{-2}}$, using $\varepsilon_r = 20$ at the conservative end of the 20–25 specification range) and the EDL ($C_\mathrm{dl} = \varepsilon_0 \varepsilon_r^\mathrm{water}/\kappa^{-1} \approx 1{,}820\ \mathrm{mF\,m^{-2}}$). Since $C_\mathrm{dl} \gg C_\mathrm{diel}$, the coupling fraction is $C_\mathrm{diel}/(C_\mathrm{diel}+C_\mathrm{dl}) \approx 1.95 \times 10^{-4}$, and the transient potential at the EDL under normal operation is $V_\mathrm{dl} = V \times C_\mathrm{diel}/(C_\mathrm{diel}+C_\mathrm{dl})$. At the Model 3 drive of $V = 5.31\ \mathrm{V}$ (§4.4), this gives $V_\mathrm{dl} \approx 1.0\ \mathrm{mV}$ — approximately $1{,}200\times$ below the 1.23 V thermodynamic water-splitting threshold; at the unoptimised Model 2 baseline of 200 V, $V_\mathrm{dl} \approx 39\ \mathrm{mV}$ ($32\times$ margin). The peak surface charge density on the dielectric is $\sigma_\mathrm{diel} = C_\mathrm{diel}\,V \approx 1.88\ \mathrm{mC\,m^{-2}}$ (Model 3), giving a sawtooth-weighted displacement current density $j_\mathrm{rms} = K\,\sigma_\mathrm{diel}\,f_c \approx 9{,}400\ \mathrm{A\,m^{-2}}$ and a per-half-cycle charge budget of $q = j_\mathrm{rms} \times (T/2) \approx 2.35\ \mathrm{mC\,m^{-2}}$; this charge is entirely capacitive and none of it crosses the electrolysis threshold. Where the ALD dielectric is locally absent (pinhole defects), this voltage shielding is lost and Faradaic margin collapses at that site. *(Added in version 2.1.)* The margin computed here is set by the carrier frequency as much as by the film: the double-layer voltage follows from the current alone, $V_\mathrm{dl} = j/(\omega C_\mathrm{dl})$, which at the same current density is of order 1–5 mV at 2 MHz with or without the coating. For the single job of keeping the interface below the electrolysis threshold at the carrier, the film is therefore redundant; what it uniquely provides is protection against a DC offset, idle corrosion and galvanic attack, at the price of a higher drive voltage for a given current.

---

## 2. Related Work

Research on traveling-wave electro-osmosis (TWEO) has established rigorous theoretical and experimental foundations for net unidirectional fluid transport driven by propagating potential waves at electrode arrays. The theoretical framework for electrode-driven electro-osmosis was substantially advanced by Bazant and Squires (2004), whose treatment of induced-charge electro-osmosis formalised the non-linear coupling between applied AC fields and the diffuse ionic layer [5]. Building on this foundation, Shrestha, Kirkinis, and Olvera de la Cruz (2025) derived a universal framework for boundary-driven electrokinetic flows, demonstrating that a time-independent zero mode arising from quadratic nonlinearity in the Stokes equations generates net directed flow, and that this flow persists across a range of electrolyte concentrations and electrode geometries [1]. Earlier work characterised the role of ion mobility asymmetry: because Na$^+$ and Cl$^-$ differ in aqueous diffusivity (Na$^+$: $1.33 \times 10^{-9}$ m$^2$/s; Cl$^-$: $2.03 \times 10^{-9}$ m$^2$/s), a symmetric wave produces a small net flow in the direction of the faster species, while an intentionally asymmetric sawtooth waveform amplifies this asymmetry for enhanced directional control [3]. Electrode array geometry has been shown to significantly influence TWEO efficiency, with closer electrode pitch and optimised aspect ratios increasing electro-osmotic velocity for a given applied voltage [4]. Critically, flow reversal has been documented in TWEO systems at frequencies where steric effects in the dense Stern layer exceed the linear EDL approximation [6], establishing an upper frequency bound that RIMT system designs must respect.

All published TWEO research to date has been conducted at microfluidic scales — capillaries, µm-channel devices, and laboratory electrode arrays — with no prior work proposing or analysing TWEO as a macroscopic hull propulsion mechanism. The only demonstrated electro-osmotic thruster at vehicle scale is the system of Hansen et al. (2020), who propelled a 5 kg unmanned underwater vehicle (UUV) at 2.2 cm/s using DC-driven glass micro-capillary arrays [2]. Although this work established proof-of-concept for electrokinetic vehicle propulsion, it employed a point-source thruster geometry analogous to a conventional jet nozzle, used DC operation with attendant electrolysis, and did not address the conversion of skin-friction drag into net thrust. High-frequency AC approaches to reducing electrolysis have been examined in the MHD propulsion context [7], but those systems still generate Lorentz forces via magnetic coil flux and do not operate on the EDL.

RIMT is novel in the following specific respects: it is the first proposed system to apply MHz-frequency asymmetric traveling-wave potentials to a macroscopic hull-surface electrode array as a primary propulsion mechanism; it operates in the Faradaic-suppression band at MHz frequencies to inhibit electrolysis without magnetic infrastructure; it distributes propulsion across the entire wetted hull area rather than concentrating thrust at a point source; and it integrates a modular GaN-driven active-tile architecture enabling adaptive frequency and voltage control. No prior patent or scientific publication identified in a comprehensive search describes this combination.

---

## 3. System Architecture

### 3.1 Electrode Geometry: The Interdigitated Lattice

Thrust generation in RIMT depends on the interaction between the traveling-wave electric field and the mobile ion sheath within the EDL. To maximise the field gradient at the hull–water interface while maintaining structural robustness, the electrode layer employs an interdigitated electrode (IDE) geometry. The three geometric parameters used throughout this paper are: the electrode finger width $w = 10$ µm; the inter-electrode gap $g = 5$ µm (the seawater-conduction length across which the tangential field falls between adjacent fingers); and the full spatial wavelength of the alternating-polarity pattern $\lambda = 2(w + g) = 30$ µm (the distance over which the traveling wave imprints one complete potential cycle). $g$ is the relevant length scale for ohmic loss between electrodes and for the §4.2 Péclet calculation; $\lambda$ sets the wave propagation kinematics in §3.3. Electrode material is gold or platinum-plated copper, selected for high electrical conductivity ($\sigma_\mathrm{Au} = 4.1 \times 10^7$ S/m), adhesion to the underlying substrate, and compatibility with the ALD process window for the overlying dielectric (electrodes are buried beneath the dielectric in normal operation; see §3.2 — direct seawater corrosion resistance is therefore not the primary requirement). The electrode fingers are patterned in a herringbone or chevron configuration rather than simple parallel lines; this directs the lateral thrust component and prevents the accumulation of static concentration boundary layers that would otherwise reduce EDL-coupling efficiency over prolonged operation. Figure 1 shows a schematic cross-section of the IDE layer stack with all four geometric parameters labelled.

<!-- FIGURE_1_START -->
<figure style="margin:1.2em 0;text-align:center">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 290"
     style="display:block;max-width:100%;margin:0.5em auto;font-family:'Times New Roman',serif">
  <defs>
    <marker id="f1r" markerWidth="7" markerHeight="5" refX="7" refY="2.5" orient="auto">
      <path d="M0,0 L7,2.5 L0,5 Z" fill="#333"/>
    </marker>
    <marker id="f1l" markerWidth="7" markerHeight="5" refX="0" refY="2.5" orient="auto">
      <path d="M7,0 L0,2.5 L7,5 Z" fill="#333"/>
    </marker>
  </defs>

  <!-- background -->
  <rect width="540" height="290" fill="white"/>

  <!-- Seawater + EDL -->
  <rect x="15" y="14" width="460" height="96" fill="#d6eaf8" stroke="#5dade2" stroke-width="1"/>
  <text x="245" y="50" text-anchor="middle" font-size="13" fill="#1a5276">Seawater + Electrical Double Layer (EDL)</text>
  <line x1="50" y1="80" x2="300" y2="80" stroke="#c0392b" stroke-width="2" marker-end="url(#f1r)"/>
  <text x="175" y="74" text-anchor="middle" font-size="11" fill="#c0392b">travelling wave</text>

  <!-- Dielectric (Ta2O5) -->
  <rect x="15" y="110" width="460" height="20" fill="#a9cce3" stroke="#2e86c1" stroke-width="1"/>
  <text x="245" y="124" text-anchor="middle" font-size="11" fill="#1b4f72">Ta&#x2082;O&#x2085; dielectric &#xb7; ALD &#xb7; 500 nm</text>

  <!-- IDE electrode fingers: schematic w=90 px, g=46 px -->
  <!-- finger 1 phase + -->
  <rect x="15"  y="130" width="90" height="42" fill="#f9e547" stroke="#9a7d0a" stroke-width="1.5"/>
  <text x="60"  y="158" text-anchor="middle" font-size="18" fill="#922b21">+</text>
  <!-- finger 2 phase - -->
  <rect x="151" y="130" width="90" height="42" fill="#f9e547" stroke="#9a7d0a" stroke-width="1.5"/>
  <text x="196" y="158" text-anchor="middle" font-size="18" fill="#1a5276">&#x2212;</text>
  <!-- finger 3 phase + -->
  <rect x="287" y="130" width="90" height="42" fill="#f9e547" stroke="#9a7d0a" stroke-width="1.5"/>
  <text x="332" y="158" text-anchor="middle" font-size="18" fill="#922b21">+</text>
  <!-- finger 4 phase - (partial) -->
  <rect x="423" y="130" width="52" height="42" fill="#f9e547" stroke="#9a7d0a" stroke-width="1.5"/>
  <text x="449" y="158" text-anchor="middle" font-size="18" fill="#1a5276">&#x2212;</text>

  <!-- Hull substrate -->
  <rect x="15" y="172" width="460" height="76" fill="#b0bec5" stroke="#78909c" stroke-width="1.5"/>
  <text x="245" y="216" text-anchor="middle" font-size="13" font-weight="bold" fill="#263238">Hull substrate</text>

  <!-- Dimension: w (finger 1 width 90 px) -->
  <line x1="15" y1="125" x2="105" y2="125" stroke="#333" stroke-width="1"
        marker-start="url(#f1l)" marker-end="url(#f1r)"/>
  <text x="60" y="119" text-anchor="middle" font-size="12" font-style="italic">w</text>

  <!-- Dimension: g (gap 46 px) -->
  <line x1="105" y1="125" x2="151" y2="125" stroke="#333" stroke-width="1"
        marker-start="url(#f1l)" marker-end="url(#f1r)"/>
  <text x="128" y="119" text-anchor="middle" font-size="12" font-style="italic">g</text>

  <!-- Dimension: lambda = 2(w+g), from finger1 left to finger3 left (272 px) -->
  <line x1="15" y1="258" x2="287" y2="258" stroke="#333" stroke-width="1"
        marker-start="url(#f1l)" marker-end="url(#f1r)"/>
  <line x1="15"  y1="253" x2="15"  y2="263" stroke="#333" stroke-width="1"/>
  <line x1="287" y1="253" x2="287" y2="263" stroke="#333" stroke-width="1"/>
  <text x="151" y="275" text-anchor="middle" font-size="12" font-style="italic">
    &#x3bb; = 2(w + g)
  </text>

  <!-- Dimension: d (dielectric thickness), right-side leader -->
  <line x1="485" y1="110" x2="485" y2="130" stroke="#333" stroke-width="1"
        marker-start="url(#f1l)" marker-end="url(#f1r)"/>
  <text x="491" y="123" font-size="12" font-style="italic" fill="#1b4f72">d</text>

  <!-- Parameter value box (right margin) -->
  <text x="498" y="137" font-size="11" fill="#444">w = 10 &#xb5;m</text>
  <text x="498" y="151" font-size="11" fill="#444">g = 5 &#xb5;m</text>
  <text x="498" y="165" font-size="11" fill="#444">d = 500 nm</text>
  <text x="498" y="179" font-size="11" fill="#444">&#x3bb; = 30 &#xb5;m</text>

  <!-- Not-to-scale note -->
  <text x="15" y="284" font-size="10" fill="#888" font-style="italic">Schematic cross-section &#x2014; not to scale.</text>
</svg>
<figcaption style="font-size:10pt;color:#444;margin-top:4pt;text-align:left"><strong>Figure 1.</strong> Schematic cross-section of the IDE layer stack (not to scale). Electrode finger width <em>w</em> = 10 &mu;m; inter-electrode gap <em>g</em> = 5 &mu;m; spatial wavelength &lambda; = 2(<em>w</em>&nbsp;+&nbsp;<em>g</em>) = 30 &mu;m; Ta&#x2082;O&#x2085; dielectric thickness <em>d</em> = 500 nm (ALD). Alternating +/&minus; polarity on adjacent fingers produces the lateral potential gradient; the traveling wave (red arrow) advances in the direction of net ion transport.</figcaption>
</figure>
<!-- FIGURE_1_END -->

### 3.2 The Dielectric Barrier

The electrode array is separated from direct contact with seawater by a thin conformal dielectric layer that serves two functions: it prevents DC current flow and thus suppresses electrolysis, and it presents a high-k capacitive interface to the EDL. The material of choice is tantalum pentoxide (Ta$_2$O$_5$) deposited by atomic layer deposition (ALD) to a thickness of 500 nm. ALD is selected because it produces pinhole-free, conformally uniform films over the complex electrode surface topology — a prerequisite for eliminating localised electrolysis initiation sites. Ta$_2$O$_5$ is selected for its chemical stability in chloride media, its mature ALD process window, and its high intrinsic breakdown field; hafnium dioxide (HfO$_2$, $\varepsilon_r \approx 20$–25) is an equivalent alternative where Ta$_2$O$_5$ ALD tooling is unavailable. *A correction to earlier versions:* the high permittivity of Ta$_2$O$_5$ ($\varepsilon_r \approx 20$–25, versus 3.9 for SiO$_2$) was originally presented as an electrical advantage ("maximising the interface field for a given applied voltage"). That rationale is a fixed-voltage intuition that inverts under the tuned Model 3 control scheme, where the drive voltage is *solved* for a target thrust: at fixed thrust the induced surface charge scales as $\sigma_\mathrm{surf} \propto \sqrt{\varepsilon_r}$ and the dominant ohmic loss as $P_\mathrm{ohm} \propto \varepsilon_r$ (§4.3 closed forms), so a lower-permittivity film of equal quality would *reduce* waste heat (the model gives η → ≈90 % at $\varepsilon_r = 10$ on otherwise-published levers). The honest selection rationale for Ta$_2$O$_5$ is chemical and manufacturing robustness, not permittivity. Likewise, the 500 nm thickness was never optimised in-model: $P_\mathrm{ohm}$ is independent of $d$, the dielectric loss $P_\mathrm{diel} \propto d$ (§4.4.3), the Faradaic margin is $d$-independent (the solved $V \propto d$ cancels the divider's $d^{-1}$), and the breakdown margin $V/d$ is $d$-independent — thinner is strictly better in-model until the §3.4 defect-density and mechanical-handling limits bind. The 500 nm figure is a defect/handling compromise, stated here explicitly. The complete tile layer stack, from hull outward, is: (1) vessel hull substrate (composite or steel); (2) patterned IDE electrode layer (gold or platinum-plated copper); (3) 500 nm ALD Ta$_2$O$_5$ dielectric; (4) optional hydrophobic anti-fouling overcoat. The electrodes are therefore buried beneath the dielectric, never in direct contact with seawater under normal operating conditions.

### 3.3 GaN Power Electronics and Waveform Generation

The driving electronics for each active tile constitute the Power Electronics Module (PEM). Gallium nitride (GaN) high-electron-mobility transistors (HEMTs) are selected as the switching elements because their low gate charge ($Q_g < 5$ nC for representative 650 V parts such as the GaN Systems GS66508T [11]) permits switching at 5 MHz with total gate-drive loss expected to remain below a few percent of total tile power, enabling efficient generation of the MHz-range waveforms required by RIMT. Comparable silicon MOSFET devices at 5 MHz would dissipate a substantially larger fraction of input power in switching losses (often double-digit percent at these frequencies and voltages), rendering them unsuitable.

The waveform generation logic synthesises an asymmetric sawtooth carrier signal at a fixed frequency $f_c$ in the range 2–5 MHz on each electrode group. The asymmetry is deliberate and quantified: a rise time of $t_r = 100$ ns rapidly displaces the ion sheath ("the grab"), followed by a fall time of $t_f = 400$ ns that allows the field to reset without pulling the ions back ("the release"). The full period $T = t_r + t_f = 500$ ns therefore corresponds to a fundamental carrier of $f_c = 2$ MHz; the 1:4 rise-to-fall ratio is a deliberate design choice that *enhances* the net unidirectional momentum bias as a second-order effect — layered on the travelling-wave quadratic zero mode and ion-mobility asymmetry of §2 — rather than being the sole origin of the net flow that distinguishes RIMT from symmetric AC electro-osmosis. A quantified cost accompanies this choice and is stated for the record: the RMS form factor of the 1:4 sawtooth is $K = 2.5$ versus $K = 2.0$ for a symmetric triangle (§4.3), and since ohmic heating scales as $K^2$, the asymmetry adds ≈56 % to the dominant loss channel in exchange for a benefit this section itself describes as second-order. On the model's own numbers a symmetric waveform would be the more efficient choice (model-internal η ≈ 88 % versus 83 % at the historical design point) unless the ratcheting enhancement were experimentally shown to outweigh its $K^2$ cost; the asymmetry is retained in the design description as proposed, with this trade flagged. The carrier frequency window is bounded below by the Faradaic-suppression margin (§1.3) — operation at $f_c \geq 2$ MHz keeps the interfacial current dominantly capacitive even in the presence of small dielectric imperfections — and above by dielectric-loss heating in the Ta$_2$O$_5$ film. That upper bound resolves into two distinct limits once the film's loss tangent $\tan\delta$ is made explicit (§4.4.3, which discloses this previously-omitted channel). The first is a *thermal-damage* bound — roughly $f_c \lesssim 16$–32 MHz, above which the dissipated power density begins to threaten the film thermally; the single-figure $f_c \lesssim 10$–20 MHz quoted in earlier versions of this disclosure is correct *only* as this thermal limit. The second is a much lower *efficiency* bound — the frequency at which dielectric heating overtakes the useful power — which is $\tan\delta$-dependent, falling from $\approx 8$ MHz for a low-loss film ($\tan\delta \approx 0.002$) to $\approx 1.6$ MHz at the literature-nominal $\tan\delta \approx 0.01$. Because both the ohmic ($\propto f_c^2$, §4.3) and dielectric ($\propto f_c$, §4.4.3) heating channels grow with frequency while Faradaic suppression sets the floor, the loss-minimising operating point is the bottom of the Faradaic-safe window; $f_c = 2$ MHz is chosen on that basis, and the 2–5 MHz window balances Faradaic suppression against both heating channels. The traveling wave spatial pattern is created by imposing a controlled, incrementally advancing phase offset across successive electrode groups along the hull. Because the carrier frequency is fixed, the wave propagation speed is:

$$v_w = f_c \cdot \lambda$$

With $f_c = 2$ MHz and $\lambda = 30$ µm, $v_w = 60$ m/s (≈ 117 knots), which substantially exceeds any achievable vessel speed. The wave therefore continuously outruns the ship at all operating conditions, maintaining unidirectional ion ratcheting without requiring frequency adjustment. Thrust magnitude is controlled by adjusting drive voltage and pulse duty cycle; thrust direction is reversed by inverting the electrode phase sequence. The central propulsion management system adjusts drive amplitude in proportion to the demanded thrust and compensates for tile faults and salinity variation in real time. Figure 2 illustrates the asymmetric sawtooth at $f_c = 2$ MHz, showing the fast-rise "grab" phase ($t_r = 100$ ns) and slow-fall "release" phase ($t_f = 400$ ns) that bias the net unidirectional momentum transport as a second-order enhancement of the travelling-wave zero-mode flow (§2).

<!-- FIGURE_2_START -->
<figure style="margin:1.2em 0;text-align:center">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 260"
     style="display:block;max-width:100%;margin:0.5em auto;font-family:'Times New Roman',serif">
  <defs>
    <marker id="f2r" markerWidth="7" markerHeight="5" refX="7" refY="2.5" orient="auto">
      <path d="M0,0 L7,2.5 L0,5 Z" fill="#333"/>
    </marker>
    <marker id="f2l" markerWidth="7" markerHeight="5" refX="0" refY="2.5" orient="auto">
      <path d="M7,0 L0,2.5 L7,5 Z" fill="#333"/>
    </marker>
    <marker id="f2rc" markerWidth="7" markerHeight="5" refX="7" refY="2.5" orient="auto">
      <path d="M0,0 L7,2.5 L0,5 Z" fill="#922b21"/>
    </marker>
    <marker id="f2lc" markerWidth="7" markerHeight="5" refX="0" refY="2.5" orient="auto">
      <path d="M7,0 L0,2.5 L7,5 Z" fill="#922b21"/>
    </marker>
    <marker id="f2rb" markerWidth="7" markerHeight="5" refX="7" refY="2.5" orient="auto">
      <path d="M0,0 L7,2.5 L0,5 Z" fill="#1a5276"/>
    </marker>
    <marker id="f2lb" markerWidth="7" markerHeight="5" refX="0" refY="2.5" orient="auto">
      <path d="M7,0 L0,2.5 L7,5 Z" fill="#1a5276"/>
    </marker>
  </defs>

  <rect width="560" height="260" fill="white"/>

  <!-- Axes -->
  <line x1="65" y1="185" x2="520" y2="185" stroke="#333" stroke-width="1.5" marker-end="url(#f2r)"/>
  <line x1="70" y1="190" x2="70" y2="22"  stroke="#333" stroke-width="1.5" marker-end="url(#f2r)"/>

  <!-- Axis labels -->
  <text x="527" y="189" font-size="13" fill="#333" font-style="italic">t</text>
  <text x="44"  y="35"  font-size="13" fill="#333" font-style="italic">V</text>
  <text x="70"  y="200" text-anchor="middle" font-size="10" fill="#555">0</text>

  <!-- V_drive dashed reference line -->
  <line x1="62" y1="35" x2="516" y2="35" stroke="#ccc" stroke-width="1" stroke-dasharray="5,4"/>
  <text x="57" y="38" text-anchor="end" font-size="11" font-style="italic" fill="#1a5276">V</text>

  <!-- Light grid lines at 100, 200, ..., 900 ns -->
  <!-- x = 70 + ns*0.44  -->
  <line x1="114" y1="30" x2="114" y2="185" stroke="#f0f0f0" stroke-width="1"/>
  <line x1="158" y1="30" x2="158" y2="185" stroke="#f0f0f0" stroke-width="1"/>
  <line x1="202" y1="30" x2="202" y2="185" stroke="#f0f0f0" stroke-width="1"/>
  <line x1="246" y1="30" x2="246" y2="185" stroke="#f0f0f0" stroke-width="1"/>
  <line x1="290" y1="30" x2="290" y2="185" stroke="#e0e0e0" stroke-width="1" stroke-dasharray="3,3"/>
  <line x1="334" y1="30" x2="334" y2="185" stroke="#f0f0f0" stroke-width="1"/>
  <line x1="378" y1="30" x2="378" y2="185" stroke="#f0f0f0" stroke-width="1"/>
  <line x1="422" y1="30" x2="422" y2="185" stroke="#f0f0f0" stroke-width="1"/>
  <line x1="466" y1="30" x2="466" y2="185" stroke="#f0f0f0" stroke-width="1"/>

  <!-- Shaded grab/release regions (cycle 1 only for clarity) -->
  <polygon points="70,185 114,35 114,185"  fill="#fadbd8" fill-opacity="0.6"/>
  <polygon points="114,35 290,185 114,185" fill="#d6eaf8" fill-opacity="0.4"/>

  <!-- Waveform (2 full cycles) -->
  <!-- vertices: (70,185) (114,35) (290,185) (334,35) (510,185) -->
  <polyline points="70,185 114,35 290,185 334,35 510,185"
            fill="none" stroke="#2471a3" stroke-width="2.5" stroke-linejoin="miter"/>

  <!-- "grab" / "release" region labels -->
  <text x="92"  y="125" text-anchor="middle" font-size="11" fill="#922b21" font-style="italic">grab</text>
  <text x="202" y="125" text-anchor="middle" font-size="11" fill="#1a5276" font-style="italic">release</text>

  <!-- === Dimension annotations (cycle 1) === -->

  <!-- t_r: x=70..114 at y=207 -->
  <line x1="70" y1="207" x2="114" y2="207" stroke="#922b21" stroke-width="1"
        marker-start="url(#f2lc)" marker-end="url(#f2rc)"/>
  <text x="92" y="222" text-anchor="middle" font-size="12" fill="#922b21">
    <tspan font-style="italic">t</tspan><tspan baseline-shift="sub" font-size="9">r</tspan><tspan> = 100 ns</tspan>
  </text>

  <!-- t_f: x=114..290 at y=207 -->
  <line x1="114" y1="207" x2="290" y2="207" stroke="#1a5276" stroke-width="1"
        marker-start="url(#f2lb)" marker-end="url(#f2rb)"/>
  <text x="202" y="222" text-anchor="middle" font-size="12" fill="#1a5276">
    <tspan font-style="italic">t</tspan><tspan baseline-shift="sub" font-size="9">f</tspan><tspan> = 400 ns</tspan>
  </text>

  <!-- T: x=70..290 at y=234 -->
  <line x1="70"  y1="234" x2="290" y2="234" stroke="#555" stroke-width="1"
        marker-start="url(#f2l)" marker-end="url(#f2r)"/>
  <line x1="70"  y1="229" x2="70"  y2="239" stroke="#555" stroke-width="1"/>
  <line x1="290" y1="229" x2="290" y2="239" stroke="#555" stroke-width="1"/>
  <text x="180" y="250" text-anchor="middle" font-size="12" fill="#555">
    <tspan font-style="italic">T</tspan><tspan> = 500 ns  (</tspan><tspan font-style="italic">f</tspan><tspan baseline-shift="sub" font-size="9">c</tspan><tspan> = 2 MHz)</tspan>
  </text>

  <!-- x-axis labels -->
  <text x="290" y="199" text-anchor="middle" font-size="10" fill="#777">500 ns</text>
  <text x="510" y="199" text-anchor="middle" font-size="10" fill="#777">1000 ns</text>
</svg>
<figcaption style="font-size:10pt;color:#444;margin-top:4pt;text-align:left"><strong>Figure 2.</strong> Asymmetric sawtooth carrier waveform at <em>f</em><sub>c</sub> = 2 MHz (<em>T</em> = 500 ns). Fast-rise &ldquo;grab&rdquo; phase <em>t</em><sub>r</sub> = 100 ns (shaded red, 20% of period); slow-fall &ldquo;release&rdquo; phase <em>t</em><sub>f</sub> = 400 ns (shaded blue, 80% of period). The 1&thinsp;:&thinsp;4 rise&thinsp;:&thinsp;fall asymmetry enhances the net unidirectional momentum bias as a second-order effect (the net flow itself arises from the travelling-wave zero mode and ion-mobility asymmetry of §2). Two complete cycles shown.</figcaption>
</figure>
<!-- FIGURE_2_END -->

### 3.4 Active Tile Architecture

The complete system — electrode lattice, dielectric coating, power electronics, and control infrastructure — constitutes the Solid-State Ionic Hull (SSIH). The SSIH hull surface is covered with modular Active Tiles measuring 30 cm × 30 cm. Each tile consists of the electrode-plus-dielectric laminate bonded to the hull substrate, a dedicated GaN PEM mounted on the reverse face in a potted housing, and a standardised low-voltage DC bus connector supplying tile power and bidirectional communication with the vessel's central propulsion management system. This modular architecture confers three operational advantages. First, fault isolation is automatic: the local GaN controller continuously monitors tile impedance and, upon detecting a short circuit from dielectric breach, permanently de-energises the affected tile within a few microseconds — comparable to the response time of contemporary GaN desaturation-protection ICs (e.g., the Texas Instruments UCC27282-family isolated GaN drivers, whose datasheet specifies typical desaturation-protect propagation delay of 100–250 ns plus the gate-discharge interval, giving a total fault-clear time on the order of 1–3 µs) — before thermal runaway can develop. Second, the architecture is designed for substantial fault tolerance — the target specification calls for the vessel to sustain on the order of 15% tile attrition while maintaining full cruising speed via central-controller redistribution of thrust load across healthy tiles; this design target is contingent on the per-tile thrust headroom characterised in §4.4 and on the central controller's actuator authority, both of which require experimental validation. Third, scalability is platform-independent: the same tile specification surfaces a 5 m recreational vessel, a 20 m yacht, or a 300 m container ship, with propulsive capacity scaling linearly with wetted hull area.

**Defect-density budget.** The fault-tolerance specification above is a *fleet-redistribution* margin — the central controller redistributes thrust when whole tiles are de-energised — and is distinct from the *per-tile* manufacturing-defect load, which the materials case must also survive. A 30 cm × 30 cm tile presents 900 cm² of continuous dielectric, and the areal pinhole (defect) density of large-area ALD sets a hard limit on viability independent of the intrinsic breakdown margin (§3.2, Appendix C.5). The ALD process literature reports defect densities for ultra-thin Al$_2$O$_3$ ranging from $\sim 10^5$ cm$^{-2}$ for 2 nm films down to $\sim 10^2$ cm$^{-2}$ with optimised nucleation [13], decreasing further with thickness as intrinsic nucleation pinholes are bridged, after which particle-shadow defects — set by substrate and ambient particulate loading rather than by film thickness — become the dominant source [13, 14]. Two limiting readings bound the budget. If a single pinhole only locally de-rates a tile (the GaN controller of §5.3 isolating sub-tile regions), the architecture tolerates a substantial defect load. If instead a single pinhole can condemn a whole tile — through propagating corrosion or local Faradaic runaway at the exposed electrode (Appendix C.5) — then keeping *manufacturing* attrition alone within the 15 % budget would require a hull-scale defect density below $\approx 0.15 / (900\ \mathrm{cm^2}) \approx 1.7 \times 10^{-4}$ cm$^{-2}$, which is two to four orders of magnitude below the densities the cited large-area ALD literature reports — and that is before any in-service damage. Which reading holds is unmeasured for a marine-grade 500 nm Ta$_2$O$_5$ film on a hull-scale flexible substrate; on present evidence the manufacturing-yield requirement is the binding materials constraint on the concept, and it is disclosed here as an open problem (§6) rather than resolved. Mapping the actual pinhole density of a representative large-area film — and determining whether a defect de-rates or condemns a tile — is among the questions put to the community in Appendix D.

### 3.5 Parameter Summary

The table below consolidates all design and operating parameters used in §4 for ease of reference.

| Symbol | Quantity | Value | Source / §  |
|---|---|---|---|
| $w$ | Electrode finger width | 10 µm | §3.1 |
| $g$ | Inter-electrode gap (Model 3 design) | 5 µm | §3.1, §4.2 |
| $g$ | Inter-electrode gap (Model 2 baseline, looser PCB-class pitch) | 10 µm | §4.4 |
| $\lambda$ | Wavelength of potential pattern, $2(w+g)$ | 30 µm | §3.1, §3.3 |
| $d$ | Ta$_2$O$_5$ dielectric thickness (Model 3) | 500 nm | §3.2 |
| $d$ | Al$_2$O$_3$ dielectric thickness (Model 2) | 1 µm | §4.4 |
| $\varepsilon_r^\mathrm{coat}$ | Ta$_2$O$_5$ relative permittivity | 20–25 | §3.2 |
| $\tan\delta$ | Ta$_2$O$_5$ dielectric loss tangent — *to be measured; literature band, drives the §4.4.3 omitted-loss sensitivity* | 0.002–0.02 (nominal 0.01) | §4.4.3 |
| $\varepsilon_r^\mathrm{water}$ | Seawater relative permittivity | 80 | §4.1 |
| $\mu$ | Seawater dynamic viscosity (35 PSU, 20 °C) | $1.08 \times 10^{-3}$ Pa·s | §4.1 |
| $\sigma_\mathrm{sw}$ | Seawater conductivity | ≈ 5 S/m | §5.2, §4.4.2 |
| $D$ | NaCl mutual diffusivity (25 °C) | $1.61 \times 10^{-9}$ m²/s | §4.2 |
| $\zeta$ | Zeta potential (Ta$_2$O$_5$/seawater) — *dilute-solution literature value; at 0.6 M measured oxide ζ compresses to ≈ −5 to −15 mV [15], see §4.1* | $-30$ mV (historical) | §4.1 |
| $\kappa^{-1}$ | Debye screening length (0.6 M NaCl, 20 °C) | 0.39 nm | §1.3 |
| $f_c$ | Carrier frequency | 2 MHz (window 2–5 MHz) | §3.3, §4.4.2 |
| $T$ | Period | 500 ns | §3.3 |
| $t_r : t_f$ | Sawtooth rise:fall ratio | 100 ns : 400 ns (1 : 4) | §3.3 |
| $K$ | Sawtooth RMS form factor $\sqrt{1/r + 1/(1-r)}$ | 2.5 | §4.3 |
| $v_w$ | Wave propagation speed $f_c\lambda$ | 60 m/s | §3.3 |
| $V$ | Drive voltage (Model 3, tuned) | 5.3 V | §4.4 |
| $V$ | Drive voltage (Model 2, fixed) | 200 V | §4.4 |
| $\alpha$ | EDL coupling factor (Model 3 / Model 2) — *assumed model input; the conduction-screening analysis (§4.1) gives the physically consistent value $\alpha \approx 1.8\times10^{-4}$, ~27× below the Model 3 default* | 0.005 / 0.01 (model-internal) | §4.1, §4.4.1 |
| $v_\mathrm{slip}$ | Wave–fluid velocity slip (Model 3 / Model 2) | 0.2 / 1.0 m/s (model input) | §4.3, §4.4.2 |
| Pe | Péclet number at boundary — *unscreened-field value; consistent value ≈ 0.12 at the slip amplitude, ≈ 2×10⁻³ for the net transport (§4.1–§4.2)* | ≈ 65 (superseded) | §4.2 |
| $\eta$ | First-order efficiency (Model 3 / Model 2) — tile-boundary definition (§4.3); *model-internal values, withdrawn as propulsion claims (§4.4.4)* | 83 % / 3 % (model-internal) | §4.4 |

*Reference-temperature note.* All thermo-transport parameters in this table are evaluated at 20 °C (293 K) — the sim default — except the NaCl mutual diffusivity $D$, which is quoted at the conventional literature reference temperature of 25 °C. The temperature dependence of $D$ over 20–25 °C is approximately +9 % (1.48 → 1.61 × 10$^{-9}$ m²/s); choosing the higher-temperature value is the more conservative (Pe-reducing) choice for the §4.2 Péclet calculation. A uniform 20 °C parameter set would raise Pe from ≈ 65 to ≈ 71 without changing any other conclusion in this paper.

---

## 4. Theoretical Basis and Computational Results

### 4.1 Electro-Osmotic Velocity

The directed fluid velocity generated at the hull–water interface by the traveling-wave potential is given by the Smoluchowski electro-osmotic velocity:

$$v_{eo} = \frac{\varepsilon_0 \varepsilon_r |\zeta| E_\parallel}{\mu}$$

where $\varepsilon_0 = 8.854 \times 10^{-12}$ F/m is the vacuum permittivity, $\varepsilon_r = 80$ is the relative permittivity of seawater, $\zeta \approx -30$ mV is the zeta potential of the Ta$_2$O$_5$–seawater interface (literature value near seawater pH ~8), $E_\parallel$ is the tangential (along-surface) electric field at the EDL slip plane, and $\mu = 1.08 \times 10^{-3}$ Pa·s is the dynamic viscosity of seawater at 20°C, 35 PSU. The quantity $E_\parallel$ is the field component parallel to the hull surface that drives ion transport; it is not the normal field through the dielectric thickness. $E_\parallel$ arises from the lateral potential gradient between adjacent electrode groups at the dielectric–fluid interface and depends on drive voltage, inter-electrode spacing, and the capacitive voltage division between the dielectric and the EDL.

For the Section 3 design point (tuned drive voltage $V \approx 5.3$ V across an inter-electrode gap of $g = 5$ µm), the peak tangential field on the fast-rise edge of the sawtooth is $E_\parallel \approx V/g \approx 1.06$ MV/m. Substituting into the Smoluchowski expression with $|\zeta| = 30$ mV gives a peak electro-osmotic velocity of

$$v_{eo}^{\mathrm{peak}} = \frac{(8.854\times 10^{-12})(80)(0.030)(1.06\times 10^6)}{1.08\times 10^{-3}} \approx 0.021 \;\mathrm{m\,s^{-1}}.$$

The time-averaged $v_{eo}$ is approximately half this peak (sawtooth duty), giving an effective ionic drift of $\sim 10$ mm/s at the slip plane. This was the working velocity of versions 1.0–1.2. *(Version 2.1 note: this historical step treated an oscillation amplitude as a mean; see "Net slip" below.)*

**Conduction screening (the first falsification result of this version).** The estimate $E_\parallel \approx V/g$ above is, however, an *electrostatic* bound that the electrolyte cannot sustain. Seawater at $\sigma = 4.8$ S/m has a charge-relaxation frequency $\sigma/(2\pi\varepsilon_0\varepsilon_r) \approx 1.1$ GHz; at $f_c = 2$ MHz conduction exceeds displacement by a factor of ≈540, and the liquid behaves as a conductor: the only tangential field it supports is the field required to carry the available current. That current is capped by the dielectric capacitance ($j_\mathrm{rms} \approx 9{,}400$ A m$^{-2}$, §1.3), giving a conduction-limited tangential field $E_\parallel = j/\sigma \approx 2.0$ kV m$^{-1}$ — only ≈10 mV of the 5.31 V drive appears laterally across the 5 µm gap. The Smoluchowski slip at that field then has an amplitude of ≈40 µm s$^{-1}$ (not the ≈21 mm s$^{-1}$ of the unscreened estimate), and the §4.2 Péclet number falls to ≈0.1; its time average is smaller still ("Net slip" below). Expressed in the model's own coupling parameter, $\alpha = E_\parallel/(V/d) \approx 1.8\times10^{-4}$ — numerically the two-capacitor divider of §1.3. *(Reworded in version 2.1.)* The agreement is a coincidence of seawater at 2 MHz, not an identity: the divider is a ratio of two capacitances normal to the wall, independent of frequency, whereas the screening value is a tangential-field ratio that falls as $\sigma^{-1}$; their ratio is 0.94 here and 9–11 in fresh water. In seawater at 2 MHz the divider value is therefore not a pessimistic floor but the physically consistent small-signal value of α; the Model 3 default α = 0.005 exceeds it ~27× with no identified mechanism, and the concentration-suppression literature [12] argues the true value is lower still. Frequency is the only lever that raises this bound (the conduction-limited α grows with $f$, up to the coated stack's own corner — see below), but ohmic loss grows as $f^2$: recovering α ≈ 0.005 would require ≈54 MHz, where the model's own ohmic loss reaches ≈68 kW m$^{-2}$ — closed within the disclosed envelope. *(Added in version 2.1.)* Above that frequency the route stays closed: α stops growing at the coated stack's own RC corner (≈0.4–0.6 GHz, below the relaxation frequency) at a geometric ceiling of ≈0.056; seawater has no low-loss window at any frequency (its loss tangent never falls below ≈0.5); and the hull's heat-shedding limit, of order 1 MW m$^{-2}$, binds long before — the same wall the voltage lever meets near 200 V at 2 MHz. A further compression applies to ζ itself: −30 mV is a dilute-solution literature value, whereas measured zeta potentials of oxide-bearing surfaces at seawater-strength electrolyte compress to roughly −5 to −15 mV (≈ −9.5 mV at ~0.5 M NaCl [15]) — an additional ~2–5× downward factor on the slip that stacks with the conduction screening.

**Net slip (version 2.1 erratum).** The ≈40 µm s$^{-1}$ above is an amplitude, not a transport velocity. Behind a blocking dielectric no direct current can enter the electrolyte, and a steady tangential field in a conductor requires a steady current; the time average of $E_\parallel$ is therefore zero at every point of the liquid, for any waveform. The sawtooth's asymmetry does not help, because the integral of $E_\parallel$ over one period is the potential difference between two identical states. The linear term $(\varepsilon\zeta/\mu)\langle E_\parallel\rangle$ with the native ζ therefore vanishes. This is the companion critique's §1.1 objection, which earlier versions answered correctly by naming the quadratic zero mode [1, 5] and then evaluated the linear term regardless. The net slip is that quadratic term: the drive itself induces a diffuse-layer potential $\zeta_\mathrm{ind} = V\,C_\mathrm{diel}/(C_\mathrm{diel}+C_\mathrm{dl}) \approx 1.0$ mV (the §1.3 divider), which oscillates in phase with the conduction-limited field, so that, as in travelling-wave electro-osmosis [17],

$$\langle u \rangle = \tfrac{1}{2}\,\frac{\varepsilon_0\varepsilon_r}{\mu}\,\zeta_\mathrm{ind}\,E_\parallel \approx 0.7\ \mathrm{\mu m\,s^{-1}}$$

for the fundamental at the drive voltage the v1.2 model solved for (5.31 V, a historical model value), and at most ≈2 µm s$^{-1}$ with the sawtooth's harmonics — 20–60× below the amplitude. It scales as $V^2$: ≈1 mm s$^{-1}$ at 200 V, where the film is at its breakdown edge and the water dissipates ≈130 kW m$^{-2}$. The Péclet number of the net transport is ≈2×10$^{-3}$. The coupling α, the field $E_\parallel$ and the granted-slip thrust of §4.4.4 are untouched; every quantity that used the slip as a steady velocity tightens.

**Scope of these results (added in version 2.1).** Three statements complete the picture; none opens an escape. *Salinity.* The value α ≈ 1.8×10⁻⁴ is the seawater one. At 2 MHz the coupling is a function of conductivity spanning ≈300×: it rises as the water freshens, to a capacitive ceiling of ≈0.056 below σ ≈ 0.016 S m$^{-1}$ (the α = 0.005 of the v1.2 model corresponds to ≈0.18 S m$^{-1}$, a brackish water). The propulsion verdict is unchanged in every water, because the conveyor-belt ceiling of §4.4.4 holds at every salinity. *Electrothermal flow.* The mechanism that dominates AC electrokinetics at high conductivity [16] is not electro-osmotic and was not named in earlier versions. At a travelling-wave lattice only its phase-lagged component pumps: of order 10$^{-13}$ m s$^{-1}$ at the model drive, below 1 µm s$^{-1}$ at film breakdown, and ≈1 mm s$^{-1}$ at its own optimum near the relaxation frequency under the same ≈1 MW m$^{-2}$ heat limit. At 2 MHz it stays far below the net electro-osmotic slip; near its optimum it exceeds it, and is held to that ≈1 mm s$^{-1}$ by the heat limit. *The cost of the coating.* The divider $C_\mathrm{diel}/C_\mathrm{dl}$ ≈ 1/5 100 is what the insulating film costs in coupling. The same lattice with bare electrodes would couple 200–3 600× better (α ≈ 0.04 at 2 MHz, ≈0.7 at its own ≈85 kHz RC corner), but it must stay inside the water-splitting window — about 0.1 V in practice — which returns its net slip to the same ≈1 mm s$^{-1}$ class that the coated design reaches at 200 V (a scoping estimate), and it gives up the Faradaic block.

The fraction of the drive voltage that appears tangentially in the diffuse layer (rather than dropped capacitively across the dielectric, lost to steric crowding in the dense Stern layer, or absorbed by interfacial non-idealities outside the linearised EDL picture) is captured by the dimensionless coupling parameter $\alpha$ used in the §4.3 model. **In this disclosure $\alpha$ is treated as a phenomenological coupling-efficiency parameter that must be characterised experimentally; it is not derived from a closed-form expression.** A naive two-capacitor series divider — the diffuse-layer capacitance $C_{\mathrm{dl}} = \varepsilon_0\varepsilon_r/\kappa^{-1}$ in series with the dielectric capacitance $C_{\mathrm{diel}} = \varepsilon_0\varepsilon_{r,\mathrm{coat}}/d$ per unit area — would predict $V_{\mathrm{dl}}/V_{\mathrm{total}} = C_{\mathrm{diel}}/(C_{\mathrm{dl}}+C_{\mathrm{diel}}) \approx 2\times 10^{-4}$ for the Ta$_2$O$_5$ 500 nm stack; earlier versions presented this divider as a pessimistic lower bound that the lateral (along-surface) field component and the non-linear induced-charge response of the dielectric overcoat [5] might raise. The conduction-screening analysis above shows the opposite: the divider *is* the physically consistent small-signal coupling at 2 MHz, and no mechanism within the disclosed envelope raises the effective value above it. Steric saturation of the dense Stern layer acts further in the *suppressing* direction — Olesen, Bazant & Bruus [6] find that steric crowding suppresses the strongly nonlinear double-layer response at large AC voltages — so [6] is properly read as a *bound on*, not a *booster of*, the coupling (consistent with its §2/§6 use as the upper-frequency flow-reversal limit). Empirical TWEO-thrust measurements on dielectric-coated microelectrode arrays in the cited microfluidics literature [1, 3, 4] are consistent with effective values in the range $\alpha \in 0.001$–$0.05$, and the value $\alpha = 0.005$ used as the Model 3 default was chosen near the geometric mid-point of that range — a choice now known (conduction screening, above) to sit ~27× above the physically consistent value for this blocked interface at 2 MHz. Because $\alpha$ is the single most leverage-bearing parameter in the efficiency budget, §4.4 reports efficiency as an explicit function of $\alpha$ over the literature range; the bench measurement of $\alpha$ (Appendix D.0) remains the empirical word, now expected to return the divider value or lower. The companion simulation exposes $\alpha$ as a top-level input on both Models 2 and 3.

A further, independent caveat bears directly on the *value* of $\alpha$ in seawater specifically, and is disclosed here because the literature points the opposite way to the geometric-mid-point assumption. The range $\alpha \in 0.001$–$0.05$ above is drawn from TWEO/ICEO demonstrations in *dilute* electrolytes — typically deionised water or sub-millimolar buffers — whereas RIMT operates in 0.6 M NaCl. Induced-charge electrokinetic flow is documented to *decay* with increasing electrolyte concentration: Bazant, Kilic, Storey and Ajdari (2009) [12] review this "universal decay of ICEO flow with increasing salt concentration," noting that measured slip velocities depart from dilute-solution theory already above $c \gtrsim 1$ mM, through ion crowding (which lowers the double-layer differential capacitance) and a near-surface viscosity increase that throttles electro-osmotic mobility. Seawater at 0.6 M is roughly 600× past that onset. The *direction* of this effect is therefore well-supported: on the dilute-solution literature the effective $\alpha$ in seawater is more likely to sit toward — or below — the linear-divider floor ($\alpha \sim 2\times10^{-4}$, where §4.4.1 gives $\eta \approx 17\%$) than at the assumed $5\times10^{-3}$. Its *magnitude* for this specific device is, however, genuinely unmeasured: the universal-decay evidence is for bare-electrode and Janus-particle systems, while RIMT is dielectric-blocked (a materially different impedance picture) and the relevant slip is driven by the lateral field over an optimised geometry, so the dilute scaling is not guaranteed to apply verbatim. In earlier versions this paragraph closed by leaving the value of α open. The conduction-screening analysis above now settles the *direction and the upper bound* independently of the concentration literature: the consistent α at 2 MHz is the divider value (≈1.8×10⁻⁴), and concentration suppression [12] argues the realised value sits at or below it. The thrust-versus-concentration sweep (Appendix D) remains valuable as the empirical characterisation of the *blocked-geometry* decay law, but it is no longer load-bearing for the propulsion verdict, which §4.4.4 closes on momentum grounds regardless of α.

### 4.2 Péclet Number Validation

For the traveling-wave field to exert deterministic control over ion trajectories — rather than having directed motion lost to thermal diffusion — the Péclet number at the boundary must exceed unity:

$$Pe = \frac{v_{eo} \cdot L}{D}$$

where $L = 5$ µm is the inter-electrode gap (characteristic length scale of the IDE geometry) and $D \approx 1.61 \times 10^{-9}$ m$^2$/s is the mutual diffusion coefficient of NaCl in water (literature value at 25 °C; see §3.5 footnote on reference temperatures). Versions 1.0–1.2 evaluated this with the *unscreened* peak Smoluchowski velocity ($v_{eo}^{\mathrm{peak}} \approx 0.021$ m/s), obtaining $Pe \approx 65$ and concluding that deterministic ionic control was validated. With the conduction-consistent slip amplitude of §4.1 ($v_{eo} \approx 4\times10^{-5}$ m/s) the result inverts:

$$Pe = \frac{4 \times 10^{-5} \times 5 \times 10^{-6}}{1.61 \times 10^{-9}} \approx 0.12.$$

*(Version 2.1.)* The velocity used here is the slip amplitude; with the net slip of §4.1 (≈0.7 µm s$^{-1}$) the Péclet number of the net transport is ≈2×10$^{-3}$, so the conclusion that follows holds a fortiori. A Péclet number below unity means thermal diffusion *dominates* the directed transport at this interface: the deterministic-control validation claimed in earlier versions fails, as a direct corollary of conduction screening rather than as a new assumption. The Péclet number based on the wave propagation speed ($v_w = 60$ m/s) remains several orders of magnitude larger, but it is a kinematic statement about the imprinted pattern, not about momentum transfer, and does not rescue the transport conclusion.

### 4.3 First-Order Efficiency Model

Propulsive efficiency was calculated using a suite of three first-order analytical models implemented in Python. Model 1 (Debye layer fundamentals) establishes the theoretical capacity of the EDL interface using a pulsed peak tangential field of $E_\parallel \approx V/g \approx 1$ MV/m, derived from the Section 3 design point ($V \approx 5.3$ V across $g = 5$ µm). This is the peak field on the fast-rise edge of the sawtooth, not a continuous level; earlier versions read its large electrostatic force as "three orders of magnitude of thrust headroom, validating the mechanism in principle." That reading is withdrawn twice over in this version: the electrostatic field is screened away by conduction (§4.1), and electrostatic force on screened charge is not deliverable thrust in any case (§4.4.4) — Model 1 is retained only as the historical upper-bound bookkeeping. Models 2 and 3 evaluate specific hardware configurations at realistic operating conditions. Each model computes: (i) available thrust density from capacitively induced surface charge and the dielectrically-divided tangential field (using $\alpha$ as in §4.1); (ii) ohmic heating from the displacement current driven through the dielectric capacitance — for the §3.3 asymmetric sawtooth this gives $j_{\mathrm{rms}} = K\,\sigma_{\mathrm{surf}}\,f$ (current density, A m$^{-2}$) with $K = \sqrt{1/r + 1/(1-r)} = 2.5$ at the 1:4 rise:fall ratio ($r = t_r/T = 0.2$); and (iii) viscous dissipation from the absolute wave–fluid velocity slip $v_{\mathrm{slip}}$ at the EDL (independent of vessel speed, set by the wave-fluid coupling quality). Net propulsive efficiency is defined as:

$$\eta = \frac{F_{thrust} \cdot v_{ship}}{P_{input}}$$

where $F_{thrust}$ is the net hull-surface thrust force, $v_{ship}$ is vessel velocity, and $P_{input}$ is total electrical input power into the tile (losses inside the tile — ohmic heating and viscous dissipation — are included; upstream DC bus and GaN PEM losses are not; see §4.4 for the full-chain treatment).

For reference and reproducibility, the tuned model reduces to closed forms (verified against the simulation and the audit script) that make every §4.4 sensitivity table reproducible by hand and expose the lever scalings at a glance:

$$V \propto \frac{d}{\sqrt{\varepsilon_r\,\alpha}},\qquad \sigma_\mathrm{surf}=\sqrt{\frac{2F\,\varepsilon_0\varepsilon_r}{\alpha}},\qquad P_\mathrm{ohm}=\frac{2K^2 f^2 \varepsilon_0\varepsilon_r\, g\, F}{\alpha\,\sigma_{sw}},\qquad P_\mathrm{diel}=\frac{2\pi f \tan\delta\, d\, F}{\alpha},\qquad P_\mathrm{visc}=F\,v_\mathrm{slip}.$$

These display directly why the waveform asymmetry costs $K^2$ (§3.3), why ohmic loss grows with $\varepsilon_r$ at fixed thrust (§3.2), why $P_\mathrm{ohm}$ is independent of film thickness while $P_\mathrm{diel} \propto d$ (§3.2), and why every loss channel scales as $\alpha^{-1}$. All η values produced by this model are conditional on the thrust density $F$ being *deliverable* — which the §4.4.4 momentum balance shows it is not at ship scale; the model is retained as the record of the proposal's electrical budget. The full model and validation test suite (66 unit tests, all passing — including machine-checks of the §4.1/§4.4.4 falsification numbers) are available in the companion repository at `simulations/rimt_simulation.py`.

### 4.4 Efficiency Results

Two reference design points were evaluated against a representative scenario (10 m boat, 30 m² wetted hull, 10 m/s at a stated 1 500 N total thrust). *Two realism corrections to that scenario (this version, F-09):* ITTC-57 flat-plate skin friction alone at 10 m/s over 30 m² is ≈108 N m$^{-2}$, i.e. ≈3 200 N — more than twice the scenario's stated *total* — before any wave or form drag; and at Froude number ≈1.0 a 10 m hull is in the planing-transition regime, not "well below planing" as earlier versions stated. The scenario's thrust requirement was therefore understated by at least 2×, which only widens the deliverability gap established in §4.4.4. The scenario is retained below as the historical model context. The un-tuned baseline configuration (Model 2) uses a 1 µm aluminium oxide (Al$_2$O$_3$) dielectric at a fixed drive voltage of 200 V with a 1.0 m/s wave–fluid velocity slip — representative of a first-generation tile manufactured with conventional plasma-enhanced chemical vapour deposition (PECVD), standard electrode surface finish, a 10 µm inter-electrode gap (the looser pitch typical of standard PCB lithography, contrasted with the 5 µm Model 3 design value), and no adaptive drive control. At the §3.3 carrier frequency of 2 MHz this configuration achieves only $\eta \approx 3\%$. The dominant loss is AC ohmic heating in the seawater between electrodes (driven by the displacement current that charges the dielectric capacitor each half-cycle): the surface charge density at 200 V on a 1 µm Al$_2$O$_3$ stack is high, and the §3.3 sawtooth drives an RMS current density of $j_{\mathrm{rms}} \approx 9 \times 10^4$ A m$^{-2}$ at 2 MHz for the Model 2 baseline, falling to $j_{\mathrm{rms}} \approx 9 \times 10^3$ A m$^{-2}$ at the Model 3 tuned drive (where the ≈ 38× lower drive voltage suppresses the displacement current proportionally). This baseline therefore does not demonstrate viability of RIMT; it demonstrates that *fixed high-voltage drive on a thick low-k dielectric is unworkable* and that adaptive voltage control matched to the demanded thrust is essential.

The optimised configuration (Model 3) employs the 500 nm Ta$_2$O$_5$ ALD dielectric with analytical solution of the thrust equation for the minimum drive voltage. For the design thrust density of 50 N m$^{-2}$, the solved drive voltage is $V \approx 5.3$ V, achievable with a synchronised traveling wave producing a residual $v_{\mathrm{slip}} \approx 0.2$ m/s at the EDL. This configuration achieves $\eta \approx 83\%$ — a tile-boundary upper bound (§4.3 definition: electrical power into the tile against useful thrust; DC bus and GaN PEM losses not included) under the first-order model assumptions at the assumed coupling factor $\alpha = 0.005$. The full battery-to-thrust chain is approximately $0.99 \times 0.97 \times 0.83 \approx 80\%$; whether this clears the ~70–72% practical efficiency ceiling of mechanical propulsion is contingent on $\alpha$, which the §4.4.1 sensitivity table shows can place $\eta$ anywhere from 52% to 96% across the literature-plausible range. The improvement over the baseline comes from three reinforcing effects: (i) the higher-k thinner dielectric stores more capacitance per unit voltage, reducing the drive amplitude needed for the same surface charge; (ii) the analytically-tuned drive voltage is approximately 38× lower than the un-tuned baseline, reducing the $V^2$-scaled displacement current by roughly three orders of magnitude; and (iii) the 2× tighter electrode pitch shortens the ohmic conduction path between electrodes. Propellers and waterjets incur irreducible losses through vortex wake formation, cavitation at high shaft speeds, and mechanical drivetrain friction; the proposal's premise was that hull-surface electro-osmosis would avoid all three. **Every figure in this subsection is model-internal:** it prices the electrical budget of delivering an assumed 50 N m$^{-2}$ thrust density that the §4.4.4 momentum balance of this version shows cannot be delivered at ship scale, at a coupling (α = 0.005) that §4.1 shows has no physical headroom. The 83 % and 3 % values are retained as the record of the v1.2 model, not as performance claims.

The efficiency narrative of the historical model was: a naive baseline with fixed high drive voltage is dominated by ohmic loss and is non-viable (model-internal $\eta \approx 3\%$); adaptive voltage matching combined with an ALD-grade dielectric reaches a model-internal $\eta \approx 83\%$ at the assumed coupling factor $\alpha = 0.005$. The adaptive-voltage design insight within the model is genuine. But the §4.4.4 resolution makes the entire tile-efficiency question moot for ship propulsion: the binding constraint is thrust deliverability, not tile efficiency — a perfectly efficient tile would still be limited to the wake momentum export and the conveyor-belt speed ceiling.

#### 4.4.1 Sensitivity of η to the coupling factor α

Because the Model 3 drive voltage is solved analytically as $V \propto \alpha^{-1/2}$ for a fixed thrust-density target, the displacement-current ohmic loss scales as $V^2 \propto \alpha^{-1}$ and the efficiency $\eta$ is strongly $\alpha$-dependent. The table below reports $\eta$, the solved $V_{\mathrm{drive}}$, and the ohmic loss density at fixed thrust density (50 N m$^{-2}$) across the literature-plausible range of $\alpha$ (§4.1). All other Model 3 inputs are held at their §3.5 defaults; values reproduce the output of `_audit_math_check2.py` for the same $\alpha$ grid.

| $\alpha$ | $V_{\mathrm{drive}}$ [V] | $\eta$ | Ohmic loss [W m$^{-2}$] | Interpretation |
|---|---|---|---|---|
| 0.0002 | 26.9 | 17 % | 2 365 | **Two-capacitor divider = the physically consistent small-signal value (§4.1, this version).** Earlier versions labelled this row a pessimistic "floor"; conduction screening shows it is the answer, with concentration suppression [12] arguing for lower still. Dominated by ohmic loss. |
| 0.001 | 11.9 | 52 % | 461 | Conservative empirical estimate at the low end of the cited TWEO literature [1, 3, 4]; still beats Model 2 baseline by ~17×, but falls below the propeller practical ceiling. |
| **0.005** | **5.31** | **83 %** | **92** | **Model 3 reference point used throughout this disclosure.** Geometric mid-point of the literature-plausible band. |
| 0.01 | 3.76 | 90 % | 46 | High-end empirical estimate consistent with the best-reported TWEO devices in dielectric-coated microelectrode arrays. |
| 0.05 | 1.68 | 96 % | 9 | Upper-bound consistency check — confirms that the model degenerates gracefully toward the loss-free thermodynamic limit at high coupling, with the residual losses dominated by the v$_{\mathrm{slip}}$ viscous term rather than the ohmic term. |

The takeaway is twofold. First, the headline $\eta \approx 83\%$ is *not* robust against an order-of-magnitude downward revision in $\alpha$: an experimentally measured $\alpha \lesssim 10^{-3}$ on the proposed Ta$_2$O$_5$ stack would invalidate the propeller-ceiling-beating claim of this disclosure and would push the design toward higher carrier frequencies or thinner dielectrics to recover the operating point. Second, the model is gracefully degrading rather than singular — even at the pessimistic $\alpha = 10^{-3}$ point the modelled efficiency exceeds the un-tuned Model 2 baseline by a factor of $\sim 17$, demonstrating that the *adaptive-voltage* design principle of Model 3 contributes most of the efficiency gain independent of the precise $\alpha$ value. Stated as a floor, the implication is sharper still: if the coupling is *not* enhanced above the linear two-capacitor series divider, the same model gives $\eta \approx 17\%$ (the $\alpha = 2\times10^{-4}$ row) — well below the ~70–72% propeller ceiling. The headline 83% therefore requires the *effective* coupling to exceed that first-principles divider by roughly 25×, an enhancement that has not been demonstrated for a dielectric-blocked interface at seawater ionic strength; and the concentration-suppression literature (§4.1, [12]) points toward the floor rather than away from it. *This version closes the question analytically (§4.1):* the ≈17 % row is not a floor but the physically consistent small-signal value of the model's own α, and even it is conditional on the 50 N m$^{-2}$ thrust density being deliverable — which §4.4.4 refutes. An exhaustive lever sweep conducted for this version (waveform form factor $K$, electrode gap $g$, coating permittivity $\varepsilon_r$, film thickness $d$, carrier frequency $f_c$, drive voltage) confirms that no parameter combination within the disclosed technology envelope recovers the headline: each escape route runs into $f^2$-scaled ohmic loss, dielectric breakdown, or the GHz charge-relaxation wall. In-model improvements exist — a symmetric waveform gives ≈88 %, a lower-k coating ≈90 %, a 2 µm gap ≈94 % (all model-internal) — but none touches the binding constraint, which is thrust deliverability, not tile efficiency. The bench measurement of α (Appendix D.0) remains the empirical word, with the analytical expectation now the divider value or lower. Figure 3 is retained below as the **historical v1.2 energy-chain comparison**: its RIMT column prices the withdrawn model-internal figures and is a record of the proposal, not a claim.

<!-- FIGURE_3_START -->
<figure style="margin:1.2em 0;text-align:center">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 310"
     style="display:block;max-width:100%;margin:0.5em auto;font-family:'Times New Roman',serif">
  <defs>
    <marker id="f3d" markerWidth="7" markerHeight="5" refX="7" refY="2.5" orient="auto">
      <path d="M0,0 L7,2.5 L0,5 Z" fill="#555"/>
    </marker>
  </defs>

  <rect width="640" height="310" fill="white"/>

  <!-- Divider -->
  <line x1="318" y1="8" x2="318" y2="295" stroke="#ddd" stroke-width="1"/>

  <!-- Column headers -->
  <text x="157" y="20" text-anchor="middle" font-size="14" font-weight="bold" fill="#111">Conventional propulsion</text>
  <text x="476" y="20" text-anchor="middle" font-size="14" font-weight="bold" fill="#111">RIMT (modelled)</text>

  <!-- ========== Conventional chain (left column, x origin = 15) ========== -->

  <!-- Stage 1: 100%, w=230 -->
  <rect x="15" y="28" width="230" height="34" fill="#27ae60" stroke="#1e8449" stroke-width="1"/>
  <text x="130" y="50" text-anchor="middle" font-size="12" fill="white" font-weight="bold">Fuel chemical energy &#x2013; 100%</text>

  <!-- Loss label + arrow -->
  <text x="250" y="68" font-size="11" fill="#c0392b">&#x2212;50 % combustion</text>
  <line x1="127" y1="62" x2="127" y2="72" stroke="#555" stroke-width="1.5" marker-end="url(#f3d)"/>

  <!-- Stage 2: 50%, w=115 -->
  <rect x="15" y="74" width="115" height="34" fill="#f39c12" stroke="#d68910" stroke-width="1"/>
  <text x="72" y="96" text-anchor="middle" font-size="12" fill="white" font-weight="bold">50%</text>

  <!-- Loss label + arrow -->
  <text x="134" y="113" font-size="11" fill="#c0392b">&#x2212;2.5 % shaft</text>
  <line x1="72" y1="108" x2="72" y2="118" stroke="#555" stroke-width="1.5" marker-end="url(#f3d)"/>

  <!-- Stage 3: 47.5%, w=109 -->
  <rect x="15" y="120" width="109" height="34" fill="#e67e22" stroke="#d35400" stroke-width="1"/>
  <text x="69" y="142" text-anchor="middle" font-size="12" fill="white" font-weight="bold">47.5%</text>

  <!-- Loss label + arrow -->
  <text x="128" y="159" font-size="11" fill="#c0392b">&#x2212;14 % propeller</text>
  <line x1="69" y1="154" x2="69" y2="164" stroke="#555" stroke-width="1.5" marker-end="url(#f3d)"/>

  <!-- Stage 4: 33%, w=76 -->
  <rect x="15" y="166" width="76" height="34" fill="#e74c3c" stroke="#cb4335" stroke-width="1"/>
  <text x="53" y="188" text-anchor="middle" font-size="12" fill="white" font-weight="bold">&#x2248;33%</text>
  <text x="96" y="188" font-size="11" fill="#555">useful thrust</text>

  <!-- ========== RIMT chain (right column, x origin = 330) ========== -->

  <!-- Stage 1: 100%, w=230 -->
  <rect x="330" y="28" width="230" height="34" fill="#2980b9" stroke="#1f618d" stroke-width="1"/>
  <text x="445" y="50" text-anchor="middle" font-size="12" fill="white" font-weight="bold">Battery electric &#x2013; 100%</text>

  <!-- Loss label + arrow -->
  <text x="563" y="68" font-size="11" fill="#1a5276">&#x2212;1 % DC bus</text>
  <line x1="445" y1="62" x2="445" y2="72" stroke="#555" stroke-width="1.5" marker-end="url(#f3d)"/>

  <!-- Stage 2: 99%, w=228 -->
  <rect x="330" y="74" width="228" height="34" fill="#2471a3" stroke="#1f618d" stroke-width="1"/>
  <text x="444" y="96" text-anchor="middle" font-size="12" fill="white" font-weight="bold">99%</text>

  <!-- Loss label + arrow -->
  <text x="561" y="113" font-size="11" fill="#1a5276">&#x2212;3 % GaN PEM</text>
  <line x1="444" y1="108" x2="444" y2="118" stroke="#555" stroke-width="1.5" marker-end="url(#f3d)"/>

  <!-- Stage 3: 96%, w=221 -->
  <rect x="330" y="120" width="221" height="34" fill="#1a6ea0" stroke="#154360" stroke-width="1"/>
  <text x="440" y="142" text-anchor="middle" font-size="12" fill="white" font-weight="bold">96%</text>

  <!-- Loss label + arrow -->
  <text x="554" y="159" font-size="11" fill="#1a5276">&#x2212;16 % tile losses</text>
  <line x1="440" y1="154" x2="440" y2="164" stroke="#555" stroke-width="1.5" marker-end="url(#f3d)"/>

  <!-- Stage 4: 80% full chain (tile eta = 83%); w=184 -->
  <rect x="330" y="166" width="184" height="34" fill="#27ae60" stroke="#1e8449" stroke-width="1"/>
  <text x="422" y="188" text-anchor="middle" font-size="12" fill="white" font-weight="bold">&#x2248;80%</text>
  <text x="518" y="188" font-size="11" fill="#555">useful thrust&#x2020;</text>

  <!-- Comparison dashed link -->
  <line x1="91" y1="194" x2="330" y2="194" stroke="#bbb" stroke-width="1" stroke-dasharray="4,3"/>
  <text x="319" y="218" text-anchor="end" font-size="11" fill="#555" font-style="italic">83% vs 33%</text>

  <!-- Stage labels (right of conventional, left of RIMT) -->
  <text x="155" y="42"  font-size="10" fill="#888">fuel input</text>
  <text x="155" y="88"  font-size="10" fill="#888">after combustion</text>
  <text x="155" y="134" font-size="10" fill="#888">after shaft</text>
  <text x="155" y="180" font-size="10" fill="#888">propeller thrust</text>

  <!-- Footnote + source note -->
  <text x="320" y="243" text-anchor="middle" font-size="10" fill="#888" font-style="italic">&#x2020; Full chain = 0.99 &#xd7; 0.97 &#xd7; tile &#x3b7; (83 %) &#x2248; 80 %. WP &#xa7;4.4 headline 83 % is tile-boundary (&#xa7;4.3 definition).</text>
  <text x="320" y="257" text-anchor="middle" font-size="10" fill="#888" font-style="italic">Conventional: Comparison doc &#xa7;1&#x2013;2. RIMT: WP &#xa7;4.4 (Model 3, &#x3b1; = 0.005). Numbers rounded.</text>
</svg>
<figcaption style="font-size:10pt;color:#444;margin-top:4pt;text-align:left"><strong>Figure 3.</strong> Energy conversion chain: conventional diesel-mechanical propulsion (left) vs. RIMT battery-electric propulsion (right). Bar width is proportional to the cumulative retained fraction of the input energy. Conventional: fuel chemical energy &rarr; combustion (&times;50%) &rarr; transmission + shaft (&times;95%) &rarr; propeller open-water (&times;70%) &rarr; &approx;33% useful thrust. RIMT: battery electric &rarr; DC bus (&times;99%) &rarr; GaN PEM (&times;97%) &rarr; tile EDL (tile-boundary &eta; = 83%, WP &sect;4.4) &rarr; &approx;80% full-chain useful thrust (0.99&times;0.97&times;0.83). The WP &sect;4.4 headline &eta;&nbsp;&asymp;&nbsp;83% is the tile-boundary efficiency (electrical input to tile &rarr; useful thrust; DC bus and GaN PEM losses not included &mdash; see WP &sect;4.3 for boundary definition). <strong>Boundary caveat:</strong> both chains run from their respective on-board energy stores (fuel tank / battery) to thrust; upstream well-to-tank and grid-to-battery generation losses are excluded on <em>both</em> sides, so this is a tank-to-thrust vs. battery-to-thrust comparison, not a full well-to-thrust one &mdash; a complete well-to-thrust accounting would lower both endpoints and depends on the fuel and electricity source mix. The RIMT endpoint also inherits the &alpha;-conditionality of the 83% tile figure (WP &sect;4.4.1). Numbers rounded. <strong>Historical figure (v1.2):</strong> the RIMT chain prices the v1.2 model&rsquo;s internal values, which this version withdraws as propulsion claims (&sect;4.1, &sect;4.4.4); the figure is retained as the record of the proposal.</figcaption>
</figure>
<!-- FIGURE_3_END -->

#### 4.4.2 Sensitivity to wave–fluid slip, seawater conductivity, and carrier frequency

The α-sensitivity in §4.4.1 is the dominant parametric uncertainty because α is currently unmeasured. Three additional parameters that are either environmentally variable (σ) or operationally constrained (v_slip, f_c) also influence η, and their sensitivities are tabulated here. All three sweeps hold the remaining inputs at Model 3 §3.5 defaults: α = 0.005, v_slip = 0.2 m/s, σ_sw = 4.8 S/m, f_c = 2 MHz. Values reproduce the output of `sensitivity_sweep()` in `simulations/rimt_simulation.py`.

**Wave–fluid slip velocity.** The viscous loss term is $P_{\mathrm{visc}} = (F/A)_{\mathrm{req}} \cdot v_{\mathrm{slip}}$; it scales linearly with slip, while the ohmic term is slip-independent. Because viscous loss is only 10 W m$^{-2}$ at the reference point (versus 92 W m$^{-2}$ ohmic), the slip sensitivity is comparatively mild: a 5× increase from the design point to 1.0 m/s costs ≈ 5 percentage points.

| $v_{\mathrm{slip}}$ [m s$^{-1}$] | $V_{\mathrm{drive}}$ [V] | $\eta$ | Ohmic loss [W m$^{-2}$] | Viscous loss [W m$^{-2}$] |
|---|---|---|---|---|
| 0.1 | 5.31 | 84 % | 92 | 5 |
| **0.2** | **5.31** | **83 %** | **92** | **10** |
| 0.5 | 5.31 | 81 % | 92 | 25 |
| 1.0 | 5.31 | 78 % | 92 | 50 |

**Seawater conductivity.** Ohmic loss is $P_{\mathrm{ohm}} \propto \sigma_{\mathrm{sw}}^{-1}$ (the bulk seawater between electrodes carries the displacement current; higher conductivity reduces resistive heating). The sensitivity is strong in the brackish regime: dropping to σ = 0.5 S/m (tropical river estuary) cuts η from 83 % to 36 %, making low-salinity operation impractical without frequency reduction. At open-ocean salinity the sensitivity is mild: the default model uses σ = 4.8 S/m (§3.5 `SIGMA_SEAWATER`), which gives η = 83 %; the table row at σ = 5 S/m gives η = 84 %, confirming robust operation across typical ocean salinity variation (§5.2).

| $\sigma_{\mathrm{sw}}$ [S m$^{-1}$] | $V_{\mathrm{drive}}$ [V] | $\eta$ | Ohmic loss [W m$^{-2}$] | Context |
|---|---|---|---|---|
| 0.5 | 5.31 | 36 % | 887 | Brackish / estuarine — impractical without f_c reduction |
| 1.0 | 5.31 | 52 % | 444 | Low-salinity coastal zone |
| **5.0** | **5.31** | **84 %** | **89** | **Open ocean (reference ≈ §3.5 default; see §5.2)** |

**Carrier frequency.** This is the most impactful of the three axes. Ohmic heating from the displacement current scales as $P_{\mathrm{ohm}} \propto f_c^2$ (§4.3): doubling f_c quadruples ohmic loss. The Faradaic-safe operating window (2–5 MHz, §3.3) therefore defines a meaningful efficiency constraint — operating at the upper end of the window (5 MHz) cuts efficiency from 83 % to 46 %. The choice of f_c = 2 MHz as the §3.3 reference point is thus a deliberate balance between Faradaic suppression and ohmic efficiency. Figure 4 plots η continuously across the 0.5–8 MHz range for the §3.5 default parameters; the 2–5 MHz window is shaded.

| $f_c$ [MHz] | $V_{\mathrm{drive}}$ [V] | $\eta$ | Ohmic loss [W m$^{-2}$] | Note |
|---|---|---|---|---|
| 1 | 5.31 | 94 % | 23 | Below window — Faradaic charge-reversal risk (§3.3) |
| **2** | **5.31** | **83 %** | **92** | **§3.3 reference point; Faradaic margin maintained** |
| 5 | 5.31 | 46 % | 578 | Upper end of window — ohmic loss 6× higher than at 2 MHz |

<!-- FIGURE_4_START -->
<figure style="margin:1.2em 0;text-align:center">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 265"
     style="display:block;max-width:100%;margin:0.5em auto;font-family:'Times New Roman',serif">

  <defs>
    <marker id="f4rx" markerWidth="7" markerHeight="5" refX="7" refY="2.5" orient="auto">
      <path d="M0,0 L7,2.5 L0,5 Z" fill="#333"/>
    </marker>
    <marker id="f4ux" markerWidth="5" markerHeight="7" refX="2.5" refY="7" orient="auto">
      <path d="M0,0 L2.5,7 L5,0 Z" fill="#333" transform="rotate(180,2.5,3.5)"/>
    </marker>
  </defs>

  <rect width="560" height="265" fill="white"/>

  <!-- Faradaic-safe window shading (2-5 MHz) -->
  <rect x="176" y="22" width="167" height="193" fill="#d6eaf8" fill-opacity="0.45"/>

  <!-- Horizontal grid lines -->
  <line x1="65" y1="176" x2="510" y2="176" stroke="#ebebeb" stroke-width="1"/>
  <line x1="65" y1="138" x2="510" y2="138" stroke="#ebebeb" stroke-width="1"/>
  <line x1="65" y1="99"  x2="510" y2="99"  stroke="#ddd" stroke-width="1" stroke-dasharray="3,3"/>
  <line x1="65" y1="61"  x2="510" y2="61"  stroke="#ddd" stroke-width="1" stroke-dasharray="3,3"/>
  <line x1="65" y1="22"  x2="510" y2="22"  stroke="#ebebeb" stroke-width="1"/>

  <!-- Vertical grid lines -->
  <line x1="121" y1="22" x2="121" y2="215" stroke="#f0f0f0" stroke-width="1"/>
  <line x1="176" y1="22" x2="176" y2="215" stroke="#aac9e8" stroke-width="1.2" stroke-dasharray="4,3"/>
  <line x1="232" y1="22" x2="232" y2="215" stroke="#f0f0f0" stroke-width="1"/>
  <line x1="288" y1="22" x2="288" y2="215" stroke="#f0f0f0" stroke-width="1"/>
  <line x1="343" y1="22" x2="343" y2="215" stroke="#aac9e8" stroke-width="1.2" stroke-dasharray="4,3"/>
  <line x1="399" y1="22" x2="399" y2="215" stroke="#f0f0f0" stroke-width="1"/>
  <line x1="454" y1="22" x2="454" y2="215" stroke="#f0f0f0" stroke-width="1"/>

  <!-- Axes -->
  <line x1="65" y1="215" x2="512" y2="215" stroke="#333" stroke-width="1.5" marker-end="url(#f4rx)"/>
  <line x1="65" y1="215" x2="65"  y2="17"  stroke="#333" stroke-width="1.5" marker-end="url(#f4ux)"/>

  <!-- Y-axis tick marks and labels -->
  <line x1="65" y1="176" x2="59" y2="176" stroke="#555" stroke-width="1"/>
  <line x1="65" y1="138" x2="59" y2="138" stroke="#555" stroke-width="1"/>
  <line x1="65" y1="99"  x2="59" y2="99"  stroke="#555" stroke-width="1"/>
  <line x1="65" y1="61"  x2="59" y2="61"  stroke="#555" stroke-width="1"/>
  <line x1="65" y1="22"  x2="59" y2="22"  stroke="#555" stroke-width="1"/>
  <text x="56" y="179" text-anchor="end" font-size="10" fill="#555">20</text>
  <text x="56" y="141" text-anchor="end" font-size="10" fill="#555">40</text>
  <text x="56" y="102" text-anchor="end" font-size="10" fill="#555">60</text>
  <text x="56" y="64"  text-anchor="end" font-size="10" fill="#555">80</text>
  <text x="56" y="25"  text-anchor="end" font-size="10" fill="#555">100</text>

  <!-- X-axis tick marks and labels -->
  <line x1="121" y1="215" x2="121" y2="221" stroke="#555" stroke-width="1"/>
  <line x1="176" y1="215" x2="176" y2="221" stroke="#555" stroke-width="1"/>
  <line x1="232" y1="215" x2="232" y2="221" stroke="#555" stroke-width="1"/>
  <line x1="288" y1="215" x2="288" y2="221" stroke="#555" stroke-width="1"/>
  <line x1="343" y1="215" x2="343" y2="221" stroke="#555" stroke-width="1"/>
  <line x1="399" y1="215" x2="399" y2="221" stroke="#555" stroke-width="1"/>
  <line x1="454" y1="215" x2="454" y2="221" stroke="#555" stroke-width="1"/>
  <text x="65"  y="230" text-anchor="middle" font-size="10" fill="#777">0</text>
  <text x="121" y="230" text-anchor="middle" font-size="10" fill="#555">1</text>
  <text x="176" y="230" text-anchor="middle" font-size="10" fill="#555">2</text>
  <text x="232" y="230" text-anchor="middle" font-size="10" fill="#555">3</text>
  <text x="288" y="230" text-anchor="middle" font-size="10" fill="#555">4</text>
  <text x="343" y="230" text-anchor="middle" font-size="10" fill="#555">5</text>
  <text x="399" y="230" text-anchor="middle" font-size="10" fill="#555">6</text>
  <text x="454" y="230" text-anchor="middle" font-size="10" fill="#555">7</text>

  <!-- Axis labels -->
  <text x="287" y="250" text-anchor="middle" font-size="12" fill="#333">
    <tspan font-style="italic">f</tspan><tspan baseline-shift="sub" font-size="9">c</tspan><tspan> [MHz]</tspan>
  </text>
  <text transform="translate(18,118) rotate(-90)" text-anchor="middle" font-size="12" fill="#333" font-style="italic">&#x3b7; [%]</text>

  <!-- Window label -->
  <text x="259" y="38" text-anchor="middle" font-size="9" fill="#1a5276">Faradaic-safe window</text>
  <text x="259" y="49" text-anchor="middle" font-size="9" fill="#1a5276">(2&#x2013;5 MHz, &#xa7;3.3)</text>

  <!-- Efficiency curve -->
  <polyline points="93,28 121,34 148,43 176,55 204,68 232,81 260,93 288,105 315,116 343,126 399,143 454,156 510,166"
            fill="none" stroke="#2471a3" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/>

  <!-- Reference point (2 MHz, 83%) -->
  <circle cx="176" cy="55" r="5" fill="#c0392b" stroke="white" stroke-width="1.5"/>

  <!-- Reference annotation -->
  <line x1="181" y1="50" x2="205" y2="36" stroke="#c0392b" stroke-width="1" stroke-dasharray="3,2"/>
  <text x="207" y="34" font-size="10" fill="#c0392b" font-style="italic">&#x3b7; = 83 %,  f<tspan baseline-shift="sub" font-size="8">c</tspan><tspan> = 2 MHz</tspan></text>

</svg>
<figcaption style="font-size:10pt;color:#444;margin-top:4pt;text-align:left"><strong>Figure 4.</strong> Modelled propulsive efficiency &#x3b7; vs. carrier frequency <em>f</em><sub>c</sub> (Model 3, Ta<sub>2</sub>O<sub>5</sub> 500 nm, &#x3b1;&nbsp;=&nbsp;0.005, <em>v</em><sub>slip</sub>&nbsp;=&nbsp;0.2&nbsp;m/s, &#x3c3;<sub>sw</sub>&nbsp;=&nbsp;4.8&nbsp;S/m; other parameters at §3.5 defaults). The shaded band marks the Faradaic-safe operating window (2&ndash;5&nbsp;MHz, §3.3). Efficiency falls steeply above 2&nbsp;MHz because ohmic heating scales as <em>f</em><sub>c</sub><sup>2</sup>; the reference design point at 2&nbsp;MHz (&#x3b7;&nbsp;=&nbsp;83&nbsp;%) balances Faradaic suppression against ohmic efficiency. Values computed by <code>sensitivity_sweep()</code> in <code>simulations/rimt_simulation.py</code>. Model-internal sensitivity of the v1.2 tile model, retained as the record; the underlying thrust deliverability is refuted in &sect;4.4.4.</figcaption>
</figure>
<!-- FIGURE_4_END -->

#### 4.4.3 Sensitivity to dielectric loss (tan δ): a previously-omitted heating channel

The loss budget of §4.3–§4.4.2 counts two dissipation channels — seawater Joule heating ($P_\mathrm{ohm}$) and viscous slip ($P_\mathrm{visc}$). It omits a third, independent channel: dipole-relaxation and leakage loss *inside* the Ta$_2$O$_5$ film itself, parameterised by the loss tangent $\tan\delta$. This is distinct from the seawater ohmic loss (it dissipates in the dielectric, not the electrolyte), and is disclosed here because at literature-nominal values it is not a small correction. With the §3.3 displacement-current convention the dielectric heating density is

$$P_\mathrm{diel} = \pi f_c\,\varepsilon_0\,\varepsilon_r^\mathrm{coat}\,\tan\delta\,\frac{V^2}{d},$$

evaluated at the Model 3 design point (500 nm Ta$_2$O$_5$, $V = 5.31$ V, $f_c = 2$ MHz, $\varepsilon_r^\mathrm{coat} = 20$). The table sweeps $\tan\delta$ across the literature band for ALD Ta$_2$O$_5$ at MHz frequencies; values reproduce `dielectric_loss_sweep()` in `simulations/rimt_simulation.py` and the standalone re-derivation in `source/scripts/_dielectric_loss_check.py` (which self-tests by reproducing the published $P_\mathrm{ohm} = 92$ W m$^{-2}$ / $\eta = 83\%$ before adding the channel). Figure 6 plots the same channel against carrier frequency on log–log axes.

| $\tan\delta$ | $P_\mathrm{diel}$ [W m$^{-2}$] | × counted ohmic (92) | $\eta$ with channel | Note |
|---|---|---|---|---|
| 0.002 | 126 | 1.4× | 69 % | Good ALD film — low-loss end of band |
| 0.005 | 314 | 3.4× | 55 % | — |
| **0.010** | **628** | **6.8×** | **41 %** | **Literature-nominal ALD-Ta$_2$O$_5$ at MHz** |
| 0.020 | 1 257 | 13.6× | 27 % | Poor / lossy film — high-loss end |

<!-- FIGURE_6_START -->
<figure style="margin:1.2em 0;text-align:center">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 265"
     style="display:block;max-width:100%;margin:0.5em auto;font-family:'Times New Roman',serif">
  <defs>
    <marker id="bx" markerWidth="7" markerHeight="5" refX="7" refY="2.5" orient="auto">
      <path d="M0,0 L7,2.5 L0,5 Z" fill="#333"/></marker>
    <marker id="by" markerWidth="5" markerHeight="7" refX="2.5" refY="7" orient="auto">
      <path d="M0,0 L2.5,7 L5,0 Z" fill="#333" transform="rotate(180,2.5,3.5)"/></marker>
  </defs>
  <rect width="560" height="265" fill="white"/>

  <!-- 2-5 MHz Faradaic-safe operating window -->
  <rect x="235.4" y="22.0" width="109.3" height="193.0"
        fill="#eafaf1" fill-opacity="0.8"/>
  <text x="290.0" y="33" text-anchor="middle" font-size="9" fill="#1e8449">2-5 MHz window</text>

  <!-- decade gridlines -->
  <line x1="70.0" y1="215.0"    x2="510.0" y2="215.0"    stroke="#ededed" stroke-width="1"/>
  <line x1="70.0" y1="150.7"   x2="510.0" y2="150.7"   stroke="#ededed" stroke-width="1"/>
  <line x1="70.0" y1="86.3"  x2="510.0" y2="86.3"  stroke="#ededed" stroke-width="1"/>
  <line x1="70.0" y1="22.0" x2="510.0" y2="22.0" stroke="#ededed" stroke-width="1"/>

  <!-- useful-power reference (500 W/m^2) -->
  <line x1="70.0" y1="105.7" x2="510.0" y2="105.7"
        stroke="#e67e22" stroke-width="1.3" stroke-dasharray="5,3"/>
  <text x="508.0" y="101.7" text-anchor="end" font-size="9" fill="#ca6f1e">useful power 500 W m&#x207b;&#xb2;</text>

  <!-- counted ohmic loss (prop f^2) -->
  <polyline points="70.0,215.0 77.5,215.0 84.9,215.0 92.4,215.0 99.8,215.0 107.3,212.9 114.7,209.4 122.2,205.9 129.7,202.4 137.1,198.9 144.6,195.5 152.0,192.0 159.5,188.5 166.9,185.0 174.4,181.5 181.9,178.0 189.3,174.5 196.8,171.0 204.2,167.5 211.7,164.0 219.2,160.5 226.6,157.0 234.1,153.5 241.5,150.0 249.0,146.5 256.4,143.0 263.9,139.6 271.4,136.1 278.8,132.6 286.3,129.1 293.7,125.6 301.2,122.1 308.6,118.6 316.1,115.1 323.6,111.6 331.0,108.1 338.5,104.6 345.9,101.1 353.4,97.6 360.8,94.1 368.3,90.6 375.8,87.1 383.2,83.7 390.7,80.2 398.1,76.7 405.6,73.2 413.1,69.7 420.5,66.2 428.0,62.7 435.4,59.2 442.9,55.7 450.3,52.2 457.8,48.7 465.3,45.2 472.7,41.7 480.2,38.2 487.6,34.7 495.1,31.2 502.5,27.8 510.0,24.3" fill="none" stroke="#7f8c8d" stroke-width="1.8" stroke-dasharray="2,2"/>
  <!-- dielectric loss band: tan d = 0.002 / 0.01 / 0.02 -->
  <polyline points="70.0,183.0 77.5,181.3 84.9,179.5 92.4,177.8 99.8,176.0 107.3,174.3 114.7,172.5 122.2,170.8 129.7,169.0 137.1,167.3 144.6,165.5 152.0,163.8 159.5,162.1 166.9,160.3 174.4,158.6 181.9,156.8 189.3,155.1 196.8,153.3 204.2,151.6 211.7,149.8 219.2,148.1 226.6,146.3 234.1,144.6 241.5,142.8 249.0,141.1 256.4,139.3 263.9,137.6 271.4,135.9 278.8,134.1 286.3,132.4 293.7,130.6 301.2,128.9 308.6,127.1 316.1,125.4 323.6,123.6 331.0,121.9 338.5,120.1 345.9,118.4 353.4,116.6 360.8,114.9 368.3,113.1 375.8,111.4 383.2,109.6 390.7,107.9 398.1,106.2 405.6,104.4 413.1,102.7 420.5,100.9 428.0,99.2 435.4,97.4 442.9,95.7 450.3,93.9 457.8,92.2 465.3,90.4 472.7,88.7 480.2,86.9 487.6,85.2 495.1,83.4 502.5,81.7 510.0,80.0" fill="none" stroke="#5dade2" stroke-width="1.5"/>
  <polyline points="70.0,118.7 77.5,116.9 84.9,115.2 92.4,113.4 99.8,111.7 107.3,109.9 114.7,108.2 122.2,106.5 129.7,104.7 137.1,103.0 144.6,101.2 152.0,99.5 159.5,97.7 166.9,96.0 174.4,94.2 181.9,92.5 189.3,90.7 196.8,89.0 204.2,87.2 211.7,85.5 219.2,83.7 226.6,82.0 234.1,80.3 241.5,78.5 249.0,76.8 256.4,75.0 263.9,73.3 271.4,71.5 278.8,69.8 286.3,68.0 293.7,66.3 301.2,64.5 308.6,62.8 316.1,61.0 323.6,59.3 331.0,57.5 338.5,55.8 345.9,54.0 353.4,52.3 360.8,50.6 368.3,48.8 375.8,47.1 383.2,45.3 390.7,43.6 398.1,41.8 405.6,40.1 413.1,38.3 420.5,36.6 428.0,34.8 435.4,33.1 442.9,31.3 450.3,29.6 457.8,27.8 465.3,26.1 472.7,24.4 480.2,22.6 487.6,20.9 495.1,19.1 502.5,17.4 510.0,15.6" fill="none" stroke="#5dade2" stroke-width="1.5"/>
  <polyline points="70.0,138.0 77.5,136.3 84.9,134.6 92.4,132.8 99.8,131.1 107.3,129.3 114.7,127.6 122.2,125.8 129.7,124.1 137.1,122.3 144.6,120.6 152.0,118.8 159.5,117.1 166.9,115.3 174.4,113.6 181.9,111.8 189.3,110.1 196.8,108.4 204.2,106.6 211.7,104.9 219.2,103.1 226.6,101.4 234.1,99.6 241.5,97.9 249.0,96.1 256.4,94.4 263.9,92.6 271.4,90.9 278.8,89.1 286.3,87.4 293.7,85.6 301.2,83.9 308.6,82.1 316.1,80.4 323.6,78.7 331.0,76.9 338.5,75.2 345.9,73.4 353.4,71.7 360.8,69.9 368.3,68.2 375.8,66.4 383.2,64.7 390.7,62.9 398.1,61.2 405.6,59.4 413.1,57.7 420.5,55.9 428.0,54.2 435.4,52.5 442.9,50.7 450.3,49.0 457.8,47.2 465.3,45.5 472.7,43.7 480.2,42.0 487.6,40.2 495.1,38.5 502.5,36.7 510.0,35.0" fill="none" stroke="#1f618d" stroke-width="2.6"/>

  <!-- axes -->
  <line x1="70.0" y1="215.0" x2="515.0" y2="215.0" stroke="#333" stroke-width="1.5" marker-end="url(#bx)"/>
  <line x1="70.0" y1="215.0" x2="70.0" y2="17.0" stroke="#333" stroke-width="1.5" marker-end="url(#by)"/>

  <!-- y ticks -->
  <text x="62.0" y="215.0"    text-anchor="end" font-size="9" fill="#555">10</text>
  <text x="62.0" y="150.7"   text-anchor="end" font-size="9" fill="#555">100</text>
  <text x="62.0" y="86.3"  text-anchor="end" font-size="9" fill="#555">1k</text>
  <text x="62.0" y="22.0" text-anchor="end" font-size="9" fill="#555">10k</text>
  <text x="46" y="17" text-anchor="end" font-size="11" fill="#333">P [W m&#x207b;&#xb2;]</text>

  <!-- x ticks -->
  <text x="70.0" y="230.0" text-anchor="middle" font-size="9" fill="#555">0.5</text>
  <text x="152.7"   y="230.0" text-anchor="middle" font-size="9" fill="#555">1</text>
  <text x="235.4"   y="230.0" text-anchor="middle" font-size="9" fill="#555">2</text>
  <text x="344.6"   y="230.0" text-anchor="middle" font-size="9" fill="#555">5</text>
  <text x="427.3"  y="230.0" text-anchor="middle" font-size="9" fill="#555">10</text>
  <text x="510.0"  y="230.0" text-anchor="middle" font-size="9" fill="#555">20</text>
  <text x="290.0" y="246.0" text-anchor="middle" font-size="11" fill="#333"><tspan font-style="italic">f</tspan><tspan font-size="8" dy="2">c</tspan><tspan dy="-2"> [MHz] (log scale)</tspan></text>

  <!-- legend -->
  <text x="76.0" y="30.0"  font-size="8.5" fill="#1f618d">dielectric loss tan&#x3b4;=0.01 (nominal)</text>
  <text x="76.0" y="41.0" font-size="8.5" fill="#5dade2">band: tan&#x3b4; = 0.002 / 0.02</text>
  <text x="76.0" y="52.0" font-size="8.5" fill="#7f8c8d">counted ohmic loss (&#x221d; f&#xb2;)</text>
</svg>
<figcaption style="font-size:10pt;color:#444;margin-top:4pt;text-align:left"><strong>Figure 6.</strong> Previously-omitted dielectric-loss heating <em>P</em><sub>diel</sub>&nbsp;=&nbsp;&#x3c0;&thinsp;<em>f</em><sub>c</sub>&thinsp;&#x3b5;<sub>0</sub>&thinsp;&#x3b5;<sub>r</sub><sup>coat</sup>&thinsp;tan&thinsp;&#x3b4;&thinsp;<em>V</em><sup>2</sup>/<em>d</em> in the 500&nbsp;nm Ta<sub>2</sub>O<sub>5</sub> film vs. carrier frequency (log&ndash;log; Model&nbsp;3 design point, <em>V</em>&nbsp;=&nbsp;5.31&nbsp;V). Solid dark line: literature-nominal tan&thinsp;&#x3b4;&nbsp;=&nbsp;0.01; light band: tan&thinsp;&#x3b4;&nbsp;=&nbsp;0.002&ndash;0.02; dashed grey: the counted seawater ohmic loss (&#x221d;&nbsp;<em>f</em><sup>2</sup>, §4.3); dashed orange: useful power density (500&nbsp;W&nbsp;m<sup>&#x2212;2</sup>). Within the shaded 2&ndash;5&nbsp;MHz Faradaic-safe window the nominal dielectric channel exceeds both the counted ohmic loss and the useful power &mdash; this is the §4.4.3 efficiency bound, distinct from the higher thermal-damage bound of §3.3. Reproduced by <code>source/scripts/_dielectric_loss_check.py</code>; this is a disclosed sensitivity, not a folded headline loss. The &eta; values it modifies are model-internal (&sect;4.4.4); the tan&thinsp;&#x3b4; analysis itself remains live and applies to any future use of the tile stack, including the surviving anti-biofouling application (&sect;5.1).</figcaption>
</figure>
<!-- FIGURE_6_END -->

At the candidate nominal $\tan\delta \approx 0.01$ the omitted channel is ≈6.8× the counted ohmic loss and exceeds the useful power density (500 W m$^{-2}$), pulling the Model 3 tile-boundary efficiency from 83% toward ≈41% *on its own terms* — before any revision to $\alpha$, momentum coupling, or the §4.1 seawater suppression. The efficiency story therefore moves from "conditional on $\alpha$" to "conditional on $\alpha$ **and** $\tan\delta$."

Two cautions keep this a *disclosure* rather than a revised headline. First, $\tan\delta$ for the proposed film is unmeasured: a high-quality ALD Ta$_2$O$_5$ film may sit at the low-loss end (0.002, $\eta \approx 69\%$), and the factor-of-ten band spans $\eta \approx 69\%$ down to $\approx 27\%$. Second, the normal-field convention is not yet pinned — the formula uses the full drive voltage across the film ($V/d$); a differential-swing ($V/2$) convention would reduce $P_\mathrm{diel}$ by a factor of four. For these reasons the channel is exposed in the simulation as an *optional, default-off* term ($\tan\delta = 0$), so that the historical v1.2 figures remain exactly reproducible. The question of folding a *measured* nominal into a propulsion headline is mooted by the §4.4.4 withdrawal of the propulsion claims; the film characterisation (Appendix D.3) retains independent value because the tan δ budget governs the power draw and thermal margin of the surviving anti-biofouling application (§5.1). The disclosure stands as before: the model-internal 83 % figure was an upper bound that omitted a known loss channel which, at a defensible nominal, would more than halve it on the model's own terms. This also reconciles the §3.3 frequency bound — the $f_c \lesssim 10$–20 MHz figure is a *thermal-damage* limit, whereas the *efficiency*-relevant ceiling set by this channel is ≈1.6 MHz at $\tan\delta \approx 0.01$, which is part of why $f_c = 2$ MHz is chosen at the bottom of the Faradaic-safe window.

#### 4.4.4 Momentum cross-check: resolution of the thrust-density discrepancy (the second falsification result)

Earlier versions disclosed a one-to-two-order-of-magnitude gap between the Maxwell-stress thrust density ($F/A = \tfrac{1}{2}\sigma_\mathrm{surf} E_\mathrm{water} = 50$ N m$^{-2}$, §4.4) and the Smoluchowski momentum-flux estimate (~0.1–1 N m$^{-2}$) as *unresolved*, and asked for the wall-jet momentum integral that would close it. **This version supplies that analysis, and it resolves the discrepancy in favour of the momentum-flux route.**

Electro-osmotic forcing acts within a $\kappa^{-1} \approx 0.4$ nm sheet whose momentum equilibrates across the sheet in $\kappa^{-2}/\nu \sim 10^{-13}$ s; electro-osmosis therefore imposes a *velocity* boundary condition (the slip $v_s$) on the outer flow, not a deliverable stress. A steady-state control volume around the hull then gives

$$\text{thrust} \;=\; \underbrace{F_\mathrm{el}}_{\text{electric force on hull charges}} \;-\; \underbrace{F_\mathrm{visc}}_{\text{viscous drag of slipping fluid on hull}} \;=\; \int \rho\,u^2\,\mathrm{d}y \;\Big|_{\text{trailing edge}} \;=\; \text{momentum flux exported into the wake.}$$

The Maxwell-stress figure counts the electric term alone; the viscous back-transfer through the sub-nanometre EDL returns almost all of it to the hull. Underway at $U$, the deliverable thrust is the skin-friction relief $\approx c_f\,\rho\,U\,v_s$. Quantitatively:

| Accounting | Deliverable thrust |
|---|---|
| Underway at $U$ = 10 m s$^{-1}$, granting the model's own unscreened slip $v_s$ = 21 mm s$^{-1}$ (skin-friction relief, ITTC-57 $c_f$) | **≈ 0.45 N m$^{-2}$** |
| Underway at $U$ = 10 m s$^{-1}$, net slip at the conduction-limited field, $v_s$ ≈ 0.7 µm s$^{-1}$ (§4.1; version 2.0 used the ≈40 µm s$^{-1}$ amplitude here and printed ≈ 8×10$^{-4}$) | ≈ 1.4×10$^{-5}$ N m$^{-2}$ |
| Bollard pull (still water), $v_s$ = 21 mm s$^{-1}$, diffusive wake jet | ≈ 5×10$^{-4}$ N m$^{-2}$ |
| Design target (v1.2 model — withdrawn by this analysis) | 50 N m$^{-2}$ |

Even *granting* the unscreened optimistic slip, the deliverable thrust is ~100× below the design target; at the net conduction-consistent slip it is more than a million times below. The earlier 0.1–1 N m$^{-2}$ momentum-flux estimate was the right route, and slightly generous. Three corollaries follow.

1. **Conveyor-belt speed ceiling** *(corrected in version 2.1)*. A wall that drives the adjacent water backward at $v_s$ sees the stream at the relative speed $U - v_s$, so its shear stress is $\tfrac{1}{2}c_f\rho\,(U - v_s)^2$ in magnitude: drag for $U > v_s$, zero at $U = v_s$, thrust only for $U < v_s$. A pure slip surface therefore self-propels at $U_\mathrm{max} = v_s$, **independent of hull area and friction coefficient**: a slip-surface propulsor cannot drive a hull faster than its own slip velocity. Any resistance that the slip does not relieve (form, wave or appendage drag, a fraction $\varphi$ of the skin friction) lowers the ceiling to $v_s/(1+\sqrt{\varphi})$; a sphere in creeping flow reaches two-thirds of its peak slip [18, 19]. *Version 2.0 printed $U_\mathrm{max} \approx 2\,v_s$.* It balanced the full drag $\tfrac{1}{2}c_f\rho U^2$ against the first-order relief $c_f\rho U v_s$, which is valid only for $v_s \ll U$; the term it dropped, $\tfrac{1}{2}c_f\rho v_s^2$, is a quarter of the drag at $U = 2v_s$. Here the ceiling is ≈2 cm s$^{-1}$ at the model's optimistic slip and ≈0.7–2 µm s$^{-1}$ at the net consistent one. The ceiling applies to *external* slip surfaces. An internal duct converts slip into pressure and can eject a jet faster than its wall slip; it is bounded instead by the momentum it exports per unit of wall area and by the heat it deposits per volume pumped. The only electro-osmotically propelled vehicle in the literature — the 5 kg UUV of Hansen et al. [2], 2.2 cm s$^{-1}$ — is such a ducted thruster: it shows that electro-osmotic propulsion lives at the centimetre-per-second scale, but it is not a test of this ceiling, as version 2.0 implied. Reaching 10 m s$^{-1}$ with a slip hull would require $v_s = 10$ m s$^{-1}$, i.e. $E_\parallel \approx 5\times10^{8}$ V m$^{-1}$ and a drive of order 1.4 MV — ~7 000–9 000× the film's breakdown voltage. This route is closed.

2. **Kinematic exclusion of the design figure.** The wake momentum flux is of order $\rho v_s^2$ times the momentum-bearing thickness fraction: carrying 50 N m$^{-2}$ at $v_s$ = 21 mm s$^{-1}$ would require a momentum-bearing jet ≈110 hull-lengths thick (~1.1 km for the reference hull). No entrainment or profile correction recovers this; the earlier hedge that "recovering one order of magnitude is plausible" pointed the wrong way — the full integral moves the estimate *down*, not up.

3. **Drag-reduction co-benefit bounded.** The hypothesised skin-friction relief (§1.3) is the *same expression* as the deliverable thrust, and is therefore bounded at ≈0.4 % of skin friction at the optimistic slip — not the "majority of hull resistance" relief the introduction originally hoped for.

The 50 N m$^{-2}$ design thrust density, and everything scaled from it — the 1 500 N / 15 kW reference scenario (itself understated ≥2×, §4.4), the per-tile ≈5 N figure, and the propeller comparison of the archived companion document — **is therefore withdrawn: it is not supported by the momentum balance.** The bench measurement of Appendix D.0 remains the empirical arbiter, with the analytical prediction now sharpened to a sub-millinewton expectation on the 0.01 m² plate (a µN-class balance is required; the originally specified ±10 mN torsion balance would read the predicted null as zero).

### 4.5 Wave-vs-Fluid Frame Momentum Transfer

The propagating wave (kinematic speed $v_w = 60$ m/s in the hull frame, §3.3) outruns the ion sheath drift velocity ($v_{eo} \sim 0.02$ m/s, §4.1) by more than three orders of magnitude. The system therefore operates in the regime where each successive wave cycle re-acquires a fresh segment of ion sheath, asymmetrically displaces it along the direction of wave propagation during the fast-rise phase ("the grab"), and releases it during the slow-fall phase before the field reverses. The net momentum injected into the fluid per cycle is the time-integral of the body force on the EDL counter-ions; it does not depend on whether the ion sheath itself reaches $v_w$. This is the same time-independent zero-mode mechanism formalised by Shrestha, Kirkinis, and Olvera de la Cruz [1] for traveling-wave electro-osmosis at microfluidic scale. RIMT inherits this mechanism but operates it across the macroscopic hull surface with the parameter regime ($f_c$, $\lambda$, $\zeta$) selected for marine seawater rather than laboratory electrolytes.

It is instructive to verify directly that the ions are not required to track the wave. The aqueous mobility of Na$^+$ is $\mu_{\mathrm{Na^+}} \approx 5.2 \times 10^{-8}$ m$^2$/(V$\cdot$s); at the peak tangential field $E_\parallel \approx 1$ MV/m, the instantaneous drift velocity is $v_{\mathrm{drift}} \approx \mu_{\mathrm{Na^+}} E_\parallel \approx 0.05$ m/s. In one half-period of the 2 MHz carrier ($T/2 = 250$ ns) an ion at this drift velocity advances only $v_{\mathrm{drift}}\cdot T/2 \approx 12$ nm — three orders of magnitude shorter than the 15 µm half-wavelength of the electrode pattern. (This example uses the unscreened field; at the conduction-limited field of §4.1 the excursion is ~500× smaller still, so the conclusion holds a fortiori.) Ions therefore oscillate locally at amplitudes well below $\lambda/2$ while the wave sweeps past at $v_w$; net flow arises from the quadratic-in-field zero mode of [1], not from ions surfing the wave.

Within the established electrokinetic taxonomy, RIMT is best classified as **induced-charge traveling-wave electro-osmosis with dielectric blocking** (the compound label "IC-TWEO" is introduced here as a convenience tag for the combined regime and is not a term of art in the cited literature, where the constituent induced-charge [5], traveling-wave [1, 3, 4], and dielectric-blocking concepts are covered separately): the 500 nm Ta$_2$O$_5$ overcoat acts as the polarisable dielectric of induced-charge electro-osmosis [5] while the spatially advancing phase pattern across the electrode lattice supplies the traveling-wave component [1, 3, 4]. The dielectric simultaneously blocks direct current and idle corrosion (§1.3; at the carrier frequency itself the Faradaic margin is set by the frequency, with or without the film — version 2.1), distinguishing RIMT from the bare-electrode ACEO/TWEO devices in the cited microfluidics literature.

Earlier versions identified as an open question whether the released ion sheath transfers its acquired momentum to bulk water with the efficiency assumed in §4.4 or back-scatters a fraction of it. The §4.4.4 control-volume analysis of this version answers it: it does not — the viscous back-transfer through the sub-nanometre EDL returns almost all of the electric force to the hull, and only the wake momentum export is deliverable.

---

## 5. Environmental Challenges and Active Mitigation

### 5.1 Bio-Fouling and Biological Adhesion

Marine bio-fouling — the sequential colonisation of submerged surfaces by dissolved organics, bacteria (primary biofilm), diatoms, and macro-foulers (barnacles, mussels) — poses the most significant operational threat to the SSIH. Any biological layer interposed between the dielectric surface and the water bulk acts as an additional insulating layer, attenuating the electric field at the EDL and degrading thrust proportionally to the increase in effective dielectric thickness. RIMT is hypothesised to suppress the early stages of bio-fouling through a single mechanism intrinsic to its operating principle: MHz-range oscillating tangential electric fields have been reported in laboratory studies to disrupt protein adsorption and bacterial adhesion (the AC anti-fouling literature, e.g., AC-EF studies on stainless and titanium electrodes), and the local shear stress generated at the EDL slip plane by the ratcheting ion sheath is hypothesised to mechanically detach loosely adherent organic precursor films before stable biofilm formation. The magnitude of these effects on a Ta$_2$O$_5$ surface under realistic seawater flow conditions has not been characterised, and quantitative bio-fouling validation is identified in §6 as a key experimental question.

**The surviving application (this version).** With the propulsion claims withdrawn (§4.1, §4.4.4), the mechanism described in this subsection is the most viable application of the RIMT hardware stack. The anti-biofouling function does not depend on deliverable thrust: it was proposed to rest on micro-scale interfacial agitation and a MHz AC-field adhesion-disruption effect — a W m$^{-2}$ regime, not the kW m$^{-2}$ the propulsion case needed — which the conduction-screening analysis does not remove. (Version 2.0 added here that the screened field and the µm/s-scale slip were "of the right order" to disturb early biofilm formation; the version 2.1 review below withdraws that statement for the slip.) The electrode lattice, the chloride-stable Ta$_2$O$_5$ ALD coating, the GaN drive, and the tile fault-isolation architecture (§3) are, if anything, over-specified for this duty. Biofouling imposes industry fuel costs of order \$30 B yr$^{-1}$, with up to 40 % per-vessel fuel penalties; an actively fouling-suppressing hull skin is an economically meaningful target in its own right. A separate concept note in this repository (`biofouling/`) develops this application; experimental characterisation (§6) remains the gating step.

**Version 2.1 review of this application.** A post-publication review tested each part of this hypothesis; the concept note carries the numbers and the sources. *(i)* The micro-agitation mechanism is **withdrawn** at the model operating point: the oscillating slip shears a ≈0.4 µm Stokes layer at ≈0.1 Pa, against reported bacterial removal stresses of 12–54 Pa, and displaces the fluid by picometres per cycle against ≈0.6 nm of Brownian motion. *(ii)* The field mechanism stands only as an unproven hypothesis: its cited evidence is growth inhibition of laboratory strains in broth, not marine fouling. A cell sealed flat onto the coating does see more than the open-water field — the coating is a stiff current source, and a sealed membrane takes up to ≈1.7 % of the drive — but that is tens of millivolts at the model drive, far below any membrane-pore threshold. *(iii)* The published evidence for electrical anti-fouling in marine water is of a different kind: short, strong, sub-microsecond pulses applied to a tidal cooling-water flow, and pulsed bare interdigitated electrodes that cut larval settlement through electrochemistry. The 500 nm film cannot pass such a pulse in seawater. The design this evidence suggests is therefore bare millimetre-scale strips pulsed rarely, not the coated, continuously driven lattice; it would target larvae, not bacterial slime, and rare pulsing on a surface is itself untested. *(iv)* In fresh water the same near-wall field costs ≈480× less power, at millivolt drive, and the gating experiment is cheapest and safest there. *(v)* The lattice's impedance channel is also a per-tile early-fouling gauge and a coating-breach self-test. The anti-biofouling application therefore survives as a redirected hypothesis, not as a property of the hardware as designed.

Note that an intact 500 nm Ta$_2$O$_5$ dielectric blocks Faradaic current at all operating frequencies (this is its design purpose); therefore *the SSIH cannot use electrolytic bubble generation as a cleaning mechanism through the intact dielectric*. If active electrolytic cleaning is demonstrated to be operationally necessary, it would require a dedicated sacrificial electrode region with a thinned or deliberately permeable dielectric — a design option that this disclosure does not specify and that would need to be developed and validated separately.

### 5.2 Salinity and Conductivity Variation

RIMT performance depends on the ion concentration and conductivity of the surrounding water, both of which vary significantly between open ocean ($\sigma \approx 5$ S/m), coastal estuaries ($\sigma \approx 0.5$–2 S/m), and freshwater river channels ($\sigma < 0.1$ S/m). As ion concentration decreases, the Debye length increases ($\kappa^{-1} \propto c^{-1/2}$, where $c$ is the ionic concentration; this maps to $\sigma^{-1/2}$ only when ion mobilities are constant), the EDL becomes more diffuse, and electro-osmotic coupling efficiency decreases. The PEM mitigates this through continuous real-time impedance sensing: as the vessel transits from high to low salinity, the controller increases peak drive voltage and adjusts pulse width to maintain constant momentum transfer for the available charge carrier density. Vessels designed exclusively for freshwater operation can specify a thinner dielectric (e.g., 100 nm HfO$_2$) to increase baseline capacitance and partially compensate for reduced ion concentration.

Figure 5 plots η continuously across σ ∈ [0.05, 5] S m⁻¹ (freshwater to open ocean), showing that ohmic loss ($P_\mathrm{ohm} \propto \sigma_\mathrm{sw}^{-1}$) causes efficiency to fall steeply below σ ≈ 1 S m⁻¹; at open-ocean salinity the design operates near the efficiency plateau. The thinner HfO$_2$ dielectric option raises EDL surface charge density and reduces the minimum required $V_\mathrm{drive}$, partially compensating the $\sigma^{-1}$ penalty, but does not flatten the underlying ohmic dependence.

<!-- FIGURE_5_START -->
<figure style="margin:1.2em 0;text-align:center">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 265"
     style="display:block;max-width:100%;margin:0.5em auto;font-family:'Times New Roman',serif">

  <defs>
    <marker id="f5rx" markerWidth="7" markerHeight="5" refX="7" refY="2.5" orient="auto">
      <path d="M0,0 L7,2.5 L0,5 Z" fill="#333"/>
    </marker>
    <marker id="f5ux" markerWidth="5" markerHeight="7" refX="2.5" refY="7" orient="auto">
      <path d="M0,0 L2.5,7 L5,0 Z" fill="#333" transform="rotate(180,2.5,3.5)"/>
    </marker>
  </defs>

  <rect width="560" height="265" fill="white"/>

  <!-- Freshwater shading (σ < 0.1 S/m) -->
  <rect x="70.0" y="22.0" width="66.2" height="193.0"
        fill="#fef9e7" fill-opacity="0.75"/>

  <!-- Open-ocean shading (σ > 3.5 S/m) -->
  <rect x="475.9" y="22.0" width="34.1" height="193.0"
        fill="#d6eaf8" fill-opacity="0.55"/>

  <!-- Horizontal grid lines (20 / 40 / 60 / 80 %) -->
  <line x1="70.0" y1="60.6" x2="510.0" y2="60.6" stroke="#ebebeb" stroke-width="1"/>
  <line x1="70.0" y1="99.2" x2="510.0" y2="99.2" stroke="#ebebeb" stroke-width="1"/>
  <line x1="70.0" y1="137.8" x2="510.0" y2="137.8" stroke="#ebebeb" stroke-width="1"/>
  <line x1="70.0" y1="176.4" x2="510.0" y2="176.4" stroke="#ebebeb" stroke-width="1"/>

  <!-- Vertical grid lines at σ ticks -->
  <line x1="136.2"  y1="22.0" x2="136.2"  y2="215.0" stroke="#f0f0f0" stroke-width="1"/>
  <line x1="202.5"  y1="22.0" x2="202.5"  y2="215.0" stroke="#f0f0f0" stroke-width="1"/>
  <line x1="290.0"  y1="22.0" x2="290.0"  y2="215.0" stroke="#f0f0f0" stroke-width="1"/>
  <line x1="356.2"  y1="22.0" x2="356.2"  y2="215.0" stroke="#f0f0f0" stroke-width="1"/>
  <line x1="422.5"  y1="22.0" x2="422.5"  y2="215.0" stroke="#f0f0f0" stroke-width="1"/>

  <!-- η = 83 % dashed reference line -->
  <line x1="70.0" y1="54.8" x2="510.0" y2="54.8"
        stroke="#ccc" stroke-width="1" stroke-dasharray="4,3"/>
  <text x="513.0" y="58.3" font-size="9" fill="#aaa">83%</text>

  <!-- Axes -->
  <line x1="70.0" y1="215.0" x2="515.0" y2="215.0"
        stroke="#333" stroke-width="1.5" marker-end="url(#f5rx)"/>
  <line x1="70.0" y1="215.0" x2="70.0" y2="17.0"
        stroke="#333" stroke-width="1.5" marker-end="url(#f5ux)"/>

  <!-- η curve -->
  <polyline points="70.0,204.7 81.3,203.5 92.6,202.1 103.8,200.6 115.1,199.0 126.4,197.2 137.7,195.2 149.0,193.0 160.3,190.6 171.5,188.0 182.8,185.1 194.1,182.0 205.4,178.7 216.7,175.1 227.9,171.2 239.2,167.1 250.5,162.8 261.8,158.2 273.1,153.4 284.4,148.4 295.6,143.2 306.9,137.9 318.2,132.5 329.5,126.9 340.8,121.4 352.1,115.8 363.3,110.2 374.6,104.7 385.9,99.4 397.2,94.1 408.5,89.1 419.7,84.2 431.0,79.5 442.3,75.1 453.6,70.9 464.9,67.0 476.2,63.3 487.4,59.9 498.7,56.7 510.0,53.8"
            fill="none" stroke="#2471a3" stroke-width="2.5" stroke-linejoin="round"/>

  <!-- Design-point circle (σ = 4.8 S/m, η ≈ 83 %) -->
  <circle cx="506.1" cy="54.8" r="4" fill="#e74c3c" stroke="white" stroke-width="1.2"/>

  <!-- Y-axis tick marks and labels -->
  <line x1="70.0" y1="60.6" x2="64.0" y2="60.6" stroke="#555" stroke-width="1"/>
  <line x1="70.0" y1="99.2" x2="64.0" y2="99.2" stroke="#555" stroke-width="1"/>
  <line x1="70.0" y1="137.8" x2="64.0" y2="137.8" stroke="#555" stroke-width="1"/>
  <line x1="70.0" y1="176.4" x2="64.0" y2="176.4" stroke="#555" stroke-width="1"/>
  <text x="62.0" y="64.1" text-anchor="end" font-size="10" fill="#555">80</text>
  <text x="62.0" y="102.7" text-anchor="end" font-size="10" fill="#555">60</text>
  <text x="62.0" y="141.3" text-anchor="end" font-size="10" fill="#555">40</text>
  <text x="62.0" y="179.9" text-anchor="end" font-size="10" fill="#555">20</text>
  <text x="62.0" y="25.5"     text-anchor="end" font-size="10" fill="#555">100</text>

  <!-- Y-axis label -->
  <text x="46" y="17" text-anchor="end" font-size="12" fill="#333" font-style="italic">&#x3b7; [%]</text>

  <!-- X-axis tick marks and labels -->
  <line x1="70.0" y1="215.0" x2="70.0" y2="221.0" stroke="#555" stroke-width="1"/>
  <line x1="136.2"  y1="215.0" x2="136.2"  y2="221.0" stroke="#555" stroke-width="1"/>
  <line x1="202.5"  y1="215.0" x2="202.5"  y2="221.0" stroke="#555" stroke-width="1"/>
  <line x1="290.0"  y1="215.0" x2="290.0"  y2="221.0" stroke="#555" stroke-width="1"/>
  <line x1="356.2"  y1="215.0" x2="356.2"  y2="221.0" stroke="#555" stroke-width="1"/>
  <line x1="422.5"  y1="215.0" x2="422.5"  y2="221.0" stroke="#555" stroke-width="1"/>
  <line x1="510.0"  y1="215.0" x2="510.0"  y2="221.0" stroke="#555" stroke-width="1"/>
  <text x="70.0" y="232.0" text-anchor="middle" font-size="9.5" fill="#555">0.05</text>
  <text x="136.2"  y="232.0" text-anchor="middle" font-size="9.5" fill="#555">0.1</text>
  <text x="202.5"  y="232.0" text-anchor="middle" font-size="9.5" fill="#555">0.2</text>
  <text x="290.0"  y="232.0" text-anchor="middle" font-size="9.5" fill="#555">0.5</text>
  <text x="356.2"  y="232.0" text-anchor="middle" font-size="9.5" fill="#555">1</text>
  <text x="422.5"  y="232.0" text-anchor="middle" font-size="9.5" fill="#555">2</text>
  <text x="510.0"  y="232.0" text-anchor="middle" font-size="9.5" fill="#555">5</text>

  <!-- X-axis label -->
  <text x="290.0" y="248.0" text-anchor="middle" font-size="11" fill="#333"><tspan font-style="italic">&#x3c3;</tspan><tspan font-size="8" dy="2">sw</tspan><tspan dy="-2"> [S m&#x207b;&#xb9;] (log scale)</tspan></text>

  <!-- Region labels -->
  <text x="103.1" y="36" text-anchor="middle" font-size="9" fill="#9a7d0a">freshwater</text>
  <text x="493.0" y="36" text-anchor="middle" font-size="9" fill="#1a5276">ocean</text>

  <!-- Design-point annotation -->
  <text x="499.1" y="46.8" text-anchor="end" font-size="9" fill="#c0392b">&#x3c3; = 4.8&#xa0;S/m</text>
</svg>
<figcaption style="font-size:10pt;color:#444;margin-top:4pt;text-align:left"><strong>Figure 5.</strong> Modelled conversion efficiency &eta; (Model 3, &alpha; = 0.005, <em>f</em><sub>c</sub> = 2&thinsp;MHz, <em>v</em><sub>slip</sub> = 0.2&thinsp;m&thinsp;s<sup>&minus;1</sup>) vs. seawater conductivity &sigma;<sub>sw</sub>, spanning freshwater to open ocean (&sigma;&thinsp;&isin;&thinsp;[0.05,&thinsp;5]&thinsp;S&thinsp;m<sup>&minus;1</sup>). Ohmic heating (&prop;&thinsp;&sigma;<sup>&minus;1</sup>) dominates the power budget at low conductivity; efficiency falls from 84&thinsp;% at open-ocean salinity (&sigma;&thinsp;&asymp;&thinsp;5&thinsp;S&thinsp;m<sup>&minus;1</sup>, right shading) to &asymp;5&thinsp;% in freshwater (&sigma;&thinsp;=&thinsp;0.05&thinsp;S&thinsp;m<sup>&minus;1</sup>, left shading). A thinner dielectric (e.g., 100&thinsp;nm HfO<sub>2</sub>, &sect;5.2) raises EDL surface charge density and reduces the minimum <em>V</em><sub>drive</sub>, partially compensating but not eliminating the &sigma;<sup>&minus;1</sup> ohmic penalty. Red dot: &sect;3.5 design point (&sigma; = 4.8&thinsp;S&thinsp;m<sup>&minus;1</sup>). Model-internal sensitivity of the v1.2 tile model, retained as the record; the underlying thrust deliverability is refuted in &sect;4.4.4 (the &sigma;-scaling itself remains valid for the surviving low-power applications, &sect;5.1).</figcaption>
</figure>
<!-- FIGURE_5_END -->

### 5.3 Physical Damage and Fault Isolation

The 500 nm dielectric layer is the most mechanically vulnerable element of the SSIH. Breaching of this layer by abrasion, impact debris, or penetrating marine growth creates a low-impedance path from the driven electrode directly to seawater, producing a tile-level short circuit. The per-tile GaN controller detects the resulting current spike and permanently de-energises the tile within a few microseconds (consistent with the desaturation-protect propagation delay of representative isolated GaN drivers — see §3.4) — isolating the fault before thermal damage can propagate to adjacent tiles or the DC bus. The vessel's central propulsion management system registers the fault, recalculates thrust distribution across remaining healthy tiles, and increases drive parameters proportionally to maintain target vessel speed. Physical repair requires replacement of the affected tile module — a procedure achievable without drydocking for accessible hull areas.

### 5.4 Radio-Frequency Compatibility

RIMT drives the wetted hull surface at carrier frequencies spanning 2–5 MHz. The electromagnetic skin depth in seawater ($\sigma \approx 5$ S/m, $\mu_r \approx 1$) is:

$$\delta = \sqrt{\frac{2}{\mu_0 \sigma \omega}}$$

where $\omega = 2\pi f_c$. At the nominal 2 MHz operating point this evaluates to $\delta \approx 15.9$ cm; the values across the carrier band and its immediate vicinity are:

| $f_c$ (MHz) | $\delta$ (cm) |
|---|---|
| 1 | 22.5 |
| 2 | 15.9 |
| 3 | 13.0 |
| 5 | 10.1 |
| 10 | 7.1 |

*EM skin depth in seawater ($\sigma = 5$ S/m) at RIMT carrier-band frequencies. Field amplitude attenuates by $e^{-1}$ over distance $\delta$.*

The 500 nm Ta$_2$O$_5$ dielectric constrains electrode fields to be tangential to the hull surface; the hull tiles are not configured as radiating antenna elements. Combined with the rapid attenuation of EM energy within 10–22 cm of the hull depending on $f_c$, far-field radiated power at inter-vessel distances is expected to be low. Quantitative EMI envelope measurements at hull scale have not been performed and are an identified open question (§6).

The binding RF-compatibility constraint for a ship-board RIMT installation is not external radiation but coupling to the vessel's own shipboard MF/HF radio equipment. The RIMT nominal lower-band edge at 2 MHz lies immediately below the GMDSS Digital Selective Calling (DSC) MF distress frequency at 2.187 5 MHz; the RIMT upper band (4–5 MHz) coincides with the international maritime mobile HF allocation. Uncontrolled in-hull conducted or near-field coupling from the SSIH power bus or tile interconnects to shipboard antenna feed cables could corrupt MF DSC distress watch-keeping — a safety-of-life concern under SOLAS Chapter IV. Three mitigation paths are available, individually or in combination: (a) shielding and Faraday-cage segregation of SSIH wiring from antenna feed runs, consistent with IEC 60945 marine EMC practice; (b) masthead or stern-rail antenna placement to maximise physical separation from the hull tile surface; (c) carrier-frequency selection at or above 6 MHz to move the RIMT carrier above the 4–5 MHz maritime mobile allocation, at the cost of increased dissipation — the model-internal η falls from 83 % at 2 MHz to ≈46 % at 5 MHz per §4.4.2 Figure 4 (model-internal values; the relative $f_c^2$ penalty is the point, and it applies equally to the power budget of the surviving anti-biofouling application, §5.1). The optimal frequency-versus-compatibility trade-off and the in-hull coupling attenuation required for GMDSS-compliant operation are experimental open questions (§6).

---

## 6. Limitations and Future Work

This version includes six explanatory figures: Figure 1 (IDE layer-stack cross-section, §3.1), Figure 2 (asymmetric sawtooth waveform, §3.3), Figure 3 (energy conversion chain comparison, §4.4), Figure 4 (η-vs-f_c sensitivity, §4.4.2), Figure 5 (η-vs-σ conductivity sensitivity, §5.2), and Figure 6 (dielectric-loss tan δ sensitivity, §4.4.3). Figures are numbered by the section in which each is first introduced, so Figure 6 (§4.4.3) appears in reading order before Figure 5 (§5.2); this ordering is intentional, not a typographic error. Additional schematic figures — including a full hull-stack-up cross-section and an Active Tile system diagram — are deferred to a follow-up revision. The §3.5 parameter summary table remains as a consolidated numerical reference for reviewers.

The analysis presented in this record is theoretical and computational; no laboratory prototype of the RIMT/SSIH system has been constructed or tested as of the date of publication. The falsification itself (§4.1, §4.4.4) is likewise analytical — two first-order arguments from textbook conductor physics and control-volume momentum balance — and the bench experiment of Appendix D.0 remains its empirical confirmation. The model-internal efficiency values of 3 % (un-tuned baseline) and 83 % (optimised) derive from first-order analytical models assuming an ideal planar EDL, Newtonian fluid behaviour, spatially uniform electrode performance, and the absence of fouling or turbulent disruption; their propulsion significance is withdrawn by the falsification, and they are retained as the record of the proposal's electrical budget.

Several specific open questions require empirical resolution. First, the precise usable frequency window must be determined experimentally: the steric flow reversal identified by Olesen et al. (2010) sets an upper frequency bound [6] that depends on electrolyte concentration and electrode geometry in ways not fully captured by linearised EDL theory, and the optimal sawtooth asymmetry must be validated against this constraint. Second, the bio-fouling suppression claim — specifically the protein-adhesion disruption mechanism at MHz frequencies — requires controlled in vitro and in situ validation. Third, the thrust efficiency of the proposed interdigitated electrode geometry at 30 µm pitch has not been measured; scaling from microfluidic TWEO results to hull-scale arrays may introduce edge effects and parasitic capacitances not present in idealised geometries. Fourth, the long-term durability of a 500 nm ALD Ta$_2$O$_5$ dielectric under continuous electrochemical cycling, thermal cycling, and physical stress in a marine environment is unknown. Fifth, the measured EMI envelope at hull scale and the in-hull radio coupling attenuation required for GMDSS-compliant operation have not been characterised; this encompasses both the radiated far-field envelope and the conducted/near-field coupling from SSIH wiring to shipboard MF/HF antenna feeds (§5.4). Anticipated objections spanning these and related topics — including the α derivation, energy-chain scope, planing-speed applicability, freshwater performance, dielectric MTBF, EMI compliance, ice abrasion, and ballast water interaction — are addressed in Appendix C. Of the quantitative open questions surfaced by the companion adversarial critique, the two load-bearing ones are **resolved analytically in this version, against viability**: the momentum cross-check of the historical 50 N m$^{-2}$ thrust density (§4.4.4, resolved in favour of the low estimate, with the conveyor-belt speed ceiling as corollary) and the coupling at seawater ionic strength (§4.1, resolved to the divider value by conduction screening). The remaining empirical questions — the blocked-geometry concentration-decay law (D.2), the Ta$_2$O$_5$ tan δ (D.3, now relevant chiefly to the anti-biofouling power budget), and the hull-scale ALD defect density (D.4, the binding materials constraint for *any* application of the tile stack) — are gathered with the null-confirmation bench test (D.0) into **Appendix D**. The author considers a completed, openly derived falsification more useful than either an over-confident claim or a permanently hedged one.

Future work proposed by the author now centres on the surviving threads: (a) the bench-scale ionic plate test cell (10 cm × 10 cm interdigitated electrode array in a controlled saltwater tank, GaN drive at 2 MHz) — reframed by this version from a viability test to the **null-confirmation experiment**: the analytical prediction is a thrust ≪1 mN on the 0.01 m² plate, so the instrument must be a µN-class balance (the ±10 mN torsion balance specified in earlier versions would read the predicted null as zero); a simpler dielectric such as Parylene-C remains sufficient; (b) experimental characterisation of electrical bio-fouling suppression — the gating experiment for the surviving application (§5.1, `biofouling/`), which version 2.1 specifies as a small pulsed-panel fouling assay, run first in fresh water; (c) the blocked-geometry concentration sweep and tan δ / defect-density measurements of Appendix D.2–D.4, which retain value for the anti-biofouling stack; and (d) an environmental impact assessment of the MHz-range fields at the much lower drive levels the anti-biofouling duty requires, evaluated against the ICNIRP 1998 reference levels for the 100 kHz–10 MHz band and IEEE C95.1. *(The component-level vessel cost model proposed in earlier versions is dropped: its premise — a propulsion retrofit economy — did not survive §4.4.4. The skin-friction co-benefit quantification is likewise closed analytically at ≈0.4 %, §4.4.4 corollary 3.)*

Earlier versions carried a manufacturing-economics note projecting eventual cost parity of an SSIH propulsion retrofit with conventional diesel-mechanical drivetrains. With the propulsion claims withdrawn, that projection has no remaining premise and is removed from this record. The underlying manufacturing observations — the learning curves of large-area flexible electronics, the commoditisation of GaN power devices, and the industrial maturation of roll-to-roll ALD — remain accurate and now bear only on the anti-biofouling application, whose (much less demanding) economics are treated in the `biofouling/` concept note.

**What survives.** Three results of this record have standing value independent of the falsification. *(i)* The **anti-biofouling application** (§5.1) remains the most viable use of the engineered hardware — as a hypothesis, which the version 2.1 review redirects towards rare strong pulses on bare electrodes: it needs none of the falsified thrust, runs at W m$^{-2}$ power levels or below, and addresses an industry problem of order \$30 B yr$^{-1}$. *(ii)* Electro-osmotic propulsion is real at the **centimetre-per-second scale** — Hansen et al. [2] is the existence proof. That niche belongs to sealed, ducted electro-osmotic thrusters of his kind, which the conveyor-belt ceiling does not bind; it does not belong to the coated slip skin, whose net slip at any power a small platform can carry is micrometres per second. Its envelope is hovering, station-keeping and slow level flight of small neutrally buoyant platforms in still water (ambient currents below ≈5 cm s$^{-1}$); it is genuine, silent, and solid-state. *(iii)* The **conveyor-belt theorem** ($U_\mathrm{max} = v_\mathrm{slip}$ for an external slip surface, §4.4.4) is a portable, two-line screening rule for any future active-skin propulsion proposal, and the **closed-form loss algebra** (§4.3) makes the tile model reproducible by hand. The falsification methodology itself — propose, red-team in public, resolve analytically, publish the negative — is offered as a template.

---

## 7. Conclusion

This record set out to propose a conceptually distinct marine propulsion paradigm — manipulating the pre-existing Electrical Double Layer of seawater across the entire hull surface via GaN-driven traveling-wave electrostatics — and ends by falsifying it analytically. The conclusion is stated without hedging: **RIMT, as disclosed, cannot propel a surface vessel at design speeds.** Two independent first-order arguments establish this. Conduction screening (§4.1): at 2 MHz seawater is a conductor (charge relaxation ≈1.08 GHz), the tangential field is current-limited to ≈2 kV m$^{-1}$, and the physically consistent coupling coincides, in seawater, with the two-capacitor divider value α ≈ 1.8×10⁻⁴ — the "pessimistic floor" of earlier versions was the answer, with the concentration-suppression literature [12] and the ζ-compression at 0.6 M [15] arguing for lower still. The momentum balance (§4.4.4): electro-osmosis sets a velocity boundary condition, deliverable thrust is the wake momentum export (≈0.45 N m$^{-2}$ even at the model's own optimistic slip, versus the withdrawn 50 N m$^{-2}$ target), and every external slip-surface propulsor obeys the conveyor-belt ceiling $U_\mathrm{max} = v_\mathrm{slip}$ — centimetres per second at the very best, the scale at which the one EO-propelled vehicle in the literature, a ducted thruster, operates [2]. The arguments are independent, multiplicative, and survive an exhaustive sweep of the design levers (§4.4.1): no waveform, frequency, pitch, dielectric, or voltage choice within the disclosed envelope escapes both. The historical model-internal figures (η ≈ 83 % tile-boundary at α = 0.005; 3 % baseline; the 1 500 N scenario) are retained in §4.4 as the record of the proposal's electrical budget — the arithmetic was always correct, and the adaptive-voltage insight within the model is genuine — but they are withdrawn as propulsion claims.

What this record contributes, then, is: a completed, reproducible, openly derived negative result for hull-surface electrokinetic propulsion at ship scale, reached at zero hardware cost; the conveyor-belt theorem as a two-line screening rule for any future active-skin propulsion proposal; the closed-form loss algebra of the tile model (§4.3); a sharpened null-prediction for the cheap bench experiment that would confirm it empirically (Appendix D.0, ≪1 mN, µN-class balance); and two surviving threads with genuine standing — the anti-biofouling application (§5.1, `biofouling/`), a redirected hypothesis at a power level the physics permits, and the cm/s micro-propulsion niche that Hansen et al. [2] demonstrated with a ducted thruster. The project's falsification posture worked as designed: the companion adversarial critique's two Fatal-risk objections (§2.1, §2.3 there) are confirmed by this version's analysis, its permanent Verdicts unchanged. The open publication of this full arc — proposal, red-team, falsification, survivors — under CC BY-SA 4.0 keeps the prior art open in both directions: no one can patent-capture the architecture, and no one need re-spend money discovering that it does not propel ships.

---

## Changes in Version 2.1 — Erratum and Addenda

Version 2.0 was re-audited between September and December 2026 by later AI models — the September re-derivation by a model of a different family from the one that produced it — with each load-bearing finding checked again by a second model. The re-audit attacked the falsification with every escape route it could construct and re-derived every stated number. No escape survived and no conclusion reverses. Two printed numbers were wrong, both conservatively — the concept fails harder than version 2.0 said — and one claim of the companion anti-biofouling note was wrong. Eleven further statements were incomplete. All are corrected in place; this section is the complete list, so that a reader of version 2.0 can see exactly what moved.

| # | Class | Version 2.0 said | Version 2.1 says | Where |
|---|---|---|---|---|
| E1 | Erratum | $U_\mathrm{max} \approx 2\,v_\mathrm{slip}$ | $U_\mathrm{max} = v_\mathrm{slip}$ (exact plate balance; lower with any other drag). Every ceiling halves: ≈4 to ≈2 cm s$^{-1}$ at the model's optimistic slip; the drive for 10 m s$^{-1}$ doubles, from ≈0.7 to ≈1.4 MV | Abstract, §4.4.4, §6, §7, D.1; README; infographic; simulation |
| E2 | Erratum | "the consistent slip is ≈40 µm s$^{-1}$"; Pe ≈ 0.12; thrust row ≈8×10$^{-4}$ N m$^{-2}$ | ≈40 µm s$^{-1}$ is an oscillation amplitude with zero mean; the net slip is ≈0.7–2 µm s$^{-1}$ ($\propto V^2$); Pe of the net transport ≈2×10$^{-3}$; thrust row ≈1.4×10$^{-5}$ N m$^{-2}$ | Abstract, §3.5, §4.1, §4.2, §4.4.4; README; infographic; simulation |
| E3 | Erratum (concept note) | micro-agitation at the model operating point is "of the right order" to disturb early biofilm | it is not: ≈0.1 Pa against reported removal stresses of 12–54 Pa; the mechanism is withdrawn | §5.1; `biofouling/` |
| A1 | Omission | α ≈ 1.8×10⁻⁴ is *the* consistent coupling | it is the seawater value; α spans ≈300× with salinity at 2 MHz | §4.1 |
| A2 | Wording | the consistent α and the two-capacitor divider "are the same physics" | they coincide in seawater at 2 MHz (ratio 0.94) and are different quantities | Abstract, §4.1 |
| A3 | Omission | the frequency lever is closed at 54 MHz | it stays closed above: α saturates at the stack's own corner, seawater has no low-loss window, the heat limit binds | §4.1 |
| A4 | Omission | electrothermal flow is not named | it is named, and closed by the same heat limit | §4.1 |
| A5 | Omission | the cost of the coating in coupling is not stated | ≈1/5 100; bare electrodes return the same mm s$^{-1}$ class | §4.1 |
| A6 | Addition | D.0 carries no target value | no self-propelled plate should exceed ≈42 µm s$^{-1}$ | D.0 |
| A7 | Omission | the ceiling has no stated domain; Hansen et al. is cited as corroborating it | the ceiling binds external slip surfaces only; Hansen's vehicle is a ducted thruster and shows the scale, not the ceiling | Abstract, §4.4.4, §7 |
| A8 | Scope | "a cm/s micro-propulsion niche" survives | it survives for sealed ducted electro-osmotic thrusters, not for the coated skin | Abstract, §6, §7 |
| A9 | Wording | the film "enforces the Faradaic-blocking condition" | at 2 MHz the frequency already does; the film protects against DC offset and idle corrosion | §1.3, §4.5 |
| A10 | Redirection | the coated, continuously driven skin is the anti-fouling design | the published tidal-water evidence is for short strong pulses in a flow, and for pulsed bare electrodes; rare pulses on bare surface strips are the untested design it suggests; the coated skin's effect is unproven; fresh water is ≈480× cheaper and the place to test | §5.1; `biofouling/` |
| A11 | Addition | — | the impedance channel is also a fouling gauge and a coating self-test; a cell sealed onto the coating sees more than the open-water field, still far below a pore threshold | §5.1; `biofouling/` |

**Untouched:** the charge-relaxation frequency and the ≈540× ratio; the conduction-limited field of ≈2 kV m$^{-1}$; α ≈ 1.8×10⁻⁴ as the seawater value at 2 MHz; the ≈0.45 N m$^{-2}$ deliverable thrust at the granted slip; the form of the conveyor-belt ceiling; the ≈0.4 % drag bound; the µN-class D.0 prediction; and every Verdict of the companion critique, whose §1.1 objection is vindicated a second time by E2. The corrected values are machine-checked in `simulations/` (`conveyor_belt_ceiling`, `induced_charge_net_slip`). A short account of how these errors arose and how they were found is in `case-study/`.

---

## Acknowledgments

This work was conceived and developed by Gábor Szabó (independent researcher). Theoretical analysis, literature survey, and manuscript preparation were conducted with AI research assistance from Google Gemini and Claude (Anthropic). The version 2.1 re-audit, its corrections and the accompanying case study were likewise prepared with later Claude models, on the author's instruction and under his release decision. No external funding was received for this work. This disclosure is released under the Creative Commons Attribution-ShareAlike 4.0 International License (CC BY-SA 4.0).

## Conflict of Interest Statement

The author declares no competing financial interests.

## Data Availability Statement

All simulation source code, unit tests, the Markdown source of this paper, the adversarial critique, the interactive infographic data package, the anti-biofouling concept note, the case study, and the frozen historical companion comparison document (superseded v1.2, `archive/comparison/`) are openly available at https://github.com/uchimata2/Project-Leviathan-RIMT (concept DOI [10.5281/zenodo.20361267](https://doi.org/10.5281/zenodo.20361267); always-latest version). The companion simulation `simulations/rimt_simulation.py` implements the three first-order models described in §4 — the authoritative source for the historical model-internal figures — together with the falsification helpers (conduction-limited field and coupling, slip amplitude and net induced-charge slip, deliverable thrust, conveyor-belt ceiling) that reproduce every corrected number of version 2.1; the audit script `source/scripts/_rimt09_audit_checks.py` in the project tree independently reproduced the version 2.0 numbers. The accompanying test suite `simulations/test_rimt_simulation.py` (66 unit tests, all passing) acts as a machine-checked specification of both the historical and the falsification results.

## Dual-Use Considerations

Earlier versions discussed dual-use considerations for a naval propulsion technology. The falsification shrinks that surface substantially: what remains is an anti-biofouling application and a cm/s micro-positioning niche of sealed ducted thrusters, which carry the conventional dual-use profile of any hull-electronics or marine-coatings innovation in the open literature. The defensive-publication rationale is unchanged — open prior art under CC BY-SA 4.0 prevents patent capture of the architecture and of the falsification analysis alike, and the published negative result itself has a mild non-proliferation property: it removes the incentive to pursue this route in secret.

## How to Cite

Please cite this work using the concept DOI (always resolves to the latest version):

```bibtex
@misc{szabo2026rimt,
  author       = {Szabó, Gábor},
  title        = {Solid-State Marine Propulsion via Resonant Ionic Momentum Transfer (RIMT):
                  Proposal and Analytical Falsification},
  year         = {2026},
  howpublished = {Zenodo},
  doi          = {10.5281/zenodo.20361267},
  url          = {https://doi.org/10.5281/zenodo.20361267},
  note         = {Concept DOI; resolves to the latest version. CC BY-SA 4.0.}
}
```

---

## References

1. Shrestha, A., Kirkinis, E., & Olvera de la Cruz, M. (2025). Universal behaviour in boundary-driven electrokinetic flows. *Journal of Fluid Mechanics*, 1010, A50. https://doi.org/10.1017/jfm.2025.288 (preprint, with original title "Universal behavior in traveling wave electroosmosis": arXiv:2401.15426, https://doi.org/10.48550/arXiv.2401.15426)

2. Hansen, T. E., Stern, A., Thuppul, A., & Diez, F. J. (2020). Scalable electro-osmotic thruster for stealthy, extreme condition underwater propulsion. *Journal of Offshore Mechanics and Arctic Engineering*, 142(1), 014503. https://doi.org/10.1115/1.4044634

3. González, A., Ramos, A., García-Sánchez, P., & Castellanos, A. (2008). Effect of the difference in ion mobilities on traveling-wave electro-osmosis. *arXiv:0803.1055*. https://doi.org/10.48550/arXiv.0803.1055

4. Hrdlička, J., Patel, N. S., & Snita, D. (2014). Traveling wave electroosmosis: the influence of electrode array geometry. *Electrophoresis*, 35(12–13), 1790–1794. https://doi.org/10.1002/elps.201300614 (PMID: 24723297)

5. Bazant, M. Z., & Squires, T. M. (2004). Induced-charge electrokinetic phenomena: theory and microfluidic applications. *Physical Review Letters*, 92(6), 066101. https://doi.org/10.1103/PhysRevLett.92.066101

6. Olesen, L. H., Bazant, M. Z., & Bruus, H. (2010). Strongly nonlinear dynamics of electrolytes in large AC voltages. *Physical Review E*, 82(1), 011501. https://doi.org/10.1103/PhysRevE.82.011501 (arXiv:0908.3501)

7. Kan, K. L. J., Cheng, K. W. E., & Zhuang, H.-C. (2023). Electric analysis of the maritime application high-frequency magnetohydrodynamic thruster. *Energies*, 16(16), 6021. https://doi.org/10.3390/en16166021

8. Bard, A. J., & Faulkner, L. R. (2001). *Electrochemical Methods: Fundamentals and Applications* (2nd ed.). Wiley. — Chapter 6 (kinetics and overpotential).

9. Schmickler, W., & Santos, E. (2010). *Interfacial Electrochemistry* (2nd ed.). Springer. — Chapter 9 (electrode kinetics).

10. Carlton, J. S. (2018). *Marine Propellers and Propulsion* (4th ed.). Butterworth-Heinemann. — Chapter 6 (propeller theories), Chapter 12 (resistance and propulsion), Chapter 14 (efficiency limits).

11. GaN Systems (2018). *GS66508T 650 V Enhancement Mode GaN Transistor* — datasheet, Rev. 180422, https://gansystems.com.

12. Bazant, M. Z., Kilic, M. S., Storey, B. D., & Ajdari, A. (2009). Towards an understanding of induced-charge electrokinetics at large applied voltages in concentrated solutions. *Advances in Colloid and Interface Science*, 152(1–2), 48–88. https://doi.org/10.1016/j.cis.2009.10.001 (arXiv:0903.4790). — Reviews the universal decay of induced-charge electro-osmotic flow with increasing salt concentration and the breakdown of dilute-solution theory above ~1 mM (cited in §4.1, §4.4.1).

13. Zhang, Y., Seghete, D., Abdulagatov, A., Gibbs, Z., Cavanagh, A., Yang, R., George, S. M., & Lee, Y.-C. (2011). Investigation of the defect density in ultra-thin Al$_2$O$_3$ films grown using atomic layer deposition. *Surface and Coatings Technology*, 205(10), 3334–3339. https://doi.org/10.1016/j.surfcoat.2010.12.001. — Reports ALD Al$_2$O$_3$ pinhole defect densities (≈10$^5$ cm$^{-2}$ at 2 nm, falling to ≈10$^2$ cm$^{-2}$ with optimised nucleation; particle-shadow-limited at larger thickness/area); basis of the §3.4 defect-density budget.

14. Zhang, Y., Bertrand, J. A., Yang, R., George, S. M., & Lee, Y. C. (2009). Electroplating to visualize defects in Al$_2$O$_3$ thin films grown using atomic layer deposition. *Thin Solid Films*, 517(11), 3269–3272. https://doi.org/10.1016/j.tsf.2008.12.052. — Decoration method establishing that pinhole defects persist in ALD oxide films and decrease with thickness (cited in §3.4).

15. Vinogradov, J., & Jackson, M. D. (2015). Zeta potential in intact natural sandstones at elevated temperatures. *Geophysical Research Letters*, 42(15), 6287–6294. https://doi.org/10.1002/2015GL064795. — Reports measured zeta potentials of oxide-bearing mineral surfaces of ≈ −9.5 mV at seawater-strength electrolyte (~0.5 M NaCl), versus the −30 mV dilute-solution values conventionally quoted; basis of the §4.1 ζ-compression caveat (F-05).

16. González, A., Ramos, A., Morgan, H., Green, N. G., & Castellanos, A. (2006). Electrothermal flows generated by alternating and rotating electric fields in microsystems. *Journal of Fluid Mechanics*, 564, 415–433. https://doi.org/10.1017/S0022112006001595. — The electrothermal mechanism named in §4.1 (added in version 2.1).

17. Ramos, A., Morgan, H., Green, N. G., González, A., & Castellanos, A. (2005). Pumping of liquids with traveling-wave electroosmosis. *Journal of Applied Physics*, 97(8), 084906. https://doi.org/10.1063/1.1873034. — Net flow of a travelling-wave array from the product of induced charge and tangential field; the form of the §4.1 net-slip term (added in version 2.1).

18. Lighthill, M. J. (1952). On the squirming motion of nearly spherical deformable bodies through liquids at very small Reynolds numbers. *Communications on Pure and Applied Mathematics*, 5(2), 109–118. https://doi.org/10.1002/cpa.3160050201. — Swimming speed of a sphere with tangential surface slip (cited in §4.4.4, version 2.1).

19. Blake, J. R. (1971). A spherical envelope approach to ciliary propulsion. *Journal of Fluid Mechanics*, 46(1), 199–208. https://doi.org/10.1017/S002211207100048X. — The two-thirds result for a slip-driven sphere in creeping flow (cited in §4.4.4, version 2.1).

---

## Appendix C — Anticipated Objections

*This whitepaper's appendices are lettered C and D for historical continuity: Appendices A and B resided in the companion comparison document, with which earlier versions shared a single continuous A→D sequence. That document is now frozen as a superseded historical artefact at `archive/comparison/RIMT-vs-conventional-comparison.md` (its propulsion premise did not survive §4.4.4); the C/D lettering is retained here so that existing citations remain valid.*

*The Q&A below is retained from the proposal-stage record. Where the falsification of this version (§4.1, §4.4.4) supersedes an answer, a bracketed v2.0 note says so; the original answers are otherwise unmodified.*

**C.1 The coupling factor α is assumed, not derived. Why should the efficiency figures be trusted?**

*The 83 % efficiency figure rests on an assumed coupling parameter α = 0.005 with no first-principles derivation, making the result circular.*

The paper acknowledges this explicitly (§4.1): α is treated as a phenomenological coupling-efficiency parameter that cannot be derived from the linearised EDL framework used here. A two-capacitor series-divider gives a lower bound of ~2 × 10⁻⁴; empirical TWEO-thrust data in the microfluidics literature [1, 3, 4] are consistent with effective values in the range α ∈ 0.001–0.05, and α = 0.005 sits near the geometric midpoint of that range. Rather than treating α as a load-bearing claim, §4.4.1 reports η explicitly as a function of α across the full literature range (η spans 52 % to 96 %); the companion simulation exposes α as a top-level input. Experimental determination of α for the proposed Ta$_2$O$_5$/seawater interface is the primary Phase-1 prototype deliverable (§6). Two disclosures sharpen this honestly and are stated as the safe (skeptical) reading: first, at the *unenhanced* two-capacitor floor (α ≈ 2 × 10⁻⁴) the same model gives η ≈ 17 %, below the propeller ceiling — so the 83 % headline requires the effective coupling to exceed the first-principles divider by roughly 25×, which has not been demonstrated for this interface; second, the empirical α range is borrowed from *dilute*-electrolyte demonstrations, whereas the induced-charge-electrokinetics literature [12] documents a universal *decay* of coupling with salt concentration that points α in 0.6 M seawater toward — or below — that floor rather than the mid-point (§4.1). Which value actually obtains is unmeasured for the dielectric-blocked geometry and is the subject of the Appendix D call for validation. *[v2.0: this objection's substance is now conceded analytically — conduction screening (§4.1) shows the divider value is the physically consistent α at 2 MHz, the ~25× enhancement has no identified mechanism, and the model-internal η figures are withdrawn as propulsion claims (§4.4.4). The bench measurement remains as null-confirmation.]*

**C.2 The 83 % efficiency figure omits upstream losses. The real system efficiency must be substantially lower.**

*Quoting tile-boundary efficiency without including DC bus and power-electronics losses gives a misleading headline figure.*

§4.3 defines the efficiency boundary explicitly: electrical power delivered to the tile input terminals against useful mechanical thrust. The DC bus and GaN PEM losses are excluded from this figure by construction, but are not ignored: §4.4 states the full battery-to-thrust chain as 0.99 × 0.97 × 0.83 ≈ 80 %, and Figure 3 (energy conversion chain comparison, §4.4) illustrates each stage. Both the 83 % tile-boundary and the 80 % full-chain figures are labelled with their respective boundaries in every location where they appear in this document. *[v2.0: both are model-internal values of the historical record; the boundary-labelling discipline stands, and the figures themselves are withdrawn as propulsion claims (§4.4.4).]*

**C.3 The analysis uses a displacement hull at 10 m/s. Does RIMT scale to planing speeds?**

*The efficiency scenario is a semi-displacement hull well below planing. Planing vessels require far higher thrust densities — does the result hold?*

§4.4 notes that a planing-mode 10 m hull at 20 knots requires a 2–5× higher thrust density, shifting the operating point on both Models 2 and 3. In the tuned Model 3, the drive voltage V is solved analytically for the demanded thrust density; at 2–5× higher demand, V increases by $\sqrt{2}$–$\sqrt{5}$ (approximately 1.4–2.2×), and the $V^2$-scaled ohmic loss increases proportionally, reducing η. Efficiency at planing-speed thrust densities has not been computed; this was an identified gap in the proposal-stage analysis. *[v2.0: the question is corrected and then mooted. Corrected — the displacement scenario itself was understated: ITTC-57 skin friction alone at 10 m/s over 30 m² is ≈3 200 N versus the stated 1 500 N total, and Fr ≈ 1.0 is the planing-transition regime, not "well below planing" (§4.4). Mooted — §4.4.4 shows the deliverable thrust is orders of magnitude below even the displacement-mode requirement, so planing applicability does not arise.]*

**C.4 RIMT efficiency collapses in freshwater or brackish estuaries. Is it viable for coastal vessels?**

*Seawater conductivity spans ~5 S/m (open ocean) to < 0.1 S/m (freshwater). The efficiency appears to fall to near zero at low salinity.*

§5.2 and Figure 5 address this quantitatively: ohmic heating scales as $P_\mathrm{ohm} \propto \sigma_\mathrm{sw}^{-1}$, so efficiency falls steeply below σ ≈ 1 S m⁻¹. At open-ocean salinity the design operates near its efficiency plateau (η ≈ 83 %); in pure freshwater (σ = 0.05 S m⁻¹) η falls to approximately 5 %. For vessels operating primarily in estuarine or freshwater environments, §5.2 proposes a thinner-dielectric variant (100 nm HfO$_2$) that increases baseline capacitance and reduces the minimum $V_\mathrm{drive}$, partially compensating the $\sigma^{-1}$ penalty. Development and simulation of salinity-adaptive control algorithms for estuarine and freshwater transit is included in the §6 future-work programme.

**C.5 A 500 nm dielectric film will degrade rapidly in service. What is the expected operational lifetime?**

*ALD Ta$_2$O$_5$ at 500 nm is extremely thin; electrochemical cycling, thermal cycling, and ocean turbulence will degrade or breach it rapidly.*

At the Model 3 drive of $V \approx 5.31$ V across 500 nm, the mean field is ~10.6 MV m⁻¹ — well below the bulk Ta$_2$O$_5$ intrinsic breakdown field (~200–400 MV m⁻¹ in the ALD literature), providing a large intrinsic safety margin against voltage-driven dielectric failure. The principal reliability risk is not intrinsic breakdown but pinhole defects from ALD process non-uniformity and propagating mechanical damage from abrasion or impact; §5.3 describes the per-tile GaN fault-detection mechanism that de-energises any affected tile within microseconds of a short-circuit event, preventing thermal damage from propagating. Long-term MTBF under continuous marine cycling is an identified open question (§6, fourth specific open question) and is the primary motivation for the bench-scale test-cell programme proposed in §6.

**C.6 Operating at 2 MHz adjacent to the GMDSS DSC distress frequency is a safety-of-life concern. How does RIMT comply with maritime radio regulations?**

*The RIMT nominal lower-band edge at 2 MHz lies immediately below the 2.187 5 MHz GMDSS MF distress frequency. Any harmonic or broadband emission could corrupt safety watch-keeping.*

§5.4 presents the RF-compatibility analysis in full. The 500 nm Ta$_2$O$_5$ dielectric constrains electrode fields to be tangential to the hull surface; tiles are not configured as radiating antenna elements, and the seawater skin depth (~15.9 cm at 2 MHz) attenuates far-field emissions rapidly with distance from the hull. The binding constraint is in-hull conducted coupling to shipboard antenna cables, not far-field radiation. Three mitigation paths are identified in §5.4: (a) Faraday-cage segregation of SSIH wiring from antenna feed runs per IEC 60945; (b) masthead or stern-rail antenna placement to maximise physical separation from the tile surface; and (c) carrier shift above 6 MHz, at the cost of reduced efficiency. The in-hull coupling attenuation required for full GMDSS compliance is an experimental open question (§6, fifth specific open question).

**C.7 Ice abrasion in high-latitude operations would rapidly ablate the dielectric. Is RIMT viable for Arctic or sub-Arctic vessels?**

*Even minor frazil ice or sea-ice contact abrasion would strip the 500 nm dielectric, progressively rendering the hull propulsion system non-functional.*

§5.3 identifies the dielectric as the most mechanically vulnerable element and describes how per-tile fault isolation responds to point-failure events. Ice abrasion, however, presents a systematic (area-wide) threat that tile-level fault isolation cannot address: sustained ice contact at hull scale would progressively deactivate large tile arrays. The baseline SSIH design is therefore not suitable for ice-class vessels without additional protective overcoatings or sacrificial ablation layers atop the dielectric — a design option not specified in the current disclosure. Mid-latitude and tropical open-ocean vessels, which represent the primary near-term application space, are not affected by this constraint; Arctic and sub-Arctic deployment is deferred to follow-on design work addressing protective-layer compatibility with the EDL coupling mechanism.

**C.8 How does RIMT interact with the ship's ballast water system, and could it affect IMO ballast water compliance?**

*Ballast water exchange near SSIH-equipped hull sections could disrupt the EDL, introduce organisms into the tile gap, or interfere with tile electronics.*

The SSIH tile array is installed on the external (wetted) hull surface; ballast water is carried in internal tanks isolated from the tile dielectric in normal operation. During overboard ballast exchange, the local turbulence near hull intake ports could briefly disrupt the EDL at adjacent tiles — a transient that the Propulsion Energy Module (PEM) controller compensates by adjusting local tile drive parameters (§3.4). The more significant interaction runs in the opposite direction: the hypothesised MHz-range bio-fouling suppression mechanism (§5.1) may reduce biotic transport on the external hull surface, potentially complementing — rather than conflicting with — IMO Ballast Water Management Convention (2004/2017) compliance programmes. This secondary benefit has not been characterised quantitatively and is noted here for completeness.

---

## Appendix D — Open Questions and Call for Validation

This record follows a falsification posture: it stated a hypothesis, attempted to break it — and, in this version, *completed* the break analytically (§4.1, §4.4.4). The companion adversarial critique (`critique/RIMT-adversarial-critique.md`) red-teamed the claims at full strength; its two Fatal-risk objections are confirmed by this version's analysis. The questions below are restated accordingly: the lead experiment is no longer a viability test but the **empirical confirmation of a predicted null**, and the remaining measurements retain value chiefly for the surviving applications. The author has no electrokinetics laboratory and continues to invite the community — electrokinetics specialists, RF/dielectric metrologists, and marine-materials experimentalists — to run them.

### D.0 The null-confirmation experiment (lead ask)

One measurement empirically confirms (or overturns) the analytical falsification. A bench-scale ionic-plate test cell — a 10 cm × 10 cm dielectric-coated interdigitated electrode array in 0.6 M NaCl, driven by a GaN evaluation board at 2 MHz — directly measures the effective coupling α and the deliverable thrust in real seawater. **The analytical prediction of this version is a null at any ordinary instrument: thrust ≪1 mN on the 0.01 m² plate** (§4.4.4; the historical 50 N m⁻² target would have produced ≈0.5 N). The instrument must therefore be a **µN-class balance** — the ±10 mN torsion balance specified in earlier versions would read the predicted result as zero. *(Added in version 2.1.)* The prediction can also be stated as a speed. With the corrected ceiling and the net slip, the best self-propelled speed of a free plate anywhere inside the film's limits is ≈42 µm s$^{-1}$, about 15 cm per hour (reached near 100 kHz and ≈190 V, the breakdown edge, at the still-water heat limit) — a concrete figure that an experiment could miss. The outcomes remain dispositive in both directions: a measured thrust at or below the mN scale confirms the conduction-screening and momentum analyses; a measured thrust orders of magnitude above it would overturn them and revive the concept — a result the author would publish with equal prominence. Earlier versions wrote that *"a measured falsification, published openly, would be a more useful contribution than this disclosure itself."* The falsification arrived analytically instead; this experiment is the cheap, decisive check on it, and it no longer carries any investment framing.

### D.1 Thrust-density / momentum reconciliation (§4.4.4; critique §2.1) — **RESOLVED (this version)**

*Question (as originally posed).* The Maxwell-stress route gave 50 N m⁻²; the Smoluchowski-velocity momentum-flux route gave order 0.1–1 N m⁻² — which is correct?
*Resolution.* The wall-jet / control-volume integral this item asked for has been carried out (§4.4.4): the momentum-flux route is correct (and was slightly generous); electro-osmosis is a velocity boundary condition, deliverable thrust is the wake momentum export, and the conveyor-belt ceiling $U_\mathrm{max} = v_\mathrm{slip}$ follows (the factor was printed as 2 in version 2.0 and is corrected in version 2.1). The D.0 measurement remains as the empirical confirmation of the resolution.

### D.2 Coupling at seawater ionic strength (§4.1; critique §2.3) — **direction and upper bound resolved; decay law still open**

*Question (as originally posed).* How suppressed is the effective α for the dielectric-blocked geometry — near the linear-divider floor, or higher?
*Resolution and residue.* Conduction screening (§4.1) now fixes the upper bound analytically: in seawater at 2 MHz the consistent α coincides with the divider value (≈1.8×10⁻⁴), independent of concentration arguments, and [12] argues the realised value sits at or below it. What remains genuinely open is the *empirical decay law* for the blocked geometry — of scientific interest, and of practical relevance to the surviving applications.
*What would settle it.* A thrust-versus-concentration sweep (1 mM → 0.6 M) on the D.0 cell.

### D.3 Ta₂O₅ dielectric loss tan δ (§4.4.3; critique §3.3)

*Question.* What is the realistic loss tangent of pinhole-free ALD Ta₂O₅ at 2–5 MHz under ~10 MV m⁻¹? Is the correct normal-field convention V/d or the V/2 differential swing (a factor of 4 in $P_\mathrm{diel}$)? How much do the sawtooth harmonics and fast-edge bandwidth add, given the tan δ(f) roll-off?
*What would settle it.* Broadband dielectric spectroscopy of a representative ALD Ta₂O₅ film, plus calorimetry of a driven test tile.

### D.4 Hull-scale ALD defect density (§3.4; critique §3.1)

*Question.* What is the areal pinhole density of a marine-grade 500 nm Ta₂O₅ film on a large-area flexible substrate, and does a single pinhole *de-rate* or *condemn* a 900 cm² tile? The §3.4 budget shows the manufacturing-yield requirement may sit orders of magnitude beyond what large-area ALD currently reports.
*What would settle it.* Defect-decoration mapping [13, 14] of a representative large-area film, plus driven-immersion testing of deliberately-defected tiles to determine whether the fault mode is local de-rating or whole-tile loss.

### How to contribute

This work is released under CC BY-SA 4.0 specifically to enable independent replication, extension, and refutation. Contributions, replication attempts, and critiques are welcomed through the project repository (https://github.com/uchimata2/Project-Leviathan-RIMT — issues and pull requests) and may be incorporated, with attribution, into superseding versions of this record (the Zenodo concept DOI always resolves to the latest version). **Negative results are explicitly in scope and will be published as such** — this version *is* one; resolving any of the questions above with data is what would advance this record from an analytically falsified hypothesis to an empirically confirmed (or, should the measurements surprise, overturned) one.

---

*Technical Disclosure published under CC BY-SA 4.0 · DOI: [10.5281/zenodo.20361267](https://doi.org/10.5281/zenodo.20361267) · Project Leviathan*
