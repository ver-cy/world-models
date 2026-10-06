"""Finalize and verify only WM-SFT-010 local publication and handoff."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/"publications/wm-sft-010-runtime-compute-environment"
NOW=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
def read(path):
    return json.loads(path.read_text(encoding="utf-8"))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+"\n",encoding="utf-8")

result=read(HERE/"synthesis.result.json")
validation=read(HERE/"synthesis.validation.json")
adjudication=read(HERE/"adjudication.json")
manifest=read(PACKAGE/"publication.json")
spec=json.loads((PACKAGE/"spec.yaml").read_text(encoding="utf-8").split("\n",1)[1])
assert validation["valid"] and not adjudication["critical_conflicts"]
assert manifest["model_id"]==spec["metaModel"]["id"]=="WM-SFT-010"
assert manifest["slug"]==PACKAGE.name
assert manifest["synthesis_sha256"]==spec["publication"]["synthesisSha256"]==digest(HERE/"synthesis.result.json")
assert manifest["review_state"]=="reviewable-draft" and not manifest["canonical_publishable"]
assert manifest["providers"]==["codex"] and manifest["waived_providers"]==["claude","grok"]
assert spec["structure"]==result["structure"]
assert spec["serviceLayers"]==result["service_layers"]
assert spec["functions"]==result["functions"] and spec["composition"]==result["composition"]
assert manifest["statistics"]==validation["counts"]
assert manifest["publication_holds"]==spec["researchAdjudication"]["publicationHolds"]
freeze=read(HERE/"audit-freeze.json")
for name,expected in freeze["sha256"].items():
    assert digest(HERE/name)==expected, name
audit=read(HERE/"adjudication-run.manifest.json")
assert audit["output_sha256"]==digest(HERE/"synthesis-plan.json")
assert audit["audit_memo_sha256"]==digest(HERE/"no-tools-audit.md")
expected_checker=(ROOT/"research/runs/wm-pol-017/check_sources.py").read_text(encoding="utf-8").replace("WM-POL-017","WM-SFT-010")
assert (HERE/"check_sources.py").read_text(encoding="utf-8")==expected_checker

# Normalize publisher display punctuation without changing frozen synthesis.
page=PACKAGE/"index.html"
content=page.read_text(encoding="utf-8")
for old,new in [("\u00b7","-"),("\u2026","..."),("\u2190","&lt;-"),("\u2013","-"),("\u2014","-"),("\u2018","'"),("\u2019","'"),("\u201c",'"'),("\u201d",'"')]:
    content=content.replace(old,new)
page.write_text(content,encoding="utf-8")
agents=PACKAGE/"AGENTS.md"
text=agents.read_text(encoding="utf-8")
if "## Local package assurance" not in text:
    text+="\n## Local package assurance\n\nThis package was generated locally as a noncanonical reviewable draft. Its\npublication lifecycle field describes package generation, not remote deployment.\nCodex is the sole active provider. Claude and Grok were skipped under the owner\noverride; the separate no-tools self-audit is not independent external review.\nNo direct HTTP source request was attempted locally; status remains unmeasured.\n\nPublication holds:\n\n"+"\n".join("- "+h for h in manifest["publication_holds"])+"\n"
    agents.write_text(text,encoding="utf-8")

with (HERE/"source-verification.csv").open("w",encoding="utf-8",newline="") as handle:
    fields=["model_id","source_id","url","source_version","browser_review","direct_http_status","verification_status","notes"]
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator="\n")
    writer.writeheader()
    for source in result["sources"]:
        writer.writerow({"model_id":"WM-SFT-010","source_id":source["id"],"url":source["url"],"source_version":source["version_or_date"],"browser_review":"selected-text-reviewed-by-codex","direct_http_status":"unmeasured","verification_status":"pending-coordinator","notes":"See source-review.md for scope. No direct request attempted; run check_sources.py outside sandbox and verify substantive claims, version and applicability."})

for file in PACKAGE.iterdir():
    if file.is_file():
        body=file.read_text(encoding="utf-8")
        assert body.isascii(),file
        assert not re.search("[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]",body),file
        for token in ("Ork"+"estron","Axia"+"cracy","M"+"OS"):
            assert not re.search(r"\b"+re.escape(token)+r"\b",body,re.IGNORECASE),file
        if file.name in ("index.html","AGENTS.md"):
            assert "reviewable-draft" in body and "independent" in body.lower(),file
for file in HERE.iterdir():
    if file.is_file():
        body=file.read_text(encoding="utf-8")
        assert body.isascii(),file

report={"model_id":"WM-SFT-010","sequence":211,"checked_at":NOW,"valid":True,"critical_conflicts":0,"counts":validation["counts"],"review_state":"reviewable-draft","synthesis_sha256":digest(HERE/"synthesis.result.json"),"package_files":{file.name:digest(file) for file in PACKAGE.iterdir() if file.is_file()},"checks":["Repository schema and semantic validation","Frozen research, prompt, source and audit digests intact","Local no-tools plan validated against repository PLAN_SCHEMA","Publication identity, counts and synthesis digest match","Projected structure, services, functions and composition equal synthesis","Provider waiver and all publication holds preserved","Plain ASCII package and run content","HTTP checker matches reference except model identifier"],"direct_http_attempts":0,"http_status_measured":False,"writes_scoped_to":["research/runs/wm-sft-010/","publications/wm-sft-010-runtime-compute-environment/"]}
write(HERE/"local-package.validation.json",report)

handoff="""# WM-SFT-010 local publication handoff

Sequence 211 only is complete through local package generation.
Validation is valid with zero critical conflicts: 10 sources, 7 bundles,
14 layers, 14 findings, 56 questions, 14 artifacts and 7 proposed local functions.

Package: `publications/wm-sft-010-runtime-compute-environment/`.
Research state: `reviewable-draft`, noncanonical. The package includes
`spec.yaml`, `publication.json`, `AGENTS.md` and `index.html`.
See `local-package.validation.json` for digest and projection checks.

Claude and Grok were skipped with zero attempts under the explicit owner
override and existing single-provider waiver. Source-grounded Codex research
was frozen before a separate local no-tools self-audit. Repository adjudication
helpers and PLAN_SCHEMA were used locally; the external-provider CLI was not
invoked. Synthesis and publication used the repository tools without modification.

All ten sources yielded browser text, with selected-section and version limits
recorded in `source-review.md`. Direct HTTP requests were not attempted because
the owner identified the sandbox restriction. Zero measured HTTP 200 responses
does not mean source failure. Run `check_sources.py` outside the sandbox; it
matches the WM-POL-017 checker except for the model identifier. Review actual
responses, redirects, challenges, body hashes, applicable versions and claims.
Do not close the source hold solely because a URL responds successfully.

Remaining holds: independent external review; direct source, version and license
verification; specialist platform, isolation and sector profiles; nested instance
schemas, pinned neighbor bindings, mappings and executable conformance fixtures.
All model functions are unimplemented local-record contracts.

Registry legacy fields were empty. The unreviewed card supplement was treated
as a lead; dispositions are in `boundary-design.md`. In particular, direct
compute properties are represented and physical-asset properties are delegated.
Environment identity, runtime incarnations, dependent occupancy, baseline
authority, observation uncertainty and external-effect boundaries are explicit.

Only this run folder and its publication folder were written. Shared stream
state, log, status, registry and card supplements were not edited. No git,
deployment, server or external-provider actions were performed. `LOG-ROW.md`
contains the proposed coordinator row. The coordinator owns shared updates.

Validation used the bundled interpreter:
`C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe`.
The existing read-only dependency directory was supplied through PYTHONPATH:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
All Python invocations disabled bytecode writes. No dependency was installed.
"""
(HERE/"HANDOFF.md").write_text(handoff,encoding="utf-8")
row="| 2026-10-06 | WM-SFT-010 local publication | complete | Runtime / Compute Environment, sequence 211, packaged in publications/wm-sft-010-runtime-compute-environment as a noncanonical reviewable draft. Codex source-grounded research and separate frozen no-tools self-audit completed; validation valid, zero critical conflicts. 10 sources, 7 bundles, 14 layers, 14 findings, 56 questions, 14 artifacts and 7 proposed local functions. Environment identity, resource incarnations, temporal dependent occupants, capacity and capability evidence, configuration designations, scoped isolation, provenance and record continuity preserve neighboring masters. Claude and Grok skipped with zero attempts under the owner waiver. Browser source evidence documented; direct HTTP not attempted in the blocked sandbox and status unmeasured, with check_sources.py ready for the coordinator. Independent-review, source/version, specialist-profile and executable-conformance holds remain visible. Shared checkpoint updates are reserved for the coordinator. |\n"
(HERE/"LOG-ROW.md").write_text(row,encoding="utf-8")
print(json.dumps({"valid":True,"critical_conflicts":0,"counts":validation["counts"],"publication":str(PACKAGE),"review_state":"reviewable-draft"}))
