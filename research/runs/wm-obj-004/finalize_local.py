"""Verify only WM-OBJ-004's local package and prepare its coordinator handoff."""
import csv
import hashlib
import html
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-obj-004-food-product'

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Display-only normalization of repository-generated punctuation.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis local package is a noncanonical reviewable draft. Codex is the sole active\nprovider; Claude and Grok were skipped with zero attempts under the owner\nwaiver. The separate no-tools self-audit is not independent external review.\n\nIndependent review, source/version checks, specialist market profiles and\nexecutable conformance remain holds. Direct HTTP checks were not attempted\nunder the owner-reported sandbox restriction; all eight response statuses are\nunmeasured. Selected browser readings are documented in the research run.\nThe coordinator can run check_sources.py outside the sandbox. Local package\ngeneration does not establish remote availability. See spec.yaml for full holds.\n\nThe root is a product definition. Lots, physical packs and safety notices keep\nexternal masters. Do not infer personal suitability or actual item safety from\na label, date, identifier, missing statement or negative notice search.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified-direct-http-not-attempted'
    row['version_status']='selected-edition-read-current-applicability-unverified' if row['source_id'] in ['SRC-001','SRC-003','SRC-007','SRC-008'] else 'release-or-current-consolidation-unverified'
    row['claim_support_status']='selected-content-reviewed-by-codex-not-independent'
    row['notes']='Selected browser content read; see source-review.md for sections and limits. Direct HTTP status unmeasured under owner-reported block. Coordinator checker prepared; HTTP success will not establish substantive applicability.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-OBJ-004'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['statistics']==validation['counts']
for key in ['model','sources','structure','functions','composition','coverage']:
    assert spec[key]==result[key],key
assert spec['serviceLayers']==result['service_layers']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']
for hold in manifest['publication_holds']:
    assert hold in html.unescape(content),hold
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected,name
helper=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-OBJ-004')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==helper

handoff='''# WM-OBJ-004 local publication handoff

Sequence 328, Food Product, is complete through local package generation.
Validation is valid with zero critical conflicts: 8 primary sources from
7 organizations, 7 bundles, 14 layers, 14 findings, 42 questions, 14 artifacts
and 6 proposed local functions.

Package: publications/wm-obj-004-food-product/.
Version: 0.3.0-reviewable-draft. Review state: reviewable-draft, noncanonical.
The package contains spec.yaml, publication.json, AGENTS.md and index.html.
The prior 0.2.0 legacy specification is linked as a non-authoritative input.

Claude and Grok were skipped with zero attempts under the owner waiver.
Codex authored source-grounded research and completed a separate frozen
no-tools self-audit. The repository adjudication plan schema and helpers were
used locally; no external adjudication CLI was launched. Deterministic
comparison, synthesis, validation and publication tools completed successfully.

All eight direct HTTP statuses are unmeasured. No direct checks were attempted
under the owner-reported sandbox restriction. Selected browser content evidence
and failed unadmitted leads are documented in source-review.md. The coordinator
can run check_sources.py outside the sandbox; it matches the WM-POL-017 checker
with only the model identifier changed. A future response check does not close
version, claim-support, rights or legal-applicability holds by itself. Preserve
the original audit freeze when adding later verification evidence.

Open holds: independent external review; source and version verification;
specialist market and legal profiles; executable schemas, mappings and
conformance. Legacy M4 and the unreviewed supplement were reconciled, not
adopted as authority. Product definition, lot, item and notice identities are
separate. No safe-to-consume guarantee or operational recall authority exists.

Only this research run and publication folder were written. Shared checkpoint,
log, status, registry and supplement integration is deferred to the coordinator.
No git command, deployment, server operation or remote mutation was performed.
LOG-ROW.md contains the requested single coordinator-ready table row.

Validation used the bundled Python interpreter with -B (no bytecode writes)
and the same read-only jsonschema dependency copy as WM-POL-017:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps.
No dependency was installed and no repository tool was edited.
See local-package.validation.json for package consistency and digest checks.
'''
(HERE/'HANDOFF.md').write_text(handoff,encoding='utf-8')
row='| 2026-10-07 | WM-OBJ-004 local publication | complete | Sequence 328 Food Product written to publications/wm-obj-004-food-product as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, adjudication and synthesis completed; validation valid, zero critical conflicts. 8 primary sources from 7 organizations, 7 bundles, 14 layers, 14 findings, 42 questions, 14 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized waiver. Legacy M4 reconciled; product definition, revision, lot, item and safety notice remain separate. Independent-review, source/version, specialist-profile and executable-conformance holds remain. Direct HTTP unattempted under the owner-reported sandbox restriction; statuses unmeasured, coordinator checker prepared. Shared bookkeeping deferred to the coordinator. |\n'
(HERE/'LOG-ROW.md').write_text(row,encoding='utf-8')
for folder in [HERE,PACKAGE]:
    for file in folder.iterdir():
        if file.is_file():
            text=file.read_text(encoding='utf-8')
            assert text.isascii(),file
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),file
report=dict(model_id='WM-OBJ-004',checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={f.name:digest(f) for f in PACKAGE.iterdir() if f.is_file()},checks=['Repository research schema and semantic validation','Frozen input and plan integrity','Model identity, counts and synthesis digest','All model content and service rules equal synthesis','Reviewable noncanonical state and provider waiver','Full holds visible in manifest, spec and human page','Coordinator checker matches example except model identifier','ASCII English artifact text and plain punctuation'],measured_http_response_count=0,http_status='not-attempted-under-owner-reported-sandbox-block')
write(HERE/'local-package.validation.json',report)
print(json.dumps(report,indent=2))
