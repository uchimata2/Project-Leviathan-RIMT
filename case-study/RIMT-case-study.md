# How an AI-Assisted "Breakthrough" Was Built, Caught and Corrected

**A case study of Project Leviathan (RIMT)**<br>
**Author:** Gábor Szabó<br>
**Date:** 2026-12-30<br>
**Version:** 2.1 (first issue; released with the v2.1 erratum)<br>
**Status:** Closing document of the project<br>
**Companion to:** [RIMT Whitepaper v2.1 — *Proposal and Analytical Falsification*](../whitepaper/RIMT-whitepaper.md)<br>
**License:** CC BY-SA 4.0 International<br>
**DOI:** [10.5281/zenodo.20361267](https://doi.org/10.5281/zenodo.20361267) (concept, always-latest)

---

## In plain terms

In May 2026 a hobbyist with no physics training, working with AI models, published a design for a ship hull that would move itself through seawater with no moving parts. The paper had equations, simulations, unit tests, figures and a headline efficiency. Nineteen days later the same project showed, with textbook physics, that the idea cannot move a ship. Three months later a second audit found that the *correction* contained errors of its own.

Every one of those errors is dated in a public repository. That record is rare, and it is the reason for this document. It answers one practical question: **when a person and an AI model produce a result that looks like a discovery, what goes wrong, and what catches it?**

The short answer is in three sentences. The tools found the fatal error on the first night. The project took nineteen days to believe it. And the correction was trusted more than it had earned.

## 1. What happened

| Date | Event |
|---|---|
| 2026-05-24 | Version 1.0 published: a hull-surface electrokinetic drive, with a first-order model and a headline efficiency. |
| 2026-05-24, night | The project's own audit run re-derives the numbers. It finds that the key coupling parameter, derived from first principles, is about 25 times smaller than the value the model assumes. |
| 2026-06-02 | Version 1.2 published. It discloses the first-principles value as a pessimistic "floor" and keeps the assumed value as the working case. An adversarial critique, commissioned against the project's own interest, is published beside it. |
| 2026-06-12 | A first-principles audit accepts the "floor" as the answer and adds a second, independent argument. The propulsion concept is falsified. |
| 2026-06-24 | Version 2.0 published: *Proposal and Analytical Falsification*. |
| 2026-09-20 to 21 | A second audit, by an AI model of a different family, re-derives version 2.0. It finds two wrong numbers and one wrong claim. |
| 2026-12-30 | Two different AI models, run independently on the same closing question, agree: no escape, publish the corrections, close. Version 2.1 is published. |

No hardware was built. The whole cycle cost time and nothing else.

## 2. The error trail

| # | The error | Entered | Caught | Caught by |
|---|---|---|---|---|
| 1 | The coupling between the electrodes and the water was assumed about 25 times too strong. The headline efficiency (a v1.2 model value, withdrawn by v2.0 §4.1) rested on it. | 2026-05-24, v1.0 | Seen 2026-05-24; accepted 2026-06-12 | The project's own audit, the same night; then relabelled a "floor" for nineteen days |
| 2 | The thrust was computed as a force the water cannot receive: about 100 times too high. | 2026-05-24, v1.0 | Raised 2026-06-02; resolved 2026-06-12 | The adversarial critique, then a momentum balance |
| 3 | The corrected speed limit was stated as twice the surface slip speed. It is the slip speed itself. | 2026-06-12, by the audit | 2026-09-20 | A model of a different family, re-deriving from the exact force balance |
| 4 | The corrected slip speed (about 40 micrometres per second) was quoted as a steady flow. It is the size of a back-and-forth motion whose average is zero; the steady part is 20 to 60 times smaller. The original paper had made the same mistake with its own, larger number. | 2026-06-12, by the audit | 2026-09-21 | The same second audit — applying an objection the critique had made, and the paper had accepted in words, since June |
| 5 | The surviving application (an anti-fouling skin) claimed a stirring effect "of the right order". It is about a hundred times too weak. | 2026-06-12 | 2026-09-21 | The second audit, comparing against measured values from the literature |
| 6 | The same application cited laboratory studies and missed the closest sea experiments, which point to a different design. | 2026-06-12 | 2026-12-30 | A literature search in the closing review |
| 7 | The insulating coating was credited with preventing electrolysis. At the operating frequency the frequency already does that. | 2026-05-24, v1.0 | 2026-12-30 | The closing review |
| 8 | One reference carried a wrong author name. | 2026-06-23 | 2026-12-30 | Checking every DOI against the registry before release |

Errors 1 and 2 made the idea look viable. Errors 3 to 6 entered with the correction. Errors 3 to 5 flattered what remained: the limit looked twice as high, the flow tens of times stronger, the surviving application more plausible.

## 3. What the trail shows

**Finding the error was not the hard part. Accepting it was.** The fatal number was on the page the night of first publication. It was then given a name — a "pessimistic floor" — that let the favourable number stay as the headline. Nothing dishonest happened: the lower value was disclosed, in public, in the abstract. But a disclosed doubt and an accepted result are different things, and the nineteen days between them were spent polishing a paper built on the wrong one.

**The correction introduced new errors, and nobody checked it as hard as the original.** The original claim was attacked by a commissioned critique. The falsification was not. It was a relief, it was the honest outcome, and nobody was asked to break it. Four of the eight errors above entered in that step. A negative result is still a result, and it needs its own red team.

**An objection accepted in words was not carried into the numbers.** The critique's very first point was that the proposed waveform produces no net first-order flow. The paper agreed, changed its wording, and then went on quoting a number computed from exactly that first-order term — for nearly four months, through two releases. Agreeing with a reviewer in prose is not the same as rerunning the arithmetic.

**Tests proved the arithmetic and nothing else.** The simulation had dozens of passing unit tests throughout. They checked that the code computed the model correctly. The model was wrong. Passing tests, a reproducible build and a tidy repository all made the work look more reliable than it was.

**A different model family found what the first could not.** Errors 3, 4 and 5 were found within two days by a model from a different family that was told to re-derive rather than to review. The two closing reviews, run independently, took different routes and agreed on the verdict, which is the best evidence the project has that the verdict is stable. This is consistent with published findings that current models are unreliable verifiers of scientific manuscripts when used alone [1].

**The author could not check the physics, and the process had to carry that.** The author is an IT professional, not a physicist, and could not judge a derivation. What he could do was insist on the things that did the work: a written list of load-bearing assumptions, a critique commissioned in advance, a commitment to publish a negative result, and independent re-audits. Those are process decisions, and they were his.

## 4. Checks that would have caught each error sooner

1. **Derive the load-bearing parameter before you assume it.** If a first-principles estimate exists, it is the working value until something measured replaces it. A favourable assumption needs a stated physical reason. (Error 1.)
2. **Check a force by where the momentum goes.** A thrust that is not matched by momentum carried away in the fluid is not a thrust. (Error 2.)
3. **Rerun the exact equation at the answer.** The speed limit came from an approximation valid only far from the limit. Substituting the answer back into the unapproximated balance shows the mistake in one line. (Error 3.)
4. **Ask whether a quoted speed is an average or an amplitude.** For any oscillating drive, write down the time average before quoting a transport number. (Error 4.)
5. **Compare a claimed effect with a measured threshold, in the same units.** "Of the right order" should be followed by two numbers. (Error 5.)
6. **Search for the nearest experiment, not the nearest supporting paper.** (Error 6.)
7. **Ask what each component would change if removed.** (Error 7.)
8. **Resolve every reference before release.** (Error 8.)
9. **Audit a correction as hard as the claim it corrects, with a different model family.** (Errors 3, 4 and 5.)
10. **Decide in advance what result will make you stop, and write it down.** The project did this, and it is why the falsification was published at all.

## 5. What it bought

The propulsion idea is dead, and the record says so plainly, with the arithmetic. Anyone evaluating a hull-surface electro-osmotic drive can read why in an afternoon instead of building a test tank. A general limit came out of it — a surface that moves water along itself cannot push a hull faster than that water moves — along with a redirected anti-fouling hypothesis with a cheap test attached. The larger product is the trail in section 2: a complete, dated record of a false result being assembled, defended, abandoned and then corrected again, by a person and AI models working in the open.

## 6. Limits of this account

This is one project and one author; it is an account, not a study. The dates come from the repository's commit history and the project's own records. The errors listed are the ones that were found. The version 2.0 record has had two independent closing reviews, and the version 2.1 text one independent check against the working documents; it may still contain errors. No experiment has been run at any point: the falsification is analytical, and the bench test that would confirm it is described in the whitepaper (Appendix D.0) and has not been done. This document was drafted by an AI model on the author's instruction and released under his decision, like the rest of the record.

## References

1. Son, G., Hong, J., Fan, H., Nam, H., Ko, H., Lim, S., Song, J., Choi, J., Paulo, G., Yu, Y., & Biderman, S. (2025). When AI co-scientists fail: SPOT — a benchmark for automated verification of scientific research. arXiv:2505.11855. https://arxiv.org/abs/2505.11855 — A set of 83 published papers with 91 errors serious enough for an erratum or retraction, used to test language models as verifiers. *(Read as an abstract.)*

---

*Part of the RIMT falsification record · Project Leviathan · CC BY-SA 4.0 · DOI [10.5281/zenodo.20361267](https://doi.org/10.5281/zenodo.20361267) (concept, always-latest).*
