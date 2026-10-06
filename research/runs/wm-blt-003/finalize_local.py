"""Finish and verify only the WM-BLT-003 run and local package."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PACKAGE = ROOT/'publications/wm-blt-003-infrastructure-network'

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

page = PACKAGE/'index.html'
content = page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content = content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents = PACKAGE/'AGENTS.md'
content = agents.read_text(encoding='utf-8')
if '## Local package assurance' not in content:
    content += '\n## Local package assurance\n\nThis locally generated package is a noncanonical reviewable draft. Codex is the\nsole active provider. Claude and Grok were skipped with zero attempts under the\nowner-authorized waiver. The separate local no-tools self-audit is not an\nindependent external review.\n\nIndependent review, source/version verification, qualified adoption profiles\nand executable conformance remain holds. Direct HTTP checks were not attempted\nunder the owner-reported sandbox restriction; no status was measured. Selected\nbrowser content was reviewed separately. The coordinator can run the source\nchecker supplied in the research folder. See spec.yaml for all holds.\n\nThis package contains proposed local record functions only. Status edits do not\nperform field actions. Preserve revision identity and provenance subject to the\nexplicit retention and disposal policy; immutable history does not require\nperpetual storage of sensitive payloads. Local package generation does not\nestablish remote availability.\n'
    agents.write_text(content,encoding='utf-8')

queue = HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader = csv.DictReader(handle)
    fields = reader.fieldnames
    rows = list(reader)
for row in rows:
    row['live_status'] = 'unmeasured-direct-http'
    row['version_status'] = 'unverified'
    row['claim_support_status'] = 'selected-sections-reviewed-by-codex'
    row['notes'] = 'No direct request attempted per owner-reported sandbox block. Browser content review only; see source-review.md. Independent verification and profile applicability remain open.'
    if row['source_id'] in ('SRC-001','SRC-002'):
        row['notes'] += ' Header and narrative version labels differ; resolve before adopting an edition.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer = csv.DictWriter(handle,fieldnames=fields,lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)

result = read(HERE/'synthesis.result.json')
validation = read(HERE/'synthesis.validation.json')
adjudication = read(HERE/'adjudication.json')
manifest = read(PACKAGE/'publication.json')
spec = json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
sha = digest(HERE/'synthesis.result.json')
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id'] == spec['metaModel']['id'] == 'WM-BLT-003'
assert manifest['synthesis_sha256'] == spec['publication']['synthesisSha256'] == sha
assert manifest['review_state'] == 'reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers'] == ['codex'] and set(manifest['waived_providers']) == {'claude','grok'}
assert manifest['statistics'] == validation['counts']
assert spec['structure'] == result['structure'] and spec['serviceLayers'] == result['service_layers']
assert manifest['publication_holds'] == spec['researchAdjudication']['publicationHolds'] == adjudication['publication_holds']
assert all(hold in (PACKAGE/'index.html').read_text(encoding='utf-8') for hold in adjudication['publication_holds'])
freeze = read(HERE/'audit-freeze.json')
assert all(digest(HERE/name) == value for name,value in freeze['sha256'].items())
audit = read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256'] == digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256'] == digest(HERE/'no-tools-audit.md')
expected_checker = (ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-BLT-003')
assert (HERE/'check_sources.py').read_text(encoding='utf-8') == expected_checker
for file in PACKAGE.iterdir():
    text = file.read_text(encoding='utf-8')
    assert text.isascii(), file
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text), file
for file in HERE.iterdir():
    if file.suffix in ('.json','.md','.csv'):
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',file.read_text(encoding='utf-8')), file
report = {'model_id':'WM-BLT-003','sequence':288,'checked_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'valid':True,'critical_conflicts':0,'counts':validation['counts'],'synthesis_sha256':sha,'package_files':{file.name:digest(file) for file in PACKAGE.iterdir()},'checks':['Repository research schema and semantic validation','Frozen audit input and plan/memo digests','Publication identity, counts, waiver, review state and synthesis digest','Structure and service rules equal synthesis','Holds visible in specification, manifest and human page; summary in AGENTS.md','Plain ASCII publication punctuation','Coordinator checker equals reference implementation except model ID'],'direct_http_attempted':False,'http_status':'unmeasured','http_200_count':0,'shared_files_written':False,'deployment_performed':False,'git_invoked':False}
(HERE/'local-package.validation.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'publication_folder':str(PACKAGE)}))
