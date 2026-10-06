"""Verify and hand off WM-OBJ-009; never write shared bookkeeping."""
import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-obj-009-packaging-returnable-asset'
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

assert PACKAGE.resolve().parent == (ROOT/'publications').resolve()
result=read(HERE/'synthesis.result.json')
validation=validate(result,'WM-OBJ-009')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
Draft202012Validator(PLAN_SCHEMA).validate(read(HERE/'synthesis-plan.json'))
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']=='WM-OBJ-009'
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['statistics']==validation['counts']==spec['statistics']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert all(h in spec['researchAdjudication']['publicationHolds'] for h in manifest['publication_holds'])

# Normalize generated display punctuation locally; keep synthesis bytes frozen.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider. Claude and Grok were skipped with zero attempts under the\nowner-authorized waiver. The separate no-tools Codex self-audit is not\nindependent external review.\n\nIndependent review, source/version verification, qualified adoption profiles\nand executable conformance remain holds. Direct HTTP checks were not attempted\nunder the owner-reported sandbox restriction; no status was measured.\nSee spec.yaml for all publication holds and the research source-review.md for\nselected browser evidence and version discrepancies. Generated publication URLs\nare intended addresses and do not establish remote availability.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='partial-local-review' if row['source_id']=='SRC-003' else 'selected-sections-local-review'
    row['notes']='Codex local review only; no independent verification. '+('Official indexed excerpt only; full browser retrieval failed. ' if row['source_id']=='SRC-003' else 'Browser document opened; selected sections inspected. ')+'Direct HTTP not attempted under owner-reported sandbox block. No status measured. See source-review.md for exact limits; coordinator checker prepared.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

for file in PACKAGE.iterdir():
    if file.is_file():
        text=file.read_text(encoding='utf-8')
        assert text.isascii(), file
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),file
for name in ('spec.yaml','publication.json','AGENTS.md','index.html'):
    assert (PACKAGE/name).is_file()
assert 'reviewable-draft' in (PACKAGE/'index.html').read_text(encoding='utf-8')
assert 'Independent external review' in (PACKAGE/'index.html').read_text(encoding='utf-8')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-OBJ-009')
report={'model_id':'WM-OBJ-009','checked_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'valid':True,'critical_conflicts':0,'counts':validation['counts'],
 'checks':['Repository schema and semantic validation','Frozen evidence digests unchanged','Local adjudication PLAN_SCHEMA valid','Publication identity, counts and synthesis digest match','Structure, functions, composition and service rules match synthesis','Noncanonical review state, waiver and all holds visible','Package ASCII punctuation','Coordinator checker matches WM-POL-017 except model ID'],
 'synthesis_sha256':digest(HERE/'synthesis.result.json'),'package_files':{f.name:digest(f) for f in PACKAGE.iterdir() if f.is_file()},'direct_http_requests':0,'http_statuses_measured':0,'browser_documents_opened':6,'indexed_excerpt_only_sources':1}
write('local-package.validation.json',report)
handoff='''# WM-OBJ-009 local publication handoff

Sequence 332 is complete through local package generation only.
Package: `publications/wm-obj-009-packaging-returnable-asset/`.
Validation is valid with zero critical conflicts. Counts: 7 primary sources,
6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts, 6 proposed local
functions. Assurance: noncanonical reviewable-draft.

The package includes spec.yaml, publication.json, AGENTS.md and index.html.
See local-package.validation.json for schema, semantic, freeze, plan and
projection checks. The no-tools phase is a separate local Codex self-audit,
not independent external review. Claude and Grok were skipped with zero
attempts under the explicit owner override and existing provider waiver.

Packaging types and returnable asset instances have distinct identities and
applicability. Type revisions, custody, ownership, cycles, condition evidence
and suitability decisions remain separate. Optional neighbor references do
not grant logistics, financial or physical execution authority.

Holds remain: independent review; source/version verification; qualified
adoption profiles; executable instance schemas and conformance mappings.
The synthesizer also retains its explicit provider-waiver hold.

Source review used six browser document openings and one official indexed
excerpt. No direct HTTP requests were attempted under the owner-reported
sandbox restriction; no statuses were measured. Run check_sources.py outside
the sandbox. HTTP success alone does not close substantive or version holds.
The EPCIS URL/document version discrepancy, mutable measurement URL, incomplete
UNECE retrieval and current legal applicability need review. Preserve the
frozen audit pack as the evidence of the original assessment when adding later
source-check results.

Only this research run and its publication folder were written. Shared state,
log, status, registry and supplement files were not edited. LOG-ROW.md is ready
for coordinator integration. No Git command, deployment, server access or
external provider pass was performed. No other model was processed.

Validation used the bundled Python interpreter with PYTHONDONTWRITEBYTECODE=1
and -B. jsonschema came from the same read-only dependency copy as WM-POL-017:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
No tool or shared dependency was modified. Branch verification was not run
because the owner prohibited all Git commands.
'''
(HERE/'HANDOFF.md').write_text(handoff,encoding='utf-8')
line='| 2026-10-07 | WM-OBJ-009 local publication | complete | Sequence 332 Packaging / Returnable Asset written to publications/wm-obj-009-packaging-returnable-asset as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 7 primary sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Distinct packaging-type and asset-instance records preserve goods, handling-unit, logistics, ownership and scheme boundaries. Independent review, source/version verification, adoption profiles and executable conformance remain holds. Direct HTTP not attempted under the owner-reported sandbox restriction; no statuses measured and coordinator checker prepared. Six browser documents opened and one indexed excerpt reviewed with explicit version and retrieval limits. Shared bookkeeping deferred to the coordinator. |\n'
(HERE/'LOG-ROW.md').write_text(line,encoding='utf-8')
for file in HERE.iterdir():
    if file.is_file() and file.suffix in ('.json','.md','.py','.csv'):
        assert file.read_text(encoding='utf-8').isascii(),file
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'package':str(PACKAGE),'holds':len(manifest['publication_holds'])},indent=2))
