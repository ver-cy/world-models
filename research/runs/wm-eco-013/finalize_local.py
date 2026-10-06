"""Verify only the WM-ECO-013 local package and write coordinator handoff."""
import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-eco-013-crypto-token'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

result=read(HERE/'synthesis.result.json')
validation=validate(result,'WM-ECO-013')
assert validation['valid'],validation
write(HERE/'synthesis.validation.json',validation)
adjudication=read(HERE/'adjudication.json')
assert not adjudication['critical_conflicts']
assert adjudication['reviewable'] and not adjudication['publishable']
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected,name
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-ECO-013')

# Repository publisher uses typographic separators. Normalize only this generated page.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
marker='## Local package assurance'
if marker not in text:
    text+='\n'+marker+'\n\nGenerated locally as a noncanonical reviewable draft. The publication lifecycle\nlabel does not establish deployment or remote availability. Codex is the sole\nactive provider; Claude and Grok were skipped with zero attempts under the\nowner-authorized waiver. The separate local no-tools audit is self-review.\n\n'
    text+='\n'.join('- '+hold for hold in adjudication['publication_holds'])+'\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-claims-reviewed-by-codex'
    row['notes']='Direct HTTP not attempted under owner-reported sandbox restriction; no status measured. Coordinator checker pending. See source-review.md for exact admitted scope. '
    if row['source_id'] in ('SRC-007','SRC-008'):
        row['notes']+='Authority rulebook read; original EUR-Lex retrieval challenged; current consolidation unpinned.'
    elif row['source_id']=='SRC-009':
        row['notes']+='Landing-page evidence only; later FATF changes explicitly not covered.'
    elif row['source_id']=='SRC-001':
        row['notes']+='Review status; immutable revision and namespace profile unpinned.'
    else:
        row['notes']+='Selected document sections read through browser; no implementation or independent source verification.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
synthesis_digest=digest(HERE/'synthesis.result.json')
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==synthesis_digest
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['statistics']==validation['counts']
for package_key,result_key in [('model','model'),('sources','sources'),('structure','structure'),('functions','functions'),('composition','composition'),('serviceLayers','service_layers'),('coverage','coverage')]:
    assert spec[package_key]==result[result_key],package_key
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
for hold in manifest['publication_holds']:
    assert hold in agents.read_text(encoding='utf-8')
for file in PACKAGE.iterdir():
    if file.is_file():
        text=file.read_text(encoding='utf-8')
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),file
        assert text.isascii(),file
report={'model_id':'WM-ECO-013','sequence':248,'checked_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'valid':True,'critical_conflicts':0,'counts':validation['counts'],'primary_source_organizations':len({s['organization'] for s in result['sources'] if s['primary_source']}),'synthesis_sha256':synthesis_digest,'package_files':{p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},'checks':['Repository schema and semantic validator','Frozen audit inputs unchanged','Adjudication PLAN_SCHEMA and local self-audit manifest','Package identity, counts, providers and synthesis digest','Exact projected model, sources, structure, functions, composition and service rules','Visible reviewable state, noncanonical flags and holds','ASCII punctuation','Coordinator source checker matches reference except model ID'],'direct_http_attempt_count':0,'measured_http_status_count':0,'deployment_performed':False,'shared_files_updated':False}
write(HERE/'local-package.validation.json',report)

(HERE/'HANDOFF.md').write_text('''# WM-ECO-013 local publication handoff

Sequence 248 only is complete through local package generation on 2026-10-06.
Validation: valid. Critical conflicts: zero. Review state: reviewable-draft,
noncanonical. Counts: 10 primary sources from 7 organizations, 6 bundles,
12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions.

Package: publications/wm-eco-013-crypto-token/ containing spec.yaml,
publication.json, AGENTS.md and the human index.html card.
See local-package.validation.json for digest and projection checks.

Claude and Grok were skipped with zero attempts under the existing owner waiver.
Codex performed source-grounded research, a separate frozen no-tools self-audit,
local PLAN_SCHEMA adjudication, deterministic synthesis and repository validation.
The Claude-launching adjudicator CLI was not invoked. No independent external
review is claimed. No legacy alias or relation-ledger row existed for this model.
The supplement was an untrusted lead; reconciliations are in boundary-design.md.

Holds: independent external review; live source/version verification; qualified
jurisdiction, rights and financial-policy review; executable instance schemas,
profile bindings and conformance. The synthesizer adds a repeated waiver hold.
Direct HTTP was not attempted under the owner-reported sandbox restriction:
zero statuses measured. Browser claim evidence and retrieval limits are in
source-review.md. EUR-Lex returned robot challenges; ESMA rulebook articles were
read instead. FATF evidence is limited to its dated landing-page overview.

Coordinator: run check_sources.py outside the sandbox and review source contents,
versions and applicability; HTTP 200 does not close substantive assurance holds.
Integrate LOG-ROW.md and per-model status into shared bookkeeping after the batch.
No shared state, status, registry, supplement, site or server file was edited.
No deployment or Git command was performed. No further model was started.

Validation used the bundled interpreter:
C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
with -B and PYTHONDONTWRITEBYTECODE=1. jsonschema was supplied through PYTHONPATH
from the same existing read-only dependency copy as WM-POL-017:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
No dependency was installed and no repository tool was edited.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-ECO-013 local publication | complete | Sequence 248 Crypto / Token written to publications/wm-eco-013-crypto-token as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 10 primary sources from 7 organizations, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized waiver. Explicit token granularity and ledger identity separate holdings, controls, conditional rights, reserve evidence and related representations. Direct HTTP checks not attempted under owner-reported sandbox restriction; no statuses measured and coordinator checker prepared. Independent review, source/version, jurisdiction review and executable conformance remain holds. Shared bookkeeping deferred to the coordinator. |\n',encoding='utf-8')
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'package':str(PACKAGE),'holds':len(adjudication['publication_holds'])}))
