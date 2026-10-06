"""Verify and document only WM-POL-002 local publication. No shared writes."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-pol-002-lawmaking-process'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,data):
    (HERE/name).write_text(json.dumps(data,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in content:
    content+='\n## Local package assurance\n\nThis is a locally generated noncanonical reviewable draft. Codex is the sole\nresearch provider; Claude and Grok were skipped with zero attempts under the\nowner-authorized waiver. The separate local no-tools self-audit is not\nindependent external review.\n\nIndependent review, source/version verification, jurisdiction-specific legal\nreview and executable conformance remain holds. Direct HTTP was not attempted\nunder the owner-reported sandbox block: all statuses are unmeasured. Browser\ntext review is documented in the run source-review.md. The coordinator can run\ncheck_sources.py outside the sandbox. Local package generation does not establish\nremote availability. See spec.yaml for complete holds.\n'
    agents.write_text(content,encoding='utf-8')
queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-text-reviewed-by-codex'
    row['notes']='Selected official browser text supports the bounded distinctions in source-review.md. Not independent review or a current-law certification. Direct HTTP not attempted under owner-reported sandbox restriction; status and byte integrity unmeasured. Coordinator checker prepared.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)
result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert not audit['independent_external_review'] and audit['tools_enabled']==[]
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']=='WM-POL-002' and manifest['slug']=='wm-pol-002-lawmaking-process'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['statistics']==validation['counts']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert spec['researchAdjudication']['publicationHolds']==manifest['publication_holds']
assert all(h in page.read_text(encoding='utf-8') for h in manifest['publication_holds'])
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-POL-002')
for p in PACKAGE.iterdir():
    if p.is_file():
        text=p.read_text(encoding='utf-8')
        assert text.isascii(),p.name
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),p.name
for f in [HERE/'codex.result.json',HERE/'synthesis.result.json']:
    text=f.read_text(encoding='utf-8')
    assert text.isascii()
report=dict(model_id='WM-POL-002',checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository schema and semantic validation','Frozen audit input and output digests','Publication identity, statistics and synthesis digest','Exact structure, service, function and composition projections','Visible noncanonical review state and holds in all package formats','ASCII package punctuation','Coordinator checker matches example except model ID'],direct_http_attempt_count=0,http_200_count=0,http_status='unmeasured',shared_files_written=False)
write('local-package.validation.json',report)
handoff='''# WM-POL-002 local publication handoff

Exactly one model, sequence 263, is complete through local publication.
Package: publications/wm-pol-002-lawmaking-process/.
Research and package validation are valid with zero critical conflicts.
Counts: 10 primary sources from 5 organizations, 7 bundles, 14 layers,
14 findings, 56 questions, 14 artifacts and 6 proposed local functions.
Review state: reviewable-draft, noncanonical.

Claude and Grok were skipped with zero attempts under the existing owner waiver.
Codex completed source-grounded research and a separate frozen no-tools local
self-audit. The repository adjudication PLAN_SCHEMA and helpers were used;
the external-provider CLI was not invoked. No independent review is claimed.

The process pattern separates profile and execution identities. It reconciles
the legacy A10 record and unreviewed supplement, with no inherited conformance
claim. Non-roll-call votes, conditional stages, continuation, formal text
agreement, alternative enactment routes and partial commencement remain explicit.
The registered relation ledger has no WM-POL-002 edges; neighbor bindings are
optional candidates. No registry or supplement was edited.

Holds: independent review; source/version verification; qualified legal profiles;
and executable schemas, authority bindings and conformance. Ten official sources
were inspected through selected browser text. Direct HTTP was not attempted under
the owner-reported sandbox restriction, so all statuses are unmeasured and there
are zero measured HTTP 200 responses. Run check_sources.py outside the sandbox;
its logic matches wm-pol-017 except for the model ID. HTTP success alone must not
close current-law, claim-support, licensing or version holds. See source-review.md
and source-verification.csv. The ELI and legislation.gov.uk leads were excluded;
the ELI failure diagnosis is qualified in the audit memo.

Only this model's run and publication directories were written. Shared queue,
state, log, registry and card-supplement integration belong to the coordinator.
LOG-ROW.md contains the proposed log row. No git command, external-provider pass,
deployment, server action or next-model work was performed.

Validation used the bundled Python interpreter with -B to prevent shared bytecode
writes and the existing read-only jsonschema dependency copy via PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps.
No dependency was installed and no repository tool was modified.
'''
(HERE/'HANDOFF.md').write_text(handoff,encoding='utf-8')
log='| 2026-10-06 | WM-POL-002 local publication | complete | Sequence 263 Lawmaking Process written to publications/wm-pol-002-lawmaking-process as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, adjudication and synthesis completed; validation valid, zero critical conflicts. 10 primary sources from 5 organizations, 7 bundles, 14 layers, 14 findings, 56 questions, 14 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Profile and execution identity remain separate; text authority, non-roll-call decisions, formal concurrence, conditional stages, enactment and scoped commencement are preserved. Legacy A10 and its unreviewed supplement reconciled without inheriting conformance or cardinality claims. Independent-review, source/version, legal-profile and executable-conformance holds remain. Direct HTTP not attempted under owner-reported sandbox restriction; all statuses unmeasured, with coordinator checker prepared. Shared-file integration deferred to the coordinator. |\n'
(HERE/'LOG-ROW.md').write_text(log,encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],publication=str(PACKAGE),holds=len(manifest['publication_holds'])),indent=2))
