"""Finalize only this model package and the canonical stream checkpoint."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/"publications/wm-pol-017-administrative-procedure-case"
NOW=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def read(path):
    return json.loads(path.read_text(encoding="utf-8"))

def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+"\n",encoding="utf-8")

# Normalize only generated display punctuation; the synthesis bytes stay frozen.
page=PACKAGE/"index.html"
content=page.read_text(encoding="utf-8")
for old,new in [("\u00b7","-"),("\u2026","..."),("\u2190","&lt;-"),("\u2013","-"),("\u2014","-"),("\u2018","'"),("\u2019","'"),("\u201c",'"'),("\u201d",'"')]:
    content=content.replace(old,new)
page.write_text(content,encoding="utf-8")
agents=PACKAGE/"AGENTS.md"
text=agents.read_text(encoding="utf-8")
if "## Local package assurance" not in text:
    text+="\n## Local package assurance\n\nThis package is a reviewable draft generated locally. Codex is the sole active\nprovider; Claude and Grok were skipped under the owner-authorized waiver. The\nseparate local no-tools self-audit is not independent external review.\n\nIndependent review, live source/version verification, legal-profile review and\nexecutable conformance remain holds. All eight direct source requests were\nblocked before a response, so the measured HTTP 200 count is zero. See\n`spec.yaml` for the full holds. Local package generation does not establish\nremote availability or canonical status.\n"
    agents.write_text(text,encoding="utf-8")

queue=HERE/"source-verification.csv"
with queue.open(encoding="utf-8",newline="") as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row["notes"]="Direct HTTP status unmeasured: sandbox WinError 10013. Selected claim support reviewed by Codex, not independently; see source-review.md and source-http-checks.json. " + ("Full consolidated retrieval/current legal version unresolved." if row["source_id"] in ("SRC-002","SRC-007") else "Browser full document available; review restricted to cited sections. Current version/applicability gate remains open.")
with queue.open("w",encoding="utf-8",newline="") as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator="\n");writer.writeheader();writer.writerows(rows)

with (ROOT/"research/status.csv").open(encoding="utf-8",newline="") as handle:
    rows=list(csv.DictReader(handle))
valid=sum(row["validation_status"]=="valid" for row in rows)
next_row=next(row for row in rows if row["validation_status"]!="valid")
state_path=ROOT/"research/single-stream/STATE.json"
state=read(state_path)
state.update(valid_count=valid,remaining_count=len(rows)-valid,next_sequence=int(next_row["sequence"]),next_model=next_row["model_id"],current_model="WM-POL-017",current_phase="local-reviewable-draft-published-stopped",updated_at=NOW,provider_policy="single-provider-waiver",publication_policy="local-reviewable-draft-only-owner-override")
state["external_provider_state"]={p:"Skipped for 2026-10-06 run under owner override and single-provider waiver; historical terminal timeout preserved" for p in ("claude","grok")}
state["last_local_publication"]={"model_id":"WM-POL-017","sequence":198,"folder":"publications/wm-pol-017-administrative-procedure-case","review_state":"reviewable-draft","validation":"valid","critical_conflicts":0,"sources":8,"http_200_count":0,"source_http_note":"All direct requests blocked locally before a response; browser evidence recorded separately"}
state["checkpoint_note"]="Counts regenerated from status.csv, including an already-valid out-of-order sequence 343. Historical live_completed_count is preserved and was not reverified. Exactly one model processed; next model identified only."
write(state_path,state)

log=ROOT/"research/single-stream/LOG.md"
line="| 2026-10-06 | WM-POL-017 local publication | complete | Administrative Procedure / Case written to publications/wm-pol-017-administrative-procedure-case as a reviewable draft. Codex source-grounded research and separate frozen no-tools self-audit completed; validation valid, zero critical conflicts. 8 sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped under the owner-authorized single-provider waiver; historical timeout evidence preserved. Persistent case identity, optional application/decision references, qualified rights and time assertions, separate court cases and controlled record continuity. All 8 direct HTTP requests blocked locally before response: 0 measured HTTP 200; selected browser source evidence documented. Independent-review, source/version, jurisdiction-profile and conformance holds remain visible. Regenerated queue: 199 valid, 202 remaining, including previously valid sequence 343. Next incomplete sequence 199 WM-POL-018; stopped after this model. |"
old=log.read_text(encoding="utf-8")
assert "| 2026-10-06 | WM-POL-017 local publication |" not in old
log.write_text(old.rstrip()+"\n"+line+"\n",encoding="utf-8")

result=read(HERE/"synthesis.result.json")
validation=read(HERE/"synthesis.validation.json")
adjudication=read(HERE/"adjudication.json")
manifest=read(PACKAGE/"publication.json")
spec=json.loads((PACKAGE/"spec.yaml").read_text(encoding="utf-8").split("\n",1)[1])
digest=hashlib.sha256((HERE/"synthesis.result.json").read_bytes()).hexdigest()
assert validation["valid"] and not adjudication["critical_conflicts"]
assert manifest["synthesis_sha256"]==spec["publication"]["synthesisSha256"]==digest
assert manifest["review_state"]=="reviewable-draft" and not manifest["canonical_publishable"]
assert spec["structure"]==result["structure"] and spec["serviceLayers"]==result["service_layers"]
assert manifest["statistics"]==validation["counts"]
assert all(hold in spec["researchAdjudication"]["publicationHolds"] for hold in manifest["publication_holds"])
for file in PACKAGE.iterdir():
    text=file.read_text(encoding="utf-8")
    assert not re.search("[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]",text),file
    assert text.isascii(),file
report={"model_id":"WM-POL-017","checked_at":NOW,"valid":True,"critical_conflicts":0,"counts":validation["counts"],"synthesis_sha256":digest,"package_files":{file.name:hashlib.sha256(file.read_bytes()).hexdigest() for file in PACKAGE.iterdir()},"checks":["Repository research schema and semantic validation", "Frozen local audit plan and input digests", "Publication identity, counts and synthesis digest", "Projected structure and service rules equal synthesis", "Reviewable state, noncanonical flag and visible holds", "Generated package ASCII punctuation"],"http_200_count":0,"http_limitation":"All eight direct source checks blocked by sandbox before response"}
write(HERE/"local-package.validation.json",report)
print(json.dumps({"valid":True,"queue_valid":valid,"queue_remaining":len(rows)-valid,"next_sequence":int(next_row["sequence"]),"next_model":next_row["model_id"]}))
