"""Verify the generated package and write model-local coordinator handoff files."""
import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-mat-005-lab-sample-specimen'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# The repository page renderer adds typographic separators. Normalize only the
# generated presentation; the audited synthesis and source evidence stay frozen.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
assurance='''
## Local package assurance

This package was generated locally as a noncanonical reviewable draft. Codex
was the sole active provider. Claude and Grok were skipped with zero attempts
under the owner-authorized waiver. The separate local no-tools self-audit is
not independent external review.

Independent review, source/version verification, domain profile review and
executable conformance remain holds. Direct HTTP was not attempted under the
owner-reported sandbox restriction; all eight statuses are unmeasured. The
coordinator can run research/runs/wm-mat-005/check_sources.py outside the sandbox.
Browser evidence and limitations are documented in source-review.md in that run.
Generated distribution URLs do not establish remote availability.
'''
if '## Local package assurance' not in text:
    agents.write_text(text+assurance,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as h:
    reader=csv.DictReader(h); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row.update(live_status='unmeasured-direct-http-not-attempted',version_status='verification-held',claim_support_status='selected-passages-reviewed-by-codex',notes='Browser content available; no independent review. See source-review.md. Coordinator HTTP checks and substantive version/applicability review pending.' + (' Only OGC overview admitted; full normative HTML exceeded browser size limit.' if row['source_id']=='SRC-003' else ''))
with queue.open('w',encoding='utf-8',newline='') as h:
    writer=csv.DictWriter(h,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=validate(result,'WM-MAT-005')
assert validation['valid'],validation
assert validation==read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert not adjudication['critical_conflicts']
assert adjudication['reviewable'] and not adjudication['publishable']
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['statistics']==spec['statistics']==validation['counts']
for sk,rk in [('model','model'),('sources','sources'),('structure','structure'),('functions','functions'),('composition','composition'),('serviceLayers','service_layers'),('coverage','coverage')]:
    assert spec[sk]==result[rk],sk
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
for hold in manifest['publication_holds']:
    assert hold in page.read_text(encoding='utf-8'),hold
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected,name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
expected_checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-MAT-005')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==expected_checker
findings=[f for b in result['structure']['bundles'] for l in b['layers'] for f in l['findings']]
for f in findings:
    ids={d['id'] for d in f['data_elements']}
    assert all(set(q['answer_data'])<=ids for q in f['questions'])
for file in PACKAGE.iterdir():
    body=file.read_text(encoding='utf-8')
    assert body.isascii(),file
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',body),file
write('local-package.validation.json',dict(model_id='WM-MAT-005',sequence=320,checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],review_state='reviewable-draft',canonical=False,synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir()},checks=['Repository schema and semantic validation','Question answer references resolve to local candidate data','Frozen audit inputs, plan and memo hashes intact','Publication identity, counts, source list and synthesis digest','All projected semantic sections equal synthesis','Noncanonical waiver and holds visible in package','ASCII publication punctuation','Coordinator checker matches reference except model ID'],http_attempted_count=0,http_status_measured=False,http_200_count=0))
handoff='''# WM-MAT-005 local publication handoff

Sequence 320 is complete through local package generation only.
Package: publications/wm-mat-005-lab-sample-specimen/.
Validation: valid, zero critical conflicts. Review state: reviewable-draft,
noncanonical. Counts: 8 sources, 6 bundles, 12 layers, 12 findings,
48 questions, 12 artifacts and 6 proposed local record functions.

Codex completed source-grounded research, a separate frozen no-tools semantic
self-audit, local adjudication, deterministic synthesis and validation.
The adjudication module's PLAN_SCHEMA and context helpers were used without
invoking its external-provider CLI. Claude and Grok were skipped with zero
attempts under the existing waiver. No independent external review is claimed.

The subject is a physical sample, distinct from its accession record, container,
sampling event, source lot, study and test results. Clinical subject context
remains with its neighbor. No legacy alias exists. The unreviewed supplement
was reconciled as a lead and was not edited.

Independent-review, source/version, domain-profile and executable-conformance
holds remain visible. Browser-selected evidence was reviewed for all eight
sources. Direct HTTP was not attempted under the owner-reported sandbox block;
zero statuses were measured. Full OGC 20-082r4 retrieval exceeded browser size
limits, so only the official overview supports its admitted claims.

Coordinator action: run check_sources.py outside the sandbox and inspect the
resulting source-http-checks.json. HTTP success alone does not close version,
claim support or profile holds. Source-verification.csv remains resumable.
Integrate LOG-ROW.md and shared queue/checkpoint bookkeeping separately.

Only this run and this model's publication directory were written. Shared state,
log, status, registry and supplement were not edited. No Git command, external
provider pass, remote write, server operation or deployment was performed.
Generated publication lifecycle fields and URLs describe the local distribution;
they are not claims of remote availability. No other model was processed.

Validation used the bundled interpreter and the same read-only dependency copy
as WM-POL-017 via PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
PYTHONDONTWRITEBYTECODE=1 prevented imported tools from writing shared caches.
No dependency was installed. See local-package.validation.json for final checks.
'''
(HERE/'HANDOFF.md').write_text(handoff,encoding='utf-8')
row='| 2026-10-07 | WM-MAT-005 local publication | complete | Sequence 320 Lab Sample / Specimen written to publications/wm-mat-005-lab-sample-specimen as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 8 sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized waiver. Physical sample identity, typed lineage, qualified custody, condition, quantity, use authority and disposition preserve external clinical, lot, study and analysis masters. No legacy alias. Independent-review, source/version, domain-profile and executable-conformance holds remain. Direct HTTP unattempted under owner-reported sandbox restriction; all statuses unmeasured and coordinator checker prepared. Shared bookkeeping deferred to the coordinator. |\n'
(HERE/'LOG-ROW.md').write_text(row,encoding='utf-8')
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'publication':str(PACKAGE),'holds':len(manifest['publication_holds'])}))
