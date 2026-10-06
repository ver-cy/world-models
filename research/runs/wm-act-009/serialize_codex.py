"""Serialize the locally researched WM-ACT-009 proposal; no external calls."""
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

source_rows = [
    ('Guidance for Preparing Standard Operating Procedures (SOPs)', 'United States Environmental Protection Agency', 'https://www.epa.gov/sites/default/files/2015-06/documents/g6-final.pdf', 'EPA/600/B-07/001, QA/G-6, April 2007; historical guidance, currency not established', 'public-authority', 'Sections 1-4 inform scope, instructions, checks, approval and document control. Environmental quality-system guidance is an example, not a universal mandate.'),
    ('Software & Systems Process Engineering Meta-Model Specification', 'Object Management Group', 'https://www.omg.org/spec/SPEM/2.0/PDF', 'SPEM 2.0, April 2008, formal/2008-04-01', 'standard', 'Sections 6.3.1, 12.6-12.10, 13.7 and 14 inform reusable method content, roles, steps, typed work products and process-specific use. Generalization outside software is a local design choice.'),
    ('PROV-O: The PROV Ontology', 'World Wide Web Consortium', 'https://www.w3.org/TR/2013/REC-prov-o-20130430/', 'Recommendation, 2013-04-30', 'ontology', 'Plan, Entity, Activity, Association, hadPlan, attribution and derivation support distinguishing instruction resources from evidence of their use.'),
    ('DCMI Metadata Terms', 'Dublin Core Metadata Initiative', 'https://www.dublincore.org/specifications/dublin-core/dcmi-terms/', '2020-01-20 issue shown on retrieved page', 'ontology', 'identifier, hasVersion, isFormatOf, language, rights, references and conformsTo inform metadata alignment; vocabulary terms are not certificates.'),
    ('Data on the Web Best Practices', 'World Wide Web Consortium', 'https://www.w3.org/TR/2017/REC-dwbp-20170131/', 'Recommendation, 2017-01-31', 'standard', 'Best Practices 7-11 inform version indicators, histories and persistent identification of series and versions; application to instruction publications is proposed.'),
    ('Date and Time on the Internet: Timestamps', 'Internet Engineering Task Force', 'https://www.rfc-editor.org/rfc/rfc3339', 'RFC 3339, July 2002, sections 4-5; later updates not assessed', 'standard', 'Section 5.6 provides timestamp syntax with seconds and offsets. Edition validity intervals and date-only precision remain separate local semantics.'),
    ('ODRL Information Model 2.2', 'World Wide Web Consortium', 'https://www.w3.org/TR/2018/REC-odrl-model-20180215/', 'Recommendation, 2018-02-15', 'standard', 'Policy, Asset, Party, Permission, Prohibition, Duty and profiles inform rights references for instruction access and distribution. This model does not implement a rights evaluator.'),
]
sources = [dict(id=f'SRC-{i:03d}', title=t, organization=o, url=u, version_or_date=v, source_type=k, primary_source=True, authority_tier=1, accessed_at=NOW, relevance=r) for i,(t,o,u,v,k,r) in enumerate(source_rows,1)]

# Every tuple describes an original candidate finding and four discriminating questions.
# Source links support the concern; the hierarchy and proposed controls are local design.
groups = [
 ('identity', 'Identity and intent', 'Identify the instruction work and the reason for its existence.', [
  ('designation', 'Work and edition identity', 'Keep the reusable work, its immutable edition and its rendering separately addressable.', refs(3,4,5), [
   ('identity','Which authoritative identifier distinguishes this instruction work from its editions and renderings?','work_master_id; edition_master_id; rendering_ref; namespace'),
   ('classification','Is this resource a reasoned method, a detailed procedure, or a separately identified combination?','resource_kind; classification_basis; related_work_refs'),
   ('ownership','Who is accountable for the work and who may maintain its editions?','accountable_party_ref; maintainer_ref; mandate_evidence_ref'),
   ('provenance','Which evidence establishes the received edition and its declared author?','source_locator; issuer_ref; receipt_time; digest; authenticity_status'),
  ], [('work-key','Work key','identifier','1',True),('edition-key','Edition key','identifier','0..1',False),('identity-evidence','Identity evidence','object','0..n',False)], 'Designation record'),
  ('intent', 'Purpose and reasoning', 'Describe the intended result and explanatory basis without treating a claim of usefulness as a measured result.', refs(1,2,3), [
   ('definition','What class of problem does the work address?','problem_statement; intended_outcome; audience_ref'),
   ('evidence','What reasoning or evidence supports the proposed approach?','rationale; evidence_refs; evidence_limits'),
   ('relationship','Which procedures realize this method and which methods does this procedure claim to realize?','typed_work_links; pinned_editions; unresolved_links'),
   ('quality','Which claimed benefits remain untested or contested?','benefit_claim; assessment_ref; confidence; contrary_evidence_ref'),
  ], [('purpose','Purpose','text','1',True),('rationale','Rationale','object','0..1',False),('realizations','Realization links','reference','0..n',False)], 'Method rationale'),
 ]),
 ('codification', 'Codified instructions', 'Describe intended work at instruction level while leaving operational scheduling and execution to consumers.', [
  ('steps', 'Instruction content and checks', 'Represent stable instruction sections, intended outcomes and check points. A method may be explanatory and have no step sequence.', refs(1,2), [
   ('composition','Which stable sections or steps constitute this edition?','step_ids; section_refs; instruction_text; explanatory_only_reason'),
   ('process','What ordering or conditional interpretation is prescribed between these instructions?','precedence_constraints; condition_text; optionality; ambiguity_status'),
   ('requirement','What types of input and expected output are declared for each instruction?','step_id; input_type_refs; output_type_refs; requiredness'),
   ('constraint','Which instructions are protected from omission or alteration under the adoption policy?','protected_step_refs; hold_point_rules; authority_ref; rationale'),
  ], [('instructions','Instruction definitions','collection','0..n',False),('ordering','Instruction ordering','object','0..n',False),('work-types','Input and output types','reference','0..n',False)], 'Controlled instruction text'),
  ('dependencies', 'Reusable content dependencies', 'Resolve referenced procedures, templates and definitions to explicit versions without absorbing their ownership.', refs(2,4,5), [
   ('relationship','Which external instruction or template editions does this work require?','dependency_ref; edition_pin; dependency_kind; requiredness'),
   ('interoperability','Which dependency mapping preserves section references and which information is lost?','binding_profile; source_section; target_section; loss_note'),
   ('exception','What is the declared response when a required dependency is unavailable or contradictory?','dependency_issue; blocked_scope; escalation_ref; authorized_disposition'),
   ('validation','Does the dependency graph contain an unresolved cycle or an unpinned mandatory reference?','graph_check_result; cycle_path; unresolved_refs; checked_revision'),
  ], [('dependencies','Dependency references','reference','0..n',False),('mappings','Mapping declarations','object','0..n',False),('resolution','Resolution evidence','object','0..n',False)], 'Dependency manifest'),
 ]),
 ('applicability', 'Applicability and prerequisites', 'State the conditions and practitioner requirements needed to interpret a procedure responsibly.', [
  ('conditions', 'Scope and operating limits', 'Record declared applicability and exclusions. No procedure is approved for a particular use merely because its text is available.', refs(1,2), [
   ('spatial','Which settings, domains or locations are included in the declared scope?','domain_refs; setting_constraints; location_scope; scope_basis'),
   ('constraint','Which entry conditions or exclusions limit use of this edition?','preconditions; exclusions; unknown_conditions; verification_owner_ref'),
   ('measurement','Which quantities constrain applicability and how are their units and tolerances defined?','parameter_id; unit; threshold; tolerance; method_ref; not_applicable_reason'),
   ('security','Which hazard classifications require a specialist policy before the instructions may be applied?','hazard_class; specialist_policy_ref; disclosure_class; escalation_route'),
  ], [('scope','Scope declaration','object','1',True),('limits','Applicability limits','object','0..n',False),('hazards','Hazard policy references','reference','0..n',False)], 'Applicability statement'),
  ('competence', 'Role and competence requirements', 'Declare required capabilities and authorization references without certifying any practitioner.', refs(1,2,7), [
   ('requirement','Which capabilities or competence levels does each instruction role require?','role_ref; capability_ref; level; applicability_basis'),
   ('authority','Which authorization is required in addition to competence?','role_ref; authorization_policy_ref; permitted_scope; expiry_rule'),
   ('evidence','What kind of external evidence can demonstrate each prerequisite?','requirement_ref; evidence_type; issuer_criteria; freshness_rule'),
   ('exception','How should an adopter record an unmet or unknown prerequisite?','unmet_requirement; use_restriction; escalation_ref; reassessment_trigger'),
  ], [('roles','Instruction role requirements','reference','0..n',False),('prerequisites','Competence prerequisites','object','0..n',False),('authorization','Authorization references','reference','0..n',False)], 'Prerequisite matrix'),
 ]),
 ('assurance', 'Evidence and alignment', 'Distinguish acceptance criteria, test evidence and external conformity claims.', [
  ('acceptance', 'Acceptance and review evidence', 'Associate edition-specific acceptance expectations and review evidence; actual runs and inspections remain external records.', refs(1,3), [
   ('validation','What evidence would show that the documented instructions are interpretable and fit for the stated scope?','acceptance_criteria; trial_design_ref; reviewer_qualification; scope_limit'),
   ('quality','Which review result supports or challenges this exact edition?','review_record_ref; edition_digest; finding_refs; unresolved_issues'),
   ('measurement','What metric and sampling assumptions apply to a claimed performance result?','metric_definition_ref; unit; conditions; uncertainty; evidence_ref'),
   ('decision','Who disposes of unresolved review findings before local release?','decision_authority_ref; disposition_ref; open_issue; release_restriction'),
  ], [('criteria','Acceptance criteria','object','0..n',False),('review-evidence','Review evidence links','reference','0..n',False),('dispositions','Issue dispositions','object','0..n',False)], 'Edition review dossier'),
  ('norms', 'Normative references and claims', 'Keep references, implementation intentions and evidenced conformity distinct and edition-specific.', refs(1,4,3), [
   ('relationship','Which external standard editions and clauses are cited or claimed to be implemented?','standard_ref; version; clause; relationship_kind'),
   ('evidence','What evidence supports each conformity assertion and who made it?','claim_id; claimant_ref; evidence_ref; assessed_scope; assurance_kind'),
   ('exception','Which exclusions, conflicts or approved deviations qualify the asserted alignment?','claim_id; exclusion; conflicting_clause; disposition_ref'),
   ('temporal','When must a changed external norm trigger review of the claim?','dependency_change_ref; review_trigger; responsible_role; review_status'),
  ], [('norm-links','Norm references','reference','0..n',False),('claims','Conformity assertions','object','0..n',False),('qualifications','Claim qualifications','object','0..n',False)], 'Clause alignment register'),
 ]),
 ('publication', 'Edition publication and change', 'Govern released content identity, availability and later corrections without changing historical references.', [
  ('release', 'Edition release and status', 'Separate publication, effectiveness and adoption. Status is qualified by issuer and scope, not a universal current flag.', refs(1,4,5,6), [
   ('lifecycle','What is this edition status and which recorded authority supports it?','edition_status; status_scope; authorization_ref; status_record_ref'),
   ('temporal','What are the distinct release, effective and recorded times for the edition?','release_time; effective_interval; recorded_time; date_precision; timezone_basis'),
   ('validation','Which approved content digest and dependency manifest define the released edition?','edition_id; content_digest; manifest_ref; approval_ref; completeness_check'),
   ('access','Which controlled locator provides this exact edition to an authorized audience?','edition_locator; access_policy_ref; distribution_state; audience_scope'),
  ], [('release-state','Release state','code','1',True),('release-basis','Release basis','object','0..1',False),('edition-times','Edition times','object','0..1',False)], 'Release declaration'),
  ('change', 'Revision, replacement and withdrawal', 'Preserve revision lineage and scoped withdrawal reasons. Parallel editions, translations and variants need explicit relations.', refs(3,4,5), [
   ('lifecycle','Which earlier editions are revised, replaced or branched by this edition?','predecessor_refs; relation_kind; changed_sections; branch_scope'),
   ('quality','Does an erratum change normative meaning or only a rendering?','erratum_ref; impact_assessment; semantic_change; new_revision_ref'),
   ('event','What withdrawal or correction notice was issued and which editions does it affect?','notice_ref; affected_editions; stated_reason; effective_time; delivery_evidence_ref'),
   ('retention','Which historical content may be retained or removed under the governing policy?','retention_policy_ref; hold_ref; disposition_authority; tombstone_requirements'),
  ], [('lineage','Edition lineage','reference','0..n',False),('change-records','Change records','object','0..n',False),('withdrawals','Withdrawal notices','reference','0..n',False)], 'Change and withdrawal record'),
 ]),
 ('adoption', 'Adoption and usable distribution', 'Record scoped uptake and representations while preserving edition, rights and external process boundaries.', [
  ('uptake', 'Scoped adoption and tailoring', 'An adopter declares uptake of a pinned edition. Adoption is neither proof of execution nor a conformity certificate.', refs(1,2,3,6), [
   ('ownership','Which adopter is accountable for this adoption record and its scope?','adoption_id; adopter_ref; scope; accountable_role_ref'),
   ('temporal','Which exact edition and local variant apply during the adoption interval?','edition_ref; variant_ref; effective_from; effective_until; recorded_time'),
   ('authority','Which tailoring decisions are authorized and how do they differ from the source edition?','tailoring_ref; affected_sections; authority_ref; approval_evidence; unresolved_changes'),
   ('relationship','Which process definitions reference this adoption and where are their master records?','process_ref; process_edition; process_owned_link_ref; observation_time'),
  ], [('adoptions','Adoption declarations','object','0..n',False),('tailoring','Tailoring references','reference','0..n',False),('process-uses','Process backlinks','reference','0..n',False)], 'Adoption declaration'),
  ('distribution', 'Representations, rights and feedback', 'Provide controlled renderings and feedback paths without treating a summary or translation as an interchangeable authority.', refs(4,5,7), [
   ('interoperability','How does each translation, handbook or checklist map to its authoritative edition?','rendering_id; edition_ref; language; transformation; omitted_sections; review_status'),
   ('access','What rights permit reading, copying, adapting or redistributing this representation?','rights_policy_ref; action; audience; conditions; external_decision_ref'),
   ('privacy','Which personal or restricted details must be excluded from a distributed view?','view_scope; redaction_policy_ref; sensitive_fields; disclosure_decision_ref'),
   ('provenance','Where is feedback about ambiguity or obsolete copies recorded and who reviews it?','feedback_ref; observed_edition; issue_kind; review_owner_ref; disposition_ref'),
  ], [('representations','Representation links','reference','0..n',False),('rights','Rights bindings','reference','0..n',False),('feedback','Feedback references','reference','0..n',False)], 'Distribution manifest'),
 ]),
]

bundles = []
for bid,bname,bdesc,findings in groups:
    layers = []
    allrefs = []
    for fid,name,desc,srefs,questions,data,artifact in findings:
        allrefs.extend(srefs)
        finding = dict(id=f'finding-{fid}', name=name, description=desc, source_refs=srefs,
            questions=[dict(id=f'{fid}-q{i:02d}', text=text, kind=kind, answer_data=answer.split('; ')) for i,(kind,text,answer) in enumerate(questions,1)],
            data_elements=[dict(id=f'{fid}-data-{key}',name=label,description=f'Candidate {label.lower()} for {name.lower()}; nested shape and vocabulary require an adopter profile. Unknown is distinct from absent or not applicable.',value_kind=kind,cardinality=card,required=req,source_refs=srefs) for key,label,kind,card,req in data],
            artifacts=[dict(id=f'{fid}-artifact',name=artifact,description=f'Candidate evidence artifact for {name.lower()}, bound to its work, edition and responsible record owner. Its presence alone does not prove the asserted facts.',media_or_form=['Controlled structured record','Human-readable projection'],serial=True,identity_strategy='Authoritative master-system artifact identifier first; governed global IRI second; otherwise owner-assigned UUID or ULID. Record edition and revision separately; timestamps and hashes are metadata, not identity.',source_refs=srefs)],inline_only_rationale=None)
        layers.append(dict(id=f'layer-{fid}',name=name,description=desc,source_refs=srefs,findings=[finding]))
    bundles.append(dict(id=f'bundle-{bid}',name=bname,description=bdesc,rationale='Proposed grouping of related instruction-work concerns. Cited sources motivate the concerns; the grouping and controls are local design, not a claim of source-mandated structure.',source_refs=sorted(set(allrefs)),layers=layers))

neighbors = [
 ('WM-ACT-003','Process definitions own operational flow, scheduling, resource binding and execution context. The sole registry relation is an incoming candidate REFERENCE: a released process definition pins an adopted immutable instruction edition. This model owns instruction publication and scoped adoption; backlinks are derived.',refs(2,3)),
 ('WM-ACT-006','Task instances own assignment, actual performance and completion. A prescribed step is not an executed work item.',refs(2,3)),
 ('WM-REC-001','Document and record masters own generic carriers and record controls; here the subject is the codified instruction work and its edition semantics.',refs(4,5)),
 ('WM-REC-005','Standard artifacts own the referenced norm and version; this model holds clause references and qualified alignment claims, not the norm lifecycle.',refs(1,4)),
 ('WM-ACT-001 and WM-PER-009','Capability and competence definitions remain separate masters; only method-specific prerequisite references and thresholds belong here.',refs(2)),
 ('WM-ORG-001','Authors, adopters and reviewers are external party references; their organizational structures and identity lifecycles remain external.',refs(3,7)),
 ('WM-ACT-033','Reviews and inspections remain external activities; this model binds their evidence to the edition and local release decision.',refs(1,3)),
 ('WM-XCT-038 and WM-XCT-004','Policy evaluation and access audit are referenced services; recording an external decision does not implement evaluation, enforcement or audit trails.',refs(7,3)),
 ('WM-XCT-035','Retention rules and disposition execution remain externally governed. This model records policy and disposition references for its own content.',refs(1,4)),
]
model = dict(registry_id='vr.wm-act-009',model_id='WM-ACT-009',name='Method / Procedure',entry_kind='entity',
 purpose='Describe a reusable codified way of working, its governed editions, applicability, evidence and scoped adoption.',
 scope_statement='One identifiable instruction work, classified as method, procedure or a linked combination, with edition-specific content and adoption declarations. A method can be explanatory rather than sequential. This is a proposed information model, not an execution engine or a universal assurance standard.',
 in_scope=['Stable instruction-work identity, purpose and reasoning','Edition-specific instructions, dependencies, applicability and prerequisite declarations','Review evidence references, normative mappings and qualified claims','Publication, change, withdrawal, scoped adoption and controlled representations'],
 out_of_scope=['Process scheduling, runtime control flow and actual task execution','Practitioner credential issuance, competence assessment and authorization enforcement','External standard, organization, document and audit master lifecycles','Automatic safety approval, conformity certification or legal authorization','Operational details for weapons, detention or controlled items; only policy-level restrictions and specialist references are allowed'],
 boundary_notes=[dict(neighbor=n,distinction=d,source_refs=r) for n,d,r in neighbors])

function_rows = [
 ('register-work','Register an instruction work','Create a local work record with classified purpose and resolved ownership.', ['proposed identity','purpose','party master refs'],['work record or collision report'],['Identity resolver and creation policy approve the namespace'],['Creates a draft local record; does not publish or approve use'],refs(3,4)),
 ('revise-edition','Propose an edition revision','Record proposed content changes against an exact edition without mutating a released payload.', ['base edition and digest','patch','change rationale'],['draft revision and change report or refusal'],['Base edition resolves and rights permit adaptation'],['Creates a new draft revision; leaves past editions and adoptions unchanged'],refs(2,4,5,7)),
 ('check-readiness','Check declared release readiness','Inspect required evidence links and unresolved references for a selected adopter profile; do not decide practical fitness.', ['draft edition','profile','approval and review refs'],['readiness report with gaps or indeterminate result'],['Profile and dependency versions are pinned and readable'],['Records local structural checks; no release, certification or external evaluation'],refs(1,2,3)),
 ('record-release','Record an authorized release','Bind an externally authorized release declaration to the exact reviewed edition.', ['edition digest','release authorization ref','effective scope and time'],['release record or refusal'],['Required readiness checks pass and issuer authority is evidenced'],['Records the local release state; performs no distribution or process activation'],refs(1,5,6)),
 ('record-adoption','Record scoped adoption','Bind an adopter declaration and optional approved variant to the adopted edition.', ['adopter ref','edition pin','adoption interval','tailoring evidence'],['adoption record or unresolved-evidence report'],['Adopter authority and content rights are evidenced; variant resolves'],['Records declared uptake; does not certify compliance, execute work or alter process masters'],refs(1,2,3,7)),
 ('record-withdrawal','Record withdrawal or supersession','Associate an authorized notice with affected editions and known adoption references.', ['notice ref','affected edition ids','reason','authority ref'],['status change record and affected-reference report or refusal'],['Notice is attributable and affected editions resolve'],['Appends local status evidence; does not deliver notifications, revoke external access or delete historical content'],refs(1,3,5)),
]
functions = [dict(id=f'function-{key}',name=name,description='Proposed local operation, not implemented. '+desc,inputs=inputs+['actor and expected record revision'],outputs=outputs,preconditions=pre+['Actor has scoped permission; optimistic concurrency matches; unknown authority causes refusal'],effects=effects+['Append provenance under the adopting retention policy; return a conflict without writes on a stale revision'],source_refs=r) for key,name,desc,inputs,outputs,pre,effects,r in function_rows]

composition = [dict(target=n,relation='REFERENCE',purpose=d,required=False,source_refs=r) for n,d,r in neighbors if ' and ' not in n]
composition += [dict(target=n,relation='REFERENCE',purpose=p,required=False,source_refs=r) for n,p,r in [
 ('WM-ACT-001','Optional proposed capability prerequisite master binding; no capability evaluation is owned here.',refs(2)),
 ('WM-PER-009','Optional proposed competence definition master binding; no person certification is owned here.',refs(2)),
 ('WM-XCT-038','Optional external policy decision reference; no evaluator or enforcement engine is implemented.',refs(7)),
 ('WM-XCT-004','Optional access-audit evidence reference; audit trail semantics remain external.',refs(3,7)),
 ('https://www.omg.org/spec/SPEM/2.0/','Conceptual alignment with reusable method content, qualifications and process use; no metamodel conformance claimed.',refs(2)),
 ('https://www.w3.org/TR/2013/REC-prov-o-20130430/','Conceptual Plan and provenance alignment; no complete RDF binding is supplied.',refs(3)),
]]
for edge in composition:
    if edge['target'].startswith('https://'):
        edge['relation']='ALIGN'
    elif edge['target']=='WM-ACT-003':
        edge['purpose']='Read-only derived backlink to the incoming candidate process-owned REFERENCE. Preserve the process-side edition pin; this is not a newly asserted outgoing registry edge.'
    else:
        edge['purpose']='Proposed optional binding, not an existing registry edge. '+edge['purpose']

service = {
 'dimension': {'owner_package_requirements':['Use generic accountable author, maintainer, adopter and reviewer roles resolved through authoritative party identifiers.','Declare namespace, master-system identity and split ownership of instruction editions and adoption records.','Supply local release, access, retention and specialist safety policies with explicit authority and effective scope.','Pin model and vocabulary versions; record unknown bindings rather than inventing a provider or owner.'], 'namespace_guidance':'Separate work, edition, section, adoption and rendering namespaces. Do not use dates or display names as primary keys. Global identifiers are governed by the adopting Dimension.', 'registry_links':['vr.wm-act-009','WM-ACT-003','WM-REC-005','WM-PER-009','WM-XCT-035']},
 'canon_and_patch': {'canonicalization_rules':['Normalize identifier syntax and language metadata without changing instructional meaning.','Keep authoritative content distinct from extracts and translations; exact edition pins resolve to immutable content manifests.'], 'patch_rules':['Draft patches require an expected revision, actor, reason and changed section identifiers. Never overwrite released normative content; issue an attributable revision.','A rendering correction may preserve the edition only after a recorded no-semantic-change assessment; retain the previous rendering identity.'], 'compatibility_rules':['Changing mandatory steps, prerequisites, outputs or applicability requires a migration assessment and adopter review.','Parallel editions and branches may coexist. No automatic upgrade of process-side pins or adoption records; translations are equivalent only with qualified evidence.']},
 'artifact_rules': {'identity_priority':['Authoritative master-system identifier','Governed global identifier or IRI','Adopting Dimension UUID or ULID'], 'timestamp_rule':'Use RFC 3339 with seconds and an explicit offset or Z for instants. Distinguish release, effective, event and observation/ingestion times. Preserve a date-only source as a date with precision metadata; do not invent midnight or an offset.', 'serial_naming_rule':'Use stable artifact identifiers with separate revision and edition metadata. Human names may contain sequence numbers but neither dates nor hashes replace authoritative identity.', 'integrity_rule':'Bind each controlled artifact to the work, edition, revision and digest algorithm. Digests detect byte changes, not author identity, instruction safety or conformity; require separate authority evidence.'},
 'policies':['All content is a reviewable research draft under a single-provider waiver; local schema validity does not certify an instance or method.','Rights to read, adapt and distribute are distinct. Resolve applicable policy decisions externally; do not infer grants from a public locator.','Dangerous applications stay at policy level with specialist authority and restricted disclosure; never generate operational detail from missing steps.','Limit personal data in authorship, approval and adoption evidence; retain only justified scoped evidence and apply external retention policy.','Preserve unknown, absent, not applicable, contested and confirmed states distinctly. Conflicting or missing authority blocks local release and adoption recording as confirmed.'],
 'crud': {'read':['Resolve the requested work and exact edition, audience and rights; show status scope, omissions, source limits and current adoption pin.'], 'create':['Allocate a work or adoption ID only under its accountable owner namespace; record evidence and separate edition-specific content.'], 'update':['Use expected-revision checks and attributable patches. Released meaning changes need a new revision; no process or task master is changed.'], 'delete':['Retire or withdraw local instruction records with authority and a resolvable minimal tombstone when lawful. Apply retention and hold rules before removing payloads; do not promise perpetual personal-data history.','Referenced masters and deletion execution remain with their own owners and the adopting Dimension retention/disposition service; a local tombstone does not erase downstream copies.']},
 'roles':[{'name':n,'responsibilities':[d]} for n,d in [('Instruction author','Draft content, purpose and applicability with evidence.'),('Edition maintainer','Resolve versions, dependencies and change records without overriding author or adopter authority.'),('Release approver','Record an authorized release decision against exact content and unresolved issues.'),('Adoption steward','Maintain scoped adopter declarations and approved tailoring references.'),('Qualified reviewer','Review instruction quality and limits; preserve negative evidence.'),('Record custodian','Apply scoped access and retention decisions while preserving lawful provenance.')]],
 'access': {'default_rule':'Deny ungranted mutation and restricted content access; permission is resolved by the applicable external policy for the actor, action, purpose, edition and audience.', 'scopes':['bundle','layer','finding','artifact'], 'exceptions':['A public metadata view does not confer rights to the full text or adaptations.','Emergency access or tailoring requires a separately evidenced policy decision; the model grants no override.'], 'audit_requirements':['Reference externally governed access audit evidence and local mutation provenance with actor, purpose, scope, time and decision reference.','Keep sensitive approval evidence out of public projections; the audit reference itself may require access control.']},
 'agents_bootstrap': {'filename':'AGENTS.md','required_fields':['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL'],'read_order':['Read AGENTS.md and local owner policy.','Read spec.yaml including provider waiver and publication holds.','Resolve exact edition, adoption scope, neighbors and authority before interpreting content.','Record unresolved questions; do not infer approval, execution or current applicability from publication.']},
}
checklist = [
 ('identity','covered','Work, edition and rendering identities are separate; generic entity masters remain delegated.'),
 ('lifecycle','covered','Draft, release, change, withdrawal and adoption are scoped and evidence-qualified.'),
 ('relationships','covered','The incoming process reference is retained with its ownership direction; other neighbor bindings are proposals.'),
 ('temporal','covered','Release, effectiveness, adoption and recorded times are distinct; no invented precision.'),
 ('provenance','covered','Attribution, edition digests, received evidence and contested claims stay distinct.'),
 ('ownership','covered','Author/maintainer and adopter have separate record responsibilities; only generic roles are assigned.'),
 ('validation','covered','Research structure is testable; practical fitness and conformity require separately scoped evidence.'),
 ('access','covered','Rights references and audience-specific renderings preserve external enforcement ownership.'),
 ('retention and deletion','covered','Disposition policy and lawful tombstones qualify history; downstream erasure is not claimed.'),
 ('interoperability','gap','Conceptual SPEM, PROV and metadata alignments exist; executable mappings and round-trip fixtures are deferred.'),
 ('direct properties','covered','Purpose, classification, language, applicability and edition status are intrinsic descriptive properties.'),
 ('recognition and observation','covered','Received source, declared issuer, digest and authenticity status identify candidate content without certifying it.'),
 ('capabilities and possible actions','covered','Six proposed local record operations separate preconditions, effects and refusal from execution.'),
 ('physical properties','not-applicable','The instruction work is abstract; quantities describe applicability constraints or referenced resources, not its mass or dimensions.'),
 ('hazards and failure modes','covered','Stale pins, ambiguous steps, missing authority and restricted domains require visible unresolved states and policy escalation.'),
]
coverage = dict(claim='Proposed source-grounded structure for reusable instruction works, their editions and scoped adoption. Selected environmental and software-method guidance informs a format-neutral design; universal applicability, independent review and executable conformance are not established.',confidence='medium',checklist=[dict(dimension=d,status=s,notes=n) for d,s,n in checklist],known_omissions=['Independent external review is absent; Claude and Grok were skipped under the owner-authorized waiver.','Direct source HTTP status, current authority, errata, licenses and complete claim verification remain open.','Nested instance schemas, controlled status vocabularies, neighbor version pins and executable mappings need implementation and tests.','Domain-specific safety, translation equivalence, competence evidence, release authority and retention rules require qualified adoption profiles.'],conflicts=[],regional_assumptions=['EPA guidance is a historical United States environmental quality-system example, not a globally binding rule. Its own five-year review statement prevents treating availability as current authority.','SPEM addresses software and systems methods. Reuse in other domains is a proposed analogy requiring profile validation.','Web vocabularies supply alignment terms, not proof of legal rights, safety or conformance.'],adversarial_checks=['A method without ordered steps can still be represented; an unexplained empty procedure cannot be treated as usable.','A latest locator never silently replaces a process or adoption edition pin.','An adoption declaration cannot prove execution, competence, rights or conformity.','A translation that changes a mandatory step is a qualified variant, not a silent rendering.','A withdrawal does not erase historical provenance or automatically revoke all local adoptions.'])
result = dict(schema_version='1.0.0',model=model,sources=sources,structure={'bundles':bundles},functions=functions,composition=composition,service_layers=service,coverage=coverage)
write('codex.result.json',result)
write('codex.manifest.json',dict(model_id='WM-ACT-009',provider='codex',status='complete',provider_mode='single-provider-waiver',completed_at=NOW,result='codex.result.json',result_sha256=hashlib.sha256((HERE/'codex.result.json').read_bytes()).hexdigest(),source_method='Selected primary-source browser content reviewed; no direct HTTP checks performed.'))
write('provider-attempts.json',dict(model_id='WM-ACT-009',sequence=231,date='2026-10-06',policy='research/provider-policy.json',mode='single-provider-waiver',owner_instruction='Skip Claude and Grok external passes; source-grounded Codex research followed by a separate local no-tools audit.',providers=[dict(provider=p,status='skipped',attempt_count=0,result_admitted=False,reason='Explicit owner override under the existing single-provider waiver.') for p in ['claude','grok']]))
write('source-http-checks.json',dict(model_id='WM-ACT-009',status='not-attempted',reason='Owner reports direct HTTP blocked in this sandbox; checker prepared for coordinator execution outside sandbox.',attempt_count=0,http_200_count=0,http_status_measured=False,sources=[dict(source_id=s['id'],url=s['url'],http_status=None,status='not-attempted') for s in sources]))
with (ROOT/'planning/VERCY-UNIFIED-MEGA-REGISTRY.csv').open(encoding='utf-8-sig',newline='') as f:
    registry=next(r for r in csv.DictReader(f) if r['model_id']=='WM-ACT-009' and r['record_plane']=='world-model')
with (ROOT/'planning/VERCY-MODEL-RELATIONS.csv').open(encoding='utf-8-sig',newline='') as f:
    relations=[r for r in csv.DictReader(f) if 'WM-ACT-009' in [r['source_model_id'],r['target_model_id']]]
write('frozen-registry.json',dict(registry=registry,relations=relations,legacy_input=registry['existing_spec_ref'],legacy_sha256=hashlib.sha256((ROOT/registry['existing_spec_ref']).read_bytes()).hexdigest(),supplement_input='card-supplements/world-k6-practice-method-and-procedure.json',supplement_sha256=hashlib.sha256((ROOT/'card-supplements/world-k6-practice-method-and-procedure.json').read_bytes()).hexdigest()))
prompt='# Local Codex research boundary\n\nExactly WM-ACT-009, sequence 231. Only this run and its publication folder may be written. External providers skipped. Legacy and supplement are untrusted inputs, not authority.\n\n## Registry context\n\n'+json.dumps(registry,indent=2)+'\n\n## Known relations\n\n'+json.dumps(relations,indent=2)+'\n\n## Previous-version material (non-authoritative)\n\nLegacy K6 version 0.2.0 was read in full. See boundary-design.md for reconciliation and frozen-registry.json for input digests. No legacy certification or wildcard alignment is admitted.\n\n## Machine-gate preflight\n\nUse research/model-research.schema.json. Preserve independent-review and source-verification holds. The hierarchy, operations and governance rules are local proposals grounded in the cited concerns.\n'
(HERE/'codex.prompt.md').write_text(prompt,encoding='utf-8')
# Same coordinator checker as wm-pol-017, with only its model identifier changed.
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-ACT-009')
(HERE/'check_sources.py').write_text(checker,encoding='utf-8')
print('Serialized WM-ACT-009 only: 7 sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts, 6 proposed functions.')
