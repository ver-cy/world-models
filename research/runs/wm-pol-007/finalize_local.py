"""Finalize and verify only the WM-POL-007 local package and handoff."""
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
PACKAGE=ROOT/'publications/wm-pol-007-defense-force'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,obj):
    (HERE/name).write_text(json.dumps(obj,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Repository renderer uses decorative punctuation. Normalize only local output.
for name in ['index.html','AGENTS.md']:
    path=PACKAGE/name
    text=path.read_text(encoding='utf-8')
    for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
        text=text.replace(old,new)
    if name=='AGENTS.md' and '## Local package assurance' not in text:
        text+='\n## Local package assurance\n\nThis is a locally generated noncanonical reviewable draft. Codex is the sole\nactive provider. Claude and Grok were skipped with zero attempts under the\nowner-authorized waiver; the separate no-tools self-audit is not independent\nexternal review. No remote availability is asserted by package generation.\n\nIndependent review, source/version verification, qualified legal and security\nprofiles, specialist coverage and executable conformance remain holds. Direct\nHTTP checks were not attempted under the owner-reported sandbox restriction:\nzero attempts and zero measured HTTP 200 responses. Selected browser readings\nare documented in the research run. Weapons, detention and controlled items\nstay at policy level; the model is not an operational command system.\n'
    path.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f);fields=reader.fieldnames;rows=list(reader)
for row in rows:
    row['notes']='Selected official browser content reviewed by Codex only; see source-review.md. Direct HTTP not attempted under owner-reported sandbox restriction; status unmeasured. Version, applicability and independent claim review remain open.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=validate(result,'WM-POL-007')
assert validation['valid'],validation
assert validation==read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
assert not adjudication['critical_conflicts']
assert adjudication['reviewable'] and not adjudication['publishable']
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected,name
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert manifest['model_id']=='WM-POL-007'
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['statistics']==validation['counts']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert all(h in spec['researchAdjudication']['publicationHolds'] for h in manifest['publication_holds'])
page=html.unescape((PACKAGE/'index.html').read_text(encoding='utf-8'))
assert all(h in page for h in manifest['publication_holds'])
expected_checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-POL-007')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==expected_checker
for path in PACKAGE.iterdir():
    text=path.read_text(encoding='utf-8')
    assert text.isascii(),path
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),path
    assert not re.search('Ork'+'estron|Axi'+'acracy|\\bM'+'OS\\b',text,re.I),path
report=dict(model_id='WM-POL-007',checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir()},checks=['Repository schema and semantic validation','Frozen audit input integrity','Publication identity, counts and synthesis digest','Structure and service projection equivalence','Noncanonical review state and all holds in spec and human page','Codex-only provider attribution and visible waiver','ASCII package punctuation and excluded-name scan','Coordinator checker identical to reference except model ID'],direct_http_attempt_count=0,http_200_count=0,http_limitation='Direct HTTP not attempted under owner-reported sandbox restriction')
write('local-package.validation.json',report)
(HERE/'HANDOFF.md').write_text('''# WM-POL-007 local publication handoff

Sequence 267 only is complete through local package generation.
Validation is valid with zero critical conflicts: 8 source records (7 documents,
6 organizations), 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts
and 6 proposed local functions. Package: publications/wm-pol-007-defense-force/.
Review state: reviewable-draft, noncanonical. See local-package.validation.json.

Codex source-grounded research, a separate frozen no-tools self-audit, local
PLAN_SCHEMA adjudication, repository synthesis and publication are complete.
Claude and Grok were skipped with zero attempts under the owner override and
single-provider waiver. The audit is not independent external review.

Legacy A17 and its unreviewed supplement were reconciled as leads and left
unchanged. Institution, unit, public office, mandate and actual deployment
remain distinct; lawful oversight is not subject to a data-owner veto. Dangerous
subjects remain at policy level. No operational force data were collected.

Independent-review, source/version, qualified adoption-profile, specialist
coverage and executable-conformance holds remain visible. Direct HTTP was not
attempted under the owner-reported sandbox block: zero attempts and zero measured
HTTP 200 responses. Selected browser readings are documented in source-review.md.
The coordinator can run check_sources.py outside the sandbox; it matches the
WM-POL-017 checker except for this model ID. HTTP success alone does not close
the substantive source or legal-profile holds. Preserve the frozen unmeasured
report if replacing it with later coordinator observations.

Only this run and its publication folder were written. Shared state, log,
status, registry and supplement integration belong to the coordinator. LOG-ROW.md
contains the standalone row. No Git command, external provider pass, server
operation or deployment was performed. Stop after this model.

Validation interpreter:
C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
The existing read-only jsonschema copy was supplied through PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
PYTHONDONTWRITEBYTECODE=1 prevented cache writes outside the permitted folders.
No dependency installation or repository tool modification was needed.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-POL-007 local publication | complete | Sequence 267 Defense Force packaged at publications/wm-pol-007-defense-force as a noncanonical reviewable draft. Validation valid; zero critical conflicts. 8 source records, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Codex source-grounded research and separate frozen no-tools self-audit completed; Claude and Grok skipped with zero attempts under the owner-authorized waiver. Legacy A17 and supplement reconciled; institutional identity, qualified authority and lawful oversight retained at policy level. Direct HTTP not attempted under the owner-reported sandbox restriction; zero measured responses and coordinator checker supplied. Independent-review, source/version, adoption-profile, specialist-coverage and executable-conformance holds remain. Shared bookkeeping reserved for coordinator. |\n',encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],publication=str(PACKAGE)),indent=2))
