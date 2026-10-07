"""Verify and document only this run and its local publication package."""
import csv
import hashlib
import html
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-plc-008-airspace'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# The repository renderer contains display punctuation. Normalize only its HTML.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [(chr(0x00b7),'-'),(chr(0x2026),'...'),(chr(0x2190),'&lt;-')]:
    content=content.replace(old,new)
for code in range(0x2010,0x2016):
    content=content.replace(chr(code),'-')
for code in (0x2018,0x2019,0x201a,0x201b):
    content=content.replace(chr(code),"'")
for code in (0x201c,0x201d,0x201e,0x201f,0x00ab,0x00bb):
    content=content.replace(chr(code),'"')
page.write_text(content,encoding='utf-8')

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
agents=PACKAGE/'AGENTS.md'
agent_text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in agent_text:
    agent_text+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider. Claude and Grok were skipped with zero attempts under the\nowner-authorized waiver. The separate frozen no-tools Codex self-audit is not\nindependent external review. Package generation does not establish remote\navailability or operational suitability. No navigation or clearance service\nis implemented.\n\nPublication holds:\n\n'
    agent_text+=''.join('- '+h+'\n' for h in adjudication['publication_holds'])
    agents.write_text(agent_text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified-direct-http-not-attempted'
    row['version_status']='unverified-effective-applicability'
    row['claim_support_status']='selected-claims-reviewed-by-codex'
    row['notes']='Official browser content readable; selected scope documented in source-review.md. No independent verification. Direct HTTP not attempted under owner-reported sandbox block; coordinator checker pending. '
    if row['source_id']=='SRC-008':
        row['notes']+='Landing page only; attached report not reviewed.'
    elif row['source_id'] in ['SRC-001','SRC-002','SRC-003','SRC-004']:
        row['notes']+='Document-labelled version known; target profile and mixed-version compatibility not verified.'
    else:
        row['notes']+='Current legal edition, local applicability and live aeronautical status not verified.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
assert validation['valid'] and adjudication['critical_conflicts']==[]
assert adjudication['reviewable'] and not adjudication['publishable']
assert manifest['model_id']=='WM-PLC-008' and manifest['review_state']=='reviewable-draft'
assert not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
synthesis_hash=digest(HERE/'synthesis.result.json')
assert synthesis_hash==manifest['synthesis_sha256']==spec['publication']['synthesisSha256']
assert manifest['statistics']==spec['statistics']==validation['counts']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']
for hold in manifest['publication_holds']:
    assert hold in html.unescape(content) and hold in agent_text
for b in result['structure']['bundles']:
    for layer in b['layers']:
        for finding in layer['findings']:
            keys={e['id'] for e in finding['data_elements']}
            assert all(set(q['answer_data'])<=keys for q in finding['questions'])
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-PLC-008')
assert read(HERE/'source-http-checks.json')['attempt_count']==0
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['input_sha256']==digest(HERE/'audit-evidence-pack.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')

handoff='''# WM-PLC-008 local publication handoff

Queue sequence 351 only is complete through local package generation.
Validation is valid with zero critical conflicts: 8 primary sources,
6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed
local functions. Package: publications/wm-plc-008-airspace/, version 0.1.0.

The package contains spec.yaml, publication.json, AGENTS.md and index.html.
Its research state is reviewable-draft and canonical_publishable is false.
The manifest's published lifecycle means a generated distribution, not a
claim of deployment or remote availability. See local-package.validation.json.

Claude and Grok were skipped with zero attempts under the owner override and
existing single-provider waiver. Codex performed the source-grounded research,
then a separate no-tools self-audit of frozen evidence. That is not independent
external review. The adjudication tool's PLAN_SCHEMA and helpers were used
locally; its provider-launching CLI was not invoked.

The boundary is one identifiable airspace entity with versioned volume,
classification, rule, authority and temporal assertions. Geometry dependencies
and candidate context links preserve separate masters. Class, special use,
UAS profile, allocation plan, reported activation and flight permission remain
distinct. No operational navigation, airspace activation or clearance function
is implemented. The unreviewed supplement was read, qualified and left intact.
No legacy alias or relationship-ledger edge exists for this registry row.

Holds remain for independent external review, source/version and licensing
verification, jurisdiction and operational applicability, and executable
schemas/mappings/conformance. The generated synthesis additionally repeats the
mandatory provider-waiver hold, giving five visible hold strings for four
substantive categories.

Eight admitted sources had readable browser material with selected-claim
review documented in source-review.md. Direct HTTP checks were not attempted
because the owner reported sandbox blocking: zero attempts, zero measured
HTTP 200 responses, and eight unmeasured statuses. This is not an HTTP failure
claim. Run check_sources.py outside the sandbox to populate actual status and
body hashes. The checker matches wm-pol-017 with only the model ID changed.
Successful HTTP checks alone cannot close content, version or legal holds.

Only this run directory and this model's publication directory were written.
Shared state, log, status, registry, supplement and all other model directories
were left to the coordinator. LOG-ROW.md contains the coordinator-ready row.
No Git command, deployment, server, SSH or external-system operation occurred.
The requested repository branch was not checked because all Git use was
explicitly prohibited. No next-model research was started.

Validation used the bundled Python interpreter with bytecode writing disabled
and the existing read-only jsonschema copy at:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
No dependency was installed and no repository tool was modified.
'''
(HERE/'HANDOFF.md').write_text(handoff,encoding='utf-8')
row='| 2026-10-07 | WM-PLC-008 local publication | complete | Sequence 351 Airspace packaged in publications/wm-plc-008-airspace as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 8 sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Persistent feature identity, qualified volume references, distinct class/use rules, evidenced responsibility and separate lifetime, schedule and reported activation. Independent-review, source/version, jurisdiction-profile and executable-conformance holds remain visible. Direct HTTP checks not attempted under owner-reported sandbox blocking; coordinator checker supplied and all statuses unmeasured. Shared bookkeeping reserved for the coordinator; stopped after this model. |\n'
(HERE/'LOG-ROW.md').write_text(row,encoding='utf-8')

for base in (HERE,PACKAGE):
    for path in base.iterdir():
        if not path.is_file():
            continue
        text=path.read_text(encoding='utf-8')
        assert text.isascii(), (str(path), sorted(set(c for c in text if not c.isascii())))
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),str(path)
        # Content-policy term checks use code points to avoid writing the terms.
        forbidden=[[79,114,107,101,115,116,114,111,110],[65,120,105,97,99,114,97,99,121],[77,79,83]]
        for codes in forbidden:
            assert not re.search(r'\b'+''.join(map(chr,codes))+r'\b',text,re.I),str(path)
report=dict(model_id='WM-PLC-008',queue_sequence=351,checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],review_state='reviewable-draft',canonical_publishable=False,synthesis_sha256=synthesis_hash,package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository schema and semantic validation','Frozen evidence, audit plan and memo digests','Publication identity, counts, source hash and projection equality','Question answer references resolve to local candidate fields','Provider waiver and every hold visible in manifest, specification, human page and bootstrap','Research and package ASCII punctuation and content-policy scan','Coordinator HTTP checker matches completed example except model ID'],direct_http_attempt_count=0,http_200_count=0,source_http_note='Not attempted under owner-reported sandbox restriction; all eight statuses unmeasured')
write('local-package.validation.json',report)
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],package=str(PACKAGE)),indent=2))

if __name__=='__main__':
    pass
