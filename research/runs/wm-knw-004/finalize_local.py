"""Verify and finish only the WM-KNW-004 local package and run artifacts."""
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
PACKAGE=ROOT/"publications/wm-knw-004-knowledge-article"
sys.path.insert(0,str(ROOT/"tools"))
from validate_model_research import validate
from adjudicate_model_research import PLAN_SCHEMA
from jsonschema import Draft202012Validator

def read(path):
    return json.loads(path.read_text(encoding="utf-8"))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+"\n",encoding="utf-8")

# Normalize generated display punctuation only; the frozen research is unchanged.
page=PACKAGE/"index.html"
content=page.read_text(encoding="utf-8")
for old,new in [("\u00b7","-"),("\u2026","..."),("\u2190","&lt;-"),("\u2013","-"),("\u2014","-"),("\u2018","'"),("\u2019","'"),("\u201c",'"'),("\u201d",'"'),("&mdash;","-"),("&ndash;","-")]:
    content=content.replace(old,new)
page.write_text(content,encoding="utf-8")
agents=PACKAGE/"AGENTS.md"
content=agents.read_text(encoding="utf-8")
if "## Local package assurance" not in content:
    content+="\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider. Claude and Grok were skipped with zero attempts under the\nowner-authorized waiver. The separate no-tools Codex self-audit is not an\nindependent second-provider review.\n\nIndependent review, live source/version verification, qualified adoption\npolicies and executable conformance remain holds. Direct HTTP checks were not\nattempted under the owner-reported sandbox block; all eight statuses are\nunmeasured. See spec.yaml for full holds and the run's source-review.md for\nbrowser evidence. Package generation does not establish remote availability.\n"
    agents.write_text(content,encoding="utf-8")

queue=HERE/"source-verification.csv"
with queue.open(encoding="utf-8",newline="") as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row["live_status"]="unverified"
    row["version_status"]="unverified"
    row["claim_support_status"]="locally-reviewed-with-limits"
    row["notes"]="Selected primary-source text reviewed by Codex through browser service; see source-review.md. Direct HTTP not attempted under owner-reported sandbox block; coordinator checker ready. Release pin, claim support and applicability require further review."
with queue.open("w",encoding="utf-8",newline="") as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator="\n"); writer.writeheader(); writer.writerows(rows)

result=read(HERE/"synthesis.result.json")
validation=validate(result,"WM-KNW-004")
write(HERE/"synthesis.validation.json",validation)
adjudication=read(HERE/"adjudication.json")
manifest=read(PACKAGE/"publication.json")
spec=json.loads((PACKAGE/"spec.yaml").read_text(encoding="utf-8").split("\n",1)[1])
freeze=read(HERE/"audit-freeze.json")
for name,expected in freeze["sha256"].items():
    assert digest(HERE/name)==expected,("Frozen evidence changed",name)
Draft202012Validator(PLAN_SCHEMA).validate(read(HERE/"synthesis-plan.json"))
audit=read(HERE/"adjudication-run.manifest.json")
assert audit["output_sha256"]==digest(HERE/"synthesis-plan.json")
assert audit["audit_memo_sha256"]==digest(HERE/"no-tools-audit.md")
assert not audit["tools_enabled"] and not audit["independent_external_review"]
assert validation["valid"] and not adjudication["critical_conflicts"]
assert manifest["synthesis_sha256"]==spec["publication"]["synthesisSha256"]==digest(HERE/"synthesis.result.json")
assert manifest["review_state"]=="reviewable-draft" and not manifest["canonical_publishable"]
assert manifest["statistics"]==validation["counts"]==adjudication["validation"]["counts"]
for projected,original in [("model","model"),("sources","sources"),("structure","structure"),("functions","functions"),("composition","composition"),("serviceLayers","service_layers"),("coverage","coverage")]:
    assert spec[projected]==result[original],projected
assert manifest["providers"]==["codex"] and set(manifest["waived_providers"])=={"claude","grok"}
assert manifest["publication_holds"]==spec["researchAdjudication"]["publicationHolds"]==adjudication["publication_holds"]
for hold in manifest["publication_holds"]:
    assert hold in html.unescape(page.read_text(encoding="utf-8")),"Hold missing from human page"
assert (HERE/"check_sources.py").read_text(encoding="utf-8")== (ROOT/"research/runs/wm-pol-017/check_sources.py").read_text(encoding="utf-8").replace("WM-POL-017","WM-KNW-004")
assert len(rows)==len(result["sources"])==8
http=read(HERE/"source-http-checks.json")
assert http["attempt_count"]==0 and all(row["http_status"] is None for row in http["sources"])
attempts=read(HERE/"provider-attempts.json")["providers"]
assert all(p["status"]=="skipped" and p["attempt_count"]==0 and not p["result_admitted"] for p in attempts)
for file in [*HERE.iterdir(),*PACKAGE.iterdir()]:
    if not file.is_file():
        continue
    text=file.read_text(encoding="utf-8")
    assert not re.search("[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]",text),file
    assert text.isascii(),file
for file in PACKAGE.iterdir():
    assert file.is_file(),"Unexpected nested package directory"
report=dict(model_id="WM-KNW-004",checked_at=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),valid=True,critical_conflicts=0,counts=validation["counts"],synthesis_sha256=digest(HERE/"synthesis.result.json"),package_files={p.name:digest(p) for p in PACKAGE.iterdir()},checks=["Repository research schema and semantic validation", "Frozen input digests and local audit plan schema", "Publication identity, counts and synthesis digest", "All research projections equal synthesis", "Visible holds on spec, manifest and human page plus AGENTS assurance", "Provider skips, source gate and exact coordinator checker template", "ASCII English authored content and plain-hyphen punctuation"],http_attempt_count=0,http_200_count=0,http_limitation="All eight statuses unmeasured; direct checks deferred under owner-reported sandbox block",scope="Only research/runs/wm-knw-004 and publications/wm-knw-004-knowledge-article written; shared integration belongs to coordinator")
write(HERE/"local-package.validation.json",report)
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation["counts"],publication_folder=str(PACKAGE)),indent=2))
