#!/usr/bin/env python3
"""
build_infographic.py -- Build the interactive RIMT "interactive disclosure" page.

Reads the canonical fenced ```json block from RIMT-infographic-data.md and renders
a self-contained scrollytelling HTML page (RIMT-infographic.html). The v2 design is
mechanism-first and honesty-first: the adversarial critique is presented as a
credibility feature, every number carries an evidence-tier chip, and the headline
efficiency is shown as a *conditional band* driven by an interactive coupling-factor
(alpha) explorer -- never as a single triumphant "83 %".

Framing is data-driven. The top-level `framing` block in the JSON decides whether the
page leads with the conditional band (mode "conditional", the default) or the
first-principles floor (mode "floor_disclosed"). Flipping the story is a JSON edit,
not a template rewrite -- see RIMT01 and the project-rimt-data-sync-registry memory.

Usage:
    python build_infographic.py

Input:
    comparison/RIMT-infographic-data.md      (fenced ```json block, schema_version 2.0)

Output:
    comparison/RIMT-infographic.html

Libraries (CDN-only, no build toolchain): ECharts (charts + Sankey), GSAP +
ScrollTrigger (reveals + hero). All animation respects prefers-reduced-motion.

Data invariants:
    Every numeric claim in the JSON carries a `source` field and (for displayed
    values) an `evidence_tier`. The project-rimt-data-sync-registry memory
    enumerates the cross-document consistency rules. When any source value
    changes, update the JSON block and re-run this script.
"""

import json
import re
import sys
from pathlib import Path

# parents[1] = repo root from comparison/
REPO_ROOT = Path(__file__).resolve().parents[1]
SRC_MD = REPO_ROOT / "comparison" / "RIMT-infographic-data.md"
OUT_HTML = REPO_ROOT / "comparison" / "RIMT-infographic.html"

REQUIRED_KEYS = [
    "doc_meta", "hero", "framing", "evidence_tiers", "audience",
    "before_after", "where_it_shines", "mechanism_animation", "alpha_explorer",
    "claims_split", "critique_scoreboard", "build_path", "caveat", "figures", "links",
]
REQUIRED_FIGURES = [
    "energy_chain", "scorecard_radar", "application_quadrant",
    "co2_sensitivity", "trl_pathway", "acoustic_spectrum",
]


def extract_json_block(md_text: str) -> dict:
    """Find the canonical ```json fenced block in the MD source."""
    match = re.search(r"```json\s*\n(.*?)\n```", md_text, flags=re.DOTALL)
    if not match:
        sys.exit(f"ERROR: no ```json fenced block found in {SRC_MD}")
    try:
        return json.loads(match.group(1))
    except json.JSONDecodeError as exc:
        sys.exit(f"ERROR: JSON parse failed in {SRC_MD}: {exc}")


def validate(data: dict) -> None:
    """Cheap structural sanity check. Fails loud on missing required keys."""
    missing = [k for k in REQUIRED_KEYS if k not in data]
    if missing:
        sys.exit(f"ERROR: top-level keys missing: {missing}")
    missing_figs = [f for f in REQUIRED_FIGURES if f not in data["figures"]]
    if missing_figs:
        sys.exit(f"ERROR: figures missing: {missing_figs}")
    # Framing must carry the band + eta-model that the alpha-explorer reads.
    fr = data["framing"]
    for k in ("alpha_band", "eta_model", "propeller_ceiling_pct"):
        if k not in fr:
            sys.exit(f"ERROR: framing.{k} missing")
    if not data["evidence_tiers"].get("tiers"):
        sys.exit("ERROR: evidence_tiers.tiers is empty")
    # Sanity: the eta-model must reproduce the nominal headline within rounding.
    em = fr["eta_model"]
    a0 = em["alpha_nominal"]
    eta0 = 100 * em["p_useful_w_m2"] / (
        em["p_useful_w_m2"] + em["p_ohm_at_nominal_w_m2"] * (a0 / a0) + em["p_visc_w_m2"]
    )
    if abs(eta0 - fr["alpha_band"]["eta_nominal"]) > 1.0:
        sys.exit(
            f"ERROR: eta_model nominal {eta0:.1f}% disagrees with "
            f"alpha_band.eta_nominal {fr['alpha_band']['eta_nominal']}%"
        )


def main() -> None:
    if not SRC_MD.exists():
        sys.exit(f"Source MD not found: {SRC_MD}")
    md_text = SRC_MD.read_text(encoding="utf-8")
    data = extract_json_block(md_text)
    validate(data)

    payload = json.dumps(data, ensure_ascii=False, indent=2)
    # Single embed point. The placeholder is a JS-safe token that won't collide
    # with any user content (no `__` patterns in any input field by construction).
    html_out = HTML_TEMPLATE.replace("__INFOGRAPHIC_DATA_JSON__", payload)
    OUT_HTML.write_text(html_out, encoding="utf-8")

    sc = data["critique_scoreboard"]["counts"]
    print(f"Written: {OUT_HTML}")
    print(f"  Framing mode      : {data['framing']['mode']}")
    print(f"  Evidence tiers    : {len(data['evidence_tiers']['tiers'])}")
    print(f"  Before/after rows : {len(data['before_after'])}")
    print(f"  Application cards : {len(data['where_it_shines'])}")
    print(f"  Scoreboard        : " + " / ".join(f"{c['count']} {c['label']}" for c in sc))
    print(f"  Build-path steps  : {len(data['build_path'])}")
    print(f"  Figures embedded  : {len(data['figures'])}")


# ---------------------------------------------------------------------------
# HTML template. Triple-quoted raw string; no Python .format()/f-string (the
# page uses plenty of literal {} in CSS and JS). Single replacement point:
# __INFOGRAPHIC_DATA_JSON__ becomes the JSON literal.
# ---------------------------------------------------------------------------
HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>RIMT - A Silent Solid-State Marine Engine (an openly red-teamed hypothesis)</title>
<meta name="description" content="An interactive disclosure for Resonant Ionic Momentum Transfer (RIMT) - a proposed solid-state marine propulsion concept, presented mechanism-first with its own adversarial critique. TRL 2. CC BY-SA 4.0.">

<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Source+Serif+4:wght@400;600&display=swap">

<style>
:root {
  --bg-deep: #0a1929;
  --bg-mid: #102841;
  --bg-card: rgba(255, 255, 255, 0.04);
  --bg-card-hi: rgba(255, 255, 255, 0.07);
  --teal: #4dd0e1;
  --teal-soft: rgba(77, 208, 225, 0.18);
  --grey-conv: #b0bec5;
  --amber: #ffb74d;
  --amber-soft: rgba(255, 183, 77, 0.15);
  --red: #ef5350;
  --red-soft: rgba(239, 83, 80, 0.15);
  --slate: #78909c;
  --white: #ffffff;
  --muted: rgba(255, 255, 255, 0.65);
  --faint: rgba(255, 255, 255, 0.4);
  --hairline: rgba(255, 255, 255, 0.12);
}

* { box-sizing: border-box; margin: 0; padding: 0; }
html { scroll-behavior: smooth; }
body {
  background: var(--bg-deep);
  color: var(--white);
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
  line-height: 1.6;
  overflow-x: hidden;
}
a { color: var(--teal); text-decoration: none; transition: color 0.2s; }
a:hover { color: var(--amber); }

section {
  max-width: 1140px;
  margin: 0 auto;
  padding: 84px 24px;
}
h1, h2, h3 { font-weight: 700; letter-spacing: -0.01em; line-height: 1.18; }
h2 { font-size: clamp(1.7rem, 3.4vw, 2.5rem); margin-bottom: 1.1rem; }
h3 { font-size: 1.15rem; margin-bottom: 0.5rem; font-weight: 600; color: var(--teal); }
.section-lead { color: var(--muted); font-size: 1.05rem; max-width: 760px; margin-bottom: 26px; }
.eyebrow { text-transform: uppercase; letter-spacing: 0.16em; font-size: 0.72rem; color: var(--faint); margin-bottom: 10px; }

/* audience-conditional content */
[data-aud="technical"] { display: none; }
body.aud-technical [data-aud="technical"] { display: revert; }
body.aud-technical [data-aud="public"] { display: none; }

/* ============ Top bar ============ */
.topbar {
  position: sticky; top: 0; z-index: 900;
  display: flex; align-items: center; gap: 14px; flex-wrap: wrap;
  padding: 10px 18px;
  background: rgba(10, 25, 41, 0.86);
  backdrop-filter: blur(10px);
  border-bottom: 1px solid var(--hairline);
}
.topbar .brand { font-weight: 800; letter-spacing: 0.02em; font-size: 0.95rem; }
.topbar .brand span { color: var(--teal); }
.topbar .spacer { flex: 1; }
.seg {
  display: inline-flex; border: 1px solid var(--hairline); border-radius: 999px;
  overflow: hidden; background: var(--bg-card);
}
.seg button {
  background: none; border: none; color: var(--muted); cursor: pointer;
  font: inherit; font-size: 0.82rem; padding: 6px 14px; transition: all 0.2s;
}
.seg button[aria-pressed="true"] { background: var(--teal); color: #06222c; font-weight: 700; }
.legend-btn {
  background: var(--bg-card); border: 1px solid var(--hairline); color: var(--muted);
  border-radius: 999px; padding: 6px 14px; font: inherit; font-size: 0.82rem; cursor: pointer;
}
.legend-btn:hover { color: var(--white); border-color: var(--teal); }

/* ============ Evidence-tier dots + legend ============ */
.tier-dot {
  display: inline-block; width: 11px; height: 11px; border-radius: 50%;
  background: var(--tc, #888);
  box-shadow: 0 0 0 2px rgba(255, 255, 255, 0.18), 0 0 7px var(--tc, transparent);
  vertical-align: middle; margin: 0 2px; flex: 0 0 auto;
}
.tier-legend {
  position: fixed; inset: 0; z-index: 1100; display: none;
  align-items: center; justify-content: center; padding: 24px;
  background: rgba(10, 25, 41, 0.92); backdrop-filter: blur(6px);
}
.tier-legend.active { display: flex; }
.tier-legend-box {
  background: var(--bg-mid); border: 1px solid var(--teal); border-radius: 16px;
  padding: 28px 30px; max-width: 640px; width: 100%; position: relative;
  box-shadow: 0 30px 80px rgba(0,0,0,0.6);
}
.tier-legend-box h3 { color: var(--white); font-size: 1.2rem; }
.tier-legend-box .lead { color: var(--muted); font-size: 0.92rem; margin: 6px 0 18px; }
.tier-row { display: flex; gap: 12px; align-items: flex-start; padding: 9px 0; border-top: 1px solid var(--hairline); }
.tier-row .dot { width: 12px; height: 12px; border-radius: 50%; margin-top: 5px; flex: 0 0 auto; }
.tier-row .tname { font-weight: 700; }
.tier-row .tmean { color: var(--muted); font-size: 0.88rem; }
.tier-row .tex { color: var(--faint); font-size: 0.8rem; font-style: italic; }

/* ============ Hero ============ */
.hero {
  min-height: 92vh; display: flex; flex-direction: column;
  justify-content: center; align-items: center; text-align: center;
  background:
    radial-gradient(ellipse at 50% 0%, rgba(77, 208, 225, 0.12), transparent 60%),
    radial-gradient(ellipse at 80% 80%, rgba(255, 183, 77, 0.07), transparent 50%),
    var(--bg-deep);
  position: relative; overflow: hidden; padding: 40px 24px 120px; max-width: none;
}
.hero .eyebrow { color: var(--teal); }
.hero h1 {
  font-size: clamp(2rem, 5vw, 3.7rem); margin-bottom: 1.2rem; max-width: 1000px; padding: 0 16px;
  background: linear-gradient(135deg, var(--teal) 0%, var(--amber) 100%);
  -webkit-background-clip: text; background-clip: text; -webkit-text-fill-color: transparent;
}
.hero .subtitle { color: var(--muted); font-size: clamp(1rem, 1.7vw, 1.22rem); max-width: 720px; padding: 0 16px; }
@keyframes heroIn { from { opacity: 0; transform: translateY(30px); } to { opacity: 1; transform: none; } }
.hero h1, .hero .subtitle, .hero .badge-row, .hero-cta-row { animation: heroIn 0.9s ease-out both; }
.hero .subtitle { animation-delay: 0.12s; }
.hero .badge-row { animation-delay: 0.26s; }
.hero-cta-row { animation-delay: 0.4s; }
.hero .badge-row { margin-top: 26px; display: flex; gap: 12px; flex-wrap: wrap; justify-content: center; }
.badge {
  background: var(--bg-card); border: 1px solid var(--hairline); border-radius: 999px;
  padding: 6px 14px; font-size: 0.85rem; color: var(--muted);
}
.badge.b0 { color: var(--amber); border-color: rgba(255, 183, 77, 0.4); }
.badge.b1 { color: var(--teal); border-color: rgba(77, 208, 225, 0.4); }
.badge.b2 { color: var(--red); border-color: rgba(239, 83, 80, 0.4); }
.hero-cta-row { margin-top: 24px; display: flex; gap: 14px; flex-wrap: wrap; justify-content: center; }
.hero-cta { border: 1px solid var(--teal); color: var(--teal); border-radius: 10px; padding: 11px 20px; font-weight: 600; transition: all 0.2s; }
.hero-cta:hover { background: var(--teal); color: #06222c; }
.hero-cta.primary { background: var(--teal); color: #06222c; }
.hero-cta.primary:hover { filter: brightness(1.08); }
.scroll-cue {
  position: absolute; bottom: 30px; left: 50%; transform: translateX(-50%);
  color: var(--muted); font-size: 0.82rem; letter-spacing: 0.08em; text-transform: uppercase;
  animation: cue 2.4s ease-in-out infinite;
}
.scroll-cue::after { content: " \2193"; }
@keyframes cue { 0%,100% { transform: translate(-50%,0); opacity: 0.6; } 50% { transform: translate(-50%,8px); opacity: 1; } }

/* subtle ion field on hero */
.ionfield { position: absolute; inset: 0; pointer-events: none; opacity: 0.5; }
.ionfield .ion { position: absolute; width: 5px; height: 5px; border-radius: 50%; background: var(--teal); opacity: 0.5; animation: drift-x 9s linear infinite; }

/* ============ Reveal ============ */
[data-reveal] { will-change: transform, opacity; }
.has-reveal [data-reveal] { opacity: 0; transform: translateY(28px); transition: opacity 0.7s ease, transform 0.7s ease; }
.has-reveal [data-reveal].is-in { opacity: 1; transform: none; }

/* ============ Mechanism animation ============ */
.mech-wrap { background: var(--bg-card); border: 1px solid var(--hairline); border-radius: 16px; padding: 22px; }
.mech-stage { width: 100%; height: auto; display: block; border-radius: 10px; background: linear-gradient(180deg, #0c2236, #0a1929); }
.mech-params { display: flex; flex-wrap: wrap; gap: 10px; margin-top: 16px; }
.mech-param { background: var(--bg-card-hi); border: 1px solid var(--hairline); border-radius: 10px; padding: 8px 12px; font-size: 0.85rem; }
.mech-param b { color: var(--teal); }
.honest-note { margin-top: 16px; padding: 12px 16px; border-left: 3px solid var(--amber); background: var(--amber-soft); border-radius: 6px; font-size: 0.9rem; color: rgba(255,255,255,0.85); }

/* travelling-wave + ion ratchet (CSS) */
@keyframes wave-travel { from { transform: translateX(0); } to { transform: translateX(-120px); } }
@keyframes ratchet { /* fast grab then slow release, net rightward */
  0% { transform: translateX(0); }
  18% { transform: translateX(46px); }
  100% { transform: translateX(60px); }
}
@keyframes drift-x { from { transform: translateX(-6vw); } to { transform: translateX(106vw); } }
.wave-grp { animation: wave-travel 1.6s linear infinite; }
.ratchet-ion { animation: ratchet 2.4s cubic-bezier(.12,.8,.2,1) infinite; }

/* ============ Alpha explorer ============ */
.alpha-card { background: var(--bg-card); border: 1px solid var(--hairline); border-radius: 16px; padding: 26px; }
.alpha-readout { display: flex; align-items: baseline; gap: 14px; flex-wrap: wrap; margin: 6px 0 4px; }
.alpha-eta { font-size: clamp(3rem, 8vw, 5rem); font-weight: 800; line-height: 1; transition: color 0.25s; }
.alpha-eta .pct { font-size: 0.42em; font-weight: 700; }
.alpha-vs { color: var(--muted); font-size: 0.95rem; }
.alpha-slider { width: 100%; margin: 22px 0 6px; accent-color: var(--teal); height: 26px; }
.alpha-scale { display: flex; justify-content: space-between; color: var(--faint); font-size: 0.74rem; }
.gauge { position: relative; height: 18px; border-radius: 999px; background: rgba(255,255,255,0.06); overflow: hidden; margin: 18px 0 6px; }
.gauge-fill { height: 100%; border-radius: 999px; transition: width 0.2s, background 0.25s; }
.gauge-ceiling { position: absolute; top: -5px; bottom: -5px; width: 2px; background: var(--grey-conv); }
.gauge-ceiling::after { content: "propeller ceiling"; position: absolute; top: -18px; left: 4px; font-size: 0.68rem; color: var(--grey-conv); white-space: nowrap; }
.alpha-meta { display: flex; gap: 10px 22px; flex-wrap: wrap; margin-top: 14px; font-size: 0.85rem; color: var(--muted); }
.alpha-meta code { color: var(--teal); background: rgba(77,208,225,0.1); padding: 1px 6px; border-radius: 5px; }
.alpha-callout { margin-top: 18px; padding: 14px 18px; border-left: 3px solid var(--red); background: var(--red-soft); border-radius: 6px; font-size: 0.92rem; }

/* ============ Charts ============ */
.chart-container { background: var(--bg-card); border-radius: 16px; padding: 26px 22px; margin-bottom: 26px; border: 1px solid var(--hairline); }
.chart-container .source-tag { display: inline-block; font-size: 0.7rem; color: var(--faint); margin-top: 10px; font-style: italic; }
.chart-canvas { width: 100%; height: 420px; }
.chart-canvas.tall { height: 520px; }
.chart-caption { color: var(--muted); font-size: 0.92rem; margin: 6px 0 14px; }
.sankey-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 18px; }
.sankey-grid h3 { text-align: center; }
.sankey-canvas { width: 100%; height: 360px; }
.sankey-foot { color: var(--faint); font-size: 0.72rem; font-style: italic; margin-top: 8px; }
/* tan δ dielectric-loss sensitivity (tile boundary) */
.diel-sens { margin-top: 20px; padding: 16px 18px; border-left: 3px solid var(--amber); background: var(--amber-soft); border-radius: 8px; }
.diel-sens h4 { font-size: 0.98rem; margin-bottom: 12px; color: var(--white); font-weight: 700; }
.diel-bars { display: flex; flex-direction: column; gap: 11px; }
.diel-row { display: grid; grid-template-columns: minmax(150px, 1.1fr) 3fr auto; gap: 12px; align-items: center; font-size: 0.85rem; }
.diel-lab { color: var(--muted); }
.diel-track { height: 16px; background: rgba(255,255,255,0.06); border-radius: 999px; overflow: hidden; }
.diel-fill { display: block; height: 100%; border-radius: 999px; transition: width 0.5s; }
.diel-fill.teal { background: linear-gradient(90deg,#26c6da,#4dd0e1); }
.diel-fill.red { background: linear-gradient(90deg,#ef5350,#ffb74d); }
.diel-num { font-weight: 800; font-variant-numeric: tabular-nums; }
.diel-note { margin-top: 13px; font-size: 0.82rem; color: rgba(255,255,255,0.82); font-style: italic; }

/* ============ Scoreboard ============ */
.score-counts { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; margin-bottom: 26px; }
.score-tile { background: var(--bg-card); border: 1px solid var(--hairline); border-radius: 14px; padding: 22px 16px; text-align: center; }
.score-tile .n { font-size: clamp(2.4rem, 6vw, 3.4rem); font-weight: 800; line-height: 1; }
.score-tile .l { color: var(--muted); margin-top: 8px; font-weight: 600; letter-spacing: 0.02em; }
.obj-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 18px; }
.flip { perspective: 1400px; min-height: 240px; cursor: pointer; }
.flip-inner { position: relative; width: 100%; height: 100%; min-height: 240px; transition: transform 0.6s; transform-style: preserve-3d; }
.flip.flipped .flip-inner { transform: rotateY(180deg); }
.flip-face {
  position: absolute; inset: 0; backface-visibility: hidden; -webkit-backface-visibility: hidden;
  background: var(--bg-mid); border: 1px solid var(--hairline); border-radius: 14px; padding: 20px;
  display: flex; flex-direction: column;
}
.flip-back { transform: rotateY(180deg); }
.flip .ref { font-size: 0.78rem; color: var(--faint); letter-spacing: 0.05em; }
.flip .obj { font-weight: 700; margin: 6px 0 12px; font-size: 1.02rem; }
.flip .verdict { margin-top: auto; font-weight: 800; }
.flip .verdict.fatal { color: var(--red); }
.flip .verdict.wounded { color: var(--amber); }
.flip .verdict.open { color: var(--amber); }
.flip .hint { color: var(--faint); font-size: 0.74rem; margin-top: 8px; }
.flip .det { font-size: 0.9rem; color: rgba(255,255,255,0.86); }
.flip .meta { margin-top: auto; font-size: 0.8rem; color: var(--muted); }
.flip .meta b { color: var(--white); }
.score-link { margin-top: 22px; }

/* ============ Claims split ============ */
.claims-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 18px; }
.claims-col { background: var(--bg-card); border: 1px solid var(--hairline); border-radius: 14px; padding: 22px; }
.claims-col.by-con { border-top: 3px solid var(--slate); }
.claims-col.cond { border-top: 3px solid var(--amber); }
.claims-col h3 { color: var(--white); }
.claims-col ul { list-style: none; margin-top: 12px; }
.claims-col li { padding: 9px 0; border-top: 1px solid var(--hairline); display: flex; gap: 10px; align-items: flex-start; flex-wrap: wrap; }

/* ============ Before/After ============ */
.ba-grid { display: flex; flex-direction: column; gap: 14px; }
.ba-row { display: grid; grid-template-columns: 1fr 150px 1fr; gap: 14px; align-items: stretch; }
.ba-card { background: var(--bg-card); border-radius: 12px; padding: 16px 20px; display: flex; align-items: center; }
.ba-card.conventional { border-left: 4px solid var(--grey-conv); color: var(--grey-conv); }
.ba-card.rimt { border-left: 4px solid var(--teal); background: linear-gradient(135deg, var(--teal-soft), var(--bg-card)); }
.ba-aspect { display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; gap: 6px; font-weight: 700; color: var(--amber); font-size: 0.92rem; background: var(--amber-soft); border-radius: 12px; padding: 10px 8px; }

/* ============ App cards (icon flip cards) ============ */
.app-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 20px; }
.app-flip { perspective: 1400px; min-height: 270px; cursor: pointer; }
.app-flip .flip-inner { min-height: 270px; }
.app-flip .flip-face { background: linear-gradient(135deg, var(--bg-mid), var(--bg-card)); align-items: center; }
.app-flip:hover .flip-face { border-color: var(--teal); box-shadow: 0 18px 44px rgba(77,208,225,0.16); }
.app-front { justify-content: center; text-align: center; gap: 4px; }
.app-front h3 { color: var(--white); margin: 8px 0 2px; }
.app-front .summary { color: var(--muted); font-size: 0.92rem; }
.app-icon { color: #7fd4e6; width: 76px; height: 76px; }
.app-icon svg { width: 100%; height: 100%; display: block; }
.app-back { justify-content: center; text-align: left; }
.app-back .det { font-size: 0.92rem; color: rgba(255,255,255,0.88); }
.app-back .meta { margin-top: 14px; font-size: 0.74rem; color: var(--faint); font-style: italic; }
.app-flip .hint { color: var(--faint); font-size: 0.74rem; margin-top: 10px; }

/* ============ Staircase ============ */
.staircase { display: flex; align-items: flex-end; gap: 6px; height: 320px; margin-top: 22px; padding: 0 4px; }
.step { flex: 1; background: linear-gradient(180deg, var(--teal) 0%, var(--bg-mid) 100%); border-radius: 8px 8px 0 0; padding: 12px 9px; font-size: 0.8rem; display: flex; flex-direction: column; justify-content: flex-end; position: relative; transition: transform 0.25s, filter 0.25s; min-height: 120px; }
.step:hover { transform: translateY(-5px); filter: brightness(1.15) saturate(1.2); }
.step.key { outline: 2px solid var(--amber); outline-offset: 2px; }
.step .badge-key { position: absolute; top: -26px; left: 50%; transform: translateX(-50%); background: var(--amber); color: #3a2400; font-size: 0.66rem; font-weight: 800; padding: 2px 8px; border-radius: 999px; white-space: nowrap; }
.step .year { font-weight: 800; font-size: 1rem; color: var(--amber); margin-bottom: 5px; }
.step .label { line-height: 1.28; margin-bottom: 5px; }
.step .spend { font-size: 0.82rem; font-weight: 600; opacity: 0.92; }
.staircase-axis { display: flex; justify-content: space-between; margin-top: 8px; color: var(--muted); font-size: 0.76rem; padding: 0 4px; }

/* ============ Caveat / footer ============ */
.caveat { background: var(--red-soft); border-left: 4px solid var(--red); padding: 22px 26px; border-radius: 8px; color: rgba(255,255,255,0.88); font-size: 0.96rem; line-height: 1.7; }
.cta-row { display: flex; gap: 14px; flex-wrap: wrap; margin-top: 22px; }
.cta { border: 1px solid var(--teal); color: var(--teal); border-radius: 10px; padding: 11px 18px; font-weight: 600; transition: all 0.2s; }
.cta:hover { background: var(--teal); color: #06222c; }
.cta.primary { background: var(--teal); color: #06222c; }
footer { text-align: center; padding: 48px 24px; color: var(--muted); font-size: 0.88rem; border-top: 1px solid var(--hairline); margin-top: 70px; }
footer p { margin: 6px 0; }
footer .links { margin-top: 12px; }
footer .links a { margin: 0 8px; }

/* ============ Modal ============ */
.modal { position: fixed; inset: 0; background: rgba(10,25,41,0.92); z-index: 1000; display: none; align-items: center; justify-content: center; padding: 24px; backdrop-filter: blur(6px); }
.modal.active { display: flex; }
.modal-content { background: var(--bg-mid); border: 1px solid var(--teal); border-radius: 18px; padding: 34px 30px; max-width: 600px; width: 100%; position: relative; box-shadow: 0 30px 80px rgba(0,0,0,0.6); }
.modal-close { position: absolute; top: 14px; right: 18px; background: none; border: none; color: var(--muted); font-size: 1.6rem; cursor: pointer; line-height: 1; width: 36px; height: 36px; border-radius: 50%; }
.modal-close:hover { background: var(--bg-card); color: var(--white); }
.modal-title { color: var(--teal); margin-bottom: 12px; font-size: 1.35rem; }
.modal-detail { color: var(--white); line-height: 1.7; }
.modal-source { margin-top: 16px; padding-top: 12px; border-top: 1px solid var(--hairline); font-size: 0.78rem; color: var(--muted); font-style: italic; }

/* ============ Mobile ============ */
@media (max-width: 760px) {
  section { padding: 56px 16px; }
  .ba-row { grid-template-columns: 1fr; }
  .sankey-grid, .claims-grid { grid-template-columns: 1fr; }
  .diel-row { grid-template-columns: 1fr auto; }
  .diel-row .diel-track { grid-column: 1 / -1; }
  .score-counts { grid-template-columns: 1fr; }
  .staircase { height: 260px; }
  .step { font-size: 0.7rem; }
}

/* ============ Reduced motion ============ */
@media (prefers-reduced-motion: reduce) {
  html { scroll-behavior: auto; }
  *, *::before, *::after { animation-duration: 0.001ms !important; animation-iteration-count: 1 !important; transition-duration: 0.001ms !important; }
  .scroll-cue, .ionfield { display: none !important; }
  [data-reveal] { opacity: 1 !important; transform: none !important; }
  .hero h1, .hero .subtitle, .hero .badge-row, .hero-cta-row { animation: none !important; opacity: 1 !important; transform: none !important; }
}

/* ============ Print ============ */
@media print {
  .topbar, .scroll-cue, .ionfield, .modal, .tier-legend { display: none !important; }
  body { background: #fff !important; color: #000 !important; }
  [data-aud="technical"] { display: revert !important; }
  [data-reveal] { opacity: 1 !important; transform: none !important; }
  .hero { min-height: auto !important; }
}
</style>
</head>
<body class="aud-public">

<!-- ====================== TOP BAR ====================== -->
<div class="topbar">
  <div class="brand">RIMT<span> ·</span> interactive disclosure</div>
  <div class="spacer"></div>
  <button class="legend-btn" id="legend-open" aria-haspopup="dialog">Evidence key</button>
  <div class="seg" role="group" aria-label="Audience">
    <button id="aud-public" aria-pressed="true">Plain-language</button>
    <button id="aud-technical" aria-pressed="false">Technical</button>
  </div>
</div>

<!-- ====================== HERO ====================== -->
<section class="hero">
  <div class="ionfield" id="ionfield" aria-hidden="true"></div>
  <p class="eyebrow">A solid-state marine propulsion hypothesis</p>
  <h1 id="hero-q"></h1>
  <p class="subtitle" data-aud="public" id="hero-sub-public"></p>
  <p class="subtitle" data-aud="technical" id="hero-sub-technical"></p>
  <div class="badge-row" id="hero-badges"></div>
  <div class="hero-cta-row">
    <a class="hero-cta primary" id="hero-cta-paper" href="" target="_blank" rel="noopener">Read the paper &amp; come help falsify it &rarr;</a>
    <a class="hero-cta" id="hero-cta-critique" href="">See how we tried to kill it &#8595;</a>
  </div>
  <div class="scroll-cue">Explore the mechanism</div>
</section>

<!-- ====================== MECHANISM ====================== -->
<section>
  <p class="eyebrow" data-reveal>The mechanism is the hero</p>
  <h2 data-reveal id="mech-title"></h2>
  <p class="section-lead" data-reveal data-aud="public" id="mech-intro-public"></p>
  <p class="section-lead" data-reveal data-aud="technical" id="mech-intro-technical"></p>
  <div class="mech-wrap" data-reveal>
    <!-- Schematic travelling-wave ion-ratchet (CSS-animated; not a measured flow field) -->
    <svg class="mech-stage" viewBox="0 0 600 256" role="img" aria-label="Schematic of one RIMT ratchet cycle">
      <defs>
        <linearGradient id="sea" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stop-color="#0e2c44"/><stop offset="1" stop-color="#0a1f33"/>
        </linearGradient>
        <clipPath id="seaClip"><rect x="0" y="0" width="600" height="148"/></clipPath>
      </defs>
      <!-- seawater zone -->
      <rect x="0" y="0" width="600" height="148" fill="url(#sea)"/>
      <text x="14" y="22" fill="#7fb7c4" font-size="12" font-family="Inter, sans-serif">Seawater + ions (EDL)</text>
      <!-- travelling sawtooth wave + ratcheting ions, clipped to the seawater zone -->
      <g clip-path="url(#seaClip)">
        <g class="wave-grp">
          <polyline points="0,96 30,52 30,96 60,52 60,96 90,52 90,96 120,52 120,96 150,52 150,96 180,52 180,96 210,52 210,96 240,52 240,96 270,52 270,96 300,52 300,96 330,52 330,96 360,52 360,96 390,52 390,96 420,52 420,96 450,52 450,96 480,52 480,96 510,52 510,96 540,52 540,96 570,52 570,96 600,52 600,96 630,52 630,96 660,52 660,96 690,52 690,96 720,52"
            fill="none" stroke="#ffb74d" stroke-width="2" opacity="0.85"/>
        </g>
        <g>
          <circle class="ratchet-ion" cx="80"  cy="80"  r="7" fill="#4dd0e1"/>
          <circle class="ratchet-ion" cx="180" cy="104" r="7" fill="#4dd0e1" style="animation-delay:.3s"/>
          <circle class="ratchet-ion" cx="330" cy="82"  r="7" fill="#4dd0e1" style="animation-delay:.6s"/>
          <circle class="ratchet-ion" cx="470" cy="106" r="7" fill="#4dd0e1" style="animation-delay:.9s"/>
          <circle class="ratchet-ion" cx="540" cy="78"  r="5" fill="#ef9a9a" style="animation-delay:.45s"/>
          <circle class="ratchet-ion" cx="120" cy="128" r="5" fill="#ef9a9a" style="animation-delay:.15s"/>
          <circle class="ratchet-ion" cx="400" cy="130" r="5" fill="#ef9a9a" style="animation-delay:.75s"/>
        </g>
      </g>
      <!-- net drift arrow -->
      <g transform="translate(232,124)">
        <line x1="0" y1="0" x2="120" y2="0" stroke="#4dd0e1" stroke-width="2.5"/>
        <polygon points="120,-6 132,0 120,6" fill="#4dd0e1"/>
        <text x="6" y="-8" fill="#4dd0e1" font-size="12.5" font-weight="700" font-family="Inter, sans-serif">net ion drift &#8594; thrust</text>
      </g>
      <!-- dielectric overcoat band, with its own clear label strip below it -->
      <rect x="0" y="148" width="600" height="5" fill="#4dd0e1" opacity="0.45"/>
      <text x="300" y="170" text-anchor="middle" fill="#9fd9e4" font-size="11" font-family="Inter, sans-serif">500 nm Ta&#8322;O&#8325; dielectric overcoat</text>
      <!-- IDE electrodes -->
      <g fill="#2b5675">
        <rect x="40"  y="178" width="22" height="60"/><rect x="100" y="178" width="22" height="60"/>
        <rect x="160" y="178" width="22" height="60"/><rect x="220" y="178" width="22" height="60"/>
        <rect x="280" y="178" width="22" height="60"/><rect x="340" y="178" width="22" height="60"/>
        <rect x="400" y="178" width="22" height="60"/><rect x="460" y="178" width="22" height="60"/>
        <rect x="520" y="178" width="22" height="60"/>
      </g>
      <text x="300" y="252" text-anchor="middle" fill="#6b8497" font-size="11" font-family="Inter, sans-serif">interdigitated electrode lattice</text>
    </svg>
    <div class="mech-params" id="mech-params"></div>
    <div class="honest-note" id="mech-note"></div>
  </div>
</section>

<!-- ====================== ALPHA EXPLORER ====================== -->
<section>
  <p class="eyebrow" data-reveal>&#9733; The number everything hinges on</p>
  <h2 data-reveal id="alpha-title"></h2>
  <p class="section-lead" data-reveal data-aud="public" id="alpha-lead-public"></p>
  <p class="section-lead" data-reveal data-aud="technical" id="alpha-lead-technical"></p>
  <div class="alpha-card" data-reveal>
    <div class="alpha-readout">
      <div class="alpha-eta" id="alpha-eta"><span id="alpha-eta-val">83</span><span class="pct">%</span></div>
      <div class="alpha-vs" id="alpha-vs"></div>
    </div>
    <div class="gauge">
      <div class="gauge-fill" id="gauge-fill"></div>
      <div class="gauge-ceiling" id="gauge-ceiling"></div>
    </div>
    <div class="alpha-scale"><span id="alpha-scale-min"></span><span id="alpha-scale-max"></span></div>
    <input class="alpha-slider" type="range" id="alpha-slider" min="0" max="1000" step="1" value="600" aria-label="coupling factor alpha">
    <div class="alpha-meta">
      <span>coupling <code id="alpha-val"></code></span>
      <span id="alpha-marker"></span>
      <span data-aud="technical">ohmic loss <code id="alpha-pohm"></code></span>
    </div>
    <div class="alpha-callout" id="alpha-callout"></div>
  </div>
</section>

<!-- ====================== ENERGY SANKEY ====================== -->
<section>
  <p class="eyebrow" data-reveal>Where the energy goes</p>
  <h2 data-reveal>Energy flow &mdash; conditional on the physics</h2>
  <p class="section-lead" data-reveal id="energy-lead"></p>
  <div class="chart-container" data-reveal>
    <div class="sankey-grid">
      <div><h3>Conventional <span class="tier-dot" style="--tc:#b0bec5" title="External — from the literature, not from RIMT"></span></h3><div id="sankey-conv" class="sankey-canvas"></div></div>
      <div><h3>RIMT (modelled) <span class="tier-dot" style="--tc:#ffb74d" title="Conditional — depends on the unmeasured coupling"></span></h3><div id="sankey-rimt" class="sankey-canvas"></div></div>
    </div>
    <div class="diel-sens" id="diel-sens" hidden>
      <h4>Tile-boundary efficiency &mdash; and a loss we did <em>not</em> count <span id="diel-dot"></span></h4>
      <div class="diel-bars">
        <div class="diel-row">
          <span class="diel-lab">Counted losses only (ohmic + viscous)</span>
          <span class="diel-track"><span class="diel-fill teal" id="diel-base-bar"></span></span>
          <span class="diel-num" id="diel-base-num"></span>
        </div>
        <div class="diel-row">
          <span class="diel-lab">&hellip; if Ta&#8322;O&#8325; dielectric loss (tan &delta; &asymp; 0.01) is also counted</span>
          <span class="diel-track"><span class="diel-fill red" id="diel-loss-bar"></span></span>
          <span class="diel-num" id="diel-loss-num"></span>
        </div>
      </div>
      <p class="diel-note" id="diel-note"></p>
    </div>
    <p class="sankey-foot" id="energy-note"></p>
    <span class="source-tag" id="energy-source"></span>
  </div>
</section>

<!-- ====================== RED-TEAM SCOREBOARD ====================== -->
<section>
  <p class="eyebrow" data-reveal>We red-teamed our own idea</p>
  <h2 data-reveal id="score-title"></h2>
  <p class="section-lead" data-reveal id="score-lead"></p>
  <div class="score-counts" id="score-counts"></div>
  <p class="section-lead" data-reveal style="font-size:0.95rem">Tap a card to see the verdict, the disclosure status, and how strongly the critique stands behind it.</p>
  <div class="obj-grid" id="obj-grid"></div>
  <p class="score-link"><a id="score-fulllink" href="">Read the full adversarial critique &rarr;</a> <span id="score-tally" class="chart-caption" style="display:inline"></span></p>
</section>

<!-- ====================== CLAIMS SPLIT ====================== -->
<section>
  <p class="eyebrow" data-reveal>Two very different kinds of claim</p>
  <h2 data-reveal id="claims-title"></h2>
  <p class="section-lead" data-reveal id="claims-lead"></p>
  <div class="claims-grid" data-reveal>
    <div class="claims-col by-con"><h3 id="bycon-head"></h3><ul id="bycon-list"></ul></div>
    <div class="claims-col cond"><h3 id="cond-head"></h3><ul id="cond-list"></ul></div>
  </div>
</section>

<!-- ====================== BEFORE / AFTER ====================== -->
<section>
  <p class="eyebrow" data-reveal>Categorical, not incremental</p>
  <h2 data-reveal>Conventional today vs. RIMT if validated</h2>
  <p class="section-lead" data-reveal>RIMT doesn't propose a better propeller &mdash; it proposes a different mechanism. Each row is tagged by how sure we can be of the RIMT side.</p>
  <div class="ba-grid" id="before-after"></div>
</section>

<!-- ====================== APPLICATIONS ====================== -->
<section>
  <p class="eyebrow" data-reveal>Where it would fit &mdash; if validated</p>
  <h2 data-reveal>Natural early adopters</h2>
  <p class="section-lead" data-reveal>These are about <em>fit</em>, not proven performance. Click a card for the deeper story.</p>
  <div class="app-grid" id="app-grid"></div>
  <div class="chart-container" data-reveal style="margin-top:26px">
    <h3 id="quadrant-title"></h3>
    <p class="chart-caption" id="quadrant-caption"></p>
    <div id="quadrant" class="chart-canvas tall"></div>
    <span class="source-tag" id="quadrant-source"></span>
  </div>
</section>

<!-- ====================== ACOUSTIC ====================== -->
<section>
  <p class="eyebrow" data-reveal>Projected from source elimination &mdash; not measured</p>
  <h2 data-reveal>The acoustic story</h2>
  <p class="section-lead" data-reveal>Remove propeller cavitation by construction and what is left is the hull-flow noise of the displacement hull. The RIMT curve is a projection, not a measurement.</p>
  <div class="chart-container" data-reveal>
    <h3 id="acoustic-title"></h3>
    <p class="chart-caption" id="acoustic-caption"></p>
    <div id="acoustic" class="chart-canvas"></div>
    <span class="source-tag" id="acoustic-source"></span>
  </div>
</section>

<!-- ====================== SCORECARD RADAR (technical) ====================== -->
<section data-aud="technical">
  <p class="eyebrow" data-reveal>Technical layer</p>
  <h2 data-reveal>The 20-axis scorecard</h2>
  <p class="section-lead" data-reveal>Qualitative scoring across 20 categories. RIMT scores are modelled design targets, not measurements.</p>
  <div class="chart-container" data-reveal>
    <h3 id="radar-title"></h3>
    <p class="chart-caption" id="radar-caption"></p>
    <div id="radar" class="chart-canvas tall"></div>
    <span class="source-tag" id="radar-source"></span>
  </div>
</section>

<!-- ====================== CO2 (illustrative) ====================== -->
<section>
  <p class="eyebrow" data-reveal>Illustrative sensitivity &mdash; not a forecast</p>
  <h2 data-reveal>Decarbonisation upside</h2>
  <p class="section-lead" data-reveal>If RIMT (paired with renewable grid electricity) gradually displaced a share of the world fleet to 2050. Adoption shares are stand-ins for a sensitivity sweep, not predictions.</p>
  <div class="chart-container" data-reveal>
    <h3 id="co2-title"></h3>
    <p class="chart-caption" id="co2-caption"></p>
    <div id="co2" class="chart-canvas"></div>
    <span class="source-tag" id="co2-source"></span>
  </div>
</section>

<!-- ====================== VALIDATION PATH ====================== -->
<section>
  <p class="eyebrow" data-reveal>The cheap experiments that would settle it</p>
  <h2 data-reveal>A falsification roadmap, not a product plan</h2>
  <p class="section-lead" data-reveal>The decisive early step is cheap on the scale of marine R&amp;D: a torsion-balance thrust measurement that would confirm or kill the 50 N m&#8315;&#178; claim outright.</p>
  <div class="chart-container" data-reveal>
    <div class="staircase" id="staircase"></div>
    <div class="staircase-axis" id="staircase-axis"></div>
    <p class="chart-caption" style="margin-top:16px">Order-of-magnitude planning estimates only. Each milestone embeds a research work-package listed in WP &sect;6.</p>
  </div>
</section>

<!-- ====================== CAVEAT + CTA ====================== -->
<section>
  <p class="eyebrow" data-reveal>The honest caveat</p>
  <h2 data-reveal>Build it, test it, publish even if it fails</h2>
  <div class="caveat" id="caveat" data-reveal></div>
  <div class="cta-row" data-reveal>
    <a class="cta primary" id="cta-critique" href="">Read the adversarial critique</a>
    <a class="cta" id="cta-github" href="" target="_blank">GitHub repository</a>
    <a class="cta" id="cta-doi" href="" target="_blank">DOI (Zenodo)</a>
  </div>
</section>

<footer>
  <p><strong>RIMT &mdash; Resonant Ionic Momentum Transfer</strong> &middot; Project Leviathan</p>
  <p>Released by <span id="footer-author"></span> under <a href="https://creativecommons.org/licenses/by-sa/4.0/" target="_blank">CC BY-SA 4.0</a> &middot; first-order analytical concept, TRL 2</p>
  <p class="links">
    <a id="link-doi" href="" target="_blank">DOI</a> &middot;
    <a id="link-github" href="" target="_blank">GitHub</a> &middot;
    <a id="link-whitepaper" href="">Whitepaper</a> &middot;
    <a id="link-comparison" href="">Comparison</a> &middot;
    <a id="link-critique" href="">Critique</a> &middot;
    <a id="link-simulation" href="">Simulation</a>
  </p>
</footer>

<!-- ====================== TIER LEGEND MODAL ====================== -->
<div class="tier-legend" id="tier-legend" role="dialog" aria-modal="true" aria-label="Evidence key">
  <div class="tier-legend-box">
    <button class="modal-close" id="legend-close" aria-label="Close">&times;</button>
    <h3 id="legend-title"></h3>
    <p class="lead" id="legend-note"></p>
    <div id="legend-rows"></div>
  </div>
</div>


<!-- ====================== SCRIPTS ====================== -->
<script src="https://cdn.jsdelivr.net/npm/echarts@5/dist/echarts.min.js"></script>

<script>
"use strict";

// Canonical data injected at build time by build_infographic.py
const DATA = __INFOGRAPHIC_DATA_JSON__;

const REDUCED = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
const $ = (id) => document.getElementById(id);
const esc = (s) => String(s == null ? "" : s);

// ---------- evidence tiers ----------
const TIERS = {};
DATA.evidence_tiers.tiers.forEach(t => { TIERS[t.id] = t; });
function chipHTML(id) {
  const t = TIERS[id];
  if (!t) return "";
  return `<span class="tier-dot" style="--tc:${t.colour}" title="${esc(t.label)} — ${esc(t.meaning)}" aria-label="${esc(t.label)}"></span>`;
}

// ---------- audience toggle ----------
function setAudience(mode) {
  document.body.classList.toggle("aud-technical", mode === "technical");
  document.body.classList.toggle("aud-public", mode !== "technical");
  $("aud-public").setAttribute("aria-pressed", String(mode !== "technical"));
  $("aud-technical").setAttribute("aria-pressed", String(mode === "technical"));
  // Newly revealed technical-only sections hold [data-reveal] elements the
  // IntersectionObserver never saw (no layout while hidden). Force them visible
  // and resize the ECharts instances that were initialised at zero size.
  if (mode === "technical") {
    document.querySelectorAll('[data-aud="technical"] [data-reveal]').forEach(el => el.classList.add("is-in"));
  }
  setTimeout(resizeAllCharts, 60);
}
$("aud-public").addEventListener("click", () => setAudience("public"));
$("aud-technical").addEventListener("click", () => setAudience("technical"));
setAudience(DATA.audience && DATA.audience.default === "technical" ? "technical" : "public");

// ---------- tier legend ----------
$("legend-title").textContent = DATA.evidence_tiers.legend_title;
$("legend-note").textContent = DATA.evidence_tiers.note;
$("legend-rows").innerHTML = DATA.evidence_tiers.tiers.map(t => `
  <div class="tier-row">
    <span class="dot" style="background:${t.colour}"></span>
    <div>
      <div class="tname" style="color:${t.colour}">${esc(t.label)}</div>
      <div class="tmean">${esc(t.meaning)}</div>
      <div class="tex">e.g. ${esc(t.examples)}</div>
    </div>
  </div>`).join("");
function openLegend() { $("tier-legend").classList.add("active"); }
function closeLegend() { $("tier-legend").classList.remove("active"); }
$("legend-open").addEventListener("click", openLegend);
$("legend-close").addEventListener("click", closeLegend);
$("tier-legend").addEventListener("click", e => { if (e.target.id === "tier-legend") closeLegend(); });

// ---------- hero ----------
$("hero-q").textContent = DATA.hero.question;
$("hero-sub-public").textContent = DATA.hero.subtitle_public;
$("hero-sub-technical").textContent = DATA.hero.subtitle_technical;
$("hero-badges").innerHTML = DATA.hero.badges
  .map((b, i) => `<span class="badge b${i}">${esc(b)}</span>`).join("");
$("hero-cta-paper").href = DATA.links.doi;
$("hero-cta-critique").href = DATA.links.critique;
// subtle ion field
if (!REDUCED) {
  let html = "";
  for (let i = 0; i < 16; i++) {
    const top = Math.random() * 100, dur = 7 + Math.random() * 8, delay = -Math.random() * 12;
    html += `<span class="ion" style="top:${top}%;left:0;animation-duration:${dur}s;animation-delay:${delay}s"></span>`;
  }
  $("ionfield").innerHTML = html;
}

// ---------- mechanism ----------
const mech = DATA.mechanism_animation;
$("mech-title").textContent = mech.title;
$("mech-intro-public").textContent = mech.intro_public;
$("mech-intro-technical").textContent = mech.intro_technical;
$("mech-params").innerHTML = mech.params
  .map(p => `<span class="mech-param"><b>${esc(p.symbol)}</b> = ${esc(p.value)}</span>`).join("");
$("mech-note").textContent = mech.honest_note;

// ---------- alpha explorer ----------
const FR = DATA.framing, EM = FR.eta_model, AB = FR.alpha_band;
const CEIL = FR.propeller_ceiling_pct;
function etaOf(alpha) {
  const pohm = EM.p_ohm_at_nominal_w_m2 * (EM.alpha_nominal / alpha);
  return 100 * EM.p_useful_w_m2 / (EM.p_useful_w_m2 + pohm + EM.p_visc_w_m2);
}
function pohmOf(alpha) { return EM.p_ohm_at_nominal_w_m2 * (EM.alpha_nominal / alpha); }
const LO = Math.log10(AB.min), HI = Math.log10(AB.max);
const sliderToAlpha = (s) => Math.pow(10, LO + (HI - LO) * s / 1000);
const alphaToSlider = (a) => Math.round(1000 * (Math.log10(a) - LO) / (HI - LO));
function fmtAlpha(a) {
  const e = Math.floor(Math.log10(a));
  const m = a / Math.pow(10, e);
  return `${m.toFixed(2)}×10` + sup(e);
}
function sup(n) {
  const map = {"-":"⁻","0":"⁰","1":"¹","2":"²","3":"³","4":"⁴","5":"⁵","6":"⁶","7":"⁷","8":"⁸","9":"⁹"};
  return String(n).split("").map(c => map[c] || c).join("");
}
function nearestMarker(a) {
  let best = null, bd = Infinity;
  (DATA.alpha_explorer.markers || []).forEach(m => {
    const d = Math.abs(Math.log10(m.alpha) - Math.log10(a));
    if (d < bd) { bd = d; best = m; }
  });
  return best;
}
$("alpha-title").textContent = DATA.alpha_explorer.title;
$("alpha-lead-public").textContent = DATA.alpha_explorer.lead_public;
$("alpha-lead-technical").textContent = DATA.alpha_explorer.lead_technical;
$("alpha-callout").textContent = DATA.alpha_explorer.callout;
$("alpha-scale-min").textContent = "weaker coupling  α = " + fmtAlpha(AB.min);
$("alpha-scale-max").textContent = "α = " + fmtAlpha(AB.max) + "  stronger";
$("gauge-ceiling").style.left = CEIL + "%";
const slider = $("alpha-slider");
function renderAlpha() {
  const a = sliderToAlpha(+slider.value);
  const eta = etaOf(a);
  const above = eta >= CEIL;
  const col = above ? "var(--teal)" : "var(--amber)";
  $("alpha-eta-val").textContent = eta.toFixed(0);
  $("alpha-eta").style.color = col;
  $("gauge-fill").style.width = Math.max(0, Math.min(100, eta)) + "%";
  $("gauge-fill").style.background = above
    ? "linear-gradient(90deg,#26c6da,#4dd0e1)"
    : "linear-gradient(90deg,#ef5350,#ffb74d)";
  $("alpha-vs").innerHTML = above
    ? `above the ${FR.propeller_ceiling_range}% propeller ceiling ${chipHTML("conditional")}`
    : `below the ${FR.propeller_ceiling_range}% propeller ceiling ${chipHTML(eta <= AB.eta_at_literature_min + 1 ? "contested" : "conditional")}`;
  $("alpha-val").textContent = fmtAlpha(a);
  $("alpha-pohm").textContent = pohmOf(a).toFixed(0) + " W·m⁻²";
  const mk = nearestMarker(a);
  $("alpha-marker").innerHTML = mk ? `near: <em>${esc(mk.label)}</em> ${chipHTML(mk.evidence_tier)}` : "";
}
// Framing flip: floor_disclosed mode (headline_efficiency set) leads with the floor.
const initialAlpha = (FR.headline_efficiency != null) ? AB.min : AB.nominal;
slider.value = String(alphaToSlider(initialAlpha));
slider.addEventListener("input", renderAlpha);
renderAlpha();

// ---------- energy section text ----------
const EF = DATA.figures.energy_chain;
const DB = (FR.show_dielectric_branch && EF.dielectric_branch) ? EF.dielectric_branch : null;
let energyLead = "Track one unit of stored energy through each stack. The conventional chain pays its big combustion loss on screen; RIMT's final figure is the conditional " + AB.eta_nominal + "% tile (≈ 80% battery-to-thrust) only if the coupling holds.";
if (DB) energyLead += " And the tile figure itself carries a further sensitivity — the omitted Ta₂O₅ dielectric loss, shown below.";
$("energy-lead").textContent = energyLead;
$("energy-note").textContent = EF.note;
$("energy-source").textContent = "Source: " + EF.source;
// tan δ dielectric-loss sensitivity, rendered at its correct tile boundary (83 % → ≈41 %).
if (DB) {
  $("diel-base-bar").style.width = AB.eta_nominal + "%";
  $("diel-base-num").textContent = AB.eta_nominal + "%";
  $("diel-loss-bar").style.width = DB.eta_with_loss_pct + "%";
  $("diel-loss-num").textContent = "≈" + DB.eta_with_loss_pct + "%";
  $("diel-note").textContent = DB.note;
  $("diel-dot").innerHTML = chipHTML(DB.evidence_tier);
  $("diel-sens").hidden = false;
}

// ---------- scoreboard ----------
const CS = DATA.critique_scoreboard;
$("score-title").textContent = CS.title;
$("score-lead").textContent = CS.lead;
$("score-tally").textContent = CS.tally_note;
$("score-counts").innerHTML = CS.counts
  .map(c => `<div class="score-tile"><div class="n" style="color:${c.colour}">${c.count}</div><div class="l">${esc(c.label)}</div></div>`).join("");
function verdictClass(v) {
  const s = v.toLowerCase();
  if (s.indexOf("fatal") >= 0) return "fatal";
  if (s.indexOf("open") >= 0) return "open";
  return "wounded";
}
$("obj-grid").innerHTML = CS.featured.map((o, i) => `
  <div class="flip" data-flip="${i}" role="button" tabindex="0" aria-label="${esc(o.objection)} — tap to flip">
    <div class="flip-inner">
      <div class="flip-face flip-front">
        <div class="ref">${esc(o.ref)} ${chipHTML(o.evidence_tier)}</div>
        <div class="obj">${esc(o.objection)}</div>
        <div class="verdict ${verdictClass(o.verdict)}">Verdict: ${esc(o.verdict)}</div>
        <div class="hint">tap for detail &#8635;</div>
      </div>
      <div class="flip-face flip-back">
        <div class="det">${esc(o.detail)}</div>
        <div class="meta"><b>Status:</b> ${esc(o.status)}<br><b>Confidence:</b> ${esc(o.confidence)}</div>
      </div>
    </div>
  </div>`).join("");
function toggleFlip(el) { el.classList.toggle("flipped"); }
document.querySelectorAll(".flip").forEach(el => {
  el.addEventListener("click", () => toggleFlip(el));
  el.addEventListener("keydown", e => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); toggleFlip(el); } });
});
$("score-fulllink").href = CS.link;
$("score-fulllink").textContent = CS.link_label;

// ---------- claims split ----------
const CL = DATA.claims_split;
$("claims-title").textContent = CL.title;
$("claims-lead").textContent = CL.lead;
$("bycon-head").innerHTML = esc(CL.by_construction.heading) + " " + chipHTML(CL.by_construction.evidence_tier);
$("bycon-list").innerHTML = CL.by_construction.items.map(it => `<li>${chipHTML("architectural")}<span>${esc(it)}</span></li>`).join("");
$("cond-head").innerHTML = esc(CL.conditional_on_physics.heading) + " " + chipHTML(CL.conditional_on_physics.evidence_tier);
$("cond-list").innerHTML = CL.conditional_on_physics.items.map(it => `<li>${chipHTML(it.evidence_tier)}<span>${esc(it.claim)}</span></li>`).join("");

// ---------- before / after ----------
$("before-after").innerHTML = DATA.before_after.map(row => `
  <div class="ba-row">
    <div class="ba-card conventional">${esc(row.conventional)}</div>
    <div class="ba-aspect">${esc(row.aspect)} ${chipHTML(row.evidence_tier)}</div>
    <div class="ba-card rimt">${esc(row.rimt)}</div>
  </div>`).join("");

// ---------- application cards (monochrome icon flip cards) ----------
const APP_ICONS = {
  submarine: '<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6 36c0-6 9-10 22-10h12c9 0 19 3 19 10s-10 10-19 10H28C15 46 6 42 6 36z"/><path d="M30 26v-7h6v7"/><line x1="33" y1="19" x2="33" y2="12"/><path d="M59 31l5-3v16l-5-3"/><circle cx="22" cy="36" r="2.2" fill="currentColor" stroke="none"/><circle cx="32" cy="36" r="2.2" fill="currentColor" stroke="none"/><circle cx="42" cy="36" r="2.2" fill="currentColor" stroke="none"/></svg>',
  whale: '<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M5 34c5-9 16-14 28-12 8 1 14 6 17 12l9-4-4 9 4 9-9-4c-4 5-11 8-19 8"/><path d="M31 47c-2 5-8 7-8 7s2-5 1-9"/><circle cx="20" cy="31" r="1.7" fill="currentColor" stroke="none"/></svg>',
  canal_boat: '<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M5 38h54l-6 9H11z"/><rect x="21" y="25" width="26" height="13" rx="2"/><line x1="29" y1="25" x2="29" y2="38"/><line x1="37" y1="25" x2="37" y2="38"/><path d="M2 52c4 0 4-3 8-3s4 3 8 3 4-3 8-3 4 3 8 3 4-3 8-3 4 3 8 3"/></svg>',
  tug: '<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M7 38h45l-6 9H13z"/><rect x="25" y="20" width="17" height="18" rx="2"/><rect x="30" y="11" width="6" height="9"/><line x1="15" y1="38" x2="15" y2="29"/><path d="M2 52c4 0 4-3 8-3s4 3 8 3 4-3 8-3 4 3 8 3 4-3 8-3 4 3 8 3"/></svg>',
  rc: '<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><rect x="11" y="27" width="42" height="24" rx="6"/><circle cx="24" cy="39" r="4"/><circle cx="40" cy="39" r="4"/><line x1="19" y1="27" x2="19" y2="15"/><circle cx="19" cy="13" r="2.2" fill="currentColor" stroke="none"/><path d="M45 21c3-3 6-4 9-3"/></svg>'
};
const iconSVG = (name) => APP_ICONS[name] || "";
$("app-grid").innerHTML = DATA.where_it_shines.map((app, i) => `
  <div class="flip app-flip" data-idx="${i}" role="button" tabindex="0" aria-label="${esc(app.title)} — tap for detail">
    <div class="flip-inner">
      <div class="flip-face flip-front app-front">
        <div class="app-icon">${iconSVG(app.icon)}</div>
        <h3>${esc(app.title)}</h3>
        <p class="summary">${esc(app.summary)}</p>
        <div class="hint">tap for detail &#8635;</div>
      </div>
      <div class="flip-face flip-back app-back">
        <div class="det">${esc(app.detail)}</div>
        <div class="meta">Source: ${esc(app.source)}</div>
      </div>
    </div>
  </div>`).join("");
document.querySelectorAll(".app-flip").forEach(el => {
  const fire = () => el.classList.toggle("flipped");
  el.addEventListener("click", fire);
  el.addEventListener("keydown", e => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); fire(); } });
});
document.addEventListener("keydown", e => { if (e.key === "Escape") closeLegend(); });

// ---------- staircase (validation path) ----------
const stair = $("staircase"), axis = $("staircase-axis");
const spends = DATA.build_path.map(b => b.spend_usd_m);
const minLog = Math.log10(Math.min(...spends)), maxLog = Math.log10(Math.max(...spends));
const logRange = (maxLog - minLog) || 1;
DATA.build_path.forEach(step => {
  const div = document.createElement("div");
  const isKey = /torsion/i.test(step.milestone);
  div.className = "step" + (isKey ? " key" : "");
  const norm = (Math.log10(step.spend_usd_m) - minLog) / logRange;
  div.style.height = Math.max(norm * 100, 18) + "%";
  const spendStr = step.spend_usd_m < 1 ? `$${step.spend_usd_m * 1000} k` : `$${step.spend_usd_m} M`;
  div.innerHTML = `${isKey ? '<div class="badge-key">decisive test</div>' : ""}
    <div class="year">Year ${step.year}</div>
    <div class="label">${esc(step.milestone)}</div>
    <div class="spend">${spendStr} cum.</div>`;
  div.title = step.scale;
  stair.appendChild(div);
  const cell = document.createElement("div");
  cell.style.flex = "1"; cell.style.textAlign = "center"; cell.textContent = "Y" + step.year;
  axis.appendChild(cell);
});

// ---------- caveat + links ----------
$("caveat").textContent = DATA.caveat;
const L = DATA.links;
$("footer-author").textContent = DATA.doc_meta.author;
[["cta-critique", L.critique], ["cta-github", L.github], ["cta-doi", L.doi],
 ["link-doi", L.doi], ["link-github", L.github], ["link-whitepaper", L.whitepaper],
 ["link-comparison", L.comparison], ["link-critique", L.critique], ["link-simulation", L.simulation]
].forEach(([id, href]) => { if ($(id)) $(id).href = href || "#"; });

// ============================================================
// ECharts
// ============================================================
const ECHARTS_TEXT = "#e7eef5", ECHARTS_MUTED = "#90a4ae", ECHARTS_GRID = "rgba(255,255,255,0.06)";
const CATEGORY_COLOURS = { hobby:"#ffb74d", recreational:"#ba68c8", conservation:"#4dd0e1", commercial:"#81c784", defence:"#ef5350" };
const CHARTS = [];
function mkChart(id) {
  const el = $(id);
  if (!el) return null;
  const c = echarts.init(el, null, { renderer: "svg" });
  CHARTS.push(c);
  return c;
}
function resizeAllCharts() { CHARTS.forEach(c => { try { c.resize(); } catch (e) {} }); }
function commonOptions() {
  return { backgroundColor: "transparent", textStyle: { color: ECHARTS_TEXT, fontFamily: "Inter, sans-serif" },
           legend: { textStyle: { color: ECHARTS_TEXT }, top: 8 } };
}

// ----- Sankey (energy) -----
function buildChainSankey(elId, stages, finalColor) {
  const c = mkChart(elId);
  if (!c) return;
  const nodes = [], links = [], lossColor = "#ef5350";
  stages.forEach((s, i) => {
    nodes.push({ name: s.label, itemStyle: { color: i === stages.length - 1 ? finalColor : "#4dd0e1" } });
  });
  for (let i = 1; i < stages.length; i++) {
    const prev = stages[i - 1], cur = stages[i];
    links.push({ source: prev.label, target: cur.label, value: cur.retained });
    const loss = +(prev.retained - cur.retained).toFixed(2);
    if (loss > 0) {
      const lname = "loss " + i + " (−" + loss + "%)";
      nodes.push({ name: lname, itemStyle: { color: lossColor } });
      links.push({ source: prev.label, target: lname, value: loss, lineStyle: { color: lossColor, opacity: 0.25 } });
    }
  }
  // The tan δ dielectric-loss sensitivity is NOT spliced into this full-chain
  // Sankey: eta_with_loss (≈41 %) is a tile-boundary figure, while the final node
  // here is the ≈80 % full battery-to-thrust chain. Mixing the two boundaries
  // would misstate the number, so the sensitivity is shown separately at its
  // correct tile boundary (83 % → ≈41 %) in the #diel-sens block above.
  c.setOption({
    ...commonOptions(),
    tooltip: { trigger: "item", backgroundColor: "rgba(16,40,65,0.95)", borderColor: "#4dd0e1", textStyle: { color: "#fff" },
               formatter: (p) => p.dataType === "edge" ? `${p.data.source} &rarr; ${p.data.target}: ${p.data.value}%` : `${p.name}` },
    series: [{
      type: "sankey", left: 8, right: 110, top: 12, bottom: 12,
      nodeWidth: 12, nodeGap: 10, draggable: false,
      label: { color: ECHARTS_TEXT, fontSize: 10, formatter: (p) => p.name.replace(/ \(.*\)$/, "") },
      lineStyle: { color: "gradient", opacity: 0.4, curveness: 0.5 },
      data: nodes, links: links
    }]
  });
}
buildChainSankey("sankey-conv", EF.conventional.stages, "#b0bec5");
buildChainSankey("sankey-rimt", EF.rimt.stages, "#ffb74d");

// ----- Application quadrant -----
const qFig = DATA.figures.application_quadrant;
$("quadrant-title").textContent = qFig.title;
$("quadrant-caption").textContent = qFig.caption;
$("quadrant-source").textContent = "Source: " + qFig.source;
const quadrantChart = mkChart("quadrant");
if (quadrantChart) quadrantChart.setOption({
  ...commonOptions(),
  tooltip: { trigger: "item", backgroundColor: "rgba(16,40,65,0.95)", borderColor: "#4dd0e1", textStyle: { color: "#fff" },
             formatter: (p) => `<strong>${p.data.name}</strong><br/>Value to customer: ${p.data.value[0]}/10<br/>Risk tolerance: ${p.data.value[1]}/10` },
  xAxis: { name: qFig.axis_x_label, nameLocation: "middle", nameGap: 36, nameTextStyle: { color: ECHARTS_TEXT, fontSize: 12 },
           min: 0, max: 10.5, axisLine: { lineStyle: { color: ECHARTS_MUTED } }, axisLabel: { color: ECHARTS_MUTED }, splitLine: { lineStyle: { color: ECHARTS_GRID } } },
  yAxis: { name: qFig.axis_y_label, nameLocation: "middle", nameGap: 50, nameTextStyle: { color: ECHARTS_TEXT, fontSize: 12 },
           min: 0, max: 10.5, axisLine: { lineStyle: { color: ECHARTS_MUTED } }, axisLabel: { color: ECHARTS_MUTED }, splitLine: { lineStyle: { color: ECHARTS_GRID } } },
  series: [{
    type: "scatter", symbolSize: 18,
    data: qFig.points.map(p => ({ value: [p.x, p.y], name: p.name, itemStyle: { color: CATEGORY_COLOURS[p.category] || "#fff" } })),
    label: { show: true, position: "right", color: "#e7eef5", fontSize: 11, formatter: (p) => p.data.name },
    markArea: { silent: true, itemStyle: { color: "rgba(255,183,77,0.10)", borderColor: "rgba(255,183,77,0.4)", borderWidth: 1 },
                data: [[{ name: "Natural early adopters", xAxis: 6, yAxis: 5 }, { xAxis: 10.5, yAxis: 10.5 }]],
                label: { show: true, position: "insideTopRight", color: "#ffb74d", fontSize: 11, fontWeight: 600 } }
  }]
});

// ----- Scorecard radar -----
const rFig = DATA.figures.scorecard_radar;
$("radar-title").textContent = rFig.title;
$("radar-caption").textContent = rFig.caption;
$("radar-source").textContent = "Source: " + rFig.source;
const radarChart = mkChart("radar");
if (radarChart) radarChart.setOption({
  ...commonOptions(),
  tooltip: { trigger: "item" },
  legend: { data: ["Conventional", "RIMT (modelled)"], textStyle: { color: ECHARTS_TEXT }, top: 8 },
  radar: { indicator: rFig.axes.map(a => ({ name: a.name, max: 5 })), shape: "polygon", radius: "68%",
           axisName: { color: ECHARTS_TEXT, fontSize: 10 }, splitLine: { lineStyle: { color: "rgba(255,255,255,0.08)" } },
           splitArea: { areaStyle: { color: ["rgba(255,255,255,0.015)", "rgba(255,255,255,0.04)"] } }, axisLine: { lineStyle: { color: "rgba(255,255,255,0.18)" } } },
  series: [{ type: "radar", data: [
    { value: rFig.axes.map(a => a.conventional), name: "Conventional", symbol: "circle", symbolSize: 5, lineStyle: { color: "#b0bec5", width: 2 }, itemStyle: { color: "#b0bec5" }, areaStyle: { color: "rgba(176,190,197,0.22)" } },
    { value: rFig.axes.map(a => a.rimt), name: "RIMT (modelled)", symbol: "circle", symbolSize: 5, lineStyle: { color: "#4dd0e1", width: 2 }, itemStyle: { color: "#4dd0e1" }, areaStyle: { color: "rgba(77,208,225,0.32)" } }
  ] }]
});

// ----- CO2 sensitivity -----
const cFig = DATA.figures.co2_sensitivity;
$("co2-title").textContent = cFig.title;
$("co2-caption").textContent = cFig.caption;
$("co2-source").textContent = "Source: " + cFig.source;
const rimtDisplaced = cFig.years.map((y, i) => +(cFig.baseline_gt_co2[i] * cFig.rimt_share_pct[i] / 100).toFixed(3));
const co2Chart = mkChart("co2");
if (co2Chart) co2Chart.setOption({
  ...commonOptions(),
  tooltip: { trigger: "axis", backgroundColor: "rgba(16,40,65,0.95)", borderColor: "#4dd0e1", textStyle: { color: "#fff" } },
  legend: { data: ["Baseline (no action)", "IMO target trajectory", "Avoided by RIMT-share"], textStyle: { color: ECHARTS_TEXT }, top: 8 },
  grid: { left: 70, right: 30, top: 60, bottom: 50, containLabel: true },
  xAxis: { type: "category", data: cFig.years, axisLabel: { color: ECHARTS_MUTED }, axisLine: { lineStyle: { color: ECHARTS_MUTED } } },
  yAxis: { type: "value", name: "Gt CO2 / yr", nameTextStyle: { color: ECHARTS_TEXT }, axisLabel: { color: ECHARTS_MUTED }, splitLine: { lineStyle: { color: ECHARTS_GRID } } },
  series: [
    { name: "Baseline (no action)", type: "line", smooth: true, data: cFig.baseline_gt_co2, lineStyle: { color: "#ef5350", type: "dashed", width: 2 }, itemStyle: { color: "#ef5350" } },
    { name: "IMO target trajectory", type: "line", smooth: true, data: cFig.imo_target_gt_co2, lineStyle: { color: "#ffb74d", width: 2 }, itemStyle: { color: "#ffb74d" }, areaStyle: { color: "rgba(255,183,77,0.12)" } },
    { name: "Avoided by RIMT-share", type: "line", smooth: true, data: rimtDisplaced, lineStyle: { color: "#4dd0e1", width: 3 }, itemStyle: { color: "#4dd0e1" }, areaStyle: { color: "rgba(77,208,225,0.25)" } }
  ]
});

// ----- Acoustic -----
const aFig = DATA.figures.acoustic_spectrum;
$("acoustic-title").textContent = aFig.title;
$("acoustic-caption").textContent = aFig.caption;
$("acoustic-source").textContent = "Source: " + aFig.source;
const acousticChart = mkChart("acoustic");
const whaleColours = ["rgba(186,104,200,0.18)", "rgba(77,208,225,0.16)", "rgba(255,183,77,0.18)", "rgba(129,199,132,0.18)"];
if (acousticChart) acousticChart.setOption({
  ...commonOptions(),
  tooltip: { trigger: "axis", backgroundColor: "rgba(16,40,65,0.95)", borderColor: "#4dd0e1", textStyle: { color: "#fff" },
             formatter: (params) => { const lines = [`<strong>${params[0].axisValueLabel} Hz</strong>`]; params.forEach(p => lines.push(`${p.marker} ${p.seriesName}: ${p.value[1]} dB`)); return lines.join("<br/>"); } },
  legend: { data: ["Container ship", "Electric small vessel", "RIMT (projected)"], textStyle: { color: ECHARTS_TEXT }, top: 8 },
  grid: { left: 70, right: 30, top: 60, bottom: 60, containLabel: true },
  xAxis: { type: "log", name: "Frequency (Hz)", nameLocation: "middle", nameGap: 36, nameTextStyle: { color: ECHARTS_TEXT },
           axisLabel: { color: ECHARTS_MUTED, formatter: (v) => v >= 1000 ? (v / 1000) + "k" : v }, splitLine: { lineStyle: { color: ECHARTS_GRID } } },
  yAxis: { type: "value", name: "dB re 1 uPa @ 1 m", nameTextStyle: { color: ECHARTS_TEXT }, min: 60, max: 200, axisLabel: { color: ECHARTS_MUTED }, splitLine: { lineStyle: { color: ECHARTS_GRID } } },
  series: [
    { name: "Container ship", type: "line", smooth: true, data: aFig.freq_hz.map((f, i) => [f, aFig.container_ship_db[i]]), lineStyle: { color: "#ef5350", width: 2 }, itemStyle: { color: "#ef5350" } },
    { name: "Electric small vessel", type: "line", smooth: true, data: aFig.freq_hz.map((f, i) => [f, aFig.electric_small_vessel_db[i]]), lineStyle: { color: "#b0bec5", width: 2 }, itemStyle: { color: "#b0bec5" } },
    { name: "RIMT (projected)", type: "line", smooth: true, data: aFig.freq_hz.map((f, i) => [f, aFig.rimt_projected_db[i]]), lineStyle: { color: "#4dd0e1", width: 3 }, itemStyle: { color: "#4dd0e1" },
      markArea: { silent: true, label: { show: true, position: "insideTop", color: "rgba(255,255,255,0.6)", fontSize: 10 },
                  data: aFig.whale_bands.map((band, i) => [{ name: band.name, xAxis: band.min_hz, itemStyle: { color: whaleColours[i % whaleColours.length] } }, { xAxis: band.max_hz }]) } }
  ]
});

// ============================================================
// Reveals (IntersectionObserver — robust; never leaves content hidden) + resize
// ============================================================
(function setupReveals() {
  // Hero entrance is pure CSS (see @keyframes heroIn) so it can never strand
  // content invisible. Section reveals use IntersectionObserver below.
  const els = Array.from(document.querySelectorAll("[data-reveal]"));
  // Only hide-then-reveal when we can guarantee a reveal path (IO present, motion ok).
  if (!REDUCED && "IntersectionObserver" in window) {
    document.documentElement.classList.add("has-reveal");
    const io = new IntersectionObserver((entries) => {
      entries.forEach(e => { if (e.isIntersecting) { e.target.classList.add("is-in"); io.unobserve(e.target); } });
    }, { threshold: 0.06, rootMargin: "0px 0px -4% 0px" });
    els.forEach(el => io.observe(el));
    // Safety net: never let content stay hidden, whatever the scroll quirks.
    setTimeout(() => els.forEach(el => el.classList.add("is-in")), 4500);
  }
})();
window.addEventListener("resize", resizeAllCharts);
window.addEventListener("beforeprint", () => { document.querySelectorAll("[data-reveal]").forEach(el => el.classList.add("is-in")); resizeAllCharts(); });
</script>
</body>
</html>
"""


if __name__ == "__main__":
    main()
