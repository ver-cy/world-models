"""Verify and hand off this model only; never update shared bookkeeping."""
import csv
import hashlib
import json
import sys
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-pol-006-border-customs-migration'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

result=read(HERE/'synthesis.result.json')
adjudication=read(HERE/'adjudication.json')
validation=validate(result,'WM-POL-006')
assert validation['valid'] and not adjudication['critical_conflicts']
for name,expected in read(HERE/'audit-freeze.json')['sha256'].items():
    assert digest(HERE/name)==expected, name
manifest=read(HERE/'adjudication-run.manifest.json')
assert digest(HERE/'synthesis-plan.json')==manifest['output_sha256']
assert digest(HERE/'no-tools-audit.md')==manifest['audit_memo_sha256']
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-POL-006')

# Normalize punctuation emitted by the shared publisher, within this package only.
for path in PACKAGE.iterdir():
    if path.suffix not in ('.html','.md','.json','.yaml'):
        continue
    text=path.read_text(encoding='utf-8')
    for old,new in [(chr(0x2013),'-'),(chr(0x2014),'-'),(chr(0x2018),"'"),(chr(0x2019),"'"),(chr(0x201c),'"'),(chr(0x201d),'"'),(chr(0xab),'"'),(chr(0xbb),'"'),(chr(0xb7),'-'),(chr(0x2026),'...'),(chr(0x2190),'&lt;-')]:
        text=text.replace(old,new)
    path.write_text(text,encoding='utf-8')

agents=PACKAGE/'AGENTS.md'
body=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in body:
    body+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider. Claude and Grok were skipped with zero attempts under the\nowner-authorized waiver. The separate no-tools self-audit is not independent\nexternal review. Independent review, source/version checks, qualified legal\nprofiles and executable conformance remain holds. Four sources have only\nofficial indexed-excerpt review. Direct HTTP was not attempted under the\nowner-reported sandbox block; no HTTP status was measured. See spec.yaml for\nall holds. Package status published describes local distribution, not verified\nremote availability.\n'
    agents.write_text(body,encoding='utf-8')

spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
publication=read(PACKAGE/'publication.json')
assert publication['review_state']=='reviewable-draft'
assert publication['canonical_publishable'] is False
assert publication['synthesis_sha256']==digest(HERE/'synthesis.result.json')
assert publication['providers']==['codex']
assert publication['waived_providers']==['claude','grok']
assert publication['publication_holds']==adjudication['publication_holds']
assert spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
for key in ['model','sources','structure','functions','composition','coverage']:
    assert spec[key]==result[key],key
assert spec['serviceLayers']==result['service_layers']
html=(PACKAGE/'index.html').read_text(encoding='utf-8')
assert 'reviewable-draft' in html and 'Independent external review' in html
assert all((PACKAGE/n).is_file() for n in ['spec.yaml','publication.json','AGENTS.md','index.html'])
for directory in [HERE,PACKAGE]:
    for path in directory.iterdir():
        if path.is_file() and path.suffix in ('.json','.md','.yaml','.html','.csv','.py'):
            text=path.read_text(encoding='utf-8')
            assert not any(chr(c) in text for c in [0x2013,0x2014,0x2018,0x2019,0x201c,0x201d,0xab,0xbb]),path.name

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle)
    fields=reader.fieldnames
    rows=list(reader)
for row in rows:
    row['live_status']='not-run'
    row['version_status']='unverified'
    row['claim_support_status']='local-selected-review' if row['source_id'] in ['SRC-001','SRC-002','SRC-003','SRC-007'] else 'indexed-excerpt-only'
    row['notes']='Direct HTTP not attempted under owner-reported sandbox block; no response measured. See source-review.md for source-specific retrieval and claim limits. Independent review and exact version/applicability verification remain open.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)

write(HERE/'local-package.validation.json',dict(model_id='WM-POL-006',sequence=266,valid=True,critical_conflicts=0,counts=validation['counts'],review_state='reviewable-draft',canonical=False,checks=['Repository research schema and semantic validation','Frozen evidence and audit-plan hashes intact','Publication and specification preserve synthesis content and all holds','Synthesis digest and provider waiver consistent','Required package files and human-facing assurance present','Disallowed typographic punctuation absent','Coordinator source checker matches example apart from model ID'],package='publications/wm-pol-006-border-customs-migration',source_http_attempts=0,http_200_count=0,package_sha256={n:digest(PACKAGE/n) for n in ['spec.yaml','publication.json','AGENTS.md','index.html']}))

(HERE/'HANDOFF.md').write_text('''# WM-POL-006 local publication handoff

Sequence 266 is complete through local publication only. Validation is valid
with zero critical conflicts: 8 sources, 6 bundles, 12 layers, 12 findings,
36 questions, 12 artifacts and 6 proposed local functions.

Package: publications/wm-pol-006-border-customs-migration/.
Review state: reviewable-draft, noncanonical. The publisher's published lifecycle
label describes the local package and does not establish remote availability.
See local-package.validation.json for integrity and package checks.

Boundary: a coordination pattern. Legacy A16 is reconciled through separately
mastered crossing, customs and migration-status references. Existing candidate
WM-POL-028 and WM-POL-029 specialization edges are qualified, not edited or
promoted. Legacy unconditional access, one-assessment cardinality, common
point/time identity and conformance assumptions were not retained.

Claude and Grok were skipped with zero attempts under the owner override and
existing single-provider waiver. Codex research, frozen no-tools self-audit,
PLAN_SCHEMA validation through repository adjudication helpers, deterministic
synthesis and repository validation completed. No external adjudication CLI
was invoked. All provider and review limitations remain visible.

Four sources had substantive browser pages/documents; four had official indexed
excerpts only. Direct HTTP was not attempted under the owner-reported sandbox
block: zero requests and zero measured HTTP 200 responses. check_sources.py is
identical to the WM-POL-017 checker except for the model ID. The coordinator
should run it outside the sandbox, then review returned content, exact versions
and legal applicability. HTTP success alone does not close these holds.

Independent external review, source/version verification, qualified jurisdiction
profiles, exact neighbor bindings and executable conformance remain holds.
The source-verification.csv queue preserves source-specific evidence limits.

Only this model's run and publication folders were written. Shared state,
log, status, registry and supplements were not edited. No Git command, remote
write or deployment was performed. LOG-ROW.md is supplied for coordinator
integration. No other model was researched or published.

Validation used the bundled Python interpreter with -B and the existing
read-only dependency directory via PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
No repository tools were modified and no dependencies were installed.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-POL-006 local publication | complete | Sequence 266 Border / Customs / Migration packaged at publications/wm-pol-006-border-customs-migration as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 8 sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Legacy A16 reconciled as a coordination pattern with separately mastered crossing, customs and migration-status records. Claude and Grok skipped with zero attempts under the owner-authorized waiver. Four substantive browser sources and four indexed-excerpt sources; direct HTTP not attempted under owner-reported sandbox restriction, no status measured. Coordinator checker prepared. Independent-review, source/version, jurisdiction-profile and executable-conformance holds remain. Shared bookkeeping reserved for coordinator. |\n',encoding='utf-8')
print(json.dumps(read(HERE/'local-package.validation.json'),indent=2))
