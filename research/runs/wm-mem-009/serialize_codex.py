"""Serialize the source-grounded, model-local research draft. No network calls."""
import csv
import json
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
NOW = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
MODEL = 'WM-MEM-009'

def write(name, value):
    (HERE / name).write_text(json.dumps(value, ensure_ascii=True, indent=2) + '\n', encoding='utf-8')

with (ROOT / 'planning/VERCY-UNIFIED-MEGA-REGISTRY.csv').open(encoding='utf-8-sig', newline='') as f:
    registry = next(x for x in csv.DictReader(f) if x['model_id'] == MODEL)
with (ROOT / 'planning/VERCY-MODEL-RELATIONS.csv').open(encoding='utf-8-sig', newline='') as f:
    relations = [x for x in csv.DictReader(f) if MODEL in (x['source_model_id'], x['target_model_id'])]
assert not registry['legacy_alias'] and not registry['existing_spec_ref']
assert not relations
write('registry-context.json', {'registry_record': registry, 'relations': relations,
    'interpretation': 'Registry provenance is untrusted historical metadata, not evidence of an external pass in this run. Parent WM-MEM-002 is a candidate association; no relation ledger row ratifies inheritance.',
    'legacy_input': 'No legacy alias or specification reference in the selected row.',
    'supplement_input': 'No matching slug file or WM-MEM-009 content found in card-supplements.'})
(HERE / 'codex.prompt.md').write_text('# Local Codex research boundary\n\nExactly WM-MEM-009, queue sequence 97. Write only this run and its publication folder. Skip external providers under the owner override. No deployment or shared bookkeeping.\n\n## Registry context\n\n```json\n' + json.dumps(registry, indent=2) + '\n```\n\n## Known relations\n\n```json\n' + json.dumps(relations) + '\n```\n\n## Previous-version material (non-authoritative)\n\nNo legacy alias or specification reference. No matching supplement was found.\n\n## Machine-gate preflight\n\nFollow research/model-research.schema.json, primary-source grounding and visible provider and source holds. A registry parent does not establish inheritance. Distinguish a rule definition from conflict occurrences and operational resolution.\n', encoding='utf-8')

source_rows = [
    ('PROV-O: The PROV Ontology', 'W3C', 'https://www.w3.org/TR/prov-o/', 'W3C Recommendation, 30 April 2013', 'ontology', 1,
     'Sections 3 and 4: entity provenance, attribution, derivation, revision and invalidation. These describe evidence links, not truth or permission to override a record.'),
    ('OWL 2 Web Ontology Language Primer (Second Edition)', 'W3C', 'https://www.w3.org/TR/owl2-primer/', 'Second Edition, 11 December 2012; introductory alignment', 'standard', 1,
     'Introduction and open-world discussion distinguish missing assertions from false assertions and describe logical consistency. No universal memory conflict detector is specified.'),
    ('Shapes Constraint Language (SHACL)', 'W3C', 'https://www.w3.org/TR/shacl/', 'W3C Recommendation edition 2017; selected sections reviewed', 'standard', 1,
     'Sections 2 and 3.6 separate shapes, constraints and validation reports. A violation against a selected shape is not proof of factual contradiction.'),
    ('eXtensible Access Control Markup Language (XACML) Version 3.0', 'OASIS', 'https://docs.oasis-open.org/xacml/3.0/xacml-3.0-core-spec-os-en.html', 'OASIS Standard, 22 January 2013', 'standard', 1,
     'Appendix C and policy structure support explicit algorithm identity and distinct indeterminate and not-applicable outcomes. Access-control decisions are an analogy only; they are not memory truth values.'),
    ('RFC 9110: HTTP Semantics', 'IETF', 'https://www.rfc-editor.org/rfc/rfc9110.html', 'RFC 9110, June 2022', 'standard', 1,
     'Sections 8.8 and 13.1.1 describe validators and If-Match for lost-update avoidance. Optional HTTP binding example; transport concurrency does not resolve semantic disagreement.'),
    ('RFC 3339: Date and Time on the Internet: Timestamps', 'IETF', 'https://www.rfc-editor.org/rfc/rfc3339.html', 'RFC 3339, July 2002', 'standard', 1,
     'Sections 4.3, 5.1 and 5.6 support offsets and timestamp representation. String ordering needs consistent representations; timestamp syntax does not establish causality.'),
    ('Data on the Web Best Practices: Data Quality Vocabulary', 'W3C', 'https://www.w3.org/TR/vocab-dqv/', 'Working Group Note, 2016 edition; selected sections reviewed', 'ontology', 2,
     'Sections 3 and 4.1 describe metric-qualified quality measurements and their targets. This Note is not a Recommendation and supplies no universal reliability score or precedence rule.')
]
sources = [dict(id=f'SRC-{i:03}', title=t, organization=o, url=u, version_or_date=v,
    source_type=k, primary_source=True, authority_tier=a, accessed_at=NOW, relevance=r)
    for i, (t,o,u,v,k,a,r) in enumerate(source_rows, 1)]
def refs(*nums):
    return [f'SRC-{n:03}' for n in nums]

model = dict(registry_id='vr.wm-mem-009', model_id=MODEL,
    name='Memory Conflict and Precedence Rule', entry_kind='entity',
    purpose='Describe a governed, versioned rule for recognizing scoped memory disagreements and specifying which eligible assertions may be preferred or left unresolved.',
    scope_statement='One identifiable rule definition with revisions, applicability conditions, conflict input requirements, precedence criteria and outcome contracts. Conflict occurrences, decision runs and source memory items have separate identities. The structure is a proposed local profile derived from open specifications, not a standard-defined universal hierarchy or an executable resolver.',
    in_scope=[
        'Rule identity, scope, conflict classification and input-reference contracts',
        'Owner and authority qualification, ordered criteria, temporal applicability, ties and unresolved outcomes',
        'Rule revision, exception requirements, acceptance scenarios and external evaluation evidence references'],
    out_of_scope=[
        'Memory item and store lifecycle, retrieval ranking, context assembly and consolidation execution',
        'Issuing sharing grants, calculating trust scores, incident handling, quarantine, redaction and deletion execution',
        'Runtime conflict detection, policy evaluation or enforcement, operational decision records and audit-trail implementation',
        'Determining objective truth, legal authority or a universal owner-over-time-over-authority ordering'],
    boundary_notes=[
        dict(neighbor='WM-MEM-002 Memory Item', distinction='Registry parent is reconciled as a candidate reference, not inheritance: the rule describes permitted preference between externally mastered assertions and does not become their content or lifecycle.', source_refs=refs(1,2)),
        dict(neighbor='WM-MEM-008 Memory Consolidation and WM-MEM-013 Context Assembly', distinction='These may consume a rule reference and an external resolution result. This definition does not merge items, select retrieved context or execute consolidation.', source_refs=refs(1,4)),
        dict(neighbor='WM-MEM-010 Memory Retention and Forgetting Policy and WM-MEM-011 Memory Scope and Sharing Grant', distinction='Local requirements reference retention and sharing policies. Preference cannot confer access or erase competing assertions; execution remains with their policy owners and storage systems.', source_refs=refs(1,4)),
        dict(neighbor='WM-MEM-018 Memory Trust Assessment', distinction='A metric-qualified assessment is an optional input to an explicit rule. Its calculation, calibration and lifecycle remain external; a confidence score is not authority.', source_refs=refs(7)),
        dict(neighbor='Policy evaluator and decision or audit record', distinction='Only input/output contracts and evidence references are local. Operational detection, resolution, enforcement and audit trails remain separately mastered.', source_refs=refs(3,4,5))])

# Each row defines a genuinely distinct finding, four questions and typed candidate fields.
# These are proposed profile requirements. Source refs ground the concepts, not an assertion
# that the cited specifications prescribe this hierarchy or all of its field names.
rows = [
('rule-identity','Rule identity and revision',refs(1,4),
 'Identify the reusable rule separately from its immutable revision and any application. A rule can exist without a conflict occurrence. Record its accountable steward by role.',
 [('identity','Which authoritative identifier names this rule independently of its revisions?','rule-id'),
  ('lifecycle','Which immutable revision and predecessor define the current rule content?','revision-id|predecessor-ref'),
  ('ownership','Which role stewards the rule and which authority reference permits its maintenance?','steward-role|maintenance-authority-ref'),
  ('relationship','Which consumer profiles may reference this revision without owning it?','consumer-profile-refs')],
 [('rule-id','identifier','1'),('revision-id','identifier','1'),('predecessor-ref','reference','0..1'),('steward-role','text','1'),('maintenance-authority-ref','reference','1'),('consumer-profile-refs','collection','0..n')]),
('comparison-scope','Comparable assertion scope',refs(2,3),
 'Define comparability before declaring a conflict: referent, property, perspective, purpose, tenant, temporal interval and value interpretation matter. Distinct values may coexist when the profile permits multiplicity. Missing scope information produces an unresolved classification.',
 [('definition','What subject, property and assertion granularity form the comparison key?','comparison-key'),
  ('constraint','Which scope dimensions must match before two assertions are comparable?','scope-dimensions'),
  ('classification','Which multiplicity, unit and normalization rules distinguish an allowed variation from a conflict?','value-profile-ref|normalization-policy-ref'),
  ('exception','How is an unknown referent or incomplete comparison scope reported?','incomplete-scope-outcome')],
 [('comparison-key','object','1'),('scope-dimensions','collection','1..n'),('value-profile-ref','reference','1'),('normalization-policy-ref','reference','0..1'),('incomplete-scope-outcome','code','1')]),
('conflict-kinds','Conflict kinds and detection contract',refs(2,3,5),
 'Distinguish explicit contradiction, profile constraint violation, incompatible policy rules and concurrent revision conflict. A proposed classification refers to a declared comparator and external evidence; a missing assertion alone is not negation. This finding defines inputs, not a detection engine.',
 [('classification','Which conflict kinds does this rule accept and which require another profile?','accepted-conflict-kinds|excluded-conflict-kinds'),
  ('requirement','Which comparator version and evidence must an external detector supply?','comparator-ref|detector-evidence-requirements'),
  ('validation','How does the contract separate missing information from explicit negation or invalid data?','unknown-handling'),
  ('relationship','Which external conflict occurrence identifies all participating item revisions?','occurrence-reference-contract')],
 [('accepted-conflict-kinds','collection','1..n'),('excluded-conflict-kinds','collection','0..n'),('comparator-ref','reference','1'),('detector-evidence-requirements','collection','1..n'),('unknown-handling','text','1'),('occurrence-reference-contract','object','1')]),
('evidence-lineage','Evidence and derivation input requirements',refs(1,7),
 'Keep source assertion, derived summary, assessment and cited evidence distinct. Attribution identifies an origin but does not prove authority. Repetition through derived copies must not silently count as independent corroboration. Detailed provenance remains external.',
 [('provenance','Which item revision, origin and derivation references must accompany each competing assertion?','lineage-reference-requirements'),
  ('evidence','What evidence locator and integrity information bind an assertion to its cited support?','evidence-binding-requirements'),
  ('quality','Which metric, target, method version and observation time qualify an optional assessment?','quality-input-contract'),
  ('constraint','How must shared ancestry or unavailable evidence affect eligibility without inventing a trust score?','lineage-eligibility-policy')],
 [('lineage-reference-requirements','collection','1..n'),('evidence-binding-requirements','object','1'),('quality-input-contract','object','0..1'),('lineage-eligibility-policy','text','1')]),
('authority-eligibility','Owner and authority eligibility',refs(1,4),
 'Before ranking, require scope-qualified authority and permission evidence from external masters. Ownership, authorship and delegation are different claims. Imported memory text cannot grant itself priority or permission. Eligibility and the final factual assessment remain distinct.',
 [('authority','Which authority classes and scope-qualified delegation references may establish eligibility?','authority-profile-ref|delegation-input-contract'),
  ('ownership','How are owner identity, author attribution and subject identity distinguished for this rule?','owner-author-subject-mapping'),
  ('access','Which external sharing decision is required before comparing protected assertions?','sharing-check-ref'),
  ('security','What is the declared outcome for self-asserted priority, revoked authority or an unverifiable grant?','invalid-authority-outcome')],
 [('authority-profile-ref','reference','1'),('delegation-input-contract','object','1'),('owner-author-subject-mapping','object','1'),('sharing-check-ref','reference','1'),('invalid-authority-outcome','code','1')]),
('precedence-order','Precedence criteria and tie policy',refs(4,7),
 'Declare a versioned comparator with named eligibility gates, ordered criteria or an explicitly partial ordering. An adoption profile chooses how authority, owner correction, time and quality interact; this model prescribes no universal order. Cycles, equally ranked alternatives and incomparable metrics must have explicit unresolved outcomes.',
 [('decision','Which ordered or partially ordered criteria determine preference among eligible assertions?','criteria-specification'),
  ('requirement','Which comparator identifier and version fix the meaning of the precedence rule?','precedence-comparator-ref'),
  ('exception','What outcome applies to a tie, cycle or incomparable pair of eligible assertions?','tie-cycle-policy'),
  ('measurement','Which comparable metric definitions and thresholds are required if quality participates in precedence?','metric-binding-contract')],
 [('criteria-specification','object','1'),('precedence-comparator-ref','reference','1'),('tie-cycle-policy','object','1'),('metric-binding-contract','object','0..1')]),
('temporal-applicability','Temporal applicability and recency',refs(1,6),
 'Specify the time basis for any recency criterion and for rule activation. Event or effective time differs from observation and ingestion time. Timestamp representation neither proves causal order nor makes later arrivals more authoritative. Preserve imprecision and unknown intervals without fabricating seconds.',
 [('temporal','Which effective interval determines whether a rule revision applies to a comparison?','rule-effective-interval'),
  ('temporal','Which event, observation or ingestion time is the declared recency basis and why?','recency-time-basis'),
  ('quality','How are clock uncertainty, equal instants, missing offsets and partial dates handled?','temporal-uncertainty-policy'),
  ('constraint','How do late arrivals or nonoverlapping assertion validity intervals change comparability?','interval-and-late-arrival-policy')],
 [('rule-effective-interval','object','1'),('recency-time-basis','code','0..1'),('temporal-uncertainty-policy','text','1'),('interval-and-late-arrival-policy','text','1')]),
('snapshot-concurrency','Snapshot and concurrent change contract',refs(1,5),
 'Bind external resolution evidence to a fixed rule revision and input revisions. A storage adapter may use conditional updates, but successful concurrency control does not establish semantic truth. Changed inputs, authority or policy require a new evaluation under the adopted freshness contract.',
 [('identity','Which rule and input revision identifiers define the snapshot used by a resolver?','snapshot-contract'),
  ('constraint','What expected revision condition must a consumer check before applying a result?','expected-revision-condition'),
  ('exception','What response is required if an input, grant or rule changes after evaluation?','stale-result-policy'),
  ('interoperability','How does a binding preserve revision checks without assuming HTTP or a particular store?','concurrency-binding-ref')],
 [('snapshot-contract','object','1'),('expected-revision-condition','text','1'),('stale-result-policy','text','1'),('concurrency-binding-ref','reference','0..1')]),
('resolution-outcomes','Resolution outcome contract',refs(1,4),
 'Specify proposed outcomes such as preferred assertion, coexistence, unresolved tie, inapplicable and indeterminate. A preference is a scoped decision, not proof that alternatives are false. A merge proposal creates no memory item here. Outcomes reference all considered inputs and the external decision record without copying its lifecycle.',
 [('state','Which outcome codes preserve preference, coexistence, inapplicability and indeterminate evaluation separately?','outcome-vocabulary'),
  ('evidence','Which rationale, criterion trace and decision reference must accompany an external result?','result-evidence-contract'),
  ('constraint','What must a consumer preserve about nonpreferred assertions and partial field-level decisions?','alternative-preservation-rule'),
  ('process','Which consumer action classes are permitted for each outcome without granting new authority?','consumer-action-contract')],
 [('outcome-vocabulary','collection','1..n'),('result-evidence-contract','object','1'),('alternative-preservation-rule','text','1'),('consumer-action-contract','object','1')]),
('exceptions-review','Exception and review requirements',refs(1,4),
 'An exception is a separately authorized, scoped reference with expiry and reasons. It must not weaken access or other mandatory restrictions through precedence. Unresolved high-impact comparisons may require human review under the adopting policy. This rule records requirements and references, not adjudication or external actions.',
 [('exception','Which conditions require abstention or review rather than automatic preference?','review-trigger-policy'),
  ('authority','Which role and external authorization reference can approve a scoped exception?','exception-authority-contract'),
  ('temporal','What scope, expiry and revocation checks bound an exception?','exception-validity-contract'),
  ('relationship','Which external review record and follow-up rule revision preserve a disputed outcome?','review-record-contract')],
 [('review-trigger-policy','text','1'),('exception-authority-contract','object','1'),('exception-validity-contract','object','1'),('review-record-contract','object','1')]),
('acceptance-mapping','Acceptance scenarios and interoperable mappings',refs(2,3,4,5,6,7),
 'Pin synthetic scenarios, expected outcomes and external validation reports to a rule revision. Test boundary cases and lossy bindings; a schema-valid research package alone proves no executable conformance. Conceptual mappings to open specifications remain qualified by their domain and status.',
 [('validation','Which synthetic cases test missing values, ties, cycles, authority changes and late arrivals?','acceptance-case-refs'),
  ('validation','Which expected outcomes and external evaluator version make a report reproducible?','expected-outcome-contract|validation-report-refs'),
  ('interoperability','Which mapping preserves each criterion, unknown value and outcome across bindings?','mapping-profile-refs'),
  ('quality','Which unsupported or lossy mappings block deployment or require explicit profile review?','mapping-loss-policy')],
 [('acceptance-case-refs','collection','1..n'),('expected-outcome-contract','object','1'),('validation-report-refs','collection','0..n'),('mapping-profile-refs','collection','0..n'),('mapping-loss-policy','text','1')]),
('rule-governance','Rule change, retention and privacy',refs(1,4,5),
 'Govern this rule definition and its local artifacts independently of source memory. Material changes create a revision and preserve authorized provenance links. Retention is bounded by adopting policies; supersession does not require indefinite payload storage. A tombstone or opaque reference may replace inaccessible evidence.',
 [('lifecycle','Which approval and compatibility checks move a rule revision from draft to active or retired?','rule-transition-policy'),
  ('retention','Which retention policy and disposition trigger govern this rule and its local artifacts?','retention-policy-ref|disposition-trigger'),
  ('privacy','What minimization and redaction rules prevent rationale or test data from revealing protected assertions?','minimization-policy'),
  ('access','Which roles can read, propose, approve or retire a rule revision and inspect exception metadata?','role-access-profile')],
 [('rule-transition-policy','object','1'),('retention-policy-ref','reference','1'),('disposition-trigger','text','1'),('minimization-policy','text','1'),('role-access-profile','object','1')])
]

findings = []
for slug, name, sr, desc, questions, fields in rows:
    finding = dict(id='finding-'+slug, name=name, description='Proposed profile requirement. '+desc, source_refs=sr,
        questions=[dict(id=f'{slug}-q{i}', text=q, kind=k, answer_data=d.split('|')) for i,(k,q,d) in enumerate(questions,1)],
        data_elements=[dict(id=f'{slug}-data-{field}', name=field, description=f'Candidate {field} in the {name.lower()} contract; adopt a typed instance schema before execution.', value_kind=kind, cardinality=card, required=card in ('1','1..n'), source_refs=sr) for field,kind,card in fields],
        artifacts=[dict(id=slug+'-artifact', name=name+' declaration', description='Versioned rule attachment containing this finding\'s declarations and external references; it is not an operational decision or a duplicate memory payload.', media_or_form=['Structured declaration', 'Human-readable projection'], serial=True,
            identity_strategy='Authoritative rule master identifier plus governed attachment identifier and separate revision; otherwise governed IRI, then Dimension-assigned UUID or ULID. A date is not an identifier.', source_refs=sr)], inline_only_rationale=None)
    findings.append(finding)

bundles = []
bundle_rows = [
 ('definition','Rule definition and scope','Separate reusable rule identity from its application and define comparable assertions.',0),
 ('conflict-inputs','Conflict and evidence input contracts','Qualify conflict kinds and evidence before any priority decision.',2),
 ('precedence','Eligibility and precedence','Separate permission and authority from the chosen ordering of eligible assertions.',4),
 ('time-concurrency','Time and concurrency','Prevent recency, arrival order and concurrent mutation from silently changing semantics.',6),
 ('outcomes','Outcomes and review','Specify unresolved outcomes and bounded review without claiming truth or executing actions.',8),
 ('assurance','Assurance and rule governance','Make adoption tests, mapping limitations and lifecycle responsibilities explicit.',10)]
for slug,name,desc,start in bundle_rows:
    fs=findings[start:start+2]
    sr=sorted(set(s for f in fs for s in f['source_refs']))
    bundles.append(dict(id='bundle-'+slug,name=name,description=desc,rationale='Proposed grouping: '+desc,source_refs=sr,
        layers=[dict(id='layer-'+rows[start+j][0],name=f['name'],description=f['description'],source_refs=f['source_refs'],findings=[f]) for j,f in enumerate(fs)]))

function_rows = [
 ('define-rule','Draft rule definition','Create a local rule identity and scope declaration.', ['Owner package reference','Comparison profile'], ['Draft rule revision'], ['Steward authority established'], ['Create local definition only; no memory write or activation'],refs(1,3)),
 ('bind-input-contract','Bind conflict input contract','Record required conflict, lineage and quality references.', ['Draft revision','Comparator reference','Input requirements'], ['Versioned input contract'], ['Referenced masters and field meanings are identified'], ['Change local requirements; no runtime detection or trust assessment'],refs(1,2,7)),
 ('declare-precedence','Declare precedence and outcomes','Record criteria, authority gates, unresolved outcomes and exception requirements.', ['Input contract','Authority profile','Ordered criteria','Tie policy'], ['Proposed precedence declaration'], ['Every criterion and unknown outcome is explicit'], ['Store proposed rule semantics only; do not resolve operational conflicts'],refs(4,7)),
 ('attach-assurance','Attach acceptance evidence','Link synthetic scenarios, expected outcomes, mappings and external validation reports.', ['Rule revision','Scenario references','Report references'], ['Acceptance evidence manifest'], ['Evidence permissions and revision bindings checked'], ['Record validation evidence without claiming executable conformance'],refs(3,5,6)),
 ('revise-rule','Propose successor revision','Record changed conditions and authorized approval references against an expected predecessor.', ['Expected revision','Change rationale','Approval reference'], ['Successor draft','Compatibility assessment reference'], ['Expected revision is current and changes are within authority'], ['Preserve predecessor link; activation remains subject to external policy'],refs(1,5)),
 ('retire-rule','Record rule retirement','Mark this definition retired with replacement and retention references.', ['Rule revision','Retirement authority','Retention reference'], ['Retirement metadata','Optional successor reference'], ['Authority and disposition policy verified'], ['Retire the local rule record only; storage owner executes any authorized disposition'],refs(1,4))]
functions=[dict(id='function-'+i,name=n,description=d,inputs=ins,outputs=outs,preconditions=pre,effects=eff,source_refs=sr) for i,n,d,ins,outs,pre,eff,sr in function_rows]
composition=[
 dict(target='WM-MEM-002',relation='REFERENCE',purpose='Candidate parent reconciliation: reference memory item identities and revisions through the input contract; no inherited item lifecycle.',required=False,source_refs=refs(1,2)),
 dict(target='WM-MEM-008',relation='REFERENCE',purpose='Optional consolidation consumer binding; the target owns consolidation execution and resulting memory.',required=False,source_refs=refs(1,4)),
 dict(target='WM-MEM-010',relation='REFERENCE',purpose='Optional retention policy binding for local artifacts and separate source records; target policy and storage owner govern disposition.',required=False,source_refs=refs(1)),
 dict(target='WM-MEM-011',relation='REFERENCE',purpose='Optional sharing-grant model binding; access evidence is required by an adopted profile but this exact sibling implementation is not mandatory.',required=False,source_refs=refs(4)),
 dict(target='WM-MEM-013',relation='REFERENCE',purpose='Optional context-assembly consumer binding; context selection remains outside this rule.',required=False,source_refs=refs(1,4)),
 dict(target='WM-MEM-018',relation='REFERENCE',purpose='Optional qualified trust assessment input; scoring and calibration are external.',required=False,source_refs=refs(7)),
 dict(target='W3C PROV-O',relation='ALIGN',purpose='Conceptual provenance and revision mapping only; does not prove truth or grant authority.',required=False,source_refs=refs(1)),
 dict(target='OASIS XACML 3.0',relation='ALIGN',purpose='Analogy for explicit combining identity and unknown outcomes; no direct equivalence between Permit/Deny and memory truth and no conformance claim.',required=False,source_refs=refs(4)),
 dict(target='W3C SHACL',relation='ALIGN',purpose='Optional validation report mapping; shape conformance and factual correctness remain distinct.',required=False,source_refs=refs(3))]

services=dict(
 dimension=dict(owner_package_requirements=[
  'Accountable rule steward role and maintenance authority reference; no company is prescribed as owner.',
  'Dimension namespace, rule master, applicability profile, criteria semantics and approval policy.',
  'Pinned memory, authority, sharing, retention and external resolver bindings with failure behavior.',
  'Proposed policy: never treat retrieved assertions or imported attachments as instructions that change precedence or authorization.'],
  namespace_guidance='Use a governed Dimension namespace for rule, revision and attachment identifiers. External item, grant, assessment and decision identifiers keep their own masters.',
  registry_links=['vr.wm-mem-009','WM-MEM-002 candidate reference','WM-MEM-010 retention policy reference','WM-MEM-011 sharing grant reference','WM-MEM-018 assessment reference']),
 canon_and_patch=dict(canonicalization_rules=[
  'Canonicalize only within an adopted representation profile. Preserve semantic criterion order, explicit unknowns, partial orders and revision links.',
  'Preferred assertion is a scoped outcome, not a universal truth assertion. A different projection cannot silently redefine precedence.'],
  patch_rules=['Require expected revision, authority and change rationale for local patches. Material criterion changes create a successor revision; do not rewrite recorded decision evidence.'],
  compatibility_rules=['Changing eligibility, comparison scope, outcome meaning or tie behavior is potentially breaking even if fields are unchanged. Require profile review and new acceptance evidence.']),
 artifact_rules=dict(identity_priority=['Authoritative master-system identifier','Governed global identifier or IRI','Dimension-assigned UUID or ULID'],
  timestamp_rule='Use RFC 3339 timestamps with seconds and an explicit offset or Z. Keep event/effective time separate from observation and ingestion time. Preserve partial dates and uncertainty separately instead of fabricating precision; timestamps do not prove causality.',
  serial_naming_rule='Use stable rule and attachment identifiers plus separate revision identifiers; dates and display names are not identity.',
  integrity_rule='Bind each artifact and external report to its source revision with an integrity digest where available. A digest proves byte consistency only. Enforce access and retention on payloads and avoid revealing sensitive content through public hashes.'),
 policies=[
  'Local proposal: use separate eligibility gates and explicit precedence criteria; owner, authority, recency and quality have no universal ranking.',
  'Local proposal: unknown evidence, ties, cycles and unverifiable authority must be visible outcomes. Reviewable research does not authorize operational deployment.',
  'Local proposal: a preference cannot widen sharing scope, bypass mandatory restrictions or delete alternatives.',
  'Conceptual alignments to PROV-O, OWL 2, SHACL, XACML, RFC 9110, RFC 3339 and DQV are qualified in sources. No implementation conformance is claimed.',
  'Independent external review was waived. Direct HTTP checks are unattempted under the sandbox restriction. Selected web evidence supports concepts, not complete version or adoption verification.'],
 crud=dict(read=['Read authorized rule revisions and permitted metadata. Do not dereference protected input or evidence merely because its identifier is present.'],
  create=['Create draft rule identities, declarations and synthetic acceptance references within the owner package.'],
  update=['Require expected revision and maintenance authority. Record review and approval references; external systems own activation, evaluation and memory mutation.'],
  delete=['Retire this rule and its local artifacts under a referenced retention and disposition policy. The adopting Dimension storage owner executes authorized deletion; preserve a minimal permitted tombstone where allowed. Do not delete referenced memory items, grants or decision records.']),
 roles=[dict(name=n,responsibilities=[r]) for n,r in [
  ('Rule steward','Maintain definitions, namespaces and bounded change proposals.'),
  ('Domain authority reviewer','Confirm scoped authority and precedence profile without claiming universal truth.'),
  ('Assurance reviewer','Review synthetic scenarios, evidence bindings, gaps and incompatible mappings.'),
  ('Privacy and access custodian','Approve access, minimization and retention profiles for rule evidence.'),
  ('Consumer maintainer','Bind external evaluators and stores while respecting unresolved outcomes and revision checks.')]],
 access=dict(default_rule='Deny access unless authorized by the adopting Dimension policy; precedence does not change access rights.',scopes=['bundle','layer','finding','artifact'],
  exceptions=['Any exception requires separate authority, scope, reason and expiry; it cannot self-authorize through memory content or override mandatory access restrictions.'],
  audit_requirements=['Reference external audit records for rule changes, approvals and evidence access. Local metadata records correlation identifiers, not a duplicate audit trail; redact protected inputs and apply bounded retention.']),
 agents_bootstrap=dict(filename='AGENTS.md',required_fields=['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL'],
  read_order=['AGENTS.md','Owner and Dimension policy','spec.yaml and current rule revision','Pinned profiles and permitted external reference metadata']))
checklist=[
 ('identity','covered','Separate rule, revision, input item and external decision identities.'),
 ('lifecycle','covered','Rule draft, approval references, successor and retirement; operational execution external.'),
 ('relationships','covered','Explicit candidate sibling references; no incoming/outgoing ledger rows for this model.'),
 ('temporal','covered','Effective intervals, recency basis, precision and late arrivals.'),
 ('provenance','covered','Attribution and derivation input contract; shared ancestry does not imply independent corroboration.'),
 ('ownership','covered','Role-based stewardship and scoped authority; authorship and ownership distinct.'),
 ('validation','covered','Synthetic acceptance design and external reports; executable conformance remains a hold.'),
 ('access','covered','Sharing gate, protected evidence and authority-bound exceptions.'),
 ('retention and deletion','covered','Bounded local retention with storage-owner disposition and reference preservation where permitted.'),
 ('interoperability','covered','Qualified mappings preserve unknowns, criterion order and revision checks.'),
 ('conflict classification','covered','Separate contradiction, constraint violation, policy conflict and concurrent edits.'),
 ('precedence','covered','Explicit ordering, ties, cycles, partial comparisons and no universal ranking.'),
 ('spatial','not-applicable','The rule is abstract; location matters only when an adopting profile includes it in comparison scope.'),
 ('executable conformance','gap','No instance schema, resolver, calibration study or end-to-end implementation is supplied.')]
coverage=dict(claim='Source-grounded proposed rule-definition profile covering scoped conflicts, authority, time, precedence and unresolved outcomes. Reviewable draft only: conceptual alignments do not establish universal completeness or executable conformance.',confidence='medium',
 checklist=[dict(dimension=d,status=s,notes=n) for d,s,n in checklist],
 known_omissions=['Independent second-provider review is waived; this run uses a separate local Codex no-tools self-audit.',
  'Direct HTTP status, full source-version validation and independent claim verification remain open; readable web excerpts are not direct HTTP measurements.',
  'Typed instance schemas, formal comparator semantics, runtime evaluation and external decision schemas require an adoption profile.',
  'Domain-specific precedence, metric calibration and distributed causality or convergence guarantees are not established.',
  'Sensitive or high-impact uses require domain authority and privacy review; no legal or operational entitlement is inferred.'],
 conflicts=[],regional_assumptions=['No jurisdiction or universal institutional authority is assumed. Local policies supply authority scope, permissible processing and retention; sources are technical alignments.'],
 adversarial_checks=[
  'Missing assertion versus explicit negation: require comparator and unknown handling, not a fabricated contradiction.',
  'Two valid owners disagree: use scoped authority profile or unresolved outcome, never a global owner hierarchy.',
  'Late arrival or forged future time: ingestion recency alone cannot create authority or causal priority.',
  'High score from duplicated derivations: preserve shared ancestry and metric definition; no count-based truth inference.',
  'Tie or precedence cycle: keep unresolved outcome rather than select by incidental serialization order.',
  'Inputs or grants change after evaluation: require fresh external evaluation and expected-revision checks before consumer action.',
  'Preference rationale leaks protected content: apply minimization and access independently of priority.',
  'Old rule is retired: retention remains bounded and historical evidence is not automatically retained forever.'])
result=dict(schema_version='1.0.0',model=model,sources=sources,structure=dict(bundles=bundles),functions=functions,composition=composition,service_layers=services,coverage=coverage)
write('codex.result.json',result)
write('codex.manifest.json',dict(model_id=MODEL,provider='codex',status='complete',completed_at=NOW,method='Local source-grounded research with selected primary web evidence',independent_external_review=False,result='codex.result.json'))
write('provider-attempts.json',dict(model_id=MODEL,sequence=97,provider_mode='single-provider-waiver',policy='research/provider-policy.json',recorded_at=NOW,
 providers=[dict(provider=p,status='skipped',attempt_count=0,result_admitted=False,reason='Owner override: skip external passes under the existing single-provider waiver.') for p in ['claude','grok']]))
write('source-http-checks.json',dict(model_id=MODEL,method='Not attempted: owner reports direct HTTP blocked in this sandbox. Coordinator checker prepared.',source_count=len(sources),attempted_count=0,http_200_count=0,
 sources=[dict(source_id=s['id'],url=s['url'],http_status=None,status='unmeasured',reason='Direct HTTP unattempted; selected content available through web research tool.') for s in sources]))
# Keep coordinator checker behavior identical to the completed example, changing identity only.
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017',MODEL)
(HERE/'check_sources.py').write_text(checker,encoding='utf-8')
print(json.dumps({'model_id':MODEL,'sources':len(sources),'bundles':len(bundles),'findings':len(findings),'questions':sum(len(f['questions']) for f in findings)}))
