# RIMT Infographic — Data Package (Explainer Companion)

**Purpose.** Canonical, machine-readable data feed for the interactive infographic (`RIMT-infographic.html`). Framing is a **factual companion explainer** (not a verdict piece): present the technology, its physics, its engineering, and what the analysis concluded — honestly, nothing hidden.

**Source of truth.** The fenced `json` block in §3 below is consumed by [`build_infographic.py`](build_infographic.py), which validates it (no bare HISTORICAL value, `U_max == v_slip` on every ceiling point, all evidence tiers present) and injects it into [`template.html`](template.html) → the single-file HTML. Every number is registry-governed ([[project-rimt-data-sync-registry]]): **LIVE** values quotable bare; **HISTORICAL** values shown only with their status tag.

## 1. Status legend
`live` = first-principles falsification result (quotable). `historical` = v1.2 model-internal value, **withdrawn** (never bare — always wrapped). `durable` = version-independent physics/design fact. `external` = literature/regulation. `hypothesised` = surviving-application claim awaiting its gating experiment.

## 2. Regeneration
1. Edit a number? Change it in the JSON below (and in lockstep across the registry's other live locations).
2. Run `python build_infographic.py`. It validates + writes `RIMT-infographic.html`.
3. Run `python ../../source/scripts/validate_all.py`.

## 3. Canonical machine-readable data

```json
{
  "schema_version": "4.0",
  "doc_meta": {
    "title": "RIMT — An Illustrated Companion",
    "subtitle": "How a whole-hull solid-state marine engine was supposed to work — the physics, the engineering, and what the analysis concluded.",
    "author": "Gábor Szabó",
    "license": "CC BY-SA 4.0 International",
    "doi_id": "10.5281/zenodo.20361267",
    "framing_mode": "explainer_companion",
    "note": "Companion to the whitepaper (v2.1). Neutral, factual; the falsification is one honest conclusion among the physics, not the headline. v2.1 corrects two numbers of v2.0: the speed ceiling (U_max = v_slip, not 2·v_slip) and the slip (a net ≈ 0.7 µm/s; the ≈ 40 µm/s was an oscillation amplitude)."
  },
  "evidence_tiers": [
    {"id": "live",        "label": "Derived result",     "short": "live",     "colour": "#2BA89B", "meaning": "First-principles analytical result; reproducible from textbook physics, machine-checked in the repo."},
    {"id": "historical",  "label": "v1.2 model (withdrawn)", "short": "hist", "colour": "#D9745F", "meaning": "A v1.2 model-internal value, withdrawn as a claim; shown only as the record."},
    {"id": "durable",     "label": "Design / physics",   "short": "fact",     "colour": "#7C92A3", "meaning": "Version-independent property of the design or of the physics."},
    {"id": "external",    "label": "Literature",         "short": "ext",      "colour": "#7E8C97", "meaning": "From the literature or regulation, not from RIMT."},
    {"id": "hypothesised","label": "Hypothesised",       "short": "hyp",      "colour": "#E3A24E", "meaning": "A surviving-application claim still awaiting its gating experiment."}
  ],
  "scale_rail": [
    {"id": "ship", "label": "Ship", "unit": "10 m"},
    {"id": "tile", "label": "Tile", "unit": "30 cm"},
    {"id": "micro", "label": "Lattice", "unit": "30 µm"},
    {"id": "nano", "label": "Coating", "unit": "500 nm"},
    {"id": "ion", "label": "Double layer", "unit": "0.4 nm"}
  ],
  "values": {
    "prop_ceiling":  {"display": "70–72 %",        "tier": "external",   "note": "Empirical propulsive-efficiency ceiling of screw propellers (large vessels, ideal)", "src": "WP §1.1"},
    "yamato_speed":  {"display": "6.6 kn",          "tier": "external",   "note": "Yamato-1 MHD demonstrator sea-trial speed (Kobe, 1992; 8 kn design)", "src": "WP §1.2 [7]"},
    "latent_heat":   {"display": "2,257 kJ/kg",     "tier": "external",   "note": "Latent heat of water — why phase-change vapour-jet propulsion is non-viable", "src": "WP §1.2"},
    "debye":         {"display": "0.39 nm",         "tier": "durable",    "note": "Debye screening length at 0.6 M NaCl, 20 °C — the thickness of the mobile ion sheath", "src": "WP §1.3"},
    "carrier":       {"display": "2 MHz",           "tier": "durable",    "note": "Carrier frequency (engineered window 2–5 MHz)", "src": "WP §3.3"},
    "period":        {"display": "500 ns",          "tier": "durable",    "note": "Drive period", "src": "WP §3.5"},
    "sawtooth":      {"display": "100 ns : 400 ns", "tier": "durable",    "note": "Sawtooth rise:fall ratio (1:4) — the asymmetry that creates net drift", "src": "WP §3.3"},
    "kfactor":       {"display": "2.5",             "tier": "durable",    "note": "RMS form factor K of the 1:4 sawtooth", "src": "WP §4.3"},
    "wavespeed":     {"display": "60 m/s",          "tier": "durable",    "note": "Travelling-wave propagation speed f_c·λ", "src": "WP §3.3"},
    "coat":          {"display": "500 nm",          "tier": "durable",    "note": "Ta₂O₅ dielectric overcoat, deposited by ALD — the Faradaic blocker", "src": "WP §3.2"},
    "eps_coat":      {"display": "20–25",           "tier": "durable",    "note": "Ta₂O₅ relative permittivity", "src": "WP §3.2"},
    "eps_water":     {"display": "80",              "tier": "durable",    "note": "Seawater relative permittivity", "src": "WP §4.1"},
    "sigma_sw":      {"display": "≈ 4.8 S/m",       "tier": "durable",    "note": "Open-ocean seawater conductivity", "src": "WP §5.2"},
    "diffusivity":   {"display": "1.61×10⁻⁹ m²/s",  "tier": "durable",    "note": "NaCl mutual diffusivity (25 °C)", "src": "WP §4.2"},
    "molarity":      {"display": "0.6 M",           "tier": "durable",    "note": "Operating NaCl molarity (seawater)", "src": "WP §1.3"},
    "finger_w":      {"display": "10 µm",           "tier": "durable",    "note": "Electrode finger width", "src": "WP §3.1"},
    "gap_g":         {"display": "5 µm",            "tier": "durable",    "note": "Inter-electrode gap (Model 3)", "src": "WP §3.1"},
    "wavelength":    {"display": "30 µm",           "tier": "durable",    "note": "Potential-pattern wavelength λ = 2(w+g)", "src": "WP §3.1"},
    "tile":          {"display": "30 × 30 cm",      "tier": "durable",    "note": "Active tile size; independently driven and fault-isolated", "src": "WP §3.4"},
    "water_split":   {"display": "1.23 V",          "tier": "durable",    "note": "Thermodynamic water-splitting threshold the dielectric keeps the EDL below", "src": "WP §1.3"},
    "vdl":           {"display": "≈ 1.0 mV",        "tier": "historical", "note": "EDL transient potential at the 5.31 V drive — ~1,200× below electrolysis (v1.2 model figure)", "src": "WP §1.3"},
    "drive_v":       {"display": "5.31 V",          "tier": "historical", "note": "Model 3 tuned drive voltage (v1.2 model figure, withdrawn)", "src": "WP §4.4"},
    "relax_freq":    {"display": "≈ 1.08 GHz",      "tier": "live",       "note": "Charge-relaxation frequency of seawater — above the 2 MHz carrier, so the liquid acts as a conductor", "src": "WP §4.1"},
    "screen_ratio":  {"display": "540×",            "tier": "live",       "note": "Conduction exceeds displacement by this factor at 2 MHz — the field is screened away", "src": "WP §4.1"},
    "efield_live":   {"display": "≈ 2.0 kV/m",      "tier": "live",       "note": "Conduction-limited tangential field E∥ = j/σ (~10 mV across the 5 µm gap)", "src": "WP §4.1"},
    "efield_hist":   {"display": "1.06 MV/m",       "tier": "historical", "note": "Electrostatic field estimate V/g (v1.2) — not sustainable in a conductor", "src": "WP §4.1"},
    "alpha_live":    {"display": "≈ 1.8×10⁻⁴",      "tier": "live",       "note": "Physically consistent EDL coupling — numerically the two-capacitor divider", "src": "WP §4.1"},
    "alpha_hist":    {"display": "0.005",           "tier": "historical", "note": "Assumed coupling (v1.2 Model 3) — ~27× above the consistent value", "src": "WP §4.4"},
    "slip_live":     {"display": "≈ 0.7 µm/s",      "tier": "live",       "note": "Net (time-averaged) electro-osmotic slip at the screened field. v2.0 printed ≈ 40 µm/s, which is the amplitude of a back-and-forth oscillation whose average is zero behind the blocking coating (corrected in v2.1)", "src": "WP §4.1"},
    "slip_hist":     {"display": "≈ 21 mm/s",       "tier": "historical", "note": "Unscreened EO slip (v1.2 working value)", "src": "WP §4.1"},
    "pe_live":       {"display": "≈ 0.002",         "tier": "live",       "note": "Interfacial Péclet number of the net transport — far below 1, so diffusion dominates (0.12 at the oscillation amplitude, the v2.0 figure)", "src": "WP §4.2"},
    "pe_hist":       {"display": "≈ 65",            "tier": "historical", "note": "Péclet from the unscreened slip (v1.2) — claimed deterministic control", "src": "WP §4.2"},
    "eta_hist":      {"display": "≈ 83 %",          "tier": "historical", "note": "Tile-boundary efficiency (v1.2 Model 3) — withdrawn as a propulsion claim", "src": "WP §4.4"},
    "thrust_target": {"display": "50 N/m²",         "tier": "historical", "note": "v1.2 thrust-density design target — withdrawn", "src": "WP §4.4.4"},
    "thrust_deliv":  {"display": "≈ 0.45 N/m²",     "tier": "live",       "note": "Deliverable thrust = wake momentum export, even granting the model's own optimistic slip", "src": "WP §4.4.4"},
    "umax":          {"display": "U_max = v_slip",  "tier": "live",       "note": "The conveyor-belt speed ceiling for an external slip surface — independent of hull area or friction (v2.0 printed 2·v_slip; corrected in v2.1)", "src": "WP §4.4.4"},
    "hansen":        {"display": "2.2 cm/s",        "tier": "external",   "note": "Top speed of the only electro-osmotically propelled vehicle in the literature (Hansen et al., 5 kg UUV) — a ducted thruster, not a slip hull, so it shows the scale but does not test the ceiling", "src": "WP ref [2]"},
    "volt_design":   {"display": "≈ 1.4 MV",        "tier": "live",       "note": "Drive that reaching 10 m/s would require — ~7,000–9,000× the film's breakdown voltage", "src": "WP §4.4.4"},
    "freq54":        {"display": "≈ 54 MHz",        "tier": "live",       "note": "Carrier needed to recover the assumed coupling — where ohmic loss reaches ≈68 kW/m²; the coupling itself stops growing near half a gigahertz", "src": "WP §4.1"},
    "drag_bound":    {"display": "≈ 0.4 %",         "tier": "live",       "note": "Bound on the hoped-for skin-friction relief — same expression as the thrust", "src": "WP §4.4.4"},
    "fouling_cost":  {"display": "$30 B/yr",        "tier": "external",   "note": "Industry fuel cost of marine biofouling", "src": "WP §5.1"},
    "fouling_fuel":  {"display": "up to 40 %",      "tier": "external",   "note": "Per-vessel fuel penalty from heavy fouling", "src": "WP §5.1"},
    "skin_depth":    {"display": "≈ 15.9 cm",       "tier": "durable",    "note": "EM skin depth in seawater at 2 MHz — field attenuates by 1/e over this distance", "src": "WP §5.4"},
    "gmdss":         {"display": "2.1875 MHz",      "tier": "external",   "note": "GMDSS DSC maritime distress frequency just above the carrier's lower edge — the binding RF-compatibility constraint", "src": "WP §5.4"},
    "bench_null":    {"display": "≪ 1 mN",          "tier": "live",       "note": "Predicted thrust on the 0.01 m² bench plate — needs a µN-class balance to confirm the null", "src": "WP Appendix D.0"},
    "tests":         {"display": "66",              "tier": "durable",    "note": "Unit tests in the companion simulation, all passing (incl. falsification checks)", "src": "simulations/"},
    "objections":    {"display": "14",              "tier": "durable",    "note": "Objections in the published adversarial critique (2 Fatal-risk, both later confirmed)", "src": "critique/"},
    "trl":           {"display": "2",               "tier": "durable",    "note": "Technology readiness level (concept / analytical)", "src": "WP"}
  },
  "chapters": [
    {"id": "hero",      "n": 0, "scale": "ship",  "eyebrow": "Project Leviathan — an illustrated companion", "title": "A ship's hull, turned into an engine.",
     "lead_public": "RIMT was a proposal to turn a vessel's entire wetted hull into a silent, solid-state propulsor — no propeller, no moving parts, just an electric wave nudging the salt ions of seawater. This page is a guided tour of how it was meant to work, what it is made of, what the physics says — and what the analysis concluded.",
     "lead_technical": "Resonant Ionic Momentum Transfer: an MHz asymmetric travelling-wave potential over a dielectric-blocked interdigitated micro-electrode lattice, driving the seawater Electrical Double Layer by electro-osmosis. A guided companion to the v2.1 whitepaper — mechanism, hardware, governing equations, and the two first-order results that close the ship-scale case."},
    {"id": "problem",   "n": 1, "scale": "ship",  "eyebrow": "Chapter 1", "title": "The ceiling it reached for",
     "lead_public": "For nearly two centuries ships have been pushed by spinning propellers. They are good — but they hit a wall, and they are loud. RIMT asked: what if the whole hull could push instead, with nothing moving at all?",
     "lead_technical": "Screw propellers plateau near 70–72 % propulsive efficiency, bounded by cavitation, tip-vortex shedding, and the Froude momentum penalty — and they radiate ecologically costly low-frequency noise. Prior solid-state alternatives (phase-change, MHD) carry prohibitive energy or infrastructure penalties."},
    {"id": "mechanism", "n": 2, "scale": "ion",   "eyebrow": "Chapter 2", "title": "The ion ratchet",
     "lead_public": "Seawater carries a thin skin of charged ions against any surface. RIMT's idea: run an electric wave along the hull that is steeper on one side than the other, so each cycle nudges those ions forward a little more than back. Summed over a whole hull, that drift was meant to be thrust.",
     "lead_technical": "An asymmetric sawtooth travelling-wave potential displaces the Electrical Double Layer each cycle; the waveform asymmetry biases the net ion drift (electro-osmotic ratcheting, Smoluchowski coupling). 'Resonant' denotes frequency-matched ratcheting — not a high-Q resonance."},
    {"id": "machine",   "n": 3, "scale": "nano",  "eyebrow": "Chapter 3", "title": "The machine, layer by layer",
     "lead_public": "The hardware is a lattice of microscopic electrodes under a glass-like coating, switched millions of times a second by efficient power chips, and tiled across the hull so a single fault just switches off one tile.",
     "lead_technical": "An interdigitated electrode lattice (w = 10 µm, g = 5 µm, λ = 30 µm) under a 500 nm Ta₂O₅ ALD dielectric, driven by GaN power electronics at 2 MHz, organised into independently controlled, fault-isolated 30 cm tiles."},
    {"id": "physics",   "n": 4, "scale": "micro", "eyebrow": "Chapter 4", "title": "What the physics says",
     "lead_public": "The whole design reduces to a handful of clean equations. They let you turn knobs — frequency, coupling, waveform — and watch where the energy goes. One number, the coupling α, turns out to rule them all.",
     "lead_technical": "The tuned tile model reduces to five closed forms exposing every lever scaling: ohmic, dielectric and viscous losses each scale as 1/α, and waveform asymmetry costs K². Smoluchowski slip and the boundary Péclet number set the transport picture."},
    {"id": "analysis",  "n": 5, "scale": "ion",   "eyebrow": "Chapter 5", "title": "What the analysis found",
     "lead_public": "Two independent checks — one from electricity, one from fluid motion — each close the ship-scale case. First, salt water screens the driving field away. Second, even if it didn't, a slip-surface engine behaves like a conveyor belt the hull can't outrun.",
     "lead_technical": "Two first-order results: (1) conduction screening fixes the coupling at α ≈ 1.8×10⁻⁴, numerically the two-capacitor divider in seawater; (2) a control-volume momentum balance caps deliverable thrust at the wake export and yields U_max = v_slip for an external slip surface, independent of hull area."},
    {"id": "ocean",     "n": 6, "scale": "tile",  "eyebrow": "Chapter 6", "title": "In the real ocean",
     "lead_public": "Salinity shifts from ocean to river, hardware gets fouled and damaged, and a hull-sized radio transmitter has neighbours. The design has answers for each — and one of them is where the hardware still earns its keep.",
     "lead_technical": "Performance tracks conductivity (ohmic loss ∝ σ⁻¹); tile fault-isolation contains dielectric breaches in microseconds; the 2–5 MHz carrier must be reconciled with GMDSS/SOLAS RF watch-keeping; and the same hardware is over-specified for anti-biofouling."},
    {"id": "survives",  "n": 7, "scale": "ship",  "eyebrow": "Chapter 7", "title": "What survives, and how to read this",
     "lead_public": "The propulsion claim did not survive the analysis. But the work was not wasted: a real anti-fouling application, a genuine micro-propulsion niche, a portable physics theorem, and a way of doing speculative engineering in the open all remain.",
     "lead_technical": "RIMT cannot propel a surface vessel at design speeds. What survives: the anti-biofouling application (a hypothesis, redirected in v2.1), the cm/s micro-propulsion niche of sealed electro-osmotic thrusters, the conveyor-belt screening theorem, the closed-form loss algebra, and the propose → red-team → falsify → publish methodology."}
  ],
  "interactions": {
    "ratchet": {"lambda_px": 160, "wave_speed": 60, "default_asym": 0.2, "n_ions": 42},
    "stack": [
      {"label": "Electrode metal", "nm": 2000, "viz": 0.22, "tier": "durable", "colour": "#9aa7b2"},
      {"label": "Ta₂O₅ dielectric coating", "nm": 500, "viz": 0.20, "tier": "durable", "colour": "#bcae8e", "ref": "coat"},
      {"label": "Electrical Double Layer", "nm": 0.39, "viz": 0.14, "tier": "durable", "colour": "#86CFC6", "ref": "debye"},
      {"label": "Bulk seawater", "nm": 100000, "viz": 0.44, "tier": "durable", "colour": "#bfd8e6"}
    ],
    "lever": {
      "defaults": {"f": 2.0e6, "alpha": 0.005, "r": 0.2, "d": 5.0e-7, "V": 5.31},
      "constants": {"eps0": 8.854e-12, "eps_r": 80, "g": 5.0e-6, "sigma_sw": 4.8, "tan_d": 0.01, "F": 50, "v_slip": 0.2},
      "ranges": {"f": [1.0e6, 6.0e7], "alpha": [1.5e-4, 0.05], "r": [0.05, 0.5], "d": [1.0e-7, 1.0e-6], "V": [1, 250]}
    },
    "cascade": [
      {"label": "Tangential field E∥", "hist": 1.06e6, "live": 2.0e3, "unit": "V/m", "factor": "÷ 530", "hist_ref": "efield_hist", "live_ref": "efield_live"},
      {"label": "Electro-osmotic slip (net)", "hist": 0.021, "live": 6.7e-7, "unit": "m/s", "factor": "÷ 31 000", "hist_ref": "slip_hist", "live_ref": "slip_live"},
      {"label": "Péclet number (net)", "hist": 65, "live": 0.002, "unit": "", "factor": "÷ 31 000", "hist_ref": "pe_hist", "live_ref": "pe_live"},
      {"label": "Coupling α", "hist": 0.005, "live": 1.8e-4, "unit": "", "factor": "÷ 27", "hist_ref": "alpha_hist", "live_ref": "alpha_live"}
    ],
    "ceiling": {
      "theorem_factor": 1,
      "design_speed": 10,
      "points": [
        {"name": "RIMT — net slip at the screened field", "v_slip": 6.7e-7, "u": 6.7e-7, "label": "≈ 0.7 µm/s", "tier": "live"},
        {"name": "RIMT — the model's optimistic slip", "v_slip": 0.021, "u": 0.021, "label": "≈ 2 cm/s", "tier": "live"},
        {"name": "What 10 m/s would require", "v_slip": 10, "u": 10, "label": "≈ 1.4 MV drive", "tier": "historical"}
      ],
      "references": [
        {"name": "Hansen et al. 5 kg UUV — a ducted thruster, shown for scale only", "u": 0.022, "label": "Hansen ducted thruster, 2.2 cm/s — scale only", "tier": "external"}
      ]
    },
    "thrust_rows": [
      {"label": "v1.2 design target (withdrawn)", "n_m2": 50, "display": "50 N/m²", "tier": "historical"},
      {"label": "Underway, model's optimistic slip", "n_m2": 0.45, "display": "≈ 0.45 N/m²", "tier": "live"},
      {"label": "Underway, net slip at the screened field", "n_m2": 0.000014, "display": "≈ 1.4×10⁻⁵ N/m²", "tier": "live"},
      {"label": "Bollard pull, still water", "n_m2": 0.0005, "display": "≈ 5×10⁻⁴ N/m²", "tier": "live"}
    ],
    "skindepth": [
      {"f": 1, "d": 22.5}, {"f": 2, "d": 15.9}, {"f": 3, "d": 13.0}, {"f": 5, "d": 10.1}, {"f": 10, "d": 7.1}
    ],
    "escape": [
      {"lever": "Frequency", "text": "Raising the carrier recovers the assumed coupling only at ~54 MHz — where the model's own ohmic loss reaches ≈68 kW/m². Ohmic loss grows as f². Higher still, the coupling stops growing at the coated stack's own corner near half a gigahertz, seawater offers no low-loss window on the way, and the heat to be shed reaches megawatts per square metre.", "ref": "freq54"},
      {"lever": "Waveform", "text": "A sharper sawtooth biases the drift a little more, but the asymmetry costs K² in every loss channel — a few ×, nowhere near the ~110× the thrust gap needs.", "ref": null},
      {"lever": "Electrode pitch", "text": "Tighter electrodes raise the local field, but the deliverable thrust is set by wake momentum export, not the local field — the conveyor-belt bound is unmoved.", "ref": null},
      {"lever": "Dielectric", "text": "A thinner or higher-permittivity coat lifts the coupling marginally, but the film's breakdown voltage caps how hard the interface can be driven.", "ref": null},
      {"lever": "Drive voltage", "text": "Reaching the 10 m/s design speed needs the belt itself at 10 m/s — a ≈1.4 MV drive, thousands of times the coating's breakdown voltage.", "ref": "volt_design"},
      {"lever": "Another mechanism", "text": "Electrothermal flow — the effect that dominates AC electrokinetics in salty water — acts here too. At a travelling-wave lattice it pumps only through a lagging term: negligible at the operating point, and held down by the same heat limit at every frequency.", "ref": null},
      {"lever": "Remove the coating", "text": "Bare electrodes couple hundreds to thousands of times better, but must stay inside the water-splitting window — about a tenth of a volt in practice — which returns the same millimetre-per-second class, and gives up the electrolysis block.", "ref": null}
    ],
    "survivors": [
      {"icon": "shield", "title": "Anti-biofouling hull skin", "tier": "hypothesised", "text": "Fouling prevention is a W/m² duty, not the kW/m² propulsion needed, and biofouling costs shipping ~$30 B/yr. The 2026 review redirected the idea: the published tidal-water evidence for electrical anti-fouling is for short, strong pulses in a cooling-water flow, which this coated skin cannot pass; rare pulses on bare surface strips are the untested design it suggests, and the coated skin's own effect is unproven. The gating test is a fouling assay, cheapest in fresh water."},
      {"icon": "wave", "title": "cm/s micro-propulsion niche", "tier": "external", "text": "Electro-osmotic propulsion is real at centimetres per second — Hansen et al.'s 5 kg UUV (2.2 cm/s) is the existence proof. The niche belongs to sealed, ducted electro-osmotic thrusters like his, not to a coated hull skin: hovering and station-keeping of small neutrally-buoyant platforms in still water."},
      {"icon": "belt", "title": "The conveyor-belt theorem", "tier": "live", "text": "U_max = v_slip, independent of hull area and friction — a two-line screening rule for any external slip-surface propulsor, before any money is spent. (v2.0 printed 2·v_slip; corrected in v2.1.)"},
      {"icon": "formula", "title": "The closed-form loss algebra", "tier": "live", "text": "The tile model reduces to five hand-reproducible closed forms that expose every lever scaling at a glance; both historical and falsification numbers are machine-checked by 66 unit tests."},
      {"icon": "cycle", "title": "The methodology", "tier": "durable", "text": "Propose → red-team in public → resolve analytically → publish the negative. Zero hardware cost, nothing retracted silently, every version permanently citable. Offered as a template."}
    ]
  },
  "links": {
    "whitepaper": "https://github.com/uchimata2/Project-Leviathan-RIMT/blob/main/whitepaper/RIMT-whitepaper.pdf",
    "critique": "https://github.com/uchimata2/Project-Leviathan-RIMT/blob/main/critique/RIMT-adversarial-critique.pdf",
    "github": "https://github.com/uchimata2/Project-Leviathan-RIMT",
    "doi": "https://doi.org/10.5281/zenodo.20361267"
  }
}
```

---

*Supporting material for the RIMT record · CC BY-SA 4.0 · Project Leviathan · DOI [10.5281/zenodo.20361267](https://doi.org/10.5281/zenodo.20361267)*
