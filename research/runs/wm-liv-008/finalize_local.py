"""Verify only WM-LIV-008 and its local publication; no shared bookkeeping."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-liv-008-genetic-resource'
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
content=content.replace('Preserve\n   immutable history and resolvable references.', 'Preserve\n   lawful minimal history and resolvable references, subject to retention and erasure policy.')
marker='## Local package assurance'
if marker not in content:
    content+='\n'+marker+'\n\nThis is a locally generated, noncanonical reviewable draft. The generated\npublication status describes the package lifecycle and does not establish remote\navailability. Codex is the sole active provider; Claude and Grok were skipped\nwith zero attempts under the owner-authorized single-provider waiver. The\nseparate local no-tools self-audit is not independent external review.\n\nIndependent review, direct source/version verification, qualified applicability\nprofiles and executable conformance remain holds. Direct HTTP was not attempted\nin this sandbox and no response status or body hash was measured.\n\nThe root is one held non-human genetic resource. Lot, taxon, repository,\nagreement and sequence masters remain separate. Proposed operations only change\nlocal records; unresolved authority blocks dependent uses. Retention of history\nis subject to lawful payload erasure and minimal tombstone rules in spec.yaml.\n'
agents.write_text(content,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='reviewed-by-codex-not-independent'
    row['notes']='Selected source sections readable through web research tool; see source-review.md. Direct HTTP not attempted under owner-reported sandbox restriction; status and hash unmeasured. Historical version/applicability confirmation and independent review pending.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
synthesis_digest=digest(HERE/'synthesis.result.json')
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, 'Frozen evidence changed: '+name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert audit['input_sha256']==digest(HERE/'audit-evidence-pack.json')
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-LIV-008'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==synthesis_digest
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['statistics']==validation['counts']
for key in ('model','structure','functions','composition','coverage','sources'):
    assert spec[key]==result[key],key
assert spec['serviceLayers']==result['service_layers']
assert all(hold in spec['researchAdjudication']['publicationHolds'] for hold in manifest['publication_holds'])
assert 'Claude and Grok were skipped' in content and 'source/version' in content
assert not manifest['runtime_requires']
expected=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-LIV-008')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==expected
for folder in (HERE,PACKAGE):
    for file in folder.iterdir():
        if file.is_file():
            text=file.read_text(encoding='utf-8')
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),file
            assert text.isascii(),file
report={'model_id':'WM-LIV-008','checked_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'valid':True,'critical_conflicts':0,'counts':validation['counts'],'synthesis_sha256':synthesis_digest,'package_files':{f.name:digest(f) for f in PACKAGE.iterdir() if f.is_file()},'checks':['Repository research schema and semantic validation','Frozen evidence and local audit plan digests','Publication identity, statistics and synthesis digest','Projected model, sources, structure, functions, composition, coverage and service rules equal synthesis','Reviewable state, provider waiver, noncanonical flag and visible holds','ASCII punctuation in all local run and package files','Coordinator HTTP checker matches precedent except model ID'],'http_attempt_count':0,'http_status_measured':False,'http_200_count':0,'scope_note':'Only this model run and publication folder were written. Shared bookkeeping belongs to the coordinator.'}
write(HERE/'local-package.validation.json',report)
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'publication':str(PACKAGE)},indent=2))
