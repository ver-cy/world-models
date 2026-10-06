"""Verify this model's generated package and write its coordinator handoff only."""
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PACKAGE = ROOT / 'publications/wm-act-002-act'

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

page = PACKAGE / 'index.html'
content = page.read_text(encoding='utf-8')
for old, new in [('\u00b7', '-'), ('\u2026', '...'), ('\u2190', '&lt;-'), ('\u2013', '-'), ('\u2014', '-'), ('\u2018', "'"), ('\u2019', "'"), ('\u201c', '"'), ('\u201d', '"')]:
    content = content.replace(old, new)
page.write_text(content, encoding='utf-8')
agents = PACKAGE / 'AGENTS.md'
content = agents.read_text(encoding='utf-8')
if '## Local package assurance' not in content:
    content += '''
## Local package assurance

This is a locally generated, noncanonical reviewable draft for WM-ACT-002.
Codex is the sole active provider. Claude and Grok were skipped with zero
attempts under the owner-authorized waiver. The separate frozen no-tools
Codex self-audit is not an independent second-provider review.

Independent review, live source/version verification, domain and jurisdiction
profiles, and executable inheritance/conformance remain holds. Selected source
sections were read through the web tool; direct HTTP checks were not attempted
under the owner-reported sandbox restriction. No HTTP status was measured.
The coordinator checker is in research/runs/wm-act-002/check_sources.py.

The publication lifecycle label records local package generation only. It does
not establish deployment, remote availability, canonical status or runtime
capability. WM-ACT-015 remains the required semantic parent; its executable
binding is not implemented by this package.
'''
    agents.write_text(content, encoding='utf-8')

result = read(HERE / 'synthesis.result.json')
validation = read(HERE / 'synthesis.validation.json')
adjudication = read(HERE / 'adjudication.json')
manifest = read(PACKAGE / 'publication.json')
spec = json.loads((PACKAGE / 'spec.yaml').read_text(encoding='utf-8').split('\n', 1)[1])
freeze = read(HERE / 'audit-freeze.json')
for name, expected in freeze['sha256'].items():
    assert digest(HERE / name) == expected, 'Frozen input changed: ' + name
audit_manifest = read(HERE / 'adjudication-run.manifest.json')
assert audit_manifest['output_sha256'] == digest(HERE / 'synthesis-plan.json')
assert audit_manifest['audit_memo_sha256'] == digest(HERE / 'no-tools-audit.md')
assert audit_manifest['input_sha256'] == digest(HERE / 'audit-evidence-pack.json')
assert not audit_manifest['independent_external_review']
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id'] == spec['metaModel']['id'] == 'WM-ACT-002'
assert manifest['review_state'] == 'reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers'] == ['codex'] and set(manifest['waived_providers']) == {'claude', 'grok'}
assert manifest['synthesis_sha256'] == spec['publication']['synthesisSha256'] == digest(HERE / 'synthesis.result.json')
assert manifest['statistics'] == spec['statistics'] == validation['counts']
for key in ('model', 'sources', 'structure', 'functions', 'composition', 'coverage'):
    assert spec[key] == result[key], 'Projection differs: ' + key
assert spec['serviceLayers'] == result['service_layers']
assert manifest['runtime_requires'] == ['WM-ACT-015']
assert manifest['publication_holds'] == spec['researchAdjudication']['publicationHolds']
assert manifest['publication_holds'] == adjudication['publication_holds']
for hold in manifest['publication_holds']:
    assert hold in page.read_text(encoding='utf-8'), 'Human page hides a publication hold'
assert (HERE / 'check_sources.py').read_text(encoding='utf-8') == (ROOT / 'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017', 'WM-ACT-002')
for bundle in result['structure']['bundles']:
    for layer in bundle['layers']:
        for finding in layer['findings']:
            ids = {d['id'] for d in finding['data_elements']}
            assert all(set(q['answer_data']) <= ids for q in finding['questions'])
for folder in (HERE, PACKAGE):
    for path in folder.iterdir():
        if path.is_file():
            value = path.read_text(encoding='utf-8')
            assert value.isascii(), 'Non-ASCII content: ' + str(path)
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]', value)

report = {'model_id': 'WM-ACT-002', 'sequence': 228, 'checked_at': datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'), 'valid': True, 'critical_conflicts': 0, 'counts': validation['counts'], 'publication_folder': 'publications/wm-act-002-act', 'review_state': 'reviewable-draft', 'synthesis_sha256': digest(HERE / 'synthesis.result.json'), 'package_files': {p.name: digest(p) for p in PACKAGE.iterdir() if p.is_file()}, 'checks': ['Repository JSON Schema and semantic validation', 'Frozen audit evidence, plan and memo hashes intact', 'Package identity, count and synthesis digest consistency', 'Full research content matches package projection', 'Visible independent-review and source-version holds', 'Question answer references resolve to candidate fields', 'Only WM-ACT-015 is a required semantic dependency', 'Checker matches WM-POL-017 with only model id substitution', 'ASCII content and plain punctuation'], 'source_http': {'attempt_count': 0, 'http_200_count': 0, 'status_measured': False, 'limitation': 'Owner-reported sandbox restriction; coordinator checker pending'}}
(HERE / 'local-package.validation.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
(HERE / 'HANDOFF.md').write_text('''# WM-ACT-002 local publication handoff

Exactly one model, queue sequence 228, completed through local package generation.
Model: Act. Validation is valid with zero critical conflicts: 8 primary sources
from 5 organizations, 5 bundles, 11 layers, 11 findings, 44 questions, 44 candidate
data elements, 11 artifacts and 6 proposed local functions.

Package: `publications/wm-act-002-act/`, version `0.3.0-research.1`.
Files: `spec.yaml`, `publication.json`, `AGENTS.md` and `index.html`.
Review state: `reviewable-draft`, noncanonical. Local package lifecycle metadata
does not establish live publication or availability. See
`local-package.validation.json` for verified hashes and checks.

Act is an event specialization of WM-ACT-015, preserving parent occurrence
identity and generic record machinery. Profile-relative atomicity, intransitive
actions, qualified unknown/automated performers, mandate and intent assertions,
actual attempts, observed effects and typed action links are covered. The incoming
WM-ACT-003 process-step evidence relationship stays separate from Act ownership.
Legacy K2 and the unreviewed supplement were reconciled, hashed and not edited.

Claude and Grok were skipped with zero attempts under the existing waiver.
The Codex source-grounded pass, separate frozen no-tools self-audit, repository
PLAN_SCHEMA validation, adjudication and deterministic synthesis are complete.
The Claude-launching adjudication CLI was not run. The local recorder uses the
repository adjudication schema and helpers instead.

Four substantive holds remain: independent review; source/version verification;
qualified adoption profiles; executable parent binding and conformance. The
synthesizer also adds its standard explicit waiver hold. No critical conflict is
hidden as a hold. No operational action execution or legal certification is claimed.

All eight admitted primary sources were available as web-tool text, with selected
sections reviewed. Direct HTTP was not attempted under the owner-reported sandbox
restriction: zero attempts and no measured HTTP status. This does not mean eight
remote failures. Run `check_sources.py` outside the sandbox for source status,
redirects, bytes and body hashes. It matches the WM-POL-017 checker except for
the model id. HTTP 200 alone will not finish substantive version/applicability
review. The checker updates source-http-checks.json; that later report supersedes
the pre-check snapshot preserved inside audit-evidence-pack.json.

Only this run and its publication folder were written. Shared state, log, status,
registry, supplements and other model runs were left for the coordinator. The
one-row `LOG-ROW.md` is ready for shared-log integration. No Git commands,
deployment, server, SSH, site-runtime or external-provider operations were run.
The requested branch was treated as supplied context without using Git.

Validation used the bundled Python interpreter with PYTHONDONTWRITEBYTECODE=1
and the same read-only jsonschema dependency copy as WM-POL-017:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
No repository tool or dependency installation was changed.

The coordinator owns source-check follow-up, shared bookkeeping and any later
commit or deployment. This run stops here and does not start another model.
''', encoding='utf-8')
line = '| 2026-10-06 | WM-ACT-002 local publication | complete | Sequence 228 Act written to publications/wm-act-002-act as a noncanonical reviewable draft. Codex source-grounded research and separate frozen no-tools self-audit completed; validation valid, zero critical conflicts. 8 primary sources from 5 organizations, 5 bundles, 11 layers, 11 findings, 44 questions, 11 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized waiver. Occurrence specialization preserves inherited identity and generic record machinery; profile-relative atomicity, qualified agency, intent, means, attempts, effects and accountability retain external masters. Legacy K2 and the unreviewed supplement reconciled. Direct HTTP not attempted under the owner-reported sandbox restriction; no status measured, coordinator checker prepared. Independent-review, source/version, adoption-profile and executable-conformance holds remain visible. Shared integration deferred to the coordinator. |\n'
(HERE / 'LOG-ROW.md').write_text(line, encoding='utf-8')
print(json.dumps({'valid': True, 'critical_conflicts': 0, 'counts': validation['counts'], 'publication_folder': str(PACKAGE)}))
