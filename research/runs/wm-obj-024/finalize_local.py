"""Verify and finish only the authorized run and publication package."""
import hashlib
import html
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-obj-024-robot-autonomous-machine'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

assert PACKAGE.resolve().parent == (ROOT/'publications').resolve()
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='''
## Local package assurance

This is a locally generated noncanonical reviewable draft. The published
lifecycle denotes package generation, not remote deployment. Codex is the sole
active provider; Claude and Grok were skipped with zero attempts under the
owner-authorized waiver. The separate frozen no-tools local self-audit is not
independent external review.

Independent review, source/full-text/version verification, qualified sector and
installation profiles, and executable schemas/mappings remain holds. Eight
official URLs provided web-service text; paid ISO clauses were not retrieved.
Direct HTTP was not attempted under the owner-reported sandbox restriction;
no HTTP response status was measured. See spec.yaml for the full holds.

All listed functions are unimplemented proposals for local evidence records.
They do not authorize motion, stop, restart, autonomy change, safety bypass,
software installation, task dispatch or certification. External qualified
control and safety systems retain those responsibilities. Preserve unknown,
stale and disputed states rather than treating them as operational permission.
'''
    agents.write_text(text,encoding='utf-8')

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
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-OBJ-024'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['statistics']==spec['statistics']==validation['counts']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert all(html.escape(hold) in content for hold in manifest['publication_holds'])
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-OBJ-024')
for file in PACKAGE.iterdir():
    assert file.is_file(), file
    assert file.read_text(encoding='utf-8').isascii(), file
report=dict(model_id='WM-OBJ-024',checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir()},checks=['Repository schema and semantic validation','Frozen evidence and local audit plan/memo digest continuity','Package identity, counts and synthesis digest','Structure, service, function and composition projection equality','Visible holds and noncanonical provider-waiver state','ASCII package punctuation','Checker matches WM-POL-017 except model ID'],direct_http_attempts=0,http_200_count=0,http_status='unmeasured; coordinator check pending')
(HERE/'local-package.validation.json').write_text(json.dumps(report,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))
