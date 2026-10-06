"""Serialize this model's source-grounded research; writes only this run folder."""
import csv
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
MODEL = 'WM-XCT-004'

def write(name, value):
    (HERE / name).write_text(json.dumps(value, ensure_ascii=True, indent=2) + '\n', encoding='utf-8')

def refs(*numbers):
    return [f'SRC-{n:03d}' for n in numbers]

sources = [
    ('Security and Privacy Controls for Information Systems and Organizations', 'National Institute of Standards and Technology', 'https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf', 'SP 800-53 Revision 5, September 2020, updates December 10, 2020; later Release 5.2.0 noted but not audited', 'public-authority', 'AU-2 through AU-12: selected event coverage, content, time, protection and retention. This pinned PDF is not a claim of the latest control release.'),
    ('Guide to Computer Security Log Management', 'National Institute of Standards and Technology', 'https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-92.pdf', 'SP 800-92, September 2006', 'public-authority', 'Sections 2-5 inform collection, operational gaps, preservation and disposal. Historical guidance, not a current technology or legal mandate.'),
    ('RFC 5424: The Syslog Protocol', 'Internet Engineering Task Force', 'https://www.rfc-editor.org/rfc/rfc5424', 'March 2009', 'standard', 'Sections 4, 6-8 support source envelopes, time quality, sequence scope and transport, truncation and hostile-input limits; no reliable-delivery guarantee.'),
    ('RFC 5848: Signed Syslog Messages', 'Internet Engineering Task Force', 'https://www.rfc-editor.org/rfc/rfc5848', 'May 2010', 'standard', 'Sections 1, 4, 7-8 support scoped signatures, sequence checks and missing-message detection; origin authentication does not certify event truth.'),
    ('RFC 9162: Certificate Transparency Version 2.0', 'Internet Engineering Task Force', 'https://www.rfc-editor.org/rfc/rfc9162', 'December 2021; Experimental', 'standard', 'Section 2.1 supports an optional Merkle proof pattern, separating membership and append-only consistency. Certificate-specific protocol, not access-log conformance.'),
    ('PROV-O: The PROV Ontology', 'World Wide Web Consortium', 'https://www.w3.org/TR/prov-o/', 'W3C Recommendation, April 30, 2013', 'ontology', 'Sections 3.1-3.3 provide entity, activity, agent, delegation and derivation vocabulary for evidence lineage; no authentication or truth guarantee.'),
    ('AuditEvent - FHIR v4.0.1', 'Health Level Seven International', 'https://hl7.org/fhir/R4/auditevent.html', 'FHIR R4 v4.0.1; AuditEvent Trial Use', 'schema', 'Sections 6.4.1-6.4.3 distinguish actors, targets, outcomes and activity/recorded time; multiple observations and restricted raw access. Healthcare example only.'),
    ('RFC 3339: Date and Time on the Internet: Timestamps', 'Internet Engineering Task Force', 'https://www.rfc-editor.org/rfc/rfc3339', 'July 2002', 'standard', 'Sections 4-5 support explicit time offsets and timestamp syntax. Syntax does not establish clock accuracy or global causal order.'),
]
source_rows = [dict(id=f'SRC-{i:03d}', title=t, organization=o, url=u, version_or_date=v, source_type=k, primary_source=True, authority_tier=1, accessed_at=NOW, relevance=r) for i,(t,o,u,v,k,r) in enumerate(sources,1)]

# Each record is an original proposed finding, with primary-source alignments.
# No external source prescribes this hierarchy or these local field names.
findings = []
def finding(key, name, description, source_numbers, questions, elements, artifact):
    sr = refs(*source_numbers)
    findings.append(dict(id=key, name=name, description=description, source_refs=sr,
        questions=[dict(id=f'{key}-q{i}', text=q, kind=k, answer_data=a.split('|')) for i,(q,k,a) in enumerate(questions,1)],
        data_elements=[dict(id=f'{key}-{field}', name=field, description=desc, value_kind=kind, cardinality=card, required=card in ('1','1..n'), source_refs=sr) for field,kind,card,desc in elements],
        artifacts=[dict(id=f'{key}-artifact', name=artifact, description=f'Versioned evidence for {name.lower()}; separate original observations, asserted values, corrections and unknowns. Access and retention follow the adopting profile.', media_or_form=['Structured record','Restricted human-readable view'], serial=True, identity_strategy='Use the authoritative master-system identifier, then governed IRI, then Dimension UUID or ULID. Bind the artifact revision to the host and audit partition. A date, sequence position or content hash alone is not global identity.', source_refs=sr)], inline_only_rationale=None))

finding('host-binding', 'Host and audit namespace',
    'Attach a reusable audit capability to a host model instance and an accountable audit partition. The host, event occurrence, producer observation, stored entry and proof have distinct identities. A shared collector can serve several hosts without merging their authority boundaries.', [1,3,6], [
    ('Which authoritative host and partition identify this audit attachment?', 'identity', 'hostRef|partitionId|attachmentId'),
    ('Who is accountable for the audit purpose and who operates the collector?', 'ownership', 'accountableRole|operatorRole|purpose|separationOfDuties'),
    ('How are source event IDs and locally allocated entry IDs kept distinct across tenants and collector restarts?', 'constraint', 'producerNamespace|sourceEventId|entryId|restartEpoch'),
    ('Which host revision and binding profile apply when the host is renamed, merged or retired?', 'lifecycle', 'hostRevision|bindingVersion|successorRef|retirementState')], [
    ('host-ref','reference','1','Reference to the governed host master, not a copy of its lifecycle.'),
    ('partition-id','identifier','1','Stable tenant and audit-stream partition identity.'),
    ('attachment-id','identifier','1','Identity of this mixin attachment.'),
    ('accountable-role','reference','1','Role with policy accountability; no assumption of ownerless evidence.'),
    ('binding-version','text','1','Pinned mapping from host actions to audit evidence.')], 'Audit attachment record')

finding('capture-contract', 'Capture scope and completeness limits',
    'Declare required read, disclosure, grant-change, revocation and denial event classes, producers and observation points in a versioned capture profile. Coverage is a measured claim with exclusions; an empty log does not prove absence of access. Host decisions on behavior during logging failure stay external.', [1,2,7], [
    ('Which event classes and observation points must each producer capture under the active policy?', 'requirement', 'eventClasses|producerRefs|observationPoints|policyVersion'),
    ('Which cached, batch, indirect, offline or privileged paths can bypass the current observation points?', 'exception', 'excludedPaths|rationale|coverageGap|reviewOwner'),
    ('What evidence reconciles expected producer observations with received entries for the stated window?', 'measurement', 'expectedCount|receivedCount|window|denominatorMethod|unknownCount'),
    ('Which externally approved behavior applies if logging is unavailable, and how is that exception recorded?', 'process', 'failurePolicyRef|exceptionRecord|notificationRef|recoveryCriteria')], [
    ('capture-profile','reference','1','Approved event selection and observation-point contract.'),
    ('producer-refs','collection','1..n','Participating producer masters and their scoped commitments.'),
    ('coverage-window','object','0..1','Bounded interval and population used for completeness review.'),
    ('coverage-status','code','1','Proposed values: unknown, partial, reconciled-within-profile; never universal complete.'),
    ('exclusions','collection','0..n','Unobserved paths with reason and review responsibility.')], 'Capture coverage assessment')

finding('action-observation', 'Access action and outcome observation',
    'Represent what a producer says happened: attempted action, requested targets, observed outcome and stage. Authorization, data delivery and user consumption are separate propositions. An unknown or partial outcome must not be silently converted to success or denial.', [1,7], [
    ('Which action and target revisions does this observation describe?', 'event', 'actionType|targetRefs|targetRevisions|eventCorrelation'),
    ('Does the outcome describe a request, authorization decision, served response or confirmed receipt?', 'classification', 'observationStage|outcomeCode|outcomeVocabulary|evidenceRef'),
    ('How are partial batch success, timeout and cancellation distinguished from explicit refusal?', 'state', 'itemOutcomes|failureClass|unknownReason|batchRef'),
    ('Which sanitized reason and evidence support a denial without exposing protected target existence?', 'security', 'reasonCode|restrictedDetailRef|disclosureClass|decisionEvidence')], [
    ('source-event-id','identifier','0..1','Producer event identity when available; absence is explicit.'),
    ('action-type','code','1','Profile-pinned action vocabulary including reads and grant changes.'),
    ('target-refs','collection','1..n','Scoped target identifiers and optional immutable revision references.'),
    ('observation-stage','code','1','Request, decision, response or receipt stage, separately coded.'),
    ('outcome','code','1','Success, refusal, partial, failure or unknown under the chosen vocabulary.')], 'Access observation')

finding('actor-authority', 'Actor attribution and authority evidence',
    'Keep the reporting producer, authenticated principal, acting agent and represented party distinct. Preserve asserted identity, assurance and delegation references at event time. A grant reference is optional for denied or unauthenticated attempts and is evidence, not a new grant or a retrospective policy evaluation.', [1,6,7], [
    ('Which principal, agent and represented party are asserted for the action, and by which producer?', 'provenance', 'producerRef|principalRef|agentRef|representedPartyRef|assertionStatus'),
    ('What event-time authentication and delegation evidence supports attribution without storing credentials?', 'evidence', 'authenticationEvidenceRef|delegationRef|assurance|unknownReason'),
    ('Which authority, contract and evaluated policy revisions were reported at the decision point?', 'authority', 'authorityBasisRef|contractRevision|policyRevision|decisionRef'),
    ('How is later identity resolution linked when an actor was anonymous or misattributed at capture time?', 'lifecycle', 'originalAttribution|correctionRef|resolutionEvidence|resolutionTime')], [
    ('producer-ref','reference','1','Reporting source master identity.'),
    ('principal-ref','reference','0..1','Asserted authenticated principal, if known.'),
    ('attribution-status','code','1','Asserted, corroborated, disputed or unknown under profile rules.'),
    ('delegation-ref','reference','0..1','External delegation evidence at the relevant time.'),
    ('decision-ref','reference','0..1','External access decision and referenced policy or grant revision.')], 'Attribution evidence record')

finding('time-order', 'Event time and scoped ordering',
    'Separate occurrence time, producer recording time and collector ingestion time. Record uncertainty, clock source and sequence epoch; arrival order is not global causality. Missing time remains unknown, and ingest time is not substituted as a fabricated occurrence time.', [3,4,7,8], [
    ('What occurrence interval, recording time and ingestion time are known for this observation?', 'temporal', 'eventInterval|recordedAt|ingestedAt|unknownTimes'),
    ('Which clock basis, offset, precision and error bound qualify each reported time?', 'quality', 'clockSource|offset|precision|uncertainty|synchronizationState'),
    ('Within which producer epoch or log partition is the sequence position meaningful?', 'identity', 'producerEpoch|partitionId|sequence|orderingRule'),
    ('How are late arrivals and conflicting clocks displayed without rewriting original evidence?', 'process', 'lateArrivalFlag|presentationOrder|originalTimes|correlationEvidence')], [
    ('event-time','timestamp','0..1','Observed occurrence instant; an interval may be carried in a profile extension.'),
    ('recorded-at','timestamp','0..1','Producer recording time, distinct from event time.'),
    ('ingested-at','timestamp','1','Collector observation time using the local timestamp contract.'),
    ('clock-quality','object','0..1','Offset, uncertainty, granularity and source with explicit unknowns.'),
    ('sequence-context','object','0..1','Position, partition and epoch; no cross-partition total order implied.')], 'Temporal correlation record')

finding('ingestion-quality', 'Receipt, replay and gap evidence',
    'Track reception, validation, durable acceptance and rejection as separate states. Detect suspected duplicates using producer namespace and evidence, preserving independent observations of one event. Missing sequence positions, truncation and storage failures create coverage qualifications rather than invented replacement events.', [2,3,4,7], [
    ('What receipt, validation and durable-acceptance evidence exists for the submitted record?', 'state', 'receiptId|validationState|durabilityState|acceptanceEvidence'),
    ('Does a repeated identifier indicate transport replay, an independent observer or conflicting source content?', 'validation', 'deduplicationKey|observerRef|payloadComparison|conflictRef'),
    ('Which intervals or partitions have gaps, truncation, backpressure or recovery uncertainty?', 'measurement', 'gapRanges|truncationFlag|queueLoss|recoveryWindow|uncertainty'),
    ('How are hostile or malformed submissions quarantined without executing embedded content or silently dropping evidence?', 'security', 'validationFailure|quarantineRef|sanitizedMetadata|handlingPolicy')], [
    ('receipt-id','identifier','1','Local receipt identity separate from event and entry identity.'),
    ('durability-state','code','1','Pending, accepted, rejected or unknown; transport receipt alone is insufficient.'),
    ('duplicate-relation','reference','0..1','Candidate relationship, preserving observer and payload distinctions.'),
    ('gap-ranges','collection','0..n','Scoped known or suspected missing ranges and their evidence.'),
    ('validation-report','reference','1','Schema, encoding, size and hostile-input assessment.')], 'Ingestion assessment')

finding('entry-continuity', 'Sealed entries and correction lineage',
    'Distinguish draft receipt from an accepted sealed entry. This proposed profile uses append-only logical correction: accepted content is not silently overwritten. Corrections, disputes and supersession link original evidence while retained; lawful disposal follows a separately authorized process and must expose loss of verification capability.', [1,2,6,7], [
    ('Which observations and canonical byte representation were committed in this entry revision?', 'composition', 'entryId|observationRefs|representationVersion|digestAlgorithm|digest'),
    ('Who accepted or sealed the entry and under which atomicity and concurrency conditions?', 'authority', 'acceptorRole|acceptanceTime|expectedRevision|storageReceipt'),
    ('Which later correction or dispute qualifies the original assertion without silently replacing it?', 'provenance', 'correctionRef|originalEntryRef|reason|assertor|evidence'),
    ('What remains resolvable after redaction, retention expiry or host retirement?', 'retention', 'retainedReferences|disposalEvidence|verificationLimit|hostSuccessorRef')], [
    ('entry-id','identifier','1','Authoritative audit record identity, independent of content digest.'),
    ('entry-state','code','1','Accepted, sealed, disputed, superseded or disposed under the profile.'),
    ('observation-refs','collection','1..n','The evidence items wrapped by the entry.'),
    ('representation-version','text','1','Canonical serialization profile for any digest or signature.'),
    ('correction-refs','collection','0..n','Append-only links, not rewritten historical assertions.')], 'Sealed entry manifest')

finding('integrity-assessment', 'Integrity proof and trust limits',
    'Select a protection profile appropriate to the threat model. Signed messages, protected storage and Merkle commitments are alternatives or complements, not universal mandatory machinery. A proof of membership is distinct from consistency and neither proves every real access was captured or that the recorded assertion is true.', [1,4,5], [
    ('Which integrity mechanism, canonicalization and trust anchors protect the specified entry range?', 'security', 'mechanismProfile|representationVersion|range|trustAnchorRef|keyVersion'),
    ('Does the evidence test membership, append-only consistency, signature origin or storage integrity?', 'classification', 'claimType|proofRef|checkpointRefs|verifierVersion'),
    ('What verification result follows when keys, checkpoints or algorithm support are unavailable or compromised?', 'validation', 'result|failureReason|trustStatus|verificationTime|algorithmStatus'),
    ('Which privacy and comparison controls govern checkpoint distribution and detection of inconsistent log views?', 'privacy', 'distributionPolicy|comparisonEvidence|metadataExposure|visibilityLimit')], [
    ('protection-profile','reference','1','Selected integrity threat model and implementation profile.'),
    ('proof-claim','code','1','Specific claim tested; no generic proof-of-truth value.'),
    ('checkpoint-refs','collection','0..n','Bounded log identity, range, root and signature evidence.'),
    ('verification-result','code','1','Pass, fail, indeterminate or not-applicable, with scoped meaning.'),
    ('verification-context','object','1','Tool version, trust and algorithm state, time and coverage.')], 'Integrity assessment report')

finding('disclosure-lineage', 'Served projection evidence',
    'Bind a reported disclosure to the external projection policy version, view or template version and a protected fingerprint of the actual served output when available. A template fingerprint alone cannot identify actual content. Auditing records the producer assertion and does not execute disclosure policy or infer receipt from authorization.', [1,6,7], [
    ('Which policy revision and view or template shaped the response reported by the producer?', 'relationship', 'projectionPolicyRef|policyRevision|viewRef|templateRevision'),
    ('What target revisions, field scope and output evidence identify what was actually served?', 'evidence', 'targetRevisions|servedScope|outputFingerprint|representationVersion|evidenceStatus'),
    ('How are denied, partially redacted and abandoned responses represented without claiming a completed disclosure?', 'state', 'responseStage|withheldScope|outcome|unknownDelivery'),
    ('Which controls prevent stored output fingerprints or field names from revealing sensitive content?', 'privacy', 'fingerprintPolicy|fieldNameProtection|linkabilityReview|restrictedEvidenceRef')], [
    ('policy-revision-ref','reference','0..1','External projection policy version reported for this response.'),
    ('view-revision-ref','reference','0..1','Template or view identity; not a content fingerprint.'),
    ('served-scope','object','0..1','Minimized description of served and withheld field scopes.'),
    ('output-fingerprint','object','0..1','Algorithm, representation and protected value for actual output, if available.'),
    ('delivery-evidence','reference','0..1','Separate receipt evidence; absence does not imply delivery failure or success.')], 'Disclosure audit evidence')

finding('authorized-review', 'Authorized timelines and review extracts',
    'Build authorized views over retained evidence, with restrictions protecting other parties and investigations. Subject or owner association does not automatically confer raw-log access. Extracts preserve query scope, omissions and evidence lineage; aggregation or removal of direct identifiers alone is not proof of anonymity.', [1,2,7], [
    ('What current authority and purpose allow this requester to inspect the selected audit scope?', 'access', 'requesterRef|authorityDecisionRef|purpose|scope|expiry'),
    ('Which third-party, security or investigation details require withholding, delay or an explanation?', 'exception', 'restrictionBasis|redactedFields|withholdingReason|reviewRoute'),
    ('What query window, filters, truncation and known capture gaps qualify the resulting timeline?', 'quality', 'queryManifest|window|filters|resultLimits|coverageStatus'),
    ('How are export recipients, derivation and reads of the audit view themselves recorded without an infinite logging loop?', 'process', 'recipientRefs|extractId|auditOfAuditRef|recursionBoundary|deliveryEvidence')], [
    ('review-request','reference','1','Authorized request with purpose and bounded scope.'),
    ('authorization-ref','reference','1','Current external authorization, including subject access routes when applicable.'),
    ('query-manifest','object','1','Filters, window, versions, limits and capture qualifiers.'),
    ('restriction-records','collection','0..n','Lawful or policy restrictions, with access-controlled reasons.'),
    ('extract-id','identifier','1','Distinct derived artifact identity with recipient and provenance.')], 'Authorized audit extract')

finding('retention-disposition', 'Audit retention and disposition evidence',
    'Bind audit entries, payloads, proofs, keys, exports and backups to applicable retention schedules and hold decisions. Append-only logical history is not indefinite retention. Disposition execution remains with the governed records process; this model records affected scope, authority, outcome and residual verification limits.', [1,2], [
    ('Which schedule, trigger and policy revision govern each class of audit material?', 'retention', 'recordClass|scheduleRef|trigger|policyRevision|dueEvaluationRef'),
    ('What scoped hold or conflicting obligation prevents or limits a planned disposition?', 'constraint', 'holdRef|affectedScope|conflictRef|decisionAuthority|reviewDate'),
    ('Which payloads, indexes, replicas, proofs and keys remain after the external disposition process reports completion?', 'evidence', 'dispositionReceipt|affectedCopies|residualCopies|verificationImpact'),
    ('What lawful minimal tombstone and re-evaluation rule preserve continuity without retaining prohibited personal data?', 'privacy', 'tombstoneFields|lawfulBasisRef|tombstoneExpiry|reviewRule')], [
    ('schedule-ref','reference','1','External retention schedule and applicable revision.'),
    ('hold-refs','collection','0..n','External scoped holds with authority and duration evidence.'),
    ('disposition-ref','reference','0..1','External execution receipt; not an instruction to delete here.'),
    ('residual-status','object','0..1','Unresolved copies and limits on verification after disposal.'),
    ('tombstone-policy','reference','0..1','Policy authorizing minimized residual evidence and its expiry.')], 'Audit disposition evidence')

finding('binding-assurance', 'Profile validation and evidence handoff',
    'A format-neutral model needs tested mappings and profile-specific acceptance rules before deployment. Preserve semantic losses in imports and exports; integrity alerts and suspicious activity are evidence for external investigation, not breach findings or automatic sanctions. Proposed functions below are unimplemented local record operations.', [2,3,6,7], [
    ('Which schema, vocabulary and transport profile versions are bound to this deployment?', 'interoperability', 'schemaVersion|vocabularyPins|transportProfile|mappingVersion'),
    ('Which tests demonstrate preservation of unknowns, independent observations, corrections and evidence lineage?', 'validation', 'testRefs|inputCases|expectedSemantics|observedLosses'),
    ('How is an integrity or coverage concern handed to the responsible investigator without declaring a violation?', 'decision', 'concernRef|evidenceScope|recipientRole|caseRef|dispositionStatus'),
    ('What operational location and residency restrictions constrain collection and export without collecting unnecessary geolocation?', 'spatial', 'systemLocationRef|residencyPolicy|transferScope|minimizationDecision')], [
    ('profile-version','text','1','Pinned executable binding version, when developed.'),
    ('mapping-report','reference','0..1','Declared losses and round-trip semantics.'),
    ('conformance-evidence','collection','0..n','Actual test reports, not asserted conformance labels.'),
    ('handoff-ref','reference','0..1','External investigation or enforcement case reference.'),
    ('residency-policy','reference','0..1','Applicable collection and transfer constraints.')], 'Binding assurance record')

bundle_defs = [
    ('attachment','Attachment and capture governance','Host identity and the bounded population of observable access activity.',[0,1]),
    ('observations','Access observations','Action and attribution evidence without taking over authorization.',[2,3]),
    ('collection','Collection and time','Receipt quality, scoped ordering and known coverage gaps.',[4,5]),
    ('continuity','Record continuity and integrity','Accepted-entry lineage and qualified verification claims.',[6,7]),
    ('review','Disclosure and authorized review','Served-output evidence and recipient-specific audit views.',[8,9]),
    ('stewardship','Retention and adoption assurance','Disposition evidence, mappings and bounded investigation handoff.',[10,11]),
]
bundles=[]
for key,name,desc,indices in bundle_defs:
    selected=[findings[i] for i in indices]
    bundles.append(dict(id=key,name=name,description=desc,rationale='Proposed grouping of related audit concerns; primary sources support the concerns, not a mandatory universal hierarchy.',source_refs=sorted({s for f in selected for s in f['source_refs']}),layers=[dict(id=f['id']+'-layer',name=f['name'],description=f['description'],source_refs=f['source_refs'],findings=[f]) for f in selected]))

model=dict(registry_id='vr.wm-xct-004', model_id=MODEL, name='Access Audit', entry_kind='mixin',
    purpose='Provide host-attached, integrity-aware evidence of observed access activity and grant changes, with explicit coverage and disclosure limits.',
    scope_statement='A reusable audit mixin for a governed host, defining observation, collection, entry, proof and review semantics. It is not a universal ledger service, an authorization engine or a formal audit engagement. An instance binds to a host and accountable audit namespace; individual audit entries are evidence entities within the capability.',
    in_scope=['Audit attachment and event capture profile','Observed reads, disclosures, grant changes, revocations and denied attempts','Producer assertions, temporal ordering, ingestion quality and correction lineage','Scoped integrity evidence, authorized review, retention evidence and mapping assurance'],
    out_of_scope=['Ownership and identity master registers','Grant issuance, consent lifecycle, authorization or projection-policy execution','Breach adjudication, investigation lifecycle or enforcement actions','Runtime collectors, cryptographic implementations and deletion execution','Universal legal rights to raw logs, unconditional public proofs or compliance certification'],
    boundary_notes=[
        dict(neighbor='WM-XCT-001 Ownership / Stewardship',distinction='Resolve host and party relationships externally; stewardship association alone does not authorize a raw-log view.',source_refs=refs(1,7)),
        dict(neighbor='WM-XCT-002 Access Contract / Consent',distinction='Reference event-time authority and grant changes; do not create, revoke or re-evaluate grants.',source_refs=refs(1,7)),
        dict(neighbor='WM-XCT-003 Projection / Disclosure Policy',distinction='Incoming candidate REFERENCE requires policy version and output evidence on served projections. This model owns audit evidence; the neighbor owns projection policy and evaluation.',source_refs=refs(1,6,7)),
        dict(neighbor='WM-XCT-013 Registry Pattern',distinction='Incoming candidate MIX-IN attaches audit to registration acts and disclosures. Registry entry lifecycle remains external; the audit schema, ordering, integrity and own-record retention evidence stay here.',source_refs=refs(1,3,6)),
        dict(neighbor='WM-XCT-007 Access Breach / Enforcement',distinction='Provide qualified observations and integrity concerns; do not infer culpability, declare violations or execute sanctions.',source_refs=refs(1,2)),
        dict(neighbor='WM-XCT-035 Retention / Disposition',distinction='Reference schedules, holds and execution receipts for audit records; execution and authoritative disposition decisions stay with the adopting records process.',source_refs=refs(1,2)),
        dict(neighbor='Legacy S4 Access Audit',distinction='Reconcile as predecessor input only. Retain evidence separation and logical append-only corrections; reject unconditional raw owner feeds, universal hash chains, ownerless accountability and unsupported conformance labels.',source_refs=refs(1,2,5,7))])

functions=[]
def function(key,name,description,inputs,outputs,preconditions,effects,sr):
    functions.append(dict(id=key,name=name,description='Proposed local operation, not implemented. '+description,inputs=inputs,outputs=outputs+['Refusal or indeterminate result with reason when preconditions fail'],preconditions=['Authorized role, purpose and scoped host binding','Expected current record or profile revision; reject stale concurrent mutation']+preconditions,effects=effects,source_refs=refs(*sr)))
function('register-observation','Register an access observation','Record a sanitized producer assertion and receipt without granting access.', ['Producer envelope','Source event identity and evidence','Capture profile'], ['Receipt and validation result','Accepted entry reference or quarantined record'], ['Producer binding, encoding and size validated','No credentials or unapproved payload fields','Duplicate and conflicting-content checks complete'], ['Append a local observation and receipt state','Do not equate receipt with durable acceptance or authorization'], [1,3,7])
function('link-correction','Link a correction or dispute','Preserve the original while adding a separately attributed qualification.', ['Original entry reference','Correction evidence','Reason and assertor'], ['Correction record and lineage link'], ['Original identity resolves or unresolved state is explicit','Correction authority and lawful retention scope established'], ['Append correction; do not silently rewrite the original','Expose disputed and unknown values in derived views'], [1,6,7])
function('record-verification','Record integrity verification','Store a verifier report with exact scope and trust context; no cryptographic verifier is supplied.', ['Entry range','Proof and checkpoint references','External verifier report'], ['Scoped integrity assessment'], ['Claim type and verifier version known','Trust and algorithm status recorded including unknowns'], ['Append pass, fail or indeterminate assessment','Do not infer truth, full capture or legal admissibility from a pass'], [4,5])
function('reconcile-capture','Record capture reconciliation','Compare declared expected observations with locally available evidence for a bounded window.', ['Capture profile','Expected population evidence','Received record index'], ['Coverage assessment and unresolved gaps'], ['Denominator and observation points declared','Independent observations not collapsed as transport duplicates'], ['Record coverage limitations and conflict references','Refer logging-failure behavior to external policy; do not block host actions here'], [1,2,3,7])
function('prepare-audit-view','Prepare an authorized local audit view','Derive a recipient-specific extract using an externally authorized selection; no delivery is performed.', ['Current authorization decision','Query scope and restrictions','Retained entry references'], ['Restricted extract and query manifest'], ['Recipient scope and restriction decisions validated','Result limits, capture gaps and privacy risks declared'], ['Create a derived artifact with provenance','Record audit-of-audit metadata with a bounded recursion policy','Do not expand access or issue an external transmission'], [1,2,7])
function('record-disposition','Record external disposition evidence','Link an authorized external retention or disposal outcome and its residual verification limits.', ['Schedule and hold decisions','External execution receipt','Affected record and copy scope'], ['Disposition evidence and permitted minimal tombstone'], ['Disposition authority and scoped holds resolved externally','Residual-copy and proof impacts stated, including unknowns'], ['Append disposition evidence or permitted minimal status','Do not execute deletion or retain personal content merely to preserve the log'], [1,2])

composition=[]
for target,purpose,sr in [
    ('WM-XCT-001','Candidate reference to governed host and stewardship masters; access decisions remain explicit.',[1,7]),
    ('WM-XCT-002','Candidate reference to event-time authority and grant revisions; lifecycle stays external.',[1,7]),
    ('WM-XCT-003','Candidate reverse evidence reference complementing the incoming ledger edge; attach policy and actual-output evidence without owning evaluation.',[1,6,7]),
    ('WM-XCT-013','Candidate host binding consistent with its incoming MIX-IN edge; do not reverse that edge into containment of registry lifecycle.',[1,3,6]),
    ('WM-XCT-007','Candidate evidence handoff to an externally mastered investigation or enforcement case.',[1,2]),
    ('WM-XCT-035','Candidate schedule, hold and disposition-receipt references; no required runtime binding is yet pinned.',[1,2])]:
    composition.append(dict(target=target,relation='REFERENCE',purpose=purpose,required=False,source_refs=refs(*sr)))
for target,purpose,sr in [('RFC 5424 and RFC 5848','Optional transport and signed-message alignment; mappings require testing.',[3,4]),('RFC 9162','Optional experimental certificate-log proof pattern only; no certificate transparency conformance or public-log requirement.',[5]),('PROV-O','Optional evidence attribution and derivation vocabulary; not verification.',[6]),('FHIR R4 AuditEvent','Optional healthcare mapping example; no universal healthcare semantics.',[7])]:
    composition.append(dict(target=target,relation='ALIGN',purpose=purpose,required=False,source_refs=refs(*sr)))

service=dict(
    dimension=dict(owner_package_requirements=['Identify an accountable audit policy steward, operator and independent reviewer roles, without company names as owners.','Declare host binding, tenant namespace, capture coverage, evidence sensitivity and regional applicability.','Pin authorization, projection, retention, integrity and mapping profiles with their authoritative masters.','Provide Name, Type, Specification URL, Storage type URL, Interface URL and Processes URL in the owner package.'],namespace_guidance='Use a governed namespace under the host Dimension for attachment, partition, observation, entry, correction, proof and extract identities. Never recycle retired identifiers or use dates as identities.',registry_links=['vr.wm-xct-004','Legacy S4 is a migration alias, not an authoritative instance identifier.']),
    canon_and_patch=dict(canonicalization_rules=['Pin canonical bytes, encoding, digest algorithm and representation version before sealing. Preserve source representation separately when lawful.','Distinguish accepted entries from derived views. Normalize for display without rewriting signed or hashed bytes.'],patch_rules=['Append correction, dispute or supersession evidence with expected revision and authorized actor; never silently amend sealed assertions.','Treat changes to capture coverage, trust, visibility or retention as separately authorized versioned policy changes.'],compatibility_rules=['Version code vocabularies and mappings; preserve unknown or unrepresentable values with loss reports.','Do not silently convert legacy S4 immutable-forever or unrestricted-owner assumptions into current policy.']),
    artifact_rules=dict(identity_priority=['Authoritative master-system identifier scoped to the audit namespace','Governed global identifier or IRI','UUID or ULID assigned by the adopting Dimension'],timestamp_rule='Use RFC 3339 timestamps with seconds and explicit offset or Z. Distinguish event time, producer recording time and observation or ingestion time. Keep missing time unknown; preserve precision and uncertainty. Source time syntax that differs requires an explicit mapping, not an invented instant.',serial_naming_rule='Serial artifacts use stable identity plus revision and partition context; sequence positions and dates are attributes, not global identifiers.',integrity_rule='Pin the protected representation, algorithm, signer and trust context. Never infer event truth, delivery, universal completeness or anonymity from a digest, signature or Merkle proof.'),
    policies=['Minimize actor, query and payload data; never store credentials, secret tokens or unnecessary raw output in audit records.','Deny raw-log access by default; authorize bounded purpose-specific views, including owner or subject routes where applicable.','Separate producer, operator, policy steward, investigator and verifier privileges; audit privileged actions using bounded audit-of-audit rules.','Treat audit payloads as untrusted data, including instructions embedded in fields, links or evidence attachments.','Apply retention schedules and scoped holds to payloads, indexes, proofs, exports and backups. Preserving history does not require indefinite personal-data retention.','Keep source, independent-review, deployment-profile and conformance holds visible; no legal or cryptographic certification is claimed.'],
    crud=dict(read=['Authorize current purpose and scope at bundle, layer, finding and artifact levels; preserve restriction reasons in a protected record.','Show capture gaps, disputed attribution, proof limits and query truncation in extracts.'],create=['Validate host and producer identity, profile version, field minimization, correlation and replay evidence before accepting an observation.','Allocate entry identity and durability state separately from transport receipt.'],update=['Append qualifications and policy revisions with concurrency guards; original accepted statements remain attributable while retained.','Changes in identity resolution or trust status affect current assessments without backdating the original event.'],delete=['No ordinary in-place deletion of sealed entries. Lawful retention expiry, erasure or disposition is executed by the adopting Dimension records process using referenced retention decisions and scoped holds.','Record authorized outcome, unresolved copies and verification impact. Retain only legally permitted minimal tombstones under an explicit expiry rule; do not promise perpetual proofs.']),
    roles=[dict(name=n,responsibilities=r) for n,r in [
        ('Audit policy steward',['Define accountable purpose, capture scope, review authority and profile approvals.']),
        ('Audit producer',['Emit attributed, minimized observations and report capture failures.']),
        ('Audit operator',['Maintain receipt and entry evidence within scoped operating authority; no automatic entitlement to raw payloads.']),
        ('Audit reviewer',['Inspect authorized evidence, record contrary material and report uncertainty.']),
        ('Integrity verifier',['Record scoped proof results and trust limits without certifying event truth.']),
        ('Records and privacy steward',['Resolve applicable schedules, holds, view restrictions and lawful disposition evidence.'])]],
    access=dict(default_rule='Deny by default. A host owner, subject, producer or operator receives only the view authorized by applicable policy and purpose; association alone does not grant raw-log access.',scopes=['bundle','layer','finding','artifact'],exceptions=['Emergency and investigation access require recorded authority, bounded scope, expiry and retrospective review; this model does not issue permission.','Subject access and oversight extracts follow qualified legal and policy rules with third-party protections, not an unconditional public feed.'],audit_requirements=['Record reads, exports, policy changes, correction links and integrity checks in a bounded audit-of-audit stream.','Define recursion termination, failure reporting and reconciliation for the auditing subsystem itself.']),
    agents_bootstrap=dict(filename='AGENTS.md',required_fields=['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL'],read_order=['Owner and Dimension AGENTS.md with authority and retention policies','Model AGENTS.md and spec.yaml with all research holds','Pinned capture, authorization, projection, integrity and storage profiles','Bounded evidence and current revision before any proposed local operation']))

checklist=[
    ('identity','covered','Host attachment, producer event, stored entry and proof identities are separate.'),
    ('lifecycle','covered','Receipt, acceptance, sealing, dispute, supersession and authorized disposition evidence.'),
    ('relationships','covered','Two incoming candidate edges reconciled; sibling masters stay external.'),
    ('temporal','covered','Occurrence, recording, ingestion, uncertainty and epoch-scoped order.'),
    ('provenance','covered','Assertions, attribution, delegation, correction and extract lineage.'),
    ('ownership','covered','Accountable role and tenant partition; no ownerless evidence premise.'),
    ('validation','gap','Research schema is testable; nested instance schemas and executable fixtures are not supplied.'),
    ('access','covered','Current authority and protected views at four service scopes.'),
    ('retention and deletion','covered','External schedules and execution with residual proof and copy limits.'),
    ('interoperability','gap','Conceptual alignments only; bindings and round-trip tests remain.'),
    ('direct properties','covered','Event class, outcome, sensitivity, times and integrity state; physical mass and geometry are inapplicable to the mixin.'),
    ('recognition and observation','covered','Producer and collector observation stages are distinguishable from real-world truth.'),
    ('capabilities and actions','covered','Six proposed local operations with authority, concurrency, refusal and effect rules.'),
    ('spatial','covered','Logical system location and residency-policy reference where relevant; unnecessary person geolocation excluded.'),
    ('regional applicability','gap','No jurisdiction-wide legal rights, retention durations or sector conformance established.'),
    ('independent review','gap','Codex only under owner waiver; local audit cannot replace independent review.')]
coverage=dict(claim='Source-grounded proposed Access Audit mixin with bounded capture, attributable evidence, qualified integrity and authorized review. Selected technical and healthcare sources inform the design; no universal coverage, runtime implementation or compliance certification is claimed.',confidence='medium',checklist=[dict(dimension=d,status=s,notes=n) for d,s,n in checklist],known_omissions=['Independent external review is absent; Claude and Grok are skipped under the owner waiver.','Direct HTTP, full version currency and all errata remain unverified. NIST Release 5.2.0 is noted; this research pins the older updated Revision 5 PDF.','No executable nested instance schema, cryptographic profile, signed-log service, production mapping or performance validation.','Legal rights to audit data, employee monitoring, cross-border transfers, retention periods and admissibility require qualified jurisdiction and sector review.','No comprehensive physical-access, disconnected-device or classified-system audit profile.','Neighbor references are unpinned candidates; no runtime composition certification.'],conflicts=[],regional_assumptions=['NIST material is US-origin guidance; adoption outside its original setting is a design choice requiring a local profile.','FHIR R4 is a healthcare example, not a universal audit mandate.','RFC 9162 is experimental and certificate-specific; only its proof distinctions inform an optional pattern.'],adversarial_checks=['Challenge a forged actor identity behind a validly signed producer message.','Challenge a complete Merkle proof over a log that omitted an uninstrumented access path.','Challenge a cross-tenant query whose owner view leaks another person or protected target.','Challenge late, duplicate and conflicting observations without collapsing independent witnesses.','Challenge retention expiry and hold conflicts without preserving personal data indefinitely.','Challenge recursive logging failure and a checkpoint comparison that leaks sensitive metadata.'])
result=dict(schema_version='1.0.0',model=model,sources=source_rows,structure=dict(bundles=bundles),functions=functions,composition=composition,service_layers=service,coverage=coverage)
write('codex.result.json',result)
write('codex.manifest.json',dict(contract_version='1.0.0',model_id=MODEL,provider='codex',provider_mode='single-provider-waiver',status='complete',completed_at=NOW,result='codex.result.json',result_sha256=hashlib.sha256((HERE/'codex.result.json').read_bytes()).hexdigest(),independent_external_review=False))
write('provider-attempts.json',dict(model_id=MODEL,sequence=220,date='2026-10-06',policy='single-provider-waiver',owner_instruction='Skip both external providers; use source-grounded Codex research and a separate local no-tools adversarial audit.',providers=[dict(provider=p,status='skipped',attempt_count=0,result_admitted=False,reason='Explicit owner override under research/provider-policy.json') for p in ('claude','grok')]))
write('source-http-checks.json',dict(model_id=MODEL,status='not-run',reason='Owner reports direct HTTP checks blocked by sandbox; no requests attempted in this run.',source_count=len(source_rows),attempt_count=0,http_200_count=0,method='Coordinator may run check_sources.py outside sandbox; HTTP success is not substantive source verification.',sources=[dict(source_id=s['id'],url=s['url'],http_status=None,status='not-run') for s in source_rows]))
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017',MODEL)
(HERE/'check_sources.py').write_text(checker,encoding='utf-8')
row=load_registry_row(MODEL)
row['validation_flags']='log pattern [English translation of registry flag]'
legacy=legacy_excerpt(row).replace('\u00b7','-')
prompt='# Local Codex source-grounded research\n\nExactly WM-XCT-004, sequence 220. Owner overrides permit only this run and its local publication folder. No git or external provider passes. Registry provenance is historical input, not evidence of review for this run.\n\n## Registry context\n\n'+json.dumps(row,ensure_ascii=True,indent=2)+'\n\n## Known relations\n\n'+json.dumps(load_relations(MODEL),ensure_ascii=True,indent=2)+'\n\n## Previous-version material (non-authoritative)\n\n'+legacy+'\n\n## Machine-gate preflight\n\nFollow the repository research schema and local audit plan schema; expose independent-review, source/version, legal-profile and conformance holds.\n'
(HERE/'codex.prompt.md').write_text(prompt,encoding='utf-8')
write('input-provenance.json',dict(model_id=MODEL,inputs=[dict(path=p,sha256=hashlib.sha256((ROOT/p).read_bytes()).hexdigest(),authority=a) for p,a in [('planning/VERCY-UNIFIED-MEGA-REGISTRY.csv','Boundary input; registry flag translated in prompt'),('planning/VERCY-MODEL-RELATIONS.csv','Frozen candidate relationship contract'),('models/security-ownership-access/S4-access-audit.md','Non-authoritative predecessor input'),('card-supplements/world-s4-access-audit.json','Unreviewed lead only; not admitted as external source')]]))
print(json.dumps(dict(model_id=MODEL,sources=len(source_rows),bundles=len(bundles),findings=len(findings),questions=sum(len(f['questions']) for f in findings))))
