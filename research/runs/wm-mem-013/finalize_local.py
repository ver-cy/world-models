"""Publish and verify only this local model package; no shared or remote writes."""
import csv
import hashlib
import html
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-mem-013-context-assembly'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate
from jsonschema import Draft202012Validator
from adjudicate_model_research import PLAN_SCHEMA

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def run_tool(name,*args):
    subprocess.run([sys.executable,'-B',str(ROOT/'tools'/name),*args],cwd=ROOT,check=True)

freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, 'Frozen evidence changed: '+name
plan=read(HERE/'synthesis-plan.json')
Draft202012Validator(PLAN_SCHEMA).validate(plan)
manifest=read(HERE/'adjudication-run.manifest.json')
assert manifest['input_sha256']==digest(HERE/'audit-evidence-pack.json')
assert manifest['output_sha256']==digest(HERE/'synthesis-plan.json')
assert manifest['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
result=read(HERE/'synthesis.result.json')
validation=validate(result,'WM-MEM-013')
assert validation['valid'], validation
write(HERE/'synthesis.validation.json',validation)
adjudication=read(HERE/'adjudication.json')
assert not adjudication['critical_conflicts'] and adjudication['status']=='reviewable-draft'
assert adjudication['input_sha256']['codex']==digest(HERE/'codex.result.json')
assert not adjudication['publishable']
# Project the historical waiver reason without historical model descriptors.
# This matches the frozen audit policy projection; mode and authority are intact.
policy=read(HERE/'audit-evidence-pack.json')['provider_policy']
adjudication['provider_policy']=policy
write(HERE/'provider-policy.json',policy)
write(HERE/'adjudication.json',adjudication)
run_tool('build_source_verification_queue.py','--model-id','WM-MEM-013')
queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f)
    fields=reader.fieldnames
    rows=list(reader)
for row in rows:
    row['live_status']='web-content-reviewed-direct-http-not-attempted'
    row['version_status']='immutable-pin-pending' if row['source_id'] in ('SRC-005','SRC-008') else 'selected-edition-observed-errata-review-pending'
    row['claim_support_status']='selected-concepts-reviewed-local-design-inferences-qualified'
    row['notes']='See source-review.md. No direct HTTP attempt or status measurement; coordinator checker pending. No executable conformance claim.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
run_tool('publish_model_research.py','--model-id','WM-MEM-013','--version','0.1.0')
# Normalize only publisher-generated display punctuation under the owner rule.
page=PACKAGE/'index.html'
page_text=page.read_text(encoding='utf-8')
for old,new in [(chr(0xb7),'-'),(chr(0x2026),'...'),(chr(0x2190),'&lt;-'),(chr(0x2013),'-'),(chr(0x2014),'-'),(chr(0x2018),"'"),(chr(0x2019),"'"),(chr(0x201c),'"'),(chr(0x201d),'"')]:
    page_text=page_text.replace(old,new)
page_text=page_text.replace('<strong>Published.</strong>','<strong>Local package generated.</strong>')
page.write_text(page_text,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
agents_text=agents.read_text(encoding='utf-8')
agents_text+='\n## Local package assurance\n\nGenerated locally as a noncanonical reviewable draft. No remote availability is\nclaimed. Codex is the sole active research provider; Claude and Grok were skipped\nwith zero attempts. The separate no-tools self-audit is not independent review.\n\nDirect HTTP checks were not attempted under the owner-reported sandbox restriction.\nEight sources supplied selected web-service content; origin statuses remain\nunmeasured. The coordinator checker is in the research run folder.\n\nPublication holds:\n\n'+'\n'.join('- '+h for h in adjudication['publication_holds'])+'\n'
agents.write_text(agents_text,encoding='utf-8')
spec_text=(PACKAGE/'spec.yaml').read_text(encoding='utf-8')
spec=json.loads(spec_text.split('\n',1)[1] if spec_text.startswith('#') else spec_text)
publication=read(PACKAGE/'publication.json')
checks={
    'research_schema_and_semantics':validation['valid'],
    'no_critical_conflicts':not adjudication['critical_conflicts'],
    'noncanonical_reviewable_draft':publication['review_state']=='reviewable-draft' and not publication['canonical_publishable'] and not spec['publication']['publishableCanonical'],
    'synthesis_digest_bound':publication['synthesis_sha256']==digest(HERE/'synthesis.result.json')==spec['publication']['synthesisSha256'],
    'statistics_match':publication['statistics']==validation['counts']==spec['statistics'],
    'model_structure_preserved':all(spec[k]==result[k] for k in ('model','sources','structure','functions','composition','coverage')),
    'service_layers_preserved':spec['serviceLayers']==result['service_layers'],
    'waiver_visible':publication['providers']==['codex'] and set(publication['waived_providers'])=={'claude','grok'} and 'Claude and Grok were skipped' in agents_text,
    'all_holds_visible':all(h in agents_text and h in html.unescape(page_text) and h in publication['publication_holds'] and h in spec['researchAdjudication']['publicationHolds'] for h in adjudication['publication_holds']),
    'all_questions_rendered':all(q['id'] in page_text and html.escape(q['text']) in page_text for b in result['structure']['bundles'] for l in b['layers'] for f in l['findings'] for q in f['questions']),
    'source_checker_matches_example':(HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-MEM-013'),
    'source_http_unmeasured':read(HERE/'source-http-checks.json')['attempt_count']==0 and all(s['http_status'] is None for s in read(HERE/'source-http-checks.json')['sources']),
    'frozen_inputs_intact':all(digest(HERE/n)==h for n,h in freeze['sha256'].items()),
    'required_artifacts_exist':all((PACKAGE/n).is_file() for n in ('spec.yaml','publication.json','AGENTS.md','index.html')),
}
prohibited_punctuation={chr(n) for n in (0x2010,0x2011,0x2012,0x2013,0x2014,0x2018,0x2019,0x201c,0x201d,0xab,0xbb)}
checks['plain_punctuation']=all(not (set(p.read_text(encoding='utf-8')) & prohibited_punctuation) for root in (HERE,PACKAGE) for p in root.iterdir() if p.is_file())
report=dict(model_id='WM-MEM-013',validated_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=all(checks.values()),critical_conflicts=adjudication['critical_conflicts'],counts=validation['counts'],checks=checks,package=str(PACKAGE.relative_to(ROOT)),package_sha256={n:digest(PACKAGE/n) for n in ('spec.yaml','publication.json','AGENTS.md','index.html')},limitations=['Structural and package-integrity checks only; no operational acceptance fixture, direct HTTP, remote availability or independent review claim.'])
write(HERE/'local-package.validation.json',report)
assert report['valid'],report
(HERE/'HANDOFF.md').write_text('''# WM-MEM-013 local publication handoff

Sequence 99 Context Assembly is complete through local package generation.
Validation is valid with zero critical conflicts: 8 primary sources, 6 bundles,
12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions.

Package: `publications/wm-mem-013-context-assembly/`, version 0.1.0.
Research assurance is reviewable-draft and noncanonical. The publication
lifecycle field is a packaging convention, not evidence of remote deployment.
See local-package.validation.json for structure, projection and digest checks.

The aggregate records source membership, order, transformations, budget basis
and capture limits for one intended invocation. Retrieval, memory, policy and
runtime masters remain external. No legacy alias, existing spec or matching
supplement was found. Registry parent inheritance was not silently ratified.

Claude and Grok were skipped with zero attempts under the existing waiver.
Codex performed source-grounded research and a separate frozen no-tools local
self-audit. The repository adjudication helpers and PLAN_SCHEMA were used;
the external-provider CLI was not invoked. Fifteen dispositions are recorded.

Holds: independent review; source/version and errata checks; adopting-profile
authority, retention and accounting review; executable schemas, adapters and
conformance fixtures. Five hold strings appear because synthesis adds its
standard waiver reminder to the four substantive audit holds.

Eight sources supplied selected web-service evidence. Direct HTTP was not
attempted under the owner-reported sandbox restriction: zero attempts, no
measured statuses, zero measured HTTP 200 responses. Run check_sources.py
outside the sandbox; HTTP success alone cannot close semantic or version holds.
The checker matches the completed example with only the model ID substituted.

Historical provider-model descriptors were omitted from local policy projections
to follow the content rule. The shared provider policy is unchanged and its
exact hash is in audit-freeze.json. Research-result bytes remained frozen.

Only this research run and publication folder were written. Shared checkpoints,
queue/status, registry and supplements are reserved for the coordinator.
No Git commands, server access, deployment or other model work were performed.
LOG-ROW.md is ready for the coordinator to append to the shared log.

Validation used the bundled Python interpreter with -B and the existing
read-only dependency directory through PYTHONPATH:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
No dependency installation or repository-tool modification was needed.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-21 | WM-MEM-013 local publication | complete | Sequence 99 Context Assembly packaged in publications/wm-mem-013-context-assembly/ as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, adjudication and synthesis completed; validation valid, zero critical conflicts. 8 primary sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized waiver. Invocation-bound aggregate preserves source lineage, ordering, qualified budget accounting and capture limits; memory, policy and runtime masters remain external. Eight sources supplied selected web-service evidence; direct HTTP unattempted under the owner-reported sandbox restriction, statuses unmeasured, coordinator checker prepared. Independent-review, source/version, adopting-profile and executable-conformance holds remain. Shared bookkeeping reserved for the coordinator; stopped after this model. |\n',encoding='utf-8')
print(json.dumps(report,indent=2))
