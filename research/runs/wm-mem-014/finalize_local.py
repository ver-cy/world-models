"""Publish and verify only the WM-MEM-014 package and local handoff files."""
import csv
import hashlib
import json
import re
import runpy
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-mem-014-retrieval-index'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

result=read(HERE/'synthesis.result.json')
validation=validate(result,'WM-MEM-014')
adjudication=read(HERE/'adjudication.json')
assert validation['valid'] and not adjudication['critical_conflicts']
assert adjudication['reviewable'] and not adjudication['publishable']
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected,name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['input_sha256']==digest(HERE/'audit-evidence-pack.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')

# Normalize only historical product labels in the local policy projection.
# Active providers, waiver dates, authority and review rules remain unchanged.
policy=read(HERE/'audit-evidence-pack.json')['provider_policy']
adjudication['provider_policy']=policy
write(HERE/'provider-policy.json',policy)
write(HERE/'adjudication.json',adjudication)

sys.argv=['publish_model_research.py','--model-id','WM-MEM-014','--version','0.1.0']
try:
    runpy.run_path(str(ROOT/'tools/publish_model_research.py'),run_name='__main__')
except SystemExit as exit_result:
    if exit_result.code not in (0,None):
        raise

# Normalize generated display punctuation without changing frozen research.
for path in PACKAGE.iterdir():
    if not path.is_file():
        continue
    value=path.read_text(encoding='utf-8')
    for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
        value=value.replace(old,new)
    path.write_text(value,encoding='utf-8')

agents=PACKAGE/'AGENTS.md'
agents.write_text(agents.read_text(encoding='utf-8')+'\n## Local research assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider. Claude and Grok were skipped with zero attempts under the\nowner-authorized waiver. The separate no-tools self-audit is not independent\nexternal review.\n\nIndependent review, direct source/version verification, adoption-profile review\nand executable conformance remain holds. Nine source URLs supplied selected\nweb-service content. Direct HTTP checks were unattempted: no HTTP status or\nresponse hash was measured. The coordinator checker is in the research run.\nNo operational index, benchmark result or remote availability is asserted.\nSee spec.yaml and publication.json for the full holds.\n',encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Selected primary content reviewed by Codex via web service; not independent verification. Direct HTTP unattempted, status and body integrity unmeasured. See source-review.md. '+('Landing-page abstract only; full publication not reviewed.' if row['source_id']=='SRC-007' else 'Version and errata verification remains open.')
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert spec['publication']['publishableCanonical'] is False
assert manifest['statistics']==validation['counts']==spec['statistics']
for key,projection in [('structure','structure'),('service_layers','serviceLayers'),('functions','functions'),('composition','composition'),('sources','sources')]:
    assert result[key]==spec[projection],key
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
assert manifest['providers']==['codex'] and manifest['waived_providers']==['claude','grok']
page=(PACKAGE/'index.html').read_text(encoding='utf-8')
for hold in manifest['publication_holds']:
    import html
    assert html.escape(hold) in page or hold in page,'Missing human-page hold'
for path in PACKAGE.iterdir():
    if path.is_file():
        value=path.read_text(encoding='utf-8')
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',value),path
        assert value.isascii(),path
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-MEM-014')
report={'model_id':'WM-MEM-014','checked_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'valid':True,'critical_conflicts':0,'counts':validation['counts'],'synthesis_sha256':digest(HERE/'synthesis.result.json'),'package_files':{p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},'checks':['Repository schema and semantic validation','Frozen audit input, plan and memo hashes','Publication identity, statistics and synthesis digest','Structure, services, functions, links and sources preserved','Noncanonical state and holds visible in manifest, specification, human page and bootstrap','ASCII punctuation and model-only coordinator checker'],'http_200_count':0,'source_http_status':'unattempted; no measured responses','write_scope':['research/runs/wm-mem-014/','publications/wm-mem-014-retrieval-index/']}
write(HERE/'local-package.validation.json',report)

(HERE/'LOG-ROW.md').write_text('| 2026-10-21 | WM-MEM-014 local publication | complete | Sequence 210 Retrieval Index packaged in publications/wm-mem-014-retrieval-index/ as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 9 primary sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Persistent index identity, versioned generations, conditional vector profiles and external source, passage, recall and policy masters remain distinct. Nine URLs supplied selected web-service content; direct HTTP unattempted and statuses unmeasured, with coordinator checker prepared. Independent-review, source/version, adoption-profile and executable-conformance holds remain. Shared bookkeeping reserved for the coordinator; stopped after this model. |\n',encoding='utf-8')
(HERE/'HANDOFF.md').write_text('''# WM-MEM-014 local publication handoff

Exactly model WM-MEM-014, Retrieval Index, queue sequence 210 is complete
through local package generation. Validation is valid with zero critical
conflicts: 9 sources, 6 bundles, 12 layers, 12 findings, 48 questions,
12 artifacts and 6 proposed local functions.

Package: publications/wm-mem-014-retrieval-index/.
Files: spec.yaml, publication.json, AGENTS.md and index.html.
State: reviewable-draft, noncanonical. Local generation does not establish
remote availability. See local-package.validation.json for hashes and checks.

Claude and Grok were skipped with zero attempts under the existing waiver.
Codex performed source-grounded research and a separate frozen no-tools
self-audit. No independent external review is claimed. The local policy
projection preserves waiver authority, dates, active providers and review
rules, while summarizing historical failure reasons without product labels.

Nine URLs provided selected readable primary content through the web service.
Direct HTTP was unattempted under the owner-reported sandbox restriction.
No HTTP statuses or response hashes were measured. check_sources.py is copied
from WM-POL-017 with only the model ID changed, ready for the coordinator to
run outside the sandbox. A successful HTTP response alone does not close
source-version, substantive-support or rights review. The NIST access-control
publication was reviewed only through its landing-page abstract.

Holds: independent external review; source/version verification; corpus and
adoption-profile review; nested schemas, bindings and executable conformance.
No critical conflict remains. Candidate neighbor links do not amend the
registry. There was no registered legacy alias/specification or supplement.

Only this research run and its publication folder were written. Shared
STATE.json, LOG.md, status.csv, registry and supplements are reserved for the
coordinator. LOG-ROW.md contains one coordinator-ready table row. No git,
deployment or server operation was run. Branch verification was intentionally
not performed under the no-git instruction.

Validation used the bundled Python interpreter with the existing read-only
jsonschema dependency copy through PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
PYTHONDONTWRITEBYTECODE=1 and -B prevented shared Python cache writes.
No dependency was installed and no repository tool was modified.

The coordinator may run source checks and update shared bookkeeping. This run
stops at the locally validated package; no additional model was started.
''',encoding='utf-8')
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'publication_folder':str(PACKAGE),'holds':len(manifest['publication_holds'])},indent=2))
