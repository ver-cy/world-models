"""Serialize original source-grounded research for this model only."""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / 'tools'))
from run_model_research import load_registry_row, load_relations, legacy_excerpt

NOW = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def write(name, value):
    (HERE / name).write_text(json.dumps(value, ensure_ascii=True, indent=2) + '\n', encoding='utf-8')
def refs(*numbers):
    return [f'SRC-{n:03d}' for n in numbers]

source_rows = [
    ('PROV-DM: The PROV Data Model', 'W3C', 'https://www.w3.org/TR/prov-dm/', 'Recommendation, 2013-04-30', 'standard', 'Sections 5.1 and 5.2 distinguish activities, versioned entities, usage and derivation. Proposed recall lineage applies these concepts; it is not evidence of answer correctness.'),
    ('CloudEvents Specification', 'CNCF', 'https://raw.githubusercontent.com/cloudevents/spec/v1.0.2/cloudevents/spec.md', '1.0.2', 'standard', 'Occurrence and event distinction; source plus id identifies duplicate delivery; event envelope is an optional alignment rather than the recall subject itself.'),
    ('Apache Lucene TopDocs', 'Apache Software Foundation', 'https://lucene.apache.org/core/10_3_1/core/org/apache/lucene/search/TopDocs.html', '10.3.1', 'first-party-doc', 'Returned top hits, sorted merge, tie breaking and reciprocal rank fusion motivate separate stage ranks and score meanings. Implementation example, not a universal recall schema.'),
    ('Apache Lucene TotalHits', 'Apache Software Foundation', 'https://lucene.apache.org/core/10_3_1/core/org/apache/lucene/search/TotalHits.html', '10.3.1', 'first-party-doc', 'Exact counts and lower bounds differ. A returned hit count alone cannot establish full corpus coverage or retrieval recall quality.'),
    ('Apache Solr Common Query Parameters', 'Apache Software Foundation', 'https://solr.apache.org/guide/solr/latest/query-guide/common-query-parameters.html', 'Page labels 10.0 at review; moving latest URL, immutable pin unresolved', 'first-party-doc', 'Query parser, filters, limits, sorting, debug evidence and partial-result indicators support request and completion records. API behavior is illustrative and version dependent.'),
    ('Web Annotation Data Model', 'W3C', 'https://www.w3.org/TR/annotation-model/', 'Recommendation, 2017-02-23', 'standard', 'Specific resources, selectors and states support version-aware passage references. An annotation locates content but does not prove that an answer used it.'),
    ('RFC 3339: Date and Time on the Internet: Timestamps', 'IETF', 'https://www.rfc-editor.org/rfc/rfc3339', 'RFC 3339, July 2002; errata and update review pending', 'standard', 'Section 5.6 supplies timestamp grammar with seconds and offset. The local profile separately records occurrence and observation time and does not derive duration from unsynchronized clocks.'),
    ('OWASP LLM08:2025 Vector and Embedding Weaknesses', 'OWASP', 'https://genai.owasp.org/llmrisk/llm082025-vector-and-embedding-weaknesses/', '2025 edition, living web page', 'first-party-doc', 'Policy-level guidance on permission-aware retrieval, cross-context leakage, source validation and retrieval logging. It does not certify a deployment or mandate perpetual payload retention.'),
]
sources = [dict(id=f'SRC-{i:03d}', title=t, organization=o, url=u, version_or_date=v, source_type=st, primary_source=True, authority_tier=1 if st=='standard' else 2, accessed_at=NOW, relevance=r) for i,(t,o,u,v,st,r) in enumerate(source_rows,1)]

# Questions and candidate data shapes are local design proposals. Citations support
# the underlying distinctions, not a claim that a source mandates this hierarchy.
def finding(key, name, description, source_ids, questions, elements, artifact):
    return dict(id='finding-'+key, name=name, description=description, source_refs=source_ids,
        questions=[dict(id=f'question-{key}-{i}', text=q, kind=k, answer_data=a) for i,(q,k,a) in enumerate(questions,1)],
        data_elements=[dict(id=f'data-{key}-{i}',name=n,description=d,value_kind=k,cardinality=c,required=c in ('1','1..n'),source_refs=source_ids) for i,(n,d,k,c) in enumerate(elements,1)],
        artifacts=[dict(id='artifact-'+key,name=artifact,description='Versioned, access-controlled evidence for '+name.lower()+'. Keep references and declared unknowns; retain payload only where authorized.',media_or_form=['structured record','governed evidence reference'],serial=True,identity_strategy='Authoritative master-system identifier first; governed IRI second; Dimension-assigned UUID or ULID third. Bind event, artifact role and revision; timestamps and digests are not primary identity.',source_refs=source_ids)],inline_only_rationale=None)

findings = [
finding('occurrence','Recall occurrence identity',
    'One bounded agent-memory retrieval attempt is an event even when it runs for an interval. A repeated execution gets a new attempt identity; redelivery and corrections refer to the original occurrence. The recorded trace is an artifact of that occurrence.',refs(1,2,7),[
    ('Which master identifier and producer scope identify this recall attempt?','identity',['event_id','producer_scope','record_revision']),
    ('Is this a new attempt, a transport duplicate, or a correction of an existing event?','classification',['occurrence_relation','prior_event_ref','duplicate_basis']),
    ('Which request, session and optional retry chain connect the event to its caller?','relationship',['request_ref','session_ref','retry_of','parent_attempt_ref']),
    ('When did the attempt start and end, and when was its evidence observed?','temporal',['started_at','ended_at_or_unknown','observed_at','clock_uncertainty'])],[
    ('Event key','Master occurrence id and producer namespace; never the query text or date.','identifier','1'),
    ('Occurrence relations','Typed request, retry, parent and duplicate references; a new retry is not an overwrite.','collection','0..n'),
    ('Event times','RFC 3339 occurrence start/end and separate observation times with explicit unknown state.','object','1'),
    ('Record revision','Version of the descriptive record; does not create another retrieval occurrence.','identifier','1')], 'Recall occurrence record'),
finding('query','Query and retrieval intent',
    'Capture the effective retrieval request and its declared transformation path. Text, identifier, vector or mixed inputs are possible; opaque or redacted inputs are explicit. No confidential query or embedding is required in general logs.',refs(5,8),[
    ('What retrieval purpose and input form were declared by the caller?','definition',['purpose','query_kind','query_ref_or_redaction']),
    ('How does the effective query differ from the submitted query?','provenance',['original_query_ref','effective_query_ref','transformation_ref','unknown_transformations']),
    ('Which requested limits, filters and ranking profile constrained the attempt?','constraint',['requested_k','filters_ref','ranking_profile_version','budget']),
    ('Which query fields may be retained and which must be minimized or withheld?','privacy',['field_classification','retention_basis','redaction_reason'])],[
    ('Query descriptor','Input kind, purpose, controlled query reference and unavailable/redacted state.','object','1'),
    ('Transformation references','Versioned external rewrite or embedding procedure references; no procedure ownership.','collection','0..n'),
    ('Requested controls','Requested filters, limits, ordering and retrieval profile version, distinct from observed behavior.','object','1'),
    ('Query disclosure','Field-level retention and access classification for raw text, vectors and references.','object','1')], 'Query intent record'),
finding('authorization','Scope and authority evidence',
    'Record the caller, tenant and purpose scope plus externally issued authorization decisions for this attempt. Policy and grant masters decide eligibility. A retrieval result neither grants access nor licenses subsequent use.',refs(8),[
    ('Whose caller and tenant scope applied when retrieval was requested?','ownership',['caller_ref','tenant_scope','delegation_ref']),
    ('Which policy and grant revisions authorized, denied or left this attempt unresolved?','authority',['policy_refs','grant_refs','decision_ref','decision_state']),
    ('At which retrieval and handoff stages were authorization checks evidenced?','access',['check_stage','decision_time','scope_snapshot','recheck_ref']),
    ('How are denied identifiers and counts concealed from recipients without disclosure authority?','security',['disclosure_view','count_visibility','reason_redaction'])],[
    ('Scope binding','Caller, tenant, purpose and delegated authority references, with unknowns explicit.','object','1'),
    ('Authority receipts','Externally mastered decisions and applicable policy/grant revisions.','collection','0..n'),
    ('Authority state','Reported allowed, denied, unresolved or not-observed status; no implicit allow.','code','1'),
    ('Recipient view','Disclosure scope for query, candidate identities, reasons and counts.','reference','1')], 'Scope decision receipt'),
finding('snapshot','Store and index observation',
    'Reference each queried store and index revision, observation boundary and freshness claim. Index refresh, memory validity and record trust remain external. Reproducibility is qualified when the snapshot or implementation state is unavailable.',refs(1,5,6),[
    ('Which stores, indexes and namespaces were actually queried?','composition',['store_refs','index_refs','namespace_refs','unreached_targets']),
    ('Which versions or observation boundaries identify the searched state?','provenance',['snapshot_refs','index_revision','observation_boundary','unknown_snapshot']),
    ('What freshness or validity constraints were requested and observed?','temporal',['as_of_time','requested_validity','freshness_receipt','known_staleness']),
    ('Which dependencies prevent another reviewer from reproducing this attempt?','quality',['missing_versions','nondeterministic_steps','unavailable_inputs','replay_limit'])],[
    ('Search targets','Store/index reference pairs including version and namespace, without copying their lifecycle.','collection','0..n'),
    ('Snapshot evidence','Snapshot or observed-state references and reasons where unavailable.','collection','0..n'),
    ('Temporal selection','Requested as-of/validity filters and externally reported freshness evidence.','object','0..1'),
    ('Reproduction limits','Missing inputs, changing indexes and nondeterministic execution constraints.','collection','0..n')], 'Search state manifest'),
finding('stages','Observed retrieval stages',
    'Record the observed path through retrieval, merge, filtering and optional reranking. Stage identity preserves branch and retry attribution. This model records runtime evidence; it does not execute search, build indexes or implement ranking.',refs(1,3,5),[
    ('Which retrieval, merge and reranking stages were observed for this attempt?','process',['stage_ids','stage_types','parent_stage_refs','observation_coverage']),
    ('Which implementation and parameter revisions were reported for each stage?','provenance',['implementation_ref','parameter_ref','method_version','unreported_fields']),
    ('How were parallel branches and cached results linked to their original evidence?','relationship',['branch_refs','cache_origin_ref','reuse_scope','cache_age']),
    ('What latency and resource observations are available with units and measurement basis?','measurement',['duration','duration_unit','clock_method','budget_consumption','uncertainty'])],[
    ('Stage graph','Observed stage ids and typed dependencies; unknown stages are not inferred.','collection','0..n'),
    ('Stage configuration','External implementation/version/parameter bindings as reported.','collection','0..n'),
    ('Reuse lineage','Cache origin, branch and prior-result references with scope evidence.','collection','0..n'),
    ('Stage measurements','Reported latency and resource quantities with units, method and observation time.','collection','0..n')], 'Retrieval stage trace'),
finding('completion','Completion and result completeness',
    'Completion, coverage and delivered cardinality are separate observations. Empty, denied, failed, cancelled, timed out, partial and unobserved outcomes remain distinguishable. A successful transport response is not proof of exhaustive search.',refs(4,5),[
    ('What completion state and terminal evidence were reported for the attempt?','state',['completion_state','terminal_receipt','ended_at_or_unknown']),
    ('Was the result complete within the declared scope, partial, or of unknown completeness?','quality',['completeness','scope_ref','partial_reason','unreached_branches']),
    ('Are reported match counts exact, lower bounds, estimates, withheld or unknown?','measurement',['hit_count','count_relation','count_scope','count_visibility']),
    ('How are timeout, cancellation and failure distinguished from a verified empty result?','exception',['failure_code','cancel_receipt','timeout_budget','empty_result_basis'])],[
    ('Completion state','Local vocabulary: started, succeeded, denied, failed, cancelled, timed-out or unknown.','code','1'),
    ('Completeness qualifier','Complete within declared scope, partial or unknown; orthogonal to completion.','code','1'),
    ('Count observation','Count, exact/lower-bound/estimated/unknown/withheld relation and scope. Empty delivered list alone is insufficient.','object','0..1'),
    ('Terminal evidence','Outcome receipt, reason, limits reached and missing branch observations.','object','0..1')], 'Completion receipt'),
finding('candidates','Returned candidate identity and lineage',
    'Candidate membership identifies a specific returned memory item or passage representation at an observed stage. Store and version scope prevent collision. Passage selectors locate content; snapshots do not duplicate authoritative memory ownership.',refs(1,4,6),[
    ('Which candidate entries were returned at each observed stage?','identity',['candidate_key','stage_ref','item_ref','store_scope']),
    ('Which item or passage version and locator identify the returned representation?','provenance',['item_revision','passage_ref','selector','representation_ref']),
    ('How are repeated passages and multiple representations linked without collapsing their lineage?','relationship',['duplicate_group','representation_relation','source_item_ref']),
    ('What does a missing candidate payload mean for inspection of this trace?','evidence',['payload_state','redaction_basis','unavailable_reference','integrity_ref'])],[
    ('Candidate entries','Per-stage keys scoped to this event with store, item or passage reference and revision where known.','collection','0..n'),
    ('Representation locators','Version-bound selectors with encoding/offset convention; avoid copying source text by default.','collection','0..n'),
    ('Duplicate relationships','Typed references between entries; repeated occurrences preserve their stage membership.','collection','0..n'),
    ('Payload states','Available, reference-only, redacted, deleted or unknown per candidate.','collection','0..n')], 'Candidate manifest'),
finding('ranking','Rank and score interpretation',
    'Keep stage-specific rank, score scale, ordering direction and tie behavior. Raw similarity, distance, reranker values and fused ranks are not interchangeable. A high rank is not a truth, permission, trust or calibrated confidence judgment.',refs(3,5),[
    ('What order and tie policy were reported for the returned candidates?','classification',['ordered_candidate_keys','rank_origin','tie_policy','tie_group']),
    ('What does each score measure and in which direction is it ordered?','measurement',['score_value','score_kind','direction','scale','method_ref']),
    ('How did reranking or fusion change candidate order between stages?','process',['input_stage_refs','output_stage_ref','rank_changes','fusion_profile_ref']),
    ('Where are score values missing, incomparable or unsupported by an explanation?','quality',['score_absence_reason','comparison_scope','explanation_ref','uncalibrated_flag'])],[
    ('Rank observations','Candidate key, stage id, rank position and declared origin or tie group.','collection','0..n'),
    ('Score observations','Named score, method/version, scale and direction; absence differs from zero.','collection','0..n'),
    ('Ordering method','External sort, fusion or reranking configuration and tie treatment.','reference','0..1'),
    ('Explanation references','Optional evidence for score interpretation; never proof of truth or answer reliance.','collection','0..n')], 'Ranking observation record'),
finding('handoff','Selection and downstream handoff',
    'Record selection or exclusion from the observed candidate set and receipts of downstream handoff. Context Assembly owns packing, budget allocation and actual context membership. Selection, delivery and acknowledgement are distinct from use.',refs(1,8),[
    ('Which returned entries were selected or excluded for downstream handoff?','decision',['selected_keys','excluded_keys','selection_state','selection_receipt']),
    ('What externally reported reasons account for selection or exclusion?','evidence',['reason_codes','policy_decision_refs','budget_decision_ref','unknown_reason']),
    ('Which Context Assembly or consumer revision acknowledged which candidate representations?','relationship',['assembly_ref','consumer_ref','handoff_receipt','representation_refs']),
    ('Was access eligibility rechecked when cached or delayed results were handed off?','authority',['handoff_check_ref','check_time','policy_revision','unobserved_recheck'])],[
    ('Selection ledger','Per-candidate selected, excluded or unknown disposition with attributed decision evidence.','collection','0..n'),
    ('Selection reasons','External decisions only; this event does not choose conflict precedence or change trust.','collection','0..n'),
    ('Handoff receipts','Destination master reference, revision, sent representation and acknowledgement status.','collection','0..n'),
    ('Recheck evidence','Authority check at handoff, or explicit absence; prior access is not perpetual.','collection','0..n')], 'Selection and handoff ledger'),
finding('use','Evidenced downstream use',
    'Record attributed use assertions with their evidence and destination revision. Context inclusion, an emitted citation and assessed support are different claims. Answer Grounding owns statement-to-source support assessment; recall cannot infer private model reliance.',refs(1,6),[
    ('Which downstream output or activity is claimed to have used a recalled representation?','relationship',['output_ref','output_revision','activity_ref','candidate_key']),
    ('Who asserted use and what observation or receipt supports that assertion?','evidence',['assertor_ref','assertion_kind','evidence_ref','observation_time']),
    ('Does the evidence show inclusion, citation, assessed support, or only unknown use?','classification',['use_evidence_class','grounding_ref','assessment_status']),
    ('How are absent, disputed or retracted use assertions represented without rewriting retrieval history?','lifecycle',['assertion_status','supersedes_ref','dispute_ref','retraction_reason'])],[
    ('Use assertions','Zero or more attributed statements linking a candidate representation to an output/activity revision.','collection','0..n'),
    ('Evidence classification','Per assertion: inclusion receipt, citation observation, support assessment reference, or unknown.','collection','0..n'),
    ('Grounding references','External statement support records; a citation alone is not a support judgment.','collection','0..n'),
    ('Assertion continuity','Revision and retraction links; absence of telemetry is not evidence of non-use.','collection','0..n')], 'Downstream use evidence record'),
finding('assurance','Trace integrity and review',
    'Assess completeness and consistency of this event record using recorded evidence. Record checks do not certify retriever quality, establish factual truth or reproduce unavailable runs. Safety issues are routed by reference at policy level.',refs(1,2,8),[
    ('Which recorder, source receipts and integrity checks support this trace revision?','provenance',['recorder_ref','receipt_refs','digest_algorithm','verification_status']),
    ('Which checks found unresolved identifiers, inconsistent ranks or unsupported use links?','validation',['check_profile_ref','violations','unknowns','reviewer_ref']),
    ('Which external assessment or incident record addresses disputed retrieval behavior?','security',['assessment_ref','incident_ref','restricted_reason_code']),
    ('Which record corrections supersede earlier statements and who authorized them?','lifecycle',['patch_ref','prior_revision','correction_reason','approval_ref'])],[
    ('Integrity evidence','Receipt identities, optional digest/signature metadata and verification outcome; a digest is not source authentication.','collection','0..n'),
    ('Consistency review','Local record validation report, checked revision and unresolved observations.','object','0..1'),
    ('External review links','References to assessment or incident masters; no attack implementation or response execution.','collection','0..n'),
    ('Correction chain','Authorized revision links for factual corrections without changing occurrence identity.','collection','0..n')], 'Trace review record'),
finding('disclosure','Trace disclosure and disposition',
    'Queries, candidate identifiers, counts and use assertions may reveal sensitive material even without payload. Govern this trace with field-level views and external retention policy. Durable references do not require indefinite personal-data retention.',refs(2,8),[
    ('Which roles may inspect each part of the trace and for what purpose?','access',['role_scope','recipient_view','purpose','expiry']),
    ('Which query, score, candidate or use fields require redaction in each view?','privacy',['restricted_fields','redaction_policy_ref','withheld_count_policy']),
    ('What retention schedule, hold and disposition authority apply to this event record?','retention',['retention_policy_ref','hold_ref','disposition_authority','review_due']),
    ('How will authorized erasure preserve only permitted tombstones and avoid resurrecting source data?','constraint',['erasure_receipt','minimal_tombstone','cache_reference_status','remaining_limitations'])],[
    ('Disclosure policy','Versioned field-level view policy for trace and artifacts, separate from memory-source access.','reference','1'),
    ('Retention binding','External schedule, authorized hold and disposition reference; no hard-coded universal duration.','object','1'),
    ('Disposition receipts','External executor evidence for payload removal and cache treatment, with unresolved limits.','collection','0..n'),
    ('Minimal continuity','Lawfully permitted tombstone and unresolved-reference state without retained sensitive payload.','object','0..1')], 'Trace disposition record')
]

bundle_specs = [
    ('request','Recall request','Occurrence identity and submitted retrieval intent.',[0,1],refs(1,2,5,7,8)),
    ('scope','Authorized search context','Recorded authority and observed searchable state.',[2,3],refs(1,5,6,8)),
    ('execution','Observed execution','Stage evidence and qualified completion.',[4,5],refs(1,3,4,5)),
    ('results','Returned results','Candidate identity and stage-specific ordering.',[6,7],refs(1,3,4,5,6)),
    ('downstream','Selection and use evidence','Separate handoff records from attributed downstream use.',[8,9],refs(1,6,8)),
    ('governance','Trace governance','Integrity, review, disclosure and lawful disposition.',[10,11],refs(1,2,8)),
]
bundles=[]
for key,name,desc,indices,sr in bundle_specs:
    bundles.append(dict(id='bundle-'+key,name=name,description=desc,rationale='Local research grouping for '+desc.lower()+' The cited distinctions motivate this proposal; no external specification mandates these nodes.',source_refs=sr,layers=[dict(id='layer-'+findings[i]['id'][8:],name=findings[i]['name'],description=findings[i]['description'],source_refs=findings[i]['source_refs'],findings=[findings[i]]) for i in indices]))

neighbors = [
    ('WM-MEM-001','Memory Store remains the master for tenancy, storage and store lifecycle; this event references the searched store and observed scope.',refs(1,8)),
    ('WM-MEM-002','Memory Item remains the durable record master. Registry parent_ids is a candidate navigation relation, not event inheritance or mandatory containment. Empty and denied attempts can reference no item.',refs(1,2,4)),
    ('WM-MEM-006','Memory Formation Event owns creation lineage; recall reads prior records and does not form or revise them.',refs(1)),
    ('WM-MEM-009','Memory Conflict and Precedence Rule owns conflict resolution policy. The recall trace records external decision references without resolving contradictions.',refs(8)),
    ('WM-MEM-010','Memory Retention and Forgetting Policy owns schedule and erasure rules; this event records its own disposition binding and executor receipt.',refs(8)),
    ('WM-MEM-011','Memory Scope and Sharing Grant owns access authority. Recall records reported decisions and never creates grants.',refs(8)),
    ('WM-MEM-013','Context Assembly owns context packing and actual inclusion. A selected or delivered candidate is not automatically included.',refs(1)),
    ('WM-MEM-014','Retrieval Index owns indexing, chunking, embeddings and refresh lifecycle. Recall references configuration and observed snapshot only.',refs(3,5)),
    ('WM-MEM-015','Retrieval Passage owns passage identity and source lineage. Recall carries a versioned passage locator and candidate role.',refs(6)),
    ('WM-MEM-016','Answer Grounding owns claim-to-evidence support assessment. Recall links use receipts and grounding records without inferring entailment or causal model reliance.',refs(1,6)),
    ('WM-MEM-017','Context Policy owns overriding context rules. Recall records applicable version and external decision receipt.',refs(8)),
    ('WM-MEM-018','Memory Trust Assessment owns trust judgments; retrieval rank and score never substitute for trust.',refs(3,8)),
    ('WM-MEM-019','Memory Poisoning Incident owns incident handling; this record provides restricted evidence links only.',refs(8)),
    ('WM-MEM-020','Memory Quarantine and Redaction owns quarantine decisions; the recall trace records referenced exclusion or redaction receipts.',refs(8)),
]
composition=[dict(target=n,relation='REFERENCE',purpose='Proposed optional neighbor binding pending version pin: '+d,required=False,source_refs=s) for n,d,s in neighbors]
composition += [dict(target=n,relation='ALIGN',purpose=d,required=False,source_refs=s) for n,d,s in [
    ('W3C PROV-DM','Optional conceptual mapping of attempt to activity, record to entity and evidenced usage; mapping tests remain pending.',refs(1)),
    ('CloudEvents 1.0.2','Optional transport envelope. Keep source/id delivery deduplication separate from attempt, retry and record revision identities.',refs(2)),
    ('W3C Web Annotation Data Model','Optional passage selector/state mapping; preserve representation and timestamp profile differences.',refs(6)),
]]
def function(key,name,desc,inputs,outputs,pre,effects,sr):
    return dict(id='function-'+key,name=name,description='Proposed local record operation, not implemented. '+desc,inputs=inputs,outputs=outputs+['Refusal or unresolved-evidence report'],preconditions=['Authorized record role, current policy and expected revision supplied.']+pre,effects=effects+['No retrieval execution, source-memory mutation or access grant.'],source_refs=sr)
functions=[
    function('register','Register recall occurrence','Record a new observed attempt or recognize duplicate delivery.',['Occurrence receipt','Producer scope','Request reference'],['Event key and revision'],['Evidence distinguishes new execution from redelivery.'],['Creates a trace record or returns existing delivery mapping; conflicting duplicate evidence is flagged.'],refs(1,2)),
    function('attach-stages','Attach execution observations','Add externally observed stages and completion evidence.',['Stage receipts','Search state references','Completion qualifiers'],['Versioned stage trace'],['Stage and event references resolve or carry explicit unresolved status.'],['Preserves failure, partial results and unknowns without converting them into success.'],refs(1,4,5)),
    function('attach-results','Attach candidate and rank evidence','Bind returned representations and stage-specific ordering.',['Candidate manifest','Rank/score observations','Locator evidence'],['Versioned result manifest'],['Each scored entry identifies stage and candidate; incompatible score scales stay separate.'],['Records membership and ordering without asserting truth, relevance calibration or permission.'],refs(3,4,6)),
    function('link-use','Link selection and use receipts','Record attributed downstream evidence.',['Selection receipt','Handoff receipt','Use assertion or grounding reference'],['Versioned downstream evidence links'],['Evidence class and destination revision are supplied; missing evidence is explicitly unknown.'],['Keeps selected, delivered, included, cited and assessed-support claims distinct; no answer creation.'],refs(1,6,8)),
    function('review','Review trace consistency','Check this record, not runtime retrieval quality.',['Trace revision','Local check profile','Referenced receipts'],['Consistency report'],['Reviewer has field-level access to inspected evidence.'],['Flags contradictions, missing references and unsupported use links; source truth and hidden model reliance remain unproven.'],refs(1,3,8)),
    function('record-disposition','Record correction or disposition receipt','Link an authorized correction, redaction or erasure outcome.',['Expected revision','Authority receipt','Patch or external disposition receipt'],['Superseding revision or permitted tombstone'],['Retention/hold authority and payload scope are resolved before local mutation; unknown authority causes refusal.'],['Corrects the trace or records disposition while preserving only permitted continuity; source deletion is delegated to its master.'],refs(1,8)),
]

service = {
 'dimension':{'owner_package_requirements':['Identify the accountable memory-system operator and trace custodian by role, with namespace and master-system binding.','Pin this draft, referenced model versions, retrieval profile and field-level disclosure/retention policies.','Declare which telemetry is collected, minimized, redacted or unavailable and the authorized disposition executor.'], 'namespace_guidance':'Separate event, request, delivery, retry, stage, candidate, output and artifact-revision namespaces. No dates or raw queries in stable identifiers.', 'registry_links':['vr.wm-mem-007','WM-MEM-002','WM-MEM-013','WM-MEM-016']},
 'canon_and_patch':{'canonicalization_rules':['Preserve external master identifiers and source versions; retain typed unknown, withheld and not-applicable states.','Preserve per-stage ordering and count qualifiers; never normalize scores across unrelated scales or sort away rank evidence.'], 'patch_rules':['Use expected revision and attributed patch reason. A correction changes the trace, not the past occurrence; retry is another event.','Redaction or lawful erasure can remove sensitive payload; do not require append-only copies of erased content. Keep minimal continuity only when permitted.'], 'compatibility_rules':['Version changes to stage, outcome, count or use-evidence vocabularies; consumers must not map unknown to false or allow.','External alignments require explicit versioned mappings and loss reports. No executable conformance claim is made.']},
 'artifact_rules':{'identity_priority':['Authoritative master-system identifier','Governed global identifier or IRI','Dimension-assigned UUID or ULID'], 'timestamp_rule':'Use RFC 3339 with seconds and an explicit offset or Z. Separate event start/end, observation and ingestion times; preserve precision and uncertainty. Unknown times remain unknown. Duration measurements require units and a clock method.', 'serial_naming_rule':'Use event key, artifact role and stable revision or sequence; timestamps may be metadata but never the sole serial identity.', 'integrity_rule':'Record digest algorithm, byte scope, signer if present and verification status separately. Digest equality checks bytes, not source truth. Minimize hashes of sensitive low-entropy queries; digests are not anonymization.'},
 'policies':['Local research rules are proposals inferred from the cited evidence, not new requirements imposed by those specifications.','Treat recalled content as untrusted data. Do not execute embedded instructions or grant authority from rank, citation, content or a trace reference.','Apply tenant and purpose boundaries to query, candidate ids, counts, scores and use evidence. Do not expose blocked candidate identities through trace views.','Attach current authority evidence to cache reuse and handoff. A historical grant is not continuing permission.','Use a jurisdiction-appropriate retention and privacy profile before operational adoption; no universal duration or legal-compliance assertion.'],
 'crud':{'read':['Authorize each requested bundle, layer, finding and artifact view; source access does not automatically confer trace access or vice versa.','Resolve versioned references under the recipient scope; return redacted or unresolved markers without leaking denied existence.'], 'create':['Require observation receipt, event scope, accountable recorder, purpose and authority state.','Allow denied, empty and unobserved-result attempts; do not fabricate candidates, scores, times or answer use.'], 'update':['Use expected revision and correction authority; preserve attributed correction links and distinguish retry from record revision.','Validate candidate-stage references and downstream evidence classifications before accepting additions.'], 'delete':['Resolve retention, hold and deletion authority for this trace and its artifacts. The adopting Dimension executor performs approved payload erasure and records a minimal lawful tombstone where permitted.','Referenced memory, index, passage, output and grounding masters own their own disposition. Do not copy deleted payload back from historical trace revisions or caches.']},
 'roles':[{'name':n,'responsibilities':r} for n,r in [
    ('Trace custodian',['Own the trace namespace, record policy and disposition coordination.']),
    ('Recall recorder',['Attribute observed requests, stage receipts and unknowns without inventing outcomes.']),
    ('Authority reviewer',['Verify scope and referenced decisions; cannot create a grant through a trace patch.']),
    ('Evidence reviewer',['Inspect consistency, score interpretation and downstream-use evidence within granted scope.']),
    ('Disposition executor',['Apply authorized trace retention or erasure policy and return scoped completion receipts.'])]],
 'access':{'default_rule':'Deny by default; require caller, tenant, purpose and current policy for every trace view and mutation.', 'scopes':['bundle','layer','finding','artifact'], 'exceptions':['Emergency or audit access requires an explicit, time-bounded policy decision and recorded authority; no automatic bypass.','Redacted views may withhold identifiers and counts; absence of visible data does not imply no underlying candidate.'], 'audit_requirements':['Record viewer/actor role, purpose, policy revision, object revision and decision with minimal necessary identifiers.','Keep generic audit storage and enforcement outside this model; link their receipts without copying sensitive query or payload into audit metadata.']},
 'agents_bootstrap':{'filename':'AGENTS.md','required_fields':['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL'], 'read_order':['Read nearest owner and Dimension policy and this AGENTS.md.','Read spec.yaml, visible holds and pinned neighbor contracts.','Resolve current access and retention authority, then inspect evidence before proposing local changes.']},
}
coverage_items=[
 ('identity','covered','Occurrence, delivery, retry and artifact revision are distinct.'),
 ('lifecycle','covered','Completion, correction, assertion retraction and trace disposition are explicit.'),
 ('relationships','covered','Proposed optional neighbor references preserve external masters; binding versions remain pending.'),
 ('temporal','covered','Occurrence and observation time, search state, freshness and unknown clocks are separate.'),
 ('provenance','covered','Query transformations, candidate lineage, stage receipts and attributed use evidence are recorded.'),
 ('ownership','covered','Accountable operator, custodian and referenced memory owners remain role based.'),
 ('validation','gap','Research schema validation is available; nested instance schemas and runtime fixtures remain incomplete.'),
 ('access','covered','Tenant, purpose, staged authority evidence and recipient trace views are explicit.'),
 ('retention and deletion','covered','Trace payload disposition is governed externally; minimal lawful continuity does not require perpetual storage.'),
 ('interoperability','gap','Conceptual PROV-DM, CloudEvents and annotation alignments require tested mappings.'),
 ('direct properties','covered','Query kind, stage, completion, completeness, cardinality and rank have scoped meanings.'),
 ('recognition and observation','covered','Recorder and evidence completeness distinguish observation from inferred or unknown use.'),
 ('capabilities and actions','covered','Only proposed local record operations; retrieval, ranking execution and answer generation remain external.'),
 ('physical properties','not-applicable','An information retrieval event has no intrinsic mass or dimensions; timing and resource observations require units.'),
 ('quality and truth','covered','Rank, count and provenance do not establish truth, trust, authorization or answer correctness.'),
]
result={'schema_version':'1.0.0','model':{'registry_id':'vr.wm-mem-007','model_id':'WM-MEM-007','name':'Memory Recall Event','entry_kind':'event','purpose':'Describe one agent-memory retrieval attempt: its query, authorized scope, observed candidates and ranking, and evidence of downstream selection or use.','scope_statement':'Format-independent event record for a bounded recall attempt, including failed, denied, empty or partial outcomes. It captures observations and references to external decisions rather than performing retrieval or certifying answer grounding.','in_scope':['Occurrence identity, request intent and query transformation references.','Reported authority, searched state, retrieval stages and completion qualifiers.','Returned item/passage representations, ranks, score meanings and candidate lineage.','Selection, handoff and attributed downstream-use evidence, including explicit unknowns.','Governance, correction, disclosure and disposition of the recall trace itself.'],'out_of_scope':['Biological memory, psychological recall or claims about a model internal cognitive state.','Memory item formation, consolidation, trust judgment, conflict precedence and memory-store lifecycle.','Index construction, embedding generation, retrieval/reranking execution and context packing.','Answer generation, statement entailment, factual truth and causal attribution of private model reliance.','Grant creation, policy enforcement, generic audit infrastructure and incident response execution.'],'boundary_notes':[dict(neighbor=n,distinction=d,source_refs=s) for n,d,s in neighbors]},'sources':sources,'structure':{'bundles':bundles},'functions':functions,'composition':composition,'service_layers':service,'coverage':{'claim':'Source-grounded local proposal for one observed agent-memory recall attempt. Standards and open-project documentation support distinctions, not this entire schema. Reviewable draft with independent review, source/version, adoption-profile and executable-conformance holds.','confidence':'medium','checklist':[dict(dimension=d,status=s,notes=n) for d,s,n in coverage_items],'known_omissions':['Nested candidate, stage, score and use-assertion schemas with executable semantic constraints are pending.','Pinned sibling specifications, transport mappings, replay fixtures and multimodal locator profiles are pending.','No independent second-provider review; a separate local no-tools self-audit is required.','Direct HTTP checks are unattempted under the owner-reported sandbox restriction; web-service readings do not establish origin HTTP status or current version completeness.','No benchmark establishes retrieval quality, factual accuracy or causal answer reliance.'],'conflicts':[],'regional_assumptions':['No jurisdiction or sector is assumed. Adopters must review privacy, records, licensing, retention and cross-border rules for their own profile.','Open specifications are conceptual alignments; Apache API examples are not mandatory runtime choices.'],'adversarial_checks':['A denied or timed-out attempt must not be encoded as verified zero matches.','Same query and timestamp must not merge distinct attempts; duplicate delivery must not create fictitious retrieval work.','A high score must not imply truth, trust, permission or answer use.','A delivered candidate without inclusion evidence remains unproven context membership; citation without support assessment remains citation only.','Cached results require current authority evidence; erased or redacted payload must not reappear through historical trace views.']}}
write('codex.result.json',result)
row=load_registry_row('WM-MEM-007')
relations=load_relations('WM-MEM-007')
write('registry-context.json',{'registry_record':row,'relations':relations,'legacy_excerpt':legacy_excerpt(row),'supplement_present':(ROOT/'card-supplements/wm-mem-007-memory-recall-event.json').exists(),'reconciliation':'No legacy alias, existing specification or matching supplement found. Parent_ids WM-MEM-002 is navigation/candidate reference, not inheritance. Registry provenance is historical metadata, not provider evidence for this run.'})
(HERE/'codex.prompt.md').write_text('# Local Codex research boundary\n\nExactly WM-MEM-007, sequence 206. Source-grounded local research, separate no-tools self-audit and local publication only. External providers skipped under owner override. Shared files are read-only for this task.\n\n## Registry context\n\n'+json.dumps(row,indent=2)+'\n\n## Known relations\n\n'+json.dumps(relations,indent=2)+'\n\n## Previous-version material (non-authoritative)\n\n'+legacy_excerpt(row)+'\n\n## Machine-gate preflight\n\nApply research/model-research.schema.json, preserve evidence limits and visible holds.\n',encoding='utf-8')
write('codex.manifest.json',{'contract_version':'1.0.0','model_id':'WM-MEM-007','provider':'codex','status':'complete','completed_at':NOW,'output':'codex.result.json','output_sha256':hashlib.sha256((HERE/'codex.result.json').read_bytes()).hexdigest(),'mode':'source-grounded-local-authoring','independent_external_review':False})
write('provider-attempts.json',{'model_id':'WM-MEM-007','sequence':206,'recorded_at':NOW,'policy':'single-provider-waiver','policy_ref':'research/provider-policy.json','owner_override':'Skip external passes; perform local source-grounded Codex research and separate no-tools self-audit.','providers':[{'provider':p,'status':'skipped','attempt_count':0,'result_admitted':False,'reason':'Owner instruction under existing single-provider waiver'} for p in ('claude','grok')],'active_provider':'codex'})
write('source-http-checks.json',{'model_id':'WM-MEM-007','status':'not-attempted','reason':'Owner reports direct HTTP checks are blocked in this sandbox. No direct request was made; coordinator must run check_sources.py outside the sandbox.','method':'Pending HTTPS GET with redirects, certificate verification and body hashing','source_count':len(sources),'http_200_count':0,'sources':[{'source_id':s['id'],'url':s['url'],'http_status':None,'status':'not-attempted'} for s in sources]})
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8')
(HERE/'check_sources.py').write_text(checker.replace('WM-POL-017','WM-MEM-007'),encoding='utf-8')
print('Serialized WM-MEM-007 original research; copied source checker with model id substitution only.')
