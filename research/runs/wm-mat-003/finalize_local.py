"""Verify only this model's local package and write coordinator handoff files."""
import csv
import hashlib
import json
import re
import sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-mat-003-mixture-formulation'
sys.dont_write_bytecode=True
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
result=read(HERE/'synthesis.result.json')
adjudication=read(HERE/'adjudication.json')
validation=validate(result,'WM-MAT-003')
assert validation['valid'] and not adjudication['critical_conflicts']
for name,digest in read(HERE/'audit-freeze.json')['sha256'].items():
    assert sha(HERE/name)==digest
page=PACKAGE/'index.html'
text=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"'),('\u00ab','"'),('\u00bb','"')]:
    text=text.replace(old,new)
page.write_text(text,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis package was generated locally as a noncanonical reviewable draft. Codex\nis the sole active provider. Claude and Grok were skipped with zero attempts\nunder the owner-authorized waiver. The separate local no-tools self-audit is\nnot independent external review.\n\nIndependent review, source/version verification, specialist adoption profiles\nand executable conformance remain holds. Seven sources were reviewed only\nthrough official indexed excerpts; two complete documents were retrieved with\nselected passages reviewed. Direct HTTP was not attempted under the reported\nsandbox restriction, and no response status was measured. The coordinator\nchecker is prepared in the research run. Local package generation does not\nestablish remote availability. See spec.yaml for all holds.\n'
    agents.write_text(text,encoding='utf-8')
queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Direct HTTP not attempted under owner-reported restriction; no measured status. '+('Official full document retrieved, selected passages reviewed.' if row['source_id'] in ('SRC-007','SRC-008') else 'Official indexed excerpt only; full source content unverified.')+' Codex review only; see source-review.md. Current version and independent claim-support gates remain open.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)
manifest=read(PACKAGE/'publication.json')
spec_text=(PACKAGE/'spec.yaml').read_text(encoding='utf-8')
spec=json.loads(spec_text.split('\n',1)[1] if spec_text.startswith('#') else spec_text)
assert manifest['synthesis_sha256']==sha(HERE/'synthesis.result.json')==spec['publication']['synthesisSha256']
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['publication_holds']==adjudication['publication_holds']==spec['researchAdjudication']['publicationHolds']
assert manifest['statistics']==validation['counts']==spec['statistics']
assert spec['structure']==result['structure'] and spec['functions']==result['functions']
assert (ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-MAT-003')==(HERE/'check_sources.py').read_text(encoding='utf-8')
for path in [*HERE.glob('*'),*PACKAGE.glob('*')]:
    if path.is_file() and path.suffix in ('.md','.json','.yaml','.html','.csv','.py'):
        text=path.read_text(encoding='utf-8')
        assert not re.search('[\u2010-\u2015\u2018\u2019\u201c\u201d\u00ab\u00bb]',text), 'Disallowed punctuation: '+str(path)
write('local-package.validation.json',dict(model_id='WM-MAT-003',valid=True,validation=validation,critical_conflicts=[],frozen_evidence_intact=True,publication_digest_matches=True,provider_and_hold_parity=True,checker_matches_reference_except_model_id=True,punctuation_valid=True,publication_folder='publications/wm-mat-003-mixture-formulation',source_access=dict(full_documents_retrieved_selected_passages_reviewed=2,official_excerpt_only=7,direct_http_attempted=False,measured_response_count=0),scope='Only this run and publication directory were written. No git command, shared update or remote operation was performed.'))
handoff='''# WM-MAT-003 local publication handoff

Queue sequence 318 is complete through local package generation. Validation is
valid with zero critical conflicts. Counts: 9 primary sources from 5 organizations,
7 bundles, 14 layers, 14 findings, 42 questions, 14 artifacts and 6 proposed local
functions. Package: `publications/wm-mat-003-mixture-formulation/`.

Research assurance is `reviewable-draft`, noncanonical. Claude and Grok were
skipped with zero attempts under the existing single-provider waiver. Codex
completed source-grounded research and a separate frozen no-tools self-audit.
The local adjudication used the repository PLAN_SCHEMA and helpers without
invoking the Claude-launching adjudication CLI. Repository validation,
comparison, synthesis, source-queue and publication tools were used unchanged.

The root is a governed formulation definition with immutable revisions.
Substance, batch, sample, test, observation, hazard and manufacturing masters
remain separate. There is no registered legacy alias or ledger relation.
The unreviewed supplement was read only and its claims were qualified against
admitted evidence; no inherited parent relation was assumed.

Holds remain for independent external review, source/version verification,
qualified adoption profiles and executable conformance. Seven admitted sources
were reviewed through official indexed excerpts only. Two complete documents
were retrieved with selected passages reviewed. Direct HTTP was not attempted
under the owner-reported sandbox restriction; zero response statuses were
measured. `check_sources.py` is the wm-pol-017 checker with only model ID changed.
The coordinator can run it outside the sandbox and must separately review full
source content, version pins and applicability; HTTP success alone closes none
of those substantive gates.

`local-package.validation.json` records final parity and integrity checks.
`LOG-ROW.md` contains the proposed shared-log row. Shared bookkeeping and any
later integration are reserved for the coordinator. No shared file, registry,
supplement or other model was edited. No git command or remote operation ran.
There is no blocking local package problem; the documented holds remain open.

Validation used the bundled Python interpreter with the existing read-only
jsonschema dependency copy through PYTHONPATH:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
Python used `-B` to avoid bytecode writes outside this run. No dependency was installed.
'''
(HERE/'HANDOFF.md').write_text(handoff,encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-MAT-003 local publication | complete | Sequence 318 Mixture / Formulation packaged at publications/wm-mat-003-mixture-formulation as a noncanonical reviewable draft. Validation valid; zero critical conflicts. 9 primary sources, 7 bundles, 14 layers, 14 findings, 42 questions, 14 artifacts and 6 proposed local functions. Codex source-grounded research and separate frozen no-tools self-audit completed; Claude and Grok skipped with zero attempts under the owner-authorized waiver. Governed definition and immutable revisions preserve separate substance, batch, sample, test, observation and hazard masters. Independent-review, source/version, adoption-profile and executable-conformance holds remain. Seven official excerpt-only sources and two retrieved full documents with selected passages reviewed. Direct HTTP unattempted under the owner-reported sandbox restriction; no measured response status, coordinator checker prepared. Shared bookkeeping reserved for the coordinator. |\n',encoding='utf-8')
print(json.dumps(read(HERE/'local-package.validation.json'),indent=2))
