"""Serialize the completed no-tools assessment, then validate its frozen plan."""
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
def read(name): return json.loads((HERE/name).read_text(encoding='utf-8'))
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value): (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
freeze=read('audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, f'Frozen evidence changed: {name}'
decisions=[
('Subject root','accepted','A bounded physical subject or delimited monitoring domain can maintain entity identity while extents and observations change. The registry standalone-mm value describes the record plane, not a subject-kind enum. No universal global aggregate is implied.'),
('Registry relations and legacy','qualified','The frozen ledger is empty and no legacy alias or specification is registered. Candidate neighbor references are optional proposals, not approved relations or hard runtime dependencies.'),
('Supplement authority','rejected as evidence','The unreviewed supplement supplies leads only. Its permafrost, glacier identifier, hydrology and implied impact simplifications are qualified or excluded in the admitted draft.'),
('Identity across inventory releases','accepted','Subject identity, outline identity, product identity and inventory release remain distinct. GLIMS glacier IDs do not become unique outline keys; RGI release changes need a crosswalk, and split or merge ambiguity blocks automatic continuity.'),
('Geometry and observation absence','accepted','The geometry finding separates fixed monitoring domains from changing cover and explicitly distinguishes unknown, empty and physically disappeared states. Overlap questions prevent blind addition of snow, ice and regional domains.'),
('Mass balance and dynamics','qualified','The land-ice findings distinguish surface and total mass balance, volume and mass, rate and cumulative values, and grounded and floating conditions. Conversion assumptions, unsampled areas and causal uncertainty remain visible.'),
('Sea ice quantities and operational use','accepted','Concentration, area, extent and thickness are distinct. Thresholds belong to products and profiles. The local functions neither certify ice safety nor turn regional retrievals into operational permissions.'),
('Inland ice depth','deferred','The frozen WMO scope supports inclusion of lake and river ice. The draft only asks for qualified observations and external advisories; detailed transition criteria, ice-jam processes and safety profiles remain expressly incomplete.'),
('Snow storage and substrate','qualified','Depth, water equivalent and area remain distinct, with density evidence required for conversions. Snow-on-ice and precipitation links do not transfer meteorological lifecycle or permit double counting.'),
('Permafrost classification','accepted','Duration and temperature define the proposed permafrost classification. A single observation or mapped probability cannot establish the thermal history. Ground-ice content, maximum seasonal thaw and velocity require their own evidence.'),
('Observation and time-series interpretation','accepted','Measurement, retrieval, reconstruction and simulation remain separate classes. Methods, baseline, support and uncertainty must be compatible; unknown covariance and sensor changes can justify refusal rather than a trend.'),
('Timestamps and source calendars','accepted','The administrative RFC 3339 requirement is explicitly limited by preservation of original coarse precision and source calendars. No year-only date or 360-day calendar is silently converted into an exact civil instant.'),
('Operations and external authority','accepted as proposals','The six functions produce local references, assertions, comparisons, mappings and revisions only. Preconditions and refusal outcomes limit them. Climate attribution, warning issuance, hydrological operations and physical interventions remain externally mastered.'),
('Custody, access and disposal','accepted with policy dependency','Data stewardship is separated from physical ownership. Artifact restrictions, licenses, retention holds and minimal lawful tombstones reconcile lineage with payload disposal. The adopting policy owns execution and external masters are not deleted.'),
('Instance schemas and source assurance','deferred','Optional answer groups and proposed mappings are research candidates, not executable instance validation. Ten browser-readable documents support selected claims; direct HTTP status and complete current-version verification remain unmeasured. The local audit adds no external review.')
]
plan={'base_provider':'codex','confidence':'medium','coverage_claim':'Source-grounded reviewable draft of bounded cryosphere subjects and qualified observations, with component and operational limits, proposed governance, and no claim of independent review or universal completeness.','boundary_decision':{'entry_kind':'entity','status':'accepted','rationale':'The local root is one bounded physical cryosphere subject or explicitly delimited monitoring domain, with stable identity and separately versioned observation assertions. The registry standalone-mm field is a record-plane classification. Product, station, inventory and downstream assessment lifecycles remain external.'},'add_findings':[],'add_functions':[],'merge_service_layers':True,'decisions':[dict(concept=c,disposition=d,rationale=r) for c,d,r in decisions],'critical_conflicts':[],'publication_holds':['Independent external review is absent under the owner-authorized single-provider waiver. Claude and Grok were skipped with zero attempts; this separate local Codex no-tools self-audit is not independent second-provider review.','Live source and version verification remains incomplete. Selected browser text was reviewed for ten admitted URLs. Direct HTTP checks were not attempted under the owner-reported sandbox block: zero attempts, zero measured HTTP 200 responses, and no measured response status. Coordinator checks, source snapshots and exact version verification remain pending.','Scientific component and regional applicability review remains incomplete, especially inland ice, iceberg, sea-ice physical properties, snow microstructure, firn corrections and subsea permafrost. No forecast, climate attribution, carbon or sea-level budget, operational safety or warning authority is certified.','Nested instance schemas, pinned neighbor bindings, CF mappings, uncertainty propagation and adversarial conformance fixtures remain unimplemented. Structural research validation does not establish runtime or scientific product conformance.'],'deferred_research':['Restore independent external review before any canonical or publishable-draft promotion.','Run the supplied source checker outside the sandbox and verify versions, archived evidence, licenses and claim support; HTTP success alone is insufficient.','Develop component-specific profiles and fixtures for outline splits, overlapping cover, missing data, sensor breaks, mass conversion, permafrost duration, coarse times and nonstandard calendars.','Pin and test nested schemas, neighbor bindings and CF projections, including information-loss and permission checks.']}
Draft202012Validator(PLAN_SCHEMA).validate(plan)
assert not plan['add_findings'] and not plan['add_functions'] and plan['confidence']!='high'
write('synthesis-plan.json',plan)
memo='''# Separate local no-tools adversarial audit

- Model: WM-EAR-006, sequence 379
- Auditor: Codex local self-audit, not an independent provider
- Assessment mode: separate semantic phase after freeze; no browsing, commands,
  file reads or other tools during assessment; no new facts added
- Outcome: reviewable draft accepted with zero critical conflicts

The assessment considered all 12 findings, 48 questions, 6 proposed functions,
all composition references, eight service sections and declared omissions.
The root can be an entity because the bounded physical subject or monitoring
domain persists separately from changing extents and product revisions. This
does not establish a single global cryosphere object or physical ownership.
The empty registry relation ledger grants no approved neighbor binding.

Identity was the strongest challenge: cross-release RGI IDs and non-unique
GLIMS glacier IDs cannot support automatic outline equivalence. The questions
and registration preconditions preserve releases, analysis identifiers and
unresolved splits. Geometry absence is not zero ice. Area, extent, thickness,
mass, volume and water equivalent remain distinct quantities.

Permafrost duration cannot be inferred from a snapshot; ground ice and thermal
classification are separate. Surface balance does not become total balance.
Snow over ice does not create two independent masses for blind aggregation.
Comparisons preserve method breaks, original calendar, coarse time precision,
unknown uncertainty correlations and simulated-versus-observed status.

Inland ice is shallower than the glacier and permafrost coverage. The pack
explicitly defers its detailed profiles, so the broad inclusion and limited
questions are not a claim of an implemented observation standard. The same
limit applies to iceberg and specialist material properties.

Local operations change research records only. External forecasts, warnings,
infrastructure approvals and physical interventions are not implemented or
authorized. Access and disposal depend on the adopting policy; immutable
revision metadata cannot justify indefinite retention of restricted payloads.

Candidate object groups do not make executable instance schemas. Browser text
access is not a direct HTTP result, full version audit or independent review.
These are publication holds, not unresolved contradictions blocking a public
reviewable research draft. Fifteen concrete dispositions are serialized in
synthesis-plan.json; no waived-provider additions are admitted.
'''
memo += '\nFrozen result SHA-256: '+freeze['sha256']['codex.result.json']+'\n\nFrozen evidence-pack SHA-256: '+freeze['sha256']['audit-evidence-pack.json']+'\n'
(HERE/'no-tools-audit.md').write_text(memo,encoding='utf-8')
write('adjudication-run.manifest.json',{'contract_version':'1.0.0','model_id':'WM-EAR-006','provider':'codex','provider_model':'local Codex self-audit','provider_mode':'single-provider-waiver','active_providers':['codex'],'waived_providers':['claude','grok'],'started_at':freeze['frozen_at'],'completed_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'tools_enabled':[],'status':'complete','return_code':0,'input_sha256':digest(HERE/'audit-evidence-pack.json'),'output':'synthesis-plan.json','output_sha256':digest(HERE/'synthesis-plan.json'),'audit_memo':'no-tools-audit.md','audit_memo_sha256':digest(HERE/'no-tools-audit.md'),'independent_external_review':False,'method':'Separate no-tools semantic assessment, then tool-assisted serialization and PLAN_SCHEMA validation using tools/adjudicate_model_research.py. Its external-provider CLI was not invoked.'})
print('Frozen evidence intact; local adjudication plan valid; zero critical conflicts.')
