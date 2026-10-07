"""Finalize and verify only this run and its authorized local publication."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-vrt-010-distributed-ledger-network'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# The repository renderer emits display punctuation; normalize only the local
# generated page, leaving the frozen synthesis untouched.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis package was generated locally as a noncanonical reviewable draft. Codex\nis the sole active provider. Claude and Grok were skipped under the owner\noverride and existing waiver. The separate local no-tools self-audit is not\nindependent external review.\n\nIndependent review, live source/version verification, executable conformance\nand adopting-profile legal/operational review remain holds. Direct HTTP checks\nwere not attempted due to the owner-reported sandbox restriction; zero HTTP\n200 responses were measured. Browser text review does not close this gate.\nThe publication status describes the local distribution, not remote availability.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='codex-selected-sections-reviewed'
    row['notes']='Selected browser text reviewed by Codex; see source-review.md. Direct HTTP not attempted under owner-reported sandbox restriction. No measured response status/body hash. Immutable revision, freshness and applicability gate open.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-VRT-010'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['statistics']==validation['counts']
for key in ['model','sources','structure','functions','composition','coverage']:
    assert spec[key]==result[key],key
assert spec['serviceLayers']==result['service_layers']
assert manifest['providers']==['codex'] and manifest['waived_providers']==['claude','grok']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']
assert all(hold in content for hold in manifest['publication_holds'])
for name,expected in read(HERE/'audit-freeze.json')['sha256'].items():
    assert digest(HERE/name)==expected, name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-VRT-010')
for f in list(HERE.iterdir())+list(PACKAGE.iterdir()):
    if not f.is_file():
        continue
    value=f.read_text(encoding='utf-8')
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',value),f
    assert value.isascii(),f

report=dict(model_id='WM-VRT-010',checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],review_state='reviewable-draft',canonical=False,synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={f.name:digest(f) for f in PACKAGE.iterdir() if f.is_file()},checks=['Repository schema and semantic validation','Frozen evidence and audit-output digests intact','Publication identity, counts, source projection and synthesis digest','Structure, composition, functions and services equal synthesis','Provider waiver, noncanonical state and all holds visible','ASCII punctuation in run and package','Coordinator HTTP checker equals precedent except model ID'],http_attempt_count=0,http_200_count=0,http_limitation='Owner-reported sandbox restriction; no direct response status measured')
write(HERE/'local-package.validation.json',report)
(HERE/'HANDOFF.md').write_text('''# WM-VRT-010 local publication handoff

Sequence 362 is complete through local publication only. Validation is valid
with zero critical conflicts: 8 sources, 6 bundles, 12 layers, 12 findings,
48 questions, 48 candidate answer groups, 12 artifacts and 6 proposed functions.

Package: publications/wm-vrt-010-distributed-ledger-network/.
It contains spec.yaml, publication.json, AGENTS.md and index.html, version
0.1.0, reviewable-draft and noncanonical. See local-package.validation.json.

Codex completed source-grounded research, frozen separate no-tools self-audit,
schema-valid local adjudication and repository synthesis. Claude and Grok were
skipped, with zero attempts, under the owner override and existing waiver.
The adjudicator's provider-launching CLI was not run; its plan schema and
context/compaction helpers were used locally. No independent review is claimed.

The registry has no legacy alias or registered previous specification.
The unreviewed supplement was reconciled as a lead and was not modified.
Network entity identity, domain boundaries, optional hosted-object references,
profile-specific agreement/finality and scoped retention are explicit.

Holds remain for independent review, live source/version verification,
executable conformance and adopting-profile legal/operational review. Native
non-blockchain ledger profiles and cross-network proof validation are deferred.

Direct HTTP checks were not attempted because the owner reports sandbox
blocking. Zero HTTP 200 responses were measured; this is not evidence of eight
failed requests. Selected browser-source text was reviewed as documented in
source-review.md. The coordinator can run check_sources.py outside the sandbox
and complete the claim/version gate. It matches the WM-POL-017 checker with
only the model ID changed. HTTP success alone does not verify claim support.

Only this research run and its publication directory were written. No shared
queue, state, log, registry, supplement or generated shared index was edited.
LOG-ROW.md contains the row for coordinator integration. No git command,
deployment, remote server change or next-model work was performed. Branch
identity was read directly from .git/HEAD; a clean tree was not asserted.

Validation used the bundled Python interpreter and this existing read-only
dependency directory through PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps.
PYTHONDONTWRITEBYTECODE=1 prevented imported repository tools from creating
cache files outside the authorized folders. No dependency was installed.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-VRT-010 local publication | complete | Sequence 362 Distributed Ledger Network written to publications/wm-vrt-010-distributed-ledger-network as a noncanonical reviewable draft. Codex source-grounded research and separate frozen local no-tools self-audit completed; validation valid, zero critical conflicts. 8 sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped under the existing owner-authorized single-provider waiver. Network continuity, domain separation, qualified consensus/finality, optional hosted-object references and scoped disposition are explicit. Direct HTTP not attempted under the owner-reported sandbox restriction: zero measured HTTP 200 responses; coordinator checker prepared. Independent-review, source/version, conformance and adopting-profile holds remain. Shared coordinator files untouched. Stopped after this model. |\n',encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],publication=str(PACKAGE),holds=len(manifest['publication_holds']))))
