"""Serialize the completed no-tools assessment and validate the repository plan schema."""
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
    assert digest(HERE/name)==expected, name
decisions=[
 ('Physical entity boundary','accepted','The root is one independently tracked material sample, with its context assertions. Sampling acts, metadata records and containers remain distinct. The registry standalone-mm value describes the record plane rather than the subject kind.'),
 ('Origin and representativeness','qualified','Unknown source is allowed explicitly. Sampling intent and evidence of representativeness are separate; neither a source link nor the word sample certifies coverage of a source lot or feature.'),
 ('Clinical ownership boundary','accepted with profile hold','The generic model records protected bindings and external restrictions while clinical subject identity and diagnostic lifecycle stay in WM-LIV-023. Shared physical identity resolution requires an adopting profile, not two rival master records.'),
 ('Incoming study relation','accepted','The frozen ledger has one incoming Research Study reference. The optional backlink does not mandate a study or assign protocol, cohort or study-result ownership to this specimen model. All findings and functions respect that boundary.'),
 ('Derivation and pooling','accepted with mapping hold','New independently tracked portions retain their own identities; a physical pool may have several parents. Typed derivation is distinct from metadata revision or grouping. SOSA and FHIR constraints are not declared universally interchangeable.'),
 ('Containers and location','accepted','Separate identifiers and effective containment intervals allow location changes without silent sample replacement. A multi-container association must not erase the separate identity of independently tracked portions; the profile must define granularity.'),
 ('Custody and admissibility','qualified','Dispatch and receipt are separate attestations and unresolved gaps remain visible. The supplement claim that custody decides evidential trust is rejected. No local signature, hash or complete-looking ledger is sufficient proof of authenticity or admissibility.'),
 ('Fitness and safety','accepted as scoped record assertions','Criteria, condition observations and reviewer decisions are separate. No universal storage threshold or automatic acceptance is introduced. Safety remains policy references and specialist escalation, without operational handling instructions.'),
 ('Quantity and reservations','accepted','Unknown is not zero; physical amount and reservations remain distinct. Units, basis and uncertainty are explicit. Proposed reconciliation refuses unresolved concurrency or unsupported measurement conversions and does not dispense material.'),
 ('Permission and analysis references','accepted','Possession and public metadata do not establish use authority. Tests, result interpretation and source-lot release remain outside this model. A result on one portion is not propagated to siblings without an external assessment.'),
 ('Disposition and record continuity','accepted with retention dependency','Physical destruction, record retirement and payload erasure are separate. The local operation only records evidence. Derivatives and external records need separate decisions; revision history is not a reason for indefinite retention of protected data.'),
 ('Data groups and operations','deferred for executable adoption','All 48 questions bind to candidate answer groups, but the optional object fields are not executable nested instance schemas. Six proposed operations have role, evidence and revision preconditions; fixtures and application implementations are absent.'),
 ('Source scope and provider status','limited and held','Eight admitted source entries provide selected primary evidence, not a universal laboratory or legal standard. Full OGC text was not retrieved; direct HTTP was not attempted. This Codex self-audit is a separate phase, not independent external research.')
]
holds=[
 'Independent external review is absent under the owner-authorized single-provider waiver. Claude and Grok were skipped with zero attempts. This separate local Codex no-tools self-audit is not an independent provider review.',
 'Live source and version verification remains incomplete. Browser content supported selected passages, but direct HTTP was not attempted under the owner-reported sandbox restriction; all eight statuses are unmeasured. Full OGC 20-082r4 retrieval failed due to size. Coordinator source checks and substantive version/applicability review remain required.',
 'Clinical, manufacturing, environmental and forensic adoption profiles require qualified review of material granularity, fitness criteria, custody, use authority, privacy, safety and retention. Voluntary US biospecimen guidance is not universal law; licensed ISO clause-level review was not performed.',
 'Nested instance schemas, pinned neighbor bindings, controlled vocabularies, quantity and time precision mappings, executable operations and adversarial conformance fixtures remain incomplete. No runtime, laboratory accreditation or standards-conformance certification is claimed.'
]
plan=dict(base_provider='codex',confidence='medium',coverage_claim='Source-grounded proposed model of one physical laboratory sample with qualified identity, lineage, custody, condition, quantity, authority and disposition assertions. Separate frozen no-tools self-audit completed. Independent review, source verification, adoption profiles and executable conformance remain holds; this is a noncanonical reviewable draft.',boundary_decision=dict(entry_kind='entity',status='accepted',rationale=decisions[0][2]),add_findings=[],add_functions=[],merge_service_layers=True,decisions=[dict(concept=c,disposition=d,rationale=r) for c,d,r in decisions],critical_conflicts=[],publication_holds=holds,deferred_research=['Restore independent external review before any canonical or publishable-draft promotion.','Verify direct source access and live revisions, complete OGC normative review and assess applicable licensed standards without treating HTTP success as claim verification.','Develop profile-specific mappings and fixtures for duplicate labels, unknown origin, pooled parents, lost samples, incomplete handoffs, contradictory quantities, restricted use and authorized disposition.','Resolve sample granularity and clinical identity bindings with neighboring model maintainers before operational adoption.'])
Draft202012Validator(PLAN_SCHEMA).validate(plan)
write('synthesis-plan.json',plan)
memo='''# Separate local no-tools adversarial audit

- Model: WM-MAT-005; queue sequence 320
- Auditor: Codex local self-audit, not independent external review
- Input: audit-evidence-pack.json and its freeze record
- Frozen result SHA-256: RESULT_HASH
- Frozen evidence pack SHA-256: PACK_HASH
- Method: separate semantic assessment after freeze, without browsing, commands,
  file reads or other tools during the assessment; no new facts added
- Serialization and schema validation occurred after that assessment
- Outcome: accept a noncanonical reviewable draft; zero critical conflicts

The audit considered all 12 findings, 48 questions, 12 artifacts, six proposed
functions, composition links, eight service sections and coverage omissions.
The physical entity boundary survives the strongest challenge: a collection
event, accession record, container and metadata revision are different things.
Aliquots and physically pooled material require distinct identities and typed
lineage. Grouped samples are not silently treated as one physical pool.

The incoming study reference does not transfer study ownership. Clinical
subject context, consent issuance, tests, analytical interpretations and lot
release remain externally mastered. Multi-container history cannot erase
independently tracked portions. Cross-profile identity granularity remains a
conformance task rather than an assertion of universal interchangeability.

Custody completeness does not establish authenticity, legal admissibility or
fitness. Condition observations and criteria are separate from use-specific
reviewer assessments. Unknown amount is not zero, reservations are not physical
consumption, and a revision token does not prove actual inventory. The local
record operations do not accept samples for testing or carry out handling.

Possession, a public accession and a requested test do not establish authority
for use or disclosure. Material disposition and record erasure have separate
evidence and policy dependencies. Retention rules qualify historical revision
preservation; parent retirement does not cause cascading destruction.

The optional candidate answer groups are deliberately not executable nested
schemas. No implemented operations or fixtures are claimed. Source support is
scoped, with biological evidence used only as qualified generic design input.
The absent full OGC reading, unpinned live pages and unmeasured HTTP statuses
cannot be promoted to verified conformance. The source-review memo counts six
named organizations without claiming six independent research passes.

The plan records 13 concrete dispositions, four substantive holds and four
deferred research items. No findings or functions from waived providers were
added. Confidence remains medium.
'''.replace('RESULT_HASH',digest(HERE/'codex.result.json')).replace('PACK_HASH',digest(HERE/'audit-evidence-pack.json'))
(HERE/'no-tools-audit.md').write_text(memo,encoding='utf-8')
write('adjudication-run.manifest.json',dict(contract_version='1.0.0',model_id='WM-MAT-005',provider='codex',provider_model='local Codex self-audit',provider_mode='single-provider-waiver',active_providers=['codex'],waived_providers=['claude','grok'],started_at=freeze['frozen_at'],completed_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),tools_enabled=[],status='complete',return_code=0,input_sha256=digest(HERE/'audit-evidence-pack.json'),output='synthesis-plan.json',output_sha256=digest(HERE/'synthesis-plan.json'),audit_memo='no-tools-audit.md',audit_memo_sha256=digest(HERE/'no-tools-audit.md'),independent_external_review=False,method='Separate local semantic assessment followed by serialization and PLAN_SCHEMA validation from tools/adjudicate_model_research.py. Its external-provider CLI was not invoked.'))
print('Frozen evidence intact; local no-tools audit plan conforms to repository PLAN_SCHEMA.')
