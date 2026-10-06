"""Verify and hand off only this model's local publication package."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-per-002-digital-identity-account'
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

for name in ['index.html','AGENTS.md','spec.yaml','publication.json']:
    path=PACKAGE/name
    content=path.read_text(encoding='utf-8')
    for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
        content=content.replace(old,new)
    path.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in content:
    content+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider; Claude and Grok were skipped under the owner-authorized waiver.\nThe separate frozen no-tools self-audit is not independent external review.\nIndependent review, source/version verification, qualified adoption profiles\nand executable conformance remain holds. Direct HTTP was not attempted under\nthe owner-reported sandbox restriction. Browser reading does not establish\nmeasured HTTP reachability. See spec.yaml for all publication holds.\nLocal package generation does not establish remote availability.\n'
    agents.write_text(content,encoding='utf-8')

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
publication=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert publication['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert publication['review_state']=='reviewable-draft' and not publication['canonical_publishable']
assert publication['statistics']==validation['counts']
assert spec['model']==result['model']
for key,projection in [('structure','structure'),('composition','composition'),('functions','functions'),('service_layers','serviceLayers'),('sources','sources')]:
    assert spec[projection]==result[key],key
assert publication['publication_holds']==spec['researchAdjudication']['publicationHolds']
assert all(hold in (PACKAGE/'index.html').read_text(encoding='utf-8') for hold in publication['publication_holds'])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected,name
assert read(HERE/'adjudication-run.manifest.json')['output_sha256']==digest(HERE/'synthesis-plan.json')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-PER-002')
for path in list(HERE.glob('*.json'))+list(HERE.glob('*.md'))+list(PACKAGE.glob('*')):
    if path.is_file():
        text=path.read_text(encoding='utf-8')
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),path
        assert text.isascii(),path
        assert not re.search(r'\b(?:Ork'+'estron|Axia'+'cracy|M'+'OS)\b',text,re.I),path

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f);fields=reader.fieldnames;rows=list(reader)
for row in rows:
    row['notes']='Selected primary-source browser reading by Codex; see source-review.md. Direct HTTP not attempted under owner-reported sandbox restriction. Complete version/errata and independent claim review remain open.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

write('local-package.validation.json',dict(model_id='WM-PER-002',checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository schema and semantic validation','Frozen evidence and adjudication plan digest','Package projections, source references, counts and synthesis hash','Reviewable status and holds visible in specification, manifest, page and agent instructions','ASCII punctuation and content restrictions','Coordinator checker equals example with model identifier replaced'],direct_http_attempt_count=0,http_200_count=0,problem=None))
(HERE/'HANDOFF.md').write_text('''# WM-PER-002 local publication handoff

Sequence 258 only is complete through local package generation. Validation is
valid with zero critical conflicts: 9 primary sources from 4 organizations,
6 bundles, 12 layers, 12 findings, 48 questions, 36 candidate data elements,
12 artifacts and 6 proposed local functions.

Package: publications/wm-per-002-digital-identity-account/.
Version: 0.3.0-reviewable-draft. Research state: reviewable-draft, noncanonical.
The generated publication lifecycle describes local distribution only; no
remote availability was tested or established.

Claude and Grok were skipped with zero attempts under the existing waiver.
Codex source-grounded research, a separate frozen no-tools self-audit, plan
validation through adjudication helpers and deterministic synthesis completed.
See local-package.validation.json for package projection and integrity checks.

The R4 shared legacy input and unreviewed 2026-10-06 supplement were reconciled.
This entity owns identity-service metadata. WM-XCT-016 retains the register
boundary; the inbound WM-VRT-005 candidate reference leaves application account
state, content and entitlements external. No global uniqueness or legal-effect
claim is inherited. No independent external review is claimed.

Remaining holds: independent review; source/version, errata and licensing;
qualified adoption profiles including nonhuman assurance; nested schemas,
neighbor bindings and executable protocol conformance. Direct HTTP checks were
not attempted under the owner-reported sandbox block: zero measured HTTP 200
responses. Browser evidence is recorded separately in source-review.md.

Coordinator action: run check_sources.py outside the sandbox and review the
resulting source-http-checks.json without treating HTTP success as substantive
verification. Reconcile source-verification.csv and holds as appropriate.
LOG-ROW.md supplies one row for coordinator integration. Shared queue, state,
log, registry and supplement files were not edited. No Git command, server
access or deployment was performed. No other model was researched.

Validation used the bundled Python interpreter with -B and the existing local
dependency copy via PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
No dependencies were installed and no repository tools were edited.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-PER-002 local publication | complete | Sequence 258 Digital Identity / Account packaged at publications/wm-per-002-digital-identity-account as a noncanonical reviewable draft. Validation valid; zero critical conflicts. 9 primary sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Codex research and separate frozen no-tools self-audit completed; Claude and Grok skipped with zero attempts under the owner waiver. Shared R4 legacy reconciled; identity-service entity stays separate from the identity register and online-account lifecycle. Direct HTTP not attempted under the owner-reported restriction; coordinator checker supplied. Independent-review, source/version, adoption-profile and executable-conformance holds remain. Shared bookkeeping reserved for coordinator. |\n',encoding='utf-8')
print(json.dumps(dict(model_id='WM-PER-002',valid=True,critical_conflicts=0,counts=validation['counts'],publication=str(PACKAGE),problem=None)))
