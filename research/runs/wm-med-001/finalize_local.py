"""Verify and document only this model's local publication package."""
import csv
import hashlib
import html
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-med-001-creative-work'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(path,value):
    assert path.parent in (HERE,PACKAGE)
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['model_id']==spec['metaModel']['id']=='WM-MED-001'
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and manifest['waived_providers']==['claude','grok']
assert manifest['statistics']==validation['counts']
for outkey,inkey in [('structure','structure'),('serviceLayers','service_layers'),('functions','functions'),('composition','composition'),('sources','sources'),('model','model')]:
    assert spec[outkey]==result[inkey],outkey
assert spec['researchAdjudication']['publicationHolds']==manifest['publication_holds']==adjudication['publication_holds']
for name,expected in read(HERE/'audit-freeze.json')['sha256'].items():
    assert digest(HERE/name)==expected,name

# Normalize generated display punctuation without altering frozen research.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
assert all(hold in html.unescape(content) for hold in manifest['publication_holds'])
agents=PACKAGE/'AGENTS.md'
agent_text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in agent_text:
    agent_text+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Publication status\nis a package lifecycle field, not evidence of deployment or remote availability.\nCodex is the sole active provider. Claude and Grok were skipped with zero\nattempts. The separate local no-tools self-audit is not independent external\nreview.\n\nCurrent holds:\n\n'+'\n'.join('- '+h for h in manifest['publication_holds'])+'\n'
    agents.write_text(agent_text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as h:
    reader=csv.DictReader(h); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-claims-reviewed-by-codex'
    row['notes']='Direct HTTP not attempted under owner-reported sandbox restriction; no status or hash measured. '+('Official indexed overview only; full page browser open failed.' if row['source_id']=='SRC-006' else 'Browser document retrieved; selected claims reviewed, not complete document verification.')+' See source-review.md. Coordinator HTTP and substantive version checks remain pending.'
with queue.open('w',encoding='utf-8',newline='') as h:
    writer=csv.DictWriter(h,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-MED-001')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==checker
assert len(result['sources'])==8 and len({s['organization'] for s in result['sources']})==7
for folder in (HERE,PACKAGE):
    for path in folder.iterdir():
        if path.is_file() and path.suffix in ('.json','.md','.yaml','.html','.csv','.py'):
            text=path.read_text(encoding='utf-8')
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),path
            assert text.isascii(),path
            for forbidden in ('ork'+'estron','axia'+'cracy','m'+'os'):
                assert not re.search(r'\b'+forbidden+r'\b',text,re.I),path

write(HERE/'local-package.validation.json',{
 'model_id':'WM-MED-001','sequence':254,'checked_at':NOW,'valid':True,'critical_conflicts':0,
 'counts':validation['counts'],'source_organizations':7,'synthesis_sha256':digest(HERE/'synthesis.result.json'),
 'package_files':{p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},
 'checks':['Repository schema and semantic validation','Frozen evidence digests and repository PLAN_SCHEMA binding','Model identity, statistics and synthesis hash','Exact projection of model, sources, structure, functions, composition and service layers','Visible provider waiver and holds in manifest, specification, human page and agent bootstrap','ASCII punctuation and excluded-name scan','Coordinator checker equals example except model ID'],
 'direct_http_attempt_count':0,'http_200_count':0,'http_status_measured':False,
 'scope':'Only research/runs/wm-med-001 and publications/wm-med-001-creative-work were written. No shared state, deployment, server operation or git command.'
})

log='| 2026-10-06 | WM-MED-001 local publication | complete | Sequence 254 Creative Work packaged at publications/wm-med-001-creative-work as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 8 primary sources from 7 organizations, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized waiver. Legacy N5 and unreviewed supplement reconciled; work identity, realization descriptors and typed external masters preserve distinct media, rights and event ownership. Independent-review, source/version, qualified-profile and executable-conformance holds remain. Direct HTTP not attempted under the owner-reported sandbox restriction; no status measured and coordinator checker prepared. Shared-file integration remains with the coordinator; stopped after this model. |\n'
(HERE/'LOG-ROW.md').write_text(log,encoding='utf-8')
handoff='''# WM-MED-001 local package handoff

Sequence 254 Creative Work is complete through local package generation.
Validation is valid with zero critical conflicts. Counts: 8 primary sources
from 7 organizations, 6 bundles, 12 layers, 12 findings, 48 questions,
12 artifacts, 48 candidate answer groups and 6 proposed local functions.

Package: publications/wm-med-001-creative-work/ (0.3.0-draft).
Files: spec.yaml, publication.json, AGENTS.md and index.html.
State: reviewable-draft, noncanonical. See local-package.validation.json.
The manifest's published lifecycle means local package generation only.

Claude and Grok were skipped with zero attempts under the owner override and
existing provider-policy.json waiver. The source-grounded Codex result passed
schema and semantic validation before freezing. The separate local no-tools
self-audit added no facts and is not independent external review. Repository
adjudication helpers and PLAN_SCHEMA validated and bound the audit plan; the
Claude-launching adjudication CLI was not invoked. Deterministic comparison,
synthesis, source queue and publication tools ran successfully.

N5 legacy material and the 2026-10-06 unreviewed supplement were reconciled,
not treated as authority or modified. The subject is a persistent work entity.
WEMI remains explicit through work-local expression descriptors and typed
references while media, publications, rights and events retain separate masters.
The relationship ledger has no edge for this model; proposed bindings do not
change the registry. The scholarly-publication split is retained.

Holds: independent external review; live source/version verification; qualified
creative-domain, cultural and national rights profiles; executable nested
schemas, pinned mappings and adversarial instance conformance. The synthesizer
also preserves its standard single-provider waiver hold. Seven documents were
available through browser retrieval; BIBFRAME was supported only by official
indexed text. Selected claims, not every line of each document, were reviewed.
The admitted IFLA text is 2017-12, not a claim about the latest revision.
Schema.org was a development page without a stable release pin.

Direct HTTP was not attempted under the owner-reported sandbox restriction.
No HTTP status, response hash or successful response count was measured.
check_sources.py matches WM-POL-017 exactly except the model ID. The coordinator
can run it outside the sandbox; HTTP success will not close substantive source,
version or applicability holds by itself. Preserve audit input digests if the
coordinator updates the pending HTTP report after this handoff.

Only this run folder and its publication folder were written. No git commands,
deployment or server actions were attempted. Shared bookkeeping and batch
integration are left to the coordinator. LOG-ROW.md contains one ready-to-use
Markdown row without deployment or commit claims. No other model was processed.

Python lacked jsonschema. Validation used the bundled interpreter with
PYTHONDONTWRITEBYTECODE=1 and the same read-only dependency copy as WM-POL-017:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
No dependency was installed and no repository tool was modified.
'''
(HERE/'HANDOFF.md').write_text(handoff,encoding='utf-8')
print(json.dumps({'model_id':'WM-MED-001','valid':True,'critical_conflicts':0,'counts':validation['counts'],'publication_folder':str(PACKAGE),'publication_holds':len(manifest['publication_holds'])},indent=2))
