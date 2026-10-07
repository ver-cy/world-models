"""Verify and finish only the authorized WM-EAR-004 run and package."""
import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-ear-004-geology-mineral-resource'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate
from adjudicate_model_research import PLAN_SCHEMA
from jsonschema import Draft202012Validator
def read(p): return json.loads(p.read_text(encoding='utf-8'))
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,v): p.write_text(json.dumps(v,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
assert PACKAGE.parent==ROOT/'publications' and PACKAGE.name=='wm-ear-004-geology-mineral-resource'
result=read(HERE/'synthesis.result.json')
validation=validate(result,'WM-EAR-004')
assert validation['valid'],validation
assert validation==read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
assert not adjudication['critical_conflicts']
assert adjudication['reviewable'] and not adjudication['publishable']
plan=read(HERE/'synthesis-plan.json')
Draft202012Validator(PLAN_SCHEMA).validate(plan)
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items(): assert digest(HERE/name)==expected,name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert audit['input_sha256']==digest(HERE/'audit-evidence-pack.json')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-EAR-004')

page=PACKAGE/'index.html'
text=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]: text=text.replace(old,new)
text=text.replace('<strong>Published.</strong>','<strong>Local reviewable draft.</strong>').replace('World Models - Published','World Models - Local package')
page.write_text(text,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8').replace('Type: Published Vercy aggregate','Type: Vercy aggregate, local reviewable draft').replace('The specification is published, while its research','The specification is packaged locally, while its research')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis is a local noncanonical reviewable draft. Publication lifecycle fields\ndescribe the generated distribution package, not remote availability. Codex was\nthe sole active provider; Claude and Grok were skipped under the owner waiver.\nThe separate no-tools self-audit is not independent review.\n\nIndependent review, complete source/version checks, adopting-profile review,\nbroader legacy resource coverage and executable conformance remain holds.\nDirect HTTP checks were not attempted under the sandbox restriction. The\ncoordinator can run the supplied checker; no HTTP success is claimed here.\n\nHistorical preservation is subject to the approved retention and disposal\npolicy in spec.yaml. Retain only lawful minimal tombstones after authorized\npayload disposal; do not infer perpetual retention of sensitive data.\n'
agents.write_text(text,encoding='utf-8')

manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert manifest['model_id']==spec['metaModel']['id']=='WM-EAR-004'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and manifest['waived_providers']==['claude','grok']
assert manifest['statistics']==validation['counts']==spec['statistics']
for target,source in [('structure','structure'),('serviceLayers','service_layers'),('sources','sources'),('functions','functions'),('composition','composition')]: assert spec[target]==result[source],target
for hold in manifest['publication_holds']:
    assert hold in spec['researchAdjudication']['publicationHolds']
    import html
    assert html.escape(hold) in page.read_text(encoding='utf-8')
with (HERE/'source-verification.csv').open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='No direct HTTP attempt; status unmeasured. Selected Codex source review only; see source-review.md. Full normative/version and applicability checks remain pending.'
    row['claim_support_status']='selected-concepts-reviewed-not-independent'
with (HERE/'source-verification.csv').open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

# Inspect generated and authored text, without modifying frozen evidence.
for folder in [HERE,PACKAGE]:
    for p in folder.iterdir():
        if p.is_file() and p.suffix in ['.md','.json','.yaml','.html','.csv','.py']:
            content=p.read_text(encoding='utf-8')
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),p
            assert content.isascii(),p
report=dict(model_id='WM-EAR-004',checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository schema and semantic validation','Frozen evidence and local audit hashes','Repository PLAN_SCHEMA validation','Publication identity, counts and synthesis digest','Lossless projection of structure, sources, functions, composition and service rules','Visible waiver, noncanonical status and holds in package','ASCII punctuation','Source checker matches example except model identifier'],http_attempted_count=0,http_200_count=0,http_limitation='No direct HTTP attempts under owner-reported sandbox restriction; coordinator checks pending',write_scope=['research/runs/wm-ear-004/','publications/wm-ear-004-geology-mineral-resource/'])
write(HERE/'local-package.validation.json',report)
(HERE/'HANDOFF.md').write_text('''# WM-EAR-004 local publication handoff

Sequence 377 only is complete through local package generation. Validation is
valid with zero critical conflicts: 8 sources, 6 bundles, 12 layers, 12 findings,
36 questions, 12 artifacts and 6 proposed local functions.

Package: `publications/wm-ear-004-geology-mineral-resource/`.
Version: `0.1.0-reviewable-draft`. Review state: `reviewable-draft`, noncanonical.
Legacy P5 version 0.2.0 is recorded as a non-authoritative predecessor.
See `local-package.validation.json`, `adjudication.json` and `source-review.md`.

The root is a bounded evidence dossier aggregate with independently identified
features, sampling references and estimate claims. Native categories remain
qualified; no reserve conversion, rights adjudication or extraction is enabled.
Broader legacy resource and subsurface-use profiles remain explicitly deferred.
The legacy specification and unreviewed supplement were reconciled, not treated
as authority; the supplement was not edited.

Claude and Grok were skipped with zero attempts under the owner override and
existing single-provider waiver. Codex source-grounded research and a separate
frozen no-tools local self-audit were completed. No independent external review
is claimed. The adjudication script's PLAN_SCHEMA and helpers were used locally;
its Claude-launching CLI was not invoked.

Holds: independent external review; complete source/version verification;
adopting jurisdiction and reporting profile; broader legacy resource coverage;
nested schemas, pinned mappings and executable conformance. Some official source
support is indexed-excerpt-only. No direct HTTP requests were attempted under
the owner-reported sandbox restriction: zero measured HTTP 200 responses and
eight URLs pending checks. This does not mean eight observed network failures.

The coordinator can run `check_sources.py` outside the sandbox. It is the
WM-POL-017 checker with only the model identifier changed. HTTP success does not
close substantive/version review. The audit freeze preserves the earlier
unchecked-source state even if the coordinator later updates HTTP evidence.

Only this run and its publication folder were written. No git command, provider
external pass, deployment, server, site, shared queue, registry or supplement
mutation was performed. Branch/clean-tree verification was intentionally not
run because all git use was prohibited. Shared bookkeeping is for the coordinator;
`LOG-ROW.md` contains the requested standalone row. No next model was started.

Validation used the bundled Python interpreter with `-B` and the existing
read-only dependency directory supplied through PYTHONPATH:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
No dependency installation or repository tool modification was needed.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-EAR-004 local publication | complete | Sequence 377 Geology / Mineral Resource packaged in publications/wm-ear-004-geology-mineral-resource as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 8 sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Geological features, observations, estimate claims and rights remain distinct; native classifications and uncertain spatial support are preserved. Independent-review, source/version, adopting-profile, broader legacy-coverage and executable-conformance holds remain. Direct HTTP not attempted under the owner-reported sandbox restriction; eight source URLs pending coordinator checks, checker supplied. Shared bookkeeping reserved for the coordinator; stopped after this model. |\n',encoding='utf-8')
print(json.dumps(report,indent=2))
