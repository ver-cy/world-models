"""Check this local package and write its handoff; never update shared files."""
import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-mem-011-memory-scope-and-sharing-grant'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# The publisher template supplies typographic punctuation; normalize this model only.
page=PACKAGE/'index.html'
html=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    html=html.replace(old,new)
page.write_text(html,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
agent_text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in agent_text:
    agent_text+='\n## Local package assurance\n\nThis is a noncanonical reviewable draft generated locally. Codex is the sole\nactive provider. Claude and Grok were skipped with zero attempts under the\nowner-authorized waiver; the separate frozen no-tools self-audit is not\nindependent review. Independent review, source/version verification, adopting\nauthority/privacy profiles and executable conformance remain holds.\n\nSelected official web evidence was reviewed for seven sources, with NIST\nlimited to its abstract and metadata. Direct HTTP was not attempted under the\nowner-reported sandbox restriction; statuses and source-body hashes are\nunmeasured. The coordinator checker is in the model research folder.\nLocal package generation establishes no remote availability or runtime control.\nSee spec.yaml for full publication holds and source limits.\n'
    agents.write_text(agent_text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='partial-local-review'
    row['notes']='Selected official web evidence reviewed by Codex, not independently. Direct HTTP unattempted under owner-reported sandbox restriction; status and body hash unmeasured. See source-review.md. '+('Only official abstract and publication metadata reviewed; full NIST text remains open.' if row['source_id']=='SRC-003' else 'Selected sections only; full-text coverage, current version and errata remain open.')
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=validate(result,'WM-MEM-011')
assert validation['valid']
assert validation==read(HERE/'synthesis.validation.json')
adj=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert not adj['critical_conflicts'] and adj['reviewable'] and not adj['publishable']
assert manifest['model_id']=='WM-MEM-011'
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['statistics']==spec['statistics']==validation['counts']
for target,key in [('model','model'),('sources','sources'),('structure','structure'),('functions','functions'),('composition','composition'),('serviceLayers','service_layers'),('coverage','coverage')]:
    assert spec[target]==result[key],target
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adj['publication_holds']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert all(hold in page.read_text(encoding='utf-8') for hold in adj['publication_holds'])
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-MEM-011')
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected,name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert set(p.name for p in PACKAGE.iterdir())=={'spec.yaml','publication.json','AGENTS.md','index.html'}
for folder in [HERE,PACKAGE]:
    for path in folder.iterdir():
        if path.is_file():
            text=path.read_text(encoding='utf-8')
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),path
            assert text.isascii(),path
report=dict(model_id='WM-MEM-011',sequence=98,checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir()},checks=['Repository schema and semantic validation','Unchanged frozen research, evidence and local audit digests','Publication identity, state, source projection, structure, functions and service layers','Statistics and synthesis digest agree','All holds preserved in manifest, specification and human card','Provider waiver and local assurance visible in AGENTS.md','Coordinator checker matches example except model ID','ASCII punctuation in run and publication files'],http_attempt_count=0,http_200_count=0,http_limitation='Unattempted under owner-reported sandbox restriction; statuses unmeasured',shared_bookkeeping='Reserved for coordinator; no shared writes performed')
write('local-package.validation.json',report)
(HERE/'HANDOFF.md').write_text('''# WM-MEM-011 local package handoff

Sequence 98 is complete through local package generation. Validation is valid
with zero critical conflicts: 7 primary sources from 3 organizations, 6 bundles,
12 layers, 12 findings, 48 questions, 36 candidate data elements, 12 artifacts
and 6 proposed local functions. There are 11 qualified composition links.

Package: `publications/wm-mem-011-memory-scope-and-sharing-grant/`.
Version: 0.1.0. Research review state: reviewable-draft, noncanonical.
The package contains spec.yaml, publication.json, AGENTS.md and index.html.
See local-package.validation.json for projection, hash and hold checks.
The generated published lifecycle label records local distribution only.

Codex completed source-grounded research and a separate frozen no-tools
adversarial self-audit. Claude and Grok were skipped with zero attempts under
the owner override and existing provider waiver. The local plan was validated
using PLAN_SCHEMA and helpers from tools/adjudicate_model_research.py; its
external-provider CLI was not invoked. Repository comparison, synthesis,
validation, source-queue and publication tools completed successfully.

The grant is an authorization relationship with a scoped resource selection.
Memory payloads, identity masters, credentials, external access evaluation,
recall, enforcement and erasure remain outside this model. The registry has no
legacy alias or existing specification reference, no model-specific relation
ledger row, and no matching card supplement. The parent is qualified alignment.
Registry provenance is not evidence of an independent review of this result.

Holds remain: independent external review; source/full-text/version and errata
verification; adopting authority, multi-controller, privacy and jurisdiction
profiles; executable schemas, enforcement fixtures and interoperability.
The synthesizer adds a duplicate waiver reminder as a fifth hold entry.

Seven official URLs supplied selected readable web evidence. NIST was limited
to abstract and metadata. Direct HTTP was not attempted under the owner-reported
sandbox restriction: zero requests and zero measured responses. No HTTP failure
or success is fabricated. check_sources.py matches the example with only the
model ID replaced. The coordinator can run it outside the sandbox and review
source-verification.csv; HTTP success alone will not close substantive holds.

Only this model run and publication folder were written. Shared STATE.json,
LOG.md, status.csv, registry and supplements were not updated. LOG-ROW.md is
ready for coordinator bookkeeping. No git, server, deployment, SSH, Bitrix or
other model work was performed. Stop after this model.

Validation used the bundled Python interpreter with PYTHONDONTWRITEBYTECODE=1
and the existing read-only jsonschema copy through PYTHONPATH:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
No dependencies were installed and no repository tools were modified.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-21 | WM-MEM-011 local publication | complete | Sequence 98 Memory Scope and Sharing Grant packaged in publications/wm-mem-011-memory-scope-and-sharing-grant/ as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 7 primary sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Explicit actor, recipient, scope and action tuples preserve authority boundaries; delegation, derived disclosures and withdrawal remain distinct from runtime enforcement and erasure. Seven URLs supplied selected official web evidence, with NIST limited to abstract and metadata. Direct HTTP unattempted and statuses unmeasured; coordinator checker prepared. Independent-review, source/version, adoption-profile and executable-conformance holds remain. Shared bookkeeping reserved for the coordinator; stopped after this model. |\n',encoding='utf-8')
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'publication_folder':str(PACKAGE),'hold_entries':len(adj['publication_holds']),'http_attempts':0},indent=2))
