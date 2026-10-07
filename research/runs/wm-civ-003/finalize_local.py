"""Verify only the Tourism package and write the coordinator handoff."""
import csv
import hashlib
import html
import json
import re
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-civ-003-tourism'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# The shared publisher's display punctuation is normalized only in this package.
page=PACKAGE/'index.html'
text=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    text=text.replace(old,new)
page.write_text(text,encoding='utf-8')
adjudication=read(HERE/'adjudication.json')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
assert '## Local package assurance' not in text
text+='\n## Local package assurance\n\nGenerated locally as a noncanonical reviewable draft. Package generation does\nnot establish remote availability. Codex is the sole active provider; Claude\nand Grok were skipped with zero attempts. The separate no-tools self-audit is\nnot independent external review.\n\n'
text+='\n'.join('- '+hold for hold in adjudication['publication_holds'])+'\n'
agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-sections-reviewed-by-codex'
    row['notes']='Readable web extraction reviewed for selected claims; see source-review.md. Direct HTTP not attempted under owner-reported sandbox block; no response status measured. Current version, full applicability and independent source review remain open.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
synthesis_digest=digest(HERE/'synthesis.result.json')
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-CIV-003'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==synthesis_digest
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert spec['publication']['adjudicationStatus']=='reviewable-draft' and not spec['publication']['publishableCanonical']
assert manifest['providers']==['codex'] and sorted(manifest['waived_providers'])==['claude','grok']
assert manifest['statistics']==spec['statistics']==validation['counts']
for source_key,target_key in [('model','model'),('sources','sources'),('structure','structure'),('functions','functions'),('composition','composition'),('service_layers','serviceLayers'),('coverage','coverage')]:
    assert result[source_key]==spec[target_key],source_key
for hold in adjudication['publication_holds']:
    assert hold in manifest['publication_holds'] and hold in spec['researchAdjudication']['publicationHolds']
    assert html.escape(hold) in page.read_text(encoding='utf-8')
    assert hold in agents.read_text(encoding='utf-8')
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected,name
audit_manifest=read(HERE/'adjudication-run.manifest.json')
assert audit_manifest['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit_manifest['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert not audit_manifest['independent_external_review'] and audit_manifest['tools_enabled']==[]
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-CIV-003')
for path in list(HERE.glob('*.json'))+list(HERE.glob('*.md'))+list(PACKAGE.glob('*')):
    if not path.is_file():
        continue
    content=path.read_text(encoding='utf-8')
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),path
    assert content.isascii(),path
    if path.suffix=='.json':
        decoded=json.dumps(json.loads(content),ensure_ascii=False)
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',decoded),path
report={'model_id':'WM-CIV-003','sequence':369,'checked_at':NOW,'valid':True,'critical_conflicts':0,'counts':validation['counts'],'synthesis_sha256':synthesis_digest,'package_files':{name:digest(PACKAGE/name) for name in ('spec.yaml','publication.json','AGENTS.md','index.html')},'checks':['Research schema and semantic validation','Unchanged frozen input hashes and local audit output bindings','Publication identity, counts and synthesis digest','All research projections equal synthesis','Reviewable state, waiver and all holds visible in spec, manifest, human card and AGENTS.md','ASCII punctuation in authored evidence and generated package','Coordinator HTTP checker equals the example except model ID'],'http_attempt_count':0,'http_200_count':0,'http_limitation':'No direct source HTTP status measured; coordinator verification pending.'}
write('local-package.validation.json',report)
(HERE/'HANDOFF.md').write_text('''# WM-CIV-003 local publication handoff

Sequence 369 is complete through local package generation only.
Validation is valid with zero critical conflicts: 7 sources, 6 bundles,
12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions.

Package: publications/wm-civ-003-tourism/
Version: 0.3.0-draft; research state: reviewable-draft; noncanonical.
The legacy 0.2.0 specification is reconciled as an untrusted input, not inherited
as authoritative content or conformance evidence. The unreviewed supplement
was read as a lead and was not edited. Registry view-candidate is represented
as an aggregate with separate destination and trip projection modes.

Claude and Grok were skipped with zero attempts under the explicit owner
override and research/provider-policy.json. A frozen separate Codex no-tools
self-audit recorded 14 dispositions with no critical conflicts. The local
adjudication uses PLAN_SCHEMA and helpers from tools/adjudicate_model_research.py;
its external-provider CLI was not invoked. See adjudication-run.manifest.json.

Seven primary URLs yielded readable web extracts, with selected section review
documented in source-review.md. Direct HTTP was not attempted under the
owner-reported sandbox block. Zero measured HTTP 200 responses means zero
attempts, not evidence that any source is unavailable. check_sources.py is the
WM-POL-017 script with only the model ID changed. The coordinator should run it
outside the sandbox, inspect the results, then review source editions, licences,
claim support and applicability. HTTP success alone cannot close the hold.

Independent-review, source/version, applicability-profile and executable-
conformance holds remain visible in every publication artifact. The conceptual
legacy place binding, nested schemas and exact model versions require adoption
work. No operational readiness or canonical completeness is claimed.

Repository validator, comparison, deterministic synthesis, source queue builder
and publisher completed locally. local-package.validation.json verifies counts,
hashes, frozen evidence, projections, review state, waiver visibility and text.
Python used the existing dependency copy through PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
PYTHONDONTWRITEBYTECODE=1 prevented shared Python cache writes.

Only this run and its publication folder were written. Shared state, log,
status, registry and supplements are reserved for the coordinator. LOG-ROW.md
contains the proposed single row. No Git commands, external messages, deployment
or server actions were performed. The branch was checked by reading .git/HEAD;
working-tree cleanliness was not asserted while parallel model work was active.
Stop after this model. No blocking problem remains for local reviewable packaging.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-CIV-003 local publication | complete | Sequence 369 Tourism packaged in publications/wm-civ-003-tourism as a noncanonical reviewable draft. Codex source-grounded research and separate frozen no-tools self-audit completed; validation valid, zero critical conflicts. 7 sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized waiver. Governed aggregate destination/trip views preserve place, service, offer, booking, journey and identity masters; plans, actual stays and scoped statistics remain distinct. Independent-review, source/version, applicability-profile and executable-conformance holds remain. Seven browser-readable sources; direct HTTP unattempted with no status measured; coordinator checker supplied. Shared bookkeeping deferred to the coordinator; stopped after this model. |\n',encoding='utf-8')
print(json.dumps({'valid':True,'model_id':'WM-CIV-003','critical_conflicts':0,'counts':validation['counts'],'package':str(PACKAGE)}))
