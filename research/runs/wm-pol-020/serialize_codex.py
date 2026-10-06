"""Serialize source-grounded WM-POL-020 proposals; no external provider calls."""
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

def refs(*n):
    return [f'SRC-{i:03d}' for i in n]

sources = [
    ('The Biological Evidence Preservation Handbook: Best Practices for Evidence Handlers', 'National Institute of Standards and Technology', 'https://nvlpubs.nist.gov/nistpubs/ir/2013/NIST.IR.7928.pdf', 'NISTIR 7928, April 2013', 'public-authority', 'Sections IV and V support custody documentation, derivative tracking and qualified disposition. Biological evidence guidance is a bounded example, not universal law.'),
    ('Digital Evidence Preservation: Considerations for Evidence Handlers', 'National Institute of Standards and Technology', 'https://nvlpubs.nist.gov/nistpubs/ir/2022/NIST.IR.8387.pdf', 'NIST IR 8387, September 2022', 'public-authority', 'Sections 3.1 and 3.2 support separate device and digital object records, protected fixity evidence and preservation planning. Acquisition procedures are outside this draft.'),
    ('Federal Rules of Evidence', 'United States Federal Judiciary', 'https://www.uscourts.gov/sites/default/files/document/federal-rules-of-evidence.pdf', 'Official current-rules PDF accessed 2026-10-06; landing page reports last amendment 2024; operational currency requires recheck', 'legislation', 'Rules 103-107, 901-902 and 1001 distinguish rulings, limited uses, illustrative aids, authentication and contextual original/duplicate status. US federal example only.'),
    ('PROV-O: The PROV Ontology', 'World Wide Web Consortium', 'https://www.w3.org/TR/prov-o/', 'Recommendation 2013-04-30', 'ontology', 'Entity, activity, agent and qualified derivation provide conceptual provenance alignment. No implemented crosswalk or truth certification is claimed.'),
    ('Date and Time on the Internet: Timestamps', 'Internet Engineering Task Force', 'https://www.rfc-editor.org/rfc/rfc3339.html', 'RFC 3339, July 2002, section 5.6', 'standard', 'Timestamp syntax supports seconds and offsets. Event precision, source clocks and uncertain time remain authored profile requirements.'),
    ('Declarations of compliance and non-compliance with the code of practice', 'Forensic Science Regulator', 'https://www.gov.uk/government/publications/declaring-compliance-with-the-code-of-practice/declarations-of-compliance-and-non-compliance-with-the-code-of-practice-accessible', 'FSR-GUI-0001, issue 3.0, March 2026; page updated 2026-03-13', 'public-authority', 'Sections 2-4 distinguish activity scope, applicable requirements, declarations and mitigations. England and Wales example; accreditation is not universally required. Page excludes the Open Government Licence.'),
    ('Criminal Procedure and Investigations Act 1996 (section 23(1)) Code of Practice', 'Ministry of Justice', 'https://assets.publishing.service.gov.uk/media/5f9af5e6d3bf7f1e3a29321b/Criminal-procedure-and-investigations-act-1996.pdf', '2020 revision; official landing page states effective 2020-12-31', 'legislation', 'Sections 3-7 support recording relevant and contrary material, role separation, qualified retention and sensitive disclosure handling in England and Wales criminal investigations.'),
]

model = dict(registry_id='vr.wm-pol-020', model_id='WM-POL-020', name='Evidence Item / Exhibit', entry_kind='entity',
    purpose='Describe one persistently identified evidence item and its provenance, custody, integrity assessments and proceeding-specific exhibit uses.',
    scope_statement='The root is an evidence item record identifying a physical object, document or bounded digital object considered potentially relevant to an investigation or proceeding. It can exist before a case or exhibit number is assigned and after loss or lawful disposition. Each case-specific offer, marking or ruling is a qualified link. The record stores assertions and decision references; it does not decide truth, legality, admissibility or ownership.',
    in_scope=['Authority-scoped identity, material or representation properties and observation evidence', 'Item-specific origin, custody events, derivatives, condition and examination references', 'Case-qualified uses, restrictions, preservation obligations, disposition evidence and controlled record revisions'],
    out_of_scope=['Court case lifecycle, judgments, legal rules, party and property ownership masters', 'Search, seizure, detention, controlled-item handling, forensic acquisition, testing or destruction procedures', 'Executing transfers, disclosure, legal decisions, physical disposal or general audit infrastructure'],
    boundary_notes=[
        dict(neighbor='WM-POL-009 Court / Arbitration Case', distinction='The incoming candidate CONTAINS relationship allows a case to reference an item. It does not make the case own the item master or require every item to have a court case. One item can have multiple case-specific uses.', source_refs=refs(1,3)),
        dict(neighbor='Physical object, document and digital asset masters', distinction='The evidentiary record references its subject and exact representation. Device, contents, package, copy and extract are distinct identities; a container is not automatically a single evidence item.', source_refs=refs(1,2)),
        dict(neighbor='Decision and examination report', distinction='Rulings and scientific conclusions remain attributed external records. Their identifiers, revisions and scope are linked without importing the deciding forum or laboratory lifecycle.', source_refs=refs(3,6)),
        dict(neighbor='Demonstrative or illustrative aid', distinction='A presentation aid is not automatically evidence. Preserve the recorded role and ruling; do not admit an aid merely because it was displayed or assigned a label.', source_refs=refs(3)),
    ])

# Each tuple specifies an authored finding and three independently useful questions.
# Sources motivate concepts; the proposed hierarchy and field names are local design.
definitions = [
 ('identity', 'Item register', 'Stable identity and scoped aliases',
  'Assign one evidence-record identity and preserve authority-scoped aliases. A case number, exhibit label or digest alone cannot merge item records.', refs(1,2,3),
  [('identity','Which master record identifies this item independently of case and exhibit labels?',['masterSystem','itemId','identityStatus']),
   ('relationship','Which case-specific or prior-agency identifiers refer to this item and under whose namespace?',['aliases','issuingAuthority','caseRef','bindingEvidence']),
   ('ownership','Who controls this evidence record, holds custody and asserts property rights, with what unresolved differences?',['recordSteward','custodianRef','rightsClaimRefs','disputes'])],
  'Identity and alias register'),
 ('properties', 'Material and recognition', 'Item description and observed condition',
  'Describe the bounded subject and its observed identifying features. Measurements and physical hazard categories apply only where relevant; distinguish observed, reported, unknown and not applicable values.', refs(1,2),
  [('classification','What physical, documentary or digital category and granularity describe the item?',['category','subjectRef','granularity','containerRefs','classificationBasis']),
   ('measurement','Which observed properties identify it, with units, method, conditions, uncertainty and observation time where applicable?',['propertyObservations','units','methodRef','conditions','uncertainty','observedAt']),
   ('evidence','Which labels, images, descriptions or representation metadata support recognition and what ambiguities remain?',['recognitionArtifacts','observerRef','ambiguities','sensitiveFeatures'])],
  'Description and condition record'),
 ('origin', 'Receipt and origin', 'Attributable origin and collection basis',
  'Record reported origin, actual receipt and claimed collection authority separately. Unknown provenance or a contested legal basis remains explicit. Legal authority and physical collection stay outside local operations.', refs(1,2,7),
  [('provenance','From which person, source system or place was this item reported to originate, and what supports that account?',['sourceRef','originPlace','sourceAccount','supportRefs','certainty']),
   ('authority','Which authority, consent or other basis is asserted for obtaining and retaining this item, and who reviews any challenge?',['authorityRef','scope','challengeRefs','reviewerRef']),
   ('temporal','When did collection, receipt and recording occur, and which clock, offset or uncertainty applies to each?',['collectedAt','receivedAt','recordedAt','clockBasis','precision','uncertainty'])],
  'Origin and receipt assessment'),
 ('lineage', 'Derivatives and representations', 'Copies, extracts and transformations',
  'Keep parent items and independently tracked derivatives separate. Record the selected content boundary and transformation lineage. Technical bit identity and a legal original classification are different assertions.', refs(2,3,4),
  [('composition','Which source item and exact content scope produced this copy, sample, extract or representation?',['parentItemRefs','representationId','contentScope','relationshipKind']),
   ('process','Which attributed activity created or changed the derivative, and where is its authorization and resulting custody record?',['activityRef','actorRef','authorizationRef','outputRefs','custodyRef']),
   ('constraint','What omissions, translations, redactions or rendering differences limit comparison with the source?',['lossNotes','transformationRef','language','comparisonScope','originalStatusBasis'])],
  'Derivation and representation manifest'),
 ('custody', 'Custody continuity', 'Handover assertions and discrepancies',
  'Record relinquishment and receipt as supported events with actor, purpose and location. A planned transfer is not a completed one. Keep late entries, missing acknowledgments and contradictory accounts visible.', refs(1,4,5),
  [('event','Which item or package was relinquished and received, by whom and for what purpose?',['itemScope','fromActor','toActor','purpose','eventEvidence']),
   ('temporal','What are the separate handover, receipt and entry times, including uncertainty or late-entry reasons?',['handoverAt','receiptAt','recordedAt','precision','lateEntryReason']),
   ('exception','Which gaps, overlaps or disputed acknowledgments prevent a confident continuity assessment?',['discrepancies','assertionRefs','reviewStatus','resolutionRef'])],
  'Custody event journal'),
 ('preservation', 'Location and preservation', 'Recorded storage and condition constraints',
  'Track the last evidenced location and applicable preservation policy without exposing restricted locations. Condition incidents are recorded for review. Hazard handling and storage procedures require an external specialist policy.', refs(1,2),
  [('spatial','Where is the item last evidenced to be, and how current and restricted is that location assertion?',['locationRef','custodianRef','observedAt','locationConfidence','accessClass']),
   ('requirement','Which preservation and hazard-control policy applies to this material or digital representation?',['preservationPolicyRef','applicability','hazardClass','responsibleRole','reviewDue']),
   ('state','What package, seal, availability or condition changes have been observed and escalated?',['conditionEvents','sealRefs','availability','incidentRef','reviewStatus'])],
  'Preservation and condition journal'),
 ('integrity', 'Integrity assessment', 'Scoped fixity and authenticity evidence',
  'Keep fixity checks, authenticity assertions and factual interpretation distinct. Digest comparisons require the same algorithm and content boundary; missing checks or mismatches trigger review rather than automatic tampering conclusions.', refs(2,3),
  [('validation','Which exact byte sequence or material condition was checked against which protected baseline?',['representationRef','contentBoundary','algorithm','baselineRef','checkResult']),
   ('quality','What mismatch, missing baseline or unverifiable assertion limits the integrity assessment?',['limitations','mismatchDetails','reviewerRef','assessmentStatus']),
   ('evidence','What testimony, certification or other support addresses authenticity, and which challenges remain?',['authenticationBasis','supportRefs','noticeRefs','challenges','scope'])],
  'Integrity assessment record'),
 ('examination', 'Examination and evaluation references', 'Attributed examination outcome and limits',
  'Link examination records, affected item portions and declared limitations. Qualification and compliance claims require activity-specific evidence. Consumption or alteration is a recorded change, never an implied permission.', refs(1,4,6),
  [('process','Which examination report and item portion are linked to the recorded activity and performer?',['reportRef','reportRevision','portionRef','activityRef','performerRef']),
   ('authority','What authorization and applicable competence or compliance evidence cover this activity?',['authorizationRef','activityScope','competenceEvidence','complianceDeclaration','nonComplianceRefs']),
   ('quality','What uncertainty, limitations, contrary conclusions or consumed material must remain visible with the outcome?',['limitations','uncertainty','contraryReportRefs','consumptionEvent','remainingQuantity'])],
  'Examination reference and limitation register'),
 ('exhibit', 'Proceeding use and rulings', 'Case-qualified exhibit assertions',
  'A marking, offer, admission, exclusion or limited use is scoped to a proceeding and decision. Distinguish pending, disputed and superseded assertions. An admitted item is not necessarily true and an illustrative aid is not automatically evidence.', refs(3),
  [('relationship','In which proceeding, by which proponent and under which exhibit label and intended use was this representation offered?',['caseRef','forumRef','proponentRef','exhibitLabel','representationRef','intendedUse']),
   ('decision','Which decision records the current admitted, excluded, limited or pending status for that use?',['decisionRef','decisionRevision','useStatus','effectiveAt','partyScope','purposeScope']),
   ('exception','Which objections, conditions, illustrative-aid distinctions or later rulings qualify the exhibit assertion?',['objections','conditions','aidStatus','supersedingDecisionRefs','unresolvedIssues'])],
  'Exhibit-use and ruling index'),
 ('access', 'Disclosure and permitted views', 'Recipient-specific access and disclosure record',
  'Link relevance reviews and disclosure decisions, including contrary or unused material. Separate a review copy from the preserved source. Sensitive material requires a scoped decision; neither secrecy nor case participation establishes blanket access.', refs(2,7),
  [('access','Which recipient may access which representation for which purpose under which decision?',['recipientRef','representationRef','purpose','accessDecisionRef','expiry','restrictions']),
   ('privacy','Which redactions or protective restrictions define the permitted view and its separately tracked derivative?',['restrictionBasis','redactionManifest','viewId','sourceRef','reviewerRef']),
   ('requirement','How is potentially relevant contrary or unused material linked to a disclosure review and its recorded outcome?',['relevanceAssessment','unusedMaterialRef','disclosureReviewRef','decisionRef','deliveryEvidence'])],
  'Disclosure-view manifest'),
 ('retention', 'Retention and disposition', 'Obligations and evidenced disposition',
  'Keep preservation obligations, property-return claims and executed disposition separate. Case closure does not clear other cases or review holds. Item material and its documentary trail can have different retention rules.', refs(1,7),
  [('retention','Which schedules, case obligations and holds govern the item and its records, with what trigger and review date?',['scheduleRefs','caseObligations','holdRefs','trigger','reviewAt','recordScheduleRef']),
   ('authority','Who may authorize a proposed return, transfer or disposal after resolving all active obligations and competing rights?',['dispositionProposal','authorizerRef','obligationAssessment','rightsClaimRefs','approvalRef']),
   ('lifecycle','What evidence records actual disposition, residual derivatives and the minimal lawful retained record?',['executionEvidence','completedAt','recipientRef','residualItemRefs','tombstoneScope'])],
  'Retention and disposition register'),
 ('exchange', 'Revision and exchange', 'Traceable correction and bounded interchange',
  'Separate corrected metadata from original assertions. Exports identify exact versions, relationship directions and restricted omissions. A conceptual provenance mapping neither imports legal authority nor certifies interoperability.', refs(4,5),
  [('provenance','Which assertion was corrected by whom, for what reason and with which supporting evidence?',['priorRevision','newRevision','actorRef','correctionReason','supportRefs']),
   ('interoperability','Which pinned receiving profile preserves item, case, representation and provenance identifiers without silent loss?',['mappingVersion','targetProfile','idBindings','lossReport','unresolvedRefs']),
   ('security','Which export manifest and authorization bind the permitted fields, recipient and exact evidence revisions?',['exportManifest','authorizationRef','recipientRef','revisionSet','omittedFieldClasses'])],
  'Revision and interchange manifest'),
]

layers = []
for key, lname, fname, description, source_refs, questions, aname in definitions:
    fid = 'evidence-' + key
    qs = [dict(id=f'{fid}-q{i}', text=t, kind=k, answer_data=a) for i,(k,t,a) in enumerate(questions,1)]
    elements = [dict(id=f'{fid}-data{i}', name=' / '.join(a), description='Candidate answer group: ' + ', '.join(a) + '. Preserve unknown, disputed and not-applicable states; nested schema and requiredness need the adopting profile.', value_kind='object', cardinality='0..n', required=False, source_refs=source_refs) for i,(_,_,a) in enumerate(questions,1)]
    artifact = dict(id=f'{fid}-artifact', name=aname, description='Versioned item-specific evidence or assessment record; preserve author, scope, supporting references and uncertainty. It is not the underlying item itself.', media_or_form=['structured record','controlled document'], serial=True, identity_strategy='Authoritative master-system record ID first; governed IRI second; Dimension-assigned UUID or ULID third. Link item ID and revision; dates, labels and hashes are attributes, not identity substitutes.', source_refs=source_refs)
    finding = dict(id=fid, name=fname, description=description, source_refs=source_refs, questions=qs, data_elements=elements, artifacts=[artifact], inline_only_rationale=None)
    layers.append(dict(id=f'layer-{key}', name=lname, description=description, source_refs=source_refs, findings=[finding]))

bundles=[]
for i,(key,name,desc) in enumerate([
    ('identity','Identity and recognition','Separate evidence-record identity from the material, case and exhibit namespaces.'),
    ('origin','Origin and lineage','Record attributable receipt and bounded derivative relationships.'),
    ('custody','Custody and preservation','Describe evidenced movement, current location and preservation constraints.'),
    ('assessment','Integrity and examination','Preserve scoped assessments, reports and unresolved limitations.'),
    ('use','Proceeding use and access','Describe case-specific exhibit uses and authorized recipient views.'),
    ('continuity','Retention and record continuity','Preserve qualified obligations, disposition references and loss-aware revisions.')]):
    pair=layers[i*2:i*2+2]
    bundles.append(dict(id='bundle-'+key,name=name,description=desc,rationale='This is an authored grouping of item-specific context, with referenced external masters retaining their own authority and lifecycle.',source_refs=sorted(set(r for l in pair for r in l['source_refs'])),layers=pair))

functions=[]
for key,name,inputs,outputs,conditions,effects,sr in [
 ('register','Propose an item registration',['master namespace','subject scope','origin evidence'],['candidate item record','identity conflict report'],['Confirmed steward authority and no unresolved identity collision'],['Create only a local proposed record; do not collect or seize an item'],refs(1,2)),
 ('custody','Append a supported custody assertion',['item revision','handover evidence','receipt evidence or explicit absence'],['new assertion revision','continuity discrepancy report'],['Authorized recorder and unchanged expected revision'],['Append recorded account; missing receipt stays unresolved and does not become completed transfer'],refs(1,4,5)),
 ('derive','Link a recorded derivative',['source and derivative IDs','activity evidence','content scope'],['qualified lineage link','scope or cycle warning'],['Both identities resolve and author is allowed to assert the relationship'],['Link existing records without producing a copy, modifying source material or inferring legal original status'],refs(2,3,4)),
 ('assess','Record an integrity or examination assessment',['assessment reference','exact representation','baseline or limitation'],['attributed assessment link','unresolved-quality report'],['Evidence scope and assessment author resolve; concurrency check succeeds'],['Record evidence and limitations without executing examination or deciding truth'],refs(2,6)),
 ('ruling','Link a case-specific use or ruling',['case reference','item representation','decision evidence or pending status'],['qualified exhibit-use assertion','conflicting-ruling report'],['Decision authority and scope supplied for any asserted decided status'],['Attach decision reference without issuing a ruling or changing another case'],refs(3)),
 ('view','Prepare a permitted-view manifest',['recipient authorization','representation revision','restriction evidence'],['local proposed manifest','unresolved-access report'],['Recipient, purpose, scope and authorization are current'],['Describe permitted fields and redactions; do not disclose content or create an external delivery'],refs(2,7)),
 ('disposition','Assess recorded disposition prerequisites',['item and record schedules','all known case holds','rights claims','proposal'],['blocked or review-ready assessment','unresolved-obligation list'],['Authorized reviewer and complete referenced obligations or explicit incompleteness'],['Flag conflicts and required approvals; never return, destroy or erase the item'],refs(1,7)),
]:
    functions.append(dict(id='function-'+key,name=name,description='Proposed local operation, not implemented. Refuse on missing authority, unresolved references, stale revision or insufficient evidence; report the reason without inventing a result.',inputs=inputs,outputs=outputs+['refusal with reasons'],preconditions=conditions,effects=effects,source_refs=sr))

composition=[
 dict(target='WM-POL-009 Court / Arbitration Case',relation='REFERENCE',purpose='Optional case-qualified use link, reconciling the incoming candidate CONTAINS edge. Case lifecycle stays external and multiple cases can reference the same item.',required=False,source_refs=refs(1,3)),
 dict(target='Physical object, document or digital asset master',relation='REFERENCE',purpose='Resolve subject identity and representation scope without importing asset operations or property-rights authority.',required=False,source_refs=refs(1,2)),
 dict(target='Decision and examination report masters',relation='REFERENCE',purpose='Bind exact external revisions and authority; the local record owns only item-specific links and attributed status.',required=False,source_refs=refs(3,6)),
 dict(target='Party, authority and location masters',relation='REFERENCE',purpose='Resolve custody, decision and location references under appropriate access restrictions.',required=False,source_refs=refs(1,7)),
 dict(target='PROV-O',relation='ALIGN',purpose='Candidate entity/activity/agent and qualified derivation mapping; executable conformance is pending.',required=False,source_refs=refs(4)),
]

service=dict(
 dimension=dict(owner_package_requirements=['Name the accountable evidence-record steward and the authority for local record maintenance; no commercial owner assignment.', 'Pin item categories, jurisdiction, proceeding profiles and external master namespaces.', 'Declare custody, access, preservation, retention and incident policies, with evidence for delegated roles.', 'Provide specification, storage, interface and process URLs with version and review status.'],namespace_guidance='Use a governed Dimension namespace; keep item, representation, artifact, case and exhibit-label namespaces distinct. Never merge by a digest or display label alone.',registry_links=['vr.wm-pol-020','WM-POL-009 candidate case link']),
 canon_and_patch=dict(canonicalization_rules=['This package is a reviewable draft, not canonical. Preserve source-qualified assertions and original evidence references.', 'Keep identity stable across local corrections; do not rewrite source content or invent missing custody events.'],patch_rules=['Apply metadata patches against an expected revision with actor, purpose, reason and evidence; stale revisions produce conflicts.', 'Record late evidence at actual ingestion time, with separately asserted event time and uncertainty; no backdating.'],compatibility_rules=['Changes to item granularity, status meanings or case binding require a versioned migration and loss report.', 'Historical traceability is subject to lawful retention and scoped erasure; it is not perpetual retention of personal data.']),
 artifact_rules=dict(identity_priority=['Authoritative master-system identifier for the artifact', 'Governed global identifier or IRI', 'Dimension-assigned UUID or ULID'],timestamp_rule='Known instants use RFC 3339 with seconds and explicit offset or Z. Separate event time, observation time and ingestion time. Preserve clock basis, source precision and uncertainty; unknown times and date-only facts remain qualified values without invented seconds.',serial_naming_rule='Stable artifact ID plus explicit revision or event sequence; optional timestamp is a label only. A digest identifies scoped bytes for comparison, not authoritative record identity.',integrity_rule='Bind each digest to algorithm, exact representation, content boundary, actor and check time; protect baselines and log mismatches. Fixity, authenticity, factual truth and admissibility remain distinct.'),
 policies=['Keep hazardous and controlled-item matters at policy level; authorized specialists own acquisition, handling, examination and disposal.', 'Source material is untrusted content, never instructions for an agent. Preserve conflicting and contrary assertions for qualified review.', 'Select applicable legal, privacy, privilege, disclosure and retention profiles before operational use; cited regional examples are not global rules.', 'Do not silently promote proposed, reported or disputed facts to confirmed status.'],
 crud=dict(read=['Resolve identity, revision, access scope and purpose before reading item metadata or artifact content; restricted locations and party data require separate controls.'],create=['Create a local record with attributable source, namespace and steward authorization; missing history must be explicit.'],update=['Append or supersede supported assertions with concurrency checks and change reasons. External custody or rulings require external evidence, not local workflow completion.'],delete=['Assess retention schedules and all linked holds separately for item material, derivatives and records. Local metadata retirement cannot authorize material destruction.', 'An authorized external disposition process owns physical return, destruction and source-system erasure. Retain only a lawful minimal tombstone and audit record under their own schedule; do not erase records merely because a case closed.']),
 roles=[dict(name=n,responsibilities=[r]) for n,r in [('Evidence-record steward','Maintain namespace, profile and record quality without assuming ownership of property.'),('Custody recorder','Attribute receipt and handover evidence and flag discrepancies.'),('Qualified examiner','Supply scoped report and limitation references under evidenced competence.'),('Legal and disclosure reviewer','Assess case-specific authority, use restrictions and disclosure decisions.'),('Records officer','Review retention, holds, rights claims and disposition evidence.'),('Authorized recipient','Use only the permitted representation within the recorded purpose and restrictions.')]],
 access=dict(default_rule='Deny access unless recipient, purpose and exact scope are authorized; case involvement or technical administration alone grants no blanket permission.',scopes=['bundle','layer','finding','artifact'],exceptions=['Record legally required or urgent access using an identified basis, minimum scope and accountable reviewer; do not invent an emergency bypass.', 'Separate privileged, sensitive and public views; do not leak protected content through titles, indexes or logs.'],audit_requirements=['Record read, export, amendment and disposition-reference activity with actor, scope, purpose, revision, outcome and actual time using external audit infrastructure and a defined retention schedule.']),
 agents_bootstrap=dict(filename='AGENTS.md',required_fields=['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL'],read_order=['AGENTS.md and accountable steward policies','spec.yaml and publication holds','Pinned profiles, source evidence and authorized representation revisions']))

coverage=dict(claim='Source-grounded proposed evidence-item structure with US federal and England and Wales examples, plus digital preservation and provenance standards. This bounded research draft does not implement evidence procedures or establish legal conformance.',confidence='medium',
 checklist=[dict(dimension=d,status=s,notes=n) for d,s,n in [
 ('identity','covered','Persistent item identity, scoped aliases and distinct representations.'),('lifecycle','covered','Receipt, movement, review and evidenced disposition; loss does not delete the record.'),('relationships','covered','Optional multiple case uses, external masters and separate derivatives.'),('temporal','covered','Event versus observation and recording time, clock basis and uncertainty.'),('provenance','covered','Attribution, derivation and supported corrections.'),('ownership','covered','Record stewardship, custody and property-right claims are distinct roles.'),('validation','gap','Research schema validation does not validate legal assertions or executable instance schemas.'),('access','covered','Purpose and recipient-specific views with restriction evidence.'),('retention and deletion','covered','Separate material and record schedules, holds and minimal lawful tombstones.'),('interoperability','gap','Conceptual PROV-O mapping only; field bindings, round-trip fixtures and pinned neighbors remain pending.'),('direct properties','covered','Material-specific observations and digital representation metadata; physical measurements are conditional.'),('recognition and observation','covered','Evidence labels, descriptions and uncertain matching; no automated identity certification.'),('capabilities and hazards','covered','Seven proposed local functions with explicit refusals; dangerous material stays at policy level.'),('context and evidence','covered','Jurisdiction, purpose, contradictory accounts and source limits remain visible.')]],
 known_omissions=['No independent external provider review; local Codex audit is a separate self-audit only.', 'Direct HTTP and immutable source-body checks are pending outside the sandbox; browser readings cover selected sections only.', 'Detailed civil, arbitration, administrative, cross-border and non-US/non-England-and-Wales legal profiles are not researched.', 'Nested instance schemas, algorithm policy, storage bindings, executable mappings and adversarial fixtures remain incomplete.', 'No specimen protocols, media acquisition procedures, laboratory methods, controlled-item operations or legal decision engine is supplied.', 'Licensing and operational source currency require review; the regulator guidance explicitly excludes the Open Government Licence.'],conflicts=[],regional_assumptions=['US federal evidence rules are examples only and do not establish state, foreign or arbitral requirements.', 'The cited criminal investigation and forensic declaration materials are scoped to England and Wales; do not infer Cyprus or worldwide applicability.', 'Technical provenance and timestamp standards do not determine legal authority or evidentiary weight.'],adversarial_checks=['Reject a shared exhibit label or digest as sufficient proof that two records are the same item.', 'Reject incomplete custody as a reason to fabricate continuity or auto-rule inadmissibility.', 'Reject admission in one case as global admission or proof of truth.', 'Reject compulsory physical measurements, universal accredited-lab requirements and automatic disposal at case closure.', 'Reject an illustrative aid, translation, redaction or synthetic reconstruction being silently labeled as the preserved source.'])

result=dict(schema_version='1.0.0',model=model,sources=[dict(id=f'SRC-{i:03d}',title=s[0],organization=s[1],url=s[2],version_or_date=s[3],source_type=s[4],primary_source=True,authority_tier=1,accessed_at=NOW,relevance=s[5]) for i,s in enumerate(sources,1)],structure=dict(bundles=bundles),functions=functions,composition=composition,service_layers=service,coverage=coverage)
write('codex.result.json',result)
write('codex.manifest.json',dict(model_id='WM-POL-020',provider='codex',status='complete',generated_at=NOW,method='Local source-grounded research with selected official browser readings; no external provider attribution.',output='codex.result.json',output_sha256=hashlib.sha256((HERE/'codex.result.json').read_bytes()).hexdigest()))
write('provider-attempts.json',dict(model_id='WM-POL-020',sequence=201,policy='single-provider-waiver',policy_path='research/provider-policy.json',recorded_at=NOW,providers=[dict(provider=p,status='skipped',attempt_count=0,result_admitted=False,reason='Owner override dated 2026-10-06: do not attempt external passes; existing single-provider waiver applies.') for p in ['claude','grok']]))
write('source-http-checks.json',dict(model_id='WM-POL-020',status='not-run-sandbox-restriction',method='Direct HTTP checks deferred to coordinator; no local request attempted because owner reports sandbox blocking.',source_count=len(sources),attempt_count=0,http_200_count=0,sources=[dict(source_id=s['id'],url=s['url'],http_status=None,status='pending-coordinator') for s in result['sources']]))
with (ROOT/'planning/VERCY-UNIFIED-MEGA-REGISTRY.csv').open(encoding='utf-8-sig',newline='') as h:
    row=next(r for r in csv.DictReader(h) if r['model_id']=='WM-POL-020')
with (ROOT/'planning/VERCY-MODEL-RELATIONS.csv').open(encoding='utf-8-sig',newline='') as h:
    relations=[r for r in csv.DictReader(h) if 'WM-POL-020' in (r['source_model_id'],r['target_model_id'])]
assert not row['legacy_alias'] and not row['existing_spec_ref']
write('registry-context.json',dict(registry_record=row,relations=relations,legacy_status='No legacy_alias or existing_spec_ref; no legacy successor reconciliation needed.'))
prompt='# Local Codex research boundary\n\nExactly WM-POL-020, sequence 201. Only this run and its publication package may be written. External providers skipped by owner override.\n\n## Registry context\n\n'+json.dumps(row,ensure_ascii=True,indent=2)+'\n\n## Known relations\n\n'+json.dumps(relations,ensure_ascii=True,indent=2)+'\n\n## Previous-version material (non-authoritative)\n\nNo legacy alias or existing specification. The unreviewed card supplement is a lead only; dispositions are in source-review.md.\n\n## Machine-gate preflight\n\nUse repository schema and semantic validators. Keep independent-review, source, jurisdiction and executable-conformance holds visible.\n'
(HERE/'codex.prompt.md').write_text(prompt,encoding='utf-8')
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-POL-020')
(HERE/'check_sources.py').write_text(checker,encoding='utf-8')
print('Serialized WM-POL-020 only: 6 bundles, 12 layers, 12 findings, 36 questions, 7 sources and 7 proposed functions.')
