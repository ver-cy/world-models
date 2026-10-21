"""Serialize the local, source-grounded WM-MEM-001 research proposal only."""
import csv
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
NOW = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def write(name, data):
    (HERE/name).write_text(json.dumps(data, ensure_ascii=True, indent=2)+'\n', encoding='utf-8')

def refs(*numbers):
    return [f'SRC-{number:03d}' for number in numbers]

source_rows = [
    ('Data Catalog Vocabulary (DCAT) - Version 3', 'W3C', 'https://www.w3.org/TR/vocab-dcat-3/', 'Recommendation, 2024-08-22', 'standard', 'Dataset, distribution and service distinctions; catalog alignment and version metadata. Does not specify memory-store runtime behavior.'),
    ('PROV-O: The PROV Ontology', 'W3C', 'https://www.w3.org/TR/prov-o/', 'Recommendation, 2013-04-30', 'ontology', 'Entity, collection, membership, derivation, attribution and invalidation vocabulary; provenance does not certify truth.'),
    ('ODRL Information Model 2.2', 'W3C', 'https://www.w3.org/TR/odrl-model/', 'Recommendation, 2018-02-15', 'standard', 'Policies, parties, assets, constraints and policy conflict strategies; expression is distinct from enforcement.'),
    ('NIST SP 800-53 Revision 5: Security and Privacy Controls for Information Systems and Organizations', 'NIST', 'https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf', 'September 2020, includes updates as of 2020-12-10; later catalog releases not reconciled', 'public-authority', 'Selected AC-3, AU-9, CP-9, SI-10, SI-11 and SI-12 controls inform local access, audit, continuity, admission and retention questions. Tailoring is required; no certification claimed.'),
    ('RFC 9110: HTTP Semantics', 'IETF', 'https://www.rfc-editor.org/rfc/rfc9110.html', 'June 2022, STD 97', 'standard', 'Sections 8.8 and 13.1.1 support representation validators and conditional mutation. An optional HTTP binding does not establish distributed transactions.'),
    ('RFC 8493: The BagIt File Packaging Format (V1.0)', 'RFC Editor Independent Submission', 'https://www.rfc-editor.org/rfc/rfc8493.html', 'October 2018, Informational, BagIt 1.0', 'first-party-doc', 'Payload manifests and completeness/checksum validation inform optional transfer receipts. The format does not establish semantic compatibility, authenticity or access rights.'),
    ('RFC 3339: Date and Time on the Internet: Timestamps', 'IETF', 'https://www.rfc-editor.org/rfc/rfc3339.html', 'July 2002, Standards Track; later updates not reconciled', 'standard', 'Section 5.6 timestamp syntax and explicit offsets support recorded operational instants. Logical ordering, uncertain times and durations need separate fields.'),
]
sources = [dict(id=f'SRC-{i:03d}', title=t, organization=o, url=u, version_or_date=v, source_type=k, primary_source=True, authority_tier=1 if k in ('standard','public-authority','ontology') else 2, accessed_at=NOW, relevance=r) for i,(t,o,u,v,k,r) in enumerate(source_rows,1)]

# Each row gives one distinct layer/finding, four nonduplicative questions,
# and candidate answer fields. These are design proposals, not source mandates.
rows = [
('identity', 'Store identity and classification', 'Logical store identity', refs(1,2),
 'Proposed root: one governed logical store with a stable master identity, independent of endpoint, physical backend, index or snapshot. A store may be empty and may hold multiple memory classes. Catalog metadata can describe its corpus and service separately.',
 [('identity','Which master identifier and namespace distinguish this store from its endpoints and snapshots?','master_id; namespace; endpoint_refs; snapshot_refs'),
  ('classification','Which memory classes and persistence profile does the store admit?','class_scheme; scheme_version; admitted_classes; persistence_profile'),
  ('relationship','How is the store related to catalogued datasets without equating the store to a distribution?','dataset_refs; service_refs; mapping_version; distinction'),
  ('exception','When does a split or merger create a new store identity instead of a revision?','continuity_rule; predecessor_refs; successor_refs; decision_evidence')],
 [('master-id','Master identifier','identifier','1',True),('namespace','Store namespace','identifier','1',True),('classification','Classification profile','object','1',True),('catalog-links','Catalog links','collection','0..n',False)], 'Store identity record'),
('custody', 'Accountability and operational scope', 'Custody and purpose boundary', refs(3,4),
 'Proposed responsibilities separate accountable steward, storage custodian, delegated agent and data subject. Control of infrastructure does not confer ownership of every memory. Scope can be personal, session, project or shared, with explicit purpose and tenancy boundaries.',
 [('ownership','Who is accountable for this store and which custodians have only delegated operational duties?','steward_ref; custodian_refs; delegation_refs; responsibility_limits'),
  ('definition','Which purposes and scope classes justify persistence in this store?','purpose_codes; scope_class; scope_ref; prohibited_uses'),
  ('constraint','Which residency and tenant boundaries apply to payloads and derived copies?','tenant_ref; residency_profile; replica_locations; exceptions'),
  ('authority','What evidence permits a transfer of custody without silently expanding access?','transfer_authority; receiving_custodian; policy_revision; approval_ref')],
 [('steward','Accountable steward','reference','1',True),('scope','Scope and purpose','object','1',True),('custody','Custody assignments','collection','1..n',True),('residency','Residency profile','reference','0..1',False)], 'Custody and scope declaration'),
('membership', 'Membership and lineage', 'Referenced membership revisions', refs(2,7),
 'Proposed membership records bind a store revision to separately identified memory items and their revisions. Membership does not transfer the item master or imply its factual correctness. Removal from this store is distinct from erasing every copy elsewhere.',
 [('composition','Which item identities and revisions belong to the declared store view?','item_refs; revision_refs; membership_revision; view_scope'),
  ('temporal','Which times describe membership validity and which describe recording or observation?','valid_from; valid_until; recorded_at; observed_at; unknown_time_reason'),
  ('provenance','What formation or import evidence explains each membership addition?','formation_refs; import_refs; asserting_actor; evidence_refs'),
  ('quality','How are empty membership and an incompletely enumerated membership distinguished?','enumeration_state; completeness_scope; count_observed; observed_at')],
 [('members','Member references','collection','0..n',False),('membership-revision','Membership revision','identifier','1',True),('enumeration','Enumeration status','code','1',True),('membership-times','Membership time assertions','object','0..1',False)], 'Membership manifest'),
('admission', 'Admission and trust boundary', 'Admission and quarantine routing', refs(2,4),
 'Proposed admission checks validate the declared item profile, provenance and authority before membership is accepted. Untrusted memory content is data and cannot modify control policy. Quarantine and trust assessments retain external identities; a failed check does not imply that a claim is false.',
 [('validation','Which schema and provenance checks are required before an item is admitted?','item_profile_version; check_results; provenance_refs; unresolved_fields'),
  ('security','How are untrusted instructions prevented from becoming store control policy?','data_control_boundary; enforcement_ref; rejection_rule; review_role'),
  ('state','Which admission states distinguish pending review from accepted or rejected membership?','admission_state; reason_codes; decision_ref; effective_revision'),
  ('relationship','Which quarantine and trust assessment references govern reconsideration?','quarantine_refs; trust_assessment_refs; reviewer_ref; reconsideration_basis')],
 [('admission-profile','Admission profile','reference','1',True),('admission-result','Admission decision','object','1',True),('review-links','Quarantine and trust links','collection','0..n',False)], 'Admission decision receipt'),
('grants', 'Access and sharing', 'Effective grant evaluation', refs(3,4),
 'Proposed access evaluates tenant, authenticated subject, purpose, resource scope, action, current grant version and item restrictions. Store membership never grants access by itself. Policy conflicts or unavailable authority evidence produce a denied or indeterminate decision, with no release until resolved.',
 [('access','Which current grants authorize a particular subject and action in this tenant?','subject_ref; tenant_ref; grant_refs; action; evaluated_at'),
  ('constraint','How do store restrictions and item restrictions combine for a requested view?','store_policy_version; item_policy_versions; combination_rule; decision'),
  ('exception','What is returned when grants conflict or the policy service is unavailable?','conflict_class; unavailable_dependency; deny_or_indeterminate; retry_rule'),
  ('privacy','How are existence clues in identifiers and membership counts limited for unauthorized readers?','disclosure_profile; filtered_fields; count_policy; audit_ref')],
 [('policy-binding','Policy bindings','collection','1..n',True),('grant-binding','Grant references','collection','0..n',False),('decision-context','Evaluation context','object','1',True)], 'Access evaluation receipt'),
('recall', 'Recall and derived views', 'Release eligibility and revocation', refs(2,3,4),
 'Proposed store release checks current eligibility even when a candidate was found through a stale index or cache. Retrieval, ranking, recall events and context assembly remain external. An authorized read does not authorize later sharing; revocation obligations and their completion evidence are tracked separately.',
 [('process','At which boundary is current eligibility checked before a candidate leaves the store?','release_boundary; checked_item_revision; grant_revision; decision_ref'),
  ('relationship','Which index and recall references identify a derived retrieval path without becoming the master?','index_refs; index_revision; recall_event_ref; authoritative_item_ref'),
  ('lifecycle','How does revocation reach cached views and outstanding release requests?','revocation_ref; affected_views; propagation_state; pending_release_rule'),
  ('evidence','What distinguishes a candidate match from an item actually released or used in a context?','candidate_refs; released_refs; context_assembly_ref; outcome_status')],
 [('release-profile','Release profile','reference','1',True),('derived-views','Derived view references','collection','0..n',False),('revocation-state','Revocation propagation','object','0..1',False)], 'Release eligibility receipt'),
('revision', 'Mutation and revision control', 'Conditional configuration mutation', refs(2,5),
 'Proposed configuration and membership mutations require a current revision precondition and an authorized actor. Repeated requests have explicit outcome records. HTTP If-Match is one possible representation binding; it is neither a global lock nor a universal transaction protocol.',
 [('requirement','Which revision and authority must a mutation present before it can be accepted?','expected_revision; actor_ref; authorization_ref; change_scope'),
  ('event','How is an accepted mutation distinguished from a rejected or uncertain request?','request_id; outcome; prior_revision; resulting_revision; rejection_reason'),
  ('exception','How are concurrent conflicting updates and repeated request identifiers handled?','conflict_rule; request_fingerprint; prior_outcome; retry_decision'),
  ('provenance','Which evidence links a new revision to its predecessor and responsible operation?','predecessor_revision; operation_ref; actor_ref; evidence_digest')],
 [('revision-token','Current revision token','identifier','1',True),('change-set','Proposed change set','object','1',True),('mutation-outcome','Mutation outcome','object','1',True)], 'Mutation receipt'),
('lifecycle', 'Availability and continuity', 'Store state and recovery evidence', refs(1,4,7),
 'Proposed lifecycle states distinguish planned, active, read-only, suspended, retiring and retired stores; the state list is local. Health observations and recovery objectives are distinct from measured recovery outcomes. Restores must reconcile later erasures and revoked grants before any release resumes.',
 [('lifecycle','Which transitions are authorized from the current store state and who may approve them?','current_state; proposed_state; transition_rule; approving_role'),
  ('measurement','Which observation supports the reported capacity and availability at a given time?','metric_name; value; unit; method; observed_at; uncertainty'),
  ('requirement','Which recovery point and recovery time objectives have tested evidence?','objective_profile; test_ref; actual_loss_interval; actual_recovery_duration'),
  ('security','How does a restored snapshot reconcile later deletions and revocations before reopening?','snapshot_revision; erasure_watermark; grant_watermark; reconciliation_status')],
 [('store-state','Store lifecycle state','code','1',True),('health','Health observations','collection','0..n',False),('recovery','Recovery assurance','object','0..1',False)], 'Continuity assessment'),
('retention', 'Retention and forgetting', 'Retention obligations and exceptions', refs(3,4,7),
 'Proposed store configuration binds versioned external retention policies and determines which item classes they govern. Expiry, exclusion from recall, erasure request and completed disposal are distinct states. Holds need scope, authority, expiry or review date; they do not authorize ordinary use of retained payloads.',
 [('retention','Which retention policy revision applies to each membership class and copy category?','policy_ref; policy_revision; member_class; copy_category; applicability'),
  ('temporal','What event starts the retention period and how is an unknown start handled?','trigger_type; trigger_ref; start_time; duration; unknown_handling'),
  ('authority','Which authority can impose or release a scoped retention hold?','hold_ref; authority_ref; covered_items; review_due; release_basis'),
  ('exception','How are conflicting retention and erasure requirements referred for resolution?','conflicting_policy_refs; applicable_profile; responsible_reviewer; interim_access_rule')],
 [('retention-bindings','Retention policy bindings','collection','1..n',True),('holds','Scoped hold references','collection','0..n',False),('retention-evaluation','Retention evaluation','object','1',True)], 'Retention applicability assessment'),
('disposal', 'Disposal and propagation', 'Evidence of bounded erasure', refs(2,4),
 'Proposed disposal tracks the declared copy inventory, including derived indexes, summaries, replicas and backups. A tombstone or missing search result is not proof of erasure. Minimal lawful evidence may survive under its own policy, while payload history remains subject to disposal. Unreachable copies keep the result incomplete.',
 [('retention','Which payloads and derived copies are included in a disposal request?','request_ref; member_refs; copy_inventory; derived_refs; exclusions'),
  ('evidence','What evidence demonstrates completion for each in-scope copy category?','copy_ref; disposal_method_ref; completion_receipt; verification_state'),
  ('exception','How are unreachable replicas and unexpired backup schedules reported?','pending_copy_refs; expected_expiry; retry_owner; residual_risk'),
  ('privacy','What minimal tombstone may remain without retaining erased content or unnecessary identifiers?','tombstone_fields; necessity_basis; retention_limit; access_scope')],
 [('disposal-request','Disposal request reference','reference','1',True),('copy-dispositions','Copy dispositions','collection','1..n',True),('completion','Bounded completion state','code','1',True)], 'Disposal propagation report'),
('portability', 'Portability and storage bindings', 'Transfer and migration boundaries', refs(1,2,6),
 'Proposed store metadata binds versioned interfaces and optional export packages without selecting a commercial backend. Transfer records preserve source identity, provenance, policy obligations and migration losses. Checksums establish byte consistency only; imports require semantic and authority review before admission.',
 [('interoperability','Which versioned schema and interface bindings support a portable store view?','schema_uri; schema_version; interface_uri; supported_operations; limitations'),
  ('composition','Which portability package represents the selected revision and permitted export scope?','package_ref; store_revision; export_scope; excluded_items; destination_ref'),
  ('validation','Which checks separate byte integrity from identity mapping and policy compatibility?','checksum_result; identity_map; policy_mapping; semantic_validation; unresolved_losses'),
  ('exception','Which migration losses or inaccessible references prevent automatic import?','loss_report; unresolved_refs; admission_state; human_review_ref')],
 [('bindings','Versioned storage and interface bindings','collection','1..n',True),('transfer','Transfer assessment','object','0..1',False),('package-links','Portability package references','collection','0..n',False)], 'Transfer compatibility report'),
('assurance', 'Assurance and evidence', 'Scoped audit and acceptance claims', refs(2,4,6),
 'Proposed assurance claims name the assessed store revision, tenant scope, test method and unresolved failures. Audit references protect sensitive payloads through minimized records and separate access. No assertion of correct recall, universal memory quality or compliance follows from a structurally valid catalog package.',
 [('evidence','Which revision and tenant scope does an assurance statement actually cover?','assessed_revision; tenant_scope; observation_window; evidence_refs'),
  ('validation','Which acceptance cases test empty stores, revoked grants and incomplete erasure?','case_refs; expected_outcomes; actual_results; unresolved_failures'),
  ('access','Who can inspect or administer audit evidence independently of store payload access?','auditor_roles; audit_admin_roles; access_policy; separation_rule'),
  ('quality','Which uncertainties limit any claim that the store is ready for operational use?','open_findings; untested_bindings; source_limits; independent_review_status')],
 [('assurance','Assurance statement','object','1',True),('audit-links','Audit evidence references','collection','0..n',False),('limitations','Open limitations','collection','0..n',False)], 'Store assurance report'),
]

bundle_rows = [
 ('identity-governance','Identity and governance','Identify the logical resource and its accountable scope.',[0,1]),
 ('membership-admission','Membership and admission','Describe what belongs to the store and how admission is governed.',[2,3]),
 ('access-release','Access and release','Bind access decisions and release obligations to current policy.',[4,5]),
 ('change-continuity','Change and continuity','Distinguish revision, state, observation and recovery evidence.',[6,7]),
 ('retention-disposal','Retention and disposal','Separate retention authority from proof of bounded disposal.',[8,9]),
 ('exchange-assurance','Exchange and assurance','Describe portability, explicit losses and scoped assurance.',[10,11]),
]
layers=[]
for key,layer_name,finding_name,srefs,description,questions,elements,artifact in rows:
    finding_id='finding-'+key
    finding=dict(id=finding_id,name=finding_name,description=description,source_refs=srefs,
        questions=[dict(id=f'{finding_id}-q{i}',kind=k,text=q,answer_data=a.split('; ')) for i,(k,q,a) in enumerate(questions,1)],
        data_elements=[dict(id=f'data-{key}-{ek}',name=n,description=f'Candidate {n.lower()} field for {finding_name.lower()}; nested schemas and code lists require a pinned adoption profile.',value_kind=vk,cardinality=c,required=req,source_refs=srefs) for ek,n,vk,c,req in elements],
        artifacts=[dict(id='artifact-'+key,name=artifact,description=f'Versioned evidence for {finding_name.lower()}, with store revision, scope, responsible role, uncertainty and restricted evidence references. Payload inclusion follows the applicable access and retention policy.',media_or_form=['application/json','human-readable report'],serial=True,identity_strategy='Use the authoritative master-system artifact identifier first; otherwise allocate a namespace-qualified stable identifier plus revision. A content digest checks bytes and never substitutes for semantic identity. Never encode a timestamp as the sole identity.',source_refs=srefs)],inline_only_rationale=None)
    layers.append(dict(id='layer-'+key,name=layer_name,description=description,source_refs=srefs,findings=[finding]))
bundles=[]
for key,name,description,indices in bundle_rows:
    sr=sorted({ref for i in indices for ref in layers[i]['source_refs']})
    bundles.append(dict(id='bundle-'+key,name=name,description=description,rationale='Proposed grouping of distinct store-level questions; cited specifications support component concepts, not this exact hierarchy.',source_refs=sr,layers=[layers[i] for i in indices]))

neighbors=[
 ('WM-DAT-001 Dataset','Registry parent is qualified ALIGN only. A managed store is not identical to a catalogued dataset, service, distribution or physical database.',refs(1)),
 ('WM-MEM-002 Memory Item','Items retain distinct identity, content, validity and provenance. Store membership is a reference with its own revision, not ownership of the item master.',refs(2)),
 ('WM-MEM-006 Memory Formation Event; WM-MEM-008 Memory Consolidation','Formation and consolidation events explain membership or derived items; their event and transformation details remain external.',refs(2)),
 ('WM-MEM-007 Memory Recall Event; WM-MEM-013 Context Assembly','Recall and context assembly record retrieval and downstream use; store release eligibility alone cannot establish either event.',refs(2,3)),
 ('WM-MEM-010 Memory Retention and Forgetting Policy; WM-MEM-011 Memory Scope and Sharing Grant','Store-level bindings apply externally mastered policy and grant revisions. Their full lifecycles are not redefined here.',refs(3,4)),
 ('WM-MEM-012 Memory Portability Package; WM-MEM-014 Retrieval Index','Packages and indexes are derivative resources with distinct identities, revisions and disposal obligations; neither is the store master.',refs(1,2,6)),
 ('WM-MEM-009 Memory Conflict and Precedence Rule; WM-MEM-017 Context Policy','Content conflict resolution and context precedence are external. This store controls policy admission and release without declaring which stored assertion is true.',refs(2,3)),
 ('WM-MEM-018 Memory Trust Assessment; WM-MEM-019 Memory Poisoning Incident; WM-MEM-020 Memory Quarantine and Redaction','Trust, incident and quarantine masters remain external. Only eligibility decisions, restricted references and policy-level obligations belong here.',refs(2,4)),
]
model=dict(registry_id='vr.wm-mem-001',model_id='WM-MEM-001',name='Memory Store',entry_kind='entity',purpose='Describe one governed logical store of agent memory with explicit identity, custody, scope, tenancy, release and retention obligations.',scope_statement='A persistent identity for a logical memory store, including stores configured for temporary contents. The root is independent of physical storage, item identities, retrieval indexes and consuming agents. This is a proposed research model with local operation contracts, not an implemented storage system or a claim of cognitive memory.',in_scope=['Stable store identity, admitted memory classes, custody, purpose and tenant boundaries','Membership references, admission evidence, grants, release eligibility and revision control','Store lifecycle, observed service properties, retention bindings, disposal progress, portability and assurance'],out_of_scope=['Memory item content schemas, learned procedures, model weights, biological memory and hardware memory','Retrieval ranking algorithms, embedding implementation, truth adjudication, context assembly and autonomous agent execution','Physical backend implementation, cryptographic key material, legal determinations and operational security attack procedures'],boundary_notes=[dict(neighbor=n,distinction=d,source_refs=r) for n,d,r in neighbors])

fnrows=[
 ('register-store','Register a store description','Create a proposed local store record without provisioning storage.', ['master identity','namespace','steward and scope','policy bindings'], ['identity unique within namespace','accountable steward authorized','required scope and profile resolved'], ['new description revision or refusal','provenance receipt'], ['Creates local metadata only; no endpoint or grant is created.'],refs(1,2,3)),
 ('assess-admission','Assess a membership proposal','Produce a local admission assessment for a separately mastered item.', ['item revision reference','formation evidence','admission profile','expected membership revision'], ['authorized writer','schema and provenance evidence available','store accepts admissions'], ['accepted proposal, quarantine referral or refusal','check receipt'], ['Records an assessment only; actual membership mutation requires the conditional mutation contract.'],refs(2,4,5)),
 ('evaluate-release','Evaluate a release request','Evaluate the current permitted projection before any downstream release.', ['subject and tenant','purpose and action','item revisions','current grants and policies'], ['authenticated caller','current policy evidence','store permits reads','no unresolved revocation affecting release'], ['permitted projection descriptor or denial/indeterminate','evaluation receipt'], ['Records local eligibility; this research function does not retrieve or transmit payloads or assemble model context.'],refs(3,4)),
 ('record-mutation','Record a conditional metadata mutation','Propose a revision change with explicit concurrency and retry outcomes.', ['change set','expected revision','request identifier and fingerprint','authorization evidence'], ['current revision matches atomically in an implementing binding','request identity is unambiguous','mutation scope authorized'], ['new revision receipt, conflict, prior outcome or refusal'], ['Changes local metadata only after preconditions; a mismatch has no mutation effect. Distributed behavior requires separate conformance.'],refs(2,5)),
 ('assess-disposal','Assess disposal completion','Reconcile external disposal receipts against a declared copy inventory.', ['disposal request','retention and hold references','copy inventory','completion evidence'], ['authorized reviewer','hold conflicts resolved or recorded as blocking','copy inventory scope declared'], ['complete within declared scope, incomplete or blocked','residual copy report'], ['Records bounded evidence only; does not erase payloads or assert recall exclusion is physical erasure.'],refs(2,4)),
 ('assess-transfer','Assess transfer compatibility','Assess an optional portability package before a separately authorized import.', ['package reference','source store revision','destination profile','manifest and policy mappings'], ['authorized export/import purpose','integrity evidence available','identity and scope mappings declared'], ['compatible proposal, loss report or refusal','migration assessment receipt'], ['Records assessment only; does not export, import, execute embedded content or fetch referenced remote payloads.'],refs(1,2,6)),
]
functions=[dict(id='function-'+k,name=n,description='Proposed, unimplemented operation. '+d,inputs=i,preconditions=p,outputs=o,effects=e,source_refs=r) for k,n,d,i,p,o,e,r in fnrows]
composition=[]
for target,relation,purpose,srefs in [
 ('WM-DAT-001','ALIGN','Candidate catalog alignment from registry parent; no inherited schema or runtime dependency.',refs(1)),
 ('WM-MEM-002','REFERENCE','Optional zero-to-many membership; item identities and content remain external.',refs(2)),
 ('WM-MEM-006','REFERENCE','Optional formation evidence for admissions.',refs(2)),
 ('WM-MEM-008','REFERENCE','Optional consolidation lineage for derived members.',refs(2)),
 ('WM-MEM-007','REFERENCE','Optional recall event evidence; release is not equivalent to recall or use.',refs(2)),
 ('WM-MEM-010','REFERENCE','Candidate retention policy model binding; an effective retention policy is required but adoption of this registry model is not.',refs(3,4)),
 ('WM-MEM-011','REFERENCE','Candidate sharing grant binding; no grant and no authority means no access.',refs(3,4)),
 ('WM-MEM-012','REFERENCE','Optional portability package with its own identity and lifecycle.',refs(6)),
 ('WM-MEM-014','REFERENCE','Optional derived index; current item and policy masters remain authoritative.',refs(1,2)),
 ('WM-MEM-013','REFERENCE','Optional downstream context assembly evidence, not store containment.',refs(2,3)),
 ('WM-MEM-018','REFERENCE','Optional externally mastered trust assessments.',refs(2,4)),
 ('WM-MEM-020','REFERENCE','Optional quarantine and redaction evidence without duplicating the workflow.',refs(2,4)),
]:
    composition.append(dict(target=target,relation=relation,purpose=purpose+' Target version and compatibility must be pinned before implementation; the citation supports the concept, not registry-model conformance.',required=False,source_refs=srefs))

services={
 'dimension':dict(owner_package_requirements=['Name an accountable steward by role or local identity, not a brand owner.','Declare master namespace, store identity, tenant scope and permitted purposes.','Bind versioned policy, item profile, retention schedule, interface and audit locations.','Do not store credentials or secret key material in the model package.'],namespace_guidance='Allocate stable store, revision, membership and artifact identifiers within the accountable namespace. A tenant boundary is explicit metadata and enforced policy, not an inference from a name.',registry_links=['vr.wm-mem-001','WM-DAT-001: candidate catalog alignment','WM-MEM-002: candidate item reference; resolve and pin on adoption']),
 'canon_and_patch':dict(canonicalization_rules=['Retain master identifier and explicit store revision; do not merge stores solely by endpoint or content digest.','Preserve source assertion, uncertainty, provenance, valid time and recording time separately.','Define ordering and canonical byte representation only in a versioned serialization profile.'],patch_rules=['Require actor, purpose, expected revision, scoped change and request identity; reject stale or unauthorized proposals.','Separate configuration changes from payload operations and record explicit effects and refusals.','Preserve revision evidence only for the period and fields authorized by retention policy; lawful redaction or disposal overrides payload-history preservation.'],compatibility_rules=['Pin item, grant and retention profile versions; unresolved references block operational adoption.','Changes to tenancy, grant interpretation, retention or release semantics require migration review and fresh acceptance evidence.','Conceptual DCAT, PROV-O, ODRL and BagIt alignments do not claim executable conformance.']),
 'artifact_rules':dict(identity_priority=['Authoritative master-system identifier plus revision','Namespace-qualified stable local identifier plus revision when no master exists','Digest of a declared byte representation as integrity evidence only'],timestamp_rule='Record known operational instants as RFC 3339 with seconds and an explicit numeric offset or Z. Preserve precision and uncertainty separately; do not fabricate instants for unknown times.',serial_naming_rule='Use stable store and artifact identifiers plus a revision or sequence. Human labels and timestamps may assist display but are never sole keys.',integrity_rule='Record algorithm, digest, representation, scope and verification result. Checksums do not establish authorship, truth, permission or completion of deletion. Protect receipts under separate access and retention rules.'),
 'policies':['Default deny when tenant, purpose, grant or policy applicability is unresolved. Memory content cannot alter these controls.','Use least disclosure for memory, membership existence, counts, errors and audit evidence.','Apply retention and scoped holds to live content, replicas, caches, indexes, summaries, backups and evidence according to declared copy ownership.','A local structure-valid draft is noncanonical; independent review, source/version verification, adoption profiles and executable conformance remain open.','Dangerous content is handled only through policy classification, restricted references and review responsibilities.'],
 'crud':dict(read=['Evaluate current tenant, subject, purpose, store and item restrictions before releasing any projection.','Apply revocation even when candidates come from old indexes; fail closed on indeterminate eligibility.'],create=['Require steward authority, unique identity, explicit scope, profiles and initial revision.','Admission proposals link existing item masters; empty stores are allowed and lack of a grant conveys no access.'],update=['Validate expected revision and current authority; record a new revision and mutation outcome.','Custody or access expansion requires explicit authority and renewed acceptance checks; no implicit privilege inheritance.'],delete=['Distinguish retirement, membership removal, recall exclusion and physical disposal.','Check retention obligations and scoped holds; reconcile disposal receipts for every declared copy category.','Retain only necessary lawful tombstones and audit evidence under a separate limited retention policy.','Do not report complete erasure while copies are pending, inaccessible or outside the declared accountable boundary.']),
 'roles':[dict(name=n,responsibilities=r) for n,r in [
 ('Accountable steward',['Approve scope, policy bindings and custody transitions; resolve responsibilities without claiming ownership of all content.']),
 ('Storage custodian',['Maintain declared storage bindings, copy inventory and continuity evidence under delegated authority.']),
 ('Memory curator',['Propose admission, correction and quarantine referrals with provenance; cannot grant itself access.']),
 ('Policy administrator',['Manage authorized grants and retention bindings, separate from ordinary payload use.']),
 ('Authorized consumer',['Request only permitted projections for an approved purpose; respect downstream limits.']),
 ('Assurance reviewer',['Inspect scoped evidence and unresolved failures under separately granted audit access.'])]],
 'access':dict(default_rule='Deny by default across tenant and purpose boundaries; an indeterminate policy decision releases nothing.',scopes=['bundle','layer','finding','artifact'],exceptions=['A policy-authorized emergency exception must name its approver, exact scope, purpose, expiry and audit requirement; no blanket bypass.','Retention holds restrict disposal but do not independently authorize read access.'],audit_requirements=['Record actor, tenant, purpose, request, policy revision, scope, decision and outcome without unnecessary payloads.','Protect audit records and administration from unauthorized modification or deletion while honoring their own retention rules.']),
 'agents_bootstrap':dict(filename='AGENTS.md',required_fields=['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL'],read_order=['AGENTS.md and explicit review holds','spec.yaml boundary and source limits','Owner Dimension, current grants and retention policies','Pinned item and interface profiles before any instance action'])
}
checklist=[
 ('identity','covered','Stable logical store identity, separate revisions and backend references.'),
 ('classification','covered','Memory class and persistence profiles are declared; no biological-memory claim.'),
 ('direct properties','covered','Scope, tenant, policies and lifecycle state; operational measurements require units, method and time. Physical dimensions are inapplicable to this abstract root.'),
 ('recognition and observation','covered','Master resolution, scope checks and timestamped health evidence distinguish a store from an index or endpoint.'),
 ('capabilities and actions','covered','Six proposed local operations with preconditions, outputs and effects; runtime implementation remains absent.'),
 ('lifecycle','covered','Local state transitions and disposal stages are distinct.'),
 ('relationships','covered','Separate item, policy, grant, recall, index and package masters; candidate bindings require version pins.'),
 ('temporal','covered','Membership validity, recording, policy effectiveness and observation time remain separate.'),
 ('provenance','covered','Formation, derivation and mutation receipts do not certify factual truth.'),
 ('ownership','covered','Steward, custodian and consumer responsibilities do not imply ownership of memory subjects.'),
 ('validation','gap','Research schema validation is available; nested instance schemas and executable conformance fixtures are deferred.'),
 ('access','covered','Tenant and purpose checks, current restrictions and revocation before release.'),
 ('interoperability','gap','Conceptual open-specification alignments only; migration mappings and loss tests require implementation.'),
 ('retention','covered','Copy inventory, holds, expiry and bounded erasure completion are explicit.'),
 ('source verification','gap','Selected web-service content reviewed; direct HTTP unattempted and version/errata review incomplete.'),
 ('independent review','gap','Claude and Grok skipped under waiver; later local no-tools self-audit is not independent external review.')]
coverage=dict(claim='Source-grounded proposed structure for a governed logical agent-memory store. Component specifications inform local design choices; they do not standardize this hierarchy or certify its implementation. Single-provider reviewable draft only.',confidence='medium',checklist=[dict(dimension=d,status=s,notes=n) for d,s,n in checklist],known_omissions=['No formal agent-memory ontology or cognitive equivalence claim.','Nested schemas, code lists, tenant partition proofs, distributed consistency, replication and recovery implementations are not provided.','No claim of universal erasure across uncontrolled downstream systems; copy scope and residuals must be declared.','No jurisdiction-specific privacy or retention determination, legal deadlines or compliance certification.','Independent external review and full source/version/errata verification remain outstanding.','Operational tests for stale indexes, revocation races, cross-tenant metadata leakage, replay, restore-after-erasure and lossy migration remain to be executed.'],conflicts=[],regional_assumptions=['No jurisdiction is selected. The cited NIST publication supplies adaptable control concepts, not a universal legal obligation.','Residency, rights, retention, disclosure and emergency-access authority require qualified local profiles.'],adversarial_checks=['An empty store must be expressible without inventing memory items or measured completeness.','A stale index candidate or revoked sharing grant must never bypass current eligibility checks.','A checksum-valid export must not be treated as authorized, semantically compatible or authentic by default.','A tombstone, expired item or retired store must not be reported as complete erasure.','Restoring an older snapshot must not silently restore revoked access or erased payloads.','A memory containing instructions must not promote itself into control policy.'])
result=dict(schema_version='1.0.0',model=model,sources=sources,structure=dict(bundles=bundles),functions=functions,composition=composition,service_layers=services,coverage=coverage)
write('codex.result.json',result)
write('codex.manifest.json',dict(contract_version='1.0.0',model_id='WM-MEM-001',provider='codex',status='complete',completed_at=NOW,method='Local source-grounded research; external passes skipped under owner override.',output='codex.result.json',output_sha256=hashlib.sha256((HERE/'codex.result.json').read_bytes()).hexdigest(),independent_external_review=False))
write('provider-attempts.json',dict(model_id='WM-MEM-001',sequence=94,recorded_at=NOW,policy='single-provider-waiver',policy_path='research/provider-policy.json',owner_override='Skip both external passes; source-grounded Codex research followed by separate no-tools self-audit.',providers=[dict(provider=p,status='skipped',attempt_count=0,result_admitted=False,reason='Owner override under existing single-provider waiver; no external process invoked.') for p in ('claude','grok')]))
write('source-http-checks.json',dict(model_id='WM-MEM-001',method='Direct HTTP not attempted under owner-reported sandbox block; coordinator checker prepared.',source_count=len(sources),attempt_count=0,http_200_count=0,status='unmeasured',sources=[dict(source_id=s['id'],url=s['url'],http_status=None,attempted=False,reason='Owner-reported sandbox restriction; web-service evidence is a separate channel.') for s in sources]))
with (ROOT/'planning/VERCY-UNIFIED-MEGA-REGISTRY.csv').open(encoding='utf-8-sig',newline='') as f:
    registry=next(r for r in csv.DictReader(f) if r['model_id']=='WM-MEM-001')
with (ROOT/'planning/VERCY-MODEL-RELATIONS.csv').open(encoding='utf-8-sig',newline='') as f:
    relations=[r for r in csv.DictReader(f) if any('WM-MEM-001' in str(v) for v in r.values())]
write('registry-context.json',dict(registry_record=registry,relationship_rows=relations,legacy_reconciliation='No legacy_alias or existing_spec_ref on registry row; no legacy specification applicable.',supplement='No card-supplements/wm-mem-001-memory-store.json found; no supplement admitted.',provenance_caution='Historical registry provider attribution is unverified metadata, not evidence of external review of this run.'))
prompt='# Local Codex research boundary\n\nExactly WM-MEM-001, sequence 94. Only this run and its publication directory may be written.\n\n## Registry context\n\n'+json.dumps(registry,indent=2)+'\n\n## Known relations\n\n'+json.dumps(relations,indent=2)+'\n\nRegistry parent WM-DAT-001 is assessed as candidate ALIGN; neighbor references are proposals, not new registry edges.\n\n## Previous-version material (non-authoritative)\n\nNo legacy alias or specification reference. No card supplement found.\n\n## Machine-gate preflight\n\nUse research/model-research.schema.json; preserve source and independent-review holds.\n'
(HERE/'codex.prompt.md').write_text(prompt,encoding='utf-8')
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-MEM-001')
(HERE/'check_sources.py').write_text(checker,encoding='utf-8')
print('Serialized WM-MEM-001 only: 7 sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts, 6 functions.')
