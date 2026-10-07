"""Check and document this local package only. No shared checkpoint changes."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/"publications/wm-ear-010-ocean-marine-state"
NOW=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
def read(path):
    return json.loads(path.read_text(encoding="utf-8"))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+"\n",encoding="utf-8")

# Normalize generated display punctuation without changing the frozen synthesis.
page=PACKAGE/"index.html"
body=page.read_text(encoding="utf-8")
for old,new in [("\u00b7","-"),("\u2026","..."),("\u2190","&lt;-"),("\u2013","-"),("\u2014","-"),("\u2018","'"),("\u2019","'"),("\u201c",'"'),("\u201d",'"')]:
    body=body.replace(old,new)
page.write_text(body,encoding="utf-8")
agents=PACKAGE/"AGENTS.md"
body=agents.read_text(encoding="utf-8")
if "## Local package assurance" not in body:
    body+="\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Publication lifecycle\nmetadata does not establish remote availability. Codex was the sole research\nprovider; Claude and Grok were skipped under the owner waiver. The separate\nlocal no-tools self-audit is not independent external review.\n\nIndependent review, direct source/version verification, scientific profiles and\nexecutable conformance remain holds. Ten selected source documents were read\nthrough the web research tool. Direct HTTP requests were not attempted because\nof the owner-reported sandbox restriction; status codes and body hashes remain\nunmeasured. The coordinator can run the research folder's check_sources.py.\n\n## Binding bootstrap fields\n\n- Specification URL: https://ver.cy/models/wm-ear-010-ocean-marine-state/spec.yaml (intended catalogue location; remote availability unverified)\n- Storage type URL: supplied by the adopting Dimension before operational use\n- Interface URL: supplied and verified by the adopting Dimension before operational use\n- Processes URL: supplied and verified by the adopting Dimension before operational use\n\nRead the full holds in spec.yaml and the adopting profile before any instance\noperation. Required candidate groups apply within instantiated findings;\nproduction schemas must enforce their conditional applicability.\n"
    agents.write_text(body,encoding="utf-8")

queue=HERE/"source-verification.csv"
with queue.open(encoding="utf-8",newline="") as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row["live_status"]="unverified"
    row["version_status"]="unverified"
    row["claim_support_status"]="selected-content-reviewed-by-codex"
    row["notes"]="Web research tool returned selected document content; see source-review.md. Direct HTTP not attempted under owner-reported sandbox restriction; status and body hash unmeasured. No independent claim review; current immutable version and profile applicability remain open."
with queue.open("w",encoding="utf-8",newline="") as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator="\n");writer.writeheader();writer.writerows(rows)

result=read(HERE/"synthesis.result.json")
validation=read(HERE/"synthesis.validation.json")
adjudication=read(HERE/"adjudication.json")
manifest=read(PACKAGE/"publication.json")
spec=json.loads((PACKAGE/"spec.yaml").read_text(encoding="utf-8").split("\n",1)[1])
sha=digest(HERE/"synthesis.result.json")
assert validation["valid"] and not adjudication["critical_conflicts"]
assert manifest["model_id"]=="WM-EAR-010"
assert manifest["synthesis_sha256"]==spec["publication"]["synthesisSha256"]==sha
assert manifest["review_state"]=="reviewable-draft" and not manifest["canonical_publishable"]
assert manifest["providers"]==["codex"] and manifest["waived_providers"]==["claude","grok"]
assert manifest["statistics"]==validation["counts"]
for key in ("structure","functions","composition","sources","coverage"):
    assert spec[key]==result[key],key
assert spec["serviceLayers"]==result["service_layers"]
assert manifest["publication_holds"]==adjudication["publication_holds"]==spec["researchAdjudication"]["publicationHolds"]
for hold in manifest["publication_holds"]:
    assert hold in (PACKAGE/"index.html").read_text(encoding="utf-8")
freeze=read(HERE/"audit-freeze.json")
for name,expected in freeze["sha256"].items():
    assert digest(HERE/name)==expected,name
audit=read(HERE/"adjudication-run.manifest.json")
assert audit["output_sha256"]==digest(HERE/"synthesis-plan.json")
assert audit["audit_memo_sha256"]==digest(HERE/"no-tools-audit.md")
assert audit["input_sha256"]==digest(HERE/"audit-evidence-pack.json")
checker=(HERE/"check_sources.py").read_text(encoding="utf-8")
assert checker==(ROOT/"research/runs/wm-pol-017/check_sources.py").read_text(encoding="utf-8").replace("WM-POL-017","WM-EAR-010")
questions=[q for b in result["structure"]["bundles"] for l in b["layers"] for f in l["findings"] for q in f["questions"]]
for b in result["structure"]["bundles"]:
    for l in b["layers"]:
        for f in l["findings"]:
            ids={e["id"] for e in f["data_elements"]}
            assert all(set(q["answer_data"])<=ids for q in f["questions"])
for path in PACKAGE.iterdir():
    if path.is_file():
        text=path.read_text(encoding="utf-8")
        assert text.isascii(), "Non-ASCII package text: "+path.name
        assert not re.search("[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]",text),path.name

report={"model_id":"WM-EAR-010","sequence":394,"checked_at":NOW,"valid":True,"critical_conflicts":0,"counts":validation["counts"],"synthesis_sha256":sha,"package_files":{p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},"checks":["Repository schema and semantic validation","Frozen evidence and audit input/output digests","Publication identity, statistics and synthesis digest","Structure, sources, functions, composition, coverage and service projections equal synthesis","Noncanonical reviewable state and all holds visible in manifest/spec/human card","Question answer references resolve within their findings","Checker matches reference implementation except model identifier","Package ASCII punctuation"],"source_http_attempt_count":0,"http_200_count":0,"http_status_measured":False,"limitations":["No independent external review","Source/version, scientific profile and executable conformance holds remain","Design acceptance cases are not executed scientific tests","No remote availability or deployment verification"]}
write("local-package.validation.json",report)
(HERE/"HANDOFF.md").write_text("# WM-EAR-010 local publication handoff\n\nSequence 394 only is complete through local package generation. Validation is\nvalid with zero critical conflicts: 6 bundles, 15 layers, 15 findings,\n45 questions, 15 artifacts, 6 proposed local functions and 10 sources.\n\nPackage: publications/wm-ear-010-ocean-marine-state/\nReview state: reviewable-draft, noncanonical. spec.yaml, publication.json,\nAGENTS.md and the human index.html card were written by the repository\npublisher. See local-package.validation.json for projection and integrity checks.\n\nClaude and Grok were skipped with zero attempts under the owner override and\nexisting single-provider waiver. Codex authored source-grounded research, then\nperformed a separate frozen no-tools self-audit. Repository adjudication helpers\nand PLAN_SCHEMA validated the local plan; no external-provider CLI was invoked.\nThe supplement was read as an untrusted lead and left unchanged. The registry\nhas no legacy alias. Water Body parentage is explicitly reconciled as a\ncandidate reference to a separately mastered subject.\n\nHolds: independent review; direct source/version and license verification;\nscientific and regional/use profiles; nested conditional schemas, scientific\nfixtures and executable conformance. The synthesized manifest has five hold\nentries because the tool adds its standard provider-waiver reminder.\n\nAll ten URLs returned document content through the web research tool for\nselected readings. No direct HTTP request was attempted under the owner-reported\nsandbox restriction, so there are zero measured HTTP 200 responses, not ten\nobserved failures. check_sources.py matches WM-POL-017 except for the model ID.\nThe coordinator can run it outside the sandbox and then review current versions\nand selected claims. HTTP success alone does not close the other holds.\n\nOnly this research folder and this publication folder were written. Shared\nstate, logs, status, registry and supplement files were not edited. LOG-ROW.md\ncontains the coordinator-ready row. No Git command, deployment or server action\nwas performed. The branch was supplied by the owner and not verified with Git.\nThe coordinator owns shared checkpoint updates and any later commit.\n\nValidation used the bundled Python interpreter and the existing read-only\njsonschema dependency copy via PYTHONPATH:\nR:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps\nPYTHONDONTWRITEBYTECODE=1 prevented shared tool cache writes. No dependencies\nwere installed and no repository tool was modified.\n",encoding="utf-8")
(HERE/"LOG-ROW.md").write_text("| 2026-10-07 | WM-EAR-010 local publication | complete | Sequence 394 Ocean / Marine State written to publications/wm-ear-010-ocean-marine-state as a noncanonical reviewable draft. Codex source-grounded research and separate frozen no-tools self-audit completed; validation valid, zero critical conflicts. 10 sources, 6 bundles, 15 layers, 15 findings, 45 questions, 15 artifacts and 6 proposed local functions. Claude and Grok skipped under the owner-authorized single-provider waiver. Assessment aggregate retains separate water-body, observation and product identities; explicit datums, calendars, quantity scales, QC schemes and model classes. Direct HTTP not attempted under owner-reported sandbox restrictions: status unmeasured, zero measured HTTP 200; selected web content reviewed. Independent-review, source/version, scientific-profile and conformance holds remain. Shared checkpoints reserved for coordinator; stopped after this model. |\n",encoding="utf-8")
for path in HERE.iterdir():
    if path.is_file() and path.suffix in (".json",".md",".csv",".py"):
        assert path.read_text(encoding="utf-8").isascii(),path.name
print(json.dumps({"valid":True,"counts":validation["counts"],"critical_conflicts":0,"publication":str(PACKAGE),"holds":len(manifest["publication_holds"])}))
