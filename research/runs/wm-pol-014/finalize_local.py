"""Check the local package and write only per-model handoff artifacts."""
import csv
import hashlib
import html
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/"publications/wm-pol-014-rights-entitlements"
sys.path.insert(0,str(ROOT/"tools"))
from validate_model_research import validate

def read(path):
    return json.loads(path.read_text(encoding="utf-8"))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,data):
    (HERE/name).write_text(json.dumps(data,ensure_ascii=True,indent=2)+"\n",encoding="utf-8")

page=PACKAGE/"index.html"
content=page.read_text(encoding="utf-8")
for old,new in [("\u00b7","-"),("\u2026","..."),("\u2190","&lt;-"),("\u2013","-"),("\u2014","-"),("\u2018","'"),("\u2019","'"),("\u201c",'"'),("\u201d",'"')]:
    content=content.replace(old,new)
page.write_text(content,encoding="utf-8")
agents=PACKAGE/"AGENTS.md"
body=agents.read_text(encoding="utf-8")
for old,new in [("- Specification:","- Specification URL:"),("- Storage type: format-independent; select a binding in the page constructor","- Storage type URL: unbound; the adopting Dimension must supply a concrete storage binding URL"),("- Interface:","- Interface URL:"),("- Processes:","- Processes URL:")]:
    body=body.replace(old,new)
if "## Local package assurance" not in body:
    body+="\n## Local package assurance\n\nThis is a locally generated reviewable draft, not a canonical release or proof\nof remote availability. Codex is the only active provider. Claude and Grok were\nskipped with zero attempts under the owner-authorized single-provider waiver.\nThe separate no-tools Codex self-audit is not independent external review.\n\nIndependent review, source/version checks, qualified legal profiles and\nexecutable conformance remain holds. Direct HTTP was not attempted under the\nowner-reported sandbox restriction; no status was measured. The coordinator\nchecker is in research/runs/wm-pol-014/check_sources.py.\n\nPreservation of history in this bootstrap is subject to the payload-specific\nretention and lawful-erasure rules in spec.yaml; it never requires perpetual\npersonal-data storage. Storage and runtime bindings remain unimplemented.\n"
agents.write_text(body,encoding="utf-8")

queue=HERE/"source-verification.csv"
with queue.open(encoding="utf-8",newline="") as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    sid=row["source_id"]
    row["live_status"]="direct-http-not-run"
    row["version_status"]="unverified-for-adoption"
    row["claim_support_status"]="provisional-local-review"
    mode="Official indexed excerpts only; full-text browser retrieval blocked or failed." if sid in ("SRC-003","SRC-007","SRC-008","SRC-009") else ("Official overview only; full underlying report not reviewed." if sid in ("SRC-004","SRC-005") else "Browser full document available; review limited to selected concepts and sections.")
    row["notes"]=mode+" Direct HTTP not attempted under owner-reported sandbox restriction; see source-review.md. No independent review or current-law verification."
with queue.open("w",encoding="utf-8",newline="") as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator="\n");writer.writeheader();writer.writerows(rows)

result=read(HERE/"synthesis.result.json")
validation=validate(result,"WM-POL-014")
assert validation==read(HERE/"synthesis.validation.json") and validation["valid"]
adjudication=read(HERE/"adjudication.json")
manifest=read(PACKAGE/"publication.json")
spec=json.loads((PACKAGE/"spec.yaml").read_text(encoding="utf-8").split("\n",1)[1])
assert not adjudication["critical_conflicts"]
assert manifest["model_id"]==spec["metaModel"]["id"]=="WM-POL-014"
assert manifest["review_state"]=="reviewable-draft" and not manifest["canonical_publishable"]
assert manifest["synthesis_sha256"]==spec["publication"]["synthesisSha256"]==digest(HERE/"synthesis.result.json")
assert manifest["statistics"]==spec["statistics"]==validation["counts"]
for key in ("model","sources","structure","functions","composition","coverage"):
    assert spec[key]==result[key],key
assert spec["serviceLayers"]==result["service_layers"]
assert manifest["publication_holds"]==spec["researchAdjudication"]["publicationHolds"]
assert all(hold in html.unescape(content) for hold in manifest["publication_holds"])
assert manifest["providers"]==["codex"] and set(manifest["waived_providers"])=={"claude","grok"}
assert "Claude" in body and "Grok" in body and "no-tools" in body
for field in ("Name","Type","Specification URL","Storage type URL","Interface URL","Processes URL"):
    assert "- "+field+":" in body,field
freeze=read(HERE/"audit-freeze.json")
for name,expected in freeze["sha256"].items():
    assert digest(HERE/name)==expected,name
audit=read(HERE/"adjudication-run.manifest.json")
assert audit["output_sha256"]==digest(HERE/"synthesis-plan.json")
assert audit["audit_memo_sha256"]==digest(HERE/"no-tools-audit.md")
expected_checker=(ROOT/"research/runs/wm-pol-017/check_sources.py").read_text(encoding="utf-8").replace("WM-POL-017","WM-POL-014")
assert (HERE/"check_sources.py").read_text(encoding="utf-8")==expected_checker
for path in PACKAGE.iterdir():
    text=path.read_text(encoding="utf-8")
    assert text.isascii(),path
    assert not re.search("[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]",text),path

write("local-package.validation.json",dict(model_id="WM-POL-014",sequence=272,checked_at=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),valid=True,critical_conflicts=0,counts=validation["counts"],review_state="reviewable-draft",canonical=False,synthesis_sha256=digest(HERE/"synthesis.result.json"),package_files={p.name:digest(p) for p in PACKAGE.iterdir()},checks=["Research schema and semantic gate", "Frozen evidence, plan and memo hashes", "Publication identity, counts and digest", "All research projections equal synthesis", "Visible provider waiver and publication holds in manifest, spec, page and bootstrap", "Exact coordinator checker logic with model ID substitution", "ASCII publication punctuation and required bootstrap labels"],direct_http_attempts=0,http_200_count=0,source_http_note="Not attempted under owner-reported sandbox block; not a report of failed requests"))

(HERE/"HANDOFF.md").write_text("""# WM-POL-014 local publication handoff

Sequence 272 only is complete through local package generation on 2026-10-06.
Validation is valid with zero critical conflicts: 9 sources, 7 bundles,
14 layers, 14 findings, 42 questions, 14 artifacts and 6 proposed local functions.

Package: publications/wm-pol-014-rights-entitlements/
Version: 0.1.0-reviewable.20261006
State: reviewable-draft, noncanonical. See local-package.validation.json.

The model root is a qualified rights relationship assertion. Legacy S1 was
reconciled as input, not accepted as authority. Registration-created control,
universal root-registry ownership and universal substitute holding were
rejected. Host references can provide the suggested attachment projection.
No matching supplement or earlier model run was found; no supplement was edited.

Codex source-grounded research and a separate frozen no-tools self-audit are
complete. Claude and Grok were skipped with zero attempts under the explicit
owner override and existing waiver. The repository adjudication plan schema
and helpers were used locally; its provider-launching CLI was not invoked.
Repository validation, comparison, synthesis, source queue and publication
tools were used without modifying their source files.

Independent review, source/version verification, qualified legal profiles and
executable conformance remain holds. Five source pages/documents were available
through browser retrieval, including two overview pages; four sources were
limited to selected official indexed text. No full current-law claim is made.

Direct HTTP checks were not attempted under the owner-reported sandbox block.
There are zero attempts and zero measured HTTP 200 responses, not nine failed
requests. check_sources.py matches the WM-POL-017 checker with only the model
ID changed. The coordinator can run it outside the sandbox; an HTTP 200 does
not by itself close substantive source or legal-applicability holds.

Only this run directory and its publication folder were written. Shared state,
log, status, registry and supplements were not edited. No git command, external
provider pass, deployment, server, SSH or remote application operation was run.
LOG-ROW.md is ready for coordinator integration. Shared bookkeeping and any
later release actions belong to the coordinator.

The bundled Python interpreter was run with -B to avoid imported-module cache
writes. jsonschema came from the existing read-only dependency copy used by
WM-POL-017 through PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
No dependency was installed. No blocking problem remains for this local draft.
Stop here; no next model was started.
""",encoding="utf-8")
(HERE/"LOG-ROW.md").write_text("| 2026-10-06 | WM-POL-014 local publication | complete | Sequence 272 Rights / Entitlements written to publications/wm-pol-014-rights-entitlements as a noncanonical reviewable draft. Codex source-grounded research and separate frozen no-tools self-audit completed; validation valid, zero critical conflicts. 9 primary sources, 7 bundles, 14 layers, 14 findings, 42 questions, 14 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Qualified rights relationships reconcile legacy ownership, co-holding, delegation, supported exercise, transfer and succession without granting rights or enforcing access. Independent-review, source/version, legal-profile and executable-conformance holds remain. Direct HTTP not attempted under owner-reported sandbox restriction; no HTTP status measured, coordinator checker prepared. Shared bookkeeping is deferred to the coordinator. |\n",encoding="utf-8")
print(json.dumps({"model_id":"WM-POL-014","valid":True,"critical_conflicts":0,"counts":validation["counts"],"folder":str(PACKAGE),"direct_http_attempts":0}))
