"""Check and finish only the WM-MEM-010 local package and handoff."""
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
PACKAGE=ROOT/'publications/wm-mem-010-memory-retention-and-forgetting-policy'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

page=PACKAGE/'index.html'
text=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    text=text.replace(old,new)
text=text.replace('<strong>Published.</strong>','<strong>Local package generated.</strong>')
page.write_text(text,encoding='utf-8')

agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='''
## Local package assurance

This is a locally generated, noncanonical reviewable-draft package. The
distribution status does not establish remote availability. Codex is the sole
active provider; Claude and Grok were skipped with zero attempts under the owner
waiver. The separate local no-tools self-audit is not independent external review.

Independent review, source/full-text/version verification, qualified applicability
review and executable conformance remain holds. Selected official text was
reviewed for eight sources. Direct HTTP checks were not attempted because of the
owner-reported sandbox restriction; all response statuses and body hashes are
unmeasured. The coordinator can run the adjacent research check_sources.py.

History preservation above is subject to this model's minimization and retention
rules. Preserve only authorized minimal revision and disposition evidence for
its justified lifetime; do not retain erased memory payload or reversible payload
hashes merely to make history immutable. Policy retirement must not orphan target
memories or their active obligations. Proposed functions do not execute erasure
or certify learned-model unlearning.
'''
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-text-reviewed-by-codex'
    row['notes']='Selected official text reviewed, not independent verification; see source-review.md. Direct HTTP unattempted under owner-reported restriction, all statuses and body hashes unmeasured. '
    if row['source_id']=='SRC-006':
        row['notes']+='DPV 2.0 explicitly marked outdated; community report, not W3C Standard.'
    elif row['source_id']=='SRC-008':
        row['notes']+='2020 PDF selected; later NIST 800-53 release differences unassessed.'
    else:
        row['notes']+='Current release, errata, full-text and applicability gates remain open.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=validate(result,'WM-MEM-010')
saved_validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
audit_manifest=read(HERE/'adjudication-run.manifest.json')
assert validation==saved_validation and validation['valid']
assert not adjudication['critical_conflicts']
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected,name
assert audit_manifest['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit_manifest['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert not audit_manifest['independent_external_review']
assert adjudication['input_sha256']['codex']==digest(HERE/'codex.result.json')
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['statistics']==spec['statistics']==validation['counts']
assert manifest['providers']==['codex'] and manifest['waived_providers']==['claude','grok']
for key in ('model','sources','structure','functions','composition','coverage'):
    assert spec[key]==result[key],key
assert spec['serviceLayers']==result['service_layers']
assert manifest['publication_holds']==adjudication['publication_holds']==spec['researchAdjudication']['publicationHolds']
page_text=html.unescape(page.read_text(encoding='utf-8'))
for hold in manifest['publication_holds']:
    assert hold in page_text
assert 'Independent review' in agents.read_text(encoding='utf-8')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-MEM-010')
for file in PACKAGE.iterdir():
    content=file.read_text(encoding='utf-8')
    assert content.isascii(),file
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),file

write('local-package.validation.json',{'model_id':'WM-MEM-010','checked_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'valid':True,'critical_conflicts':0,'counts':validation['counts'],'synthesis_sha256':digest(HERE/'synthesis.result.json'),'package_files':{f.name:digest(f) for f in PACKAGE.iterdir()},'checks':['Repository schema and semantic validator rerun','All frozen audit evidence hashes unchanged','Audit plan and memo hashes match local manifest','Package identity, statistics and synthesis digest','Structure, sources, functions, composition and service rules equal synthesis','Noncanonical state and visible provider/source holds','Generated package ASCII punctuation','Coordinator source checker equals reference except model identifier'],'direct_http_attempted':False,'measured_response_count':0,'http_200_count':0,'http_limitation':'Direct HTTP unattempted under owner-reported sandbox restriction; not evidence of failed or successful origin responses.'})

(HERE/'HANDOFF.md').write_text('''# WM-MEM-010 local publication handoff

Sequence 208 only is complete through local package generation on 2026-10-21.
Validation is valid with zero critical conflicts. Counts: 8 primary sources,
6 bundles, 12 layers, 12 findings, 48 questions, 36 candidate data elements,
12 artifacts and 6 proposed local functions.

Package: publications/wm-mem-010-memory-retention-and-forgetting-policy/.
Required spec.yaml, publication.json and AGENTS.md are present, together with
index.html. Version: 0.1.0-reviewable. State: reviewable-draft, noncanonical.
See local-package.validation.json for projection, digest and content checks.

Boundary: one versioned policy entity, with lifetime, decay, preservation and
forgetting rules for agent-held records. Policy decisions, recall eligibility,
execution and assurance remain distinct. Partial copies and unknown outcomes
cannot be reported as full erasure. Learned-model unlearning is excluded.
WM-XCT-035 is candidate alignment; neighboring masters are optional references.
No legacy alias/specification or model-specific supplement was found.

Claude and Grok were skipped with zero attempts under the explicit owner waiver.
Codex performed source-grounded research, then a separate frozen no-tools local
self-audit. Repository adjudication helpers and PLAN_SCHEMA were used without
invoking the external-provider CLI. Comparison, adjudication, synthesis and
validation evidence are retained. This is not independent external review.

Holds: independent review; source/full-text/version and errata verification;
qualified applicability, authority and licensing review; executable schemas,
neighbor bindings, mappings, enforcement and adversarial conformance fixtures.
DPV 2.0 is an older community report. The reviewed NIST 800-53 PDF includes 2020
updates; later release differences remain unassessed.

Eight admitted documents supplied selected official web-service text. No direct
HTTP requests were attempted under the owner-reported sandbox restriction. All
statuses and body hashes are unmeasured, with zero measured HTTP 200 responses.
Run check_sources.py outside the sandbox, then review substantive claim support,
versions, errata and applicability before closing the source hold. Its contents
match the WM-POL-017 checker except for the model identifier. HTTP success alone
does not establish source currency or substantive support.

Only this run folder and its publication folder were written. Shared queue,
state, log, registry, supplements and generated catalogues were not edited.
No git command or deployment/server operation was run. LOG-ROW.md supplies the
coordinator's row without changing the shared log. No other model was processed.

Validation runtime: bundled Python 3.12.14 with bytecode writes disabled and the
same existing read-only jsonschema dependency copy used by WM-POL-017:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps.
No dependency installation or repository-tool modification was required.

No blocking problem remains for the local reviewable package. Coordinator
bookkeeping and source checks are pending; do not repeat waived provider passes
or promote this package to canonical status while the holds remain open.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-21 | WM-MEM-010 local publication | complete | Sequence 208 Memory Retention and Forgetting Policy packaged in publications/wm-mem-010-memory-retention-and-forgetting-policy/ as a noncanonical reviewable draft. Codex source-grounded research and separate frozen no-tools self-audit completed; validation valid, zero critical conflicts. 8 primary sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Versioned policy, lifetime and decay, bounded holds, scoped forgetting, derived-copy coverage, restoration gates and minimal assurance evidence remain separate from execution. Eight sources supplied selected official text; direct HTTP unattempted under owner-reported sandbox restriction, all statuses unmeasured, coordinator checker prepared. Independent-review, source/version, applicability and executable-conformance holds remain. Shared bookkeeping reserved for the coordinator; stopped after this model. |\n',encoding='utf-8')
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'package':str(PACKAGE),'handoff':'HANDOFF.md','log_row':'LOG-ROW.md'}))
