"""Verify this local package and write model-only coordinator handoff files."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/"publications/wm-act-022-experiment-run"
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
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=="WM-ACT-022"
assert manifest['slug']=="wm-act-022-experiment-run"
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/"synthesis.result.json")
assert manifest['review_state']==adjudication['status']=="reviewable-draft"
assert not manifest['canonical_publishable'] and not spec['publication']['publishableCanonical']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['statistics']==spec['statistics']==validation['counts']
for key in ('model','sources','structure','functions','composition','coverage'):
    assert spec[key]==result[key],key
assert spec['serviceLayers']==result['service_layers']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
freeze=read(HERE/"audit-freeze.json")
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected,"Frozen evidence changed: "+name
assert digest(ROOT/"card-supplements/wm-act-022-experiment-run.json")==freeze['supplement_sha256']
audit=read(HERE/"adjudication-run.manifest.json")
assert audit['output_sha256']==digest(HERE/"synthesis-plan.json")
assert audit['audit_memo_sha256']==digest(HERE/"no-tools-audit.md")
assert audit['input_sha256']==digest(HERE/"audit-evidence-pack.json")
checker=(HERE/"check_sources.py").read_text(encoding="utf-8")
assert checker==(ROOT/"research/runs/wm-pol-017/check_sources.py").read_text(encoding="utf-8").replace("WM-POL-017","WM-ACT-022")

# The repository publisher emits display punctuation. Normalize this package
# only; preserve all frozen research and synthesis bytes.
page=PACKAGE/"index.html"
text=page.read_text(encoding="utf-8")
for old,new in [("\u00b7","-"),("\u2026","..."),("\u2190","&lt;-"),("\u2013","-"),("\u2014","-"),("\u2018","'"),("\u2019","'"),("\u201c",'"'),("\u201d",'"'),("\u00ab",'"'),("\u00bb",'"')]:
    text=text.replace(old,new)
text=text.replace('<strong>Published.</strong>', '<strong>Local reviewable draft package.</strong> Remote availability has not been checked.')
page.write_text(text,encoding="utf-8")
agents=PACKAGE/"AGENTS.md"
text=agents.read_text(encoding="utf-8")
if "## Local package assurance" not in text:
    text+="\n## Local package assurance\n\nThis package was generated locally. Its publication lifecycle field does not\nestablish remote availability. Codex is the sole active provider; Claude and\nGrok were skipped with zero attempts. The separate local no-tools self-audit\nis not independent external review. No direct HTTP check was attempted in\nthe sandbox; source status remains unmeasured.\n\nCurrent publication holds:\n\n"
    text+="\n".join("- "+h for h in adjudication['publication_holds'])+"\n"
    agents.write_text(text,encoding="utf-8")

queue=HERE/"source-verification.csv"
with queue.open(encoding="utf-8",newline="") as h:
    reader=csv.DictReader(h); fields=reader.fieldnames; rows=list(reader)
assert len(rows)==8
for row in rows:
    row.update(live_status="unverified",version_status="unverified",claim_support_status="selected-sections-reviewed-by-codex",notes="Browser-readable selected evidence documented in source-review.md; not independent review. Direct HTTP not attempted under owner-reported sandbox block; no measured status or response hash. Coordinator checker pending. Profile applicability and version verification remain open.")
with queue.open("w",encoding="utf-8",newline="") as h:
    writer=csv.DictWriter(h,fieldnames=fields,lineterminator="\n"); writer.writeheader(); writer.writerows(rows)

for folder in (HERE,PACKAGE):
    for file in folder.iterdir():
        if file.is_file():
            text=file.read_text(encoding="utf-8")
            assert text.isascii(),str(file)
            assert not re.search("[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]",text),str(file)
assert all(h in page.read_text(encoding="utf-8") for h in adjudication['publication_holds'])
report=dict(model_id="WM-ACT-022",sequence=240,checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/"synthesis.result.json"),package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=["Repository research schema and semantic validation", "Frozen evidence and no-tools audit plan digests", "Registry name, six outgoing reference targets and event boundary", "Published projections equal synthesis", "Publication counts, identity and synthesis digest", "Reviewable state, noncanonical flag and visible holds in spec, manifest, page and AGENTS", "ASCII-only package and run content", "Source checker equal to WM-POL-017 except model ID", "Supplement hash unchanged"],direct_http_attempt_count=0,http_200_count=0,http_status_measured=False,write_scope=["research/runs/wm-act-022/","publications/wm-act-022-experiment-run/"],limitations=["Structural validation does not certify executable instances, scientific validity or compliance.","Remote publication availability was not checked; source verification and independent external review remain holds."])
write(HERE/"local-package.validation.json",report)

(HERE/"HANDOFF.md").write_text("""# WM-ACT-022 local package handoff

Sequence 240 is complete through local package generation only.
Current registry name: Experiment Run. Queue label: Experiment / Trial.
Publication folder: publications/wm-act-022-experiment-run/.
Review state: reviewable-draft, noncanonical.
Validation: valid; zero schema errors, zero semantic errors and zero critical
conflicts. Counts: 8 primary sources from 6 organizations, 6 bundles, 12 layers,
12 findings, 48 questions, 12 artifacts and 6 proposed local functions.

Codex performed source-grounded research, a separate frozen no-tools self-audit,
local plan validation against tools/adjudicate_model_research.py PLAN_SCHEMA,
comparison, deterministic synthesis, validation and publication. The external
adjudication CLI was not invoked. Claude and Grok were skipped with zero
attempts under the existing owner waiver; they supplied no admitted result.

The boundary is one execution with a persistent record, not a study or complete
trial. Planned/cancelled reservations do not assert actual occurrence. All six
outgoing reference ownership boundaries and inbound study containment were
reconciled. No legacy_alias is registered. The unreviewed supplement was read,
qualified against sources and left unchanged.

Independent-review, source/version, specialist-profile and executable-conformance
holds remain visible in the package. Selected browser evidence supports the
proposal. Direct HTTP checks were not attempted because the owner reported the
sandbox block: no HTTP status or response hash was measured. Zero measured
HTTP 200 responses is not a failure count. The coordinator can run
check_sources.py outside the sandbox; it matches the WM-POL-017 checker with
only the model ID changed. source-verification.csv preserves unverified gates.

Shared state, logs, status, registry and supplements were not edited. LOG-ROW.md
contains the model-only row for coordinator integration. No git command or
deployment operation was run, and no server, application backend or site
repository was touched. Generated publication URLs are identifiers, not a
claim of remote availability. No further model was started.

Validation used the bundled Python interpreter and the same read-only
jsonschema dependency copy used by WM-POL-017 through PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
PYTHONDONTWRITEBYTECODE=1 prevented tool imports from creating shared caches.
See local-package.validation.json for projection, digest and assurance checks.
No blocking problem remains for this local reviewable package.
""",encoding="utf-8")
(HERE/"LOG-ROW.md").write_text("| 2026-10-06 | WM-ACT-022 local publication | complete | Sequence 240 Experiment Run (queue label Experiment / Trial) packaged at publications/wm-act-022-experiment-run as a noncanonical reviewable draft. Codex source-grounded research and separate frozen no-tools self-audit completed; validation valid, zero critical conflicts. 8 primary sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized waiver. One-run event boundary, immutable baseline, typed amendments/deviations, explicit non-occurrence and unknown states, attempt lineage and externally mastered study/data/knowledge links. Direct HTTP not attempted under owner-reported sandbox restriction; status unmeasured and coordinator checker prepared. Independent-review, source/version, specialist-profile and executable-conformance holds remain visible. Shared-file integration is reserved for the coordinator; stopped after this model. |\n",encoding="utf-8")
print(json.dumps({"model_id":"WM-ACT-022","valid":True,"critical_conflicts":0,"counts":validation['counts'],"publication":str(PACKAGE),"holds":len(adjudication['publication_holds']),"http_status":"unmeasured; zero attempts"}))
