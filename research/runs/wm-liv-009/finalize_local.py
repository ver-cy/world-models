"""Verify the WM-LIV-009 package and write only its local handoff."""
import csv
import hashlib
import html
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PACKAGE = ROOT / "publications/wm-liv-009-cultivated-organism"
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def read(path):
    return json.loads(path.read_text(encoding="utf-8"))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(name, value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+"\n",encoding="utf-8")

# Normalize generated display punctuation, preserving frozen semantic inputs.
page_path = PACKAGE / "index.html"
page = page_path.read_text(encoding="utf-8")
for old,new in [("\u00b7","-"),("\u2026","..."),("\u2190","&lt;-"),("\u2013","-"),("\u2014","-"),("\u2018","'"),("\u2019","'"),("\u201c",'"'),("\u201d",'"')]:
    page = page.replace(old,new)
page_path.write_text(page,encoding="utf-8")
agents_path = PACKAGE / "AGENTS.md"
agents = agents_path.read_text(encoding="utf-8")
if "## Local package assurance" not in agents:
    agents += "\n## Local package assurance\n\nThis is a locally generated noncanonical reviewable draft. Codex is the sole\nactive provider. Claude and Grok were skipped with zero attempts under the\nowner-authorized single-provider waiver. The separate frozen no-tools Codex\nself-audit is not independent external review.\n\nIndependent review, source/version verification, adopting species and\njurisdiction profiles, pinned bindings and executable conformance remain holds.\nSix source documents were readable through the web research tool. Direct HTTP\nchecks were not attempted under the owner-reported sandbox restriction; no\nstatus was measured. The coordinator can run the prepared check_sources.py.\nLocal generation does not establish remote availability.\n"
    agents_path.write_text(agents,encoding="utf-8")

queue_path=HERE/"source-verification.csv"
with queue_path.open(encoding="utf-8",newline="") as f:
    reader=csv.DictReader(f)
    fields=reader.fieldnames
    rows=list(reader)
for row in rows:
    row["live_status"]="unverified"
    row["version_status"]="dated-document-read-unhashed" if row["source_id"] in ("SRC-004","SRC-005") else "release-unpinned"
    row["claim_support_status"]="selected-sections-reviewed-by-codex"
    row["notes"]="Browser document accessible; selected distinctions reviewed, not independently verified. Direct HTTP not attempted under owner-reported sandbox block; status and hash unmeasured. See source-review.md. Coordinator checker pending; adopting profile and claim applicability remain open."
with queue_path.open("w",encoding="utf-8",newline="") as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)

result=read(HERE/"synthesis.result.json")
validation=read(HERE/"synthesis.validation.json")
adjudication=read(HERE/"adjudication.json")
manifest=read(PACKAGE/"publication.json")
spec=json.loads((PACKAGE/"spec.yaml").read_text(encoding="utf-8").split("\n",1)[1])
freeze=read(HERE/"audit-freeze.json")
audit=read(HERE/"adjudication-run.manifest.json")
for name,expected in freeze["sha256"].items():
    assert digest(HERE/name)==expected, name
assert digest(HERE/"synthesis-plan.json")==audit["output_sha256"]
assert digest(HERE/"no-tools-audit.md")==audit["audit_memo_sha256"]
assert validation["valid"] and not adjudication["critical_conflicts"]
assert manifest["model_id"]=="WM-LIV-009"
assert manifest["synthesis_sha256"]==spec["publication"]["synthesisSha256"]==digest(HERE/"synthesis.result.json")
assert manifest["review_state"]=="reviewable-draft" and not manifest["canonical_publishable"]
assert manifest["providers"]==["codex"] and sorted(manifest["waived_providers"])==["claude","grok"]
assert spec["structure"]==result["structure"] and spec["serviceLayers"]==result["service_layers"]
assert manifest["statistics"]==validation["counts"]
assert all(hold in spec["researchAdjudication"]["publicationHolds"] for hold in manifest["publication_holds"])
assert all(html.escape(hold) in page or hold in page for hold in manifest["publication_holds"])
assert not manifest["runtime_requires"]
for b in result["structure"]["bundles"]:
    for layer in b["layers"]:
        for finding in layer["findings"]:
            data_ids={e["id"] for e in finding["data_elements"]}
            assert all(set(q["answer_data"])<=data_ids for q in finding["questions"])
for file in PACKAGE.iterdir():
    content=file.read_text(encoding="utf-8")
    assert not re.search("[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]",content),file
    assert content.isascii(),file
    assert not re.search(r"\b(?:Orkestron|Axiacracy|MOS)\b",content,re.I),file
assert (HERE/"check_sources.py").read_text(encoding="utf-8")== (ROOT/"research/runs/wm-pol-017/check_sources.py").read_text(encoding="utf-8").replace("WM-POL-017","WM-LIV-009")

report=dict(model_id="WM-LIV-009",sequence=390,checked_at=NOW,valid=True,critical_conflicts=0,counts=validation["counts"],synthesis_sha256=digest(HERE/"synthesis.result.json"),package_files={p.name:digest(p) for p in PACKAGE.iterdir()},checks=["Repository schema and semantic validation","Frozen audit input, plan and memo hashes intact","Publication identity, provider waiver, statistics and synthesis digest","Projected structure and service layers equal synthesis","All question answer_data links resolve within their finding","Reviewable draft, noncanonical flag and all holds visible in specification and human page","Package ASCII and content rules","Source checker matches reference implementation with model ID substitution"],source_http_attempt_count=0,http_200_count=0,http_limitation="Direct HTTP not attempted under owner-reported sandbox block; all statuses unmeasured")
write("local-package.validation.json",report)

(HERE/"HANDOFF.md").write_text("""# WM-LIV-009 local publication handoff

Sequence 390 only is complete through local package generation.
Validation: valid. Critical conflicts: 0.
Counts: 6 sources, 6 bundles, 12 layers, 12 findings, 48 questions,
12 artifacts and 6 proposed local functions.

Package: publications/wm-liv-009-cultivated-organism/.
Files: spec.yaml, publication.json, AGENTS.md and index.html.
Assurance: reviewable-draft, noncanonical. See local-package.validation.json.

Claude and Grok were skipped with zero attempts under the owner override and
existing single-provider waiver. Source-grounded Codex research was followed
by a separately frozen no-tools local self-audit. The audit is not independent
external review. The local plan was validated against PLAN_SCHEMA imported
from tools/adjudicate_model_research.py; the external-provider CLI was not run.
Repository comparison, synthesis, source-queue, validation and publication
tools completed without modifying those tools.

Boundary: one managed living unit with an explicit individual or group scope.
Group membership, perennial continuity, partial yields and type assertions are
qualified. Legacy K9 remains with WM-ACT-011; its operations are references.
The unreviewed supplement was read only as a lead and was not modified.

Holds: independent review; source/version and applicability verification;
species/jurisdiction adoption profiles; nested instance schemas, pinned
neighbor bindings and executable conformance. The synthesizer also appends
its standard independent-review hold, giving five hold strings across four
substantive categories.

Six primary documents were readable through the web research tool. Direct HTTP
checks were not attempted under the owner-reported sandbox restriction.
No status or content hash was measured, and zero HTTP 200 responses were
measured. Run research/runs/wm-liv-009/check_sources.py outside the sandbox.
It matches the WM-POL-017 checker with only the model ID changed. HTTP success
alone does not close edition, licensing, applicability or claim-support holds.
Preserve the frozen initial audit evidence when recording subsequent checks.

Only this run folder and this model's publication folder were written. Shared
state, log, status, registry and supplements are reserved for the coordinator.
LOG-ROW.md contains the coordinator-ready row. No git command or deployment
action was performed; no server or external application was changed.

Validation used:
- Python: C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
- PYTHONPATH: R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
- PYTHONDONTWRITEBYTECODE=1 to avoid writes outside the permitted folders

No dependency was installed. No blocking problem remains for this local
reviewable draft. Stop here; the coordinator handles shared bookkeeping.
""",encoding="utf-8")
(HERE/"LOG-ROW.md").write_text("| 2026-10-07 | WM-LIV-009 local publication | complete | Sequence 390 Cultivated Organism written to publications/wm-liv-009-cultivated-organism/ as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 6 primary sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Individual/group scope, qualified biological identity, membership continuity, perennial episodes and partial output preserve external masters; legacy K9 activity ownership remains with WM-ACT-011. Independent-review, source/version, adoption-profile and executable-conformance holds remain. Six browser documents accessible; direct HTTP not attempted under owner-reported sandbox restriction, statuses unmeasured and coordinator checker prepared. Shared bookkeeping reserved for the coordinator. |\n",encoding="utf-8")
print(json.dumps({"valid":True,"critical_conflicts":0,"counts":validation["counts"],"publication_folder":str(PACKAGE),"hold_count":len(manifest["publication_holds"])}))
