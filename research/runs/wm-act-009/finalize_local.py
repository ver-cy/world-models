"""Finalize and verify only this model's local publication and handoff."""
import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-act-009-method-procedure'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

adjudication=read(HERE/'adjudication.json')
synthesis=read(HERE/'synthesis.result.json')
validation=validate(synthesis,'WM-ACT-009')
assert validation['valid'] and not adjudication['critical_conflicts']
assert adjudication['status']=='reviewable-draft' and not adjudication['publishable']
assert PACKAGE.resolve().parent == (ROOT/'publications').resolve()
for name in ['spec.yaml','publication.json','AGENTS.md','index.html']:
    assert (PACKAGE/name).is_file(),name

# Normalize only generated display punctuation; the frozen evidence is untouched.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
agent_text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in agent_text:
    agent_text+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Package lifecycle\nstatus does not establish remote availability. Codex is the sole active provider;\nClaude and Grok were skipped with zero attempts. The separate frozen no-tools\naudit is a local self-audit, not independent external review.\n\nPublication holds:\n\n'
    agent_text+='\n'.join('- '+h for h in adjudication['publication_holds'])+'\n'
    agents.write_text(agent_text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-passages-reviewed-by-codex'
    row['notes']='Browser content opened and selected passages reviewed; no independent review. Direct HTTP not attempted under owner-reported sandbox restriction; no status measured. See source-review.md; coordinator must run check_sources.py and assess versions, rights and applicability.'
    if row['source_id']=='SRC-001':
        row['notes']+=' Historical guidance with an internal five-year review caveat; current authority not established.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

spec_text=(PACKAGE/'spec.yaml').read_text(encoding='utf-8')
spec=json.loads(spec_text.split('\n',1)[1] if spec_text.startswith('#') else spec_text)
publication=read(PACKAGE/'publication.json')
recovered={k:spec[k] for k in ['model','sources','structure','functions','composition','coverage']}
recovered.update(schema_version='1.0.0',service_layers=spec['serviceLayers'])
assert recovered==synthesis, 'Package semantic projection differs from synthesis'
assert validate(recovered,'WM-ACT-009')['valid']
assert publication['statistics']==validation['counts']==spec['statistics']
assert publication['synthesis_sha256']==digest(HERE/'synthesis.result.json')==spec['publication']['synthesisSha256']
assert publication['review_state']=='reviewable-draft' and not publication['canonical_publishable']
assert publication['providers']==['codex'] and set(publication['waived_providers'])=={'claude','grok'}
assert publication['publication_holds']==adjudication['publication_holds']==spec['researchAdjudication']['publicationHolds']
assert publication['runtime_requires']==[], 'Unexpected required runtime dependency'
for hold in adjudication['publication_holds']:
    assert hold in agents.read_text(encoding='utf-8')
    import html
    assert html.escape(hold) in content
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-ACT-009')
freeze=read(HERE/'audit-freeze.json')
assert all(digest(HERE/name)==expected for name,expected in freeze['sha256'].items())
assert read(HERE/'adjudication-run.manifest.json')['output_sha256']==digest(HERE/'synthesis-plan.json')

handoff='''# WM-ACT-009 local publication handoff

Sequence 231 only is complete through local package generation. Validation is
valid with zero critical conflicts. Counts: 7 primary sources from 5 issuing
organizations, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and
6 proposed local functions.

Package: publications/wm-act-009-method-procedure/
Version: 0.3.0; legacy input: K6 version 0.2.0.
Review state: reviewable-draft, noncanonical. Package lifecycle status published
does not claim deployment or remote availability.

The reusable instruction-work boundary preserves separate edition and adoption
identity. The candidate incoming WM-ACT-003 reference remains process-owned;
its local backlink is derived. Legacy content and the unreviewed supplement
were reconciled without inheriting certification or wildcard imports.

Claude and Grok were skipped with zero attempts under the owner override and
single-provider waiver. Codex performed source-grounded research and a separate
frozen no-tools semantic self-audit. Repository adjudication helpers and
PLAN_SCHEMA validated the local plan without invoking its external-provider CLI.
The deterministic synthesis and research validators passed. Package projection,
counts, digests, provider disclosure, holds and content punctuation also passed.

Independent external review, source/version authority, qualified adoption
profiles and executable conformance remain holds. In particular EPA QA/G-6 is
historical guidance whose current authority is not established. Seven browser
sources were opened and selected passages inspected. Direct HTTP checks were
not attempted under the owner-reported sandbox restriction. Zero measured HTTP
200 responses means no measurements, not a failed retrieval count.

Coordinator action: run check_sources.py outside the sandbox, then review source
content, versions, errata, licensing and applicability. A successful HTTP status
alone does not close the source hold. The script is identical to wm-pol-017's
checker apart from its model ID. The frozen report remains evidence of what was
known during this audit; if replaced with coordinator measurements, preserve the
original alongside audit-freeze.json and record the later evidence separately.

Only research/runs/wm-act-009/ and publications/wm-act-009-method-procedure/ were
written by this task. No git command, deployment, server access or shared-file
update was performed. Shared queue, status, registry, supplement and stream
bookkeeping are left to the coordinator. LOG-ROW.md contains the requested
single table row. No further model was started.

Validation used the bundled Python interpreter with PYTHONDONTWRITEBYTECODE=1
and the same existing read-only jsonschema dependency copy as wm-pol-017:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
No dependency installation or repository tool modification was needed.
'''
(HERE/'HANDOFF.md').write_text(handoff,encoding='utf-8')
log='| 2026-10-06 | WM-ACT-009 local publication | complete | Sequence 231 Method / Procedure packaged at publications/wm-act-009-method-procedure as a noncanonical reviewable draft. Codex source-grounded research and separate frozen no-tools self-audit completed; validation valid, zero critical conflicts. 7 primary sources from 5 organizations, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized waiver. Reusable instruction identity, immutable editions, scoped adoption and the incoming process-owned reference reconciled with legacy K6 and the unreviewed supplement. Independent-review, source/version, qualified-adoption and executable-conformance holds remain. Direct HTTP not attempted; no status measured; coordinator checker prepared. Shared bookkeeping deferred to the coordinator. |\n'
(HERE/'LOG-ROW.md').write_text(log,encoding='utf-8')

files=[p for folder in [HERE,PACKAGE] for p in folder.rglob('*') if p.is_file()]
text_files=[p for p in files if p.suffix in ['.json','.md','.yaml','.html','.csv','.py']]
for path in text_files:
    text=path.read_text(encoding='utf-8')
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text), f'Non-plain punctuation: {path}'
    assert text.isascii(), f'Non-ASCII content: {path}'
write(HERE/'local-package.validation.json',dict(model_id='WM-ACT-009',checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,review_state='reviewable-draft',canonical=False,validation=validation,checks=['Frozen evidence hashes intact','Audit plan validates against repository PLAN_SCHEMA','Synthesis passes repository schema and semantic validator','Package projection exactly equals synthesis','Publication and specification digest and counts match','Waived providers and every hold visible in publication artifacts','No required runtime dependency asserted','Checker matches wm-pol-017 except model identifier','English ASCII punctuation in all generated text files','LOG-ROW.md is a single Markdown table row'],package='publications/wm-act-009-method-procedure',package_sha256={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},direct_http_attempt_count=0,direct_http_status_measured=False,independent_external_review=False))
print(json.dumps(read(HERE/'local-package.validation.json'),indent=2))
