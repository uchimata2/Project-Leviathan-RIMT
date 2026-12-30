#!/usr/bin/env python3
"""
build_infographic.py — regenerate the RIMT interactive infographic (v4 "Illustrated Companion").

Pipeline:  RIMT-infographic-data.md (canonical JSON)  +  template.html
           --> validate --> inject --> RIMT-infographic.html

Single source of truth = the ```json block in the data MD. The template owns all
layout / animation code and contains the placeholder __RIMT_DATA__.

Stdlib only. Run:  python build_infographic.py
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA_MD = HERE / "RIMT-infographic-data.md"
TEMPLATE = HERE / "template.html"
OUT = HERE / "RIMT-infographic.html"
PLACEHOLDER = "__RIMT_DATA__"

KNOWN_TIERS = {"live", "historical", "durable", "external", "hypothesised"}

# Conveyor-belt theorem, WP §4.4.4 corollary 1 as corrected in v2.1: U_max = v_slip.
CEILING_FACTOR = 1


def fail(msg):
    print(f"  [FAIL] {msg}")
    sys.exit(1)


def extract_json(md_text):
    m = re.search(r"```json\s*\n(.*?)\n```", md_text, re.DOTALL)
    if not m:
        fail("no ```json fenced block found in the data MD")
    try:
        return json.loads(m.group(1))
    except json.JSONDecodeError as e:
        fail(f"data JSON does not parse: {e}")


def validate(data, template):
    checks = []

    # 1. evidence tiers complete
    tiers = {t["id"] for t in data["evidence_tiers"]}
    if tiers != KNOWN_TIERS:
        fail(f"evidence tiers {tiers} != expected {KNOWN_TIERS}")
    checks.append("all 5 evidence tiers present")

    # 2. every value carries tier + note + src (provenance completeness)
    bad = [k for k, v in data["values"].items()
           if v.get("tier") not in KNOWN_TIERS or not v.get("note") or not v.get("src")]
    if bad:
        fail(f"values missing tier/note/src: {bad}")
    checks.append(f"{len(data['values'])} values fully provenanced")

    # 3. conveyor-belt invariant U_max == v_slip on every ceiling point.
    #    (v2.1 erratum E1: v2.0 enforced a factor of 2, an artefact of a
    #    linearised force balance; the exact plate balance gives 1.)
    ceil = data["interactions"]["ceiling"]
    if ceil["theorem_factor"] != CEILING_FACTOR:
        fail(f"ceiling.theorem_factor must be {CEILING_FACTOR} (U_max = v_slip)")
    for p in ceil["points"]:
        if abs(p["u"] - CEILING_FACTOR * p["v_slip"]) > 1e-12:
            fail(f"ceiling point '{p['name']}' violates U=v_slip: {p['u']} vs {CEILING_FACTOR * p['v_slip']}")
    checks.append(f"U_max=v_slip holds on all {len(ceil['points'])} ceiling points")

    # 3b. off-line reference data (machines the ceiling does not bind, drawn
    #     for scale only) must not claim a slip, or they would read as tests of it
    for r in ceil.get("references", []):
        if "v_slip" in r or not r.get("label") or r.get("tier") not in KNOWN_TIERS:
            fail(f"ceiling reference '{r.get('name')}' must carry u, label, tier and no v_slip")
    checks.append(f"{len(ceil.get('references', []))} off-line reference(s) carry no slip claim")

    # 4. registry discipline: the template must auto-tag historical chips
    #    (the 'htag' mechanism renders the v1.2 marker so no historical value shows bare)
    if "htag" not in template or "v1.2" not in template:
        fail("template lost the historical-value tagging mechanism ('htag'/'v1.2')")
    n_hist = sum(1 for v in data["values"].values() if v["tier"] == "historical")
    checks.append(f"historical-tag mechanism present ({n_hist} historical values will render wrapped)")

    # 5. placeholder present exactly once
    if template.count(PLACEHOLDER) != 1:
        fail(f"template must contain {PLACEHOLDER} exactly once (found {template.count(PLACEHOLDER)})")
    checks.append("data placeholder present")

    return checks


def main():
    if not DATA_MD.exists():
        fail(f"missing {DATA_MD.name}")
    if not TEMPLATE.exists():
        fail(f"missing {TEMPLATE.name}")

    data = extract_json(DATA_MD.read_text(encoding="utf-8"))
    template = TEMPLATE.read_text(encoding="utf-8")

    print("RIMT infographic v4 build")
    print("-" * 52)
    for c in validate(data, template):
        print(f"  [ok]  {c}")

    # compact JSON, guard against accidental </script> breakout
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    html = template.replace(PLACEHOLDER, payload)
    OUT.write_text(html, encoding="utf-8")

    print("-" * 52)
    print(f"  wrote {OUT.name}  ({len(html):,} bytes, "
          f"{len(data['chapters'])} chapters, {len(data['values'])} data points)")


if __name__ == "__main__":
    main()
