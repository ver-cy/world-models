"""Verify and annotate only the authorized local research and package folders."""
import csv
import hashlib
import json
import re
import sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-knw-001-model-ontology'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate
def read(p): return json.loads(p.read_text(encoding='utf-8'))
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,v): p.write_text(json.dumps(v,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

result=read(HERE/'synthesis.result.json')
adjudication=read(HERE/'adjudication.json')
report=validate(result,'WM-KNW-001')
assert report['valid'] and not adjudication['critical_conflicts']
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]: content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider. Claude and Grok were skipped under the owner waiver; the\nseparate no-tools self-audit is not independent external review. Local package\ngeneration does not establish remote availability.\n\nPublication holds:\n\n'+'\n'.join('- '+h for h in adjudication['publication_holds'])+'\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='codex-selected-sections-reviewed'
    row['notes']='Browser text retrieved and selected sections reviewed; see source-review.md. No direct HTTP attempt under owner-reported sandbox restriction. Current edition/errata, applicability and independent review remain open.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

publication=read(PACKAGE/'publication.json')
spec_text=(PACKAGE/'spec.yaml').read_text(encoding='utf-8')
spec=json.loads('\n'.join(line for line in spec_text.splitlines() if not line.startswith('#')))
checks={
 'synthesis_schema_and_semantics':report['valid'],
 'no_critical_conflicts':not adjudication['critical_conflicts'],
 'publication_digest_matches':publication['synthesis_sha256']==digest(HERE/'synthesis.result.json'),
 'spec_digest_matches':spec['publication']['synthesisSha256']==publication['synthesis_sha256'],
 'reviewable_noncanonical':publication['review_state']=='reviewable-draft' and publication['canonical_publishable'] is False,
 'provider_waiver_visible':publication['providers']==['codex'] and set(publication['waived_providers'])=={'claude','grok'},
 'holds_consistent':publication['publication_holds']==adjudication['publication_holds']==spec['researchAdjudication']['publicationHolds'],
 'counts_consistent':publication['statistics']==report['counts']==spec['statistics'],
 'spec_content_matches':all(spec[k]==result[k] for k in ['model','sources','structure','functions','composition','coverage']) and spec['serviceLayers']==result['service_layers'],
 'human_card_holds_visible':all(h in content for h in ['Independent external review','Live source and version verification','Proposed functions are unimplemented']),
 'agents_holds_visible':all(h in agents.read_text(encoding='utf-8') for h in adjudication['publication_holds']),
 'checker_matches_example':(HERE/'check_sources.py').read_bytes()==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_bytes().replace(b'WM-POL-017',b'WM-KNW-001'),
}
freeze=read(HERE/'audit-freeze.json')
checks['frozen_evidence_unchanged']=all(digest(HERE/n)==h for n,h in freeze['sha256'].items())
audit=read(HERE/'adjudication-run.manifest.json')
checks['audit_plan_bound']=audit['output_sha256']==digest(HERE/'synthesis-plan.json') and audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
bad=[]
for folder in [HERE,PACKAGE]:
    for p in folder.rglob('*'):
        if not p.is_file() or p.suffix not in {'.json','.md','.yaml','.csv','.html','.py'}: continue
        s=p.read_text(encoding='utf-8')
        if re.search('[\u2010-\u2015\u2018\u2019\u201c\u201d\u00ab\u00bb]',s): bad.append(str(p.relative_to(ROOT)))
checks['content_punctuation']=not bad
local=dict(model_id='WM-KNW-001',valid=all(checks.values()),checks=checks,counts=report['counts'],critical_conflicts=adjudication['critical_conflicts'],punctuation_failures=bad,package='publications/wm-knw-001-model-ontology',direct_http_attempt_count=0,http_200_count=0)
write(HERE/'local-package.validation.json',local)
assert local['valid'],json.dumps(local,indent=2)
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-KNW-001 local publication | complete | Sequence 250 Model / Ontology packaged at publications/wm-knw-001-model-ontology as a noncanonical reviewable draft. Validation valid; zero critical conflicts. 8 primary sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Codex source-grounded research and separate frozen no-tools self-audit completed; Claude and Grok skipped with zero attempts under the owner waiver. N6 legacy boundary and specification-artifact split reconciled; content fingerprints remain distinct from semantic equivalence. Independent-review, source/version, adopter-policy and executable-conformance holds remain. Direct HTTP unattempted in the restricted sandbox; coordinator checker supplied. Shared batch bookkeeping remains with the coordinator. |\n',encoding='utf-8')
(HERE/'HANDOFF.md').write_text('''# WM-KNW-001 local publication handoff

Sequence 250 only is complete through local package generation.
Validation is valid with zero critical conflicts: 8 primary sources from
3 organizations, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts
and 6 proposed local functions. See local-package.validation.json.

Package: `publications/wm-knw-001-model-ontology/`.
Research state: reviewable-draft, noncanonical. Publication lifecycle metadata
describes the generated distribution only, not a deployment or remote check.

Claude and Grok were skipped with zero attempts under the owner waiver.
The local no-tools audit was a separate phase after evidence freeze; its plan
was validated using the repository adjudication schema and helpers, without
invoking the external-provider CLI. Synthesis and publication used repository
tools without modifying them.

The N6 legacy specification and unreviewed supplement were reconciled, not
adopted as authority. The semantic asset remains separate from WM-REC-005's
standard/specification artifact. Hashes do not certify semantic equivalence.

Independent external review, source/version and errata verification, adopting
policies and executable conformance remain holds. All 8 admitted URLs supplied
browser text for selected-section review. Direct HTTP checks were not attempted
under the owner-reported block: zero measured HTTP 200 responses. Run
`check_sources.py` outside the sandbox and reconcile its output with the source
queue; HTTP success alone does not close claim, version or applicability review.

Only this research folder and the package folder were written. Shared state,
log, status, registry and supplements are reserved for the coordinator. No git
command, deployment, server access or external provider attempt was made.
LOG-ROW.md contains the single row for coordinator integration.

Validation used the bundled Python interpreter with -B to prevent bytecode
writes, and the existing read-only dependency copy through PYTHONPATH:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
No dependency installation or shared tool edit was needed. No blocking problem
remains for local review; promotion remains gated by the visible holds.
''',encoding='utf-8')
print(json.dumps(local,indent=2))
