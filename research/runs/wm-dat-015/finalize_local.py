"""Normalize and verify only this model's generated local package and handoff."""
import csv
import hashlib
import html
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-dat-015-semantic-model'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

assert PACKAGE.resolve().parent==(ROOT/'publications').resolve()
result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
assert validation['valid'] and not adjudication['critical_conflicts']

# Repository page templates contain display punctuation; normalize only this package.
page=PACKAGE/'index.html'
body=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2010','-'),('\u2011','-'),('\u2012','-'),('\u2013','-'),('\u2014','-'),('\u2015','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    body=body.replace(old,new)
page.write_text(body,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
body=agents.read_text(encoding='utf-8')
body+='\n## Local package assurance\n\nThis is a locally generated noncanonical reviewable draft. The publication\nstatus describes the package lifecycle, not remote deployment or availability.\nCodex is the sole active provider. Claude and Grok were skipped under the owner\nwaiver; the separate no-tools self-audit is not independent external review.\nIndependent-review, live-source/version, domain-profile and executable-\nconformance holds remain. Nine source documents supplied selected web-service\ntext; direct HTTP was unattempted and all statuses remain unmeasured.\n\nThe history rules above remain subject to the specification retention policy:\npreserve permitted references and revision provenance, without indefinitely\nretaining restricted payloads that the responsible authority requires removing.\n\n- Specification URL: ./spec.yaml\n- Storage type URL: unbound - select an authorized open-format binding\n- Interface URL: unbound - no operational interface implemented\n- Processes URL: unbound - proposed operations are research declarations\n'
agents.write_text(body,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Selected primary text reviewed by Codex through web service; see source-review.md. Direct HTTP unattempted under owner-reported sandbox restriction; status unmeasured. No independent claim or full-version verification.'
    if row['source_id']=='SRC-008':
        row['notes']+=' SDMX cover/revision-history chronology requires clarification; selected prose only.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

spec=read_spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert manifest['model_id']==spec['metaModel']['id']=='WM-DAT-015'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and manifest['waived_providers']==['claude','grok']
assert manifest['statistics']==spec['statistics']==validation['counts']
for key,projection in [('model','model'),('sources','sources'),('structure','structure'),('functions','functions'),('composition','composition'),('service_layers','serviceLayers'),('coverage','coverage')]:
    assert result[key]==spec[projection],key
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']
page_text=html.unescape(page.read_text(encoding='utf-8'))
assert all(hold in page_text for hold in manifest['publication_holds'])
for filename in ('spec.yaml','publication.json','AGENTS.md','index.html'):
    text=(PACKAGE/filename).read_text(encoding='utf-8')
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),filename
    assert text.isascii(),filename
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected,name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-DAT-015')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==checker
write(HERE/'local-package.validation.json',{'model_id':'WM-DAT-015','checked_at':NOW,'valid':True,'critical_conflicts':0,'counts':validation['counts'],'synthesis_sha256':digest(HERE/'synthesis.result.json'),'package_files':{name:digest(PACKAGE/name) for name in ('spec.yaml','publication.json','AGENTS.md','index.html')},'checks':['Repository schema and semantic validation','Frozen evidence and audit-plan integrity','Publication identity, statistics and synthesis hash','All semantic projections equal synthesis','Noncanonical reviewable state and provider waiver','Full holds visible in spec, manifest and human page','Package ASCII punctuation','Coordinator checker matches reference implementation except model identifier'],'source_http_attempted_count':0,'http_200_count':0,'source_http_limitation':'No direct HTTP attempted; owner-reported sandbox restriction. Source statuses remain unmeasured.'})
(HERE/'HANDOFF.md').write_text('''# WM-DAT-015 local publication handoff

Sequence 167 only is complete through local package generation. Validation is
valid with zero critical conflicts: 9 primary sources from 3 organizations,
6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed
local functions. Package: `publications/wm-dat-015-semantic-model/`.

Research state is reviewable-draft and noncanonical. Package lifecycle status
does not establish deployment or remote availability. See
`local-package.validation.json` for projection and integrity checks.

Codex completed source-grounded research and a separate frozen no-tools local
self-audit, followed by PLAN_SCHEMA validation, adjudication and deterministic
synthesis. Claude and Grok were skipped with zero attempts under the existing
owner-authorized single-provider waiver. Registry historical provenance is
not evidence of independent review for this run.

The root is a versioned semantic-definition entity. Metric formulas, dimension
members and hierarchy lifecycle remain external; this model specifies their
contextual role bindings. The schema/contract parent is a qualified taxonomy
alignment. There is no legacy alias, registered legacy specification, matching
card supplement or touching relationship-ledger row to reconcile.

Independent-review, source/version, domain-profile and executable-conformance
holds remain visible. Nine official documents supplied selected readable
web-service text. Direct HTTP was not attempted under the owner-reported
sandbox restriction: zero measured responses and null statuses. This is not
evidence that any URL failed. SDMX cover/revision-history chronology needs
clarification. The coordinator can run `check_sources.py` outside the sandbox;
it matches the completed example except for the model ID. HTTP success alone
does not establish claim support or current-version conformance.

Repository tools used: validate_model_research.py, compare_model_research.py,
adjudicate_model_research.py helpers and PLAN_SCHEMA (no external-provider CLI),
synthesize_model_research.py, build_source_verification_queue.py and
publish_model_research.py. The bundled Python interpreter was invoked with -B
to avoid bytecode writes. Its missing jsonschema dependency was supplied
read-only through PYTHONPATH from the same existing copy used by wm-pol-017:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.

Only this run folder and this model publication folder were written. Shared
state, log, status, registry and supplements remain reserved for the coordinator.
`LOG-ROW.md` contains the proposed row. No git command, server operation or
deployment was performed. Stopped after this model; no next model was started.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-21 | WM-DAT-015 local publication | complete | Sequence 167 Semantic Model packaged in publications/wm-dat-015-semantic-model/ as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 9 primary sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized waiver. Stable semantic-definition identity, qualified parent alignment, external metric and dimension masters, evidence-qualified grain and path bindings, and scoped acceptance preserve boundaries. Nine primary documents supplied selected web-service text; direct HTTP unattempted with statuses unmeasured and coordinator checker prepared. Independent-review, source/version, domain-profile and executable-conformance holds remain. Shared bookkeeping reserved for the coordinator; stopped after this model. |\n',encoding='utf-8')
print(json.dumps({'model_id':'WM-DAT-015','valid':True,'critical_conflicts':0,'counts':validation['counts'],'publication_folder':str(PACKAGE),'review_state':manifest['review_state']}))
