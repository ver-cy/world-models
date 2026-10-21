"""Check and finalize only the WM-MEM-009 run and its generated package."""
import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-mem-009-memory-conflict-and-precedence-rule'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Only presentation punctuation from the repository renderer is normalized.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2192','-&gt;'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8').replace('- Specification:', '- Specification URL:').replace('- Interface:', '- Interface URL:').replace('- Processes:', '- Processes URL:')
content=content.replace('- Storage type: format-independent; select a binding in the page constructor','- Storage type URL: unresolved; supply an adopted storage binding before execution')
content=content.replace('Preserve\n   immutable history and resolvable references.', 'Preserve\n   permitted revision metadata and references under the declared retention policy.')
if '## Local package assurance' not in content:
    content+='\n## Local package assurance\n\nThis package was generated locally as a noncanonical reviewable draft. Codex is\nthe sole active provider. Claude and Grok were skipped with zero attempts under\nthe owner-authorized waiver; the separate no-tools self-audit is not independent\nexternal review. Publication lifecycle labels and catalogue URLs describe the\npackage target and do not prove remote availability.\n\nIndependent review, source/version verification, adoption-profile review and\nexecutable conformance remain open. Seven selected primary source pages were\nreadable through the web research tool. Direct HTTP was unattempted under the\nowner-reported sandbox restriction; statuses are unmeasured, with zero measured\nHTTP responses. The coordinator checker is in the research run.\n\nResolve storage and runtime bindings before use. A preferred assertion is not\na truth certificate, an access grant or an instruction to delete alternatives.\nAny history preservation is subject to authorized retention and minimization;\nno indefinite sensitive-payload retention is required.\n'
agents.write_text(content,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row.update(live_status='unverified',version_status='unverified',claim_support_status='selected-sections-reviewed-by-codex',notes='Readable selected web evidence documented in source-review.md; direct HTTP unattempted and status unmeasured. Full-text, exact edition, errata and independent claim review remain open. Run check_sources.py outside the sandbox; HTTP success alone is not substantive verification.')
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=validate(result,'WM-MEM-009')
stored=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, 'Frozen evidence changed: '+name
assert validation==stored and validation['valid'] and not adjudication['critical_conflicts']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert adjudication['input_sha256']['codex']==digest(HERE/'codex.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['statistics']==validation['counts']==spec['statistics']
for source_key,target_key in [('structure','structure'),('functions','functions'),('composition','composition'),('service_layers','serviceLayers'),('sources','sources')]:
    assert result[source_key]==spec[target_key]
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']
assert read(HERE/'adjudication-run.manifest.json')['output_sha256']==digest(HERE/'synthesis-plan.json')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-MEM-009')
for path in list(PACKAGE.iterdir())+list(HERE.iterdir()):
    if not path.is_file():
        continue
    text=path.read_text(encoding='utf-8')
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),path
    assert text.isascii(),path
for hold in manifest['publication_holds']:
    # HTML escapes punctuation, so verify the distinctive beginning rather than markup.
    assert hold.split('.')[0] in page.read_text(encoding='utf-8'),hold
report=dict(model_id='WM-MEM-009',sequence=97,checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],
    review_state=manifest['review_state'],canonical=False,synthesis_sha256=digest(HERE/'synthesis.result.json'),
    package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},
    checks=['Research schema and semantic validation','Frozen audit input hashes and plan binding','Package identity, statistics and synthesis digest','Structure, functions, compositions, sources and service projection equality','Noncanonical review state and visible provider/source holds','ASCII punctuation in all local artifacts','Coordinator checker equals completed example except model identity'],
    direct_http_attempts=0,measured_http_responses=0,http_200_count=0,http_status='unmeasured',
    write_scope=['research/runs/wm-mem-009/','publications/wm-mem-009-memory-conflict-and-precedence-rule/'])
write(HERE/'local-package.validation.json',report)
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'publication_folder':PACKAGE.name}))
