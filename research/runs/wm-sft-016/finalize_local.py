"""Verify and document only this model's local publication package."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/"publications/wm-sft-016-service-level-objective-reliability-commitment"
NOW=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def read(path):
    return json.loads(path.read_text(encoding="utf-8"))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+"\n",encoding="utf-8")

page=PACKAGE/"index.html"
content=page.read_text(encoding="utf-8")
for old,new in [("\u00b7","-"),("\u2026","..."),("\u2190","&lt;-"),("\u2013","-"),("\u2014","-"),("\u2018","'"),("\u2019","'"),("\u201c",'"'),("\u201d",'"')]:
    content=content.replace(old,new)
page.write_text(content,encoding="utf-8")
agents=PACKAGE/"AGENTS.md"
text=agents.read_text(encoding="utf-8")
if "## Local package assurance" not in text:
    text+="""
## Local package assurance

This package was generated locally as a noncanonical reviewable draft. Codex is
the sole active provider. Claude and Grok were skipped under the owner waiver.
The separate local no-tools self-audit is not independent external review.

Holds remain for independent review, live source/version verification, adopting
service/jurisdiction assurance and executable profiles/mappings. Direct source
requests were not attempted in the sandbox reported blocked by the owner; zero
HTTP 200 responses were measured. Browser readings establish selected content
access only. The coordinator can run the source checker outside the sandbox.
See spec.yaml for complete hold wording. Package URLs are intended distribution
addresses; local generation does not establish remote availability.

Bootstrap field bindings:
- Specification URL: https://ver.cy/models/wm-sft-016-service-level-objective-reliability-commitment/spec.yaml
- Storage type URL: unresolved until the adopting Dimension selects a binding
- Interface URL: https://ver.cy/models/wm-sft-016-service-level-objective-reliability-commitment/#template-builder
- Processes URL: https://ver.cy/processes/
"""
    agents.write_text(text,encoding="utf-8")

queue=HERE/"source-verification.csv"
with queue.open(encoding="utf-8",newline="") as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row["live_status"]="unverified"
    row["version_status"]="unverified"
    row["claim_support_status"]="selected-claims-reviewed-by-codex"
    row["notes"]="Browser selected readings documented in source-review.md; not independently reviewed. Direct HTTP not attempted under owner-reported sandbox block; status and response digest unmeasured. Coordinator check and version pin pending."
    if row["source_id"]=="SRC-004":
        row["notes"]+=" Project overview only; no field-level schema verified."
    if row["source_id"]=="SRC-005":
        row["notes"]+=" Banner 1.61.0 observed; section maturity varies and reset/gap text is Development."
with queue.open("w",encoding="utf-8",newline="") as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator="\n"); writer.writeheader(); writer.writerows(rows)

result=read(HERE/"synthesis.result.json")
validation=read(HERE/"synthesis.validation.json")
adjudication=read(HERE/"adjudication.json")
manifest=read(PACKAGE/"publication.json")
spec=json.loads((PACKAGE/"spec.yaml").read_text(encoding="utf-8").split("\n",1)[1])
synthesis_digest=digest(HERE/"synthesis.result.json")
assert validation["valid"] and not adjudication["critical_conflicts"]
assert manifest["model_id"]==spec["metaModel"]["id"]=="WM-SFT-016"
assert manifest["synthesis_sha256"]==spec["publication"]["synthesisSha256"]==synthesis_digest
assert manifest["review_state"]=="reviewable-draft" and not manifest["canonical_publishable"]
assert manifest["providers"]==["codex"] and set(manifest["waived_providers"])=={"claude","grok"}
assert spec["structure"]==result["structure"] and spec["serviceLayers"]==result["service_layers"]
for name in ("model","sources","functions","composition","coverage"):
    assert spec[name]==result[name]
assert manifest["statistics"]==validation["counts"]
assert manifest["publication_holds"]==spec["researchAdjudication"]["publicationHolds"]==adjudication["publication_holds"]
for hold in manifest["publication_holds"]:
    assert hold in content
for name,expected in read(HERE/"audit-freeze.json")["sha256"].items():
    assert digest(HERE/name)==expected,name
audit_manifest=read(HERE/"adjudication-run.manifest.json")
assert audit_manifest["output_sha256"]==digest(HERE/"synthesis-plan.json")
assert audit_manifest["audit_memo_sha256"]==digest(HERE/"no-tools-audit.md")
assert not audit_manifest["independent_external_review"]
reference=(ROOT/"research/runs/wm-pol-017/check_sources.py").read_text(encoding="utf-8").replace("WM-POL-017","WM-SFT-016")
assert (HERE/"check_sources.py").read_text(encoding="utf-8")==reference
for file in PACKAGE.iterdir():
    content_text=file.read_text(encoding="utf-8")
    assert not re.search("[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]",content_text),file
    assert content_text.isascii(),file
for file in HERE.iterdir():
    if file.is_file() and file.suffix in (".md",".json",".py",".csv"):
        assert file.read_text(encoding="utf-8").isascii(),file

report={"model_id":"WM-SFT-016","sequence":214,"checked_at":NOW,"valid":True,"critical_conflicts":0,"counts":validation["counts"],"synthesis_sha256":synthesis_digest,"package_files":{file.name:digest(file) for file in PACKAGE.iterdir()},"checks":["Repository research schema and semantic validation", "Frozen evidence, adjudication plan and audit memo digests", "Publication identity, provider waiver, counts and synthesis digest", "All projected research fields equal synthesis", "Reviewable state, noncanonical flag and visible holds", "Generated package and run ASCII punctuation", "Coordinator checker matches WM-POL-017 except model ID"],"http_attempted_count":0,"http_200_count":0,"http_limitation":"No direct requests attempted; owner reports sandbox blocking. Browser readings are separate evidence."}
write(HERE/"local-package.validation.json",report)
(HERE/"LOG-ROW.md").write_text("| 2026-10-06 | WM-SFT-016 local publication | complete | Sequence 214: Service Level Objective / Reliability Commitment package written to publications/wm-sft-016-service-level-objective-reliability-commitment as a noncanonical reviewable draft. Codex source-grounded research and separate frozen no-tools self-audit completed; validation valid, zero critical conflicts. 8 primary sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped under the owner-authorized single-provider waiver. Immutable policy revisions, evidence sufficiency, qualified event-ratio budgets, explicit unknown states and target-owned service/observation/contract/calendar references. Direct HTTP not attempted in the sandbox; source checker prepared for coordinator. Independent-review, source/version, adopting-profile and executable-conformance holds remain. Shared queue and registry files reserved for coordinator. |\n",encoding="utf-8")
(HERE/"HANDOFF.md").write_text("""# WM-SFT-016 local publication handoff

Sequence 214 is complete through local package generation. Validation is valid
with zero critical conflicts: 8 primary sources from 5 organizations, 6 bundles,
12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions.

Package: publications/wm-sft-016-service-level-objective-reliability-commitment/.
Required spec.yaml, publication.json and AGENTS.md plus the human index.html are
present. Review state is reviewable-draft, noncanonical. Full verification is in
local-package.validation.json. The package is local; generated URL metadata does
not establish remote availability.

Claude and Grok were skipped with zero attempts under the owner override and
existing single-provider waiver. provider-attempts.json and terminal manifests
record this. Codex performed source-grounded research, then a separate frozen
no-tools self-audit. record_adjudication.py uses PLAN_SCHEMA from the repository
adjudication tool; its external-provider CLI was not invoked.

The canonical registry has no legacy alias. The unreviewed card supplement was
read as a lead and left unchanged. Boundary reconciliation and all four outgoing
reference ownership decisions are in boundary-design.md and codex.prompt.md.

Holds: independent external review; direct source/version verification; adopting
service and jurisdiction profile assurance; executable schemas, numeric/calendar
profiles, pinned bindings and mapping fixtures. Five manifest hold strings cover
these four categories because the synthesizer also adds its standard waiver hold.

Source status: eight browser source pages supplied selected primary readings.
No direct HTTP request was attempted under the owner-reported sandbox block;
zero HTTP 200 responses were measured. Do not describe these sources as HTTP
verified. source-verification.csv and source-review.md preserve the distinction.

Coordinator source check: run check_sources.py from this run outside the sandbox.
It matches the WM-POL-017 checker except for the model ID and writes only this
run's source-http-checks.json. Preserve the pending report before replacing it;
the frozen audit pack also contains that original state. Later source checks are
new evidence, not retroactive proof for this audit. Reconcile redirects, challenge
pages, exact versions and claim support before closing the source hold or creating
a new evidence freeze. HTTP success alone is insufficient.

Repository tools completed: validate_model_research.py, compare_model_research.py,
adjudicate_model_research.py helpers and plan schema, synthesize_model_research.py,
build_source_verification_queue.py and publish_model_research.py. The local finalizer
checks publication projection, hashes, waiver/holds and plain ASCII punctuation.
No runtime evaluator or numeric conformance tests were claimed.

Python used the bundled interpreter at
C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
with PYTHONDONTWRITEBYTECODE=1. Its missing jsonschema dependency was supplied
read-only using the same PYTHONPATH as WM-POL-017:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
No dependencies were installed and no repository tool was modified.

All task writes were confined to this run and this publication folder. No git
command, deployment, server access or shared-file update was performed. The
coordinator owns shared status, registry and integration work. LOG-ROW.md contains
one prepared row for that later integration. Stop after this model.
""",encoding="utf-8")
print(json.dumps({"valid":True,"critical_conflicts":0,"counts":validation["counts"],"package":str(PACKAGE),"review_state":manifest["review_state"]}))
