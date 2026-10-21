"""Verify only this model's local package and write its coordinator handoff."""
import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-mem-005-procedural-memory'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate
from adjudicate_model_research import PLAN_SCHEMA
from jsonschema import Draft202012Validator
def read(path): return json.loads(path.read_text(encoding='utf-8'))
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value): path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Normalize only generated display punctuation, preserving frozen research bytes.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis is a locally generated noncanonical reviewable draft. Codex is the sole\nactive provider; Claude and Grok were skipped with zero attempts under the owner\nwaiver. The separate no-tools self-audit is not independent external review.\n\nIndependent review, source/version checks, broader learning evidence, adopting\npolicy and licensing profiles, and executable conformance remain holds. Direct\nHTTP was not attempted in the restricted sandbox: zero measured HTTP responses.\nSeven primary sources supplied selected readable web-service content. The\ncoordinator can run the source checker outside the sandbox. Read the full holds\nin spec.yaml; local generation does not establish remote availability.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified-direct-http-not-attempted'
    row['version_status']='pending-exact-pin' if row['source_id']=='SRC-006' else 'edition-identified-currentness-unverified'
    row['claim_support_status']='selected-content-reviewed-by-codex'
    row['notes']='Selected primary content read through web service; no direct HTTP response measured. No independent review. See source-review.md for scope and licensing limits.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items(): assert digest(HERE/name)==expected,name
plan=read(HERE/'synthesis-plan.json')
Draft202012Validator(PLAN_SCHEMA).validate(plan)
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['input_sha256']==digest(HERE/'audit-evidence-pack.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
result=read(HERE/'synthesis.result.json')
report=validate(result,'WM-MEM-005')
assert report['valid'],report
assert report==read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
assert not adjudication['critical_conflicts'] and adjudication['reviewable']
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
synthesis_digest=digest(HERE/'synthesis.result.json')
assert manifest['model_id']==spec['model']['model_id']=='WM-MEM-005'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==synthesis_digest
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['statistics']==report['counts']==spec['statistics']
for a,b in [('model','model'),('sources','sources'),('structure','structure'),('functions','functions'),('composition','composition'),('coverage','coverage'),('serviceLayers','service_layers')]: assert spec[a]==result[b],a
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
assert 'Independent' in agents.read_text(encoding='utf-8') and 'source/version' in agents.read_text(encoding='utf-8')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-MEM-005')
for file in PACKAGE.iterdir():
    if file.is_file():
        value=file.read_text(encoding='utf-8')
        assert value.isascii(),file
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',value),file
for file in HERE.iterdir():
    if file.is_file():
        value=file.read_text(encoding='utf-8')
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',value),file

write(HERE/'local-package.validation.json',{'model_id':'WM-MEM-005','sequence':205,'checked_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'valid':True,'critical_conflicts':0,'counts':report['counts'],'review_state':'reviewable-draft','canonical_publishable':False,'synthesis_sha256':synthesis_digest,'package_files':{f.name:digest(f) for f in PACKAGE.iterdir() if f.is_file()},'checks':['Repository schema and semantic validation','Frozen research and audit digests','Repository adjudication plan schema','Package model identity, projected data, counts and digest equality','Noncanonical state and visible publication holds','Generated package ASCII punctuation','Coordinator checker identical to example except model ID'],'http_attempt_count':0,'http_200_count':0,'http_limitation':'Direct HTTP not attempted under owner-reported sandbox restriction; selected web-service readings recorded separately.'})
(HERE/'LOG-ROW.md').write_text('| 2026-10-21 | WM-MEM-005 local publication | complete | Sequence 205 Procedural Memory packaged in publications/wm-mem-005-procedural-memory/ as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 7 primary sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized waiver. Learned behavior remains distinct from supplied instructions, execution events and external memory authorities. Direct HTTP unattempted with zero measured responses; coordinator checker prepared. Independent-review, source/version, evidence-breadth, adopting-profile/licensing and executable-conformance holds remain. Shared bookkeeping reserved for the coordinator; stopped after this model. |\n',encoding='utf-8')
(HERE/'HANDOFF.md').write_text('''# WM-MEM-005 local publication handoff

Exactly one model, queue sequence 205, completed through local package generation.
Validation is valid with zero critical conflicts: 7 sources, 6 bundles, 12 layers,
12 findings, 48 questions, 12 artifacts and 6 proposed local functions.

Package: `publications/wm-mem-005-procedural-memory/`.
Files: `spec.yaml`, `publication.json`, `AGENTS.md` and `index.html`.
Review state: `reviewable-draft`, noncanonical. See local-package.validation.json.
The generated publication lifecycle label does not mean remote deployment.

The registry defines learned ways of acting, distinct from supplied instructions.
The persistent agent-scoped learned-behavior record is an entity; its instruction
parent is candidate alignment. There is no legacy alias/specification, no matching
card supplement and no relation-ledger row. No external provider evidence was
inferred from registry provenance. Neighbor IDs are candidate bindings, not pinned
runtime contracts.

Claude and Grok were skipped with zero attempts under the existing owner waiver.
Codex performed source-grounded research and a separate frozen no-tools semantic
self-audit. Repository adjudication PLAN_SCHEMA and compact/frozen-context helpers
were used locally; the external-provider adjudication CLI was not invoked.
All frozen-input and audit-output hashes were verified before package acceptance.

Holds remain: independent external review; direct HTTP, exact source releases and
claim verification; learning-paradigm breadth; adopting policies, privacy, retention
and licensing; executable instance schemas, mappings and behavioral conformance.
SHACL's exact release pin is unresolved, and P-PLAN reuse terms require review.

Seven admitted URLs supplied selected readable primary content through the web
service. Direct HTTP was not attempted because the owner reported sandbox blocking.
There are zero measured HTTP responses, not seven successful HTTP checks.
check_sources.py is the completed example's checker with only the model ID changed.
The coordinator can run it outside the sandbox; a successful response alone does
not close the substantive source or version hold. See source-review.md and the
resumable source-verification.csv for individual source limits.

Only this run folder and this model's publication folder were written. No git
commands were run. No shared queue, log, state, registry, supplement, server or
remote application was changed. LOG-ROW.md supplies one coordinator-ready row.
No next model was started.

Validation used the bundled Python interpreter with PYTHONDONTWRITEBYTECODE=1
and the existing read-only jsonschema dependency copy through PYTHONPATH:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
No dependency was installed and no repository tool was modified.
''',encoding='utf-8')
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':report['counts'],'publication':str(PACKAGE),'review_state':manifest['review_state']}))
