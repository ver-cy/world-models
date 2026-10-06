"""Verify this local package and write per-model handoff only; no shared writes."""
import csv
import hashlib
import html
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/"publications/wm-org-009-public-office"
NOW=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def read(path):
    return json.loads(path.read_text(encoding="utf-8"))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+"\n",encoding="utf-8")

# Normalize the generator's display punctuation only, never the frozen synthesis.
page=PACKAGE/"index.html"
content=page.read_text(encoding="utf-8")
for old,new in [("\u00b7","-"),("\u2026","..."),("\u2190","&lt;-"),("\u2013","-"),("\u2014","-"),("\u2018","'"),("\u2019","'"),("\u201c",'"'),("\u201d",'"')]:
    content=content.replace(old,new)
page.write_text(content,encoding="utf-8")
agents=PACKAGE/"AGENTS.md"
text=agents.read_text(encoding="utf-8")
if "## Local package assurance" not in text:
    text+="\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider. Claude and Grok were skipped with zero attempts under the\nowner-authorized waiver. The separate local no-tools self-audit is not\nindependent external review.\n\nIndependent review, source/version verification, qualified jurisdiction and\noffice-family review, wider coverage and executable conformance remain holds.\nDirect HTTP checks were not attempted in the restricted sandbox; zero HTTP 200\nresponses were measured. Browser readings are documented in the run evidence.\nLocal package generation does not establish remote availability. Read all holds\nin spec.yaml before use.\n"
    agents.write_text(text,encoding="utf-8")

queue=HERE/"source-verification.csv"
with queue.open(encoding="utf-8",newline="") as f:
    reader=csv.DictReader(f)
    fields=reader.fieldnames
    rows=list(reader)
for row in rows:
    row["notes"]="Selected conceptual support reviewed locally by Codex through browser content; not independent verification. Direct HTTP not attempted under owner-reported sandbox restriction; status unmeasured. See source-review.md. " + ("DOC extraction contains debris; authentic version and legal applicability remain open." if row["source_id"]=="SRC-004" else "Original constitutional transcription is not a current consolidated legal profile." if row["source_id"]=="SRC-005" else "Version pin, currency and adoption applicability remain open.")
with queue.open("w",encoding="utf-8",newline="") as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)

result=read(HERE/"synthesis.result.json")
validation=read(HERE/"synthesis.validation.json")
adj=read(HERE/"adjudication.json")
manifest=read(PACKAGE/"publication.json")
spec=json.loads((PACKAGE/"spec.yaml").read_text(encoding="utf-8").split("\n",1)[1])
freeze=read(HERE/"audit-freeze.json")
audit=read(HERE/"adjudication-run.manifest.json")
assert validation["valid"] and not adj["critical_conflicts"]
assert manifest["model_id"]==spec["metaModel"]["id"]=="WM-ORG-009"
assert manifest["slug"]==PACKAGE.name
assert manifest["review_state"]=="reviewable-draft" and not manifest["canonical_publishable"]
assert manifest["provider_mode"]=="single-provider-waiver"
assert manifest["providers"]==["codex"] and set(manifest["waived_providers"])=={"claude","grok"}
assert manifest["synthesis_sha256"]==spec["publication"]["synthesisSha256"]==digest(HERE/"synthesis.result.json")
assert manifest["statistics"]==spec["statistics"]==validation["counts"]
for field in ("model","sources","structure","functions","composition","coverage"):
    assert spec[field]==result[field],field
assert spec["serviceLayers"]==result["service_layers"]
assert manifest["publication_holds"]==spec["researchAdjudication"]["publicationHolds"]==adj["publication_holds"]
page_text=page.read_text(encoding="utf-8")
assert all(html.escape(hold) in page_text for hold in adj["publication_holds"])
assert audit["input_sha256"]==freeze["sha256"]["audit-evidence-pack.json"]
assert audit["output_sha256"]==digest(HERE/"synthesis-plan.json")
assert audit["audit_memo_sha256"]==digest(HERE/"no-tools-audit.md")
for name,expected in freeze["sha256"].items():
    assert digest(HERE/name)==expected,"Frozen input changed: "+name
expected_checker=(ROOT/"research/runs/wm-pol-017/check_sources.py").read_text(encoding="utf-8").replace("WM-POL-017","WM-ORG-009")
assert (HERE/"check_sources.py").read_text(encoding="utf-8")==expected_checker
for file in PACKAGE.iterdir():
    content=file.read_text(encoding="utf-8")
    assert content.isascii(),file
    assert not re.search("[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]",content),file
report=dict(model_id="WM-ORG-009",sequence=257,checked_at=NOW,valid=True,critical_conflicts=0,counts=validation["counts"],synthesis_sha256=digest(HERE/"synthesis.result.json"),package_files={file.name:digest(file) for file in PACKAGE.iterdir()},checks=["Repository research schema and semantic validation", "Frozen evidence and local audit input/output hashes", "Publication identity, counts and synthesis digest", "All projected research fields equal synthesis", "Visible holds, provider skips and noncanonical review state", "English package text with ASCII display punctuation", "Source checker identical to WM-POL-017 except model ID"],source_http_attempt_count=0,http_200_count=0,http_limitation="Unmeasured; no direct HTTP requests attempted under owner-reported sandbox restriction",shared_files_written=False)
write("local-package.validation.json",report)

(HERE/"HANDOFF.md").write_text("""# WM-ORG-009 local publication handoff

Sequence 257 only is complete through local package generation. Validation is
valid with zero critical conflicts: 7 sources from 5 organizations, 6 bundles,
12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions.

Package: `publications/wm-org-009-public-office/`.
Research state: `reviewable-draft`, noncanonical. See
`local-package.validation.json` for projection and integrity checks. The package
contains `spec.yaml`, `publication.json`, `AGENTS.md` and the human `index.html`.
Published distribution metadata describes this local package, not a deployment.

Claude and Grok were skipped with zero attempts under the owner override and
existing waiver. Codex performed source-grounded research, then a separate
frozen no-tools self-audit. Repository adjudication helpers and PLAN_SCHEMA were
used locally; the CLI that would launch Claude was not invoked. Synthesis and
validation used the unmodified repository tools.

The legacy A11 office-and-official model and unreviewed supplement were reconciled
as leads. The draft keeps an enduring office root, stable tenure assertion IDs,
separate person and institution masters, qualified powers, disputed and acting
capacity, and reviewed public views. No matching registry relationship rows were
found; composition bindings remain candidates. Legacy universal openness,
date-based tenure identity and automatic signatory validation were rejected.

Holds remain for independent review, source authenticity/version/current-law
verification, jurisdiction and office-family review, executable schemas and
mappings, and wider specialist coverage. The synthesizer also includes its
standard duplicate reminder of the independent-review waiver.

Direct HTTP checks were not attempted under the owner-reported sandbox block:
0 attempts, 0 measured HTTP 200 responses, all 7 statuses unmeasured. Selected
browser readings are documented in `source-review.md`; treaty DOC extraction
has debris and the constitutional transcription is not a consolidated profile.
The coordinator can run `check_sources.py` outside the sandbox, then assess
claim support, authenticity and applicability separately. HTTP success alone
does not close the source hold.

Only this run directory and the publication directory were written. Shared
STATE.json, LOG.md, status.csv, registry files and card supplements were not
changed. `LOG-ROW.md` is ready for coordinator integration. No git command,
deployment, server action or external provider pass was run. Stopped after this
one model; coordinator owns shared bookkeeping and commit work.

Validation used the bundled Python interpreter with `-B` and the same existing
read-only jsonschema dependency directory used by WM-POL-017:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
No dependency installation or shared tool modification was needed.
""",encoding="utf-8")
(HERE/"LOG-ROW.md").write_text("| 2026-10-06 | WM-ORG-009 local publication | complete | Sequence 257 Public Office packaged at publications/wm-org-009-public-office as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 7 sources from 5 organizations, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized waiver. Legacy office-and-official boundary reconciled with persistent office identity, separately identified tenure assertions, candidate external masters and qualified authority/disclosure. Direct HTTP unmeasured with zero attempts; coordinator checker prepared. Independent-review, source/version, jurisdiction-profile, specialist-coverage and executable-conformance holds remain visible. Shared bookkeeping deferred to coordinator; stopped after this model. |\n",encoding="utf-8")
print(json.dumps(dict(model_id="WM-ORG-009",valid=True,critical_conflicts=0,counts=validation["counts"],publication_folder=str(PACKAGE),holds=len(adj["publication_holds"])),indent=2))
