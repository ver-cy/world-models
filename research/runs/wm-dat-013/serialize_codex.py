"""Serialize the local WM-DAT-013 research proposal; no external provider calls."""
import csv
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
NOW = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def write(name, value):
    (HERE / name).write_text(json.dumps(value, ensure_ascii=True, indent=2) + '\n', encoding='utf-8')

def refs(*values):
    return [f'SRC-{n:03d}' for n in values]

# The hierarchy and operational rules are local design proposals informed by
# these sources, not requirements asserted by the cited specifications.
source_rows = [
    ('The RDF Data Cube Vocabulary', 'W3C', 'https://www.w3.org/TR/2014/REC-vocab-data-cube-20140116/', 'Recommendation, 2014-01-16', 'standard', 1, 'Sections 5-8 and 11 distinguish dimensions, measures, attributes and observations. Section 8.4 explicitly leaves aggregation operations unspecified.'),
    ('Data on the Web Best Practices: Data Quality Vocabulary', 'W3C', 'https://www.w3.org/TR/2016/NOTE-vocab-dqv-20161215/', 'Working Group Note, 2016-12-15', 'ontology', 2, 'Sections 4.1-4.2 distinguish a quality metric from its measurement and expected datatype. This is an analogy for business metrics, not a universal business-metric standard.'),
    ('PROV-O: The PROV Ontology', 'W3C', 'https://www.w3.org/TR/prov-o/', 'Recommendation, 2013-04-30', 'ontology', 1, 'Sections 3.1-3.3 support attribution, revision and derivation references; provenance does not establish truth or approval authority.'),
    ('Apache Calcite SQL language reference', 'Apache Software Foundation', 'https://calcite.apache.org/docs/reference.html', 'Living documentation accessed 2026-10-21; release pin unresolved', 'first-party-doc', 2, 'Grammar, aggregate functions and window functions expose filter stages, distinctness, null handling and operator differences. Dialect-specific evidence only, not universal SQL conformance.'),
    ('SKOS Simple Knowledge Organization System Reference', 'W3C', 'https://www.w3.org/TR/skos-reference/', 'Recommendation, 2009-08-18', 'ontology', 1, 'Sections 5, 7 and 10 support labels, documentation and qualified concept mappings; concept similarity does not prove computational equivalence.'),
    ('Shapes Constraint Language (SHACL)', 'W3C', 'https://www.w3.org/TR/2017/REC-shacl-20170720/', 'Recommendation, 2017-07-20', 'standard', 1, 'Sections 2-4 distinguish constraints, data graphs and validation reports. Proposed metadata checks are not a supplied SHACL implementation.'),
    ('The International System of Units (SI)', 'BIPM', 'https://www.bipm.org/documents/20126/41483022/SI-Brochure-9-EN.pdf/2d2b50bf-f2b4-9661-f402-5f9d66e4b507?download=true&t=1780410776583&version=7.0', 'Ninth edition, 2019; English update listed as 2026; retrieved title version 4.01', 'standard', 1, 'Sections 2.3.3 and 5.4 distinguish quantities, units, uncertainty and ratios with unit one. Monetary and accounting conventions need separate profiles.'),
    ('RFC 3339: Date and Time on the Internet: Timestamps', 'IETF', 'https://www.rfc-editor.org/rfc/rfc3339.html', 'RFC 3339, July 2002', 'standard', 1, 'Sections 1 and 5.6 describe timestamp syntax. Business calendars, interval closure and daylight-saving policies are outside this specification.'),
    ('ODRL Information Model 2.2', 'W3C', 'https://www.w3.org/TR/odrl-model/', 'Recommendation, 2018-02-15', 'standard', 1, 'Sections 2.1-2.6 distinguish policies, assets, parties, permissions, prohibitions and duties. Policy references here do not implement enforcement.'),
]
sources = [dict(id=f'SRC-{i:03d}', title=r[0], organization=r[1], url=r[2], version_or_date=r[3], source_type=r[4], authority_tier=r[5], primary_source=True, accessed_at=NOW, relevance=r[6]) for i, r in enumerate(source_rows, 1)]

model = dict(
    registry_id='vr.wm-dat-013', model_id='WM-DAT-013', name='Metric Definition', entry_kind='entity',
    purpose='Describe a governed business metric through its meaning, formula, grain, filters, time basis, accountable roles and revision-specific interpretation.',
    scope_statement='One identifiable metric definition with versioned semantic contracts. The definition specifies how a value should be interpreted and derived; it does not contain measured values or run calculations. All structures and functions are proposed research design, not an implemented runtime.',
    in_scope=['Business meaning, intended use, aliases and applicability', 'Formula operands, parameters, unit and numeric behavior', 'Population, input grain, output grain, filter stages and aggregation restrictions', 'Time basis, reference bindings, version continuity and acceptance evidence', 'Local stewardship and controlled access to definition metadata'],
    out_of_scope=['Observation values, dashboards, targets, incentives and decisions using the metric', 'Dataset storage, ingestion, transformations, query execution and pipeline scheduling', 'Dimension members, hierarchy maintenance and organization-wide semantic model ownership', 'Generic policy evaluation, authorization enforcement and audit-trail infrastructure', 'Accounting, statistical estimation, clinical or safety-critical metric certification'],
    boundary_notes=[
        dict(neighbor='WM-DAT-001 Dataset', distinction='The registry parent is a navigation/classification lead, not proven subclass inheritance: a definition is not a dataset. Reference source/output datasets without owning their contents or lifecycle.', source_refs=refs(1,2)),
        dict(neighbor='WM-DAT-010 Time Series / Observation Collection', distinction='Values and observation histories reference the metric revision. A formula or fixture does not become a production observation collection.', source_refs=refs(1,2)),
        dict(neighbor='WM-DAT-014 Dimension and Hierarchy', distinction='Select dimension references, levels and version semantics locally; member lists and hierarchy changes remain externally mastered.', source_refs=refs(1,5)),
        dict(neighbor='WM-DAT-015 Semantic Model', distinction='Carry a metric binding into a larger semantic model. Shared join graphs and query planning remain outside this entity.', source_refs=refs(1,4)),
        dict(neighbor='WM-DAT-004 Data Schema / Data Contract; WM-DAT-005 Data Pipeline', distinction='Pin expected input fields and evaluator contract references; schema lifecycle, data movement and execution belong to their masters.', source_refs=refs(4,6)),
        dict(neighbor='WM-DAT-006 Data Lineage; WM-DAT-007 Data Quality Evaluation', distinction='Reference derivation and evaluation evidence. Do not claim to generate operational lineage or conduct a dataset quality assessment.', source_refs=refs(2,3)),
    ])

bundles = []
def bundle(key, name, description, rationale, numbers):
    value = dict(id='b-'+key, name=name, description=description, rationale=rationale, source_refs=refs(*numbers), layers=[])
    bundles.append(value)
    return value

def layer(parent, key, name, description, numbers):
    value = dict(id='l-'+key, name=name, description=description, source_refs=refs(*numbers), findings=[])
    parent['layers'].append(value)
    return value

def finding(parent, key, name, description, numbers, questions, fields, artifact):
    source_refs = refs(*numbers)
    value = dict(id='f-'+key, name=name, description=description, source_refs=source_refs,
        questions=[dict(id='q-'+key+'-'+str(i), kind=q[0], text=q[1], answer_data=q[2]) for i,q in enumerate(questions,1)],
        data_elements=[dict(id='d-'+key+'-'+f[0], name=f[0].replace('-',' '), description=f[1], value_kind=f[2], cardinality=f[3], required=f[3] in ('1','1..n'), source_refs=source_refs) for f in fields],
        artifacts=[dict(id='a-'+key, name=artifact, description='Version-bound evidence for '+name.lower()+'. Candidate artifact; no completed instance or runtime is claimed.', media_or_form=['Structured record', 'Human-readable review note'], serial=True, identity_strategy='Use the authoritative artifact master ID; otherwise governed IRI, otherwise assigned UUID/ULID. Bind metric ID and revision. Keep digest separate from identity and timestamps separate from names.', source_refs=source_refs)], inline_only_rationale=None)
    parent['findings'].append(value)

b = bundle('meaning', 'Meaning and accountability', 'Identify the metric and the responsibility for its interpretation.', 'A reusable calculation needs a stable subject and a declared business meaning.', [2,3,5,9])
l = layer(b,'identity','Identity and interpretation','Distinguish the metric identity from names and intended applications.',[2,5])
finding(l,'identity','Stable metric identity','Proposed identity separates an enduring metric from its immutable revisions and localized labels. Identical names do not establish identical semantics.',[2,3,5],[
    ('identity','Which master identifier and namespace distinguish this metric from similarly named metrics?',['master_system','metric_id','namespace','collision_resolution']),
    ('lifecycle','How are immutable revision identifiers associated with the enduring metric identifier?',['metric_id','revision_id','predecessor_ref','revision_policy_ref']),
    ('classification','Which preferred labels, aliases and concept references describe the metric without merging distinct definitions?',['preferred_labels_by_language','aliases','concept_refs','mapping_strength'])], [
    ('metric-id','Enduring identifier in the declaring master namespace.','identifier','1'),
    ('revision-id','Immutable semantic revision identifier, distinct from creation time.','identifier','1'),
    ('labels','Preferred and alternate labels with language and namespace context.','collection','1..n')], 'Metric identity record')
finding(l,'meaning','Business meaning and intended use','Record the measured concept and decision context. DQV provides a metric/measurement distinction for quality metrics only; extension to business metrics is a local design choice.',[2,5],[
    ('definition','What business concept does this metric quantify and what similar concepts does it exclude?',['concept_definition','included_meaning','excluded_meanings','examples']),
    ('requirement','For which use cases is this definition suitable and where is use explicitly unsupported?',['intended_uses','unsupported_uses','profile_refs']),
    ('decision','Where are any targets, desired direction or decision thresholds governed separately from the metric definition?',['target_or_policy_refs','interpretation_notes','no_target_if_absent'])], [
    ('meaning','Human-readable meaning independent of a query expression.','text','1'),
    ('use-scope','Supported and unsupported uses, with profile references.','object','1'),
    ('decision-refs','Optional externally mastered targets or decision policies.','reference','0..n')], 'Interpretation statement')
l = layer(b,'stewardship','Stewardship and use controls','Identify responsible roles and metadata disclosure constraints.',[3,9])
finding(l,'responsibility','Accountable roles and permitted use','Assign role references without naming a company as owner. Authorship, approval authority and execution permission remain distinct. Access rules are local proposals interpreted by an external policy service.',[3,9],[
    ('ownership','Which accountable role maintains the meaning and which technical role maintains implementation bindings?',['accountable_role_ref','technical_steward_ref','responsibility_scope']),
    ('authority','What evidence authorizes approval or retirement of a metric revision?',['approver_role_ref','delegation_ref','approval_evidence_ref','effective_scope']),
    ('access','Which audiences may see formulas, source bindings and examples, and what disclosure exceptions apply?',['metadata_classification','policy_refs','audience_scopes','redacted_view_rules','exception_approver'])], [
    ('responsibilities','Role references and scoped responsibilities.','collection','1..n'),
    ('authority-ref','Reference to authority evidence, not a permission inferred from attribution.','reference','0..n'),
    ('access-policy','Pinned access and permitted-use policy reference.','reference','1')], 'Stewardship and access declaration')

b = bundle('computation','Computation contract','Specify the intended transformation without executing it.', 'Expression text alone cannot resolve dependencies or exceptional numeric behavior.',[2,4,7])
l = layer(b,'expression','Expression and parameters','Define operands, ordering and admissible parameter variation.',[2,4])
finding(l,'formula','Formula and operand roles','The proposed formula contract includes operator order and distinct numerator/denominator roles where applicable. A source expression is inert metadata; untrusted text is never executed during registration.',[4,6],[
    ('definition','What expression and language/version define the metric, including numerator and denominator when relevant?',['expression','language_ref','language_version','operand_roles','expression_digest']),
    ('composition','Which input measures or other metric revisions supply each operand, and how are dependency cycles rejected?',['operand_bindings','dependency_revision_refs','cycle_check_evidence']),
    ('process','In what order do row-level derivation, filtering, aggregation and final arithmetic occur?',['ordered_semantic_stages','precedence','stage_inputs_outputs'])], [
    ('expression','Declared expression with language and revision pin; not executable permission.','object','1'),
    ('operands','Named operands and exact dependency bindings.','collection','1..n'),
    ('stage-order','Ordered semantics distinguishing pre-aggregation from post-aggregation arithmetic.','collection','1..n')], 'Formula contract')
finding(l,'parameters','Parameter contract','Separate a metric family parameter from a changed definition. Record defaults and allowed domains explicitly, with rejection for missing required values or unauthorized overrides.',[2,4,6],[
    ('constraint','Which parameters are permitted and what type, unit, range or code set constrains each one?',['parameter_names','types','units','domains','required_flags']),
    ('exception','What happens when a parameter is absent, invalid or attempts to override a fixed semantic choice?',['defaults','invalid_value_result','override_policy','refusal_reason']),
    ('identity','Which parameter changes preserve this revision and which require a new metric or revision?',['identity_affecting_parameters','revision_rules','parameterization_examples'])], [
    ('parameters','Explicit parameter inventory; an empty inventory means no parameters.','collection','1'),
    ('default-rules','Defaults and distinction between omitted, null and explicit values.','object','1'),
    ('change-boundary','Parameter variations that cross the semantic identity boundary.','text','1')], 'Parameter specification')
l = layer(b,'value','Value semantics','Declare units, numeric representation and abnormal results.',[2,4,7])
finding(l,'numeric','Units, precision and exceptional values','Record quantity meaning separately from presentation scale. Ratios, percentages and counts need explicit interpretation; monetary conventions are profile dependencies, not SI rules.',[2,4,7],[
    ('measurement','What quantity, unit, scale and output datatype define the result before display formatting?',['quantity_kind','unit_ref','scale_factor','datatype','currency_profile_ref_if_applicable']),
    ('quality','Which precision, rounding stage and approximation or uncertainty declarations apply?',['precision','rounding_mode','rounding_stage','exact_or_approximate','uncertainty_method_ref']),
    ('exception','How are empty input, missing operands, zero denominators, overflow and nonfinite values represented?',['condition_result_table','null_semantics','undefined_status','error_policy'])], [
    ('quantity','Quantity meaning, unit, scale and output datatype.','object','1'),
    ('precision','Precision and approximation policy including explicit not-applicable values.','object','1'),
    ('exceptions','Condition-to-result/status rules; do not silently turn unknown into zero.','collection','1..n')], 'Numeric interpretation contract')

b = bundle('population','Population and grain','Define which entities and records can contribute to a value.', 'Population, grain and filter scope can change a metric even when its label and formula are unchanged.',[1,4,5])
l = layer(b,'grain','Input and output grain','Record the counted entity and the grouping coordinates.',[1,4])
finding(l,'population','Population and counting unit','A business population is a definition-level eligibility rule. No actual subject records are stored here. Deduplication choices must not be mistaken for source-data repair.',[1,4],[
    ('definition','What entity or event is counted and what eligibility rule defines the population?',['counting_unit','population_rule','eligibility_basis','excluded_categories']),
    ('identity','Which key distinguishes contributions and how are repeats, reversals or duplicate events treated?',['contribution_key','deduplication_rule','reversal_rule','event_identity_ref']),
    ('quality','What evidence distinguishes an absent contribution from an unobserved or excluded one?',['coverage_indicator_contract','missingness_status','exclusion_reason_contract'])], [
    ('population-rule','Versioned eligibility definition independent of actual data rows.','text','1'),
    ('counting-unit','Entity/event type and contribution identity.','object','1'),
    ('repeat-rules','Duplicate, reversal and repeated-event interpretation rules.','object','1')], 'Population contract')
finding(l,'grain','Grain and dimension bindings','Input grain and result grain are separate. Local dimension bindings do not own hierarchy members. Join multiplicity must be documented before a metric binding is accepted.',[1,4,5],[
    ('composition','What input grain and output grouping key determine one result cell?',['input_grain','output_grain','coordinate_keys','uniqueness_requirement']),
    ('relationship','Which dimension levels and hierarchy revisions may be used for slicing or rollup?',['dimension_refs','level_refs','hierarchy_revision_refs','allowed_paths']),
    ('validation','How does the binding prevent join fan-out, missing-key loss or accidental many-to-many multiplication?',['join_contract_ref','cardinality_expectations','unmatched_key_policy','fanout_fixture_refs'])], [
    ('grain','Input contribution grain and output cell coordinates.','object','1'),
    ('dimension-bindings','Pinned dimension and level references; no copied member masters.','collection','0..n'),
    ('join-assumptions','Cardinality and key assumptions of external semantic bindings.','collection','0..n')], 'Grain and binding record')
l = layer(b,'selection','Selection semantics','Make fixed predicates and optional slices explicit.',[1,4])
finding(l,'filters','Filters and evaluation stage','Proposed filter metadata distinguishes population eligibility, pre-aggregation filters, post-aggregation tests and user slices. Access enforcement may restrict visible data but cannot silently redefine a metric.',[1,4,9],[
    ('constraint','Which predicates are fixed and which may consumers supply as slices?',['fixed_predicates','allowed_slice_dimensions','override_constraints']),
    ('process','At which stage is each predicate applied and how do null or unknown predicate values behave?',['predicate_stage','three_valued_logic_policy','null_inclusion_rule']),
    ('privacy','How are access-based data restrictions or suppression disclosed so differently authorized results are not presented as equivalent?',['policy_binding_ref','visibility_scope_marker','suppression_status_contract','comparison_limits'])], [
    ('predicates','Typed predicates with stage and fixed/variable status.','collection','1'),
    ('unknown-rules','Explicit treatment of unknown predicate values.','text','1'),
    ('restricted-view','Required scope and suppression metadata in separately produced results.','object','1')], 'Selection specification')

b = bundle('time-rollup','Time and aggregation','State temporal interpretation and safe combination rules.', 'Timestamp syntax and dimension labels do not define valid business aggregation.',[1,4,7,8])
l = layer(b,'time','Temporal basis','Separate the time being measured from collection and revision times.',[4,8])
finding(l,'window','Time basis and windows','A metric declares which time field governs inclusion and the calendar/window semantics required of its evaluator. RFC 3339 encodes instants, not business calendar policy.',[4,8],[
    ('temporal','Which event, effective, snapshot or ingestion time determines membership in the measurement period?',['time_basis','time_field_ref','fallback_rule','time_basis_rationale']),
    ('temporal','What calendar, time zone, interval boundaries and window anchor define a period?',['calendar_ref','zone_rules_ref','start_end_inclusivity','window_type','anchor','daylight_saving_rule']),
    ('exception','How are incomplete periods, ambiguous local times and events exactly on a boundary handled?',['partial_period_rule','ambiguity_rule','boundary_examples','refusal_conditions'])], [
    ('time-basis','Reference to the intended time field and fallback prohibition or rule.','object','1'),
    ('window','Calendar and interval/window contract, or explicit timeless applicability.','object','1'),
    ('boundary-rules','Boundary and incomplete-period interpretation examples.','collection','1..n')], 'Temporal interpretation record')
finding(l,'restatement','Late data and restatement semantics','Declare how consumers should distinguish original-as-reported and restated results. Runtime ingestion, recalculation and publication of values remain external responsibilities.',[3,4,8],[
    ('temporal','What cutoff, lateness allowance and snapshot reference define an as-reported result?',['cutoff_contract','lateness_rule','snapshot_ref_requirement','recorded_time_requirement']),
    ('lifecycle','Which late-data or correction cases permit restatement, and how is the original result distinguished?',['restatement_policy_ref','trigger_classes','original_result_ref_requirement','restatement_status']),
    ('provenance','Which definition revision and data snapshot must accompany a reproduced historical result?',['metric_revision_ref','input_snapshot_refs','evaluator_version_ref','reproduction_limits'])], [
    ('cutoff','Definition-level cutoff and late-arrival policy.','object','1'),
    ('restatement','Correction semantics with external execution responsibility.','object','1'),
    ('reproduction-contract','Required provenance references for historical reproduction.','collection','1..n')], 'Restatement policy binding')
l = layer(b,'rollup','Permitted aggregation','Define where values can be combined and where recomputation is required.',[1,4,7])
finding(l,'aggregation','Aggregation and comparability','Data Cube deliberately does not define aggregation operators. This proposal requires a per-axis rule and evidence for combining values, including ratios, distinct counts and snapshot measures.',[1,4,7],[
    ('measurement','Across which axes is the metric additive, conditionally additive or non-additive?',['axis_rules','combination_operator','preconditions','forbidden_rollups']),
    ('process','When must a total be recomputed from components instead of summing or averaging displayed values?',['recomputation_formula','required_components','weighting_rule','distinct_overlap_rule']),
    ('validation','What prevents comparison across incompatible units, periods, population scopes or definition revisions?',['comparability_dimensions','compatibility_evidence_refs','incompatibility_result'])], [
    ('axis-rules','Allowed operator and conditions for each aggregation axis.','collection','1..n'),
    ('component-contract','Sufficient component requirements for lawful semantic recombination.','object','1'),
    ('comparability','Required agreements before comparing or combining values.','object','1')], 'Aggregation contract')

b = bundle('dependencies','Dependencies and exchange','Pin external semantic inputs and disclose translation losses.', 'A metric may have many bindings while retaining one controlled meaning.',[1,3,4,5,6])
l = layer(b,'bindings','Source and implementation bindings','Record references required for reproducible interpretation.',[3,4,6])
finding(l,'sources','Source field and lineage references','Define logical inputs and evidence references without copying datasets or owning lineage collection. A derivation link records a claim; it does not prove data correctness.',[1,3,6],[
    ('relationship','Which dataset and schema revisions supply the required logical input fields?',['dataset_refs','schema_revision_refs','field_paths','expected_types']),
    ('provenance','What evidence links each operand to its source or derived dependency?',['operand_to_source_map','lineage_record_refs','derivation_claim_status']),
    ('exception','What happens when a dependency is unavailable, changes type or loses its required version pin?',['binding_status','breaking_change_conditions','refusal_or_review_rule'])], [
    ('input-bindings','Logical field paths, types and revision-pinned external contracts.','collection','1..n'),
    ('lineage-refs','Externally mastered lineage records associated with operands.','reference','0..n'),
    ('dependency-status','Resolved, unresolved or incompatible status with reason.','code','1')], 'Dependency binding record')
finding(l,'implementations','Implementation equivalence claims','Keep executable representations separate from the semantic definition. Syntax acceptance or a shared metric name is insufficient evidence of equivalent results.',[4,6],[
    ('interoperability','Which evaluator, language version and implementation digest are bound to this revision?',['evaluator_contract_ref','language_profile','implementation_digest','binding_id']),
    ('evidence','What fixture evidence supports equivalent behavior for each implementation binding?',['fixture_suite_ref','execution_report_ref','binding_revision','pass_fail_unknown']),
    ('constraint','Which unsupported operators or semantic differences prohibit a binding from being treated as equivalent?',['unsupported_features','numeric_differences','window_differences','equivalence_limitations'])], [
    ('implementation-refs','Candidate implementation records, not executable payload authority.','reference','0..n'),
    ('equivalence-evidence','Evidence references and scope of a compatibility claim.','collection','0..n'),
    ('binding-limitations','Known translation or evaluator mismatches.','collection','1')], 'Implementation compatibility statement')
l = layer(b,'exchange','Mappings and projections','Expose conceptual alignment and preservation limits.',[1,2,5,6])
finding(l,'mapping','Semantic mappings and loss disclosure','Map only compatible concepts. A quality-metric profile may align to DQV; general business metrics are not automatically instances of that vocabulary. No serialization is the definition itself.',[1,2,5,6],[
    ('interoperability','Which external concept or specification term is mapped, and what is the exact scope of the mapping?',['target_term','mapping_relation','profile_scope','mapping_evidence']),
    ('quality','Which formula, grain, time or policy semantics are lost in each export projection?',['projection_ref','preserved_fields','lost_semantics','loss_warning']),
    ('validation','What round-trip evidence shows that import and export preserve the declared revision semantics?',['round_trip_fixture_ref','comparison_report_ref','unsupported_fields','acceptance_decision'])], [
    ('mappings','Qualified term mappings without universal equivalence assertions.','collection','0..n'),
    ('projection-losses','Per-projection preservation and loss declaration.','collection','1'),
    ('round-trip-evidence','Optional externally produced mapping validation reports.','reference','0..n')], 'Alignment and projection record')

b = bundle('assurance','Revision and assurance','Govern revision continuity and the evidence needed for acceptance.', 'A structurally complete definition remains unproven until its intended behavior is tested under an adopting profile.',[3,6,9])
l = layer(b,'revision','Revision and disposition','Describe local release and retirement rules.',[3,8,9])
finding(l,'revision','Semantic revision and approval','Proposed states are draft, in-review, approved, deprecated and retired. Approval is a scoped local decision; it is neither canonical research status nor proof of runtime correctness.',[3,6,9],[
    ('state','What is the current revision state and which evidence permits the next transition?',['state','transition_rule','approval_ref','blocking_issues']),
    ('lifecycle','Which changes to formula, grain, filters, units or time basis require a breaking revision or a new metric identity?',['change_classification','compatibility_decision','successor_ref','migration_note']),
    ('temporal','When does a revision apply and how are overlapping applicability intervals or historical corrections resolved?',['effective_interval','recorded_at','precedence_policy','overlap_resolution'])], [
    ('revision-state','Local definition state with evidence; not publication research assurance.','code','1'),
    ('change-assessment','Semantic impact and identity continuity decision.','object','1'),
    ('applicability','Effective interval and recording time kept distinct.','object','1')], 'Revision decision record')
finding(l,'retirement','Retirement and retained interpretability','Retiring a definition does not erase existing observations. Retention follows the adopting policy, with controlled evidence disposal and minimal tombstones where permitted; no indefinite personal-data retention is implied.',[3,9],[
    ('retention','Which policy controls retention or deletion of definitions, approvals and sensitive examples?',['retention_policy_ref','record_categories','hold_refs','disposal_authority_ref']),
    ('relationship','Which consumers and observations depend on the retired revision and how are replacement references disclosed?',['consumer_ref_inventory','successor_ref','dependency_impact','notification_record_ref']),
    ('privacy','What minimal reference remains after authorized disposal, without retaining restricted payloads?',['tombstone_fields','redaction_rule','payload_deletion_evidence_ref','unresolvable_reason'])], [
    ('disposition-policy','Policy reference governing local record disposal.','reference','1'),
    ('dependency-impact','Reference-level impact assessment; no deletion of external records.','object','1'),
    ('tombstone-contract','Minimal continuity metadata and permitted erasure rules.','object','1')], 'Retirement and disposition record')
l = layer(b,'acceptance','Acceptance evidence','Specify discriminating examples and honest validation status.',[4,6,7])
finding(l,'fixtures','Semantic acceptance fixtures','Propose fixture expectations for metric bindings, not a new evaluator. Metadata schema success, fixture success and domain fitness are separate claims. No execution reports are supplied by this research.',[4,6,7],[
    ('validation','Which positive and negative fixtures test the declared metric semantics?',['fixture_refs','inputs','expected_values_or_statuses','boundary_case_inventory']),
    ('measurement','What expected results and tolerances distinguish weighted ratios, duplicate contributions and time-boundary cases?',['expected_components','expected_result','tolerance_basis','comparison_rule']),
    ('evidence','Which evidence supports acceptance and which untested cases remain explicitly unknown?',['report_refs','tested_binding_version','acceptance_scope','untested_cases','reviewer_role_ref'])], [
    ('fixture-contract','Fixture inventory with expected behavior and coverage gaps.','collection','1..n'),
    ('tolerance','Exact comparison or justified tolerance rules.','object','1'),
    ('acceptance-evidence','Evidence references with separate metadata, behavior and fitness status.','collection','1')], 'Acceptance fixture specification')

def function(key, name, description, inputs, outputs, preconditions, effects, numbers):
    return dict(id='fn-'+key, name=name, description='Proposed local operation, not implemented: '+description, inputs=inputs, outputs=outputs, preconditions=preconditions, effects=effects, source_refs=refs(*numbers))

functions = [
    function('register','Register definition draft','reserve an identity and record a draft contract without executing an expression.', ['Master namespace','Identity and meaning','Role authorization'], ['Draft revision reference or collision/refusal report'], ['Authorized steward','Namespace resolved','No implicit dataset inheritance'], ['Create only local definition metadata','Preserve unresolved fields as unknown'], [2,3,5]),
    function('inspect','Inspect semantic contract','report missing or contradictory formula, grain, time and value declarations.', ['Pinned revision','Declared profile','Dependency metadata'], ['Issue list with pass/fail/unknown per check'], ['Read authority','Profile version available'], ['Produce a local inspection report','Never infer business correctness from schema success'], [4,6,7]),
    function('bind','Record implementation binding','attach externally supplied implementation and evidence references.', ['Metric revision','Implementation contract reference','Fixture report reference'], ['Binding record or incompatibility/refusal report'], ['Authorized technical steward','Dependency pins resolved','Expected current revision matches'], ['Record bounded equivalence claim','Do not run queries, fetch production data or deploy an evaluator'], [3,4,6]),
    function('assess-change','Assess proposed semantic change','compare explicit contracts and prepare a compatibility recommendation.', ['Prior revision','Candidate revision','Consumer reference inventory'], ['Change assessment with unresolved impacts'], ['Both revisions readable','Comparison profile pinned'], ['Classify changed meaning, formula, grain, units, filters and time basis','No automatic consumer migration'], [3,5,6]),
    function('approve','Record revision approval','record an authorized decision and applicability interval.', ['Candidate revision','Approval evidence reference','Applicability interval'], ['Approved revision reference or refusal'], ['Authorized approver','Required semantic fields resolved','No unresolved blocking issue','Concurrency token matches'], ['Freeze semantic content and approval reference','Do not certify values or change external runtime access'], [3,6,9]),
    function('retire','Retire definition revision','mark a revision unavailable for new bindings while preserving policy-permitted interpretation references.', ['Revision reference','Authority evidence','Disposition policy','Successor reference if any'], ['Retirement record or dependency/refusal report'], ['Authorized steward','Consumer impact reviewed','Retention and holds checked'], ['Change only local revision state','Delegate payload deletion to the record custodian under explicit policy; never delete source datasets or observations'], [3,9]),
]

composition = [
    ('WM-DAT-001','REFERENCE','Candidate registry-parent reconciliation: source/output dataset reference, not inheritance or containment.',False,[1,2]),
    ('WM-DAT-004','REFERENCE','Candidate binding to input schema and field contracts; target owns schema lifecycle.',False,[4,6]),
    ('WM-DAT-005','REFERENCE','Candidate reference to an implementation pipeline; target owns execution and scheduling.',False,[3,4]),
    ('WM-DAT-006','REFERENCE','Candidate reference to derivation evidence; target owns lineage graph maintenance.',False,[3]),
    ('WM-DAT-007','REFERENCE','Candidate reference to independent quality evaluations; target owns assessment execution.',False,[2,6]),
    ('WM-DAT-010','REFERENCE','Candidate link to values or observation collections governed elsewhere.',False,[1,2]),
    ('WM-DAT-014','REFERENCE','Candidate binding to dimension levels and hierarchy revisions; no member ownership.',False,[1,5]),
    ('WM-DAT-015','REFERENCE','Candidate reference to semantic context and shared join contracts; no query planner ownership.',False,[1,4]),
    ('W3C RDF Data Cube','ALIGN','Conceptual dimension/measure/observation alignment; no aggregation-language conformance asserted.',False,[1]),
    ('W3C DQV','ALIGN','Only a qualified data-quality metric profile may map to dqv:Metric.',False,[2]),
    ('W3C PROV-O','ALIGN','Revision, attribution and derivation evidence alignment only.',False,[3]),
    ('W3C SHACL','ALIGN','Candidate constraint/report mapping; no executable shapes delivered.',False,[6]),
]
composition = [dict(target=x[0],relation=x[1],purpose=x[2],required=x[3],source_refs=refs(*x[4])) for x in composition]

service_layers = dict(
    dimension=dict(owner_package_requirements=['Declare an adopting Dimension and accountable metric-steward role without commercial owner names.','Pin metric identity, revision, namespace and semantic profile.','Declare storage, interface and process bindings separately from metric semantics.','Bind authorization, retention and disclosure policies; no policy inference from authorship.'], namespace_guidance='Use a governed namespace for metric identities and immutable revision IDs; local extensions must declare their owner role and compatibility impact.', registry_links=['vr.wm-dat-013','WM-DAT-001 parent is classification only pending reconciliation','Candidate neighbor bindings require separate acceptance and version pins']),
    canon_and_patch=dict(canonicalization_rules=['Within an adopting package, distinguish stable metric identity from immutable revision identity. This does not make the research canonical.','Preserve expression language, operator order, units, parameter types and time rules; normalize display whitespace only when semantics are proven unchanged.','Separate formula metadata from executable artifacts and preserve source IDs.'], patch_rules=['Require expected revision and authorized role; reject stale concurrent writes.','Record reason, changed paths and evidence; never rewrite an approved semantic revision in place.','Semantic changes create a new revision or identity with an explicit continuity decision.'], compatibility_rules=['A label change alone is not computational equivalence evidence.','Treat changes to formula, population, grain, filters, numeric behavior, time basis and aggregation as potentially breaking.','No automatic rebinding to latest dependencies; unresolved or untested mappings remain unknown.']),
    artifact_rules=dict(identity_priority=['Authoritative master-system identifier','Governed global identifier or IRI','UUID or ULID assigned by the adopting Dimension'], timestamp_rule='Use RFC 3339 timestamps with seconds and an explicit offset or Z for instants. Keep event/effective time separate from observation or ingestion time. Calendar periods and intervals carry their own calendar, zone, closure and granularity rules; never invent an instant for a date-only value.', serial_naming_rule='Use metric ID, immutable revision ID, artifact role and assigned artifact ID. Sequence or time may order records but cannot supply identity.', integrity_rule='Retain digest, media type, issuer role, provenance and revision binding. A matching digest establishes byte consistency only, not authenticity, truth or semantic equivalence.'),
    policies=['All hierarchy nodes and functions are proposed local design informed by sources; none asserts a universal business-metric standard.','External policy services govern access and disclosure; this definition records policy references and required result-scope markers.','Do not store production personal data, credentials or unrestricted executable expressions in examples. Use minimal synthetic fixtures.','Keep the research reviewable-draft with independent-review and source-verification holds visible.','For consequential uses, require an independently reviewed domain profile; this model does not authorize individual decisions.'],
    crud=dict(read=['Resolve exact revision and permitted view; disclose unknown or restricted bindings.'],create=['Reserve master identity, check collisions and initialize a draft with declared unknowns.'],update=['Require authority and expected revision; preserve prior approved semantics and attach compatibility evidence.'],delete=['Prefer retirement with policy-permitted reference continuity.','Apply the adopting Dimension retention policy and legal holds to local definitions, approvals and fixtures; authorized custodians execute payload deletion and record minimal lawful tombstones.','Do not cascade deletion to referenced datasets, dimensions, pipelines or observation collections.']),
    roles=[dict(name=n,responsibilities=r) for n,r in [
        ('Metric steward',['Maintain meaning, population and semantic change proposals.']),
        ('Technical steward',['Maintain dependency and evaluator contract references without claiming business approval.']),
        ('Metric approver',['Accept or reject scoped revisions using delegated authority and evidence.']),
        ('Evidence reviewer',['Review fixture coverage, provenance and compatibility limitations.']),
        ('Record custodian',['Apply retention, access restrictions and authorized disposal policy.']),
        ('Consumer',['Resolve exact revision and report incompatible or ambiguous interpretation.'])]],
    access=dict(default_rule='Deny access unless the adopting policy grants the requested view or action; publication of a definition grants no access to its data sources.',scopes=['bundle','layer','finding','artifact'],exceptions=['Public metadata requires an explicit policy decision; redact sensitive formulas or source bindings as needed.','A time-limited exception needs authority, scope, expiry and an evidence reference; no self-approval by an automated consumer.'],audit_requirements=['Reference externally maintained audit records for approvals, changes, access exceptions and disposal.','Record actor role, purpose, target revision, timestamp and outcome without retaining secrets or unnecessary payloads.']),
    agents_bootstrap=dict(filename='AGENTS.md',required_fields=['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL'],read_order=['Read AGENTS.md and adopting Dimension policy.','Read the pinned specification and exact metric revision, including holds.','Resolve dependency, authority and access references.','Inspect declared fixture coverage and unknowns before any authorized local mutation.']))

checklist = [
    ('identity','covered','Stable metric and revision identity with namespace and alias rules.'),
    ('lifecycle','covered','Proposed local review, approval, deprecation and retirement states.'),
    ('relationships','covered','Eight candidate neighbor references; no recorded relation-ledger edges for this model.'),
    ('temporal','covered','Time basis, windows, applicability and restatement contracts; no calendar implementation.'),
    ('provenance','covered','Source, derivation, approval and fixture evidence references.'),
    ('ownership','covered','Role accountability and external master boundaries; attribution is not authority.'),
    ('validation','gap','Research structure validated separately; instance schemas and executed metric fixtures are absent.'),
    ('access','covered','Metadata scopes, restricted result markers and policy references; enforcement delegated.'),
    ('retention and deletion','covered','Local disposition rules, dependency protection and minimal tombstones under policy.'),
    ('interoperability','gap','Conceptual mappings only; version-pinned adapters and round-trip results not supplied.'),
    ('formula and grain','covered','Operand roles, stage order, population, dimensions and join multiplicity assumptions.'),
    ('units and aggregation','covered','Quantity and representation rules with per-axis combination restrictions.'),
    ('physical properties','not-applicable','The definition is an information entity; physical units concern its declared output, not the root object.'),
    ('regional profiles','gap','Business calendar, currency, accounting and regulated-use semantics need profile review.'),
]
coverage = dict(claim='Source-grounded proposal for a versioned business metric definition. Coverage is bounded to metadata contracts and local governance; source, independent-review, executable-conformance and domain-profile holds remain. No universal completeness or runtime correctness is claimed.', confidence='medium',checklist=[dict(dimension=d,status=s,notes=n) for d,s,n in checklist],known_omissions=['Independent second-provider review is absent under the owner-authorized waiver.','Direct HTTP checks are not run because the owner reports the sandbox blocks them; response status and content hashes remain unmeasured.','Release pin for living Apache Calcite documentation and independent verification of source versions/errata remain open.','Nested instance schemas, evaluator adapters, executed fixtures and round-trip evidence are not delivered.','Domain-specific accounting, estimation, sampling, exchange-rate, confidentiality and calendar profiles need separate review.','The registry parent relationship and candidate neighbor bindings need coordinator reconciliation; no shared registry edits are made.'], conflicts=[],regional_assumptions=['No jurisdiction, accounting framework, currency or business calendar is a default.','SI conventions support physical quantity representation; they do not define business concepts or monetary conversion.','Access, retention and disclosure requirements come from the adopting policies and applicable profiles.'],adversarial_checks=['Reject treating a metric definition as a dataset or a collection of measured values.','Challenge averaging ratios, summing distinct counts, snapshot rollups and many-to-many fan-out.','Challenge null-to-zero replacement, zero denominator, rounding before aggregation and undefined precision.','Challenge window closure, daylight-saving ambiguity, late-data revisions and unpinned historical definitions.','Challenge name-based equivalence, arbitrary expression execution and approval inferred from authorship.','Challenge visibility-induced population changes and indefinite retention of sensitive fixtures.'])

result = dict(schema_version='1.0.0',model=model,sources=sources,structure=dict(bundles=bundles),functions=functions,composition=composition,service_layers=service_layers,coverage=coverage)
write('codex.result.json',result)
write('codex.manifest.json',dict(contract_version='1.0.0',model_id='WM-DAT-013',provider='codex',provider_mode='single-provider-waiver',status='complete',completed_at=NOW,result='codex.result.json',result_sha256=hashlib.sha256((HERE/'codex.result.json').read_bytes()).hexdigest(),independent_external_review=False,method='Local source-grounded research using repository context and primary-source web readings.'))
write('provider-attempts.json',dict(model_id='WM-DAT-013',sequence=165,recorded_at=NOW,policy='single-provider-waiver',policy_path='research/provider-policy.json',owner_instruction='Skip external provider passes for this run.',providers=[dict(provider=p,status='skipped',attempt_count=0,result_admitted=False,reason='Owner override under the existing single-provider waiver.') for p in ('claude','grok')]))
with (ROOT/'planning/VERCY-UNIFIED-MEGA-REGISTRY.csv').open(encoding='utf-8-sig',newline='') as stream:
    row=next(r for r in csv.DictReader(stream) if r['model_id']=='WM-DAT-013')
with (ROOT/'planning/VERCY-MODEL-RELATIONS.csv').open(encoding='utf-8-sig',newline='') as stream:
    relations=[r for r in csv.DictReader(stream) if 'WM-DAT-013' in (r['source_model_id'],r['target_model_id'])]
assert not row['legacy_alias'] and not row['existing_spec_ref']
assert not (ROOT/'card-supplements/wm-dat-013-metric-definition.json').exists()
write('registry-context.json',dict(registry_record=row,relations=relations,legacy_material='No legacy alias or registered specification.',supplement='No matching card supplement found.',sequence=165))
(HERE/'codex.prompt.md').write_text('# Local Codex research boundary\n\nExactly WM-DAT-013, sequence 165. Only this run and its local publication package may be written. External passes skipped under owner waiver.\n\n## Registry context\n\n'+json.dumps(row,indent=2)+'\n\n## Known relations\n\n'+json.dumps(relations,indent=2)+'\n\n## Previous-version material (non-authoritative)\n\nNo legacy alias or registered specification. No matching card supplement found.\n\n## Machine-gate preflight\n\nFollow the research schema and semantic validator. Treat standalone-mm as a record-plane classification, not an entity-kind enum. Reconcile the Dataset parent without inferring subtype inheritance.\n',encoding='utf-8')
check_script=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-DAT-013')
(HERE/'check_sources.py').write_text(check_script,encoding='utf-8')
write('source-http-checks.json',dict(model_id='WM-DAT-013',status='not-run-sandbox-restriction',method='No direct requests attempted under owner instruction; coordinator can run check_sources.py outside the sandbox.',source_count=len(sources),attempted_count=0,http_200_count=0,http_status_measured=False,sources=[dict(source_id=s['id'],url=s['url'],http_status=None,status='not-run',reason='Owner reports direct HTTP blocked in sandbox; deferred to coordinator.') for s in sources]))
print('Serialized WM-DAT-013: 6 bundles, 12 layers, 18 findings, 54 questions, 9 sources.')
