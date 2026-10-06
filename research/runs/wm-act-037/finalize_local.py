"""Normalize and verify this model package; never update shared bookkeeping."""
import csv
import hashlib
import json
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-act-037-survey-administration'
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"'),('\u00ab','"'),('\u00bb','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis package was generated locally as a noncanonical reviewable draft. Codex\nis the sole active provider; Claude and Grok were skipped with zero attempts\nunder the owner-authorized waiver. The separate local no-tools self-audit is\nnot independent external review.\n\nIndependent review, source/version checks, adopting profiles and executable\nconformance remain holds. Direct HTTP was not attempted in the restricted\nsandbox; HTTP statuses and response hashes are unmeasured. See spec.yaml for\nall holds. Local package generation does not establish remote availability.\n'
    agents.write_text(text,encoding='utf-8')
queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unmeasured-direct-http'
    row['version_status']='pending-independent-verification'
    row['claim_support_status']='selected-concepts-reviewed-by-codex'
    row['notes']='Browser access and selected support recorded in source-review.md. No direct HTTP attempted under owner-reported sandbox restriction. Coordinator checker prepared. Full formula and code-table review deferred.' if row['source_id']=='SRC-005' else 'Browser access and selected support recorded in source-review.md. No direct HTTP attempted under owner-reported sandbox restriction. Coordinator checker prepared. Applicability and currentness remain open.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['provider_mode']=='single-provider-waiver' and manifest['providers']==['codex']
assert manifest['waived_providers']==['claude','grok']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
for key in ['model','sources','structure','functions','composition','coverage']:
    assert spec[key]==result[key], key
assert spec['serviceLayers']==result['service_layers']
assert manifest['statistics']==validation['counts']
for name,expected in read(HERE/'audit-freeze.json')['sha256'].items():
    assert digest(HERE/name)==expected, name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-ACT-037')
input_context=read(HERE/'input-context.json')
assert input_context['supplement_sha256']==digest(ROOT/'card-supplements/wm-act-037-survey-administration.json')
assert all(p['attempt_count']==0 and p['status']=='skipped' for p in read(HERE/'provider-attempts.json')['providers'])
for file in [*HERE.glob('*'),*PACKAGE.glob('*')]:
    if file.is_file() and file.suffix in ['.md','.json','.yaml','.html','.csv','.py']:
        data=file.read_text(encoding='utf-8')
        assert not any(c in data for c in '\u2013\u2014\u2018\u2019\u201c\u201d\u00ab\u00bb'), str(file)
report=dict(model_id='WM-ACT-037',valid=True,critical_conflicts=0,review_state='reviewable-draft',canonical=False,counts=validation['counts'],checks=['Schema and semantic validation passed','Publication and synthesis content and digests agree','Frozen audit evidence and plan/memo digests agree','Provider waiver and publication holds visible','Coordinator source checker matches example apart from model ID','Supplement unchanged','Plain punctuation gate passed'],http_checks='not attempted; unmeasured',files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()})
(HERE/'local-package.validation.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
(HERE/'HANDOFF.md').write_text('''# WM-ACT-037 local publication handoff

Queue sequence 284, Survey Administration, is complete through local package
generation. Validation is valid with zero critical conflicts: 8 sources,
7 bundles, 14 layers, 14 findings, 42 questions, 14 artifacts and 6 proposed
local functions. See local-package.validation.json for package integrity checks.

Package: publications/wm-act-037-survey-administration/.
Research assurance: reviewable-draft, noncanonical. The publication lifecycle
label does not establish deployment or remote availability.

Claude and Grok were skipped with zero attempts under the owner override and
existing single-provider waiver. A separately frozen Codex no-tools self-audit
was completed, serialized and validated against the adjudication plan schema.
The Claude-launching CLI was not called. No independent external review is claimed.

Eight primary pages were accessible through browsing for selected review.
Direct HTTP checks were not attempted under the owner-reported sandbox block:
statuses and response hashes are unmeasured, not observed failures. The checker
is identical to WM-POL-017 except for its model ID. The coordinator can run:

    python research/runs/wm-act-037/check_sources.py

Source/version verification, independent review, adopting legal/methodological
profiles and executable conformance remain holds. Full disposition tables and
rate formulas were not reviewed. The functions and candidate field groups are
proposals, not a deployed calculator or nested instance-validation schema.

The root is a persistent administration record, with separately keyed waves,
cases and response evidence. WM-DAT-009 is a candidate instrument reference,
not questionnaire inheritance. No legacy alias exists. The unreviewed card
supplement was treated as a lead and its unchanged digest is verified.

Only this run and its publication folder were written. Shared checkpoint,
registry, status and log integration belongs to the coordinator; LOG-ROW.md
contains the proposed row. No git command, deployment or server action was run.

Repository validation, comparison, synthesis, source-queue and publication tools
were used unchanged. Python ran with PYTHONDONTWRITEBYTECODE=1 and the existing
read-only dependency directory supplied through PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps

No additional model was started. No blocking problem remains for this local
reviewable-draft handoff; open research holds must remain visible.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-ACT-037 local publication | complete | Sequence 284 Survey Administration written to publications/wm-act-037-survey-administration as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 8 sources, 7 bundles, 14 layers, 14 findings, 42 questions, 14 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Persistent administration identity, separate questionnaire references, explicit eligibility and denominators, response lineage and controlled handoff preserve external master ownership. Independent review, source/version checks, adopting profiles and executable conformance remain holds. Direct HTTP not attempted under the owner-reported sandbox restriction; statuses unmeasured and coordinator checker prepared. Shared bookkeeping deferred to the coordinator. |\n',encoding='utf-8')
print(json.dumps(report,indent=2))
