"""Verify and document only this run and its authorized local publication."""
import csv
import hashlib
import html
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-rec-005-standard-spec-artifact'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Only generated presentation punctuation is normalized; frozen evidence is intact.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in content:
    content+='\n## Local package assurance\n\nGenerated locally as a noncanonical reviewable draft. Codex is the sole active\nprovider. Claude and Grok were skipped with zero attempts under the owner waiver.\nThe separate frozen no-tools self-audit is not independent external review.\n\nIndependent review, source/version verification, qualified adoption and rights\nprofiles, and executable conformance remain holds. Direct HTTP was not attempted\nunder the owner-reported sandbox restriction; no HTTP status was measured.\nThe coordinator checker is in research/runs/wm-rec-005/check_sources.py.\nLocal package generation does not establish remote availability.\n'
    agents.write_text(content,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as h:
    reader=csv.DictReader(h);fields=reader.fieldnames;rows=list(reader)
for row in rows:
    row.update(live_status='unverified',version_status='unverified',claim_support_status='selected-passages-reviewed-by-codex',notes='Official browser content reviewed for limited claims; see source-review.md. Direct HTTP not attempted under owner-reported sandbox restriction; no status measured. Coordinator checker pending; current update chain and profile applicability unverified.')
with queue.open('w',encoding='utf-8',newline='') as h:
    writer=csv.DictWriter(h,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']=='WM-REC-005'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['statistics']==validation['counts']==spec['statistics']
for a,b in [('model','model'),('sources','sources'),('structure','structure'),('functions','functions'),('composition','composition'),('service_layers','serviceLayers'),('coverage','coverage')]:
    assert result[a]==spec[b],a
for hold in manifest['publication_holds']:
    assert hold in spec['researchAdjudication']['publicationHolds']
    assert hold in html.unescape(page.read_text(encoding='utf-8'))
field_ids={d['id'] for b in result['structure']['bundles'] for l in b['layers'] for f in l['findings'] for d in f['data_elements']}
assert all(a in field_ids for b in result['structure']['bundles'] for l in b['layers'] for f in l['findings'] for q in f['questions'] for a in q['answer_data'])
for file in PACKAGE.iterdir():
    text=file.read_text(encoding='utf-8')
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),file
    assert text.isascii(),file
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-REC-005')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==checker
report=dict(model_id='WM-REC-005',checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir()},checks=['Repository schema and semantic validation','Frozen audit evidence and schema-valid local plan','Publication identity, counts, synthesis digest and full projection equality','All question answer references resolve to candidate fields','Provider waiver and every hold visible in manifest, spec and human page','Package plain ASCII punctuation','Coordinator checker equals example except model identifier'],http_attempt_count=0,http_200_count=0,http_limitation='No measured status; direct checks not attempted under owner-reported sandbox block',shared_file_mutations=False,remote_actions=False)
write(HERE/'local-package.validation.json',report)

(HERE/'HANDOFF.md').write_text('''# WM-REC-005 local publication handoff

Sequence 275 only completed through local package generation. Validation is
valid with zero critical conflicts: 8 primary sources from 4 source organizations,
6 bundles, 12 layers, 12 findings, 36 questions, 36 candidate fields, 12 artifacts
and 6 proposed local functions. Package version 0.1.0 is a noncanonical
reviewable draft at publications/wm-rec-005-standard-spec-artifact/.

The persistent specification work has edition and rendition records. N6 is
reconciled as input; its primary Model / Ontology subject stays with WM-KNW-001.
The unreviewed supplement was checked as leads and left untouched. The generic
record relationship is a candidate reference, not asserted inheritance.

Claude and Grok were skipped with zero attempts under the owner waiver.
Codex performed source-grounded authoring and a separate frozen no-tools
self-audit. The latter is not independent external review. The local plan uses
tools/adjudicate_model_research.py helpers and PLAN_SCHEMA; its provider-launching
CLI was not invoked. Validation, comparison, synthesis, source-queue generation
and publication used repository tools without editing them.

Holds: independent external review; source/version verification; qualified issuer,
adoption, translation and rights profiles; executable instance and conformance
bindings. Five manifest hold strings represent these four substantive categories,
because synthesis also appends its standard waiver notice.

Direct HTTP checks were not attempted under the owner-reported sandbox block.
Zero HTTP 200 responses were measured because zero requests were made, not
because the sources returned errors. Selected official browser evidence is
documented in source-review.md. check_sources.py is the example checker with
only the model identifier changed; the coordinator can run it outside the sandbox.
Preserve the original source-http-checks.json as audit evidence before running
the checker, which writes a new file at that path. The frozen evidence pack
also retains the original no-attempt report. New checks do not retroactively
alter what the local audit knew or close substantive verification holds.

Only this run and this publication folder were written. No shared checkpoint,
status, registry or supplement file was edited. No Git command or remote action
was run. LOG-ROW.md contains the row for coordinator integration. Publication
URLs in the generated package are intended destinations, not remote checks.

Validation used the bundled interpreter:
C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
with the same existing read-only jsonschema dependency copy used by WM-POL-017:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
supplied through PYTHONPATH. No dependency was installed.

See local-package.validation.json for package projection, count, hash, punctuation,
hold visibility and answer-reference checks. Stopped after this model.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-REC-005 local publication | complete | Sequence 275 Standard / Spec Artifact written to publications/wm-rec-005-standard-spec-artifact as a noncanonical reviewable draft. Codex source-grounded research and separate frozen no-tools self-audit completed; validation valid, zero critical conflicts. 8 primary sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Work, edition and rendition identity; N6 boundary reconciled with WM-KNW-001; issuer status, errata, references, rights and conformance evidence kept distinct. Direct HTTP not attempted under owner-reported sandbox restriction; no status measured, coordinator checker supplied. Independent-review, source/version, adoption-profile and executable-conformance holds remain visible. Shared-file integration deferred to the coordinator. |\n',encoding='utf-8')
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'publication_folder':str(PACKAGE),'holds':len(manifest['publication_holds'])},indent=2))
