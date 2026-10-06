"""Finalize and verify only the WM-BLT-002 local publication and handoff."""
import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-blt-002-premises-spatial-unit'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

assert PACKAGE.resolve().parent==(ROOT/'publications').resolve()
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in content:
    content+='\n## Local package assurance\n\nThis is a locally generated noncanonical reviewable draft. Codex is the sole\nactive provider. Claude and Grok were skipped with zero attempts under the\nowner-authorized waiver. The separate frozen local no-tools self-audit is not\nindependent external review.\n\nIndependent review, direct source/version verification, adopting profiles and\nexecutable conformance remain holds. Direct HTTP checks were not attempted\nunder the owner-reported sandbox block; response counts are unmeasured. The\ncoordinator checker is prepared in the run directory. Detailed IndoorGML\nretrieval was unsuccessful; its alignment is limited to the official overview.\nLocal package generation does not establish remote availability.\n\nThe governing owner role is the spatial governance authority. Building shell,\nplace/address, physical-item, tenure and occupancy masters remain external.\nProposed local functions do not register legal boundaries, authorize entry or\nperform physical changes. See spec.yaml for all holds and evidence limits.\n'
    agents.write_text(content,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-concepts-reviewed-by-codex'
    row['notes']='Direct HTTP not attempted under owner-reported sandbox block; no response status measured. See source-review.md for browser readings and limits. '+('Official overview only; detailed 2.0 and 1.1 documents not retrieved.' if row['source_id']=='SRC-005' else 'Selected concepts reviewed, not independent verification or latest-version certification.')
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=validate(result,'WM-BLT-002')
assert validation==read(HERE/'synthesis.validation.json') and validation['valid']
adj=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert not adj['critical_conflicts'] and adj['reviewable'] and not adj['publishable']
assert manifest['model_id']==spec['metaModel']['id']=='WM-BLT-002'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert manifest['statistics']==validation['counts']
assert spec['researchAdjudication']['publicationHolds']==manifest['publication_holds']==adj['publication_holds']
assert manifest['providers']==['codex'] and manifest['waived_providers']==['claude','grok']
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected,name
assert (HERE/'check_sources.py').read_bytes()==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_bytes().replace(b'WM-POL-017',b'WM-BLT-002')
for file in PACKAGE.iterdir():
    content=file.read_text(encoding='utf-8')
    assert content.isascii(),file
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),file
    assert 'reviewable' in content.lower(),file
    assert 'waiv' in content.lower(),file
    if file.suffix in ('.json','.yaml'):
        obj=spec if file.suffix=='.yaml' else json.loads(content)
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',json.dumps(obj,ensure_ascii=False)),file
report={'model_id':'WM-BLT-002','checked_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'valid':True,'critical_conflicts':0,'counts':validation['counts'],'synthesis_sha256':digest(HERE/'synthesis.result.json'),'package_files':{f.name:digest(f) for f in PACKAGE.iterdir()},'checks':['Repository schema and semantic validation','Frozen evidence and adjudication plan preserved','Publication identity, counts and synthesis digest','Structure, services, functions and composition equal synthesis','Noncanonical reviewable status and visible holds in every package artifact','ASCII punctuation and decoded JSON punctuation','Coordinator source checker matches the reference with model ID substitution only'],'direct_http_attempted':False,'http_200_count':None,'write_scope':'Only research/runs/wm-blt-002/ and publications/wm-blt-002-premises-spatial-unit/'}
write('local-package.validation.json',report)
(HERE/'HANDOFF.md').write_text('''# WM-BLT-002 local publication handoff

Sequence 287 only is complete through local publication, version 0.3.0.
Validation is valid with zero critical conflicts: 8 sources, 6 bundles,
12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed functions.

Package: `publications/wm-blt-002-premises-spatial-unit/`.
Files: `spec.yaml`, `publication.json`, `AGENTS.md`, `index.html`.
Research assurance: noncanonical `reviewable-draft`. See
`local-package.validation.json` for local package checks and hashes.

Claude and Grok were skipped with zero attempts under the owner override and
single-provider waiver. Codex performed source-grounded research, then a
separate frozen no-tools self-audit. The local plan uses the schema and helpers
from tools/adjudicate_model_research.py without invoking its external-provider
CLI. Repository comparison, synthesis, validation and publication tools ran.

The legacy U2 card and unreviewed supplement were reconciled as leads, never
treated as authoritative sources. Identity, spatial containment and geometry
stay separate from building shell, generalized place, items, legal rights and
occupancy masters. No external-provider result is attributed to the supplement.

Holds remain: independent external review, source/version verification,
qualified adopting profiles and executable instance/mapping conformance.
The synthesis tool adds its standard waiver hold in addition to the four
substantive plan holds. All remain visible in the package.

Direct HTTP requests were not attempted under the owner-reported sandbox block.
No HTTP status or success count was measured. Browser readings are documented
in source-review.md; the admitted IndoorGML source is the official overview,
because detailed 2.0 and 1.1 retrieval failed. Run check_sources.py outside the
sandbox to replace the explicit unattempted source-http-checks.json report.
HTTP success alone does not close substantive version or applicability review.

Validation used the bundled Python interpreter with PYTHONDONTWRITEBYTECODE=1
and the same read-only jsonschema dependency directory as WM-POL-017:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
No dependencies were installed or repository tools modified.

Writes were restricted to this model run and its publication folder. Shared
state, logs, status, registry and supplement are untouched by this run.
LOG-ROW.md contains the proposed coordinator log row. The coordinator owns
batch bookkeeping and commits. No git command or deployment was performed;
the branch was supplied by the owner and not independently verified.
No work on another model was started. No blocking problem remains for local
reviewable-draft generation; the visible holds prevent canonical promotion.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-BLT-002 local publication | complete | Sequence 287 Premises / Spatial Unit written to publications/wm-blt-002-premises-spatial-unit as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 8 sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized waiver. Persistent interior-space identity, qualified geometry and measurements, effective acyclic containment and split/merge lineage preserve external building, place, item, rights and occupancy masters. Independent-review, source/version, adopting-profile and executable-conformance holds remain. Direct HTTP not attempted under the owner-reported sandbox block; statuses unmeasured and coordinator checker prepared. Detailed IndoorGML retrieval failed; overview alignment only. Shared bookkeeping deferred to the coordinator. |\n',encoding='utf-8')
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'package':str(PACKAGE),'direct_http_attempted':False,'http_200_count':None}))
