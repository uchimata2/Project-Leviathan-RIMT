# RIMT Active Anti-Biofouling Hull Skin — Concept Note (B-01)

**The surviving application of the RIMT hardware stack — reviewed and redirected in version 2.1**<br>
**Author:** Gábor Szabó<br>
**Date:** 2026-12-30 (first issued 2026-06-23)<br>
**Status:** Concept note — *hypothesised application, not a validated result*<br>
**Companion to:** [RIMT Whitepaper v2.1 — *Proposal and Analytical Falsification*](../whitepaper/RIMT-whitepaper.md) (§5.1, §6)<br>
**License:** CC BY-SA 4.0 International<br>
**DOI:** [10.5281/zenodo.20361267](https://doi.org/10.5281/zenodo.20361267) (concept, always-latest)

---

> **Version 2.1 — what changed (2026-12-30).** A post-publication review tested each part of this note. One claim was wrong and is withdrawn: the micro-agitation mechanism does nothing at the model operating point (§3). The field mechanism stands only as an unproven hypothesis, and one sentence about its evidence overstated the sources (§3). The review also found that the published evidence for electrical anti-fouling in marine water belongs to a different operating mode — short, strong pulses in a tidal cooling-water flow, and pulsed bare electrodes — which the insulating film cannot deliver (§7). Three additions are positive: fresh-water operation is far cheaper and safer (§6), and the same hardware can watch its own fouling and test its own coating (§5). The gating experiment is redesigned accordingly (§9). One reference of the first issue carried a wrong author name and is corrected.

## Summary

The RIMT propulsion concept was falsified analytically (whitepaper §4.1, §4.4.4): at the 2 MHz carrier seawater is a conductor, so the driving field is screened to ≈ 2 kV/m and the physically consistent electrokinetic coupling is α ≈ 1.8×10⁻⁴; and even granting the model's own optimistic slip, electro-osmosis delivers only wake-export thrust (≈ 0.45 N·m⁻²) under a hull-area-independent speed ceiling U_max = v_slip of centimetres per second at best. **Propulsion at ship scale is closed.**

This note records what is *not* closed. The first issue proposed that the same engineered hardware — a dielectric-coated micro-electrode lattice driven at MHz frequencies — could **actively suppress the early stages of marine bio-fouling on the hull surface.** This application is designated **B-01** in the falsification audit. It does not depend on deliverable thrust, and the two arguments that falsified propulsion do not bear on it. After the version 2.1 review it remains a hypothesis, but a redirected one: the coated, continuously driven skin has no demonstrated effect on a marine fouling community, while the published tidal-water evidence — short, strong pulses in a cooling-water flow — suggests a simpler design: bare strips, pulsed rarely. That design is itself untested. The hypothesis has a clearly defined, low-cost gating experiment.

## 1. The problem worth solving

Marine bio-fouling — the sequential colonisation of any submerged surface by dissolved organic conditioning films, then primary bacterial biofilm, then diatoms, then macro-foulers (barnacles, mussels) — is one of the largest avoidable energy costs in shipping. Fouling increases hull drag and imposes industry fuel costs of order **$30 billion per year**, with **up to 40 %** per-vessel fuel penalties on heavily fouled hulls. Conventional mitigations are biocidal coatings (with their own environmental and regulatory cost) and periodic mechanical cleaning or drydocking. An **active, solid-state, biocide-free surface that suppresses fouling** is therefore a target of independent commercial value — even with no propulsion claim attached.

## 2. The proposition (B-01)

Operate the RIMT tile hardware **not as a propulsor but as an active anti-fouling surface.** In the first issue the electrode lattice and its driver remained as designed and only the operating objective changed. Version 2.1 keeps the objective and questions the design: §3 reviews the two mechanisms the first issue relied on, and §7 states the design the evidence supports better.

## 3. Mechanism — as proposed, and as reviewed

The first issue named two effects.

1. **MHz AC-field interference with adhesion — an unproven hypothesis.** Alternating electric fields are reported to affect bacteria at surfaces [1]. The two primary studies closest to this device are laboratory studies in growth medium. Giladi *et al.* [2] applied fields through *insulated* electrodes and measured inhibition of the **growth** of *Staphylococcus aureus* and *Pseudomonas aeruginosa*, dependent on amplitude and frequency, with a maximum at 10 MHz. Kunlasubpreedee *et al.* [3] applied 20 MHz at ≈ 3 V/cm and found fewer adhered cells of *Escherichia coli* and *P. aeruginosa*, but no reduction of biofilm biomass. *(Corrected in version 2.1: the first issue wrote that a 10 MHz field "reduced S. aureus biofilm to below 60 % of controls"; the primary source measured growth, not biofilm.)* The field class of these studies, 0.5–20 V/cm, is what the lattice produces within a few micrometres of its coating at the v1.2 model drive, so the hypothesis is not excluded. It is also not supported for the case that matters: no study found tests such fields on a marine or fresh-water fouling community.

   *A cell on the coating sees more than the open-water field (added in version 2.1).* The coating is the dominant impedance, so the lattice acts as a stiff source of displacement current. A cell membrane sealed flat onto the coating, with only a thin water film beneath it, must carry or divert that current — the physics of the cell–chip junction [11, 12]. A perfectly sealed membrane takes about 1.7 % of the drive voltage: tens of millivolts at the model drive, against a few millivolts for the same cell in open water. That is still far below the ≈ 1 V needed to open membrane pores, which would take bursts of 75–95 V; it holds only for wall-less cells over a water film thinner than ≈ 100 nm; and bacteria are too small to be sealed at all. Capacitive electroporation of adherent cells through a thin oxide is established in cell biology [13]; as an anti-fouling mechanism it is unlikely to matter, because most settlers present shell, cuticle or adhesive rather than bare membrane.

2. **Interfacial micro-agitation — withdrawn.** The first issue stated that, at the conduction-screened operating point, the shear of the electro-osmotic slip "is of the right order to disturb the quiescent near-wall micro-environment that early biofilm formation requires". **It is not.** The slip is an oscillation with zero mean (whitepaper §4.1, version 2.1). At 2 MHz it shears a Stokes layer ≈ 0.4 µm thick at ≈ 0.1 Pa, while removal of adhered bacteria is reported to need 12–54 Pa [4], and shear below ≈ 3.5 Pa can even *lengthen* the residence of *P. aeruginosa* on a surface [5]. Per cycle the fluid moves about 3 pm, against ≈ 0.6 nm of Brownian motion; the drag on a cell is below 1 pN, against measured adhesion forces of 0.5–50 nN [6, 7]. At the film's breakdown edge the stress reaches only ≈ 4 Pa, at a heat load of order 100 kW·m⁻². The mechanism does nothing at the model operating point; at the breakdown edge only a marginal effect on singly-bonded cells remains, which is not an agitation.

## 4. Why B-01 survived the falsification, and what the review found

The two first-order arguments that closed the propulsion case do not touch B-01, because it makes no thrust or speed claim. The version 2.1 review asked the next question: does anything in the hardware act on a fouling organism?

| Question | Finding |
|---|---|
| Does conduction screening or the speed ceiling bear on B-01? | No. B-01 needs no deliverable momentum. |
| Does the oscillating slip disturb early biofilm? (mechanism 2) | **No — withdrawn.** ≈ 0.1 Pa against 12–54 Pa. |
| Does the MHz field interfere with adhesion? (mechanism 1) | **Unproven.** The field class matches laboratory growth-inhibition studies; no test on a fouling community exists. |
| Is there marine evidence for any electrical anti-fouling? | **Yes, for a different mode:** strong pulses in tidal water; pulsed bare electrodes also cut larval settlement in tests (§7). The coated lattice cannot deliver either. |
| What does the coated hardware do well? | On paper, it senses: early fouling, coating breaches, water conductivity (§5). Not measured. |

The **power scale** argument of the first issue stands: anti-fouling is a W·m⁻²-class duty or below, not the kW·m⁻² that propulsion needed.

## 5. What the existing hardware gives

- **Interdigitated electrode lattice** (finger width 10 µm, gap 5 µm, pattern wavelength 30 µm) — its field reaches only a few micrometres into the water. That is the scale of an early biofilm, not of a larva.
- **500 nm Ta₂O₅ ALD dielectric** — chloride-stable, and a block against direct current, idle corrosion and galvanic attack. *(Reworded in version 2.1.)* At the 2 MHz carrier the film is not what keeps the interface below the electrolysis threshold: the frequency does that, with or without the film (whitepaper §1.3).
- **GaN MHz drive** and **tile fault isolation** (30 cm × 30 cm tiles, per-tile de-energisation).
- **Conductivity-set drive** (real-time impedance sensing) — the operating point must follow the water's conductivity, from open ocean through estuary to fresh water (§6).
- **A fouling gauge and a self-test, from the same impedance channel** *(added in version 2.1)*. Read at two frequencies, with a thermistor in the tile, the channel separates the coating's own loss from the water's conductance. Because the field reach matches the early-biofilm scale, a film of about one micrometre changes the water term by of order ten percent, against a resolution of a few tenths of a percent; the detection threshold is of order ten nanometres (5–50 nm), and neighbouring tiles serve as each other's reference. The same channel detects a coating breach: a corroding pinhole shows at low frequency, or as any direct-current leak, at of order 10⁻⁹ of the tile area. Conductivity itself reads to about one percent while the tile is clean and several percent once it is fouled — enough to set the drive, not an oceanographic instrument. *(Scoping figures for a lattice of 10–20 µm pitch; they scale with the pitch.)* This sensing function is the best-supported use of the coated hardware on paper; it has not been measured.

## 6. Fresh-water surfaces *(added in version 2.1)*

The operating point of the first issue is a seawater number. Holding a given near-wall field costs σE²g per unit area — the water's conductivity and nothing else — so the same field costs **≈ 480× less in river water** (σ ≈ 0.01 S/m) than in seawater: 0.05–0.2 W·m⁻² at a drive of 10–20 mV, against 24–92 W·m⁻² at volts-scale drive, up to the v1.2 model's drive voltage. Below ≈ 0.016 S/m the drive stops falling, at a floor of ≈ 9–18 mV set by the coating's own divider; above it the drive must track the conductivity.

**The seawater drive must never be applied in fresh water.** At the v1.2 model drive a river-water tile would dissipate ≈ 12 kW·m⁻², and any coating breach would become an electrolysis cell. At the millivolt drive a breach sits about 60× below the water-splitting window and can only corrode, which the self-test of §5 detects. The conductivity-set drive is therefore a safety interlock, not a convenience.

Whether the field affects fresh-water fouling communities — diatom films, zebra and quagga mussel settlement — is untested. Candidate surfaces are those that can carry a flat tile: pipeline and penstock walls, intake-tower and tunnel faces, tank walls, lock gates, sensor housings, lake-vessel hulls. Wedge-wire screens, trash racks and condenser tubes cannot.

## 7. The design the evidence suggests: rare strong pulses on bare strips *(added in version 2.1)*

The first issue rested on medical-strain studies in broth and stated no marine evidence. Marine evidence for electrical anti-fouling exists, and it is of a different kind.

- **Pulsed fields in tidal water.** Abou-Ghazala and Schoenbach [8] report that sub-microsecond pulses (0.77 µs), applied to the flow, protected a tidal cooling-water system from fouling: about 90 % protection at 100 kV/m and full protection at 600 kV/m. The organisms are stunned for minutes to hours, a reversible membrane effect, so the field need not be applied continuously.
- **Pulsed bare interdigitated electrodes.** Pérez-Roa *et al.* [9] cut barnacle cyprid settlement from about 40 % to below 5 % with 10 V pulses at 200 Hz on bare micro-electrodes; their follow-up [10] removed the effect with peroxide scavengers, so there the cause is electrochemical — reactive oxygen species made at the electrode.

**Neither route is open to the coated lattice.** What decides a pulse's effect is its charge per area, about σEt at the electrode. The 90 % point of [8] needs ≈ 0.37 C·m⁻² in seawater; the 500 nm film breaks down at ≈ 0.07–0.09 C·m⁻² (for one polarity; alternating polarity halves the shortfall and does not close it). And an insulating film passes no electrochemistry at all. The film limit is a seawater result: below about 1 S/m the film could pass such a pulse.

**What the pulse can hit.** A pulse stuns a cell by putting about a volt across its membrane, roughly 1.5 × field × cell radius. At 100 kV/m that needs a radius near 7 µm. Larval tissue and large cells qualify; bacteria do not. A pulsed skin would act on larvae — barnacles, mussels — and not on bacterial slime.

**The design this points to** is bare strips of millimetre scale, not a coated micro-lattice: millimetre strips put the field where a half-millimetre larva is, and need no microfabrication. A skin has to treat only the first millimetre of water, and if a stun lasts minutes, one pulse per minute costs of order 0.5 W·m⁻² in seawater (water-side energy only) — a hundred times below the first issue's operating point. The engineering limit is peak power, tens of MW·m⁻² during the pulse, so a real surface would fire small areas in turn.

This is not the project's invention: the pulse belongs to [8], and electrodes on a submerged surface are prior art. What is untested is the combination — rare pulses in a millimetre-scale surface skin — and in particular whether a stun every minute prevents settlement on a surface rather than in a flow. That is the experiment of §9.

## 8. Honest framing and limitations

**B-01 is a hypothesis, not a demonstrated result**, and after the version 2.1 review a narrower one.

- The coated, continuously driven skin of the first issue has **no demonstrated anti-fouling effect**; one of its two mechanisms is withdrawn and the other is unproven for any fouling community.
- The pulsed design of §7 rests on sources read as abstracts (see References). The inference that one pulse per minute suffices comes from a stun time seen in a flow experiment, **not from a measurement on a surface**.
- A pulsed skin addresses **larval settlement**. It is not expected to prevent bacterial slime, and it does not remove established fouling.
- An intact 500 nm Ta₂O₅ dielectric blocks direct current by design, so the coated skin cannot use electrolytic cleaning.
- Detachment of B-01 into a standalone project remains open. This note stays inside the falsification record.

## 9. The gating experiment *(redesigned in version 2.1)*

The first issue proposed a fouling-rate assay on a driven and an undriven Ta₂O₅ coupon under marine flow. That test is still valid for the coated skin. The review proposes a cheaper and more decisive one for the pulsed design, **run first in fresh water**, where the same field needs the same voltage but about a hundredth of the current, and where the pulse stays free of electrochemistry even on plain metal.

- **Panels:** twelve small circuit-board panels with 0.3 mm strips and gaps, 5 cm long, gold-plated or carbon-printed, with no exposed copper.
- **Pulse:** 5 µs, alternating polarity. (The 0.77 µs seawater pulse is too short in fresh water, where a membrane charges more slowly.)
- **Arms, three panels each, positions drawn at random:** connected but not pulsed (baseline); 50 V once a minute (the new question: is a rare pulse enough?); 50 V once a second (is the pulse rate the limit?); 0.6 V once a second (a sub-threshold control).
- **Exposure:** six weeks in a lake, river or fresh-water marina in the growing season, at a site with mussels and a conductivity of at least 0.05 S/m (measure it). Photograph weekly; have the photographs scored by someone who does not know the arms.
- **Conditions:** the site owner's permission; an isolated, current-limited supply; no bathers nearby; built and run by someone qualified to work with pulsed voltages near water.

A clear reduction on the once-a-minute arm would point to a biocide-free method at milliwatts per square metre in fresh water and under a watt in the sea. A null would close this version of B-01 in fresh water. A fresh-water result does not prove the seawater case. No thrust measurement is involved.

## 10. Relationship to the main record

This note is a forward thread of the falsification record, not a new claim of viability. The propulsion verdict stands: RIMT cannot propel a surface vessel at design speeds. B-01 is offered in the same open posture — a specific, testable, honestly bounded hypothesis. No historical (v1.2, withdrawn) propulsion figure is asserted as achievable; the v1.2 model drive is quoted only to locate the operating point the first issue assumed.

## References

Every DOI below was verified against the Crossref registry on 2026-12-30. Sources [8]–[10] and [13] were read as abstracts or in part, not in full; numbers quoted from them are as reported there.

1. Freebairn, D., Linton, D., Harkin-Jones, E., Jones, D. S., Gilmore, B. F., & Gorman, S. P. (2013). Electrical methods of controlling bacterial adhesion and biofilm on device surfaces. *Expert Review of Medical Devices*, 10(1), 85–103. https://doi.org/10.1586/erd.12.70 *(The first issue of this note listed this review under a wrong author name.)*
2. Giladi, M., Porat, Y., Blatt, A., Wasserman, Y., Kirson, E. D., Dekel, E., & Palti, Y. (2008). Microbial growth inhibition by alternating electric fields. *Antimicrobial Agents and Chemotherapy*, 52(10), 3517–3522. https://doi.org/10.1128/AAC.00673-08
3. Kunlasubpreedee, P., Tobino, T., & Nakajima, F. (2023). Influence of high-frequency, low-voltage alternating electric fields on biofilm development processes of *Escherichia coli* and *Pseudomonas aeruginosa*. *Water*, 15(17), 3055. https://doi.org/10.3390/w15173055
4. Saur, T., Morin, E., Habouzit, F., Bernet, N., & Escudié, R. (2017). Impact of wall shear stress on initial bacterial adhesion in rotating annular reactor. *PLOS ONE*, 12(2), e0172113. https://doi.org/10.1371/journal.pone.0172113
5. Lecuyer, S., Rusconi, R., Shen, Y., Forsyth, A., Vlamakis, H., Kolter, R., & Stone, H. A. (2011). Shear stress increases the residence time of adhesion of *Pseudomonas aeruginosa*. *Biophysical Journal*, 100(2), 341–350. https://doi.org/10.1016/j.bpj.2010.11.078
6. Zeng, G., Müller, T., & Meyer, R. L. (2014). Single-cell force spectroscopy of bacteria enabled by naturally derived proteins. *Langmuir*, 30(14), 4019–4025. https://doi.org/10.1021/la404673q
7. Mittelviefhaus, M., Müller, D. B., Zambelli, T., & Vorholt, J. A. (2019). A modular atomic force microscopy approach reveals a large range of hydrophobic adhesion forces among bacterial members of the leaf microbiota. *The ISME Journal*, 13(7), 1878–1882. https://doi.org/10.1038/s41396-019-0404-1
8. Abou-Ghazala, A., & Schoenbach, K. H. (2000). Biofouling prevention with pulsed electric fields. *IEEE Transactions on Plasma Science*, 28(1), 115–121. https://doi.org/10.1109/27.842878
9. Pérez-Roa, R. E., Anderson, M. A., Rittschof, D., Orihuela, B., Wendt, D., Kowalke, G. L., & Noguera, D. R. (2008). Inhibition of barnacle (*Amphibalanus amphitrite*) cyprid settlement by means of localized, pulsed electric fields. *Biofouling*, 24(3), 177–184. https://doi.org/10.1080/08927010801975725
10. Pérez-Roa, R. E., Anderson, M. A., Rittschof, D., Hunt, C. G., & Noguera, D. R. (2009). Involvement of reactive oxygen species in the electrochemical inhibition of barnacle (*Amphibalanus amphitrite*) settlement. *Biofouling*, 25(6), 563–571. https://doi.org/10.1080/08927010902995564
11. Fromherz, P., & Stett, A. (1995). Silicon-neuron junction: capacitive stimulation of an individual neuron on a silicon chip. *Physical Review Letters*, 75(8), 1670–1673. https://doi.org/10.1103/PhysRevLett.75.1670
12. Gleixner, R., & Fromherz, P. (2006). The extracellular electrical resistivity in cell adhesion. *Biophysical Journal*, 90(7), 2600–2611. https://doi.org/10.1529/biophysj.105.072587
13. Maschietto, M., Dal Maschio, M., Girardi, S., & Vassanelli, S. (2021). In situ electroporation of mammalian cells through SiO₂ thin film capacitive microelectrodes. *Scientific Reports*, 11, 15126. https://doi.org/10.1038/s41598-021-94620-8

---

*Part of the RIMT falsification record · Project Leviathan · CC BY-SA 4.0 · DOI [10.5281/zenodo.20361267](https://doi.org/10.5281/zenodo.20361267) (concept, always-latest). This is a concept note describing a hypothesised application; it makes no propulsion claim and no validated anti-fouling claim.*
