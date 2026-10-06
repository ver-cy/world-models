"""Verify and finish only this model's research and local publication package."""
import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-act-019-incident-emergency'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate

def read(path):
    text=path.read_text(encoding='utf-8')
    return json.loads(text.split('\n',1)[1] if text.startswith('#') else text)
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

result=read(HERE/'synthesis.result.json')
validation=validate(result,'WM-ACT-019')
assert validation['valid'],validation
adjudication=read(HERE/'adjudication.json')
assert not adjudication['critical_conflicts']
assert adjudication['reviewable'] and not adjudication['publishable']
spec=read(PACKAGE/'spec.yaml')
publication=read(PACKAGE/'publication.json')
assert spec['metaModel']['id']==publication['model_id']=='WM-ACT-019'
assert publication['review_state']=='reviewable-draft' and not publication['canonical_publishable']
assert spec['publication']['adjudicationStatus']=='reviewable-draft' and not spec['publication']['publishableCanonical']
assert spec['publication']['synthesisSha256']==publication['synthesis_sha256']==digest(HERE/'synthesis.result.json')
for key in ('model','sources','structure','functions','composition','coverage'):
    assert spec[key]==result[key],key
assert spec['serviceLayers']==result['service_layers']
assert spec['researchAdjudication']['publicationHolds']==publication['publication_holds']==adjudication['publication_holds']
assert publication['providers']==['codex'] and set(publication['waived_providers'])=={'claude','grok'}
assert spec['statistics']==publication['statistics']
for k,v in validation['counts'].items():
    assert publication['statistics'][k]==v,(k,publication['statistics'])

# The common publisher emits decorative non-ASCII punctuation. Normalize only
# that presentation layer; do not change the frozen research or specification.
page=PACKAGE/'index.html'
text=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"'),('\u00ab','"'),('\u00bb','"')]:
    text=text.replace(old,new)
page.write_text(text,encoding='utf-8')
assert 'reviewable-draft' in text
assert 'Independent external review' in text and 'Direct HTTP' in text

agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider. Claude and Grok were skipped under the owner-authorized\nsingle-provider waiver. The separate local no-tools self-audit is not an\nindependent external review.\n\nIndependent review, source/version verification, qualified jurisdiction and\nsector policies, and executable conformance remain holds. Direct HTTP checks\nwere not attempted under the owner-reported sandbox restriction; no HTTP status\nwas measured. Browser review covered selected source content, with WHO full-text\nlimits recorded in the specification. Local generation does not establish\nremote availability or operational readiness. Read all holds in spec.yaml.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as h:
    reader=csv.DictReader(h);fields=reader.fieldnames;rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-content-reviewed-by-codex'
    row['notes']='Direct HTTP not attempted under owner-reported sandbox block; no status measured. Selected official web content reviewed locally, not independently. See source-review.md. Current version, licensing and applicability unverified.'
    if row['source_id']=='SRC-004':
        row['notes']+=' Publication overview only; linked ERF full-text retrieval failed.'
    if row['source_id']=='SRC-008':
        row['notes']+=' Publication overview only; AAR handbook not retrieved.'
with queue.open('w',encoding='utf-8',newline='') as h:
    writer=csv.DictWriter(h,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected,name
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-ACT-019')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==checker
assert all(p.is_file() for p in [PACKAGE/n for n in ('spec.yaml','publication.json','AGENTS.md','index.html')])
for folder in (HERE,PACKAGE):
    for path in folder.iterdir():
        if path.is_file():
            content=path.read_text(encoding='utf-8')
            assert not re.search('[\u2010-\u2015\u2018\u2019\u201c\u201d\u00ab\u00bb]',content),str(path)

report=dict(model_id='WM-ACT-019',sequence=239,checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository schema and semantic validation','Frozen evidence digests unchanged','Publication identity, counts, state and synthesis digest','Published content equals synthesis','Provider waiver and all holds visible','Plain punctuation','Coordinator checker matches prior model except model ID'],http_attempt_count=0,http_200_count=0,http_limitation='Direct HTTP unmeasured; checker prepared for coordinator outside sandbox',write_scope=['research/runs/wm-act-019/','publications/wm-act-019-incident-emergency/'])
write(HERE/'local-package.validation.json',report)

(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-ACT-019 local publication | complete | Sequence 239 Incident / Emergency packaged at publications/wm-act-019-incident-emergency as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, adjudication and synthesis completed; validation valid, zero critical conflicts. 8 primary sources from 7 organizations, 7 bundles, 14 layers, 14 findings, 42 questions, 14 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized waiver. Legacy X3 and unreviewed supplement reconciled against the current reference boundaries. Independent-review, source/version, adopter-policy and executable-conformance holds remain. Direct HTTP not attempted under the owner-reported sandbox block; no status measured, coordinator checker prepared. Shared-file integration remains with the coordinator. |\n',encoding='utf-8')
(HERE/'HANDOFF.md').write_text('''# WM-ACT-019 local publication handoff

Exactly model WM-ACT-019, sequence 239, is complete through local packaging.
Validation is valid with zero critical conflicts: 8 primary sources from
7 organizations, 7 bundles, 14 layers, 14 findings, 42 questions, 14 artifacts
and 6 proposed local functions.

Package: publications/wm-act-019-incident-emergency/.
Required spec.yaml, publication.json and AGENTS.md are present, plus index.html.
Research assurance is reviewable-draft and canonical_publishable is false.
The package lifecycle label published records generation by the repository
publisher; it does not assert remote availability. See local-package.validation.json.

Claude and Grok were skipped with zero attempts under the owner override and
existing waiver. Codex source research was followed by a separate frozen no-tools
local self-audit. Repository adjudication helpers and PLAN_SCHEMA were used;
the CLI that launches an external provider was not invoked. This is not
independent external review.

The legacy X3 specification and 2026-10-06 unreviewed supplement were read and
reconciled, not copied as authority. The successor uses a persistent incident
entity with reference-owned occurrence, measurement, task, warning, problem,
defect and cyber qualification records. Public-feed and single-closure legacy
assumptions were rejected. Dangerous subject matter stays at policy level.

Holds: independent review; source/version, licensing and applicability checks;
qualified jurisdiction and sector policies; executable nested schemas, pinned
bindings, mappings and conformance fixtures. WHO ERF full-text retrieval failed;
AAR handbook full text was not retrieved. Only their official overview claims
were admitted. Other sources received selected content review, not exhaustive
or independent verification.

Direct HTTP was not attempted because the owner reports a sandbox restriction.
There are zero measured HTTP 200 responses and zero direct attempts. This does
not mean the eight sources failed. The coordinator should run check_sources.py
outside the sandbox and inspect content/version suitability. It is identical
to the WM-POL-017 script except the model ID. source-verification.csv remains
honestly unverified for live status and version.

Only this run folder and its publication folder were written. No Git command,
deployment, server access or shared-file update was performed. LOG-ROW.md is the
single row for coordinator integration; registry, status, state, shared log,
supplement and other model folders were not edited by this run.

Validation used the bundled Python interpreter with PYTHONDONTWRITEBYTECODE=1
and the existing read-only dependency copy through PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
No dependency was installed and no repository tool was modified.

Stop here. Coordinator owns shared bookkeeping and subsequent distribution.
''',encoding='utf-8')
print(json.dumps(report,indent=2))
