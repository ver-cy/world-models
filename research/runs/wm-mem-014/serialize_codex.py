"""Serialize the bounded Retrieval Index research; write only this run folder."""
import csv
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
NOW = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
MODEL = 'WM-MEM-014'

def write(name, data):
    (HERE / name).write_text(json.dumps(data, ensure_ascii=True, indent=2) + '\n', encoding='utf-8')

def refs(*numbers):
    return [f'SRC-{n:03d}' for n in numbers]

source_rows = [
    ('Apache Lucene IndexWriter API', 'Apache Software Foundation', 'https://lucene.apache.org/core/10_3_1/core/org/apache/lucene/index/IndexWriter.html', '10.3.1', 'first-party-doc', 'Point-in-time readers, commits and updates provide a concrete index lifecycle example; implementation behavior is not a universal standard.'),
    ('Apache Lucene KnnFloatVectorField API', 'Apache Software Foundation', 'https://lucene.apache.org/core/10_3_1/core/org/apache/lucene/document/KnnFloatVectorField.html', '10.3.1; experimental API', 'first-party-doc', 'Dense vector field dimension and similarity constraints motivate explicit compatibility metadata; backend-specific limits are not generalized.'),
    ('PROV-O: The PROV Ontology', 'W3C', 'https://www.w3.org/TR/prov-o/', 'W3C Recommendation 2013-04-30', 'ontology', 'Entity, activity, attribution and derivation support lineage references without asserting source truth.'),
    ('Data Catalog Vocabulary (DCAT) - Version 3', 'W3C', 'https://www.w3.org/TR/vocab-dcat-3/', 'W3C Recommendation 2024-08-22', 'standard', 'Catalogued resources, distributions and version links support separating the logical index from generations and storage projections. Section 11 guidance is non-normative.'),
    ('Web Annotation Data Model', 'W3C', 'https://www.w3.org/TR/annotation-model/', 'W3C Recommendation; selected sections 4.2 and 4.3', 'standard', 'Selectors and representation state support passage locator references. Character and byte positions differ, and edits can invalidate a locator.'),
    ('Text REtrieval Conference (TREC) Overview', 'NIST', 'https://trec.nist.gov/overview.html', 'Undated overview; selected content accessed 2026-10-21', 'public-authority', 'Document collections, queries, ranked results and relevance judgments motivate external evaluation evidence. No benchmark result is claimed.'),
    ('Guide to Attribute Based Access Control (ABAC) Definition and Considerations', 'NIST', 'https://csrc.nist.gov/pubs/sp/800/162/upd2/final', 'SP 800-162; 2014 with updates 2019-08-02; landing-page abstract only', 'public-authority', 'Authorization depends on subject, object, operation and environment attributes under policy. Abstract-level alignment only; no implementation or compliance claim.'),
    ('Apache Lucene Analyzer API', 'Apache Software Foundation', 'https://lucene.apache.org/core/10_3_1/core/org/apache/lucene/analysis/Analyzer.html', '10.3.1', 'first-party-doc', 'Field-specific tokenization and normalization motivate explicit lexical analysis profiles and query compatibility.'),
    ('Apache Lucene KnnFloatVectorQuery API', 'Apache Software Foundation', 'https://lucene.apache.org/core/10_3_1/core/org/apache/lucene/search/KnnFloatVectorQuery.html', '10.3.1', 'first-party-doc', 'Filtered nearest-neighbor search and exact/approximate strategies motivate query capability declarations without treating a filter as authorization.'),
]
sources = [dict(id=f'SRC-{i:03d}', title=s[0], organization=s[1], url=s[2], version_or_date=s[3], source_type=s[4], primary_source=True, authority_tier=1 if s[4] in ('standard','ontology') else 2, accessed_at=NOW, relevance=s[5]) for i,s in enumerate(source_rows,1)]

# Each row is a proposed context finding, not a claim that an external source
# mandates these fields. Source-specific support and limitations are in source-review.md.
rows = [
 ('identity', 'Index identity', 'Logical index and generation identity', refs(1,4),
  'Proposed index identity persists across rebuilds; generation IDs identify frozen serving contents. Backend addresses, aliases and document ordinals are bindings, not authoritative identities.',
  [('identity','Which authoritative identifier names the logical index independently of its endpoint and active generation?',['index_id','namespace','endpoint_aliases']),
   ('classification','Which retrieval families and modalities does this index profile explicitly support?',['retrieval_families','modalities','profile_version']),
   ('lifecycle','Which generation is declared active and which generations are staged, superseded, failed or retired?',['generation_id','generation_state','active_binding_revision']),
   ('ownership','Which accountable roles may change the index definition and authorize a generation transition?',['owner_role','custodian_role','approval_reference'])],
  'Index identity and generation register'),
 ('corpus', 'Corpus membership', 'Versioned corpus selection', refs(3,4),
  'Proposed manifest references eligible source revisions and explicit exclusions. The index is a derived access structure; source dataset ownership and source record lifecycles stay external. Empty approved corpora are valid.',
  [('composition','Which dataset revisions and source selection rules define this generation including an intentionally empty corpus?',['dataset_refs','source_revision_set','selection_rule','empty_reason']),
   ('constraint','Which language, modality, licensing or collection restrictions exclude material from indexing?',['eligibility_profile','restriction_refs','exclusion_reasons']),
   ('provenance','How does each indexed member resolve to its source revision and ingestion evidence?',['member_manifest_ref','source_revision_ref','ingestion_receipt_ref']),
   ('quality','How are expected, included, excluded and failed members reconciled without claiming total corpus coverage?',['expected_count','included_count','excluded_count','failed_count','reconciliation_basis'])],
  'Corpus membership manifest'),
 ('passages', 'Passage bindings', 'Segmentation and locator contract', refs(5,3),
  'Proposed segmentation settings and membership references bind externally mastered passages to source representations. Whole-document indexing is allowed. Chunk IDs and source offsets must not be substituted for stable source identity.',
  [('process','Which segmentation recipe or whole-document rule produced the indexed units?',['segmentation_version','boundary_rule','size_unit','overlap_rule']),
   ('relationship','Which passage revision and source representation are bound to each indexed unit?',['indexed_unit_id','passage_revision_ref','source_representation_ref']),
   ('interoperability','Which locator convention distinguishes characters, bytes, tokens and timed media positions?',['locator_type','coordinate_unit','normalization_ref','selector_ref']),
   ('exception','How are ambiguous locators, changed source text and overlapping or duplicate passages handled?',['ambiguity_state','source_change_action','duplicate_policy','review_ref'])],
  'Passage binding and segmentation manifest'),
 ('lexical', 'Lexical representation', 'Field and analysis profile', refs(8,4),
  'Proposed field schema records analysis, normalization and index/storage choices. Lexical-only profiles need no embedding. Unsupported languages or field types are declared rather than silently treated as equivalent.',
  [('definition','Which fields are indexed, stored, filterable or excluded and with which data types?',['field_schema_ref','field_roles','missing_value_policy']),
   ('process','Which tokenizer, normalization, language and analysis versions are used for each lexical field?',['analyzer_ref','analyzer_version','language_profile','normalization_version']),
   ('constraint','Which query transformations must be compatible with the indexed lexical representation?',['query_analysis_ref','compatibility_rules','unsupported_query_forms']),
   ('validation','What happens when a field schema or analysis change invalidates existing postings?',['change_class','rebuild_requirement','migration_evidence_ref'])],
  'Field and lexical analysis profile'),
 ('vectors', 'Vector representation', 'Embedding space compatibility', refs(2,3),
  'Proposed vector profile pins document and query encoder revisions, preprocessing and space identifiers. Equal dimensions alone do not prove compatible meaning. This is a design inference, not an embedding interchange standard.',
  [('identity','Which immutable encoder and preprocessing revisions identify each document and query embedding space?',['document_encoder_revision','query_encoder_revision','preprocessing_revision','space_id']),
   ('measurement','Which vector dimensions, numeric encoding, distance metric and normalization apply per field?',['dimension','numeric_encoding','similarity_metric','normalization_rule']),
   ('validation','Which evidence permits query vectors and stored vectors to be compared in the same space?',['compatibility_evidence_ref','space_pair','rejection_rule']),
   ('exception','How are absent, invalid, truncated or incompatible embeddings represented without hiding lexical fallback?',['vector_eligibility','failure_reason','truncation_policy','fallback_profile'])],
  'Embedding compatibility declaration'),
 ('query', 'Retrieval capability', 'Query and result binding', refs(9,6),
  'Proposed capability metadata describes supported query routes, filtering, ranking configuration and result references. Actual recall events and downstream answer support remain external. A similarity score does not establish truth.',
  [('requirement','Which lexical, vector or hybrid query capabilities and filter operators are supported by this generation?',['capability_profile','filter_operators','query_profile_revision']),
   ('constraint','Which candidate limits, approximation settings and score combination rules constrain a query route?',['candidate_limit','approximation_profile','fusion_rule_ref','tie_break_rule']),
   ('evidence','Which generation and configuration references accompany a result handed to the recall-event owner?',['generation_ref','query_configuration_ref','passage_refs','score_semantics']),
   ('exception','How are zero hits, time limits, partial shard results and unavailable fields distinguished?',['completion_state','partial_reason','missing_partitions','fallback_status'])],
  'Retrieval capability and handoff contract'),
 ('refresh', 'Refresh evidence', 'Change coverage and freshness', refs(1,3),
  'Proposed refresh receipts distinguish source change time, observation, ingestion and reader visibility. Per-source watermarks and failures qualify freshness. Successful job completion alone does not show every eligible change is visible.',
  [('temporal','Which source revisions or change watermarks are included in the currently visible generation?',['source_watermarks','source_revision_refs','visible_generation_ref']),
   ('process','Which change, schedule or repair trigger requests incremental refresh or complete rebuilding?',['trigger_type','refresh_mode','recipe_revision','request_ref']),
   ('event','Which receipt separates source change, observation, ingestion, commit and reader-visible times?',['source_change_time','observed_at','ingested_at','committed_at','visible_at']),
   ('exception','How are duplicated, late, out-of-order or failed updates reconciled before freshness is declared?',['idempotency_key','ordering_rule','failure_set','reconciliation_ref'])],
  'Refresh coverage receipt'),
 ('release', 'Generation release', 'Publication and recovery evidence', refs(1,4),
  'Proposed generation transitions bind manifests and external release receipts. Atomicity, durability and reader visibility must be stated per binding; no universal distributed transaction guarantee is inferred. Older generations cannot bypass current denials.',
  [('state','Which readiness conditions distinguish a staged generation from one eligible for serving?',['readiness_state','acceptance_evidence_refs','blocking_conditions']),
   ('authority','Which approved receipt binds the serving alias to an exact generation and prior binding revision?',['approval_ref','expected_binding_revision','new_generation_ref','activation_receipt']),
   ('constraint','Which consistency and recovery guarantees apply across shards, replicas and reader snapshots?',['consistency_profile','partition_manifest','replica_status','recovery_ref']),
   ('lifecycle','Under which evidence may a previous generation be restored without reviving withdrawn material?',['rollback_candidate','current_denial_check','restoration_receipt','retirement_state'])],
  'Generation release and recovery record'),
 ('authorization', 'Access bindings', 'Policy and tenancy projection', refs(7,9),
  'Proposed bindings connect index metadata and result disclosure to externally governed access decisions. Query filtering is not authorization proof. Missing or stale authorization evidence requires denial, including for counts, snippets and cached results.',
  [('access','Which tenant, subject, resource and operation attributes are required before index data may be disclosed?',['tenant_scope','subject_attribute_refs','resource_attribute_refs','operation_scope']),
   ('security','Which external authorization decision must be enforced before returning hits, snippets, scores or counts?',['policy_revision_ref','decision_receipt_ref','enforcement_binding','disclosure_surfaces']),
   ('temporal','How are policy changes and revoked grants reflected in index generations and result caches?',['policy_watermark','revocation_reference','cache_policy_revision','stale_action']),
   ('exception','What is the deny behavior when labels conflict or the authorization service is unavailable?',['deny_rule','conflict_reason','unavailable_action','review_reference'])],
  'Index access policy binding'),
 ('disposition', 'Withdrawal and disposal', 'Suppression and erasure evidence', refs(1,7,3),
  'Proposed disposition records separate prompt suppression from verified physical removal. Retention and forgetting policy is externally mastered. Embeddings, copied fields, snapshots and caches are included in the affected-resource inventory; no erasure completion is inferred from a tombstone.',
  [('retention','Which policy references determine retention and disposal of this index and its derived representations?',['retention_policy_ref','disposal_scope','hold_refs']),
   ('process','Which source withdrawal or quarantine reference requires suppression across current and prior generations?',['withdrawal_ref','affected_generation_refs','suppression_receipt','denial_revision']),
   ('evidence','Which external receipts demonstrate removal from serving copies, retained snapshots, caches and backups?',['resource_inventory_ref','removal_receipts','backup_expiry_evidence','unresolved_copies']),
   ('exception','How is a retention hold reconciled with denial of ordinary retrieval and eventual disposal?',['hold_authority_ref','restricted_preservation_scope','release_condition','pending_disposal'])],
  'Index disposition evidence record'),
 ('evaluation', 'Quality evidence', 'Generation evaluation binding', refs(6,9),
  'Proposed evidence references bind an external evaluation to corpus, queries, judgments, configuration and generation. Retrieval relevance, approximate-neighbor accuracy and end-answer correctness are separate claims. Thresholds are adopted per use case, not universal.',
  [('measurement','Which task, query set, judgments and eligible corpus define the retrieval quality claim?',['task_ref','query_set_revision','judgments_revision','eligible_corpus_ref']),
   ('quality','Which relevance, approximation, latency and coverage metrics are reported with definitions and uncertainty?',['metric_definitions','reported_values','measurement_conditions','uncertainty']),
   ('validation','Which generation and query configuration were evaluated and which acceptance thresholds were approved?',['evaluated_generation','query_profile_ref','acceptance_thresholds','external_report_ref']),
   ('exception','Which language, tenant, sparse-result and unjudged-document gaps limit generalization of the evaluation?',['evaluated_slices','unjudged_policy','slice_gaps','generalization_limits'])],
  'Index evaluation evidence binding'),
 ('exchange', 'Interchange and assurance', 'Portable description and unresolved bindings', refs(4,3,2),
  'Proposed interchange description separates portable metadata from backend-specific physical bytes. Conceptual alignment is not executable conformance. Migration may require rebuilding and fresh evaluation rather than copying an index file.',
  [('interoperability','Which metadata and artifact bindings can another implementation interpret without hidden runtime assumptions?',['exchange_profile_ref','metadata_schema_ref','artifact_media_types','binding_versions']),
   ('provenance','Which recipe, source and encoder references plus integrity evidence permit reconstruction of a generation?',['recipe_ref','source_manifest_ref','encoder_revision_refs','artifact_digests']),
   ('constraint','Which format, algorithm or policy changes require migration, rebuilding or separate compatibility review?',['incompatibility_conditions','migration_plan_ref','review_owner_role']),
   ('validation','Which independent review, source verification and executable fixture gaps remain before operational adoption?',['review_holds','source_verification_state','fixture_gaps','adoption_decision_ref'])],
  'Index interchange and assurance manifest'),
]

bundle_defs = [
 ('identity-corpus','Identity and corpus','Identify the derived resource and its declared source membership.',[0,1]),
 ('representation','Passage and lexical representation','Bind indexed units to source revisions and describe lexical analysis.',[2,3]),
 ('retrieval','Vector and query compatibility','Declare vector spaces and retrieval capabilities without owning recall events.',[4,5]),
 ('generation','Refresh and serving generations','Account for change coverage, release evidence and recovery limits.',[6,7]),
 ('governance','Access and disposition','Bind external policy to disclosure and derivative disposal evidence.',[8,9]),
 ('assurance','Evaluation and interchange','Qualify quality claims and portable descriptions with remaining holds.',[10,11]),
]
bundles=[]
for bid,bname,bdesc,indices in bundle_defs:
    layers=[]
    for idx in indices:
        key,lname,fname,srefs,desc,qs,aname = rows[idx]
        fid='finding-'+key
        data=[]
        questions=[]
        for n,(kind,q,fields) in enumerate(qs,1):
            did=f'{fid}-data-{n}'
            data.append(dict(id=did,name=f'{fname}: {kind} record',description='Candidate field group: '+', '.join(fields)+'. Nested types, requiredness and validation are adoption-profile work; absence must remain explicit.',value_kind='object',cardinality='0..1',required=False,source_refs=srefs))
            questions.append(dict(id=f'{fid}-q-{n}',text=q,kind=kind,answer_data=[did]+fields))
        artifact=dict(id=f'{fid}-artifact',name=aname,description='Versioned evidence artifact for '+fname.lower()+'. References may be used instead of copied sensitive payloads; missing evidence is explicit.',media_or_form=['application/json','governed evidence reference'],serial=True,identity_strategy='Authoritative master-system artifact ID, then governed IRI, then UUID/ULID; index ID and generation/revision are separate links. A timestamp or content hash alone is not identity.',source_refs=srefs)
        finding=dict(id=fid,name=fname,description=desc,source_refs=srefs,questions=questions,data_elements=data,artifacts=[artifact],inline_only_rationale=None)
        layers.append(dict(id='layer-'+key,name=lname,description='Index-specific context for '+fname.lower()+'.',source_refs=srefs,findings=[finding]))
    brefs=list(dict.fromkeys(r for layer in layers for r in layer['source_refs']))
    bundles.append(dict(id='bundle-'+bid,name=bname,description=bdesc,rationale='Proposed grouping separates the index responsibility from source masters, runtime execution and external decisions.',source_refs=brefs,layers=layers))

neighbors = [
 ('WM-DAT-001','ALIGN','Registry parent is Dataset. Align catalog identity and distributions; the index specializes a derived resource and does not duplicate corpus ownership or dataset lifecycle.',refs(4)),
 ('WM-MEM-001','REFERENCE','Optional store and tenancy binding. Store operations, capacity and general retention are outside the index record.',refs(4,7)),
 ('WM-MEM-015','REFERENCE','Passage revisions remain independently mastered; index membership and locator references do not create a second passage lifecycle.',refs(5,3)),
 ('WM-MEM-007','REFERENCE','Recall-event owner records actual queries, rankings and use. This index supplies generation and capability references only.',refs(9,3)),
 ('WM-MEM-013','REFERENCE','Context assembly owns selected context and budgets; index configuration does not assert what was placed in a context.',refs(3,9)),
 ('WM-MEM-010','REFERENCE','Retention and forgetting policy owns disposition rules; index records affected derivatives and external execution receipts.',refs(7,3)),
 ('WM-MEM-011','REFERENCE','Scope and sharing grant owns authorization policy. Index labels and filters are projections, not grants.',refs(7)),
 ('WM-MEM-020','REFERENCE','Quarantine and redaction owner decides source restrictions; index binds suppression status without adjudicating the underlying incident.',refs(7,3)),
 ('WM-MEM-016','REFERENCE','Answer grounding owns claim-to-evidence support. Retrieval similarity is not a grounding verdict.',refs(6,3)),
]
model=dict(registry_id='vr.wm-mem-014',model_id=MODEL,name='Retrieval Index',entry_kind='entity',
 purpose='Describe one governed retrieval index over a declared corpus, its representations, generation lineage, refresh evidence and serving constraints.',
 scope_statement='A persistent derived index entity with revisioned definitions and addressable generations. Lexical, vector and hybrid profiles are conditional. This research proposes context and local evidence-record operations, not an implemented search engine.',
 in_scope=['Logical index and generation identity; corpus membership and source revision references','Segmentation recipe and passage bindings; lexical analysis and conditional embedding compatibility','Refresh coverage, release receipts, access bindings, disposal evidence and evaluation references'],
 out_of_scope=['Source document, dataset and passage master lifecycles','Encoder training, embedding execution, search execution and distributed storage implementation','Recall-event history, context assembly, answer generation and grounding judgments','Policy authorship, access decision execution, incident handling and physical erasure execution','Universal chunk sizes, metric thresholds, conformance certification or production readiness'],
 boundary_notes=[dict(neighbor=n,distinction=p,source_refs=r) for n,rel,p,r in neighbors]+[dict(neighbor='Encoder and storage bindings',distinction='Embedding model revisions and backend formats are referenced. This index does not own model training or storage-service lifecycle.',source_refs=refs(2,4))])

function_rows=[
 ('register-definition','Register an index definition',['proposed definition','corpus selection reference','actor role'],['definition revision or refusal'],['Authorized custodian; unique index identity; declared profile'],['Records a proposed definition only; does not ingest sources'],refs(4,3)),
 ('bind-generation','Bind a generation manifest',['generation manifest','source and passage revision references','recipe references'],['bound generation record or unresolved-reference report'],['Index exists; expected record revision matches; evidence accessible within actor scope'],['Records membership evidence; does not create passages or compute embeddings'],refs(3,5,2)),
 ('record-compatibility','Record representation compatibility',['field and encoder profile','external compatibility evidence'],['compatibility declaration or insufficient-evidence state'],['Declared retrieval family; evidence matches exact versions and dimensions'],['Records a qualified evidence assessment; does not run a search or certify an encoder'],refs(2,8,9)),
 ('record-refresh','Record refresh coverage',['external refresh receipt','source watermarks','failure inventory'],['coverage revision with explicit gaps or refusal'],['Receipt binds an exact generation; event and observation times supplied'],['Updates freshness evidence only; does not execute refresh or claim absent changes were applied'],refs(1,3)),
 ('record-transition','Record serving transition evidence',['external activation or recovery receipt','approval reference','current denial evidence'],['serving-binding record or conflict report'],['Expected binding revision matches; external authorization and acceptance evidence valid for scope'],['Records reported transition and consistency limits; does not switch a live endpoint'],refs(1,4,7)),
 ('record-disposition','Record suppression and disposal evidence',['withdrawal or retention reference','affected-resource inventory','external receipts'],['disposition status with unresolved copies or refusal'],['Authorized policy binding; scoped evidence access; lawful minimal audit retention'],['Records suppression and erasure separately; does not erase source masters or execute physical deletion'],refs(1,3,7)),
]
functions=[dict(id='function-'+k,name=n,description='Proposed local metadata operation; unimplemented. Refuse unauthorized, stale-revision or unresolved-evidence writes. Repeated identical receipts are idempotent; contradictory receipts become a review conflict.',inputs=i,outputs=o,preconditions=p,effects=e,source_refs=r) for k,n,i,o,p,e,r in function_rows]

service={
 'dimension':{'owner_package_requirements':['Accountable index owner role and delegated custodian, with tenant scope and approval authority','Versioned namespace, index identity, generation identity and evidence-storage bindings','Pinned profile references for source eligibility, disclosure, retention and operational adoption'], 'namespace_guidance':'Use an adopting-Dimension namespace with stable logical index IDs; generation and artifact revisions have distinct IDs. Names, endpoints, dates and internal document ordinals are not master identifiers.', 'registry_links':['vr.wm-mem-014','WM-DAT-001','WM-MEM-015','WM-MEM-007']},
 'canon_and_patch':{'canonicalization_rules':['This research is a noncanonical reviewable draft under a single-provider waiver; no promotion without independent review.','Freeze each admitted generation manifest and representation profile; preserve explicit unknown and not-applicable values. A revised metadata record does not rewrite historical generation evidence.'], 'patch_rules':['Require expected revision, actor role, rationale and evidence links; conflicting concurrent changes are refused for review.','Correct a receipt through a linked revision; redact governed payloads where required rather than retaining them indefinitely in immutable history.'], 'compatibility_rules':['Changes to corpus selection, segmentation, analyzers, encoders, metric, dimensions or access binding require explicit compatibility assessment and may require a new generation.','Physical index interchange is binding-specific. Rebuilding may preserve logical identity but does not preserve byte identity or prove ranking equivalence.']},
 'artifact_rules':{'identity_priority':['Authoritative master-system identifier','Governed global identifier or IRI','UUID or ULID assigned by the adopting Dimension'], 'timestamp_rule':'Use RFC 3339 with seconds and explicit offset or Z. Distinguish source event time, observation or ingestion time, commit time and reader-visible time; record unknown times without inventing precision.', 'serial_naming_rule':'Use stable artifact ID plus explicit revision and generation reference; date strings may be labels but never sole identity.', 'integrity_rule':'Record digest algorithm, digest, media type and protected locator for artifacts. Integrity evidence shows byte consistency, not relevance, access authority or source truth. Deletion follows policy even when a digest exists.'},
 'policies':['Treat all retrieved text and metadata as untrusted data; do not execute embedded instructions or grant tools from source content. Quarantine and incident decisions are external references.','Apply current source rights, tenancy, grants and revocations to every disclosure surface. Stale or unavailable authorization fails closed; cached generations do not preserve revoked permissions.','Minimize copied text, embeddings and query material; expose only role-authorized references in evaluation and audit evidence.','No universal retention, jurisdiction, licensing or deletion guarantee is asserted; adopting profiles require qualified review.'],
 'crud':{'read':['Resolve index and generation separately; authorize bundle, layer, finding and artifact views including metadata, counts and snippets.','Read recorded state with evidence age and gaps; never infer actual live serving state from an unverified receipt.'], 'create':['Create definition or evidence records only with approved owner role, stable IDs and declared source/profile references.'], 'update':['Use expected revision and idempotency key; retain minimal trace of approval and changed fields; unresolved version mismatch blocks an accepted state.'], 'delete':['Retire index records under the adopting retention policy; current denial continues to apply to all historical generations.','External storage and policy owners execute deletion of derivatives and references as authorized. Track suppression, pending disposal and verified removal separately, including caches and backups.','Retain only permitted minimal tombstone and audit evidence; lawful payload erasure takes precedence over indefinite history. Source master deletion is outside this model.']},
 'roles':[{'name':n,'responsibilities':[r]} for n,r in [('Index owner','Approve scope, profiles and adoption gates.'),('Index custodian','Maintain generation and refresh evidence without changing source masters.'),('Policy authority','Own access and retention decisions referenced by the index.'),('Assurance reviewer','Assess provenance, compatibility and evaluation limitations.'),('Consumer agent','Read authorized metadata and preserve generation references in downstream records.')]],
 'access':{'default_rule':'Deny until subject, resource, tenant, operation and current policy evidence permit the specific disclosure. An index filter is never sufficient authority by itself.', 'scopes':['bundle','layer','finding','artifact'], 'exceptions':['Any exceptional disclosure needs a scoped, time-bounded approval reference; no implicit administrator or agent bypass.','Unavailable policy evidence or conflicting labels means denial pending external resolution.'], 'audit_requirements':['Reference the external audit record for requester, operation, policy revision, scope, decision and affected generation; minimize raw query and personal payloads.']},
 'agents_bootstrap':{'filename':'AGENTS.md','required_fields':['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL'], 'read_order':['Read AGENTS.md and the review-state and hold declarations.','Read index boundary, source and profile references before interpreting generation metadata.','Resolve operation authority and evidence bindings before proposing a local record change.']},
}
omissions=['Independent second-provider review is absent; local self-audit is not independent review.','Direct HTTP checks are unattempted under the owner-reported sandbox restriction. Browser service content access does not measure HTTP status, byte integrity or current source version.','Candidate data groups are not executable nested instance schemas; binding mappings and adversarial fixtures remain to be implemented.','Embedding compatibility, hybrid fusion, distributed visibility, multilingual segmentation and tenant isolation require profile-specific evidence.','No full NIST SP 800-162 reading, legal applicability review, implementation test or benchmark run was performed.']
checklist=[('identity','covered','Logical index, generation, source and artifact identities are separate.'),('lifecycle','covered','Staging, serving evidence, supersession, recovery and retirement are represented.'),('relationships','covered','Dataset parent is alignment; passage, recall and policy masters remain external.'),('temporal','covered','Source, observation, ingestion, commit and visibility times are distinct.'),('provenance','covered','Versioned inputs, recipe references and artifact integrity are explicit.'),('ownership','covered','Accountable roles are generic adopting-Dimension roles, never commercial owners.'),('validation','gap','Research structure is validated separately; executable instance and runtime conformance are absent.'),('access','covered','Current authorization and deny behavior cover metadata and payload disclosure.'),('retention and deletion','covered','Suppression, hold, pending disposal and external removal receipts are separate.'),('interoperability','gap','Conceptual alignments only; no certified physical index interchange.'),('retrieval quality','covered','External evaluation references preserve task, generation and generalization limits.'),('spatial','not-applicable','No intrinsic physical extent; storage region or corpus geography belongs to an external profile.'),('embedding optionality','covered','Lexical profiles omit vectors explicitly; vector profiles require space compatibility evidence.')]
result=dict(schema_version='1.0.0',model=model,sources=sources,structure={'bundles':bundles},functions=functions,composition=[dict(target=n,relation=rel,purpose=p,required=False,source_refs=r) for n,rel,p,r in neighbors],service_layers=service,coverage={'claim':'Source-grounded proposed context for one derived retrieval index and its generations. All taxonomy and operational requirements are local design proposals informed by selected primary sources, not mandated by those sources. Independent review, direct source verification and executable conformance remain open.', 'confidence':'medium','checklist':[dict(dimension=d,status=s,notes=n) for d,s,n in checklist],'known_omissions':omissions,'conflicts':[],'regional_assumptions':['Format-neutral technical profile; source rights, privacy, residency and retention rules depend on the adopting jurisdiction and corpus.','NIST material is used for conceptual alignment, not universal legal authority.'],'adversarial_checks':['An empty or lexical-only corpus must remain valid without invented embeddings.','Equal vector dimensions do not establish encoder-space compatibility.','Stale snapshots, caches and rollback must not restore withdrawn permissions or suppressed content.','Refresh completion is not full source coverage or reader visibility.','Similarity and relevance are not factual truth, source trust or answer grounding.','Source offsets cannot silently survive source representation changes.']})
write('codex.result.json',result)

with (ROOT/'planning/VERCY-UNIFIED-MEGA-REGISTRY.csv').open(encoding='utf-8-sig',newline='') as handle:
    row=next(r for r in csv.DictReader(handle) if r['model_id']==MODEL and r['record_plane']=='world-model')
with (ROOT/'planning/VERCY-MODEL-RELATIONS.csv').open(encoding='utf-8-sig',newline='') as handle:
    relations=[r for r in csv.DictReader(handle) if r['source_model_id']==MODEL or r['target_model_id']==MODEL]
assert row['legacy_alias']=='' and row['existing_spec_ref']=='' and relations==[]
assert not (ROOT/'card-supplements/wm-mem-014-retrieval-index.json').exists()
write('registry-context.json',{'registry_row':row,'relations':relations,'sequence':210,'legacy_input':'No legacy alias or specification registered.','supplement':'No matching supplement found.','branch_verification':'Not performed: owner forbids git. Requested branch is feat/mega-model-registry.'})
(HERE/'codex.prompt.md').write_text('# Local Codex research boundary\n\nExactly WM-MEM-014, queue sequence 210. Local package only. External providers skipped under the existing waiver.\n\n## Registry context\n\n'+json.dumps(row,indent=2)+'\n\n## Known relations\n\n'+json.dumps(relations)+'\n\nRegistry parent WM-DAT-001 requires reconciliation as a candidate Dataset alignment. New neighbor links are proposals, not ledger assertions.\n\n## Previous-version material (non-authoritative)\n\nNo legacy alias, registered legacy specification or matching supplement.\n\n## Machine-gate preflight\n\nFollow the repository schema, retain provider and source holds, and write only this run and its publication folder.\n',encoding='utf-8')
write('provider-attempts.json',{'model_id':MODEL,'sequence':210,'policy':'single-provider-waiver','policy_ref':'research/provider-policy.json','owner_override':'Skip external passes; complete Codex research and a separate local no-tools self-audit.','providers':[{'provider':p,'status':'skipped','attempt_count':0,'result_admitted':False,'reason':'Owner override under the existing single-provider waiver'} for p in ('claude','grok')]})
write('codex.manifest.json',{'model_id':MODEL,'provider':'codex','status':'complete','generated_at':NOW,'result':'codex.result.json','result_sha256':hashlib.sha256((HERE/'codex.result.json').read_bytes()).hexdigest(),'method':'Local source-grounded research with selected primary web-service content; no external provider pass','independent_external_review':False})
write('source-http-checks.json',{'model_id':MODEL,'status':'not-attempted','reason':'Direct HTTP checks are blocked per owner instruction; coordinator must run check_sources.py outside sandbox.','http_200_count':0,'measurement_note':'No HTTP responses measured; zero is not a failed-source count.','source_count':len(sources),'sources':[{'source_id':s['id'],'url':s['url'],'http_status':None,'status':'not-attempted'} for s in sources]})
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017',MODEL)
(HERE/'check_sources.py').write_text(checker,encoding='utf-8')
print('Serialized WM-MEM-014: 9 sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts, 6 functions.')
