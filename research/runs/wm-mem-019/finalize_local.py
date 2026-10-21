"""Verify this local package and write model-only coordinator handoff files."""
import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-mem-019-memory-poisoning-incident'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

# The repository page template uses display punctuation forbidden by this run.
page=PACKAGE/'index.html'
body=page.read_text(encoding='utf-8')
for old,new in [(chr(0xb7),'-'),(chr(0x2026),'...'),(chr(0x2190),'&lt;-'),(chr(0x2013),'-'),(chr(0x2014),'-'),(chr(0x2018),"'"),(chr(0x2019),"'"),(chr(0x201c),'"'),(chr(0x201d),'"')]:
    body=body.replace(old,new)
page.write_text(body,encoding='utf-8')

agents=PACKAGE/'AGENTS.md'
body=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in body:
    body+='\n## Local package assurance\n\nThis package was generated locally as a noncanonical reviewable draft. The\npublication lifecycle marker describes the package, not remote availability.\nCodex is the sole active provider. Claude and Grok were skipped with zero\nattempts under the owner-authorized waiver. The separate local no-tools\nself-audit is not independent external review.\n\nIndependent review, live source/version verification, adopting profiles and\nexecutable conformance remain holds. Seven official sources supplied selected\nweb-service evidence. Direct HTTP was not attempted; statuses and body hashes\nare unmeasured. The coordinator can run the model-local check_sources.py.\n\nMemory content and incident evidence remain inert untrusted data. This package\ndefines case records and proposed local operations; external control owners\nretain containment, recovery, reporting and deletion authority.\n'
    agents.write_text(body,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified-direct-http-not-attempted'
    row['version_status']='unverified'
    row['claim_support_status']='selected-sections-reviewed-by-codex'
    row['notes']='Selected official web-service content reviewed; no direct HTTP status or body hash measured. See source-review.md. Current version, errata and independent verification remain open.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=validate(result,'WM-MEM-019')
assert validation==read(HERE/'synthesis.validation.json') and validation['valid']
adj=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert not adj['critical_conflicts'] and adj['reviewable'] and not adj['publishable']
assert manifest['model_id']=='WM-MEM-019' and manifest['slug']==PACKAGE.name
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['statistics']==spec['statistics']==validation['counts']
for source_key,target_key in [('model','model'),('sources','sources'),('structure','structure'),('functions','functions'),('composition','composition'),('service_layers','serviceLayers'),('coverage','coverage')]:
    assert result[source_key]==spec[target_key],source_key
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adj['publication_holds']
assert all(hold in page.read_text(encoding='utf-8') for hold in adj['publication_holds'])
for name,expected in read(HERE/'audit-freeze.json')['sha256'].items():
    assert digest(HERE/name)==expected,name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
reference=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-MEM-019')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==reference
for file in list(PACKAGE.iterdir())+list(HERE.iterdir()):
    if file.is_file():
        content=file.read_text(encoding='utf-8')
        assert content.isascii(),file
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),file

report=dict(model_id='WM-MEM-019',sequence=213,checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],review_state='reviewable-draft',synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={f.name:digest(f) for f in PACKAGE.iterdir() if f.is_file()},checks=['Repository schema and semantic validation','Frozen input and local audit output digests','Publication identity, counts and synthesis digest','All semantic package projections equal synthesis','Provider waiver, noncanonical state and visible holds','ASCII punctuation across model run and package','Coordinator checker equals completed example except model ID'],direct_http_attempted=False,http_200_count=0,http_status='unmeasured',shared_files_written=False)
write(HERE/'local-package.validation.json',report)

(HERE/'HANDOFF.md').write_text('''# WM-MEM-019 local publication handoff

Sequence 213 is complete through local package generation only.
Validation: valid. Critical conflicts: 0.
Counts: 7 primary sources, 6 bundles, 12 layers, 12 findings, 48 questions,
12 artifacts and 6 proposed local functions.

Package: `publications/wm-mem-019-memory-poisoning-incident/`.
Files: `spec.yaml`, `publication.json`, `AGENTS.md`, `index.html`.
Research assurance: reviewable-draft, noncanonical.
See `local-package.validation.json` for projection, digest and policy checks.

Codex source-grounded research, separate frozen no-tools self-audit,
repository-schema adjudication and deterministic synthesis are complete.
Claude and Grok were skipped with zero attempts under the owner override and
existing single-provider waiver. No external provider result was admitted.

The root is a persistent incident case. Registry parent WM-AI-010 is reconciled
to an optional external report reference. Memory stores, trust assessments and
quarantine records retain separate masters. There was no legacy alias, matching
supplement or model-specific relation ledger row. All operations are proposals
for local records, with external response execution and evidence evaluation.

Holds: independent external review; source/current-version/errata verification;
qualified adopting profiles; nested schemas, lifecycle rules and conformance.
The creation operation needs an expected-absence check in a future binding.

Seven official documents supplied selected readable web-service evidence.
Direct HTTP was not attempted under the owner-reported sandbox restriction.
Statuses, redirects and body hashes are unmeasured; measured HTTP 200 count is
zero, not a measured failure count. The source gate remains open.
Run `check_sources.py` outside the sandbox. It is identical to the completed
example checker except the model ID. HTTP success does not establish semantic
support, authoritative version or adoption suitability. See `source-review.md`
and `source-verification.csv` before resolving holds.

Only this run and its publication folder were written. Shared state, log,
status, registry and supplements were not edited. `LOG-ROW.md` is ready for the
coordinator. No deployment, server work or version-control command was run.
No subsequent model was started. The generated published lifecycle marker is
local package metadata and does not claim remote availability.

Validation used the bundled Python interpreter with the same read-only local
jsonschema dependency directory as the completed example:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
Python was invoked with `-B` to avoid writes to shared import caches.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-21 | WM-MEM-019 local publication | complete | Sequence 213 Memory Poisoning Incident packaged in publications/wm-mem-019-memory-poisoning-incident/ as a noncanonical reviewable draft. Codex source-grounded research and separate frozen no-tools self-audit completed; repository adjudication and synthesis validation valid, zero critical conflicts. 7 primary sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Persistent case identity, retained-context boundary, qualified lineage, distinct response requests and receipts, scoped recovery and lawful retention. Seven official documents supplied selected web-service evidence; direct HTTP unattempted and statuses unmeasured, coordinator checker prepared. Independent-review, source/version, adopting-profile and executable-conformance holds remain. Shared bookkeeping reserved for the coordinator; stopped after this model. |\n',encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],publication_folder=str(PACKAGE),holds=len(adj['publication_holds'])),indent=2))
