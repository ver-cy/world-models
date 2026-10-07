"""Verify only this local package and write coordinator handoff artifacts."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-ear-001-weather'
def read(path): return json.loads(path.read_text(encoding='utf-8'))
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value): (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-EAR-001'
assert manifest['slug']=='wm-ear-001-weather'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert manifest['statistics']==validation['counts']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
for name,expected in read(HERE/'audit-freeze.json')['sha256'].items():
    assert digest(HERE/name)==expected,name
audit_manifest=read(HERE/'adjudication-run.manifest.json')
assert audit_manifest['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit_manifest['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-EAR-001')

page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in content:
    content+='\n## Local package assurance\n\nThis package was generated locally as a noncanonical reviewable draft. Codex\nis the sole research provider. Claude and Grok were skipped with zero attempts\nunder the owner-authorized waiver; the separate local no-tools self-audit is\nnot independent external review.\n\nIndependent review, source/version verification, adopting scientific and\nauthority profiles, and executable conformance remain holds. Seven primary\npages were accessible as selected browser text. Direct HTTP checks were not\nattempted under the owner-reported sandbox block; all statuses are unmeasured.\nWMO evidence is a chapter index, not verified normative chapters. See\nresearchAdjudication.publicationHolds in spec.yaml for the complete limitations.\nLocal generation does not establish remote availability.\n'
    agents.write_text(content,encoding='utf-8')
for file in PACKAGE.iterdir():
    if file.is_file():
        text=file.read_text(encoding='utf-8')
        assert text.isascii(),file
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),file
assert 'Claude' in (PACKAGE/'AGENTS.md').read_text(encoding='utf-8')
assert 'reviewable-draft' in page.read_text(encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-text-reviewed-by-codex'
    row['notes']='Selected browser text accessed; direct HTTP unattempted and status unmeasured. No independent verification. See source-review.md. '+('WMO topic index only; current normative edition/chapters unverified.' if row['source_id']=='SRC-002' else 'Immutable revision and adopted-profile verification remain open.' if row['source_id']=='SRC-005' else 'Selected scope only; no complete normative conformance claim.')
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

report={'model_id':'WM-EAR-001','checked_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'valid':True,'critical_conflicts':0,'counts':validation['counts'],'review_state':'reviewable-draft','canonical_publishable':False,'synthesis_sha256':digest(HERE/'synthesis.result.json'),'package_files':{p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},'checks':['Repository schema and semantic validation','Frozen evidence and audit plan/memo digests','Model identity and publication slug','Synthesis digest and projected structure/service equality','Counts, provider waiver and publication holds preserved','Package ASCII punctuation','Coordinator checker identical except model identifier'],'http_attempt_count':0,'http_200_count':0,'http_limitation':'Direct HTTP unattempted under owner-reported sandbox block; all statuses unmeasured.'}
write('local-package.validation.json',report)
(HERE/'HANDOFF.md').write_text('''# WM-EAR-001 local publication handoff

Exactly sequence 374, Weather, completed through local package generation on
2026-10-07. Validation is valid with zero critical conflicts: 7 sources,
6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed
local functions. See local-package.validation.json.

Package: publications/wm-ear-001-weather/ with spec.yaml, publication.json,
AGENTS.md and index.html. Research state is reviewable-draft and noncanonical.
The publication manifest lifecycle is a local distribution state, not evidence
of a deployed page. The broad legacy P4 input was reconciled against the split
ledger; Climate, station, EO and hazard ownership remain external.

Claude and Grok were skipped with zero attempts under the owner waiver.
Codex source-grounded research, frozen separate no-tools self-audit, plan schema
validation through adjudicate_model_research.py helpers, deterministic synthesis
and repository validation are complete. The Claude-launching CLI was not run.

Holds: independent external review; direct source/version verification including
normative WMO chapters and immutable ensemble-guide revision; adopting scientific
and warning-authority profiles; executable nested schemas, mappings and fixtures.
Seven primary pages were accessible as selected browser text. Direct HTTP was
not attempted under the owner-reported sandbox block: all statuses unmeasured,
zero measured HTTP 200 responses. Run check_sources.py outside the sandbox and
complete substantive source and version review before closing that hold.

Only this run folder and publications/wm-ear-001-weather/ were written. Shared
queue/state/log/registry/supplement files were not edited. LOG-ROW.md is ready
for coordinator integration. No Git command, external provider pass, deployment,
server action or work on another model was performed.

Validation used the bundled interpreter and the same read-only dependency copy
as WM-POL-017, through PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
PYTHONDONTWRITEBYTECODE=1 and -B prevented shared Python cache writes. No
repository tool was modified and no dependency was installed.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-EAR-001 local publication | complete | Sequence 374 Weather packaged in publications/wm-ear-001-weather/ as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 7 sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Legacy P4 reconciled with the Climate split; station, EO and hazard masters remain external. Independent-review, source/version, adopting-profile and executable-conformance holds remain. Selected browser text from seven primary pages reviewed; WMO evidence is topic-level only. Direct HTTP unattempted under owner-reported sandbox block; all statuses unmeasured and coordinator checker prepared. Shared bookkeeping deferred to the coordinator; stopped after this model. |\n',encoding='utf-8')
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'publication_folder':str(PACKAGE),'holds':len(adjudication['publication_holds'])}))
