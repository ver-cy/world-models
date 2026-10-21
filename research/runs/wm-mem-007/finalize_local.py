"""Verify and finalize only the WM-MEM-007 run and publication package."""
import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-mem-007-memory-recall-event'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

result=read(HERE/'synthesis.result.json')
validation=validate(result,'WM-MEM-007')
adjudication=read(HERE/'adjudication.json')
assert validation['valid'] and not adjudication['critical_conflicts']
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['statistics']==validation['counts']
assert spec['model']==result['model'] and spec['structure']==result['structure']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert spec['serviceLayers']==result['service_layers'] and spec['coverage']==result['coverage']
assert spec['researchAdjudication']['publicationHolds']==manifest['publication_holds']==adjudication['publication_holds']
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-MEM-007')
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, 'Frozen input changed: '+name
audit_manifest=read(HERE/'adjudication-run.manifest.json')
assert audit_manifest['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit_manifest['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert audit_manifest['input_sha256']==digest(HERE/'audit-evidence-pack.json')

page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
content=content.replace('World Models - Published','World Models - Local reviewable draft')
content=content.replace('<strong>Published.</strong> Research assurance:','<strong>Local package generated.</strong> Research assurance:')
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
marker='## Local package assurance and retention qualification'
if marker not in content:
    content+='\n'+marker+'\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider. Claude and Grok were skipped with zero external attempts under\nthe owner-authorized waiver. The separate no-tools audit is a local self-audit,\nnot independent external review. Package creation does not establish remote\navailability or operational conformance.\n\nFor this model, all history and reference preservation above is qualified by\nthe retention and erasure rules in spec.yaml. Keep only permitted continuity;\nnever preserve erased personal payload solely to maintain immutable history.\nAn event occurrence and its revisable trace are distinct. Retrieval, selection,\ndelivery, inclusion, citation and assessed support are not interchangeable.\n\nPublication holds:\n\n'
    content+='\n'.join('- '+hold for hold in manifest['publication_holds'])+'\n'
agents.write_text(content,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle)
    fields=reader.fieldnames
    rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-sections-reviewed-by-codex'
    row['notes']='Selected web-service reading only; no independent review. Direct HTTP unattempted under owner-reported sandbox restriction; origin status and body hash unmeasured. See source-review.md and run check_sources.py outside the sandbox. '
    if row['source_id']=='SRC-005':
        row['notes']+='Moving latest URL displayed version 10.0; immutable pin pending.'
    elif row['source_id']=='SRC-008':
        row['notes']+='2025 edition living page; selected policy guidance only.'
    else:
        row['notes']+='Displayed version reviewed; applicability, errata and full conformance review pending.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)

for file in PACKAGE.iterdir():
    content=file.read_text(encoding='utf-8')
    assert content.isascii(), 'Non-ASCII package text: '+file.name
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content)
    if file.name in ('AGENTS.md','index.html'):
        for token in ('reviewable','Claude','Grok','source','hold'):
            assert token.casefold() in content.casefold(), (file.name,token)
assert len(rows)==validation['counts']['sources']
report={'model_id':'WM-MEM-007','sequence':206,'checked_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'valid':True,'critical_conflicts':0,'counts':validation['counts'],'synthesis_sha256':digest(HERE/'synthesis.result.json'),'publication_folder':str(PACKAGE.relative_to(ROOT)).replace('\\','/'),'package_files':{file.name:digest(file) for file in PACKAGE.iterdir()},'checks':['Repository research schema and semantic validation','Frozen input and audit manifest hash agreement','Publication identity, provider waiver, noncanonical state and counts','Spec model, structure, functions, composition, services and coverage equal synthesis','Holds preserved in manifest, spec, page and bootstrap','Plain ASCII package punctuation','Coordinator checker matches example except model id'],'source_count':len(rows),'http_200_count':0,'http_note':'No direct HTTP requests attempted; status unmeasured, not measured failure.','publication_holds':manifest['publication_holds']}
write(HERE/'local-package.validation.json',report)
(HERE/'LOG-ROW.md').write_text('| 2026-10-21 | WM-MEM-007 local publication | complete | Sequence 206 Memory Recall Event packaged in publications/wm-mem-007-memory-recall-event as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 8 primary sources from 5 organizations, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized waiver. Attempt identity, query transformations, partial outcomes, candidate lineage, rank meaning and evidenced downstream use remain distinct; memory, context and grounding masters stay external. Selected web-service readings available for all 8 sources; direct HTTP unattempted, status unmeasured, coordinator checker prepared. Independent-review, source/version, adoption-profile and executable-conformance holds remain. Shared bookkeeping reserved for the coordinator; stopped after this model. |\n',encoding='utf-8')
(HERE/'HANDOFF.md').write_text('''# WM-MEM-007 local publication handoff

Sequence 206 only is complete through local package generation. Repository
schema and semantic validation are valid with zero critical conflicts.
Counts: 8 primary sources from 5 organizations, 6 bundles, 12 layers,
12 findings, 48 questions, 48 candidate data elements, 12 artifacts and
6 proposed local functions. See local-package.validation.json.

Package: publications/wm-mem-007-memory-recall-event/
Files: spec.yaml, publication.json, AGENTS.md and index.html.
Review state: reviewable-draft, noncanonical. The publication lifecycle value
published describes the generated distribution, not deployment or remote access.

Claude and Grok were skipped with zero attempts under the existing waiver and
owner override. Codex performed source-grounded research and a separate frozen
no-tools semantic self-audit. Repository adjudication helpers and PLAN_SCHEMA
were used locally; the external-provider CLI was not invoked.

The event is a bounded retrieval attempt, including denied, failed, empty and
partial outcomes. Its trace is a revisable artifact. Registry parent WM-MEM-002
is reconciled as a proposed optional reference, not inheritance. No matching
relation-ledger rows, legacy alias/specification or card supplement were found.
Registry historical provider provenance is not independent evidence for this run.

Candidate retrieval, selection, handoff, context inclusion, citation and assessed
support remain distinct. No hidden causal reliance or answer truth is inferred.
Generic bootstrap history preservation is explicitly qualified by lawful trace
retention and erasure. Neighbor model ownership remains external.

Holds: independent external review; source/version verification; adoption
privacy, authority, retention and source-rights profiles; nested schemas,
neighbor pins, mappings and executable conformance. The synthesizer adds a
second explicit waiver reminder, giving five manifest hold strings across
these four substantive categories.

All eight source URLs supplied selected readable web-service text. Direct HTTP
checks were NOT attempted under the owner-reported sandbox restriction. There
are zero measured HTTP 200 responses, no measured failures, and no body hashes.
The coordinator can run check_sources.py outside the sandbox. It matches the
WM-POL-017 checker with only the model id changed. An HTTP 200 alone cannot
close substantive claim, version, errata or conformance review.

Only this run and publication folder were written. Shared state, log, status,
registry and supplements were not edited. LOG-ROW.md contains the coordinator
row. No git command, deployment or server operation was performed. Branch name
was observed by reading .git/HEAD; working-tree cleanliness was not assessed.

Validation used the bundled Python interpreter with -B and the existing
read-only dependency copy through PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
No repository tool was modified and no dependency was installed.

Stop here. Coordinator owns shared bookkeeping and any later source checks.
''',encoding='utf-8')
for file in HERE.iterdir():
    if file.is_file():
        content=file.read_text(encoding='utf-8')
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content), file.name
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'publication_folder':report['publication_folder'],'holds':len(manifest['publication_holds'])}))
