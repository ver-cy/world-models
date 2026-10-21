"""Verify and finalize only WM-AI-015 research and its local package."""
import csv
import hashlib
import html
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-ai-015-agent-delegation-mandate'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-AI-015'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['statistics']==validation['counts']==spec['statistics']
for key,projected in [('model','model'),('structure','structure'),('sources','sources'),('functions','functions'),('composition','composition'),('service_layers','serviceLayers'),('coverage','coverage')]:
    assert result[key]==spec[projected],key
assert manifest['publication_holds']==adjudication['publication_holds']==spec['researchAdjudication']['publicationHolds']
for name,expected in read(HERE/'audit-freeze.json')['sha256'].items():
    assert digest(HERE/name)==expected,name
audit=read(HERE/'adjudication-run.manifest.json')
assert digest(HERE/'synthesis-plan.json')==audit['output_sha256']
assert digest(HERE/'no-tools-audit.md')==audit['audit_memo_sha256']
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-AI-015')

# Repository renderer supplies decorative punctuation. Normalize this package only.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
for hold in manifest['publication_holds']:
    assert html.escape(hold) in content
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
text+='\n## Local package assurance\n\nThis package is local and noncanonical. Codex is the sole active research\nprovider; Claude and Grok were skipped with zero attempts. The separate local\nno-tools self-audit is not independent external review. No deployment or remote\navailability was checked or performed in this run.\n\n'
text+='Publication holds:\n\n'+'\n'.join('- '+h for h in manifest['publication_holds'])+'\n'
text+='\nBootstrap binding fields:\n\n- Specification URL: https://ver.cy/models/wm-ai-015-agent-delegation-mandate/spec.yaml\n- Storage type URL: supplied by the adopting Dimension when a storage binding is chosen; unresolved in this research draft\n- Interface URL: supplied by the adopting Dimension when an interface is implemented; unresolved in this research draft\n- Processes URL: supplied by the adopting Dimension for its authorized record and review processes; unresolved in this research draft\n\nThese catalogue URLs are package metadata, not evidence of a live deployment.\nOperational reliance requires qualified profile review and current authority\nevidence. Research package validation does not validate a mandate instance.\n'
agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row.update(live_status='unmeasured-direct-http',version_status='declared-version-errata-unverified',claim_support_status='selected-text-reviewed-by-codex',notes='Selected official web-service evidence reviewed; no independent review. Direct HTTP not attempted under owner-reported sandbox restriction. See source-review.md. '+('Only publication abstract and metadata reviewed.' if row['source_id']=='SRC-007' else 'Selected sections reviewed, not every claim or full document.'))
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

handoff='''# WM-AI-015 local publication handoff

Queue sequence 92 only is complete through local package generation.
Validation is valid with zero critical conflicts: 8 primary sources from three
organizations, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and
6 proposed local functions.

Package: publications/wm-ai-015-agent-delegation-mandate/
Version: 0.1.0-review.20261021
Research state: reviewable-draft, noncanonical. Publication lifecycle metadata
is published; this describes the generated distribution, not live deployment.

The root is an identified delegation relationship, distinct from the principal,
agent, credentials, handoffs and runs. Registry parent WM-AI-002 is reconciled
as a candidate reference, not inheritance. No relation ledger row, legacy alias
or matching card supplement was available. Scope pairs, human review, explicit
subdelegation, status freshness and uncertain withdrawal propagation are kept
separate from operational enforcement.

Claude and Grok were skipped with zero attempts under the owner override and
existing waiver. Codex source-grounded research, frozen separate local no-tools
self-audit, PLAN_SCHEMA validation, synthesis and repository validation passed.
No external-provider CLI was invoked. The self-audit is not independent review.

Independent-review, source/version/errata, qualified adoption-profile and
executable-conformance holds remain visible in the package and adjudication.
Eight official URLs yielded selected web-service text; SP 800-162 was reviewed
at abstract/metadata level only. Direct HTTP was not attempted under the
owner-reported sandbox restriction: all statuses unmeasured, zero measured 200.
Run research/runs/wm-ai-015/check_sources.py outside the sandbox to generate
HTTP status, redirect and body-hash observations. It matches WM-POL-017 except
for the model ID. HTTP success does not close substantive verification holds.

Repository tools used: validate_model_research.py, compare_model_research.py,
adjudicate_model_research.py helpers and PLAN_SCHEMA (not its provider CLI),
synthesize_model_research.py, build_source_verification_queue.py and
publish_model_research.py. See local-package.validation.json for projection,
digest, freeze, hold and punctuation checks.

Validation used the bundled Python interpreter with -B and the existing
read-only dependency copy through PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
No dependency installation or repository tool modification was needed.

Only this run folder and its publication folder were written. Shared state,
log, status, registry and supplements are reserved for coordinator updates.
LOG-ROW.md contains the single row for that update. No git command, server
operation or deployment was performed. Stop after this model.
'''
(HERE/'HANDOFF.md').write_text(handoff,encoding='utf-8')
line='| 2026-10-21 | WM-AI-015 local publication | complete | Sequence 92 Agent Delegation Mandate packaged in publications/wm-ai-015-agent-delegation-mandate/ as a noncanonical reviewable draft. Validation valid; zero critical conflicts. 8 primary sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Codex source-grounded research and separate frozen no-tools self-audit completed; Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Mandate relationship identity, bounded scope, explicit subdelegation and uncertain withdrawal propagation remain separate from credentials and execution. Selected official web-service evidence reviewed; direct HTTP unattempted and statuses unmeasured, with coordinator checker prepared. Independent-review, source/version, adoption-profile and executable-conformance holds remain. Shared bookkeeping reserved for the coordinator; stopped after this model. |\n'
(HERE/'LOG-ROW.md').write_text(line,encoding='utf-8')

for folder in (HERE,PACKAGE):
    for path in folder.iterdir():
        if path.is_file():
            content=path.read_text(encoding='utf-8')
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),path
            assert content.isascii(),path
write('local-package.validation.json',{'model_id':'WM-AI-015','sequence':92,'checked_at':NOW,'valid':True,'critical_conflicts':0,'counts':validation['counts'],'review_state':'reviewable-draft','canonical_publishable':False,'synthesis_sha256':digest(HERE/'synthesis.result.json'),'package_files':{p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},'checks':['Repository schema and semantic validation','Frozen evidence unchanged and audit plan/memo digests bound','Publication identity, provider waiver, counts and synthesis digest','All projected research sections equal synthesis','All publication holds visible in manifest, specification and human page; AGENTS includes full hold text','Source checker equals example except model ID','Run and package ASCII punctuation'],'direct_http_attempt_count':0,'http_200_count':0,'http_status_note':'Unmeasured; owner-reported sandbox restriction. Coordinator checker prepared.'})
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'package':str(PACKAGE),'holds':len(manifest['publication_holds'])}))
