"""Verify the local package and write only the model-specific handoff."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/"publications/wm-knw-003-intellectual-property-right"
NOW=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def read(path):
    return json.loads(path.read_text(encoding="utf-8"))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+"\n",encoding="utf-8")

# The repository publisher includes decorative punctuation. Normalize only
# this generated page; do not alter source evidence or shared tooling.
page=PACKAGE/"index.html"
content=page.read_text(encoding="utf-8")
for old,new in [("\u00b7","-"),("\u2026","..."),("\u2190","&lt;-"),("\u2013","-"),("\u2014","-"),("\u2018","'"),("\u2019","'"),("\u201c",'"'),("\u201d",'"')]:
    content=content.replace(old,new)
page.write_text(content,encoding="utf-8")
agents=PACKAGE/"AGENTS.md"
content=agents.read_text(encoding="utf-8")
if "## Local package assurance" not in content:
    content+="""
## Local package assurance

This is a locally generated noncanonical reviewable draft for WM-KNW-003.
Codex is the sole active provider. Claude and Grok were skipped with zero
attempts under the explicit owner override and the single-provider waiver.
The separate frozen no-tools Codex self-audit is not independent external review.

Independent review, source/version verification, qualified legal-profile review
and executable conformance remain holds. Twelve sources supplied selected
browser evidence. Direct HTTP checks were not attempted under the reported
sandbox block, and no HTTP status was measured. The coordinator checker is
research/runs/wm-knw-003/check_sources.py. HTTP success alone is insufficient
to establish source currency, legal applicability or claim support.

The six local functions are proposed and unimplemented. Read spec.yaml for all
holds and unknown handling. A local right record never creates legal existence,
and access to a record never grants a license to exploit its subject. Neutral
owner roles are right holder, authorized steward and official register custodian.
The rights of these roles must be independently evidenced for the actual action.
Local package generation makes no claim of remote availability.
"""
    agents.write_text(content,encoding="utf-8")

queue=HERE/"source-verification.csv"
with queue.open(encoding="utf-8",newline="") as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row["live_status"]="unverified"
    row["version_status"]="unverified"
    row["claim_support_status"]="codex-selected-claims-reviewed"
    row["notes"]="Selected browser text reviewed; see source-review.md. Direct HTTP not attempted under owner-reported sandbox block; no status measured. Current legal consolidation and independent claim review remain open. " + ("Only the ST.96 index was inspected; no schema execution." if row["source_id"]=="SRC-007" else "Displayed versions or document editions are evidence pins, not verified-current guarantees.")
with queue.open("w",encoding="utf-8",newline="") as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator="\n"); writer.writeheader(); writer.writerows(rows)

result=read(HERE/"synthesis.result.json")
validation=read(HERE/"synthesis.validation.json")
adjudication=read(HERE/"adjudication.json")
publication=read(PACKAGE/"publication.json")
spec=json.loads((PACKAGE/"spec.yaml").read_text(encoding="utf-8").split("\n",1)[1])
freeze=read(HERE/"audit-freeze.json")
manifest=read(HERE/"adjudication-run.manifest.json")
for name,expected in freeze["sha256"].items():
    assert digest(HERE/name)==expected,name
assert manifest["input_sha256"]==digest(HERE/"audit-evidence-pack.json")
assert manifest["output_sha256"]==digest(HERE/"synthesis-plan.json")
assert manifest["audit_memo_sha256"]==digest(HERE/"no-tools-audit.md")
assert validation["valid"] and not adjudication["critical_conflicts"]
assert publication["synthesis_sha256"]==spec["publication"]["synthesisSha256"]==digest(HERE/"synthesis.result.json")
assert adjudication["input_sha256"]["codex"]==digest(HERE/"codex.result.json")
assert publication["model_id"]==spec["metaModel"]["id"]=="WM-KNW-003"
assert publication["review_state"]=="reviewable-draft" and not publication["canonical_publishable"]
assert publication["statistics"]==spec["statistics"]==validation["counts"]
for name in ("structure","functions","composition","sources","coverage","model"):
    assert spec[name]==result[name],name
assert spec["serviceLayers"]==result["service_layers"]
assert publication["publication_holds"]==spec["researchAdjudication"]["publicationHolds"]==adjudication["publication_holds"]
assert publication["providers"]==["codex"] and publication["waived_providers"]==["claude","grok"]
assert all(h in page.read_text(encoding="utf-8") for h in publication["publication_holds"])
assert len({s["organization"] for s in result["sources"] if s["primary_source"]})==6
expected_checker=(ROOT/"research/runs/wm-pol-017/check_sources.py").read_text(encoding="utf-8").replace('"WM-POL-017"','"WM-KNW-003"')
assert (HERE/"check_sources.py").read_text(encoding="utf-8")==expected_checker

handoff="""# WM-KNW-003 local publication handoff

Sequence 252 only is complete through local package generation. The result is
valid with zero critical conflicts: 12 primary sources from six organizations,
6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and six proposed
local functions. The package is noncanonical and remains reviewable-draft.

Package: publications/wm-knw-003-intellectual-property-right/
Files: spec.yaml, publication.json, AGENTS.md and index.html.
See local-package.validation.json for digest and projection checks.

The separate frozen no-tools semantic self-audit used only the research pack.
Repository adjudication helpers and PLAN_SCHEMA were used locally; the CLI
that launches Claude was not invoked. Claude and Grok were skipped with zero
attempts under the explicit owner override and existing provider waiver.

Legacy N12 and its unreviewed supplement were reconciled as inputs. The right
is distinct from its subject, application, register record, instruments and
court matter. Registration-only, one-to-one, classes-as-scope and unqualified
conformance assumptions were rejected. See boundary-design.md.

Holds: independent review, source/version verification, qualified jurisdiction
and right-type profiles, executable schemas and conformance. The synthesis
tool adds a second statement of the independent-review hold, making five hold
entries across four categories. No runtime or legal compliance is certified.

Selected official text was reviewed through the browser research tool. Direct
HTTP checks were not attempted under the owner-reported sandbox block; no
HTTP response status was measured. Zero measured HTTP 200 responses is not a
claim that twelve requests failed. check_sources.py matches the WM-POL-017
checker except for the model ID and is ready for the coordinator to run outside
the sandbox. It writes source-http-checks.json. The audit freeze preserves the
original not-attempted report, so archive that file before recording later
checks and retain the frozen evidence pack. Later responses need substantive
content and version review before the source hold can close.

Only this run folder and its publication folder were written. Shared state,
log, status, registry and supplements were left to the coordinator. LOG-ROW.md
contains the per-model row for batch integration. No git command, deployment,
server operation or external write was performed. No other model was started.
The branch was read from .git/HEAD; clean-tree inspection was intentionally
omitted under the no-git and concurrent-work overrides.

Validation used the bundled Python executable:
C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe

The existing dependency copy was supplied through PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps

PYTHONDONTWRITEBYTECODE=1 prevented repository import cache writes. No dependency
was installed and no shared tool was changed. Repository validation, comparison,
synthesis, source-queue and publication tools completed successfully. The local
finalizer verified frozen evidence, publication digests, all projected sections,
visible holds, counts, checker equivalence and ASCII punctuation.

No blocking problem remains for this authorized local reviewable package.
Coordinator-owned source verification and batch integration remain outstanding.
"""
(HERE/"HANDOFF.md").write_text(handoff,encoding="utf-8")
row="| 2026-10-06 | WM-KNW-003 local publication | complete | Sequence 252 Intellectual Property Right written to publications/wm-knw-003-intellectual-property-right as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 12 primary sources from 6 organizations, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Right identity remains distinct from subject, application, register entry, contract and dispute; registration, territorial effects, scope, partial title and continuity are evidence-qualified. Independent-review, source/version, legal-profile and executable-conformance holds remain. Direct HTTP not attempted under the reported sandbox block; no status measured; coordinator checker prepared. Shared bookkeeping is deferred to the coordinator. |\n"
(HERE/"LOG-ROW.md").write_text(row,encoding="utf-8")

for directory in (HERE,PACKAGE):
    for file in directory.iterdir():
        if file.is_file():
            text=file.read_text(encoding="utf-8")
            assert text.isascii(),f"Non-ASCII content: {file}"
            if file.suffix==".json":
                decoded=json.dumps(json.loads(text),ensure_ascii=False)
                assert decoded.isascii(),f"Escaped non-ASCII content: {file}"
            assert not re.search("[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]",text),file

report={"model_id":"WM-KNW-003","sequence":252,"checked_at":NOW,"valid":True,"critical_conflicts":0,"counts":validation["counts"],"primary_source_organizations":6,"review_state":"reviewable-draft","canonical_publishable":False,"synthesis_sha256":digest(HERE/"synthesis.result.json"),"package_files":{p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},"checks":["Repository schema and semantic validation", "Frozen evidence and local audit plan hashes", "Publication identity, counts and synthesis digest", "All projected model sections equal synthesis", "Provider waiver and publication holds visible", "Research and package ASCII punctuation", "Coordinator HTTP checker equals precedent except model ID"],"http_status_measured":False,"http_attempt_count":0,"http_200_count":0,"write_scope":["research/runs/wm-knw-003/","publications/wm-knw-003-intellectual-property-right/"]}
write(HERE/"local-package.validation.json",report)
print(json.dumps({"valid":True,"critical_conflicts":0,"counts":validation["counts"],"publication_folder":str(PACKAGE),"http_status_measured":False}))
