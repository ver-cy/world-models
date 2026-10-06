"""Serialize the completed local no-tools assessment, then validate its plan."""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from adjudicate_model_research import PLAN_SCHEMA
from jsonschema import Draft202012Validator

def read(name):
    return json.loads((HERE/name).read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

freeze=read('audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, f'Frozen evidence changed: {name}'
assert digest(ROOT/'tools/adjudicate_model_research.py')==freeze['adjudication_tool_sha256']
assert hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()==freeze['plan_schema_sha256']

decisions=[
('Membership boundary','accepted','The stable root connects one member and one program across events and status changes. Relationship is defensible; shared program definitions and event identities remain separate. The registry standalone-mm label is not a subject-kind enum.'),
('Customer relationship parent','qualified','The parent candidate is preserved as a reference to WM-ORG-014 without importing customer identity, lifecycle or functions. There is no explicit relation-ledger edge to override and no legacy alias to reconcile.'),
('Program reference requirement','accepted with distinction','A program reference is semantically necessary. Composition required=false indicates no mandatory runtime package dependency; it does not make program identity optional. This distinction is explicit in the composition purpose.'),
('Terms and enrollment authority','accepted','Applicable rule revision, notice, acceptance evidence and event time are distinguished. Enrollment does not imply optional marketing consent or a universal processing basis. Unknown legal effects remain unknown.'),
('Membership tiers and reward brackets','separated','Member rank is distinct from a vendor reward cost bracket. A paid tier or a program without points remains within the membership boundary. Shared definitions and billing remain external.'),
('Credits and corrections','accepted as evidence','Activity, source revision, quantity and unit are qualified. Corrections link original entries rather than replacing them. Transfer and pooling are elicitation concerns held for a profile, not assumed portable rights.'),
('Balance and reservation','accepted with conformance hold','Available, posted, reserved and pending values require a pinned inclusion profile. Duplicate-event and double-counting checks are proposed safeguards, not an implemented ledger or balance-repair engine.'),
('Expiry and financial value','qualified','Expiry and notice are reviewed under an applicable rule, without fixed universal periods. Member rights and accounting assessments remain separate; superseded IFRIC 13 cannot justify a current liability or cash-equivalence claim.'),
('Redemption and fulfillment','separated','Member instruction, reservation, acknowledgement, redemption and fulfillment evidence have distinct roles. Timeout remains unresolved, and a failed or partial outcome needs an evidenced remedy rather than automatic forfeiture or retry.'),
('Restriction and contestability','accepted','A concern or suspicion does not establish misuse. Limited restrictions, review roles, recipient-scoped reasons and external dispute references avoid importing fraud adjudication or a generic case lifecycle.'),
('Closure and privacy continuity','accepted with profile dependency','Closure, reward disposition and local erasure are distinct. Record-specific retention and minimal lawful tombstones reconcile audit continuity with erasure without requiring perpetual personal payload storage.'),
('Functions, artifacts and service layers','accepted as proposed','All six functions are unimplemented local evidence operations with access, evidence, revision and refusal preconditions. Artifact master identity, qualified times and all eight service sections are present; no function changes a live reward account or sends messages.'),
('Source scope and independent assurance','held','Nine primary pages were accessible through browser text, with selected concepts reviewed. Direct HTTP was not attempted and no status was measured. Release pins, current law, accounting applicability and independent external review remain open; this is a local Codex self-audit only.')]

holds=[
'Independent external review is absent under the owner-authorized single-provider waiver. Claude and Grok were skipped with zero attempts; the separate local Codex no-tools self-audit is not an independent second-provider review.',
'Live source and version verification remains incomplete. Direct HTTP was not attempted under the owner-reported sandbox restriction; all statuses are unmeasured and zero HTTP 200 responses were measured. Browser text access is documented separately. The coordinator must run check_sources.py, verify content, release pins, current versions and licensing; HTTP success alone cannot close substantive review.',
'Adopting program, jurisdiction, accounting, privacy and consumer-protection profiles require qualified review. Historical IFRIC 13 and 2019 recommendations are not current operational rules. Transfer, pooling, coalition settlement, migration and cross-border coverage remain incomplete.',
'Nested instance schemas, exact numeric and state invariants, event ordering, concurrency, neighbor version pins, API and vocabulary mappings, and adversarial conformance fixtures are unimplemented. Structural validation is not runtime, accounting or legal certification.'
]
plan=dict(base_provider='codex',confidence='medium',coverage_claim=read('codex.result.json')['coverage']['claim'],boundary_decision=dict(entry_kind='relationship',status='accepted',rationale=decisions[0][2]),add_findings=[],add_functions=[],merge_service_layers=True,decisions=[dict(concept=c,disposition=d,rationale=r) for c,d,r in decisions],critical_conflicts=[],publication_holds=holds,deferred_research=['Restore independent external review before any canonical or publishable-draft promotion.','Verify current source releases, legal and accounting applicability and approved terms profiles; research pooled and coalition programs before extending scope.','Develop nested schemas, pinned mappings and fixtures for duplicate events, reversed credits after redemption, concurrent claims, clock boundaries, failed fulfillment and lawful erasure.'])
Draft202012Validator(PLAN_SCHEMA).validate(plan)
write('synthesis-plan.json',plan)
memo='''# Separate local no-tools adversarial audit

- Model: WM-ECO-029, sequence 298
- Auditor: Codex local self-audit, not an independent provider
- Input: frozen research, registry context, comparison and source review
- Mode: separate semantic assessment after freeze, using material already in context; no browsing, commands, file reads or other tools during the assessment; no new facts added
- Outcome: accepted as a noncanonical reviewable draft; zero critical conflicts

The assessment reviewed all 12 findings, 48 questions, candidate data groups,
12 artifacts, six proposed operations, composition and all eight service layers.
Identity and terms findings preserve membership identity and external program
definitions. Enrollment does not conflate authority with optional marketing
permission. Tier questions distinguish ranks, price brackets and fee-based
eligibility without requiring points in every program.

Earning and correction questions preserve source event identity, quantities,
units and linked reversals. Balance and expiry findings do not authorize live
changes. Pooling and transfers are explicit profile gaps. Available quantities
cannot be reconstructed safely without inclusion and state mappings; these
remain conformance work rather than an unexplained automatic balance repair.

Claim questions separate instructions, quotes and reservations from outcomes
and fulfillment. Timeout does not prove failure. Restrictions require review,
and suspicion is not truth. Closure does not itself authorize forfeiture or
indefinite retention. All functions produce local evidence or projections and
retain refusal paths; none enrolls, credits, redeems or sends a notice externally.

The weakest implementation surface is the optional candidate object groups:
they are not nested instance schemas. Exact arithmetic, event ordering and
concurrency must be specified and tested before operation. This is a visible
hold, not a contradiction within a research draft. Program identity remains
required semantically despite the absence of a mandatory runtime package link.

Source scope is limited. Development vocabulary pages and unversioned API docs
need pins. Australian historical recommendations and a superseded accounting
interpretation cannot become current universal rules. Direct HTTP was not
attempted; browser access must not be reported as measured HTTP success.

The plan records 13 dispositions, four explicit holds and three deferred items.
No findings or functions from waived providers are added. Tool use resumed only
to serialize this completed assessment and validate its plan and frozen hashes.
'''
memo+='\nFrozen result SHA-256: '+freeze['sha256']['codex.result.json']+'\n\nFrozen evidence pack SHA-256: '+freeze['sha256']['audit-evidence-pack.json']+'\n'
(HERE/'no-tools-audit.md').write_text(memo,encoding='utf-8')
write('adjudication-run.manifest.json',dict(contract_version='1.0.0',model_id='WM-ECO-029',provider='codex',provider_model='local Codex self-audit',provider_mode='single-provider-waiver',active_providers=['codex'],waived_providers=['claude','grok'],started_at=freeze['frozen_at'],completed_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),tools_enabled=[],status='complete',return_code=0,input_sha256=digest(HERE/'audit-evidence-pack.json'),output='synthesis-plan.json',output_sha256=digest(HERE/'synthesis-plan.json'),audit_memo='no-tools-audit.md',audit_memo_sha256=digest(HERE/'no-tools-audit.md'),independent_external_review=False,method='Separate no-tools local semantic assessment after freeze, followed by serialization and PLAN_SCHEMA validation through tools/adjudicate_model_research.py helpers. Its Claude-launching CLI was not invoked.'))
print('Frozen evidence intact; local plan passes repository PLAN_SCHEMA. No external provider invoked.')
