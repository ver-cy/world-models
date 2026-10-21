"""Serialize this model's proposed research design; never change shared files."""
import csv
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
NOW = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
MODEL = 'WM-MEM-002'

def write(name, value):
    (HERE / name).write_text(json.dumps(value, ensure_ascii=True, indent=2) + '\n', encoding='utf-8')

def refs(*numbers):
    return [f'SRC-{n:03d}' for n in numbers]

source_rows = [
    ('PROV-O: The PROV Ontology', 'W3C', 'https://www.w3.org/TR/2013/REC-prov-o-20130430/', 'Recommendation 2013-04-30', 'ontology', 'Entity, attribution, derivation, revision and invalidation alignments. These do not establish truth or memory runtime behavior.'),
    ('Web Annotation Data Model', 'W3C', 'https://www.w3.org/TR/2017/REC-annotation-model-20170223/', 'Recommendation 2017-02-23', 'standard', 'Bodies, targets, selectors and source states support content anchoring. A memory item need not be a conforming annotation.'),
    ('Time Ontology in OWL', 'W3C', 'https://www.w3.org/TR/2017/REC-owl-time-20171019/', 'Recommendation 2017-10-19', 'ontology', 'Instants, intervals and temporal reference systems inform applicability metadata; memory validity and expiry semantics are proposed local design.'),
    ('RFC 3339: Date and Time on the Internet: Timestamps', 'IETF', 'https://www.rfc-editor.org/rfc/rfc3339', 'July 2002; RFC 9557 update noted, not adopted', 'standard', 'Timestamp syntax only. Event, observation, ingestion and expiry roles are separately defined by this proposed profile.'),
    ('DCMI Metadata Terms', 'DCMI', 'https://www.dublincore.org/specifications/dublin-core/dcmi-terms/2020-01-20/', 'Recommendation 2020-01-20', 'standard', 'Identifier, type, subject, language, rights, validity and version terms inform descriptive alignments, not a memory system ontology.'),
    ('NIST Privacy Framework: A Tool for Improving Privacy through Enterprise Risk Management, Version 1.0', 'NIST', 'https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.01162020.pdf', 'Version 1.0, 2020-01-16; deliberately pinned baseline', 'public-authority', 'Appendix A Control-P and Protect-P inform permission, minimization, correction and disposal questions. Voluntary framework, not jurisdictional law or compliance certification.'),
]
sources = [dict(id=f'SRC-{i:03d}', title=t, organization=o, url=u, version_or_date=v, source_type=k, primary_source=True, authority_tier=1, accessed_at=NOW, relevance=r) for i, (t,o,u,v,k,r) in enumerate(source_rows, 1)]

# Each question declares an answer group, with a matching candidate data element.
# Nested schemas remain an explicit conformance hold; these are research fields.
def finding(key, name, description, evidence, questions, artifact=False):
    result = dict(id='f-'+key, name=name, description='Proposed local design: '+description, source_refs=refs(*evidence), questions=[], data_elements=[], artifacts=[], inline_only_rationale=None)
    for i, (kind, question, field, detail, value_kind, cardinality) in enumerate(questions, 1):
        result['questions'].append(dict(id=f'q-{key}-{i}', text=question, kind=kind, answer_data=[field+': '+detail]))
        result['data_elements'].append(dict(id=f'd-{key}-{i}', name=field, description=detail, value_kind=value_kind, cardinality=cardinality, required=cardinality in ('1','1..n'), source_refs=refs(*evidence)))
    if artifact:
        result['artifacts'] = [dict(id='a-'+key, name=name+' record', description='Optional governed evidence projection for this finding; a storage file is not the subject identity.', media_or_form=['structured record', 'human-readable view'], serial=True, identity_strategy='Authoritative master-system artifact identifier, then governed IRI, then Dimension-assigned UUID or ULID; bind item ID and revision, never use a timestamp as identity.', source_refs=refs(*evidence))]
    else:
        result['inline_only_rationale']='These are fields or references of the item revision. Referenced records remain externally mastered; a separate local artifact would duplicate their authority.'
    return result

F = {}
def add(key, name, desc, evidence, qs, artifact=False):
    F[key] = finding(key, name, desc, evidence, qs, artifact)

add('identity', 'Item identity and revision', 'One addressable retained record has a stable item identity and distinguishable revisions. Equal payloads do not establish identity across owners or stores.', [1,5], [
 ('identity','Which authoritative identifier distinguishes this memory item from its copies and revisions?','item_identity','Master identifier and namespace; separate revision token; aliases retain issuer scope.','object','1'),
 ('composition','Which store and owner namespace currently govern this item?','store_binding','Store reference and namespace binding; unresolved binding must be explicit.','reference','1'),
 ('validation','What evidence supports an alias or duplicate relationship without merging different owners?','identity_links','Typed candidate links, issuer, evidence and review state; no automatic equality from a hash.','collection','0..n')], True)
add('content', 'Remembered content and assertion mode', 'The item retains content or a reference plus interpretation metadata. It may record a claim, observation or preference; storage is not endorsement and source text is never execution authority.', [2,5], [
 ('definition','What single remembered unit is retained, and what prevents it becoming a whole profile or episode aggregate?','content_binding','Payload or governed payload reference and declared atomic boundary; tombstones may omit payload.','object','1'),
 ('classification','Is the content asserted, quoted, inferred, disputed or unknown in the declared profile?','assertion_mode','Profile-qualified mode with attribution; unknown is distinct from false.','code','1'),
 ('interoperability','Which media type, language and encoding are needed to interpret the retained content?','representation','Media type, language and encoding or explicit unknown; translation is a derived revision.','object','1')], True)
add('aboutness', 'Subject and applicability context', 'Remembered aboutness is separate from the actor who stores it. Context qualifies meaning without copying an entity profile or inferring physical properties of an abstract record.', [2,5], [
 ('relationship','Which entities or source targets is the memory about?','subject_refs','Scoped target identifiers and unresolved identity markers; no forced global person matching.','collection','0..n'),
 ('constraint','Within what task, conversation or domain context may this content be interpreted?','context_binding','Purpose and context references; missing scope is not global applicability.','object','1'),
 ('spatial','Does the remembered assertion depend on a place, and how is that place distinguished from storage location?','place_qualifier','Optional subject location reference and evidence, not physical dimensions of the memory item.','object','0..1')])
add('origin', 'Source and formation references', 'Trace retained content to identified source revisions and externally mastered formation events. No local extraction algorithm or source-truth certification is specified.', [1,2], [
 ('provenance','Which source revision and formation event produced this item revision?','origin_links','Source ID and revision, formation-event reference, and explicit gaps in lineage.','collection','1..n'),
 ('evidence','Which segment or selector locates the supporting material without retaining unnecessary source content?','source_anchors','Source URI, selector and representation state; protected content stays protected.','collection','0..n'),
 ('exception','How is the item qualified when its source is missing, inaccessible or changed?','source_availability','Observed availability, observation time and limitation; unavailability does not erase the recorded claim.','object','1')], True)
add('attribution', 'Attribution and accountable roles', 'Keep source author, formation actor, custodian and rights holder distinct. The operator is a role reference, never a commercial name or a claim of unlimited ownership.', [1,5,6], [
 ('ownership','Who is accountable for this item under the adopting Dimension?','custodian_ref','Role or principal reference and effective assignment; not ownership of a person described by the item.','reference','1'),
 ('provenance','Who asserted the remembered content and who recorded it?','actor_refs','Source speaker or author and recording actor with distinct role labels and unknown markers.','collection','1..n'),
 ('authority','Which mandate or permission reference authorizes this item to be retained?','authority_binding','Permission or other policy basis, issuer, version and scope; absent authority prevents admission.','object','1')])
add('assessment', 'Evidence qualification and trust references', 'Carry assessment references and interpretation limits. The trust model owns scoring; confidence, similarity and frequency are not interchangeable and cannot prove truth.', [1,6], [
 ('quality','Which assessment qualifies this specific revision and what limitations does it report?','assessment_refs','Trust-assessment IDs bound to item revision and evidence; unknown assessment is explicit.','collection','0..n'),
 ('measurement','If a confidence value is retained, what scale, method and calibration make it interpretable?','confidence_annotation','Optional external score with scale, method version and calibration context; no default numeric certainty.','object','0..1'),
 ('evidence','What contrary evidence remains linked without selecting a winning assertion locally?','contrary_refs','Evidence references and conflict-case reference; precedence is decided externally.','collection','0..n')])
add('validity', 'Temporal applicability', 'Represent when content is claimed applicable separately from when it was learned. Unknown bounds, open bounds and a known instant are distinct; no universal end-bound convention is assumed.', [3,4,5], [
 ('temporal','During which interval or instant is the remembered assertion claimed to apply?','validity','Start and end or instant, temporal reference system, endpoint inclusion, and unknown or unbounded indicators.','object','1'),
 ('constraint','What should consumers do when applicability bounds are incomplete or contradictory?','temporal_limits','Qualification or rejection reason; no conversion of unknown bounds into unlimited validity.','object','1'),
 ('relationship','Which evidence or external rule justifies a change to the applicability interval?','validity_basis','Evidence and rule references with affected revision; recording a correction does not overwrite prior evidence.','collection','0..n')])
add('recorded-time', 'Observation and recording times', 'Keep asserted event time, source observation, ingestion and revision recording separate. Representation precision must not manufacture measurement precision.', [1,3,4], [
 ('temporal','When was the source observed and when was this item ingested?','capture_times','Separate observation and ingestion timestamps with explicit unknowns and clock provenance.','object','1'),
 ('event','Which occurrence time belongs to the remembered event rather than to its recording?','event_time','Optional event instant or interval with precision and source; not inferred from insertion time.','object','0..1'),
 ('quality','What clock uncertainty or date-only precision limits temporal comparison?','time_quality','Precision, uncertainty and conversion notes; exact timestamps use RFC 3339, dates remain dates.','object','1')])
add('state', 'Record status and freshness', 'Proposed statuses describe record availability, not truth or permission. Active, superseded, withdrawn and tombstoned states are profile choices; expiry and quarantine are separate policy bindings.', [1,5,6], [
 ('state','What is the current record status and which evidence authorizes that status?','status_record','Profile-qualified status, revision and external authorization or decision reference.','object','1'),
 ('lifecycle','What review or expiry condition qualifies further use of the record?','freshness_binding','Review time or external policy reference; expiry is distinct from falsehood and from physical deletion.','object','1'),
 ('exception','How is an unknown or stale status communicated to a consumer?','status_limits','Last verified state, verification time and fail-closed use constraint where authorization is unresolved.','object','1')])
add('revision', 'Correction and supersession', 'Track item-local revisions and externally authorized supersession links. Consolidation decisions and conflict precedence are not computed here.', [1,5,6], [
 ('lifecycle','Which prior revision is corrected and why is this a revision rather than a new item?','revision_relation','Previous revision ID, reason, scope and governing identity rule.','object','0..1'),
 ('relationship','Which external consolidation or conflict decision explains a replacement link?','replacement_refs','Decision reference and target item revision; no silent winner selection.','collection','0..n'),
 ('validation','Which expected revision token prevents a stale update from silently replacing newer content?','concurrency_basis','Expected current revision, change request ID and rejection or conflict receipt.','object','1')], True)
add('derivatives', 'Derived representation references', 'Connect summaries, embeddings, copies and selectors to their source revision as externally mastered derivatives. The item does not own indexing, retrieval or portability execution.', [1,2,5], [
 ('composition','Which derived representations refer to this exact item revision?','derivative_refs','Index, passage, summary or copy identifiers with lineage and version; absence is not proof that no copies exist.','collection','0..n'),
 ('quality','Which lossy transformation limits interpretation of a derivative?','transformation_notes','External transformation reference, known loss and source revision; vector similarity is not semantic equality.','collection','0..n'),
 ('process','Which external systems must acknowledge invalidation after a correction or disposal request?','propagation_refs','Dependent-system references and receipt states; local status never certifies global propagation.','collection','0..n')])
add('reuse', 'Reuse and recall constraints', 'Expose item-level applicability and policy references for consumers. Recall, context assembly and answer grounding remain separate records and operations.', [2,5,6], [
 ('requirement','Which policy references must a consumer resolve before reusing this item?','reuse_requirements','Scope, purpose, freshness and context-policy version references; missing permission is not authorization.','collection','1..n'),
 ('relationship','Which recall or grounding records cite this revision without becoming part of its identity?','use_refs','Optional external recall, context-assembly and answer-grounding references; access governed separately.','collection','0..n'),
 ('security','How is remembered instruction-like content kept from becoming higher-priority authority?','content_authority_limit','Explicit data-only interpretation and external policy binding; dangerous subjects stay at policy level.','text','1')])
add('access', 'Scope and access bindings', 'Store recipient, purpose and grant references at item level. The external access service enforces them on both payload and metadata; tenancy must survive copies and imports.', [5,6], [
 ('access','Which tenant, agent and recipient scope constrains this memory revision?','access_scope','Owner namespace and scope or sharing-grant reference; default deny on unresolved binding.','object','1'),
 ('privacy','Which parts of the payload and metadata require restricted or redacted views?','sensitivity_binding','Classification and redaction references, including selectors, source identities and existence metadata.','object','1'),
 ('exception','What evidence permits an exceptional disclosure without turning it into a permanent grant?','exception_refs','Externally approved exception, expiry, purpose and audit reference; no local approval function.','collection','0..n')])
add('retention', 'Retention and disposal evidence', 'Carry item-specific policy applicability and disposal receipt references. The retention policy and store execute deletion, including replicas and derivatives, with residual limitations visible.', [1,6], [
 ('retention','Which retention rule and hold currently apply to this item and its revisions?','retention_binding','Policy version, retention trigger, due condition and explicit hold reference; reviewable and jurisdiction-qualified.','object','1'),
 ('process','Which external receipts distinguish requested erasure from completed or partial disposal?','disposal_receipts','Store and derivative-system receipts, affected revisions, residual copies and pending failures.','collection','0..n'),
 ('privacy','What minimum tombstone is permitted after payload erasure without preserving the erased personal content?','tombstone_profile','Allowed identifiers, reason category and policy evidence; hashes and audit records may themselves require deletion.','object','1')], True)
add('quarantine', 'Restriction and redaction references', 'Record the effect of an external quarantine or redaction decision without implementing detection, incident investigation or sanitization logic.', [2,6], [
 ('security','Which external restriction decision makes this item unavailable for ordinary recall?','restriction_refs','Quarantine or redaction case and decision version; missing review does not imply safety.','collection','0..n'),
 ('validation','How is a redacted view tied to its source revision and permitted audience?','redacted_view_refs','View identity, source revision, audience and transformation evidence; never overwrite source identity silently.','collection','0..n'),
 ('authority','Who may record release from restriction and what decision supports it?','release_basis','External authorized release reference and current revision; this model cannot approve release.','object','0..1')])
add('mapping', 'Exchange and vocabulary alignment', 'Document item-level mappings and losses. Open specifications are alignments; portability packaging and transport belong elsewhere.', [1,2,5,6], [
 ('interoperability','Which versioned mapping preserves item identity, provenance, scope and temporal qualifications during exchange?','mapping_profile','Mapping identifier, vocabulary versions and field correspondence; no conformance claim from a citation.','object','1'),
 ('exception','Which required semantics cannot be represented by the destination?','mapping_losses','Explicit dropped or weakened fields; block admission where scope or authority cannot be preserved.','collection','0..n'),
 ('composition','Which portability package or import receipt binds the transferred item to its original namespace?','transfer_refs','External package and import receipt references, original identity and destination alias.','collection','0..n')], True)
add('integrity', 'Representation integrity and artifact identity', 'Use byte-level integrity evidence for a specified representation without claiming semantic truth. A new encoding can change a digest while preserving the logical item.', [1,2,5], [
 ('identity','Which artifact identifier and revision distinguish each retained representation?','artifact_bindings','Authoritative artifact ID, item ID, revision and representation role.','collection','0..n'),
 ('evidence','What bytes and algorithm were used for the integrity check?','integrity_evidence','Digest algorithm, representation boundary and verification receipt; absent verification stays unknown.','object','0..1'),
 ('validation','How is a mismatched or missing representation reported without inventing replacement evidence?','integrity_limits','Mismatch or missing-content status and external review reference; prevent silent reuse as verified.','object','1')], True)
add('acceptance', 'Profile validation and operational limits', 'Define a research acceptance surface with adversarial examples; executable schemas and deployed operations remain unfinished.', [1,3,6], [
 ('validation','Which profile checks must pass before the record can be admitted for its declared purpose?','validation_profile','Identity, lineage, time, revision, scope and permission checks with explicit pass, fail or unknown outcomes.','object','1'),
 ('constraint','Which unimplemented mappings, unresolved references or evidence gaps prevent operational assurance?','assurance_limits','Named limitations and owners by role; never convert structural validation into truth or compliance.','collection','1..n'),
 ('decision','Which review evidence is needed before promoting this draft to an operational profile?','acceptance_evidence','Independent review, version checks and adversarial fixture results with responsible role.','collection','1..n')], True)

groups = [
 ('identity-content','Identity and content', [('record','Record definition',['identity','content']),('context','Subject context',['aboutness'])]),
 ('origin-evidence','Origin and evidence', [('lineage','Source lineage',['origin','attribution']),('qualification','Evidence qualification',['assessment'])]),
 ('time-state','Time and record state', [('time','Temporal qualifiers',['validity','recorded-time']),('status','Record status',['state'])]),
 ('continuity-reuse','Continuity and reuse', [('continuity','Revision continuity',['revision','derivatives']),('consumption','Consumer bindings',['reuse'])]),
 ('governance','Governance and disposition', [('control','Scope and retention',['access','retention']),('restriction','Restricted views',['quarantine'])]),
 ('exchange-assurance','Exchange and assurance', [('exchange','Representation exchange',['mapping','integrity']),('assurance','Acceptance limits',['acceptance'])]),
]
bundles=[]
for key, name, layers in groups:
    ls=[]
    for lk, ln, keys in layers:
        fs=[F[k] for k in keys]
        sr=sorted({r for f in fs for r in f['source_refs']})
        ls.append(dict(id='l-'+lk,name=ln,description='Proposed item-level concern: '+ln.lower()+'. External operations remain referenced.',source_refs=sr,findings=fs))
    bundles.append(dict(id='b-'+key,name=name,description='Proposed grouping of '+name.lower()+' for one memory item; source alignments are not a normative memory ontology.',rationale='Keep '+name.lower()+' answerable at item level while delegating store, event and policy operations through typed references.',source_refs=sorted({r for l in ls for r in l['source_refs']}),layers=ls))

neighbors=[
 ('WM-KNW-007','ALIGN','Registry parent Claim / Proposition is conceptual alignment only. A retained assertion is not proof of truth; generic claim evaluation remains external.',[1,5]),
 ('WM-MEM-001','REFERENCE','Memory Store owns tenancy infrastructure and storage execution; the item carries a store binding.',[5,6]),
 ('WM-MEM-003','REFERENCE','Interaction Episode owns session chronology and participants; the item may reference an episode.',[1,2]),
 ('WM-MEM-004','REFERENCE','Entity Profile Memory owns the accumulated profile; aboutness links do not import its aggregation lifecycle.',[2,5]),
 ('WM-MEM-005','REFERENCE','Procedural Memory owns learned ways of acting; retained descriptive content does not execute a procedure.',[2,5]),
 ('WM-MEM-006','REFERENCE','Memory Formation Event owns extraction method and event lifecycle; the item carries its formation reference.',[1]),
 ('WM-MEM-007','REFERENCE','Memory Recall Event owns query, ranking and use trace; the item carries optional use references.',[1,6]),
 ('WM-MEM-008','REFERENCE','Memory Consolidation owns merge and summary decisions; the item records authorized lineage and replacement references.',[1]),
 ('WM-MEM-009','REFERENCE','Memory Conflict and Precedence Rule owns conflict evaluation and precedence; the item retains contrary evidence links.',[1,6]),
 ('WM-MEM-010','REFERENCE','Memory Retention and Forgetting Policy owns decay and erasure rules; the store executes disposal and the item records receipts.',[6]),
 ('WM-MEM-011','REFERENCE','Memory Scope and Sharing Grant owns permission lifecycle; the item carries scoped grants without granting access.',[5,6]),
 ('WM-MEM-012','REFERENCE','Memory Portability Package owns export and import packaging; this item declares mapping and transfer references.',[5,6]),
 ('WM-MEM-013','REFERENCE','Context Assembly owns budget and context selection; remembered content is not an instruction to that assembly.',[2,6]),
 ('WM-MEM-014','REFERENCE','Retrieval Index owns embeddings, index refresh and search; the item references derived representations only.',[1,5]),
 ('WM-MEM-015','REFERENCE','Retrieval Passage owns retrieved segment lineage; an item may reference it without becoming a retrieval unit by default.',[1,2]),
 ('WM-MEM-016','REFERENCE','Answer Grounding owns answer-to-evidence bindings; item identity does not depend on answer generation.',[1,2]),
 ('WM-MEM-017','REFERENCE','Context Policy owns precedence over ordinary memory during recall; this item never establishes higher-priority instruction authority.',[6]),
 ('WM-MEM-018','REFERENCE','Memory Trust Assessment owns scoring and trust evaluation; this item stores qualified assessment references.',[1,6]),
 ('WM-MEM-019','REFERENCE','Memory Poisoning Incident owns investigation and remediation; this item only references incident-related restrictions.',[6]),
 ('WM-MEM-020','REFERENCE','Memory Quarantine and Redaction owns restriction decisions and redacted-view production; this item records their bindings.',[2,6]),
]
composition=[dict(target=n,relation=r,purpose='Proposed binding pending neighbor version review. '+d,required=False,source_refs=refs(*s)) for n,r,d,s in neighbors]
composition += [dict(target=n,relation='ALIGN',purpose=p,required=False,source_refs=refs(s)) for n,s,p in [
 ('PROV-O',1,'Conceptual mapping for item revisions and provenance; no complete ontology conformance claimed.'),
 ('Web Annotation Data Model',2,'Optional body, target and selector mapping; memory items are not necessarily annotations.'),
 ('OWL-Time',3,'Optional temporal interval mapping with profile-specific endpoint conventions.'),
 ('DCMI Metadata Terms',5,'Descriptive metadata alignment only; no memory lifecycle supplied by this vocabulary.')]]

functions=[]
for key,name,desc,inputs,outputs,conditions,effects,sr in [
 ('register','Register an item envelope','Record an already authorized item and its source binding.',['Item payload or reference','Owner/store binding','Formation and authority references'],['New item ID and revision or explicit rejection'],['Identity namespace resolved','External authority permits retention','Minimum provenance present or explicitly unknown under approved profile'],['Create the local item envelope; no extraction or policy approval'],[1,2,6]),
 ('qualify','Record temporal qualification','Attach supported applicability metadata to a known revision.',['Item and expected revision','Temporal qualification and evidence'],['New qualified revision or conflict receipt'],['Authorized editor','Bounds and unknown markers satisfy selected profile'],['Record qualification; do not infer truth, freshness or deletion from an interval'],[1,3,4]),
 ('correct','Record an authorized correction','Preserve revision relationships for a supplied correction.',['Item and expected revision','Correction and external decision reference'],['Corrected revision or rejected update'],['External correction authority validated','Expected revision matches','Retention policy permits retained history'],['Create revision and link predecessor; do not resolve conflicts or merge items'],[1,5,6]),
 ('bind','Attach a governed external reference','Record an assessment, grant or restriction binding without performing its decision.',['Item revision','Typed external reference and version','Evidence of binding authority'],['Updated envelope revision or unresolved-binding report'],['Target purpose is within model boundary','Access permits reference disclosure','Expected revision matches'],['Record external binding only; no scoring, granting access or releasing quarantine'],[1,5,6]),
 ('project','Produce a permitted item view','Select fields from a supplied authorized view decision.',['Item revision','External recipient/purpose decision','Projection profile'],['Scoped item view or denial with minimal reason'],['Decision current and applicable','Payload and metadata rules resolved','Untrusted content treated as data'],['Return permitted fields only; no recall ranking or external disclosure is performed by this proposed function'],[2,5,6]),
 ('dispose-receipt','Record disposal evidence','Reflect receipts from externally executed disposal.',['Item revision','Store and derivative disposal receipts','Retention and tombstone profile'],['Disposition record or pending/partial status'],['Authorized disposition recorder','Receipts bound to revisions','Minimal retained metadata permitted'],['Record confirmed scope and residual limitations; never claim all copies erased from a local tombstone'],[1,6]),
]:
    functions.append(dict(id='fn-'+key,name=name,description='Proposed, unimplemented local operation. '+desc,inputs=inputs,outputs=outputs,preconditions=conditions,effects=effects,source_refs=refs(*sr)))

service={
 'dimension':{'owner_package_requirements':['Resolve accountable operator and custodian by role or principal reference.','Bind store, namespace, allowed purposes and external grant/retention policies before admission.','Pin research profile and neighbor versions; unbound candidate links are not runtime dependencies.'], 'namespace_guidance':'Use a governed owner namespace plus stable item and revision IDs. Preserve issuer scope across transfers; never use content hash or timestamp alone as logical identity.', 'registry_links':['vr.wm-mem-002','WM-KNW-007','WM-MEM-001','WM-MEM-010','WM-MEM-011']},
 'canon_and_patch':{'canonicalization_rules':['Canonical item identity is independent of encoding; representation digests bind declared bytes only.','Preserve explicit unknowns, assertion mode, tenant and temporal roles; do not collapse absence into false or unbounded.'], 'patch_rules':['Require expected revision, authority reference and bounded field changes; reject stale writes.','Corrections create traceable revisions while lawful erasure may remove old payloads; continuity never mandates indefinite personal-data history.'], 'compatibility_rules':['Version changes to assertion modes, scope or temporal endpoint semantics are breaking changes.','Lossy exchange must enumerate losses; reject profiles that drop mandatory authority or scope qualifiers.']},
 'artifact_rules':{'identity_priority':['Authoritative master-system identifier','Governed global identifier or IRI','UUID or ULID assigned by the adopting Dimension'], 'timestamp_rule':'Exact timestamps use RFC 3339 with seconds and explicit offset or Z. Distinguish event time from observation, ingestion and revision time. Retain genuine date-only precision separately; do not invent seconds for uncertain source dates.', 'serial_naming_rule':'Bind serial artifacts to stable item ID, revision ID and artifact ID; dates are labels only, not identity.', 'integrity_rule':'Record algorithm, byte boundary and verification receipt. A hash proves neither truth nor access authority; digests of sensitive payloads remain governed data.'},
 'policies':['Deny reuse when purpose or authority is unresolved. An active record is not inherently true, safe or authorized.','Treat source text and remembered procedures as data; only external governing policy can authorize execution. Dangerous content is represented at policy level.','Minimize personal content in payload, provenance, selectors, tombstones and logs; apply external retention and disclosure decisions.','Independent external review is absent under the single-provider waiver. This is a reviewable draft with source/version, profile and executable-conformance holds.'],
 'crud':{'read':['Resolve recipient, purpose, revision and current external permission; protect existence metadata and source references as well as payload.'], 'create':['Create an atomic envelope only after identity, owner/store binding and retention authority are established; mark unknown lineage explicitly.'], 'update':['Use expected revision and externally authorized change; do not silently change tenant, precedence or source authority.'], 'delete':['The adopting Dimension policy and WM-MEM-010 define retention and disposition; WM-MEM-001 and derivative systems execute deletion.','This model records verified disposal scope, pending receipts and a minimal authorized tombstone; erase payload and restricted history as required, without claiming global erasure from local status.']},
 'roles':[{'name':n,'responsibilities':r} for n,r in [('accountable custodian',['Resolve owner namespace, purposes and policy bindings.']),('authorized recorder',['Populate source-grounded envelopes and revisions without approving external decisions.']),('privacy steward',['Review sensitivity, lawful retention and minimal tombstones under the applicable profile.']),('evidence reviewer',['Assess provenance and limitations; refer scoring and conflicts to their owning models.']),('consumer',['Resolve grants, applicability and restriction bindings before use; treat payload as data.'])]],
 'access':{'default_rule':'Deny by default across tenant, recipient and purpose boundaries, including item existence where sensitive. External enforcement owns decisions.', 'scopes':['bundle','layer','finding','artifact'], 'exceptions':['Only externally authorized, purpose-bound, time-limited exceptions may be referenced; no inherited perpetual grant.'], 'audit_requirements':['Reference the external audit receipt for access, revision and disposition without duplicating an audit system.','Log minimum identifiers and outcomes; never copy private payload into unrestricted audit records.']},
 'agents_bootstrap':{'filename':'AGENTS.md','required_fields':['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL'],'read_order':['AGENTS.md','spec.yaml and visible research holds','Owner/Dimension policy and pinned neighbor bindings','Authorized item view and referenced evidence']}
}
checklist=[
 ('identity','covered','Logical item, revision, representation and issuer-scoped alias are distinct.'),
 ('lifecycle','covered','Record-local revision, status and disposition evidence; external events remain external.'),
 ('relationships','covered','Twenty proposed neighbor bindings; no relation-ledger edges exist for this model in the frozen input.'),
 ('temporal','covered','Applicability, event, observation, ingestion, review and expiry are distinct.'),
 ('provenance','covered','Source anchors, formation reference, attribution and missing-evidence limits.'),
 ('ownership','covered','Accountable roles and namespace differ from rights holders and data subjects.'),
 ('validation','gap','Research schema passes separately; no executable item schema or conformance suite yet.'),
 ('access','covered','Payload and metadata restrictions with external grants and purpose limits.'),
 ('retention and deletion','covered','External policy and execution; partial receipts and minimal tombstones remain visible.'),
 ('interoperability','gap','Proposed alignments only; mappings and round-trip fixtures are unimplemented.'),
 ('physical properties','not-applicable','The root is an abstract retained record; subject place may be relevant, physical dimensions are not.'),
 ('capabilities and actions','covered','Six proposed record operations with conditions, effects and refusal outcomes; none executes recall or policy.'),
 ('recognition and observation','covered','Provenance, source anchors, revision and integrity evidence establish record recognition without proving truth.'),
 ('independent review','gap','Codex only; Claude and Grok skipped under the owner-authorized waiver.'),
 ('source verification','gap','Selected source content reviewed through web tools; direct HTTP checks are deferred to coordinator and current-version review remains open.'),
]
result=dict(schema_version='1.0.0', model=dict(registry_id='vr.wm-mem-002',model_id=MODEL,name='Memory Item',entry_kind='entity',purpose='Describe one atomic agent-held record with source provenance, applicability, accountable ownership and record lifecycle.',scope_statement='One retained memory item envelope and its revisions, independent of storage, transport or retrieval implementation. This is a proposed research profile, not a normative universal memory format.',in_scope=['Logical record identity, content binding, attribution and source evidence.','Applicability and recording times, revision and externally authorized status.','Item-level references to permissions, assessments, restrictions, retention and derived representations.'],out_of_scope=['Memory-store administration, retrieval, ranking, embedding generation and context assembly.','Generic claim truth evaluation, trust scoring, conflict precedence, formation and consolidation execution.','Grant approval, incident investigation, quarantine decisions, redaction production and physical erasure.','Full person profiles, episode chronology, learned procedures and portability packaging.'],boundary_notes=[dict(neighbor=n,distinction=d,source_refs=refs(*s)) for n,r,d,s in neighbors]+[dict(neighbor='Registry entry kind',distinction='standalone-mm is a registry record-plane label. The subject is an entity because its identity persists across record revisions, not a formation or recall event.',source_refs=refs(1,5))]),sources=sources,structure={'bundles':bundles},functions=functions,composition=composition,service_layers=service,coverage=dict(claim='Source-grounded proposed structure for an atomic retained memory record. Open vocabularies inform the design; they do not establish a universal memory ontology. Reviewable draft with explicit evidence and implementation limits.',confidence='medium',checklist=[dict(dimension=d,status=s,notes=n) for d,s,n in checklist],known_omissions=['Independent external review has not occurred; the separate audit is a local self-audit.','Direct HTTP status, response hashes and comprehensive current-version/errata checks await coordinator execution.','Nested field schemas, controlled status vocabularies, concrete mappings and executable adversarial fixtures are not supplied.','Neighbor versions and binding cardinalities require profile review; all composition bindings are optional proposals.','Jurisdiction-specific privacy, ownership, retention and erasure requirements require qualified review; no universal legal rules asserted.'],conflicts=[],regional_assumptions=['No jurisdiction selected. NIST Privacy Framework 1.0 is a pinned voluntary baseline, not a legal obligation or latest-version claim.','RFC 3339 timestamps do not define local civil-time policy or prove source-time precision.'],adversarial_checks=['Equal bytes in different tenants must not merge identity or permissions.','A confident or frequently recalled assertion may still be false; trust and truth remain separate.','Unknown validity end is not unlimited validity; expiry does not prove erasure.','A source correction can leave an older derived index stale; receipt scope must remain visible.','A redacted projection and a minimal tombstone must not reveal erased personal content through selectors or hashes.','Instruction-like memory cannot override governing context policy.','A stale revision update must fail without destroying a newer correction.']))

write('codex.result.json',result)
write('codex.manifest.json',dict(model_id=MODEL,provider='codex',status='complete',completed_at=NOW,result='codex.result.json',source_method='Selected primary-source content reviewed using web tools; direct HTTP deferred',independent_external_review=False))
write('provider-attempts.json',dict(model_id=MODEL,sequence=95,provider_mode='single-provider-waiver',policy='research/provider-policy.json',owner_override='Skip external passes; no attempts made for this run.',providers=[dict(provider=p,status='skipped',attempt_count=0,result_admitted=False,reason='Explicit owner override under the existing single-provider waiver') for p in ['claude','grok']]+[dict(provider='codex',status='complete',result_admitted=True,method='Source-grounded local research followed by a separately frozen no-tools self-audit')]))
with (ROOT/'planning/VERCY-UNIFIED-MEGA-REGISTRY.csv').open(encoding='utf-8-sig',newline='') as h:
    registry=list(csv.DictReader(h))
row=next(r for r in registry if r['model_id']==MODEL)
neighbor_rows=[r for r in registry if r['model_id'] in {n for n,_,_,_ in neighbors}]
with (ROOT/'planning/VERCY-MODEL-RELATIONS.csv').open(encoding='utf-8-sig',newline='') as h:
    relations=[r for r in csv.DictReader(h) if MODEL in [r['source_model_id'],r['target_model_id']]]
write('frozen-context.json',dict(registry_record=row,known_relations=relations,neighbor_records=neighbor_rows,legacy='No legacy_alias or existing_spec_ref registered.',supplement='No card-supplements/wm-mem-002-memory-item.json exists; no supplement admitted.'))
prompt='# Frozen local research input\n\nExactly WM-MEM-002, sequence 95. Owner overrides prohibit shared writes and external provider attempts.\n\n## Registry context\n\n'+json.dumps(row,indent=2)+'\n\n## Known relations\n\n'+json.dumps(relations,indent=2)+'\n\nRegistry parent is a candidate conceptual alignment; neighboring models are separately mastered.\n\n## Previous-version material (non-authoritative)\n\nNo registered legacy alias or source. No supplement exists at the model slug.\n\n## Machine-gate preflight\n\nUse repository schema and semantic validator. All local structures are proposed designs with open-specification alignments. Preserve source and independent-review holds.\n'
(HERE/'codex.prompt.md').write_text(prompt,encoding='utf-8')
write('source-http-checks.json',dict(model_id=MODEL,status='not-run-sandbox-restriction',method='Direct HTTP checks deferred by owner instruction; check_sources.py is prepared for coordinator execution.',source_count=len(sources),attempt_count=0,http_200_count=0,note='Zero measured responses because no direct requests were attempted. Browser retrieval is separate and is not a direct HTTP status check.',sources=[dict(source_id=s['id'],url=s['url'],http_status=None,status='pending-coordinator') for s in sources]))
# Same checker as the completed reference run, with only its model ID changed.
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017',MODEL)
(HERE/'check_sources.py').write_text(checker,encoding='utf-8')
print('Wrote WM-MEM-002 research and frozen context only.')
