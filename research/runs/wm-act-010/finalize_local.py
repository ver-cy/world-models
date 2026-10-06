"""Verify and finish only WM-ACT-010 research and its local publication."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-act-010-production-run'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
assert validation['valid'] and not adjudication['critical_conflicts']
assert adjudication['reviewable'] and not adjudication['publishable']
for name,expected in read(HERE/'audit-freeze.json')['sha256'].items():
    assert digest(HERE/name)==expected,name

# The publisher emits decorative non-ASCII punctuation; normalize only its page.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider. Claude and Grok were skipped with zero attempts under the\nowner-authorized waiver. The separate no-tools self-audit is not independent\nexternal review. Independent review, source/version verification, specialist\nadoption profiles and executable conformance remain holds. Direct HTTP checks\nwere not attempted in the restricted sandbox; no HTTP response was measured.\nThe coordinator checker is research/runs/wm-act-010/check_sources.py.\nLocal package generation does not establish remote availability.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle);fields=reader.fieldnames;rows=list(reader)
for row in rows:
    row['live_status']='unverified-direct-http-not-attempted'
    row['version_status']='observed-in-browser-not-independently-verified'
    row['claim_support_status']='selected-claims-reviewed-by-codex'
    row['notes']='Browser text reviewed at the sections documented in source-review.md. No direct HTTP status or hash measured; coordinator checker prepared. No full conformance or current-applicability claim.'
    if row['source_id']=='SRC-004':
        row['notes']+=' Resolve URL 2.0.1 versus PDF Release 2.0 version labeling.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
synthesis_digest=digest(HERE/'synthesis.result.json')
assert manifest['model_id']=='WM-ACT-010' and manifest['slug']=='wm-act-010-production-run'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==synthesis_digest
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['statistics']==validation['counts']
assert spec['model']==result['model'] and spec['structure']==result['structure']
assert spec['serviceLayers']==result['service_layers'] and spec['functions']==result['functions']
assert spec['composition']==result['composition'] and spec['sources']==result['sources']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
assert all(hold in content for hold in manifest['publication_holds'])
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-ACT-010')
for file in PACKAGE.iterdir():
    body=file.read_text(encoding='utf-8')
    assert body.isascii(),file
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',body),file
report={'model_id':'WM-ACT-010','checked_at':NOW,'valid':True,'critical_conflicts':0,'counts':validation['counts'],
 'synthesis_sha256':synthesis_digest,'package_files':{p.name:digest(p) for p in PACKAGE.iterdir()},
 'checks':['Repository schema and semantic validation','Frozen audit evidence and valid repository plan schema','Publication identity and synthesis digest','Structure, functions, composition, sources and service rules match synthesis','Reviewable noncanonical state and provider waiver','All holds visible in spec, manifest and human page','Plain ASCII publication punctuation','Coordinator checker matches WM-POL-017 apart from model identifier'],
 'direct_http_attempt_count':0,'http_200_count':0,'http_limitation':'No direct status measured under owner-reported sandbox block; selected browser support only.'}
write(HERE/'local-package.validation.json',report)
(HERE/'HANDOFF.md').write_text('''# WM-ACT-010 local publication handoff

Sequence 232 only is complete through local package generation on 2026-10-06.
Validation is valid with zero critical conflicts. Counts: 8 primary source
records from 5 organizations, 6 bundles, 12 layers, 12 findings, 36 questions,
36 candidate data groups, 12 artifacts and 6 proposed local functions.

Package: publications/wm-act-010-production-run/.
Research state: reviewable-draft, noncanonical. The package contains spec.yaml,
publication.json, AGENTS.md and index.html. Local generation does not establish
remote availability. See local-package.validation.json for package checks.

Codex source-grounded research, frozen separate no-tools self-audit, local
adjudication, synthesis and repository validation are complete. Claude and Grok
were skipped with zero attempts under the existing owner-authorized waiver.
The adjudication helper schema was used; no external provider CLI was invoked.

The boundary is one execution occurrence, with descriptive records distinct
from orders, responses, definitions and lots. Legacy K8 and the unreviewed card
supplement were reconciled in boundary-design.md. The broader ongoing/aborted
run concept needs a qualified mapping to the source's completed-run term.
Production completion and quality release remain separate.

Holds: independent external review; direct source/version/licensing checks;
specialist adoption profiles; executable nested schemas, bindings and mappings.
The synthesis tool also repeats the mandatory waiver hold. Direct HTTP was not
attempted in this sandbox: zero measured HTTP 200 responses, not eight failed
requests. Selected browser evidence is documented in source-review.md.

Coordinator follow-up: run check_sources.py outside the sandbox, review the
responses and hashes, and resolve the EPCIS URL/PDF version-label difference.
HTTP success alone does not close semantic, applicability or licensing review.
The checker's implementation matches WM-POL-017 with only the model ID changed.
Use LOG-ROW.md for shared bookkeeping. Shared queue, state, log, status,
registry and card-supplement files were not edited by this run.

No git command, deployment or server action was run. The requested branch was
accepted from owner context rather than inspected with git. Exactly this model
was processed; coordinator owns integration and commit work.

Validation used the bundled Python interpreter and the same read-only jsonschema
dependency copy as WM-POL-017 through PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps.
PYTHONDONTWRITEBYTECODE=1 prevented shared Python cache writes. No dependency
was installed and no repository tool was modified.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-ACT-010 local publication | complete | Sequence 232 Production Run packaged at publications/wm-act-010-production-run as a noncanonical reviewable draft. Codex source-grounded research and separate frozen no-tools self-audit completed; validation valid, zero critical conflicts. 8 primary sources from 5 organizations, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized waiver. Legacy K8 and unreviewed supplement reconciled around one execution occurrence with external definition, resource, material and quality masters. Direct HTTP not attempted in the restricted sandbox; no response measured, coordinator checker prepared. Independent-review, source/version, specialist-adoption and executable-conformance holds remain. Shared bookkeeping reserved for coordinator. |\n',encoding='utf-8')
print(json.dumps({'model_id':'WM-ACT-010','valid':True,'critical_conflicts':0,'counts':validation['counts'],'package':str(PACKAGE),'holds':len(manifest['publication_holds'])},indent=2))
