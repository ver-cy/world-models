"""Serialize the locally researched Situation design; writes only this run."""
import csv
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / 'tools'))
from run_model_research import load_registry_row, load_relations

NOW = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def write(name, value):
    (HERE/name).write_text(json.dumps(value, ensure_ascii=True, indent=2)+'\n', encoding='utf-8')
def refs(*numbers):
    return [f'SRC-{n:03d}' for n in numbers]

source_rows = [
('Time Ontology in OWL', 'W3C', 'https://www.w3.org/TR/2017/REC-owl-time-20171019/', 'Recommendation 2017-10-19', 'ontology', 'Intervals, instants, temporal reference systems and interval relations; not a complete situation ontology.'),
('Semantic Sensor Network Ontology', 'W3C', 'https://www.w3.org/TR/2017/REC-vocab-ssn-20171019/', 'Recommendation 2017-10-19', 'ontology', 'Observation, feature of interest, procedure, phenomenon time and result time; interpretation is separate from sensing.'),
('PROV-O: The PROV Ontology', 'W3C', 'https://www.w3.org/TR/2013/REC-prov-o-20130430/', 'Recommendation 2013-04-30', 'ontology', 'Attribution, derivation, revision and specialization support evidence lineage, without certifying truth or permission.'),
('Common Alerting Protocol Version 1.2', 'OASIS', 'https://docs.oasis-open.org/emergency/cap/v1.2/CAP-v1.2-os.html', 'OASIS Standard 2010-07-01', 'standard', 'Alert identity, handling status, updates, cancellation, targeting and information timing. A limited alert-domain alignment, not the generic situation root.'),
('Date and Time on the Internet: Timestamps', 'IETF', 'https://www.rfc-editor.org/rfc/rfc3339', 'RFC 3339, July 2002', 'standard', 'Timestamp syntax and offset semantics. Does not define intervals or domain validity. CAP timestamp conversion needs an explicit binding.'),
('SKOS Simple Knowledge Organization System Reference', 'W3C', 'https://www.w3.org/TR/2009/REC-skos-reference-20090818/', 'Recommendation 2009-08-18', 'ontology', 'Concept identifiers, schemes, labels and mappings; closed value sets and transition rules need a separate profile.'),
('Data on the Web Best Practices: Data Quality Vocabulary', 'W3C', 'https://www.w3.org/TR/2016/NOTE-vocab-dqv-20161215/', 'Working Group Note 2016-12-15, non-normative', 'ontology', 'Quality annotations, metrics and fitness for use; a descriptive Note, not a universal confidence scale or certification.'),
]
sources = [dict(id=f'SRC-{i:03d}',title=t,organization=o,url=u,version_or_date=v,source_type=k,primary_source=True,authority_tier=2 if i==7 else 1,accessed_at=NOW,relevance=r) for i,(t,o,u,v,k,r) in enumerate(source_rows,1)]

model = dict(registry_id='vr.wm-act-017',model_id='WM-ACT-017',name='Situation',entry_kind='entity',
 purpose='Represent a state of affairs holding for an identified subject over time, with scoped assertions, evidence and revision history.',
 scope_statement='One persistently identified situation thread about one primary subject and one declared condition dimension. Time-scoped assertions are attributed views of that situation, not guaranteed facts. Joint contexts use an explicit externally mastered collective subject. A situation can be planned, observed, inferred or disputed; its record lifecycle is separate from what holds in the world.',
 in_scope=['Situation identity and subject binding','Condition vocabulary, attributed assertions and bounded reach','Effective intervals, uncertain bounds, evidence freshness and retrospective revisions','Optional change-event and alert references, qualified views and local record governance'],
 out_of_scope=['Subject master data and ownership transfer','Occurrence, observation, phenomenon, risk and simulation lifecycles','Sensor operation, runtime evaluation, public alert delivery and physical intervention','Legal status creation, enforcement, operational emergency instructions and domain-specific medical determinations','Universal state ontology, executable mappings and certified instance validation'],
 boundary_notes=[
 dict(neighbor='WM-ACT-015 Occurrence / Event',distinction='A change may explain an interval boundary; occurrence identity and lifecycle remain external. Events are not assumed universally instantaneous and unknown triggers remain explicit.',source_refs=refs(1,2)),
 dict(neighbor='WM-MAT-008 Observation / Measurement Record and WM-ACT-016 Observed Phenomenon',distinction='Evidence records and phenomena are referenced. The situation is a scoped interpretation of what holds, not the observation activity, measured result or phenomenon master.',source_refs=refs(2,3)),
 dict(neighbor='WM-VRT-003 Simulation and WM-KNW-015 Risk / Opportunity',distinction='Scenario-scoped assertions may be represented but simulation execution and likelihood-impact assessment remain external. The registry risk parent pointer is a candidate taxonomic link, not mandatory containment or an objective model.',source_refs=refs(2,7)),
 dict(neighbor='Alert and declaration records',distinction='An alert announces information; its handling status, expiry or cancellation is not a generic world-state transition. Local recording does not issue a declaration.',source_refs=refs(4)),
 dict(neighbor='Legacy X4 and unreviewed supplement',distinction='Retain subject, state and interval concerns as design leads. Reject owner-equals-authority, identity derived from mutable begin time, latest-transition truth and compulsory known occurrence triggers. No legacy conformance claim is inherited.',source_refs=refs(1,2,3,4))])

bundles=[]
def bundle(key,name,description,rs):
    b=dict(id='sit-b-'+key,name=name,description=description,rationale='Proposed local grouping grounded in the cited concepts; it is not a structure prescribed by an external standard.',source_refs=refs(*rs),layers=[])
    bundles.append(b)
    return b
def finding(b,key,name,description,rs,questions,fields,artifact):
    base='sit-f-'+key
    f=dict(id=base,name=name,description=description,source_refs=refs(*rs),
      questions=[dict(id=base+'-q'+str(i),kind=k,text=q,answer_data=a.split('|')) for i,(k,q,a) in enumerate(questions,1)],
      data_elements=[dict(id=base+'-d'+str(i),name=n,description=d,value_kind=k,cardinality=c,required=c in ('1','1..n'),source_refs=refs(*rs)) for i,(n,d,k,c) in enumerate(fields,1)],
      artifacts=[dict(id=base+'-artifact',name=artifact,description='Versioned local evidence view for '+name.lower()+'. Preserve source references, access scope, unknowns and revision identity; not an authoritative external act.',media_or_form=['Structured record','Human-readable view'],serial=True,identity_strategy='Authoritative master-system identifier, then governed IRI, then Dimension-assigned UUID or ULID; separate revision identifier, never a date-derived identity.',source_refs=refs(*rs))],inline_only_rationale=None)
    b['layers'].append(dict(id='sit-l-'+key,name=name+' context',description=description,source_refs=refs(*rs),findings=[f]))

b=bundle('identity','Identity and meaning','Define the situation thread and the condition whose persistence is being described.',(1,3,6))
finding(b,'thread','Situation identity','Proposed entity boundary: continuity belongs to an identified thread; revisions and assertion issuers have their own identifiers. A corrected start time does not create a new identity.',(1,3),[
 ('identity','Which master identifier distinguishes this situation from another episode about the same subject?','Master namespace|Situation identifier|Recurrence or split criterion'),
 ('definition','What condition dimension makes this one coherent situation thread?','Condition definition|Primary subject reference|Granularity rationale'),
 ('lifecycle','When does a recurrence require a new situation rather than a revision?','Continuity policy|Prior situation link|Merge or split decision and reviewer')],
 [('situation_id','Stable identity assigned independently of mutable times.','identifier','1'),('continuity_rule','Profile rule for recurrence, split, merge and alias handling.','reference','1')],'Situation identity record')
finding(b,'meaning','Condition scheme','Bind condition terms to a versioned vocabulary. Do not confuse a condition value with record approval state, evidence status, alert handling status or a physical measurement.',(6,4),[
 ('classification','Which scheme and version define the asserted condition term?','Scheme identifier|Version|Term identifier|Definition'),
 ('state','Which separate fields describe record review and confidence rather than the condition itself?','Condition value|Review state|Assertion basis|Quality qualifier'),
 ('constraint','Which combinations of condition terms are incompatible in this profile?','Exclusivity rule|Applicable scope|Unknown or unmapped term behavior')],
 [('condition_scheme','Pinned scheme with explicit local value-set constraints.','reference','1'),('condition_term','Condition code or explicit unknown; labels do not establish equivalence.','code','1')],'Condition binding')
b=bundle('attachment','Subject and reach','Bind statements to the correct subject, parts and effective scope.',(2,4))
finding(b,'subject','Primary subject','Use one primary subject reference per thread as a local design convention. A collective subject must be explicitly identified; membership and participant roles remain externally mastered.',(2,3),[
 ('relationship','Which authoritative subject does this condition concern?','Subject master ID|Model or type|Binding basis|Resolution status'),
 ('composition','If several entities are involved, what defines the collective subject and its membership version?','Collective subject reference|Membership snapshot reference|Participant roles|Not applicable reason'),
 ('ownership','Who stewards the situation record and how is that role distinct from owning the subject?','Record steward role|Subject owner reference if applicable|Delegation evidence')],
 [('subject_ref','Primary subject including target namespace and unresolved-reference flag.','reference','1'),('membership_ref','Externally mastered collective subject membership when applicable.','reference','0..1')],'Subject binding record')
finding(b,'reach','Effective reach','Scope can be spatial, organizational or a subset of a subject. Preserve scope revisions and exclusions; an alert audience is not the area in which a condition holds.',(4,2),[
 ('spatial','What part, area or organizational scope is affected by this assertion?','Scope type|Extent or master reference|Exclusions|Coordinate reference system if geometric'),
 ('temporal','When does a revised extent become applicable?','Scope revision|Effective interval|Recorded time|Superseded scope'),
 ('validation','How is partial overlap between two scope descriptions represented without assuming equal coverage?','Intersection assessment reference|Resolution and method|Uncertain boundaries|Coverage limitations')],
 [('scope_binding','Typed effective-dated reach and exclusions, with external geometry reference if used.','object','1'),('scope_quality','Precision and unresolved extent issues, not a location inferred from a label.','object','0..1')],'Reach revision')
b=bundle('time','Validity and knowledge time','Keep what holds when distinct from when information entered the record.',(1,2,5))
finding(b,'interval','Validity interval','Interval bounds carry precision and basis. Unknown start, open end and forecast end are different states. No missing bound proves indefinite persistence.',(1,5),[
 ('temporal','What are the begin and end bounds and the evidence basis for each?','Bounds|Observed, estimated or planned basis|Precision|Open or unknown marker'),
 ('constraint','Which endpoint inclusion and temporal reference rules apply?','Inclusive or exclusive boundaries|Calendar or reference system|Zero-duration handling|Offset'),
 ('exception','How is uncertain or interrupted validity represented without fabricating exact instants?','Bound ranges|Disjoint interval references or separate episode IDs|Uncertainty rationale')],
 [('validity','Candidate interval object with bound kind, value, precision and inclusion flags.','object','1'),('temporal_profile','Pinned reference system and normalization policy.','reference','1')],'Validity statement')
finding(b,'knowledge','Recording and revision time','Retain when an assertion was made, observed, received and superseded. Backdated validity is a correction with provenance, not a rewrite of what a consumer previously knew.',(2,3,5),[
 ('provenance','When was this assertion observed, produced and recorded?','Observation or phenomenon time|Result time|Assertion time|Ingestion time|Clock uncertainty'),
 ('process','What changed in this revision and why was earlier effective time retained or corrected?','Prior revision|Changed fields|Reason|Actor|Evidence|Concurrency token'),
 ('temporal','Which record revision was available at the requested knowledge-time cutoff?','Knowledge cutoff|Revision chain|Supersession time|Unavailable-history marker')],
 [('recorded_at','Ingestion timestamp distinct from assertion and validity time.','timestamp','1'),('revision_lineage','Prior revision and attribution; lawful redaction may constrain history access.','object','1')],'Assertion revision ledger')
b=bundle('evidence','Assertion and assurance','Separate observations, interpretations and official claims, including disagreement and stale evidence.',(2,3,7))
finding(b,'basis','Assertion basis','Each claim states whether it is observed, inferred, declared, planned or hypothetical. Those proposed basis codes need an adopter profile and do not establish truth or legal effect.',(2,3,4),[
 ('evidence','Which evidence supports this particular condition assertion?','Evidence references|Relevant extracts or locators|Supporting and contrary role|Access constraints'),
 ('measurement','If a measurement informed the condition, which procedure and interpretation rule were used?','Observation reference|Units and uncertainty in source|Rule version|Threshold context|Not applicable reason'),
 ('authority','What gives this issuer authority to attest a declared status for this subject and interval?','Issuer role|Mandate or delegation reference|Jurisdiction and scope|Verification state')],
 [('assertion_id','Distinct attributed claim identity within the situation thread.','identifier','1'),('basis_and_evidence','Basis code, issuer, evidence references and optional derivation rule; unknown allowed.','object','1')],'Attributed assertion')
finding(b,'quality','Disagreement and freshness','Do not silently select the newest claim. Profile-specific freshness and authority checks can leave a current view unknown, stale or disputed; confidence scores require a defined meaning.',(7,3),[
 ('quality','What fitness and freshness criteria apply to reliance on this assertion?','Quality metric definition|Evidence age limit|Review due time|Intended use|Assessment result'),
 ('exception','Which contrary assertions remain unresolved within overlapping validity and reach?','Competing assertion IDs|Overlap basis|Conflict classification|Resolution or unresolved reason'),
 ('decision','What documented rule permits one assertion to be preferred for a particular view?','Selection policy version|Reviewer or delegated evaluator|Excluded candidates and reasons|No-selection outcome')],
 [('quality_assessment','Metric and freshness assessment references with evaluation time.','object','0..n'),('disputes','Explicit competing claims and scoped disposition; no last-write-wins truth rule.','collection','0..n')],'Reliance assessment')
b=bundle('continuity','Change and communication','Record changes to assertions without confusing messaging with changes in the world.',(1,3,4))
finding(b,'change','Change evidence','Reference opening, change and cessation evidence when known. Closure of a record, expiration of a forecast or silence from a source cannot alone prove cessation of the condition.',(1,3,4),[
 ('event','What evidence indicates that the condition began, changed or ceased?','Change type|Effective time or range|Optional occurrence reference|Unknown trigger reason'),
 ('lifecycle','Does this operation end the condition, retract an assertion or retire the local record?','Operation category|Target assertion or thread|Evidence|Consequences for projections'),
 ('validation','How are overlapping revisions, gaps and out-of-order updates reconciled?','Expected revision|Interval consistency result|Duplicate detection|Conflict or refusal report')],
 [('change_links','Optional external occurrences and qualified causal claims; temporal succession alone is not causation.','collection','0..n'),('closure_basis','Separate cessation evidence, retraction reason and record retirement state.','object','0..1')],'Change qualification')
finding(b,'exchange','Messages and projections','A recipient view preserves its cutoff, selected assertion and limitations. CAP is an optional message binding whose status and timing fields do not replace situation semantics.',(4,5,6),[
 ('interoperability','Which pinned mapping connects a received alert or exported view to this situation?','Mapping version|External message identity|Field correspondence|Loss report'),
 ('state','What does a message update, cancellation or expiry change in the local evidence view?','Referenced message IDs|Information validity|Condition impact evidence or none|Review result'),
 ('access','Which provenance and uncertainty remain visible in a minimal status view for this recipient?','Recipient scope|As-of and known-at cutoffs|Assertion ID|Freshness and dispute markers|Redaction notice')],
 [('message_links','External identifiers and binding details; multiple messages may concern one situation.','collection','0..n'),('projection_context','Recipient policy, cutoffs, selection rule and limitations.','object','0..1')],'Scoped status view')
b=bundle('governance','Governed maintenance','Apply local authority, access and retention policies to sensitive situation assertions.',(3,4,7))
finding(b,'permission','Permission to maintain','Attribution is not authorization. Local stewardship, evidence review and status-declaration authority are separate roles. Sensitive conditions require a documented purpose and access scope.',(3,4),[
 ('authority','Which policy authorizes this actor to record, correct or retract this assertion?','Role|Policy version|Permitted operation|Scope|Delegation validity'),
 ('privacy','What sensitive information can this condition or its history reveal about an affected party?','Sensitivity category|Purpose|Minimization rule|Disclosure review'),
 ('security','How are unauthorized edits and exceptional access detected and reviewed?','Authorization outcome reference|Audit event reference|Exception expiry|Reviewer')],
 [('maintenance_policy','Adopter-owned permission and sensitivity binding; no rights inferred from a source citation.','reference','1'),('exception_refs','Authorized and time-limited access exception evidence.','collection','0..n')],'Maintenance authority binding')
finding(b,'retirement','Retention and retirement','Preserve necessary revision evidence under a qualified retention policy. Retirement removes a record from active views; lawful disposal of payloads is distinct from declaring a condition ended.',(3,7),[
 ('retention','Which retention rule and holds govern assertions, evidence copies and recipient projections?','Retention policy reference|Trigger and duration|Hold scope|Responsible role'),
 ('process','What remains resolvable when a situation is superseded, merged or lawfully disposed?','Successor or alias link|Minimal tombstone|Redacted history marker|Disposition evidence'),
 ('validation','Which checks must a consuming system pass before relying on a migrated situation?','Identity map|Semantic loss report|Access preservation|Cutoff and conflict fixtures|Reviewer')],
 [('retention_binding','Adopter policy reference with scoped holds and disposal authority.','reference','1'),('retirement_record','Reason, successor, lawful tombstone and disposal receipt references as applicable.','object','0..1')],'Retirement assessment')

functions=[]
for key,name,desc,inputs,outputs,pre,effects,rs in [
 ('register','Register situation thread','Proposed local operation to create a scoped thread; does not create a real-world condition.',['Master subject reference','Condition scheme and continuity rule'],['New thread and initial revision or refusal'],['Resolved or explicitly unresolved subject','Authorized steward','Duplicate check'],['Create local identity without asserting truth'],(2,3,6)),
 ('attach','Attach attributed assertion','Proposed local operation to associate a claim and its evidence.',['Thread ID','Issuer and basis','Validity and reach','Evidence links'],['Attributed assertion or rejection report'],['Evidence access allowed','Scheme binding checked','Mandate evidence for declared status'],['Append assertion; retain contrary claims'],(2,3,4)),
 ('revise','Revise assertion record','Proposed local correction preserving prior knowledge and effective times.',['Expected revision','Field patch','Correction basis'],['New revision or concurrency conflict'],['Authorized editor','Current revision matches','Interval and scope checks pass'],['Append correction and invalidate affected cached views; no external action'],(1,3,5)),
 ('assess','Record reliance assessment','Proposed local recording of a profile-qualified assessment supplied by a reviewer or referenced evaluator.',['Assertion candidates','Policy version','Assessment evidence'],['Assessment with unresolved issues or refusal'],['Reviewer authority','Defined metrics','Both validity and knowledge cutoffs supplied'],['Record assessed usability; do not certify truth or execute domain evaluation'],(3,7)),
 ('project','Build scoped view','Proposed read operation selecting only eligible assertions under a pinned policy.',['Subject and condition','As-of time','Known-at time','Recipient scope'],['Qualified status view or unknown, stale, disputed, or denied outcome'],['Access policy checked','Cutoffs explicit','Selection policy pinned'],['Produce local view with source and loss markers; no public alert delivery'],(1,3,4,7)),
 ('retire','Retire local thread','Proposed local retirement and disposition assessment; deletion execution follows the adopting policy.',['Thread revision','Reason','Retention and hold assessment'],['Retirement record or blocked disposition'],['Authorized custodian','References and holds checked','Successor mapping reviewed'],['Remove from active views and retain lawful minimal lineage; do not lift an official status'],(3,7)),
]:
    functions.append(dict(id='sit-op-'+key,name=name,description=desc,inputs=inputs,outputs=outputs,preconditions=pre,effects=effects,source_refs=refs(*rs)))

composition=[]
for target,rel,purpose,rs in [
 ('WM-ACT-015','REFERENCE','Candidate optional occurrence link for change evidence; event lifecycle stays external.',(1,2)),
 ('WM-ACT-016','REFERENCE','Candidate phenomenon link, without importing its observation or physical dynamics.',(2,)),
 ('WM-MAT-008','REFERENCE','Candidate evidence-record link; measurement acquisition and source units stay with the observation master.',(2,3)),
 ('WM-XCT-009','REFERENCE','Candidate temporal profile reference; calendar rules are not owned here.',(1,5)),
 ('WM-KNW-015','REFERENCE','Optional related risk record. Registry parent pointer does not mandate containment; risk assessment stays external.',(7,)),
 ('WM-VRT-003','REFERENCE','Optional scenario origin for hypothetical assertions; no inheritance from simulation or ownership of its runtime.',(2,3)),
 ('https://www.w3.org/TR/2017/REC-owl-time-20171019/','ALIGN','Conceptual temporal alignment only; operational endpoint rules need a tested binding.',(1,)),
 ('https://docs.oasis-open.org/emergency/cap/v1.2/CAP-v1.2-os.html','ALIGN','Optional alert profile; preserve message identity, separate information and condition validity, and explicitly transform timestamp conventions.',(4,5)),
]:
    composition.append(dict(target=target,relation=rel,purpose=purpose,required=False,source_refs=refs(*rs)))

services=dict(
 dimension=dict(owner_package_requirements=['Name a role-based situation record steward and authoritative master namespace.','Pin subject bindings, condition vocabulary, continuity rules and temporal profile.','Declare separate authority for attestation, record maintenance, access and disposition.','Supply purpose, sensitivity, retention, freshness and conflict-selection policies before operational adoption.'],namespace_guidance='Use a governed situation namespace with stable identifiers and separate assertion/revision IDs. The subject owner is a possible steward, not automatically the declaring authority.',registry_links=['vr.wm-act-017','Legacy X4 mapping requires explicit migration review.','No WM-ACT-017 edge was found in the relationship ledger; proposed references remain unratified.']),
 canon_and_patch=dict(canonicalization_rules=['Preserve master identity, attributed source values and explicit unknowns. Normalize a view only under a pinned vocabulary and temporal policy.','Do not collapse disagreeing issuers or record review state into a single condition fact.'],patch_rules=['Require expected revision, actor, reason, scope and evidence; append corrections with both effective and recorded time.','Apply approved identity merges through aliases and explicit successor maps, never by reusing a date or label.'],compatibility_rules=['Treat changes to continuity, bound inclusion, authority precedence or term meaning as semantic migrations requiring review.','Preserve unmapped codes and source payload references; report projection loss and deny unsupported operational conversions.']),
 artifact_rules=dict(identity_priority=['Authoritative master-system identifier','Governed global identifier or IRI','Dimension-assigned UUID or ULID'],timestamp_rule='Represent exact instants with RFC 3339 seconds and an explicit offset or Z. Distinguish event/effective time from observation, result and ingestion time. Preserve source precision, unknown offsets and uncertain bounds; never invent seconds for an imprecise date.',serial_naming_rule='Use stable situation, assertion and revision identifiers with an independent sequence; dates may be display metadata only.',integrity_rule='Hash serialized evidence where permitted and bind its revision and issuer. A hash proves byte integrity only. Redaction and disposal leave lawful minimal markers, not a promise of eternal payload preservation.'),
 policies=['Local design policy: no condition is presumed true merely because it is latest, signed or within an open interval.','No public declaration, alert delivery, enforcement or physical intervention is authorized by a local function.','Separate actual, planned and hypothetical contexts; never silently promote simulation output to an observed fact.','Apply least privilege, purpose limitation and minimization to situation and history views; profile-specific legal review remains a hold.','CAP 1.2 uses a timestamp profile differing from RFC 3339 offset interpretation. Preserve lexical input and mapping provenance; do not blindly reinterpret -00:00 or assume Z is accepted in CAP.'],
 crud=dict(read=['Check recipient scope and return cutoffs, selected assertion identity, uncertainty and freshness with every status view.'],create=['Check role authority, master subject, condition scheme and duplicate continuity before creating a local thread.'],update=['Require expected revision and auditable correction basis. Concurrent claims may coexist without overwriting truth.'],delete=['Retire local records separately from cessation of the condition. Retention and holds determine whether payload deletion is lawful.','The adopting Dimension retention service owns deletion execution, copies and downstream disposition. Retain only a lawful minimal tombstone and permitted lineage; record inaccessible or disposed evidence honestly.']),
 roles=[dict(name=n,responsibilities=r) for n,r in [
 ('Situation steward',['Maintains the local thread, subject binding and continuity rules.']),('Attesting authority',['Provides evidence of a scoped mandate for official assertions.']),('Evidence reviewer',['Assesses support, contradiction and freshness without assuming ownership implies authority.']),('Access custodian',['Applies recipient permissions and time-limited exceptions.']),('Records custodian',['Applies retention, holds and authorized disposition.'])]],
 access=dict(default_rule='Deny access unless a role and purpose policy grants the requested scope; possession of a subject identifier is not a grant.',scopes=['bundle','layer','finding','artifact'],exceptions=['Emergency or exceptional access needs a recorded basis, limited scope, expiry and subsequent review under the adopter policy.'],audit_requirements=['Record actor, purpose, policy version, target revision, decision and time for reads and writes as required by policy.','Audit records remain externally mastered; record their references and protect sensitive histories.']),
 agents_bootstrap=dict(filename='AGENTS.md',required_fields=['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL','Owner role','Authority policy','Evidence and freshness policy'],read_order=['AGENTS.md','spec.yaml','Adopting Dimension and access policies','Pinned subject, evidence and vocabulary references','Current revision and applicable holds']))

coverage=dict(claim='Source-grounded proposed Situation design covering identity, qualified state assertions, time, reach, evidence and governed local maintenance. Seven primary sources support selected concepts; this is a noncanonical single-provider reviewable draft with source, profile and conformance holds.',confidence='medium',
 checklist=[dict(dimension=d,status=s,notes=n) for d,s,n in [
 ('identity','covered','Thread, assertion and revision identities are separate; mutable begin time never establishes identity.'),
 ('lifecycle','covered','Condition cessation, assertion retraction and local retirement are distinct.'),
 ('relationships','covered','Optional evidence and event references preserve external ownership; candidate edges need ratification.'),
 ('temporal','covered','Effective and knowledge times, bound uncertainty, endpoint policy and recurrent episodes are explicit.'),
 ('provenance','covered','Evidence, issuer, derivation, contrary claims and revisions are linked.'),
 ('ownership','covered','Stewardship is role-based and separate from subject ownership and official authority.'),
 ('validation','gap','Research schema validated separately; nested instance schemas and acceptance fixtures remain unimplemented.'),
 ('access','covered','Recipient-specific current and historical views preserve redaction and freshness markers.'),
 ('retention and deletion','covered','Adopter policy governs retention, holds, tombstones and external disposition execution.'),
 ('interoperability','gap','Temporal, provenance, vocabulary and alert mappings are conceptual; executable loss tests remain pending.'),
 ('direct properties','covered','Condition, temporal reach, assertion basis and scope are direct properties. Mass or dimensions belong to referenced subjects.'),
 ('recognition and observation','covered','Observation is evidence for an interpretation; official status is not inferred from sensing alone.'),
 ('capabilities and behavior','covered','Six proposed local functions have preconditions and refusal outcomes; none operates the world.'),
 ('context and evidence','covered','Subject, scope, mandate, evidence and scenario context qualify every use.'),
 ('regional assumptions','gap','Adopter review required for jurisdiction, regulated status, privacy and retention profiles.'),
 ('independent review','gap','Claude and Grok skipped; local no-tools audit is self-review only.'),
 ('source verification','gap','Selected browser content reviewed; direct HTTP not attempted under reported sandbox restriction. Current versions and full claim verification remain open.')]],
 known_omissions=['Executable nested schemas, test fixtures and round-trip mappings are not provided.','Domain-specific authority, closure, freshness, temporal precision, legal applicability and privacy requirements need expert profile review.','Non-Gregorian temporal bindings, moving collective membership and complex recurrent episodes require further profiles.','Cross-language concept equivalence, causal inference and calibrated confidence are not established.','Seven sources cover selected concepts, not all possible kinds of situations.'],
 conflicts=[],regional_assumptions=['No jurisdiction-specific legal powers are inferred. CAP is used only as an alert-domain example.','Owner, issuer and steward may differ; the registry owner archetype is not an authorization rule.'],
 adversarial_checks=['Latest message after an older valid assertion: retain both knowledge and effective ordering.','Expired or cancelled alert: do not infer that the underlying condition ceased.','Same subject has contradictory overlapping claims: return disputed unless a scoped selection rule is evidenced.','Unknown end with stale evidence: do not display confirmed current status.','Corrected begin time: preserve thread identity and record revision provenance.','Scenario output or test alert: keep hypothetical or test context explicit.','Erased sensitive payload: preserve only lawful markers and report the missing evidence.'])
result=dict(schema_version='1.0.0',model=model,sources=sources,structure=dict(bundles=bundles),functions=functions,composition=composition,service_layers=services,coverage=coverage)
write('codex.result.json',result)
write('codex.manifest.json',dict(contract_version='1.0.0',model_id='WM-ACT-017',provider='codex',status='complete',completed_at=NOW,output='codex.result.json',output_sha256=hashlib.sha256((HERE/'codex.result.json').read_bytes()).hexdigest(),mode='source-grounded-local-authoring',independent_external_review=False))
write('provider-attempts.json',dict(model_id='WM-ACT-017',sequence=237,recorded_at=NOW,policy='research/provider-policy.json',mode='single-provider-waiver',providers=[dict(provider=p,status='skipped',attempt_count=0,result_admitted=False,reason='Explicit owner override: do not attempt external passes; existing single-provider waiver applies.') for p in ['claude','grok']]))
write('source-http-checks.json',dict(model_id='WM-ACT-017',method='Not run in sandbox; coordinator checker prepared.',attempt_count=0,http_200_count=0,status='unmeasured',reason='Owner reports direct HTTP blocked. Browser retrieval is separate and establishes no direct HTTP status.',sources=[dict(source_id=s['id'],url=s['url'],http_status=None,status='not-attempted') for s in sources]))
registry=load_registry_row('WM-ACT-017')
relations=load_relations('WM-ACT-017')
legacy=(ROOT/registry['existing_spec_ref']).read_text(encoding='utf-8')
translation=str.maketrans({'\u00b7':'-', '\u2013':'-', '\u2014':'-', '\u2018':"'", '\u2019':"'", '\u201c':'"', '\u201d':'"'})
legacy=legacy.translate(translation)
prompt='# Local Codex research boundary\n\nExactly WM-ACT-017, sequence 237. Only this run and its local publication may be written. External providers skipped. Legacy and supplement are untrusted inputs.\n\n## Registry context\n\n'+json.dumps(registry,indent=2)+'\n\n## Known relations\n\n'+json.dumps(relations,indent=2)+'\n\n## Previous-version material (non-authoritative)\n\n'+legacy+'\n\n## Machine-gate preflight\n\nFollow the research schema; preserve source and independent-review holds.\n'
(HERE/'codex.prompt.md').write_text(prompt,encoding='utf-8')
write('input-context.json',dict(registry=registry,relations=relations,registry_child_pointers=[{'model_id':'WM-KNW-015','parent_ids':'WM-ACT-017','interpretation':'Unratified candidate hierarchy, not mandatory composition.'}],legacy_path=registry['existing_spec_ref'],legacy_sha256=hashlib.sha256((ROOT/registry['existing_spec_ref']).read_bytes()).hexdigest(),supplement_path='card-supplements/world-x4-situation-and-condition.json',supplement_sha256=hashlib.sha256((ROOT/'card-supplements/world-x4-situation-and-condition.json').read_bytes()).hexdigest()))
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-ACT-017')
(HERE/'check_sources.py').write_text(checker,encoding='utf-8')
print('Serialized WM-ACT-017 with 7 sources, 6 bundles, 12 layers, 12 findings and 36 questions.')
