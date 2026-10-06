"""Verify and document only this model's local package."""
import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-rec-006-requirement'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
result=read(HERE/'synthesis.result.json')
validation=validate(result,'WM-REC-006')
assert validation==read(HERE/'synthesis.validation.json') and validation['valid']
adj=read(HERE/'adjudication.json')
assert not adj['critical_conflicts'] and adj['reviewable'] and not adj['publishable']
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['statistics']==validation['counts']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert all(h in spec['researchAdjudication']['publicationHolds'] for h in manifest['publication_holds'])
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-REC-006')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==checker

# Generated page punctuation is presentation-only; frozen research stays intact.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
agent_text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in agent_text:
    agent_text+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive research provider. Claude and Grok were skipped with zero attempts under\nthe owner-authorized waiver. The separate no-tools self-audit is not independent\nexternal review.\n\nIndependent-review, source/version, adoption-profile and executable-conformance\nholds remain. Authoritative Requirement Baseline allocation stays external and\nunresolved. Direct HTTP checks were not attempted under the reported sandbox\nrestriction; no HTTP status or body hash was measured. The coordinator checker\nis in the model run folder. See spec.yaml for complete publication holds.\n\nLocal package generation does not establish remote availability.\n'
    agents.write_text(agent_text,encoding='utf-8')
for file in PACKAGE.iterdir():
    if file.is_file():
        body=file.read_text(encoding='utf-8')
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',body),file
        assert body.isascii(),file
for hold in manifest['publication_holds']:
    import html
    assert html.escape(hold) in content, 'Hold absent from human card'

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Selected official text reviewed locally by Codex; see source-review.md. Direct HTTP not attempted under owner-reported sandbox restriction; no measured status. Exact release/current-version and adoption gates remain open.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)
report={'model_id':'WM-REC-006','queue_sequence':276,'checked_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'valid':True,'critical_conflicts':0,'counts':validation['counts'],'synthesis_sha256':digest(HERE/'synthesis.result.json'),'review_state':'reviewable-draft','canonical_publishable':False,'package_files':{p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},'checks':['Repository schema and semantic validation','Frozen audit evidence hashes unchanged','Local plan validated with repository adjudication schema','Package structure, service rules, counts and synthesis digest agree','All publication holds present in specification, manifest and human card','Provider waiver and limitations visible in AGENTS.md','Package ASCII punctuation','Coordinator checker matches reference except model ID'],'direct_http_attempts':0,'http_200_count':0,'http_note':'No direct HTTP status measured; owner-reported sandbox restriction'}
write(HERE/'local-package.validation.json',report)
(HERE/'HANDOFF.md').write_text('''# WM-REC-006 local publication handoff

Exactly sequence 276, Requirement, is complete through local package generation.
Validation is valid with zero critical conflicts. Counts: 8 sources from 5
organizations, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and
6 proposed local functions. Package: publications/wm-rec-006-requirement/.

The package contains spec.yaml, publication.json, AGENTS.md and the human card
index.html. It is a noncanonical reviewable draft. See local-package.validation.json
for projection, digest, punctuation and hold visibility checks.

Claude and Grok were skipped with zero attempts under the owner override and
existing single-provider waiver. Codex performed source-grounded research and a
separate frozen no-tools self-audit. The repository adjudication helpers and
PLAN_SCHEMA were used without invoking its external-provider CLI. Synthesis and
publication used the repository tools without modification.

The root is a governed requirement aggregate. Stable identity, immutable content
revisions, criteria and outgoing trace assertions are owned locally. Satisfaction
is scoped to exact criteria and subject configurations. Baseline authority and
master membership remain external pending allocation review. No legacy_alias
exists. Supplement claims were reviewed as untrusted leads, not evidence; see
source-review.md for reconciliation.

Holds: independent external review; source/version verification; qualified
adoption and authority profiles including external baseline allocation; nested
schemas, mapping fixtures and executable conformance. All are visible in the
package. The synthesizer adds its standard provider-waiver reminder as a fifth
hold entry, duplicating the independent-review category.

Direct HTTP checks were not attempted under the owner-reported sandbox block.
No response status or body hash was measured. Selected official source content
was reviewed through the browser. The coordinator can run check_sources.py
outside the sandbox; it is identical to the WM-POL-017 checker except for model
ID. A successful HTTP result does not prove source version or substantive claims.

No shared state, log, status, registry or supplement was edited. No Git command,
deployment, server operation or next-model work was performed. LOG-ROW.md holds
the one per-model row for coordinator integration.

Validation used the bundled Python interpreter and the existing read-only
jsonschema dependency copy through PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps.
PYTHONDONTWRITEBYTECODE=1 prevented tool imports from writing shared bytecode.
No dependency was installed and no repository tool was changed.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-REC-006 local publication | complete | Sequence 276 Requirement written to publications/wm-rec-006-requirement as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 8 sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the single-provider waiver. Stable requirement identity, immutable revisions, local criteria, outgoing revision-pinned traces and qualified satisfaction preserve external baseline, rule, task, test, evidence and decision masters. Independent-review, source/version, adoption-profile and executable-conformance holds remain. Direct HTTP not attempted under owner-reported sandbox restriction; no status measured, coordinator checker prepared. Shared bookkeeping deferred to the coordinator. |\n',encoding='utf-8')
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'publication_folder':str(PACKAGE),'hold_entries':len(manifest['publication_holds'])},indent=2))
