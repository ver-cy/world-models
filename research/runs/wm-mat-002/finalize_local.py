"""Verify the local model package and write only its run handoff and log row."""
import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-mat-002-engineered-material'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate

def read(path):
    text=path.read_text(encoding='utf-8')
    return json.loads(text.split('\n',1)[1] if text.startswith('#') else text)
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

result=read(HERE/'synthesis.result.json')
adjudication=read(HERE/'adjudication.json')
validation=validate(result,'WM-MAT-002')
assert validation['valid'] and not adjudication['critical_conflicts']
assert adjudication['status']=='reviewable-draft' and not adjudication['publishable']
for name in ('spec.yaml','publication.json','AGENTS.md','index.html'):
    assert (PACKAGE/name).is_file(),name

# Repository publisher emits decorative punctuation. Normalize this package only.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"'),('\u00ab','"'),('\u00bb','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
text+='\n## Local research assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider. Claude and Grok were skipped with zero attempts under the\nowner-authorized single-provider waiver. The separate frozen local no-tools\nself-audit is not independent external review.\n\nIndependent review, source/version verification, material-specific profile\nreview and executable conformance remain holds. Direct HTTP was not attempted\nunder the owner-reported sandbox restriction; no status or response hash was\nmeasured. Source evidence and limitations are in the linked research folder.\nLocal package generation does not establish remote availability.\n'
agents.write_text(text,encoding='utf-8')

spec=read(PACKAGE/'spec.yaml')
publication=read(PACKAGE/'publication.json')
expected=digest(HERE/'synthesis.result.json')
assert spec['publication']['synthesisSha256']==publication['synthesis_sha256']==expected
assert publication['review_state']=='reviewable-draft' and not publication['canonical_publishable']
assert publication['providers']==['codex'] and set(publication['waived_providers'])=={'claude','grok'}
assert spec['researchAdjudication']['publicationHolds']==publication['publication_holds']==adjudication['publication_holds']
assert spec['statistics']==publication['statistics']==validation['counts']
for key in ('model','sources','structure','functions','composition','coverage'):
    assert spec[key]==result[key],key
assert spec['serviceLayers']==result['service_layers']
for hold in adjudication['publication_holds']:
    import html
    assert html.escape(hold) in content
assert len(re.findall(r'class="finding"',content))==14
for b in result['structure']['bundles']:
    for l in b['layers']:
        for f in l['findings']:
            for q in f['questions']:
                assert html.escape(q['text']) in content
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-MAT-002')
freeze=read(HERE/'audit-freeze.json')
assert all(digest(HERE/n)==v for n,v in freeze['sha256'].items())

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as h:
    reader=csv.DictReader(h);fields=reader.fieldnames;rows=list(reader)
for row in rows:
    sid=row['source_id']
    row['live_status']='indexed-excerpt-only' if sid=='SRC-006' else 'browser-content-read'
    row['version_status']='unverified-current-applicability'
    row['claim_support_status']='codex-reviewed-limited-scope'
    row['notes']='Direct HTTP not attempted; status and body hash unmeasured. See source-review.md. '+('Full retrieval failed; official indexed excerpt only.' if sid=='SRC-006' else 'Browser retrieval does not establish full-text conformance, latest version or local HTTP status.')
with queue.open('w',encoding='utf-8',newline='') as h:
    writer=csv.DictWriter(h,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

(HERE/'HANDOFF.md').write_text('''# WM-MAT-002 local package handoff

Exactly queue sequence 317 is complete through local package generation.
Validation is valid with zero critical conflicts: 8 primary sources from
4 organizations, 7 bundles, 14 layers, 14 findings, 42 questions, 14 artifacts
and 6 proposed local functions. Review state is reviewable-draft, noncanonical.

Package: publications/wm-mat-002-engineered-material/.
Files include spec.yaml, publication.json, AGENTS.md and the human index.html.
See local-package.validation.json for projection, digest and hold checks.

The grade-definition entity boundary was reconciled with legacy M1 and the
2026-10-05 split ledger. The primary legacy card remains with WM-MAT-001.
The unreviewed supplement supplied leads only and was not changed. No relation
ledger rows exist for this model; optional proposed neighbor bindings remain
subject to implementation review.

Claude and Grok were skipped with zero attempts under the existing waiver.
Codex source-grounded research was followed by a separate frozen no-tools local
self-audit, schema-checked adjudication plan and repository synthesis. This
does not constitute independent external review.

Holds: independent review; live source/version and full-text verification;
material, legal, safety, environmental and application profiles; executable
instance schemas, acceptance fixtures and mappings. The synthesizer also adds
its mandatory codex-only review hold. All holds are visible in the package.

Seven admitted URLs returned readable browser content; ECHA was indexed-only.
Direct HTTP was not attempted under the owner-reported sandbox restriction:
zero measured responses, zero measured HTTP 200 responses, no body hashes.
This is not evidence that the sources are down. The coordinator can run
check_sources.py outside the sandbox; it matches WM-POL-017's checker with only
the model ID replaced. A 200 response does not verify claim support or currency.
The checker replaces source-http-checks.json; the prior assessment remains
preserved in audit-evidence-pack.json and its original freeze. Keep later checks
clearly distinguished from that frozen assessment.

Repository tools used: validate_model_research.py, compare_model_research.py,
adjudicate_model_research.py helpers and PLAN_SCHEMA (no external-provider CLI),
synthesize_model_research.py, build_source_verification_queue.py and
publish_model_research.py. The bundled interpreter lacked jsonschema, so the
same read-only dependency directory used by WM-POL-017 was supplied through
PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
PYTHONDONTWRITEBYTECODE=1 prevented imported repository helper cache writes.

Only this run directory and its publication folder were written. Shared state,
log, status, registry and supplement files were not edited. Git was never run.
No deployment, server, remote integration or subsequent model work was done.
LOG-ROW.md contains the coordinator-ready single Markdown row. No blocking
problem remains for local reviewable-draft packaging; the listed holds remain.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-MAT-002 local publication | complete | Sequence 317 Engineered Material written to publications/wm-mat-002-engineered-material as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 8 primary sources, 7 bundles, 14 layers, 14 findings, 42 questions, 14 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the single-provider waiver. Grade definition and revision, condition-qualified properties, evidence scope and bounded comparison preserve external substance, formulation, lot, specimen, test, observation and hazard masters. Independent review, source/version, material-profile and executable-conformance holds remain. Direct HTTP not attempted under the owner-reported sandbox restriction; statuses unmeasured and coordinator checker prepared. Shared bookkeeping deferred to the coordinator. |\n',encoding='utf-8')

bad=[]
for folder in (HERE,PACKAGE):
    for p in folder.iterdir():
        if p.is_file() and p.suffix in ('.json','.md','.html','.yaml','.csv','.py'):
            t=p.read_text(encoding='utf-8')
            if re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',t):
                bad.append(str(p))
assert not bad,bad
report=dict(model_id='WM-MAT-002',sequence=317,validated_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,review_state='reviewable-draft',canonical_publishable=False,counts=validation['counts'],publication_folder='publications/wm-mat-002-engineered-material',synthesis_sha256=expected,checks={'research_schema_and_semantics':True,'frozen_audit_integrity':True,'projection_matches_synthesis':True,'provider_waiver_visible':True,'holds_in_manifest_spec_and_page':True,'all_findings_and_questions_in_human_card':True,'plain_punctuation':True,'checker_matches_example_except_model_id':True},http_status='unmeasured-not-attempted',publication_holds_count=len(adjudication['publication_holds']),artifacts_sha256={n:digest(PACKAGE/n) for n in ('spec.yaml','publication.json','AGENTS.md','index.html')})
write(HERE/'local-package.validation.json',report)
print(json.dumps(report,indent=2))
