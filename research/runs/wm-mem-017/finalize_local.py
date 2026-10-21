"""Check and finalize this model's local package only; no shared-state writes."""
import csv
import hashlib
import html
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-mem-017-context-policy'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-MEM-017'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert spec['publication']['publishableCanonical'] is False
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert manifest['statistics']==validation['counts']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['input_sha256']==digest(HERE/'audit-evidence-pack.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-MEM-017')

# Repository page templates contain display punctuation. Normalize only this
# package's rendered page, leaving frozen evidence and synthesis untouched.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
for hold in manifest['publication_holds']:
    assert hold in html.unescape(content), 'Human card missing hold'

agents=PACKAGE/'AGENTS.md'
agent_text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in agent_text:
    agent_text+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Package lifecycle\nmetadata does not establish remote availability. Both external providers were\nskipped under the owner waiver; the local no-tools audit is a self-audit.\n\n'
    agent_text+='\n'.join('- '+hold for hold in manifest['publication_holds'])+'\n'
    agents.write_text(agent_text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row.update(live_status='unverified-direct-http-not-attempted',version_status='unverified',claim_support_status='selected-content-reviewed-by-sole-provider',notes='Selected browser content reviewed; see source-review.md. Direct HTTP not attempted under owner-reported sandbox restriction; no measured response status. Immutable versions, errata and independent claim review remain open.'+(' Only official abstract and landing page reviewed, not full publication.' if row['source_id']=='SRC-003' else ''))
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

for file in PACKAGE.iterdir():
    if file.is_file():
        text=file.read_text(encoding='utf-8')
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text), file.name
        assert text.isascii(), file.name

report=dict(model_id='WM-MEM-017',checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],review_state='reviewable-draft',canonical_publishable=False,synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={f.name:digest(f) for f in PACKAGE.iterdir() if f.is_file()},checks=['Repository research schema and semantic validation','Frozen evidence and no-tools plan digests','Publication identity, counts and synthesis digest','Exact structure and service projection','Visible provider waiver and full holds in specification, manifest, human card and agent instructions','ASCII package punctuation','Prepared source checker matches the completed example except model ID'],direct_http_attempt_count=0,http_200_count=0,http_status_measured=False,source_verification_hold=True)
(HERE/'local-package.validation.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))
