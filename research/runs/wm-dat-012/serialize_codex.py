"""Serialize source-grounded research for this model only; no external calls."""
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

def refs(*numbers):
    return [f'SRC-{n:03d}' for n in numbers]

sources = []
for n, title, org, url, version, typ, relevance in [
    (1, 'Data Catalog Vocabulary (DCAT) - Version 3', 'World Wide Web Consortium', 'https://www.w3.org/TR/vocab-dcat-3/', 'Recommendation, 22 August 2024; errata not independently checked', 'standard', 'Sections 6.4, 6.6, 6.8 and 11 support dataset, distribution, version, rights and status distinctions. Alignment only.'),
    (2, 'PROV-O: The PROV Ontology', 'World Wide Web Consortium', 'https://www.w3.org/TR/prov-o/', 'Recommendation, 30 April 2013', 'ontology', 'Entity, activity, agent, derivation, generation and qualified influence support lineage references, not proof of correctness.'),
    (3, 'Data on the Web Best Practices: Data Quality Vocabulary', 'World Wide Web Consortium', 'https://www.w3.org/TR/vocab-dqv/', 'Working Group Note; retrieved 2026-10-06, exact dated edition pin pending', 'ontology', 'Sections 4.1-4.7 support metric, measured resource, value, unit, annotation and policy references. This is a Note, not a conformance certification.'),
    (4, 'Guidelines for Evaluating Differential Privacy Guarantees', 'National Institute of Standards and Technology', 'https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-226.pdf', 'SP 800-226, March 2025', 'public-authority', 'Sections 2 and 3.6 support qualified privacy claims, composition, privacy unit, utility limitations and synthetic-data disclosure risk. Selected sections reviewed.'),
    (5, 'De-Identifying Government Datasets: Techniques and Governance', 'National Institute of Standards and Technology', 'https://csrc.nist.gov/pubs/sp/800/188/final', 'SP 800-188, September 2023; official abstract reviewed', 'public-authority', 'Official abstract supports sharing-model choices, disclosure review and measurable risk assessment. Full report was not read and is not claimed as verified.'),
    (6, 'Synthetic data policy', 'Office for National Statistics', 'https://www.ons.gov.uk/aboutus/transparencyandgovernance/datastrategy/datapolicies/syntheticdatapolicy', 'Official policy page accessed 2026-10-06; exact revision pin unresolved', 'public-authority', 'Sections 2-5 support purpose-specific suitability, generation documentation, disclosure review and qualified sharing. Institutional example, not universal law.'),
    (7, 'Introduction to anonymisation', "Information Commissioner's Office", 'https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/data-sharing/anonymisation/introduction-to-anonymisation/', 'Official UK guidance accessed 2026-10-06; legal currency and applicability unresolved', 'public-authority', 'Anonymous information, anonymisation as processing and pseudonymisation sections support separation of input processing authority and output identifiability. UK example only.'),
]:
    sources.append(dict(id=f'SRC-{n:03d}', title=title, organization=org, url=url, version_or_date=version, source_type=typ, primary_source=True, authority_tier=1 if n != 3 else 2, accessed_at=NOW, relevance=relevance))

model = dict(
    registry_id='vr.wm-dat-012', model_id='WM-DAT-012', name='Synthetic Data Product', entry_kind='entity',
    purpose='Describe a governed generated-data product through release-specific lineage, fitness evidence, privacy claims and distribution conditions.',
    scope_statement='One persistent synthetic data product identity with individually identified release versions and evidence revisions. The product record indexes generated content and its claims; source datasets, generator assets, pipeline runs, evaluation execution and distribution services remain external masters. This proposed model supports incomplete or rejected release candidates without implying permission to share them.',
    in_scope=['Product identity and synthetic classification with explicit generated, retained-real or mixed component boundaries', 'Release-pinned generation basis, intended use, schema constraints, utility and privacy evidence references', 'Local claim status, release decision references, distribution bindings and withdrawal or reassessment notices'],
    out_of_scope=['Running generators, training models, executing attacks or computing quality and privacy assessments', 'Owning source data, generic data catalog operations, schema definitions, lineage graphs or evaluator lifecycles', 'Automatic anonymisation certification, legal conclusions, universal utility thresholds, real-world observations inferred from generated records', 'Operational generation or use of dangerous-subject data; any such domain extension remains policy-level and separately reviewed'],
    boundary_notes=[
        dict(neighbor='WM-DAT-008 Data Product / Product Catalog Record', distinction='Registry parent is candidate semantic specialization. Bind its product master identity and generic terms; local content supplies synthetic-specific claims and evidence. Executable inheritance is not ratified.', source_refs=refs(1,6)),
        dict(neighbor='WM-DAT-001 Dataset and WM-DAT-004 Data Schema / Data Contract', distinction='Content snapshots and schemas are version-pinned references. A product is not each byte file, source dataset or schema; distributions and format conversions do not automatically create a new product.', source_refs=refs(1)),
        dict(neighbor='WM-DAT-005 Data Pipeline and WM-DAT-006 Data Lineage', distinction='Reference generation runs and provenance records. This model records which run supports a release and never orchestrates training, execution or the full lineage lifecycle.', source_refs=refs(2)),
        dict(neighbor='WM-DAT-007 Data Quality Evaluation', distinction='Reference assessments and retain a product-specific interpretation. Evaluators own test execution and measurement records; a utility observation is not universal approval.', source_refs=refs(3,4)),
        dict(neighbor='Masked data, simulation outputs and mixed products', distinction='Masking or sampling real rows alone does not establish synthetic origin. Rule-based generation can qualify with a declared target and use. Partially generated products must label retained real components; classification alone implies no privacy guarantee.', source_refs=refs(4,6,7)),
    ])

# These are proposed elicitation fields and local policy choices, not normative
# fields claimed to be prescribed by the cited publications.
bundles = []
def bundle(key, name, description, numbers):
    b = dict(id='dat012-b-'+key, name=name, description=description,
             rationale='Keep this product concern separately reviewable and bound to release-specific evidence without absorbing external master operations.', source_refs=refs(*numbers), layers=[])
    bundles.append(b)
    return b

def finding(b, key, lname, name, description, numbers, questions, fields, artifact):
    fid = 'dat012-f-'+key
    sr = refs(*numbers)
    f = dict(id=fid, name=name, description=description, source_refs=sr,
        questions=[dict(id=f'{fid}-q{i:02d}', kind=kind, text=text, answer_data=data.split('|')) for i,(kind,text,data) in enumerate(questions,1)],
        data_elements=[dict(id=f'{fid}-data{i:02d}',name=nm,description=desc,value_kind=vk,cardinality=card,required=req,source_refs=sr) for i,(nm,desc,vk,card,req) in enumerate(fields,1)],
        artifacts=[dict(id=fid+'-artifact',name=artifact,description='Versioned product evidence view with author, status, release target and restricted underlying evidence references. Not a substitute for the external master record.',media_or_form=['Structured record','Human-readable evidence view'],serial=True,identity_strategy='Authoritative master-system artifact ID, else governed IRI, else Dimension UUID or ULID; preserve product ID, release ID and evidence revision separately. Timestamp and digest are not identity.',source_refs=sr)],inline_only_rationale=None)
    b['layers'].append(dict(id='dat012-l-'+key,name=lname,description=description,source_refs=sr,findings=[f]))

b = bundle('designation','Product designation','Persistent product identity and the kind of generated content claimed.',[1,6])
finding(b,'identity','Product and release identity','Release identity binding',
    'A proposed identity view separates the product, release, content snapshot and metadata revision. Evidence targets exact releases, including unreleased candidates.',[1,2],[
    ('identity','Which product master and release identifiers distinguish this candidate from other versions?','product_master_id|release_id|metadata_revision'),
    ('relationship','Which predecessor and successor links concern content changes rather than metadata corrections?','previous_release_ref|successor_ref|change_kind'),
    ('ownership','Which accountable steward maintains the synthetic-specific product claims?','steward_role_ref|delegation_ref|effective_period'),
    ('temporal','What generation, release-decision and evidence-observation times apply to this version?','generation_time|decision_time|observed_at|time_precision')],
    [('Product master','Reference to the governed product identity.','reference','1',True),('Release binding','Version, content snapshot, metadata revision and predecessor references.','object','1',True)],'Synthetic product release manifest')
finding(b,'classification','Synthetic classification','Generation and mixture declaration',
    'Declare whether content is generated, partially generated or mixed and identify untouched real components. Synthetic origin is distinct from anonymisation and observed-world truth.',[4,6,7],[
    ('classification','Which components are generated, retained from real data or of unknown origin?','component_refs|origin_class|unknown_reason'),
    ('definition','What target population, scenario or data shape is this product intended to represent?','target_definition|coverage|simulation_assumptions'),
    ('evidence','What evidence distinguishes generation from masked or sampled real records?','generation_evidence_ref|classification_review'),
    ('constraint','How are synthetic labels preserved when components are joined or exported?','component_labels|export_label_policy|mixed_product_warning')],
    [('Origin declaration','Component-level origin class and rationale; unknown origin blocks an unqualified synthetic label.','collection','1..n',True),('Target context','Population or scenario, period and geography semantics; no assertion that records are real observations.','object','1',True)],'Origin and labelling declaration')

b = bundle('generation','Generation basis','Product-specific bindings to inputs, generation configuration and authority evidence.',[2,6,7])
finding(b,'inputs','Input basis','Source and authority binding',
    'Reference versioned inputs, their use roles and permission evidence. Generation may use rules or public assumptions without confidential training rows; a claimed absence needs a rationale.',[2,7],[
    ('provenance','Which input snapshots, public parameters or rules supported this release?','input_refs|versions|input_roles|no_real_data_rationale'),
    ('authority','Which recorded authority and purpose permit each source use in generation?','authority_evidence_ref|permitted_purpose|restrictions'),
    ('privacy','Which input categories or linkage keys require restricted handling?','sensitivity_classes|linkage_key_policy|authorized_view'),
    ('exception','Which missing or disputed input permissions prevent reliance on the release?','permission_gaps|dispute_ref|claim_status')],
    [('Input bindings','Typed input references with version, role and access classification.','collection','0..n',False),('Use authority assessment','Authority references or explicit not-applicable rationale, limitations and unresolved items.','object','1',True)],'Input use evidence index')
finding(b,'run','Generation trace','Generation run attestation',
    'Bind a release to an externally managed generator and run, including transformations and known reproducibility limits. Recording a run does not execute it or prove its claims.',[2,4],[
    ('provenance','Which generator artifact, configuration and run produced the admitted snapshot?','generator_ref|artifact_version|configuration_ref|run_ref'),
    ('process','Which filtering, conditioning or post-processing steps changed the generated output?','transformation_refs|order|additional_input_refs'),
    ('validation','What reproducibility claim is supported by the retained environment and randomness evidence?','environment_ref|randomness_policy|replay_evidence|reproducibility_limit'),
    ('security','Which run details must be withheld because they expose source records or secret randomness?','restricted_fields|access_policy|redaction_reason')],
    [('Run binding','External run and configuration references pinned to the content digest.','object','1',True),('Reproduction limits','Known nondeterminism, omitted environment details and permitted replay conditions.','text','1',True)],'Release generation attestation')

b = bundle('fitness','Fitness for declared use','Schema and purpose-specific evidence about useful and misleading behavior.',[1,3,6])
finding(b,'contract','Shape and constraints','Content contract binding',
    'Point to content schema and constraint checks. Shape compatibility and deliberate anomalies are distinct from semantic fidelity.',[1,3,6],[
    ('composition','Which datasets, partitions and schema versions make up this release?','content_refs|partition_refs|schema_version_refs'),
    ('constraint','Which referential, range and temporal constraints are required for the intended use?','constraint_refs|scope|profile_version'),
    ('exception','Which invalid or missing values are deliberately introduced as test cases?','deliberate_anomalies|scenario_refs|labels'),
    ('validation','Which exact snapshot passed or failed the linked content checks?','evaluation_refs|tested_digest|check_status|unexecuted_checks')],
    [('Contract references','Schemas and constraints remain externally defined with pinned versions.','collection','1..n',True),('Conformance view','Linked check results and intentional exceptions; absent tests are unknown.','object','1',True)],'Content contract evidence view')
finding(b,'utility','Use suitability','Utility and subgroup evidence',
    'Record suitability for stated tasks through externally produced metrics and reviewer interpretation. Similarity in one statistic does not establish general fitness, fairness or causal validity.',[3,4,6],[
    ('requirement','Which intended uses and acceptance criteria were defined before evaluating this release?','use_cases|criteria_refs|threshold_rationale|excluded_uses'),
    ('measurement','Which task and distribution metrics support each suitability claim?','metric_refs|values|units|baseline_refs|uncertainty|evaluation_ref'),
    ('quality','How do minority groups, rare events and missingness differ within the evaluated scope?','subgroup_refs|coverage_limits|error_bounds|unevaluated_groups'),
    ('decision','Which uses were accepted, rejected or left unassessed by the responsible reviewer?','use_decisions|reviewer_role|rationale|validity_period')],
    [('Suitability claims','Use-specific decisions with baseline, metric, units, uncertainty and exceptions.','collection','1..n',True),('Assessment bindings','External evaluation versions and exact target snapshots; prevent train/test contamination claims without evidence.','collection','0..n',False)],'Use suitability evidence matrix')

b = bundle('protection','Privacy and disclosure claims','Separate empirical disclosure assessment from formal mechanism guarantees.',[4,5,7])
finding(b,'disclosure','Disclosure assessment','Residual disclosure evidence',
    'Reference a threat-scoped assessment of release content and accompanying metadata. Passing a finite set of tests is not proof of anonymity or absence of future attacks.',[4,5,7],[
    ('privacy','Which protected subjects, auxiliary information and recipient assumptions define the disclosure assessment?','protected_unit|threat_model_ref|recipient_context|auxiliary_data_scope'),
    ('evidence','What authorized assessments considered copying, membership or attribute disclosure?','assessment_refs|test_families|target_digest|findings|untested_threats'),
    ('security','Could released examples, reports or lineage metadata expose protected input information?','metadata_review_ref|sensitive_outputs|redactions'),
    ('decision','Who accepted the residual risk for the stated audience and until what reassessment trigger?','risk_acceptance_ref|approver_role|audience|review_trigger')],
    [('Disclosure assessment binding','Threat context, authorized assessment reference, findings and uncertainty; no attack execution here.','object','1',True),('Residual claim status','Unassessed, qualified, rejected or accepted for a specified context; not a legal guarantee.','code','1',True)],'Disclosure claim evidence view')
finding(b,'guarantee','Formal privacy qualification','Mechanism guarantee binding',
    'Formal privacy is optional. A claim requires mechanism-specific evidence and a cumulative accounting reference; absent evidence stays unverified and never defaults to zero privacy loss.',[4],[
    ('classification','Is a formal privacy guarantee claimed, absent, unverified or not applicable for this release?','guarantee_state|rationale|scope'),
    ('requirement','Which mechanism, privacy unit, adjacency and trust assumptions define the claimed guarantee?','mechanism_ref|privacy_unit|adjacency|trust_model|proof_ref'),
    ('measurement','Which privacy definition, parameters and accountant support the cumulative release claim?','definition_variant|epsilon|delta_if_applicable|accountant_ref|cumulative_bound|related_releases'),
    ('exception','Which extra data accesses or implementation deviations fall outside the proved mechanism?','deviation_refs|additional_accesses|composition_review|claim_limitations')],
    [('Guarantee state','Explicit state; a product may exist without a differential privacy claim.','code','1',True),('Formal claim evidence','Mechanism, parameters, implementation assurance and accountant bindings required only when a formal claim is made.','object','0..1',False)],'Formal privacy claim record')

b = bundle('release','Release and consumption','Qualified approval and distribution metadata tied to exact evidence.',[1,5,6])
finding(b,'decision','Release qualification','Audience-specific release decision',
    'A local product record stores a reference to an authorized release decision and its scope. Evidence completeness, legal status, permitted audience and product state remain separate.',[5,6,7],[
    ('authority','Which decision authority approved or refused this snapshot for the specified audience?','decision_ref|authority_role|audience|snapshot_digest'),
    ('requirement','Which licence, purpose and source-agreement conditions constrain this release?','licence_ref|purpose_restrictions|agreement_refs|jurisdiction_profile'),
    ('state','Is the release proposed, under review, approved for a scope, refused or withdrawn?','release_state|effective_at|decision_basis'),
    ('access','Which evidence can each reviewer or recipient see without exposing restricted material?','recipient_scope|evidence_view_policy|restriction_reason')],
    [('Release decision binding','External decision reference with snapshot and audience; not permission inferred from a status string.','object','0..1',False),('Release claim state','Local projection of decision evidence with unknown and refusal states.','code','1',True)],'Release qualification record')
finding(b,'distribution','Consumer binding','Distribution and disclosure notice',
    'Each distribution identifies format, snapshot and permitted use, with synthetic labels and known limitations. A downloadable URL is not an access grant or a quality guarantee.',[1,6],[
    ('interoperability','Which distribution metadata maps to catalogue terms and which local extensions remain unmapped?','mapping_profile_ref|distribution_refs|unmapped_fields|loss_report'),
    ('identity','Which checksum and snapshot identify the content delivered by each distribution?','distribution_id|snapshot_ref|digest_algorithm|digest_value'),
    ('access','What access route and recipient conditions apply to each delivery option?','service_ref|access_policy_ref|recipient_conditions'),
    ('constraint','Which synthetic notice and unsuitable-use warnings accompany every consumer view?','notice_ref|synthetic_label|use_limits|contact_role')],
    [('Distribution bindings','Delivery references, format, content integrity and applicable conditions.','collection','0..n',False),('Consumer notice','Clear origin label, tested uses, limitations and accountable contact role.','object','1',True)],'Distribution notice manifest')

b = bundle('continuity','Evidence continuity','Reassessment and scoped retirement without rewriting prior claims.',[1,2,5,6])
finding(b,'reassessment','Review continuity','Claim reassessment and supersession',
    'New evidence or changed context creates a new claim revision. A claim update does not alter already released bytes or silently renew a release decision.',[1,2,3,4],[
    ('event','Which incident, new assessment or changed use invalidates reliance on earlier evidence?','trigger_ref|affected_claims|affected_release_refs'),
    ('lifecycle','Which claim or release supersedes this one and which prior conclusions remain disputed?','supersession_refs|dispute_status|affected_audiences'),
    ('temporal','When did the changed evidence become effective and when was it recorded?','effective_at|observed_at|recorded_at|valid_until'),
    ('process','Which notices and reevaluation requests were recorded for affected consumers?','notice_refs|assessment_request_refs|delivery_evidence|unreachable_consumers')],
    [('Reassessment entry','Trigger, affected immutable evidence revision, successor and recorded notices.','collection','0..n',False),('Evidence currency','Evidence validity period and unresolved reassessment status.','object','1',True)],'Claim reassessment register')
finding(b,'retirement','Retirement and records','Withdrawal and retention binding',
    'Retirement marks local reliance and distribution status without claiming deletion of all copies. Sensitive retained evidence remains subject to separately governed retention and erasure.',[1,5,6,7],[
    ('retention','Which retention schedules and holds apply separately to product metadata, reports and payloads?','retention_policy_refs|record_classes|hold_refs|disposition_dates'),
    ('lifecycle','Which authority requested withdrawal and which distributions are affected?','withdrawal_decision_ref|distribution_refs|withdrawal_state'),
    ('evidence','Which acknowledgements distinguish requested withdrawal from confirmed local removal?','acknowledgement_refs|deletion_attestations|uncontrolled_copies'),
    ('exception','What minimum lawful tombstone preserves references when restricted evidence is erased?','tombstone_fields|legal_basis_ref|redaction_policy|unresolved_references')],
    [('Disposition binding','Retention and withdrawal instructions remain policy references with scoped acknowledgements.','object','1',True),('Uncontrolled copies','Known inability to recall third-party copies; never claim universal erasure.','text','0..1',False)],'Withdrawal and disposition evidence view')

functions = []
for key, name, description, inputs, outputs, preconditions, effects, ns in [
    ('register','Register a synthetic release candidate','Create a local synthetic-specific candidate linked to an existing product master.', ['Product master reference','Release and origin declarations'], ['Candidate evidence view','Refusal with unresolved bindings'], ['Steward role is authorized','Product identity resolves','Origin classification is supported or explicitly unknown'], ['Record candidate state without granting distribution access'], [1,6]),
    ('bind-lineage','Bind generation evidence','Attach verified references to input and run records without copying source rows.', ['Release ID and expected revision','Input and run attestations'], ['Versioned lineage binding','Mismatch or access refusal'], ['Reference access allowed','Run output digest matches candidate','Use authority state recorded'], ['Add evidence revision; do not run a pipeline or expose protected configuration'], [2,7]),
    ('record-fitness','Record a suitability interpretation','Bind external assessment outputs to use-specific claims.', ['Release digest','Assessment references','Criteria and reviewer interpretation'], ['Qualified suitability matrix','Untested or unsupported result'], ['Reviewer authorized','Assessment targets this snapshot','Units, baselines and limits recorded'], ['Record accepted, rejected or unknown use claims without executing evaluation'], [3,6]),
    ('record-privacy','Record a privacy claim','Attach empirical or formal claim evidence with distinct states.', ['Disclosure assessment reference','Optional formal guarantee evidence','Related release accounting reference'], ['Qualified privacy claim view','Incomplete evidence refusal'], ['Privacy reviewer authorized','Target and audience match','No inferred zero budget or unproved guarantee'], ['Record claim revision; never calculate attacks, certify anonymity or allocate external budgets'], [4,5]),
    ('bind-decision','Bind release decision','Record the externally authorized decision for a precise audience and snapshot.', ['Decision reference','Snapshot digest','Audience and conditions'], ['Release qualification projection','Refusal for missing or stale authority'], ['Decision authority verified','Required evidence available','No unresolved blocking local policy condition'], ['Update local release claim state only; no upload, access expansion or publication action'], [5,6,7]),
    ('record-withdrawal','Record reassessment or withdrawal','Record changed evidence and referenced withdrawal instructions.', ['Affected release and expected revision','Trigger and authority references','Acknowledgement references'], ['Supersession or withdrawal view','Unresolved copy and retention list'], ['Record steward authorized','Target versions resolved','Retention and erasure constraints checked'], ['Mark local claims and distributions for review; do not delete remote data or promise recall'], [1,2,6]),
]:
    functions.append(dict(id='dat012-fn-'+key,name=name,description='Proposed local operation, not implemented. '+description,inputs=inputs,outputs=outputs,preconditions=preconditions+['Expected metadata revision matches current revision'],effects=effects,source_refs=refs(*ns)))

composition = []
for target,relation,purpose,required,ns in [
    ('WM-DAT-008 Data Product / Product Catalog Record','EXTEND','Candidate registry parent specialization: bind one product master and generic product policy; add only synthetic-specific claims. No executable inheritance is certified.',True,[1,6]),
    ('WM-DAT-001 Dataset','REFERENCE','Bind generated output snapshots and optional input datasets without owning their lifecycle.',True,[1,2]),
    ('WM-DAT-004 Data Schema / Data Contract','REFERENCE','Pin schemas and constraints used to interpret generated content; definitions stay external.',False,[1,3]),
    ('WM-DAT-005 Data Pipeline','REFERENCE','Reference generation runs if a pipeline is used; no execution or scheduling ownership.',False,[2]),
    ('WM-DAT-006 Data Lineage','REFERENCE','Bind external lineage evidence; local run selection is not a full lineage graph.',False,[2]),
    ('WM-DAT-007 Data Quality Evaluation','REFERENCE','Bind assessment results with product-specific interpretations; no evaluation execution.',False,[3,4]),
    ('W3C DCAT 3, PROV-O and DQV','ALIGN','Conceptual catalogue, provenance and quality mappings; implementer must pin and test a profile before claiming conformance.',False,[1,2,3]),
]:
    composition.append(dict(target=target,relation=relation,purpose=purpose,required=required,source_refs=refs(*ns)))

service = dict(
 dimension=dict(owner_package_requirements=['Name the accountable product steward and adopting Dimension without a fixed company owner','Bind product master, namespace, release policy and source-use authority roles','Pin privacy, evidence access, retention and interoperability profiles before operational adoption'],namespace_guidance='Stable lower-kebab-case IDs in the adopting Dimension namespace; keep product, release, content and evidence revision identities distinct.',registry_links=['vr.wm-dat-012','WM-DAT-008 candidate parent','WM-DAT-001, WM-DAT-004, WM-DAT-005, WM-DAT-006 and WM-DAT-007 reference bindings']),
 canon_and_patch=dict(canonicalization_rules=['This is a noncanonical reviewable draft. Canonicalization here means deterministic record handling, not promotion of research assurance.','Normalize identifiers without merging product versions, distributions or real and generated components; retain origin and evidence status.'],patch_rules=['Require role, purpose, expected revision, change reason and evidence reference; append a new metadata revision.','Changed content receives a new release snapshot; corrected metadata can retain content identity with a distinct revision.'],compatibility_rules=['Do not silently widen audience, redefine the privacy unit or carry evidence across changed snapshots.','Schema, intended-use, input or mechanism changes require compatibility and claim review under the adopting profile.']),
 artifact_rules=dict(identity_priority=['Authoritative master-system identifier','Governed global identifier or IRI','UUID or ULID assigned by the adopting Dimension'],timestamp_rule='Use RFC 3339 timestamps with seconds and an explicit offset or Z. Distinguish event time, effective time and observation or ingestion time; preserve uncertainty without inventing precision.',serial_naming_rule='Keep stable artifact identity and separate monotonically governed revision labels. Dates and checksums are attributes, never sole identifiers.',integrity_rule='Record digest algorithm, digest, target release and evidence provenance. Restrict raw exemplars and seeds. Integrity checks establish byte continuity, not fidelity, privacy or authority.'),
 policies=['Proposed model policies are design choices grounded in cited evidence; sources do not prescribe these field names or state codes.','Synthetic origin, empirical disclosure testing, formal privacy, lawful use and release permission are separate claims. Unknown never means safe.','Keep generated labels with every distribution; preserve mixed-origin component notices and negative suitability findings.','Only authorized local evidence changes are proposed functions. External generation, testing, sharing and deletion require separately governed systems and authority.','A valid research schema is not a usable instance schema, privacy proof, standards conformance or independent review.'],
 crud=dict(read=['Enforce purpose and recipient-specific access at every scope; public catalogue visibility does not expose restricted reports or source links.'],create=['Bind existing product identity, candidate release and declared origin; require authority to store each evidence field. Missing assessment can be stored as unknown but cannot support approval.'],update=['Use revision checks and explicit claim provenance; stale evidence must not silently remain valid for a changed release.'],delete=['Retire local claims and preserve only lawful minimal tombstones. Apply retention schedules, erasure obligations and holds separately to metadata, reports and payloads.','Adopting-Dimension storage policy and external dataset masters own physical deletion; this model records acknowledgements and does not delete source data or guarantee recall of public copies.']),
 roles=[dict(name=role,responsibilities=rs) for role,rs in [
 ('Product steward',['Maintain synthetic classification, use context and accountable references']),
 ('Generation custodian',['Attest externally produced run and configuration bindings without exposing restricted inputs']),
 ('Utility reviewer',['Interpret release-specific fitness evidence and rejected uses']),
 ('Privacy reviewer',['Qualify disclosure and formal privacy evidence with explicit uncertainty']),
 ('Release authority',['Approve audience and conditions through an external decision record']),
 ('Records custodian',['Apply scoped retention and withdrawal policy through authorized systems'])]],
 access=dict(default_rule='Deny access to restricted evidence and payloads unless purpose, role and release scope permit it; reviewable research metadata does not authorize dataset access.',scopes=['bundle','layer','finding','artifact'],exceptions=['Any exceptional access needs an authorized, time-limited decision with purpose and minimum necessary view.','Public sanitized summaries may omit source locations and sensitive metrics; retain an access-controlled mapping and an explicit omission notice.'],audit_requirements=['Record actor role, purpose, target release, expected revision, decision basis and outcome in the adopting audit system.','Do not copy confidential example rows, credentials, raw seeds or attack outputs into public evidence views.']),
 agents_bootstrap=dict(filename='AGENTS.md',required_fields=['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL'],read_order=['Nearest owner and Dimension policies','AGENTS.md and spec.yaml with visible holds','Product release binding and applicable evidence/access profile','Referenced masters and qualified evidence before any local claim change']))

coverage = dict(claim='Source-grounded proposed research structure for a persistent synthetic data product and its release-specific evidence. Selected primary documents support a reviewable draft; independent review, direct source verification and operational profile validation remain open.',confidence='medium',checklist=[dict(dimension=dim,status=status,notes=note) for dim,status,note in [
 ('identity','covered','Product master, release, snapshot and evidence revision are separate.'),
 ('lifecycle','covered','Local candidate, decision, supersession and withdrawal claims reference external authority.'),
 ('relationships','covered','Candidate parent and optional neighbors preserve their master operations.'),
 ('temporal','covered','Generation, effective, observation and record times are separate.'),
 ('provenance','covered','Input, generator, run and transformations are pinned through references.'),
 ('ownership','covered','Role-based stewardship and authority; no fixed company owner.'),
 ('validation','covered','Release-specific evidence and negative results; execution delegated.'),
 ('access','covered','Recipient and evidence scopes are distinct from catalogue visibility.'),
 ('retention and deletion','covered','Scoped retention, erasure, holds and incomplete recall are explicit.'),
 ('interoperability','gap','Conceptual vocabulary links present; executable mappings and pinned neighbor profiles pending.'),
 ('direct properties','covered','Origin class, schema, scope, distribution integrity, utility and privacy claim states are nonphysical properties.'),
 ('recognition','covered','Generation evidence and labels support recognition without assuming perfect anonymity.'),
 ('capabilities and failure','covered','Six proposed local operations have preconditions, refusals and limited effects.'),
 ('spatial','covered','Target geography and synthetic coordinates describe represented scope, not verified observed locations.'),
 ('privacy','covered','Empirical risk and optional formal guarantees remain separate.'),
 ('modality coverage','gap','Tabular and statistical examples dominate evidence; multimodal and complex relational profiles need further review.')]],
 known_omissions=['No executable nested instance schemas, external adapters, thresholds or benchmark fixtures are supplied.','No generator is run, dataset evaluated, formal privacy accountant implemented or source licence adjudicated.','Modality-specific text, image, longitudinal, graph, simulation and multi-table evaluation requirements remain deferred.','No independent external review or direct HTTP status measurement in this sandbox.'],conflicts=[],regional_assumptions=['NIST material is technical government guidance, not a universal legal standard.','ONS and ICO examples are institution- or UK-specific; local law, source rights and sector obligations need qualified review.'],adversarial_checks=['Challenge synthetic labels when real records are retained or memorized.','Reject general fitness inferred from one distribution metric or an untested subgroup.','Reject an epsilon-only privacy claim with no unit, mechanism, assumptions or cumulative context.','Distinguish identical-copy redistribution and post-processing from fresh private-data access; defer formal accounting to its external evidence.','Reject public availability inferred from catalogue registration and complete deletion inferred from a withdrawal notice.','Challenge claims copied to a new release without matching content digest.'])

result = dict(schema_version='1.0.0',model=model,sources=sources,structure=dict(bundles=bundles),functions=functions,composition=composition,service_layers=service,coverage=coverage)
write('codex.result.json',result)
with (ROOT/'planning/VERCY-UNIFIED-MEGA-REGISTRY.csv').open(encoding='utf-8-sig',newline='') as h:
    row=next(r for r in csv.DictReader(h) if r['model_id']=='WM-DAT-012')
with (ROOT/'planning/VERCY-MODEL-RELATIONS.csv').open(encoding='utf-8-sig',newline='') as h:
    relations=[r for r in csv.DictReader(h) if 'WM-DAT-012' in r.values()]
assert not row['legacy_alias']
write('registry-context.json',dict(record=row,relations=relations,legacy_input='No legacy_alias or existing_spec_ref in registry.'))
(HERE/'codex.prompt.md').write_text('# Local Codex research boundary\n\nExactly WM-DAT-012, sequence 295. Research and local package only. Claude and Grok skipped by owner override. Supplement is an untrusted lead.\n\n## Registry context\n\n'+json.dumps(row,indent=2)+'\n\n## Known relations\n\n'+json.dumps(relations,indent=2)+'\nRegistry parent WM-DAT-008 is a candidate specialization; no relation-ledger rows matched.\n\n## Previous-version material (non-authoritative)\n\nNo legacy alias. Supplement reviewed as untrusted preparation, with dispositions in source-review.md.\n\n## Machine-gate preflight\n\nUse repository schema and semantic validator; preserve source, review and conformance holds.\n',encoding='utf-8')
write('provider-attempts.json',dict(model_id='WM-DAT-012',sequence=295,provider_mode='single-provider-waiver',policy_ref='research/provider-policy.json',current_run=dict(date='2026-10-06',owner_instruction='Skip Claude and Grok external passes; no external attempts authorized for this run.',providers=[dict(provider=p,status='skipped',attempt_count=0,result_admitted=False,reason='Owner override under the existing single-provider waiver') for p in ('claude','grok')]),active_provider='codex'))
write('codex.manifest.json',dict(model_id='WM-DAT-012',provider='codex',status='complete',completed_at=NOW,method='Local source-grounded research using primary web documents; no external provider pass.',result='codex.result.json',output_sha256=hashlib.sha256((HERE/'codex.result.json').read_bytes()).hexdigest()))
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-DAT-012')
(HERE/'check_sources.py').write_text(checker,encoding='utf-8')
write('source-http-checks.json',dict(model_id='WM-DAT-012',status='not-attempted',reason='Direct HTTP checks are blocked by the sandbox per owner instruction. Prepared check_sources.py for the coordinator; no local network request was attempted.',source_count=len(sources),http_200_count=None,sources=[dict(source_id=s['id'],url=s['url'],http_status=None,status='unmeasured') for s in sources]))
print('Serialized WM-DAT-012 only: 7 sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts, 6 proposed functions.')
