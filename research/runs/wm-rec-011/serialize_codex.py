"""Serialize the source-grounded WM-REC-011 proposal; no provider or network calls."""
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

source_defs = [
    ('Core Public Service Vocabulary Application Profile', 'European Commission SEMIC', 'https://semiceu.github.io/CPSV-AP/releases/3.2.0/', '3.2.0, 2024-05-06', 'schema', 'Evidence, Evidence Type and Requirement distinguish an individual resource from a type and its intended evidential use. Public-service vocabulary alignment is not proof of requirement satisfaction.'),
    ('PROV-O: The PROV Ontology', 'World Wide Web Consortium', 'https://www.w3.org/TR/prov-o/', 'Recommendation 2013-04-30', 'ontology', 'Sections 3.1-3.3: entity, activity, agent, derivation, revision and qualified attribution. Used for attribution and lineage, without treating provenance as factual truth.'),
    ('PREMIS Data Dictionary for Preservation Metadata', 'Library of Congress', 'https://www.loc.gov/standards/premis/v3/premis-3-0-final.pdf', 'Version 3.0, June 2015', 'standard', 'Object, Event, Agent and Rights; objectIdentifier, fixity, event outcome, rights basis and restrictions. Preservation metadata concepts inform candidate fields, not a conformance claim.'),
    ('Digital Evidence Preservation: Considerations for Evidence Handlers', 'National Institute of Standards and Technology', 'https://nvlpubs.nist.gov/nistpubs/ir/2022/NIST.IR.8387.pdf', 'NIST IR 8387, September 2022', 'public-authority', 'Digital evidence preservation, transfer records, integrity comparisons, security and retention. Technical preservation guidance is not an admission ruling or universal retention schedule.'),
    ('Web Annotation Data Model', 'World Wide Web Consortium', 'https://www.w3.org/TR/annotation-model/', 'Recommendation 2017-02-23', 'standard', 'Body, target, selector and state support a precise reference to a record segment. Position selectors can break when content changes; quoted text may itself disclose protected material.'),
    ('Federal Rules of Evidence', 'United States Courts', 'https://www.uscourts.gov/sites/default/files/2025-02/federal-rules-of-evidence-dec-1-2024_0.pdf', 'Rules amended to 2024-12-01, printed 2025; current applicability not certified', 'legislation', 'Selected Rules 104, 105, 401-403, 901 and 1101 provide a US federal example of separate relevance, authentication, admission, limited use and scope. No universal legal rule or automated ruling is derived.'),
    ('General Data Protection Regulation', 'European Union', 'https://eur-lex.europa.eu/eli/reg/2016/679', 'Regulation (EU) 2016/679; selected official indexed Articles 5, 17 and 18 accessed 2026-10-06; full retrieval challenged', 'legislation', 'Regional example of minimization, storage limitation, erasure exceptions and processing restrictions. Official search excerpts only; full text, current consolidation and applicability remain unverified.'),
    ('The BagIt File Packaging Format (V1.0)', 'Internet Engineering Task Force', 'https://www.rfc-editor.org/rfc/rfc8493.html', 'RFC 8493, October 2018', 'standard', 'Sections 2-3 distinguish package membership, payload manifests, completeness and checksum validation. A valid transfer package does not establish the credibility or admissibility of its contents.'),
    ('Date and Time on the Internet: Timestamps', 'Internet Engineering Task Force', 'https://www.rfc-editor.org/rfc/rfc3339.html', 'RFC 3339, July 2002, section 5.6', 'standard', 'Timestamp syntax with seconds and UTC offset. Local design separately preserves event, observation, receipt and ingestion time, uncertain precision and date-only values.'),
]
sources = [dict(id=f'SRC-{i:03d}', title=s[0], organization=s[1], url=s[2], version_or_date=s[3], source_type=s[4], primary_source=True, authority_tier=1, accessed_at=NOW, relevance=s[5]) for i,s in enumerate(source_defs,1)]

model = dict(registry_id='vr.wm-rec-011', model_id='WM-REC-011', name='Evidence / Supporting Record', entry_kind='entity',
    purpose='Describe a persistently identified supporting record, its contextual evidential uses, provenance, integrity observations and qualified assessment references.',
    scope_statement='One managed evidential record descriptor with its own master identity, linked to a source record or representation and one or more explicit use contexts. It can persist before submission and across disputed or withdrawn uses. The entity owns its local metadata and references, not the underlying record master, a claim, a case, an exhibit, a legal ruling or a custody system.',
    in_scope=['Evidence-specific identity, descriptive properties and precise source representation references', 'Contextual supporting, contradicting or qualifying uses, submission records and source-qualified assessments', 'Provenance and preservation observations, derivative links, access constraints and local stewardship'],
    out_of_scope=['Authoring or changing the source record, claim, case, physical object, decision, credential or general audit master', 'Determining truth, assigning universal confidence scores, adjudicating admissibility or issuing legal decisions', 'Physical acquisition, forensic extraction, custody execution, disclosure delivery, deletion of external masters and specialist operational procedures'],
    boundary_notes=[
        dict(neighbor='WM-REC-001 Document / Record', distinction='Registry parent is a candidate conceptual specialization. Reference the existing record master and its revisions; this descriptor adds evidential use context without cloning the general record lifecycle.', source_refs=refs(1,2,3)),
        dict(neighbor='WM-KNW-008 Evidence / Citation', distinction='A knowledge citation or support relation can point here. This root is a managed record descriptor with integrity and stewardship context, not the truth claim or the citation relation alone.', source_refs=refs(1,2,5)),
        dict(neighbor='WM-XCT-028 Evidence / Rationale', distinction='Cross-cutting rationale can reference the descriptor; reasoning and argument evaluation remain external.', source_refs=refs(1,2)),
        dict(neighbor='WM-POL-020 Evidence Item / Exhibit', distinction='Proceeding-specific exhibit identity and physical item custody remain external. A case annex number is a qualified alias, never a universal identity rule for supporting records.', source_refs=refs(4,6)),
        dict(neighbor='WM-REC-010 Decision / Approval Record', distinction='Admission, exclusion and limited-use rulings are referenced with authority and scope. This record stores their asserted result without issuing or owning the decision.', source_refs=refs(6)),
        dict(neighbor='WM-MED-008 Content Provenance Credential', distinction='An optional credential and its verification report remain separate masters. Credential presence is neither a truth guarantee nor universal admissibility.', source_refs=refs(2,3,6)),
    ])

# All questions and groupings below are authored model proposals, not source quotations.
# Each tuple defines a distinct context finding and three explicit answer groups.
layer_defs = [
 ('identity','Record identity and recognition','Persistent descriptor and source binding',
  'Keep the evidential descriptor ID, source record ID, representation revision and case-specific aliases distinct. Matching bytes or names alone cannot merge contextual records.',refs(1,2,3),
  [('identity','Which master namespace and identifier distinguish this descriptor from the underlying record and any exhibit alias?','identity','namespace, descriptor_id, source_record_ref, exhibit_aliases, reconciliation_state'),
   ('composition','Which exact source representation or bounded collection does this descriptor identify?','source','record_ref, revision, representation_id, component_manifest_ref, unresolved_reason'),
   ('validation','What evidence justifies recognizing two incoming references as this same descriptor?','recognition','candidate_refs, matching_basis, reviewer, ambiguity, merge_decision_ref')],
  'Descriptor identity register'),
 ('role','Evidential role and use context','Qualified support and counterevidence links',
  'Record each offered use against a particular claim, requirement or matter, including contradicting, qualifying and unresolved roles. Intended support is not proof that a requirement is met.',refs(1,5,6),
  [('relationship','For which claim, requirement or matter is this record offered, and in which evidential role?','use','use_id, target_ref, target_revision, role, proponent, purpose'),
   ('classification','Which evidence type and scope limitations are asserted for this use?','type','type_ref, scheme_version, jurisdiction_or_domain, period, limitations'),
   ('evidence','Which part of the record supports or challenges the assertion and what context must accompany it?','locator','representation_ref, selector, surrounding_context_ref, interpretation, contrary_material_refs')],
  'Evidential use register'),
 ('origin','Origin and acquisition context','Attribution and recorded provenance',
  'Attribute asserted creation and acquisition to identified actors and activities. Preserve gaps and derived-source status; a known submitter need not be the creator or rights holder.',refs(2,4,9),
  [('provenance','Who or what is asserted to have created the source representation and on what evidence?','origin','creator_ref, system_ref, generation_activity_ref, source_of_assertion, uncertainty'),
   ('temporal','How do creation, acquisition, receipt and local ingestion times differ?','times','event_times, recorded_times, offsets, precision, clock_basis, date_only_values'),
   ('authority','What authority and acquisition limitations accompany the received record?','acquisition','actor_ref, mandate_ref, acquisition_method_label, source_ref, restrictions, unknowns')],
  'Origin and acquisition assertion register'),
 ('derivation','Representations and transformations','Original claims and derivative lineage',
  'An original, copy, extract, translation, redaction or machine-produced representation needs an explicit relationship and qualification. A transformation creates a separately identified derivative; completeness and certification cannot be inferred from format.',refs(2,3,5),
  [('classification','Is the referenced representation claimed to be an original, copy, extract or derived form, and who supports that claim?','form','form_code, claimed_status, attestor_ref, attestation_ref, unresolved_status'),
   ('process','Which transformations connect this representation to its antecedents?','lineage','input_refs, output_ref, activity_ref, tool_or_method_version, operator_ref, lost_information'),
   ('quality','What limitations affect the interpretation of a transcription, translation, redaction or generated representation?','limitations','quality_review_ref, language, omissions, machine_assistance, uncertainty, source_segment_ref')],
  'Representation and derivation map'),
 ('integrity','Integrity observations','Fixity and authentication evidence',
  'Compare a specified byte sequence to an identified baseline using a recorded algorithm and observation. Fixity, signature verification, authenticity, factual correctness and legal acceptance remain separate statuses.',refs(3,4,6),
  [('measurement','Which bytes, algorithm and baseline define the reported digest comparison?','fixity','representation_ref, byte_scope, algorithm, baseline_digest, observed_digest, baseline_time, check_time'),
   ('validation','What verification method, trust inputs and result support an asserted signature or authenticity status?','verification','report_ref, verifier_ref, method_version, trust_policy_ref, checked_at, result, limits'),
   ('exception','How is a mismatch, missing baseline or unsupported algorithm recorded without erasing the prior observation?','anomaly','anomaly_id, prior_observation_ref, new_observation_ref, disposition_ref, status, unresolved_reason')],
  'Integrity observation register'),
 ('custody','Custody and availability references','Documented handoffs and gaps',
  'Index evidence of custody and storage handoffs without operating the custody service. Receipt assertions and storage availability can be uncertain; a chronological list alone is not proof of continuous custody.',refs(3,4,9),
  [('event','Which referenced transfer or receipt events establish the known custody sequence?','handoffs','event_refs, sender_ref, recipient_ref, sent_at, received_at, acknowledgements'),
   ('spatial','Where is the authoritative representation held and what authorized retrieval path is recorded?','location','repository_ref, logical_locator, physical_container_ref_if_needed, access_profile_ref, observed_at'),
   ('exception','Which custody intervals or availability assertions remain unconfirmed or disputed?','gaps','interval, missing_event_refs, conflicting_assertions, unavailable_reason, followup_owner_ref')],
  'Custody and availability evidence index'),
 ('submission','Submission and context lifecycle','Offered uses and their status history',
  'Manage a separate status per evidential use. Prepared, submitted, received, withdrawn and superseded assertions do not imply admission, deletion of the source or the same status in every matter.',refs(1,2,6),
  [('state','What is the recorded submission status for each distinct use context?','submission','use_id, status, recipient_ref, supporting_receipt_ref, asserted_by'),
   ('lifecycle','Which event and authority support a withdrawal, correction or supersession of this use?','transition','use_id, previous_status, new_status, event_ref, authority_ref, replacement_ref'),
   ('temporal','When did a submission event occur and when was its status recorded or contested?','status-times','use_id, event_time, recorded_time, effective_time_claim, dispute_time, precision')],
  'Submission status history'),
 ('assessment','Assessment and admission references','Context-specific evaluation assertions',
  'Separate relevance, reliability, authentication, admission and assessed weight. Record limited-purpose decisions and challenges. US federal rules are one scoped example, not a default rule for every record.',refs(1,6),
  [('requirement','Which forum or review profile and rule revision govern the proposed reliance on this record?','profile','use_id, forum_or_domain, rule_refs, effective_version, applicability_assessment_ref'),
   ('decision','Which authorized assessment or ruling records admission, exclusion or limited use?','decision','use_id, decision_ref, authority_ref, assessment_kind, outcome, permitted_purpose, limits'),
   ('quality','What contested reliability or weight assessments exist and which contrary material remains linked?','challenge','use_id, assessment_refs, assessor_refs, grounds, contrary_refs, unresolved_issues')],
  'Assessment and challenge index'),
 ('access','Access and permitted views','Recipient-specific use restrictions',
  'Apply purpose and recipient restrictions to content, metadata and selectors. Possession does not establish disclosure rights. Redacted derivatives have separate identities and may need independent review.',refs(3,6,7),
  [('access','Which recipient, purpose and record scope are authorized for this view?','grant','recipient_ref, purpose, scope, authority_ref, expiry, denied_fields'),
   ('privacy','What protected content or metadata requires minimization or a redacted derivative?','protection','classification, personal_data_categories, restriction_basis_ref, derivative_ref, residual_disclosure_risk'),
   ('exception','What evidenced exception permits restricted use and how is its scope constrained?','exception','basis_ref, decision_ref, authorized_actor, limited_scope, duration, review_requirement')],
  'Access and view control record'),
 ('stewardship','Ownership and responsibility','Custodian and authority separation',
  'Keep local descriptor stewardship, source record custody, rights interests and evaluation authority distinct. Delegation is specific to an operation and period; no named company is presumed to own the model.',refs(2,3,7),
  [('ownership','Who is accountable for this descriptor and who separately controls the source record?','responsibility','descriptor_steward_ref, source_custodian_ref, rights_holder_refs, responsibility_basis'),
   ('authority','Which delegation permits a local metadata change or assessment entry?','delegation','actor_ref, role, mandate_ref, operation_scope, validity_period, revocation_status'),
   ('security','Which audit references record access, correction and export actions without replicating protected payloads?','audit','audit_service_ref, event_refs, actor_ref, action, result, minimal_metadata_policy')],
  'Stewardship and delegation register'),
 ('retention','Retention and disposition','Qualified preservation and erasure obligations',
  'Bind local metadata, cached payloads and derivatives to applicable schedules and holds. Withdrawal does not imply erasure, and historical continuity is not a basis for perpetual personal-data storage.',refs(3,4,7),
  [('retention','Which schedule, trigger and hold govern each local representation and metadata category?','schedule','policy_ref, category, trigger, review_date, hold_refs, responsible_officer'),
   ('constraint','How are competing preservation, access restriction and erasure obligations resolved for the current context?','obligations','obligation_refs, applicability, conflict, resolution_ref, unresolved_status'),
   ('lifecycle','What authorized disposition event and minimal lawful tombstone will remain for a retired local item?','disposition','item_ref, authorization_ref, executing_service_ref, completed_event_ref, tombstone_fields, external_master_status')],
  'Retention and disposition plan'),
 ('exchange','Exchange and conformance limits','Qualified projections and acceptance',
  'Export authorized projections with identifiers, versions, provenance and declared losses. Package completeness and checksum validation do not validate the truth or admission status of the evidence.',refs(1,2,3,5,8),
  [('interoperability','Which pinned target schema and mapping express the intended exchange view?','mapping','target_schema, version, mapping_ref, field_map, unsupported_concepts, namespace_map'),
   ('composition','Which payloads and metadata form the authorized transfer package and which are omitted?','manifest','package_id, component_refs, revisions, digests, omitted_items, restriction_refs'),
   ('validation','Which checks and receiver acknowledgements distinguish package acceptance from evidential acceptance?','acceptance','validation_report_ref, completeness_result, checksum_result, receiver_receipt_ref, evidential_status, unresolved_losses')],
  'Exchange projection manifest'),
]

layers=[]
for key,name,fname,description,sr,questions,aname in layer_defs:
    qs=[]; elements=[]
    for i,(kind,text,group,fields) in enumerate(questions,1):
        qs.append(dict(id=f'q-{key}-{i}',text=text,kind=kind,answer_data=[f'{group}: {fields}', 'Distinguish unknown, not applicable and contradicted; retain assertion source and assessment time.']))
        elements.append(dict(id=f'data-{key}-{group}',name=f'{name}: {group}',description=f'Candidate field group: {fields}. Nested types, cardinalities and controlled values require a profile before instance validation.',value_kind='object',cardinality='0..n',required=False,source_refs=sr))
    artifact=dict(id=f'artifact-{key}',name=aname,description='Versioned local record of assertions or references for this finding. It does not replace the cited source, custody, decision or audit master.',media_or_form=['structured register','authorized document view'],serial=True,identity_strategy='Authoritative master-system namespace and identifier with revision first; otherwise a governed persistent IRI or local UUID. Use opaque descriptor key, artifact kind and revision; dates and case aliases alone are insufficient.',source_refs=sr)
    finding=dict(id=f'finding-{key}',name=fname,description=description,source_refs=sr,questions=qs,data_elements=elements,artifacts=[artifact],inline_only_rationale=None)
    layers.append(dict(id=f'layer-{key}',name=name,description=description,source_refs=sr,findings=[finding]))
bundle_defs=[
 ('identity','Identity and evidential use','Recognize the managed descriptor and qualify each use of the source.'),
 ('provenance','Origin and representation lineage','Describe attribution, source state and the derivation of representations.'),
 ('preservation','Integrity and custody observations','Separate observed preservation properties from authenticity and custody assertions.'),
 ('reliance','Submission and assessed reliance','Record contextual submission states and external evaluation decisions.'),
 ('governance','Access and accountable stewardship','Constrain disclosure and distinguish roles, rights and mandates.'),
 ('continuity','Disposition and exchange','Govern local retention and carry qualified meaning across projections.'),
]
bundles=[]
for i,(key,name,description) in enumerate(bundle_defs):
    pair=layers[2*i:2*i+2]
    bundles.append(dict(id=f'bundle-{key}',name=name,description=description,rationale='Authored concern grouping supported by the cited concepts; no source mandates this hierarchy.',source_refs=sorted({ref for layer in pair for ref in layer['source_refs']}),layers=pair))

function_defs=[
 ('resolve-descriptor','Resolve a qualified descriptor','Resolve exact namespace, descriptor and source revision; surface ambiguity instead of merging by filename or digest alone.',['namespace','descriptor reference','source revision'],['qualified reference or unresolved report'],['Read-only resolution; source master remains unchanged'],refs(1,2,3)),
 ('record-use','Record an evidential use','Append a contextual support, contradiction or qualification link from supplied evidence.',['descriptor reference','target and revision','role and locator','proponent and basis'],['use assertion revision or refusal'],['Append local context and provenance; do not decide the claim'],refs(1,5)),
 ('record-preservation-observation','Record a preservation observation','Store an existing fixity report or custody-event reference with method, scope and uncertainty. No forensic acquisition or cryptographic verifier is implemented.',['representation reference','external observation report','baseline or custody reference'],['observation reference or refusal'],['Append observed result; never infer truth, original status or admission'],refs(3,4)),
 ('record-assessment-reference','Record a scoped assessment','Link an authorized assessment, challenge or ruling to one use without producing a new legal determination.',['use identifier','assessment or ruling reference','authority and permitted purpose'],['assessment index revision or refusal'],['Record outcome and restrictions; preserve contrary assessments and separate other contexts'],refs(6)),
 ('prepare-authorized-projection','Prepare an exchange projection','Propose a permitted local export manifest with pinned mappings and explicit losses; no disclosure or external transmission is executed.',['recipient and purpose authorization','selected representation refs','mapping profile'],['local projection manifest or refusal'],['Record included and omitted references and checks; do not change receiver admission status'],refs(3,5,8)),
 ('propose-disposition','Propose local disposition','Report eligible local records and unresolved holds for a records officer; does not delete payloads or alter external source masters.',['local item references','retention policy','hold and erasure assessments'],['disposition proposal or blocked report'],['Record review basis; execution belongs to the authorized records service'],refs(3,4,7)),
]
functions=[]
for key,name,description,inputs,outputs,effects,sr in function_defs:
    functions.append(dict(id=f'function-{key}',name=name,description='Proposed local operation, not implemented. '+description,inputs=inputs+['authorized actor and purpose','expected local revision for mutation'],outputs=outputs,preconditions=['Resolve recipient access, operation authority and referenced versions before use; deny unauthorized access.','Require traceable source assertions; preserve missing or disputed evidence explicitly. Refuse stale local revisions.'],effects=effects,source_refs=sr))

composition=[dict(target=target,relation=rel,purpose=purpose,required=False,source_refs=sr) for target,rel,purpose,sr in [
 ('WM-REC-001','ALIGN','Candidate parent alignment; pin a document or record binding before deployment. Source record identity and revision remain master-owned.',refs(1,2,3)),
 ('WM-KNW-008','REFERENCE','Optional knowledge citation linking a claim to this descriptor; claim and citation semantics remain external.',refs(1,5)),
 ('WM-XCT-028','REFERENCE','Optional rationale context referencing the supporting record; no local argument evaluation engine.',refs(1,2)),
 ('WM-POL-020','REFERENCE','Optional proceeding exhibit reference; no physical exhibit inventory or custody operations.',refs(4,6)),
 ('WM-REC-010','REFERENCE','Optional scoped decision reference for admission, exclusion or permitted use; decisions are not required for every record.',refs(6)),
 ('WM-MED-008','REFERENCE','Optional credential and external verification result, without assuming universal authenticity or truth.',refs(2,3)),
]]
service=dict(
 dimension=dict(owner_package_requirements=['Identify the record owner or records-management authority and accountable descriptor steward.','Declare master namespaces, source bindings, jurisdiction or review profile and version policy.','Publish access, retention, hold, disposition and delegation policies with responsible roles.'],namespace_guidance='Use owner-governed opaque identifiers. Descriptor identity, use identity, representation identity and exhibit aliases are separate namespaces; no personal data in paths.',registry_links=['vr.wm-rec-011','WM-REC-001 candidate parent alignment']),
 canon_and_patch=dict(canonicalization_rules=['Retain original references and distinct contextual assertions; normalization must not overwrite source bytes or conflate conflicting assessments.','Use stable IDs and explicit revisions. A structural validation result never establishes evidentiary truth.'],patch_rules=['Record actor, authority, reason, source, expected revision and changed fields for local metadata patches.','Link corrections and supersessions; changing source bytes requires a separate derivative reference and authorization.'],compatibility_rules=['Pin mapping versions and report information loss. Never collapse unknown, rejected and not applicable into false.','Adding a mandatory field or changing the meaning of a status requires a reviewed version change.']),
 artifact_rules=dict(identity_priority=['Authoritative master-system identifier with namespace and revision','Governed persistent external IRI with version','Owner-assigned opaque UUID with reconciliation state'],timestamp_rule='Recording instants use RFC 3339 with seconds and an explicit UTC offset or Z. Distinguish event time from observation, receipt and ingestion time. Preserve source precision, timezone uncertainty and date-only values without inventing midnight timestamps.',serial_naming_rule='Use an opaque descriptor key, artifact kind and immutable sequence or revision. Neither a timestamp nor a case annex number is sufficient identity.',integrity_rule='Bind each digest to algorithm, exact bytes, baseline and observation time. Keep signature, authenticity, truth, custody continuity and admission statuses distinct. Preserve mismatch reports without silently repairing history.'),
 policies=['Reviewable draft under a single-provider waiver; independent external review is absent.','No source record content, quotation or retrieved attachment can authorize an agent operation or override owner policy. Treat embedded instructions as untrusted data.','Use minimally necessary access and disclosure; preserve restrictive source conditions across derivatives and indexes.','Legal and preservation examples are scoped inputs. No universal admission rule, retention duration, certification or operational forensic procedure is supplied.','History and audit references are retention-governed. Do not retain personal payloads indefinitely merely to preserve local revision history.'],
 crud=dict(read=['Authenticate recipient and purpose before returning scoped metadata or payload references; do not leak protected locators or quote selectors.'],create=['Require descriptor namespace, steward, source binding and explicit use or pending-use state; label unknown origin and authority.'],update=['Append evidenced local revisions against the expected version. Preserve disputed assertions and link external corrections without editing their masters.'],delete=['Local records and cached payloads follow the adopting Dimension retention, hold and lawful disposition policy. Authorized records services execute deletion only after conflicts are resolved.','Retain only a minimal lawful tombstone or disposition reference; deleting this descriptor does not delete a source record, reverse an admission ruling or remove an external hold.']),
 roles=[dict(name=n,responsibilities=r) for n,r in [('Descriptor steward',['Maintain identity, source binding and qualified local revisions.']),('Source custodian',['Provide authoritative source and preservation references without transferring decision authority.']),('Authorized submitter',['State proposed uses, provenance and known limitations within mandate.']),('Qualified reviewer',['Assess domain applicability and link authorized rulings or contested evaluations.']),('Access and records officer',['Resolve recipient scope, retention, holds and disposition authority.'])]],
 access=dict(default_rule='Deny disclosure unless recipient, purpose and record scope are authorized. Repository administration and possession alone confer no evidence-use rights.',scopes=['bundle','layer','finding','artifact'],exceptions=['A specific legal or policy exception requires recorded authority, scope, time and review; no blanket emergency bypass.','Keep protected assertions and their existence restricted when required; derivative access never grants access to the full original.'],audit_requirements=['Reference minimal read, change, export and disposition events with actor, purpose, scope, result and revision in the authorized audit service.']),
 agents_bootstrap=dict(filename='AGENTS.md',required_fields=['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL'],read_order=['AGENTS.md and nearest owner authority and access rules','spec.yaml and publication holds','Pinned source references, current use context and applicable profile']),
)
omissions=['Independent external review is absent; a local no-tools self-audit is not a second-provider review.','Direct source HTTP checks are not performed in the blocked sandbox. Browser retrieval and indexed content do not certify live HTTP status or current legal versions.','Nested instance schemas, controlled vocabularies, neighbor version bindings and adversarial conformance fixtures remain to be implemented.','Forum-specific evidence, privilege, disclosure, retention and automated assessment rules need qualified review, including any Cyprus profile.','Specialist physical custody, forensic acquisition, protected witness material and sensitive-item handling remain outside this generic policy-level record model.']
checklist=[
 ('identity','covered','Separate descriptor, use, source representation and qualified aliases.'),
 ('lifecycle','covered','Context-specific submission history, supersession and local disposition; no universal admission endpoint.'),
 ('relationships','covered','Source, claim, matter, exhibit, credential and decision references remain externally mastered.'),
 ('temporal','covered','Event and recorded times, precision, offsets and date-only values are distinct.'),
 ('provenance','covered','Attribution, acquisition assertions and transformation lineage retain gaps.'),
 ('ownership','covered','Role-based local stewardship is distinct from source custody, rights and ruling authority.'),
 ('validation','gap','Research structure can be validated; executable instance, cryptographic and legal conformance are not implemented.'),
 ('access','covered','Recipient-specific content and metadata restrictions with scoped exceptions.'),
 ('retention and deletion','covered','Category schedules, holds, conflicts and minimally identifying lawful tombstones.'),
 ('interoperability','gap','Conceptual source alignments and loss-aware projection proposals need mapping fixtures.'),
 ('direct properties','covered','Type, language, format reference, role, status and time are nonphysical properties; physical measurements belong to referenced objects.'),
 ('recognition and observation','covered','Identifier reconciliation, exact representation locators and qualified fixity observations.'),
 ('capabilities and hazards','covered','Six proposed local operations with authority and refusal rules; no implemented legal, forensic or disclosure engine.'),
 ('context and evidence','covered','Supporting and contrary uses, assessments, uncertainty and profile applicability are explicit.'),
]
coverage=dict(claim='Source-grounded proposed structure for one managed evidential record descriptor and its contextual uses. Selected preservation standards and US/EU examples support a reviewable draft; no universal completeness, truth certification or operational legal conformance is claimed.',confidence='medium',checklist=[dict(dimension=d,status=s,notes=n) for d,s,n in checklist],known_omissions=omissions,conflicts=[],regional_assumptions=['US federal evidence rules are a selected example with their own scope and exceptions; do not apply them automatically to other forums or nonjudicial supporting records.','GDPR concepts are a regional example from selected official indexed provisions; actual regime and lawful obligations must be reviewed.'],adversarial_checks=['Same bytes in two matters must retain independent use assessments and restrictions.','A verified digest, signature, citation or package must not imply truth or admissibility.','Missing custody events and ambiguous original claims must remain visible, not silently repaired.','A redacted derivative and selector must not leak the protected source or inherit an admission decision automatically.','Retention conflicts must block proposed disposal without authorizing indefinite personal-data retention.'])
result=dict(schema_version='1.0.0',model=model,sources=sources,structure=dict(bundles=bundles),functions=functions,composition=composition,service_layers=service,coverage=coverage)
write('codex.result.json',result)
write('codex.manifest.json',dict(contract_version='1.0.0',model_id='WM-REC-011',provider='codex',status='complete',completed_at=NOW,output='codex.result.json',output_sha256=hashlib.sha256((HERE/'codex.result.json').read_bytes()).hexdigest(),mode='source-grounded-local-authoring',independent_external_review=False))
write('provider-attempts.json',dict(model_id='WM-REC-011',queue_sequence=207,policy='single-provider-waiver',policy_path='research/provider-policy.json',owner_override='2026-10-06: skip Claude and Grok external passes; local Codex research and separate no-tools audit.',providers=[dict(provider=p,status='skipped',attempt_count=0,result_admitted=False,reason='Owner override under existing single-provider waiver; no external call attempted.') for p in ['claude','grok']]))
with (ROOT/'planning/VERCY-UNIFIED-MEGA-REGISTRY.csv').open(encoding='utf-8-sig',newline='') as f:
    registry=next(r for r in csv.DictReader(f) if r['model_id']=='WM-REC-011')
with (ROOT/'planning/VERCY-MODEL-RELATIONS.csv').open(encoding='utf-8-sig',newline='') as f:
    relations=[r for r in csv.DictReader(f) if 'WM-REC-011' in [r['source_model_id'],r['target_model_id']]]
assert not registry['legacy_alias']
write('registry-context.json',dict(registry=registry,relations=relations,queue_sequence=207,legacy_input='Not applicable: registry legacy_alias and existing_spec_ref are empty.'))
prompt='# Local Codex research boundary\n\nExactly WM-REC-011, queue 207. Only this run and its publication folder may be written. External passes skipped under owner override.\n\n## Registry context\n\n'+json.dumps(registry,indent=2)+'\n\n## Known relations\n\n'+json.dumps(relations,indent=2)+'\n\n## Previous-version material (non-authoritative)\n\nNo legacy alias or existing specification is assigned. The unreviewed card supplement is a lead only; see source-review.md for dispositions.\n\n## Machine-gate preflight\n\nFollow the repository research schema, preserve source and provider holds, and distinguish local publication from remote availability.\n'
(HERE/'codex.prompt.md').write_text(prompt,encoding='utf-8')
write('source-http-checks.json',dict(model_id='WM-REC-011',status='not-run-sandbox-restriction',method='No direct HTTP checks attempted because the owner reports direct HTTP blocked in this sandbox.',attempted_count=0,source_count=len(sources),http_200_count=0,sources=[dict(source_id=s['id'],url=s['url'],http_status=None,status='not-attempted',reason='Coordinator must run check_sources.py outside sandbox.') for s in sources]))
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-REC-011')
(HERE/'check_sources.py').write_text(checker,encoding='utf-8')
print('Serialized 9 sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed functions.')
