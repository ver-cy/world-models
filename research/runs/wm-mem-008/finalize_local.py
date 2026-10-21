"""Verify and document only the WM-MEM-008 run and its local package."""
import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-mem-008-memory-consolidation'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate
from adjudicate_model_research import PLAN_SCHEMA
from jsonschema import Draft202012Validator

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

result=read(HERE/'synthesis.result.json')
validation=validate(result,'WM-MEM-008')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert validation==read(HERE/'synthesis.validation.json')==adjudication['validation']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and manifest['canonical_publishable'] is False
assert not spec['publication']['publishableCanonical']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['model']==result['model'] and spec['sources']==result['sources']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert manifest['statistics']==spec['statistics']==validation['counts']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
assert manifest['providers']==['codex'] and manifest['waived_providers']==['claude','grok']
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
audit=read(HERE/'adjudication-run.manifest.json')
assert digest(HERE/'synthesis-plan.json')==audit['output_sha256']
assert digest(HERE/'no-tools-audit.md')==audit['audit_memo_sha256']
Draft202012Validator(PLAN_SCHEMA).validate(read(HERE/'synthesis-plan.json'))
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-MEM-008')

# Normalize generated display punctuation only. Frozen research stays intact.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
body=agents.read_text(encoding='utf-8')
body+='\n## Local package assurance\n\nThis is a local, noncanonical reviewable draft. Codex is the sole active provider. Claude and Grok were skipped with zero attempts under the owner-authorized waiver. The separate no-tools self-audit is not independent external review. Catalogue URLs are distribution targets; this local package does not establish remote availability.\n\nFor this model, history preservation means authorized minimal evidence under the pinned retention policy. It does not require preserving erased payload or restricted lineage indefinitely. External owners retain store mutation, grants, index updates and erasure execution. All subject functions are proposed local recording operations, not an implemented consolidation engine.\n\nPublication holds:\n\n'
body+='\n'.join('- '+hold for hold in adjudication['publication_holds'])+'\n'
agents.write_text(body,encoding='utf-8')
for path in PACKAGE.iterdir():
    value=path.read_text(encoding='utf-8')
    assert value.isascii(), 'Non-ASCII package text: '+str(path)
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',value),str(path)
assert all(hold in body for hold in adjudication['publication_holds'])
assert 'Independent external review' in content and 'statuses unmeasured' in content

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f);fields=reader.fieldnames;rows=list(reader)
assert len(rows)==8
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-sections-reviewed-by-codex'
    row['notes']='Readable selected source text through web service; no independent full-document or current-version review. Direct HTTP unattempted under owner-reported sandbox restriction; status unmeasured. See source-review.md. '+('Dated DQV publication pin unresolved.' if row['source_id']=='SRC-003' else 'Pinned historical edition, not latest-version claim.' if row['source_id']=='SRC-007' else 'Edition and errata verification remains open.')
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

handoff='''# WM-MEM-008 local package handoff

Sequence 207 only is complete through local publication generation.
Package: publications/wm-mem-008-memory-consolidation/.
Validation: valid, zero schema errors, zero semantic errors, zero critical conflicts.
Counts: 8 sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions.
Research state: reviewable-draft, noncanonical. See local-package.validation.json.

The boundary is one consolidation activity occurrence with distinct request, run, input revision, proposal and outcome identities. The registry parent Memory Item is reconciled as a reference, not inheritance. No legacy alias, existing specification reference or matching card supplement was present. The relationship ledger contained no rows for this model. Candidate neighbor links preserve external store, grant, conflict, retention, trust and index ownership.

Claude and Grok were skipped with zero attempts under the explicit owner override and existing single-provider waiver. Codex performed source-grounded research and a separate no-tools semantic self-audit after freezing evidence. The local audit is not independent external review. The plan passed the repository adjudication schema; its external-provider CLI was not invoked. Frozen evidence and plan hashes were verified.

Eight official source URLs supplied selected readable text through the web service. Direct HTTP checks were unattempted under the owner-reported sandbox restriction; zero HTTP 200 responses were measured, and all direct statuses remain unknown. check_sources.py is the completed example's checker with only the model identifier changed. The coordinator can run it outside the sandbox. Its results must not be mistaken for independent claim verification. Source-review.md and source-verification.csv preserve the unresolved DQV dated pin and other edition/errata limits.

Holds: independent external review; direct source, edition, errata and reuse-term verification; adopting policy and neighbor bindings; executable schemas, mappings, adapters, empirical evaluation and acceptance fixtures. The synthesizer adds a second waiver reminder, giving five hold strings across four substantive hold areas. No tested runtime or canonical completeness is claimed.

Repository validation, comparison, adjudication helpers, synthesis, source queue and publication tools were used without modification. Python ran with bytecode writes disabled. The existing dependency directory used by the completed example was supplied through PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps.

Only this run folder and the named publication folder were written. Shared queue, state, log, registry and supplements are reserved for coordinator updates. LOG-ROW.md contains the requested standalone row. No git command, external provider pass, server operation or deployment was performed. The requested branch was treated as owner-supplied context and not verified with git. Stop after this model; do not advance the stream.
'''
(HERE/'HANDOFF.md').write_text(handoff,encoding='utf-8')
row='| 2026-10-21 | WM-MEM-008 local publication | complete | Sequence 207 Memory Consolidation packaged in publications/wm-mem-008-memory-consolidation/ as a noncanonical reviewable draft. Codex source-grounded research and separate frozen no-tools self-audit completed; validation valid, zero critical conflicts. 8 sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized waiver. Activity identity, revision snapshots, scoped duplicate decisions, loss-aware summaries, external receipts and retirement/erasure distinctions preserve neighboring masters. Eight selected web-service source readings; direct HTTP unattempted and statuses unmeasured, coordinator checker prepared. Independent-review, source/version, adoption-profile and executable-conformance holds remain. Shared bookkeeping reserved for the coordinator; stopped after this model. |\n'
(HERE/'LOG-ROW.md').write_text(row,encoding='utf-8')
for path in HERE.iterdir():
    if path.is_file() and path.suffix in ('.json','.md','.csv','.py'):
        text=path.read_text(encoding='utf-8')
        assert text.isascii(),path

write('local-package.validation.json',dict(model_id='WM-MEM-008',checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],review_state='reviewable-draft',canonical_publishable=False,synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository research schema and semantic validation','Repository PLAN_SCHEMA validation and frozen evidence hashes','Publication identity, statistics and synthesis digest','Exact model, sources, structure, service, functions and composition projections','Visible waiver and publication holds in specification, manifest, human page and AGENTS.md','ASCII punctuation throughout run and generated package','Checker equals example except model identifier'],source_verification=dict(source_count=8,web_service_selected_readings=8,direct_attempt_count=0,http_200_count=0,direct_status='unmeasured'),limitations=['No runtime or visual browser test; shared site assets were not accessed.','No independent external review or direct source HTTP checks.']))
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],publication=str(PACKAGE),review_state='reviewable-draft')))
