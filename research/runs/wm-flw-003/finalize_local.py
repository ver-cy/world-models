"""Check and finish only this run and its local publication package."""
import csv
import hashlib
import html
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/"publications/wm-flw-003-food-supply-chain"
NOW=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def read(path):
    return json.loads(path.read_text(encoding="utf-8"))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+"\n",encoding="utf-8")

# The repository publisher's display punctuation is normalized in this package only.
page=PACKAGE/"index.html"
body=page.read_text(encoding="utf-8")
for old,new in [("\u00b7","-"),("\u2026","..."),("\u2190","&lt;-"),("\u2013","-"),("\u2014","-"),("\u2018","'"),("\u2019","'"),("\u201c",'"'),("\u201d",'"')]:
    body=body.replace(old,new)
page.write_text(body,encoding="utf-8")
agents=PACKAGE/"AGENTS.md"
body=agents.read_text(encoding="utf-8")
if "## Local package assurance" not in body:
    body+="\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider; Claude and Grok were skipped with zero attempts under the\nowner-authorized waiver. The separate local no-tools self-audit is not\nindependent external review.\n\nIndependent review, source/version verification, qualified food safety and\njurisdiction profiles, and executable conformance remain holds. All eight\nsources were available through the research browser for selected-concept\nreview. Direct HTTP was not attempted under the owner-reported sandbox block;\nno HTTP status was measured. A coordinator checker is supplied in the run.\n\nPublication status describes the generated distribution, not verified remote\navailability or operational food-safety approval. Refer to spec.yaml for the\nfull publication holds and external authority boundaries.\n"
    agents.write_text(body,encoding="utf-8")

queue=HERE/"source-verification.csv"
with queue.open(encoding="utf-8",newline="") as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row["live_status"]="unverified"
    row["version_status"]="unverified"
    row["claim_support_status"]="selected-concepts-reviewed-by-codex"
    row["notes"]="Research browser content available; selected concepts reviewed locally, not independently. Direct HTTP not attempted under owner-reported sandbox block; status unmeasured. Edition/current applicability remains open; see source-review.md."
with queue.open("w",encoding="utf-8",newline="") as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator="\n"); writer.writeheader(); writer.writerows(rows)

result=read(HERE/"synthesis.result.json")
validation=read(HERE/"synthesis.validation.json")
adjudication=read(HERE/"adjudication.json")
manifest=read(PACKAGE/"publication.json")
spec=json.loads((PACKAGE/"spec.yaml").read_text(encoding="utf-8").split("\n",1)[1])
freeze=read(HERE/"audit-freeze.json")
for name,expected in freeze["sha256"].items():
    assert digest(HERE/name)==expected, f"Frozen evidence changed: {name}"
audit=read(HERE/"adjudication-run.manifest.json")
assert audit["output_sha256"]==digest(HERE/"synthesis-plan.json")
assert audit["audit_memo_sha256"]==digest(HERE/"no-tools-audit.md")
assert validation["valid"] and not adjudication["critical_conflicts"]
assert manifest["synthesis_sha256"]==spec["publication"]["synthesisSha256"]==digest(HERE/"synthesis.result.json")
assert manifest["model_id"]==spec["model"]["model_id"]=="WM-FLW-003"
assert manifest["review_state"]=="reviewable-draft" and not manifest["canonical_publishable"]
assert manifest["providers"]==["codex"] and set(manifest["waived_providers"])=={"claude","grok"}
assert manifest["statistics"]==validation["counts"]
assert spec["structure"]==result["structure"] and spec["serviceLayers"]==result["service_layers"]
assert spec["functions"]==result["functions"] and spec["composition"]==result["composition"]
assert all(hold in spec["researchAdjudication"]["publicationHolds"] for hold in manifest["publication_holds"])
page_text=html.unescape((PACKAGE/"index.html").read_text(encoding="utf-8"))
assert all(hold in page_text for hold in manifest["publication_holds"])
checker=(ROOT/"research/runs/wm-pol-017/check_sources.py").read_text(encoding="utf-8").replace("WM-POL-017","WM-FLW-003")
assert (HERE/"check_sources.py").read_text(encoding="utf-8")==checker
for f in result["structure"]["bundles"]:
    for layer in f["layers"]:
        for finding in layer["findings"]:
            ids={element["id"] for element in finding["data_elements"]}
            assert all(set(q["answer_data"])<=ids for q in finding["questions"])
for file in list(HERE.iterdir())+list(PACKAGE.iterdir()):
    if not file.is_file(): continue
    text=file.read_text(encoding="utf-8")
    assert not re.search("[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]",text), file
    assert text.isascii(),file

report={"model_id":"WM-FLW-003","sequence":301,"checked_at":NOW,"valid":True,"critical_conflicts":0,"counts":validation["counts"],"synthesis_sha256":digest(HERE/"synthesis.result.json"),"package_files":{file.name:digest(file) for file in PACKAGE.iterdir() if file.is_file()},"checks":["Repository research schema and semantic validation", "Frozen local no-tools audit digests and plan schema", "Publication model identity, counts, provider waiver and synthesis digest", "Structure, functions, composition and service projection equality", "Publication holds visible in manifest, AI specification and human card", "All question answer_data references resolve to candidate fields", "ASCII punctuation in model run and package", "Source checker equals reference implementation with model ID substitution"],"source_count":8,"http_attempt_count":0,"http_status_measured":False,"http_200_count":0,"http_limitation":"Direct checks not attempted under owner-reported sandbox block; coordinator checker prepared","local_only":True}
write(HERE/"local-package.validation.json",report)

handoff="""# WM-FLW-003 local publication handoff

Exactly sequence 301 is complete through local package generation.
Validation is valid with zero critical conflicts: 8 primary sources, 7 bundles,
14 layers, 14 findings, 56 questions, 14 artifacts and 7 proposed local functions.

Package: publications/wm-flw-003-food-supply-chain/.
Version: 0.1.0. Research state: reviewable-draft, noncanonical.
See local-package.validation.json for package hashes and checks.

Claude and Grok were skipped with zero attempts under the owner override and
existing single-provider waiver. Codex performed source-grounded research, then
a separate no-tools semantic self-audit on frozen evidence. The adjudication
helper and PLAN_SCHEMA were used locally; no external adjudication CLI was run.
Sixteen dispositions resolve the declared boundaries with no critical conflict.

Legacy F4 is reconciled, not authoritative. Water utility scope stays external;
the one-source-per-lot assumption and operational conformance are not inherited.
The supplement was read as an untrusted lead, qualified against primary sources,
and not edited. Chain, product, lot, shipment and observation identities remain
distinct. Proposed neighbor bindings require adoption review and version pins.

All eight admitted sources were available through the research browser for
selected-concept review. Direct HTTP checks were not attempted under the
owner-reported sandbox block. No HTTP status was measured; zero measured HTTP
200 responses is not a failed-source count. check_sources.py matches the
WM-POL-017 implementation with only the model ID changed. The coordinator can
run it outside the sandbox; HTTP success alone does not close source holds.

Holds remain: independent review; source/version verification; qualified food
safety, legal, commodity and licensing profiles; executable schemas, neighbor
bindings, identity/trace fixtures and standards mappings. This package supplies
no automatic food release, notification, actuation or compliance certification.

Only this run and its publication folder were written. Shared STATE.json,
LOG.md, status.csv, registry, supplements and other shared files were not edited.
LOG-ROW.md contains the requested standalone coordinator row. No Git command,
commit, deployment, server, site runtime or external business-system action was
performed. Shared integration remains the coordinator's responsibility.

Validation used the bundled interpreter:
C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
with PYTHONDONTWRITEBYTECODE=1 and the existing read-only dependency directory:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
No dependency was installed and no repository tool was modified.

No blocking problem remains for the authorized local reviewable package.
Stop here; do not start another model or promote this draft to canonical.
"""
(HERE/"HANDOFF.md").write_text(handoff,encoding="utf-8")
row="| 2026-10-06 | WM-FLW-003 local publication | complete | Sequence 301 Food Supply Chain written to publications/wm-flw-003-food-supply-chain as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 8 primary sources, 7 bundles, 14 layers, 14 findings, 56 questions, 14 artifacts and 7 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Legacy F4 food/water split and unreviewed supplement reconciled; issuer-scoped lot identity, uncertain genealogy, separate containment and custody, qualified safety evidence and bounded recall scope preserve external masters. Direct HTTP not attempted under owner-reported sandbox block; statuses unmeasured and coordinator checker supplied. Independent-review, source/version, qualified-adoption and executable-conformance holds remain. Shared bookkeeping deferred to the coordinator. |\n"
(HERE/"LOG-ROW.md").write_text(row,encoding="utf-8")
print(json.dumps({"valid":True,"model_id":"WM-FLW-003","critical_conflicts":0,"counts":validation["counts"],"publication_folder":str(PACKAGE),"handoff":"HANDOFF.md","log_row":"LOG-ROW.md"}))
