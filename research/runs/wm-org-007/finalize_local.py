"""Verify and finalize only the WM-ORG-007 local run and publication package."""
import csv
import hashlib
import html
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-org-007-mandate-charter'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# The repository renderer supplies typographic display punctuation. Normalize
# only the generated human page; do not change frozen research evidence.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
text+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider. Claude and Grok were skipped with zero attempts under the\nowner-authorized waiver; the separate local no-tools audit is not independent\nexternal review. Independent review, source/version verification, qualified\nlegal and adoption profiles, and executable conformance remain holds.\n\nDirect HTTP was not attempted under the owner-reported sandbox block. No HTTP\nstatus was measured. Source content review is documented in the run source\nreview; one legal source had indexed evidence only. The package lifecycle label\n`published` denotes this generated distribution, not remote availability.\n'
agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='No direct HTTP attempt under owner-reported sandbox restriction; coordinator checker prepared. Codex selected-claim assessment only; see source-review.md. '+('Official indexed excerpts only; full section, exceptions and consolidated version unresolved.' if row['source_id']=='SRC-004' else 'Browser content available for selected-section review; current version and applicability remain unverified.')
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
synthesis_digest=digest(HERE/'synthesis.result.json')
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-ORG-007'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==synthesis_digest
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert manifest['statistics']==validation['counts']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert not manifest['runtime_requires']
for hold in manifest['publication_holds']:
    assert hold in spec['researchAdjudication']['publicationHolds']
    assert hold in html.unescape(content)
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, 'Frozen input changed: '+name
assert digest(ROOT/'tools/adjudicate_model_research.py')==freeze['adjudication_tool_sha256']
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
reference_checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-ORG-007')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==reference_checker
context=read(HERE/'registry-context.json')
assert digest(ROOT/context['legacy_input'])==context['legacy_sha256']
assert digest(ROOT/context['supplement_input'])==context['supplement_sha256']
for file in PACKAGE.iterdir():
    text=file.read_text(encoding='utf-8')
    assert text.isascii(), file
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),file

report={'model_id':'WM-ORG-007','sequence':255,'checked_at':NOW,'valid':True,'critical_conflicts':0,'counts':validation['counts'],'synthesis_sha256':synthesis_digest,'package_files':{file.name:digest(file) for file in PACKAGE.iterdir()},'checks':['Repository schema and semantic validation','Frozen evidence and audit plan hashes','Package identity, counts and synthesis digest','Structure, service, function and composition equality','Noncanonical review state and visible holds in spec, manifest and human page','ASCII package punctuation','Coordinator checker matches reference except model ID','Legacy and unreviewed supplement read-only input hashes unchanged'],'http_attempt_count':0,'http_200_count':0,'source_limitation':'Direct HTTP not attempted under owner-reported sandbox restriction; one source indexed only.','scope':'Only this model run and package; no shared bookkeeping, Git or deployment.'}
write(HERE/'local-package.validation.json',report)

(HERE/'HANDOFF.md').write_text('''# WM-ORG-007 local publication handoff

Sequence 255 only is complete through local package generation. Repository
schema and semantic validation is valid with zero critical conflicts. Counts:
9 sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and
6 proposed local functions. See local-package.validation.json for package checks.

Package: publications/wm-org-007-mandate-charter/ with spec.yaml,
publication.json, AGENTS.md and index.html. Review state is reviewable-draft,
noncanonical. The generated lifecycle label does not claim deployment.

Claude and Grok were skipped with zero attempts under the owner override and
existing waiver. Source-grounded Codex research, frozen local no-tools
self-audit, PLAN_SCHEMA validation, adjudication and synthesis are complete.
The audit is not independent external review.

The root is one instrument across revisions and copies. Legacy O4 and its
unreviewed supplement were reconciled as inputs, not inherited as authority.
No relation-ledger rows involve this root; proposed bindings remain optional
and require version pinning. Internal power limits do not generate categorical
third-party legal-effect decisions. No runtime operations are implemented.

Holds: independent review; source/version verification; qualified legal and
adoption profiles; nested schemas, mappings and executable conformance.
Eight sources had browser content available for selected-section review.
Companies Act section 40 had official indexed evidence only; full retrieval
failed. Direct HTTP was not attempted under the owner-reported sandbox block:
zero attempts, zero measured HTTP 200 responses. The coordinator should run
check_sources.py outside the sandbox and continue claim/version checks;
successful HTTP alone cannot close these holds.

Only research/runs/wm-org-007/ and publications/wm-org-007-mandate-charter/ were
written. No Git command, deployment, server action or shared-state update was
performed. LOG-ROW.md is ready for coordinator integration; no subsequent model
was started. The coordinator owns status, registry, checkpoint and commit work.

Validation used the bundled Python interpreter and the existing read-only
dependency copy through PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
PYTHONDONTWRITEBYTECODE=1 prevented import cache writes outside this run.
No repository tool or dependency was installed or edited.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-ORG-007 local publication | complete | Sequence 255 Mandate / Charter packaged at publications/wm-org-007-mandate-charter as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, adjudication and synthesis completed; validation valid, zero critical conflicts. 9 sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized waiver. Legacy O4 and unreviewed supplement reconciled; instrument identity, evidence-qualified powers, amendment, continuity and oversight preserve external masters. Direct HTTP not attempted under owner-reported sandbox restriction; zero measured HTTP 200 responses and coordinator checker prepared. Independent-review, source/version, qualified-profile and executable-conformance holds remain. Shared bookkeeping deferred to coordinator; stopped after this model. |\n',encoding='utf-8')
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'package':str(PACKAGE)}))
