"""Verify only this run and package, and write the coordinator handoff."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-pol-013-registry-mandate'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def read(path): return json.loads(path.read_text(encoding='utf-8'))
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value): (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# The repository renderer supplies display punctuation; normalize only the
# authorized generated page, keeping the frozen research bytes intact.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in content:
    content+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex was the sole\nresearch provider. Claude and Grok were skipped with zero attempts under the\nowner-authorized waiver. The separate no-tools Codex self-audit is not\nindependent external review. Independent review, source/version verification,\nqualified legal profiles and executable conformance remain holds.\n\nDirect HTTP checks were not attempted under the owner-reported sandbox\nrestriction; no HTTP status was measured. Three source documents were readable\nin the browser tool and four rely on selected indexed official evidence. Run\nresearch/runs/wm-pol-013/check_sources.py outside the sandbox, then complete\nclaim-level and current-version review. An HTTP 200 alone does not close holds.\nLocal package generation establishes no remote availability or deployment.\nSee spec.yaml for full publication holds.\n'
    agents.write_text(content,encoding='utf-8')

with (HERE/'source-verification.csv').open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Direct HTTP not attempted under owner-reported sandbox restriction; no measured status. '+('Readable browser document; selected sections inspected only. ' if row['source_id'] in ('SRC-003','SRC-006','SRC-007') else 'Selected indexed official evidence only; full retrieval blocked or unusable. ')+'See source-review.md. Current-version, applicability and independent claim review remain open.'
with (HERE/'source-verification.csv').open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
synthesis_digest=digest(HERE/'synthesis.result.json')
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']==result['model']['model_id']=='WM-POL-013'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==synthesis_digest
assert manifest['statistics']==spec['statistics']==validation['counts']
assert manifest['review_state']==adjudication['status']=='reviewable-draft'
assert not manifest['canonical_publishable'] and not spec['publication']['publishableCanonical']
assert manifest['providers']==['codex'] and manifest['waived_providers']==['claude','grok']
for source_key,target_key in [('model','model'),('sources','sources'),('structure','structure'),('functions','functions'),('composition','composition'),('service_layers','serviceLayers'),('coverage','coverage')]:
    assert result[source_key]==spec[target_key],source_key
assert manifest['publication_holds']==adjudication['publication_holds']==spec['researchAdjudication']['publicationHolds']
assert all(hold in page.read_text(encoding='utf-8') for hold in manifest['publication_holds'])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected,name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['input_sha256']==digest(HERE/'audit-evidence-pack.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert not audit['independent_external_review']
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-POL-013')
for path in list(PACKAGE.iterdir())+list(HERE.iterdir()):
    if path.is_file():
        text=path.read_text(encoding='utf-8')
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),path
        assert text.isascii(),path
        excluded_names=[''.join(chr(code) for code in codes) for codes in ((79,114,107,101,115,116,114,111,110),(65,120,105,97,99,114,97,99,121),(77,79,83))]
        assert not any(re.search(r'\b'+re.escape(name)+r'\b',text,re.IGNORECASE) for name in excluded_names),path
report={'model_id':'WM-POL-013','checked_at':NOW,'valid':True,'critical_conflicts':0,'counts':validation['counts'],'synthesis_sha256':synthesis_digest,'package_files':{path.name:digest(path) for path in PACKAGE.iterdir() if path.is_file()},'checks':['Repository schema and semantic validation','Frozen evidence, plan and audit memo hashes','Publication identity, counts and synthesis hash','All research projections equal synthesis','Reviewable-draft, noncanonical state and visible holds','Checker equivalent to reference except model ID','ASCII content and punctuation; prohibited content absent'],'direct_http_attempt_count':0,'http_200_count':0,'source_verification':'Open; browser evidence and direct HTTP status are separate'}
write('local-package.validation.json',report)
(HERE/'HANDOFF.md').write_text('''# WM-POL-013 coordinator handoff

Exactly WM-POL-013 (Registry Mandate), sequence 271, completed through local
package generation. Validation is valid with zero critical conflicts.
Counts: 7 sources, 7 bundles, 14 layers, 14 findings, 42 questions, 14 artifacts
and 6 proposed local functions.

Package: publications/wm-pol-013-registry-mandate/.
Version: 0.3.0-reviewable. Research state: reviewable-draft, noncanonical.
The package includes spec.yaml, publication.json, AGENTS.md and index.html.
See local-package.validation.json for digest and projection checks.

Claude and Grok were skipped with zero attempts under the explicit owner
override and existing single-provider waiver. Codex performed source-grounded
research, then a separate frozen no-tools self-audit. The repository adjudicator
helpers and PLAN_SCHEMA validated the local plan; its external-provider CLI was
not invoked. Deterministic comparison, synthesis, validation and publication
tools completed successfully. No independent review is claimed.

Legacy A12 and the unreviewed supplement were reconciled, not accepted as truth.
The mandate is an entity distinct from the register runtime, entries and cases.
Source notes and boundary-reconciliation.md explain the limited evidence and
rejected universal claims.

Holds: independent external review; source/current-version verification;
qualified legal profiles; nested schemas, pinned bindings and executable
conformance. Three source documents were readable through the browser tool;
four use selected indexed official evidence. No direct HTTP requests were made
under the owner-reported sandbox restriction, and no status was measured.
Run check_sources.py outside the sandbox, then resolve claim-level, version and
applicability checks in source-verification.csv. A successful HTTP status is not
substantive verification. The legacy previous-version URL is a reference, not a
checked remote-availability claim.

Only this run and this publication folder were written. Shared STATE.json,
LOG.md, status.csv, registry, relations and supplements were not edited. Git was
not run. No deployment, server, SSH, Bitrix, iblock or ver.cy/ operation occurred.
LOG-ROW.md is ready for coordinator integration. Stop after this one model.

Validation used the bundled Python interpreter and the same existing read-only
jsonschema dependency copy used by WM-POL-017, via PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
Use Python -B to avoid writing bytecode outside the authorized folders.
No dependency was installed and no repository tool was changed.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-POL-013 local publication | complete | Sequence 271 Registry Mandate written to publications/wm-pol-013-registry-mandate as a noncanonical reviewable draft. Codex source-grounded research and separate frozen no-tools self-audit completed; validation valid, zero critical conflicts. 7 sources, 7 bundles, 14 layers, 14 findings, 42 questions, 14 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Persistent mandate identity, qualified legal scope and registrar powers preserve separate register, office, case and records masters. Legacy A12 and unreviewed supplement reconciled. Independent-review, source/version, legal-profile and executable-conformance holds remain. Direct HTTP not attempted under the owner-reported sandbox restriction; no status measured. Coordinator checker and source queue prepared. Shared bookkeeping deferred to the coordinator. |\n',encoding='utf-8')
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'package':str(PACKAGE),'handoff':'HANDOFF.md','log_row':'LOG-ROW.md'}))
