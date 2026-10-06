"""Verify and document only the WM-EAR-012 local publication package."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-ear-012-environmental-monitoring-station'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def read(path): return json.loads(path.read_text(encoding='utf-8'))
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,obj): path.write_text(json.dumps(obj,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# The repository publisher inserts decorative Unicode in HTML. Normalize only
# this generated local package; the research and its frozen hashes are unchanged.
page=PACKAGE/'index.html'
body=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    body=body.replace(old,new)
page.write_text(body,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
text+='\n## Local package assurance\n\nThis package was generated locally as a noncanonical reviewable draft. Codex\nis the sole active provider; Claude and Grok were skipped with zero attempts.\nThe separate frozen no-tools self-audit is not independent external review.\n\nIndependent review, source/version verification, domain/profile review and\nexecutable conformance remain holds. Selected web content was reviewed; direct\nHTTP was not attempted under the owner-reported sandbox restriction, and all\nsix source response statuses remain unmeasured. A coordinator checker is in\nthe research run. Local generation does not establish remote availability.\n'
agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f);fields=reader.fieldnames;rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='reviewed-by-codex-limited'
    row['notes']='Selected web content reviewed by Codex; not independent verification. Direct HTTP not attempted; status unmeasured. See source-review.md. '+('Official abstract only; full manual not reviewed.' if row['source_id']=='SRC-005' else 'Edition, applicability and conformance gate remains open.')
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-EAR-012'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['statistics']==validation['counts']
for key,dest in [('model','model'),('structure','structure'),('sources','sources'),('functions','functions'),('composition','composition'),('coverage','coverage'),('service_layers','serviceLayers')]:
    assert spec[dest]==result[key],key
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']
import html
for hold in manifest['publication_holds']:
    assert hold in html.unescape(body)
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items(): assert digest(HERE/name)==expected,name
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-EAR-012')
for file in PACKAGE.iterdir():
    text=file.read_text(encoding='utf-8')
    assert text.isascii(),file
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),file
for file in HERE.iterdir():
    if file.is_file():
        text=file.read_text(encoding='utf-8')
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),file
write(HERE/'local-package.validation.json',{'model_id':'WM-EAR-012','checked_at':NOW,'valid':True,'critical_conflicts':0,'counts':validation['counts'],
 'synthesis_sha256':digest(HERE/'synthesis.result.json'),'package_files':{f.name:digest(f) for f in PACKAGE.iterdir()},
 'checks':['Repository research schema and semantic validation','Frozen no-tools audit evidence intact','Publication identity, statistics and synthesis digest','Exact projection of all research sections','Noncanonical reviewable state and visible holds in spec and HTML','Plain ASCII publication punctuation','Coordinator checker matches example except model ID'],
 'http_checks_attempted':False,'http_statuses_measured':0,'http_200_count':0,'http_limitation':'Direct requests unattempted under owner-reported sandbox block; content reviewed separately via web tool.'})

handoff='''# WM-EAR-012 local publication handoff

Sequence 297 is complete through local package generation. Repository validation
is valid with zero critical conflicts: 6 primary sources from 5 organizations,
6 bundles, 12 layers, 18 findings, 54 questions, 18 artifacts and 6 proposed local
functions. See local-package.validation.json for package hashes and checks.

Package: `publications/wm-ear-012-environmental-monitoring-station/`.
Research state: `reviewable-draft`, noncanonical. The package publisher uses
`published` as its distribution lifecycle; no remote deployment is claimed.

Claude and Grok were skipped with zero attempts under the owner override and
single-provider waiver. Codex completed source-grounded research, a separate
frozen no-tools self-audit, a PLAN_SCHEMA-validated local adjudication plan,
repository synthesis and validation. The external-provider adjudication CLI
was not invoked; its schema and helpers were used locally.

Boundary: a persistent facility entity with a declared fixed or mobile profile.
Instrument, programme, network, site, platform and observation masters remain
external. The registry instrument parent is qualified alignment, not inheritance.
The unreviewed supplement's fixed-only definition and coordinate identity were
qualified against primary evidence. No legacy_alias exists for this registry row.
The supplement and all shared files were left untouched.

Holds: independent review, source/version verification, qualified domain and
jurisdiction profiles, and executable instance schemas/conformance. USGS evidence
is an official abstract only. Direct HTTP checks were not attempted under the
owner-reported sandbox restriction: all 6 response statuses are unmeasured,
with zero measured successes. Web evidence is documented in source-review.md.

Coordinator action: run `check_sources.py` outside the sandbox. It is the
WM-POL-017 checker with only the model identifier changed. HTTP success alone
does not close edition, claim support or applicability holds. Integrate LOG-ROW.md
and shared checkpoint bookkeeping separately; no other model was processed.
No git command, server access, external provider pass or deployment was performed.

Validation used the bundled Python interpreter and the existing read-only
jsonschema dependency copy through PYTHONPATH:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
Python bytecode writes were disabled. No repository tool or dependency was changed.
'''
(HERE/'HANDOFF.md').write_text(handoff,encoding='utf-8')
row='| 2026-10-06 | WM-EAR-012 local publication | complete | Sequence 297 Environmental Monitoring Station written to publications/wm-ear-012-environmental-monitoring-station as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 6 primary sources, 6 bundles, 12 layers, 18 findings, 54 questions, 18 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Persistent facility identity, qualified fixed/mobile profiles, instrument alignment, external observation custody and effective metadata history. Independent-review, source/version, domain-profile and executable-conformance holds remain. Direct HTTP not attempted under the owner-reported sandbox block; 6 statuses unmeasured and coordinator checker prepared. Shared bookkeeping deferred to the coordinator. |\n'
(HERE/'LOG-ROW.md').write_text(row,encoding='utf-8')
print(json.dumps({'valid':True,'model_id':'WM-EAR-012','critical_conflicts':0,'counts':validation['counts'],'publication':str(PACKAGE),'holds':len(manifest['publication_holds'])}))
