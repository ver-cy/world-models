"""Verify and document only this run and its local publication package."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-ear-007-air-quality'
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# The publisher's fixed presentation punctuation is normalized locally only.
replacements={'\u00b7':'-','\u2026':'...','\u2190':'&lt;-','\u2013':'-','\u2014':'-','\u2018':"'",'\u2019':"'",'\u201c':'"','\u201d':'"'}
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in replacements.items():
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
content+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider. Claude and Grok were skipped under the owner-authorized waiver;\nthe separate no-tools self-audit is not independent external review.\n\nIndependent review, source/version checks, jurisdiction and method profiles,\nand executable conformance remain holds. Seven official pages were readable\nthrough browser retrieval; the EU legal text was limited to indexed excerpts\nand challenged browser access. No direct HTTP request was attempted and no\nHTTP status was measured. See spec.yaml for every publication hold.\n\nThe generated publication lifecycle field describes this local package only.\nRemote availability, deployment and canonical readiness have not been checked.\nApply lawful retention and authorized disposal rules to local history and\npayloads as specified in the service layers; do not infer indefinite storage.\n'
agents.write_text(content,encoding='utf-8')

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adj=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adj['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-EAR-007'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['statistics']==validation['counts']==spec['statistics']
for key, projected in [('model','model'),('sources','sources'),('structure','structure'),('functions','functions'),('composition','composition'),('service_layers','serviceLayers'),('coverage','coverage')]:
    assert spec[projected]==result[key],key
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adj['publication_holds']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
for hold in manifest['publication_holds']:
    assert hold in page.read_text(encoding='utf-8')
freeze=read(HERE/'audit-freeze.json')
for name, expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected,name
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-EAR-007')

with (HERE/'source-verification.csv').open('w',encoding='utf-8',newline='') as f:
    fields=['model_id','source_id','url','version_or_date','browser_evidence','direct_http_status','verification_status','notes']
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');writer.writeheader()
    for source in result['sources']:
        legal=source['id']=='SRC-002'
        writer.writerow(dict(model_id='WM-EAR-007',source_id=source['id'],url=source['url'],version_or_date=source['version_or_date'],browser_evidence='official indexed excerpts; browser challenge' if legal else 'readable official page; selected sections reviewed',direct_http_status='unmeasured',verification_status='pending-coordinator',notes='No direct request attempted. See source-review.md. Current version, applicability and independent substantive review remain open.'))

(HERE/'HANDOFF.md').write_text('''# WM-EAR-007 local publication handoff

Exactly one model processed: Air Quality, sequence 380.
Validation is valid with zero critical conflicts. Counts: 8 sources, 6 bundles,
12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed functions.

Package: publications/wm-ear-007-air-quality/ contains spec.yaml,
publication.json, AGENTS.md and index.html. Research state is reviewable-draft,
noncanonical. The package lifecycle says published as a local projection only.
No remote availability is claimed. See local-package.validation.json.

Claude and Grok were skipped with zero attempts under the owner override and
existing single-provider waiver. Codex performed source-grounded research and
a separate no-tools adversarial self-audit of hashed frozen evidence.
tools/adjudicate_model_research.py helpers and PLAN_SCHEMA were used locally;
its external-provider CLI was not invoked. Repository comparison, validation,
synthesis and publication tools completed successfully.

The boundary is one ambient-air assessment for a declared support and interval,
with multiple pollutant results and qualified interpretations. Reference
measurements, corrections, forecasts, missingness, indices, health guidelines
and legal determinations are kept distinct. Station, emission and weather
references are optional candidate bindings with external masters. No legacy
alias or relation-ledger row exists. The unreviewed supplement was reconciled
as a lead only and was not edited.

Independent review, source/version verification, jurisdiction and method
profiles, and executable conformance remain holds. Seven official pages were
readable through browser retrieval. The EU source supplied indexed excerpts
but browser access returned a robot challenge; full legal text, current
consolidation and national applicability are unverified. Direct HTTP checks
were not attempted because the owner reported the sandbox restriction. There
are zero measured statuses, not eight measured failures.

Coordinator: run check_sources.py outside the sandbox. It has the same logic
as WM-POL-017 with only the model identifier changed. Preserve the frozen audit
pack as evidence of what the audit knew; later source checks are new evidence
and do not retroactively change that audit. Close substantive/version holds
only after review, not merely on HTTP 200. LOG-ROW.md contains the isolated
Markdown row for later bookkeeping.

Only this run and its publication folder were written. Shared state, queue,
log, registry and supplement were not edited. No git command, commit,
deployment, server, SSH, site-runtime or external business-system action was
performed. The coordinator owns shared updates and commits.

Python used the existing read-only dependency directory through PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
All Python invocations disabled bytecode writes. No repository tool or
dependency was installed or modified. Stopped after local package verification.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-EAR-007 local publication | complete | Sequence 380 Air Quality packaged in publications/wm-ear-007-air-quality as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 8 sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Ambient assessment support, qualified concentrations, method and time evidence, completeness, versioned reference comparisons and public indices preserve external masters. Seven readable official pages and one indexed legal source; direct HTTP checks pending with no measured statuses, coordinator checker supplied. Independent-review, source/version, applicability-profile and executable-conformance holds remain. Shared bookkeeping reserved for the coordinator; stopped after this model. |\n',encoding='utf-8')
for folder in (HERE,PACKAGE):
    for file in folder.iterdir():
        if file.is_file():
            content=file.read_text(encoding='utf-8')
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),str(file)
            assert content.isascii(),str(file)
            assert not re.search(r'(?i)\b(?:Ork'+'estron|Axia'+'cracy|M'+'OS)\b',content),str(file)
report={'model_id':'WM-EAR-007','checked_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'valid':True,'critical_conflicts':0,'counts':validation['counts'],'synthesis_sha256':digest(HERE/'synthesis.result.json'),'package_files':{file.name:digest(file) for file in PACKAGE.iterdir() if file.is_file()},'checks':['Repository schema and semantic validation','Frozen audit and plan integrity','Publication identity, digest and counts','All projected semantic sections equal synthesis','Reviewable state and visible holds in machine and human package','Provider skips and absence of independent review','ASCII punctuation and prohibited-term scan','Source checker matches reference implementation except model ID'],'direct_http_attempt_count':0,'measured_http_status_count':0,'http_200_count':0,'limitation':'Coordinator HTTP checks and substantive source/version review remain pending.'}
write('local-package.validation.json',report)
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'folder':str(PACKAGE)}))
