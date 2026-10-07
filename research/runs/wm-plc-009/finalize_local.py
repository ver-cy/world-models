"""Verify and finish only the WM-PLC-009 run and publication package."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-plc-009-indoor-space'
def read(path): return json.loads(path.read_text(encoding='utf-8'))
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value): path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Normalize publisher display punctuation locally; never alter synthesis bytes.
page=PACKAGE/'index.html'
text=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    text=text.replace(old,new)
page.write_text(text,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis package was generated locally as a noncanonical reviewable draft. Codex\nis the sole active provider; Claude and Grok were skipped with zero attempts\nunder the owner-authorized waiver. The separate local no-tools self-audit is\nnot independent external review.\n\nIndependent review, source/version verification, adopting profiles and\nexecutable conformance remain holds. Direct HTTP checks were not attempted\nunder the owner-reported sandbox restriction; all response statuses are\nunmeasured. Seven source documents were browser-readable and the IndoorGML\ndocument was reviewed through selected official indexed excerpts after full\nretrieval failed. See spec.yaml for all holds. Local package generation does\nnot establish deployment or remote availability.\n\nPreserve historical references subject to the adopted retention and lawful\ndisposal policy; immutable history does not require perpetual sensitive\npayload retention. Neither a graph edge nor this package certifies a safe,\naccessible or currently passable route.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='locally-reviewed-selected-claims'
    row['notes']='Direct HTTP not attempted under owner-reported sandbox restriction; status unmeasured. No independent claim review. See source-review.md. '+('Full document retrieval failed; selected official indexed excerpts only.' if row['source_id']=='SRC-004' else 'Browser-readable document; selected concepts reviewed, not a complete normative or applicability audit.')
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
sha=digest(HERE/'synthesis.result.json')
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==sha
assert manifest['model_id']=='WM-PLC-009' and manifest['slug']=='wm-plc-009-indoor-space'
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and manifest['waived_providers']==['claude','grok']
for key,target in [('model','model'),('sources','sources'),('structure','structure'),('functions','functions'),('composition','composition'),('service_layers','serviceLayers'),('coverage','coverage')]:
    assert spec[target]==result[key],key
assert manifest['statistics']==validation['counts']==spec['statistics']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
for n,expected in read(HERE/'audit-freeze.json')['sha256'].items():
    assert digest(HERE/n)==expected, n
assert (HERE/'check_sources.py').read_bytes()==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_bytes().replace(b'WM-POL-017',b'WM-PLC-009')
for path in list(PACKAGE.iterdir())+list(HERE.iterdir()):
    if path.is_file():
        body=path.read_text(encoding='utf-8')
        assert body.isascii(),path
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',body),path
report=dict(model_id='WM-PLC-009',checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=sha,package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository research schema and semantic validation','Frozen audit input digests and local adjudication plan','Model identity, counts, synthesis digest and complete projection equality','Reviewable state, provider waiver, noncanonical flag and visible holds','ASCII punctuation across run and package','Coordinator checker identical to reference apart from model ID'],direct_http_attempts=0,http_200_count=0,http_note='Statuses unmeasured; coordinator checker pending')
write(HERE/'local-package.validation.json',report)
(HERE/'HANDOFF.md').write_text('''# WM-PLC-009 local publication handoff

Exactly WM-PLC-009 (Indoor Space), queue sequence 352, is complete through local publication. Research and package validation are valid with zero critical conflicts. Counts: 8 sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions.

Package: publications/wm-plc-009-indoor-space/ (spec.yaml, publication.json, AGENTS.md and index.html). Version: 0.1.0. Research state: reviewable-draft, noncanonical. The publication lifecycle value published denotes the generated distribution only; no remote availability is asserted. See local-package.validation.json for projection and digest checks.

The registry has no legacy_alias or existing_spec_ref and no matching relationship-ledger rows. The unreviewed supplement was read and reconciled, not modified or treated as evidence. Persistent space identity, bounded zones, multi-level placement, qualified measurements, navigation cells, occupancy basis and observation sampling are explicitly separated. Neighbor bindings are candidates.

Claude and Grok were skipped with zero attempts under the owner override and existing single-provider waiver. Codex source-grounded research was frozen, separately assessed without tools, validated against the repository adjudication PLAN_SCHEMA, synthesized and published with the repository tools. The Claude-launching adjudication CLI was not called. This is a local self-audit, not independent review.

Holds remain: independent review; source/version verification; adopting building, safety, legal and data-governance profiles; nested schemas, pinned neighbors and executable exchange conformance. Seven source documents were browser-readable. IndoorGML full-document retrieval failed twice; only selected official indexed excerpts and a readable official version-listing page were available. No current-law, safety or complete standards-conformance claim is made.

Direct HTTP was not attempted under the owner-reported sandbox restriction. All eight statuses are unmeasured; zero measured HTTP 200 responses does not mean eight failed responses. check_sources.py is the WM-POL-017 checker with only the model identifier changed. The coordinator can run it outside the sandbox. HTTP success alone must not close substantive source/version/applicability holds. source-verification.csv remains pending.

Only this run folder and publication folder were written. Shared state, log, status, registry and card supplements were not changed. LOG-ROW.md is a single row for coordinator integration. No git command, deployment, server operation or next-model work was performed.

Validation used C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe with PYTHONDONTWRITEBYTECODE=1. The interpreter lacked jsonschema, so PYTHONPATH used the same existing read-only copy as WM-POL-017: R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps. No tool or dependency was modified.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-PLC-009 local publication | complete | Sequence 352 Indoor Space written to publications/wm-plc-009-indoor-space as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 8 sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized waiver. Stable space identity, qualified geometry, overlapping zone membership, navigation cells, typed occupancy and spatial observation evidence preserve external masters. Independent-review, source/version, adopting-profile and executable-conformance holds remain. Direct HTTP not attempted under owner-reported sandbox restriction; statuses unmeasured, coordinator checker prepared. Seven browser-readable source documents and one official indexed-excerpt source. Shared bookkeeping deferred to the coordinator; stopped after this model. |\n',encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],publication=str(PACKAGE))))
