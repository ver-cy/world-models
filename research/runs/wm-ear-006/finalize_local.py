"""Finalize and verify only WM-EAR-006 local outputs; no shared writes."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-ear-006-cryosphere'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def read(path): return json.loads(path.read_text(encoding='utf-8'))
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value): (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis package was generated locally as a noncanonical reviewable draft. Codex\nis the sole active provider. Claude and Grok were skipped under the owner\nwaiver; the separate local no-tools audit is not independent external review.\nIndependent review, source/version verification, component applicability and\nexecutable conformance remain holds. Direct HTTP checks were not attempted\nunder the owner-reported sandbox block; no HTTP response status was measured.\nSee spec.yaml for full holds. Local generation does not establish remote\navailability or authorize operational safety decisions.\n'
    agents.write_text(text,encoding='utf-8')
queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-content-reviewed-by-codex'
    row['notes']='Readable browser text; selected claim support only, no independent review. Direct HTTP not attempted under owner-reported sandbox block; no status measured. Exact versions, archived evidence and operational applicability pending. See source-review.md.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)
result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
sha=digest(HERE/'synthesis.result.json')
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-EAR-006'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==sha
assert manifest['statistics']==spec['statistics']==validation['counts']
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and manifest['waived_providers']==['claude','grok']
for output_key,input_key in [('model','model'),('sources','sources'),('structure','structure'),('functions','functions'),('composition','composition'),('serviceLayers','service_layers'),('coverage','coverage')]:
    assert spec[output_key]==result[input_key]
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
assert not manifest['runtime_requires']
for name,expected in read(HERE/'audit-freeze.json')['sha256'].items():
    assert digest(HERE/name)==expected, name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-EAR-006')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==checker
for directory in (HERE,PACKAGE):
    for file in directory.iterdir():
        if file.is_file():
            text=file.read_text(encoding='utf-8')
            assert text.isascii(), file
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text), file
            assert not re.search(r'\b(?:Ork'+'estron|Axia'+'cracy|M'+'OS)\b',text,re.I),file
report={'model_id':'WM-EAR-006','sequence':379,'checked_at':NOW,'valid':True,'critical_conflicts':0,'counts':validation['counts'],'synthesis_sha256':sha,'package_files':{f.name:digest(f) for f in PACKAGE.iterdir() if f.is_file()},'checks':['Repository schema and semantic validation','Frozen evidence and audit plan/memo hashes intact','Publication model, counts, digest and complete synthesis projection','Reviewable state, noncanonical flag, providers and holds consistent','No required candidate neighbor dependencies','ASCII content and punctuation','Coordinator source checker matches reference except model identifier'],'direct_http_attempts':0,'http_200_count':0,'source_verification_note':'No measured direct HTTP status; selected browser content support only.'}
write('local-package.validation.json',report)
(HERE/'HANDOFF.md').write_text('''# WM-EAR-006 local package handoff

Sequence 379 only is complete through local package generation on 2026-10-07.
Validation is valid, with zero critical conflicts: 10 sources, 6 bundles,
12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed functions.

Package: publications/wm-ear-006-cryosphere/ (version 0.1.0).
Required spec.yaml, publication.json and AGENTS.md are present, along with the
human card index.html. See local-package.validation.json for hashes and checks.
Review state is reviewable-draft and canonical_publishable is false.

Codex completed source-grounded research and a separate frozen no-tools
self-audit. Repository adjudication helpers and PLAN_SCHEMA were used locally;
the default external-provider adjudication CLI was not invoked. Claude and
Grok were skipped with zero attempts under the existing waiver.

The entity root separates a bounded physical subject or monitoring domain from
its observation products and changing outlines. Component-specific quantities,
permafrost thermal duration, inventory versions, uncertainty, original time
precision and source calendars remain explicit. Optional neighbor links are
proposals; no registry relation or legacy specification was registered.
The unreviewed supplement was reconciled as a lead and was not edited.

Holds: independent external review; source and version verification; scientific
component and regional applicability; executable schemas, bindings and
conformance. This is not operational ice-safety or warning certification.

All ten admitted URLs supplied readable browser text for selected content.
Direct HTTP was not attempted under the owner-reported sandbox block: zero
attempts and zero measured 200 responses, with no response status measured.
The coordinator can run check_sources.py outside the sandbox. The checker is
identical to WM-POL-017 except for the model ID. HTTP success alone does not
close claim-support or version gates. See source-review.md and the source queue.

No shared checkpoint, log, status, registry, supplement or other model file was
written. No Git command, deployment, server access or external write was run.
LOG-ROW.md contains the coordinator-ready single row. Shared bookkeeping and
any later integration are reserved for the coordinator. Stop after this model.

Validation used the bundled Python interpreter:
C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
with the existing read-only dependency copy through PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
PYTHONDONTWRITEBYTECODE=1 prevented cache writes. No dependency was installed
and no repository tool was modified.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-EAR-006 local publication | complete | Sequence 379 Cryosphere packaged in publications/wm-ear-006-cryosphere as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 10 sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Bounded subject identity, versioned outlines, distinct ice quantities, thermally defined permafrost, qualified change comparisons and external assessment authority. Independent-review, source/version, component-applicability and executable-conformance holds remain. Selected browser content reviewed for ten sources; direct HTTP not attempted under owner-reported sandbox block, no response status measured, coordinator checker prepared. Shared bookkeeping reserved for the coordinator; stopped after this model. |\n',encoding='utf-8')
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'publication':str(PACKAGE)},indent=2))
