"""Check only this local package and write its coordinator handoff."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-spc-001-space-object-orbit'
def read(path): return json.loads(path.read_text(encoding='utf-8'))
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value): (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# The shared renderer emits decorative Unicode punctuation. Normalize only this
# generated human-facing package, preserving frozen research and shared tools.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local research assurance' not in text:
    text+='\n## Local research assurance\n\nThis is a local, noncanonical reviewable draft. Codex is the sole active\nprovider. Claude and Grok were skipped with zero attempts under the owner\nwaiver. The separate frozen no-tools self-audit is not independent review.\n\nIndependent review, source/version verification, adopting-profile review and\nexecutable conformance remain holds. Direct HTTP checks were not attempted\nunder the owner-reported sandbox restriction; statuses are unmeasured. Six\nsource documents opened through the web tool; the registration toolkit has\nselected indexed-excerpt support only. See spec.yaml for all holds. Local\npackage generation establishes no remote availability or operational authority.\n'
    agents.write_text(text,encoding='utf-8')

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']=='WM-SPC-001'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['model']==result['model'] and spec['functions']==result['functions']
assert manifest['statistics']==validation['counts']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-SPC-001')
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items(): assert digest(HERE/name)==expected,name
for bundle in result['structure']['bundles']:
    for layer in bundle['layers']:
        for finding in layer['findings']:
            fields={item['id'] for item in finding['data_elements']}
            for question in finding['questions']: assert set(question['answer_data'])<=fields
for file in PACKAGE.iterdir():
    content=file.read_text(encoding='utf-8')
    assert content.isascii(),file
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),file
    assert not re.search(r'\b(?:Orkes'+'tron|Axia'+'cracy|M'+'OS)\b',content,re.I),file

queue=HERE/'source-verification.csv'
if queue.exists():
    with queue.open(encoding='utf-8',newline='') as handle:
        reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
    for row in rows:
        row['notes']='Direct HTTP unattempted; all statuses unmeasured. Selected Codex review only; see source-review.md. '+('Indexed excerpts only; full toolkit retrieval failed.' if row['source_id']=='SRC-005' else 'Document accessible through web tool; selected content reviewed, current-version gate remains open.')
    with queue.open('w',encoding='utf-8',newline='') as handle:
        writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

write('local-package.validation.json',{'model_id':'WM-SPC-001','sequence':392,'checked_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'valid':True,'critical_conflicts':0,'counts':validation['counts'],'review_state':'reviewable-draft','synthesis_sha256':digest(HERE/'synthesis.result.json'),'package_files':{p.name:digest(p) for p in PACKAGE.iterdir()},'checks':['Repository schema and semantic gates passed','Frozen audit evidence unchanged','Plan bound to local no-tools memo using repository adjudication schema','Publication identity, counts and synthesis hash match','Structure, model, functions and service policies match synthesis','Reviewable status, waiver and all holds visible','Question answer groups resolve to candidate fields','Checker equals reference implementation with model identity change','Generated package uses ASCII punctuation'],'http_attempt_count':0,'http_200_count':0,'http_status_measured':False,'scope':'Only research/runs/wm-spc-001 and publications/wm-spc-001-space-object-orbit written; no shared bookkeeping.'})
(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-SPC-001 local publication | complete | Sequence 392 Space Object / Orbit packaged in publications/wm-spc-001-space-object-orbit as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 7 sources, 7 bundles, 14 layers, 14 findings, 56 questions, 14 artifacts and 7 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Distinct object and fragment identity, qualified roles, native orbit time/frame context, competing solutions and evidence-only safety links reconcile legacy P11 and the unreviewed supplement. Six source documents opened through the web tool; registration toolkit uses indexed excerpts only. Direct HTTP unattempted under owner-reported sandbox restriction; statuses unmeasured and coordinator checker supplied. Independent-review, source/version, applicability-profile and executable-conformance holds remain. Shared bookkeeping reserved for the coordinator; stopped after this model. |\n',encoding='utf-8')
(HERE/'HANDOFF.md').write_text('''# WM-SPC-001 local publication handoff

Sequence 392 is complete through local package generation only. Validation is
valid with zero critical conflicts: 7 sources, 7 bundles, 14 layers, 14 findings,
56 questions, 14 artifacts and 7 proposed local functions.

Package: publications/wm-spc-001-space-object-orbit/ with spec.yaml,
publication.json, AGENTS.md and index.html. Review state: reviewable-draft,
noncanonical. See local-package.validation.json for projection and digest checks.

Claude and Grok were skipped with zero attempts under the owner override and
existing waiver. The separate local Codex no-tools self-audit used frozen
evidence and added no facts. record_adjudication.py uses PLAN_SCHEMA from the
repository adjudication tool; its external-provider CLI was not invoked.

Legacy P11 and the unreviewed supplement were reconciled as leads, not truth.
Distinct fragment identities, optional catalogue/registration/mission links,
separate party roles and native epoch semantics correct the key legacy issues.
Mission, hardware, ownership, environment and risk-product masters stay external.

Independent review, source/version verification, adopting-profile review and
executable conformance remain holds. Six documents opened through the web tool;
the registration toolkit has selected indexed support only and failed full
retrieval. Direct HTTP was not attempted under the owner-reported sandbox block.
All direct statuses are unmeasured, with zero measured HTTP 200 responses.

Coordinator: run check_sources.py outside the sandbox. It is the WM-POL-017
checker with only the model ID changed. It writes source-http-checks.json;
preserve the frozen audit evidence pack as the record of pre-check evidence.
A later HTTP report does not retroactively close source, version or substantive
holds or change what the no-tools audit reviewed. Preserve audit provenance if
later adjudicating updated source checks. LOG-ROW.md is the proposed shared log
row; no shared state, log, status, registry or supplement was edited in this run.

No git command, deployment, server access or external provider pass was run.
No other model was researched or written. The coordinator owns shared updates
and commit work. Local publication metadata is not a remote-availability claim.

Validation used the bundled interpreter:
C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
with PYTHONDONTWRITEBYTECODE=1 and the existing read-only dependency copy:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
through PYTHONPATH. No tool or dependency installation was changed.
''',encoding='utf-8')
print(json.dumps({'valid':True,'counts':validation['counts'],'critical_conflicts':0,'folder':str(PACKAGE)}))
