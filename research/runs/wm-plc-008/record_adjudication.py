"""Serialize the completed no-tools assessment and validate its local plan."""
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
    assert digest(HERE/name)==expected, 'Frozen input changed: '+name

decision_rows=[
 ('Persistent feature boundary','accepted','One identifiable airspace feature persists across its geometry and temporal revisions. Components and evidence records do not turn its root into an event or a registry. The registry standalone-mm value is not a research subject-kind enum.'),
 ('Supplement assertions','qualified','The supplement is a lead only. Mandatory class, universal controlling unit, timeless designator identity, fixed reference system and broad flight-permission implications were not imported.'),
 ('Classification and optional scope','accepted','Type, class layer, special-use category and UAS profile remain distinct. Missing or inapplicable class is explicit, and class assignments retain spatial and temporal scope.'),
 ('Horizontal and vertical meaning','accepted with implementation hold','The proposed fields retain original shapes, datum, axis order, units, reference surfaces and uncertainty. Pressure, ground and mean-sea-level limits cannot be silently exchanged; unsupported transformations are refused.'),
 ('Components, overlap and hierarchy','qualified','Contributor references preserve distinct masters and versions. Spatial overlap alone yields no legal precedence; the US hierarchy is explicitly a regional example. Cyclic or missing contributors prevent a definite resolution.'),
 ('Authority and territorial claims','separated','Custodianship, establishing authority, managing role and service unit are distinct. Neither a polygon nor a service assignment is accepted as evidence deciding sovereignty or territorial ownership.'),
 ('Use rules and UAS conditions','accepted with regional qualification','Rules, advisories, conditions, exceptions and required external authorization processes are distinguished. Article text and guidance have different status; no complete legal or ED-269 conformance is asserted.'),
 ('Feature time and reported activation','separated','Feature lifetime, publication time, change effectivity, ingestion, schedules, plans and confirmed reports are separate assertions. Unknown or stale activation is not inactive, and a notice or highest sequence number alone does not prove present applicability.'),
 ('Recognition and physical properties','accepted','The feature is recognized through published evidence, not visible atmospheric markings. Geometry and rule assertions are direct properties; atmospheric material properties, weather and terrain are externally mastered.'),
 ('Local functions','accepted as proposed only','All six functions are unimplemented local record operations with preconditions and refusal/unknown results. They issue no clearance, notice, legal designation, activation command or flight-control instruction.'),
 ('Sources and independent review','limited','Eight primary sources are admitted across the documented institutions, with joint AIXM attribution disclosed. Selected browser readings do not measure direct HTTP success, current law or independent review. No waived-provider result is invented.'),
 ('Service governance and records','accepted with policy dependency','All eight service sections cover namespace, revision, artifact identity, roles, access, retention and bootstrap. Role-based ownership avoids commercial owner assignment. Local disposal cannot withdraw airspace or delete an external master.'),
 ('Neighbor and exchange bindings','deferred','No ledger edges or legacy alias exist. Optional candidate neighbor links and mixed-version AIXM concepts need pinned bindings. Nested candidate fields are insufficient for operational instance validation or certified exchange.'),
 ('Publication assurance','accepted as reviewable draft only','The evidence is sufficient for bounded research structure with explicit holds. It cannot establish global coverage, operational readiness, canonical status or independent external agreement.')]
holds=[
 'Independent external review is absent under the owner-authorized single-provider waiver. Claude and Grok were skipped with zero attempts; the separate local Codex no-tools self-audit is not independent second-provider review.',
 'Source/version verification remains incomplete. Direct HTTP checks were not attempted under the owner-reported sandbox restriction: zero attempts and zero measured HTTP 200 responses. Browser review covers selected official material only; current editions, legal consolidation, full standards and licensing remain unverified. The coordinator must run check_sources.py outside the sandbox.',
 'Jurisdictional applicability, competent authority, local aeronautical publications, current notices, sovereignty questions and operational safety require qualified profile review. Selected US and European guidance does not establish global or Cyprus-specific rules, flight permission or navigation suitability.',
 'Pinned nested schemas, source-to-field mappings, AIXM version compatibility, geometry and temporal algorithms, neighbor bindings and adversarial instance fixtures remain incomplete. No operational interface, certified exchange, geofencing or ED-269 conformance is implemented.'
]
plan=dict(base_provider='codex',confidence='medium',coverage_claim='Source-grounded proposed structure for one identifiable airspace feature, using selected AIXM, US and European guidance. A separate frozen local no-tools self-audit found no critical conflicts. Independent external review, source/version verification, jurisdiction profiles and executable conformance remain holds; this is a noncanonical reviewable draft, not an operational navigation or clearance system.',boundary_decision=dict(entry_kind='entity',status='accepted',rationale=decision_rows[0][2]),add_findings=[],add_functions=[],merge_service_layers=True,decisions=[dict(concept=c,disposition=d,rationale=r) for c,d,r in decision_rows],critical_conflicts=[],publication_holds=holds,deferred_research=[
 'Verify complete effective standards, legal instruments, source editions, licenses and authoritative live aeronautical publications for each adopting jurisdiction.',
 'Implement pinned nested schemas, exchange mappings and boundary/time fixtures including datum mismatch, pressure-reference ambiguity, antimeridian geometry, dependency cycles, schedule gaps, cancelled notices, conflicting activation and scoped UAS exemptions.',
 'Restore independent external review before promotion beyond a reviewable draft; obtain qualified operational assurance before any integration affecting flight use.'
])
Draft202012Validator(PLAN_SCHEMA).validate(plan)
assert not plan['critical_conflicts'] and not plan['add_findings'] and not plan['add_functions']
write('synthesis-plan.json',plan)
memo='''# Separate local no-tools adversarial audit

- Model: WM-PLC-008, Airspace, queue sequence 351
- Auditor: Codex, local self-audit; not an independent provider
- Input: frozen full result and audit-evidence-pack.json
- Frozen result SHA-256: {result_hash}
- Frozen evidence pack SHA-256: {pack_hash}
- Mode: separate semantic assessment after freeze and before this serialization;
  no browsing, commands, file reads or other tools during that assessment
- Outcome: accepted as a reviewable draft; zero critical conflicts

The assessment examined all 12 findings and 48 questions, their candidate
fields and 12 artifacts, six proposed functions, candidate relationships,
source limits and all eight service sections. It introduced no new facts or
findings and admitted no result from either waived provider.

The strongest boundary challenge was whether a multipart volume with many
time-dependent records should be an aggregate or event. Stable feature identity
and separately referenced contributors support entity here. Records and
geometry components do not displace the persistent root. No legacy alias or
known relationship-ledger edge requires reconciliation; proposed bindings
remain optional and unratified.

Classification is scoped, and no universal class or controlling unit is
required. Regulatory category, UAS zone, class and permission remain distinct.
The volume and authority questions do not infer territorial rights from
geometry or services. Regional rules remain qualified, and source authority
does not make every proposed local field normative.

Horizontal provenance and vertical references survive projection. Unit scaling
cannot substitute for terrain, pressure or datum evidence. Geometry dependency
cycles, incompatible references and missing conditions cause refusal or an
unknown result. No conversion or trajectory-checking implementation is claimed.

Temporal questions distinguish lifetime, permanent and temporary changes,
correction, schedule, allocation plan and status report. Unknown activation is
not inactive; future publication, chart appearance or the highest sequence
number does not establish current applicability. The mixed AIXM versions are
explicit conceptual references, with implementation and compatibility held.

All functions are proposed local record operations. The context-view operation
can return unknown and cannot authorize flight, navigation or activation.
Access control covers records, while use constraints concern the volume;
these meanings of access are not conflated. Version history is bounded by
retention and lawful disposition, and local deletion has no external legal
effect. Role-based stewardship assigns no commercial owner.

Candidate nested fields and proposed quality checks are not executable instance
schemas or tested algorithms. Missing full standards, current aeronautical
data, jurisdiction profiles and certification are disclosed limitations.
They are holds compatible with a reviewable research draft, not proof of
operational readiness. Eight browser source readings and zero direct HTTP
attempts must not be recast as eight verified live status checks. The source
checker is a coordinator handoff, not completed verification.

The plan records 14 dispositions, four substantive publication holds and three
deferred research items. Independent external review remains absent.
'''.format(result_hash=freeze['sha256']['codex.result.json'],pack_hash=freeze['sha256']['audit-evidence-pack.json'])
(HERE/'no-tools-audit.md').write_text(memo,encoding='utf-8')
manifest=dict(contract_version='1.0.0',model_id='WM-PLC-008',provider='codex',provider_model='local Codex self-audit',provider_mode='single-provider-waiver',active_providers=['codex'],waived_providers=['claude','grok'],started_at=freeze['frozen_at'],completed_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),tools_enabled=[],status='complete',return_code=0,input_sha256=digest(HERE/'audit-evidence-pack.json'),output='synthesis-plan.json',output_sha256=digest(HERE/'synthesis-plan.json'),audit_memo='no-tools-audit.md',audit_memo_sha256=digest(HERE/'no-tools-audit.md'),independent_external_review=False,method='Separate local no-tools semantic assessment, then serialization and PLAN_SCHEMA validation using tools/adjudicate_model_research.py. Its external-provider CLI was not invoked under the owner override.')
write('adjudication-run.manifest.json',manifest)
print('Frozen evidence intact. Local adjudication plan valid against repository PLAN_SCHEMA; zero critical conflicts.')
