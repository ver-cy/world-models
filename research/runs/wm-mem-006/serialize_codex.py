"""Serialize locally researched proposals for WM-MEM-006 only."""
import csv
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
NOW = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def write(name, value):
    (HERE/name).write_text(json.dumps(value, ensure_ascii=True, indent=2)+'\n', encoding='utf-8')

def refs(*numbers):
    return [f'SRC-{n:03d}' for n in numbers]

sources = []
for n, title, org, url, version, kind, relevance in [
    (1, 'PROV-DM: The PROV Data Model', 'W3C', 'https://www.w3.org/TR/prov-dm/', 'Recommendation 2013-04-30', 'standard', 'Sections 2.1 and 5.1-5.3 distinguish generation, activity, entity, derivation and responsible agent. Memory-specific fields and cardinalities are proposed profile choices.'),
    (2, 'PROV-O: The PROV Ontology', 'W3C', 'https://www.w3.org/TR/prov-o/', 'Recommendation 2013-04-30', 'ontology', 'Qualified generation, activity, time, usage and association provide an optional graph alignment, not a memory schema or authority mechanism.'),
    (3, 'Constraints of the PROV Data Model', 'W3C', 'https://www.w3.org/TR/prov-constraints/', 'Recommendation 2013-04-30', 'standard', 'Constraint 24 keys generation by entity and activity; constraints 34, 37 and 39-42 address ordering. A valid graph does not establish factual truth.'),
    (4, 'RFC 3339: Date and Time on the Internet: Timestamps', 'IETF', 'https://www.rfc-editor.org/rfc/rfc3339', 'RFC 3339, July 2002; base timestamp profile, later updates not adopted here', 'standard', 'Section 5.6 supports seconds and explicit offsets. Timestamp syntax does not establish clock accuracy or causal order.'),
    (5, 'Data on the Web Best Practices: Data Quality Vocabulary', 'W3C', 'https://www.w3.org/TR/vocab-dqv/', 'Working Group Note; exact dated edition pin pending', 'ontology', 'Sections 4.1 and 4.2 separate a quality measurement, metric, value and assessed resource. Use for a proposed confidence descriptor only; no universal confidence scale is defined.'),
    (6, 'CloudEvents Specification', 'CNCF', 'https://github.com/cloudevents/spec/blob/v1.0.2/cloudevents/spec.md', 'v1.0.2; specversion attribute 1.0', 'standard', 'Required attributes distinguish event identity and source context; source plus id can identify redelivery. Transport identity alone does not prove memory creation.'),
    (7, 'NIST Privacy Framework Version 1.0 Core', 'NIST', 'https://www.nist.gov/document/nist-privacy-framework-version-1-core-pdf', 'Version 1.0 Core, 2020-01-16; selected historical baseline', 'public-authority', 'CT.PO-P, CT.DM-P, CT.DP-P and CM.AW-P6 support authorization, minimization, disposal and lineage considerations. Voluntary guidance, not a legal compliance determination.'),
]:
    sources.append(dict(id=f'SRC-{n:03d}', title=title, organization=org, url=url, version_or_date=version, source_type=kind, primary_source=True, authority_tier=1 if n != 5 else 2, accessed_at=NOW, relevance=relevance))

# All domain requirements below are proposed local profile rules informed by the
# cited concepts. No cited standard is claimed to define this memory hierarchy.
bundles = []
def bundle(key, name, description, rationale, source_numbers):
    value = dict(id='bundle-'+key, name=name, description=description, rationale=rationale, source_refs=refs(*source_numbers), layers=[])
    bundles.append(value)
    return value

def finding(b, key, layer, name, description, source_numbers, questions, artifact):
    sr = refs(*source_numbers)
    data = []
    qs = []
    for i, (kind, question, field, value_kind, detail, required) in enumerate(questions, 1):
        data_id = key+'-'+field
        data.append(dict(id=data_id, name=field.replace('-', ' ').capitalize(), description=detail, value_kind=value_kind, cardinality='1' if required else '0..1', required=required, source_refs=sr))
        qs.append(dict(id=key+f'-q{i:02d}', text=question, kind=kind, answer_data=[data_id]))
    f = dict(id='finding-'+key, name=name, description=description, source_refs=sr, questions=qs, data_elements=data,
             artifacts=[dict(id='artifact-'+key, name=artifact, description='A proposed versioned evidence view for '+name.lower()+'. Store only authorized minimum data; reference external masters.', media_or_form=['structured record', 'human-readable evidence view'], serial=True, identity_strategy='Authoritative master-system artifact ID, then governed IRI, then Dimension-assigned UUID or ULID. Bind event ID and revision; a timestamp or digest alone is not identity.', source_refs=sr)], inline_only_rationale=None)
    b['layers'].append(dict(id='layer-'+key, name=layer, description=description, source_refs=sr, findings=[f]))

b = bundle('identity', 'Occurrence and output identity', 'Identify the formation occurrence and the memory version whose creation it describes.', 'Generation is separated from a persistent item and from the activity that produced it.', [1,2,6])
finding(b, 'occurrence', 'Occurrence identity', 'Formation occurrence key', 'Proposed event root: the completed creation of exactly one identified memory-item version. The event description is a separate revisable record. An unconfirmed report remains a claim, not proof of formation.', [1,3,6], [
    ('identity', 'Which master-scoped identifier denotes this formation occurrence?', 'event-key', 'identifier', 'Required stable event identifier plus its governing namespace; never a date alone.', True),
    ('classification', 'Which kind of creation does the occurrence describe?', 'creation-kind', 'code', 'Proposed codes: extraction, explicit assertion, import, or derived version. Record vocabulary version and unknown if unsupported.', True),
    ('event', 'Which generating activity and attempt are associated with this occurrence?', 'activity-binding', 'object', 'Activity master reference, attempt reference and role; unknown activity is explicit. One activity may generate multiple separately identified outputs.', False),
    ('constraint', 'How are repeated reports of the same occurrence distinguished from a new formation?', 'deduplication-rule', 'object', 'Profile identity key, original event reference and duplicate decision evidence. Do not infer occurrence identity solely from content equality.', False),
], 'Occurrence identity record')
finding(b, 'output', 'Created version binding', 'Output version and source boundary', 'A successful occurrence refers to one created item version. A batch has separate occurrences per version, optionally linked to one activity. Persistent memory contents, validity and item lifecycle are externally mastered.', [1,2,3], [
    ('relationship', 'Which memory item and immutable version were created?', 'item-version', 'reference', 'Required WM-MEM-002 master item ID and version identity. A mutable latest pointer is insufficient.', True),
    ('evidence', 'What evidence distinguishes creation of that version from an attempted write?', 'creation-evidence', 'object', 'Authoritative creation receipt reference or an explicit missing or disputed evidence state.', True),
    ('composition', 'Which batch or co-generation context links this output to other outputs?', 'batch-reference', 'reference', 'Optional activity or batch reference; other item payloads are not contained here.', False),
    ('exception', 'How is an imported version distinguished from its earlier origin formation?', 'origin-binding', 'object', 'Original event and item-version identities, local creation or replica classification and unresolved mapping. A copied record is not automatically a new logical version.', False),
], 'Created version binding record')

b = bundle('derivation', 'Inputs and formation method', 'Describe what influenced this version and how its creation was reported.', 'Input availability, actual use, asserted influence and transformation method are distinct evidence.', [1,2])
finding(b, 'inputs', 'Input lineage', 'Used source and influence evidence', 'Reference source versions and selected portions without copying source masters. An input read by an activity is not automatically a derivation source for every output.', [1,2,7], [
    ('provenance', 'Which source versions and portions influenced the created memory?', 'input-manifest', 'collection', 'Versioned source references with selectors, role, asserted influence and evidence; an empty set is justified for direct assertion.', False),
    ('evidence', 'What distinguishes actual input use from merely available context?', 'use-evidence', 'object', 'Usage reference, observer, evidence state and output-specific influence rationale.', False),
    ('quality', 'Which source material was omitted or transformed in forming the item?', 'transformation-loss', 'object', 'Known omissions, paraphrase or normalization effects and uncertainty; unknown is preserved.', False),
    ('access', 'How can a reviewer inspect lineage when the original source is restricted or gone?', 'source-availability', 'object', 'Access class, authorized resolver, unavailable reason and permitted minimal locator; no access bypass or fabricated snapshot.', False),
], 'Input lineage manifest')
finding(b, 'method', 'Method and responsibility', 'Formation method declaration', 'Record a method and responsible actor binding as reported at formation. Method execution, actor identity management and process lifecycle remain external.', [1,2], [
    ('process', 'Which method and configuration version produced the memory version?', 'method-binding', 'object', 'Method identifier, version, configuration reference, transformation steps and unknown fields; no commercial implementation is required.', False),
    ('ownership', 'Which operator is accountable for this formation description?', 'accountable-role', 'reference', 'Role-based responsible operator reference and ownership scope, distinct from authorship of the input.', True),
    ('authority', 'Which actor performed or reviewed the formation under which delegation?', 'participant-binding', 'collection', 'Actor references, roles, delegation evidence and association time; responsibility is not proof of permission.', False),
    ('validation', 'What reproducibility limits accompany the recorded method?', 'reproducibility', 'object', 'Declared nondeterminism, unavailable inputs or configuration, and replay restrictions. Reproduction is not performed by this model.', False),
], 'Method and participant declaration')

b = bundle('observation', 'Time and occurrence evidence', 'Keep creation time, observation and persistence evidence separately interpretable.', 'A timestamp and a reported outcome need context before they can support a formation claim.', [1,3,4])
finding(b, 'time', 'Temporal evidence', 'Formation and observation time', 'Formation is an occurrence, not the duration of an extraction run. Unknown event time remains unknown even when report ingestion time is known.', [1,3,4], [
    ('temporal', 'When was this memory version reported to have been completely created?', 'formation-time', 'object', 'RFC 3339 timestamp with seconds and explicit offset or Z, precision, evidence and unknown-time state; estimates identified as estimates.', False),
    ('temporal', 'When was the formation description observed and recorded?', 'recording-time', 'object', 'Separate observation and ingestion timestamps with clock source and offsets; never backfill formation time from these.', True),
    ('constraint', 'Which available causal evidence constrains the reported creation time?', 'ordering-evidence', 'object', 'Usage, activity interval and output-availability references with ordering consistency or unknown state. Clock skew is not repaired by inventing dates.', False),
    ('measurement', 'What uncertainty or clock discrepancy affects the temporal claim?', 'time-uncertainty', 'object', 'Precision, interval bounds, clock discrepancy and measurement basis when known; separate from duration of generating activity.', False),
], 'Temporal evidence record')
finding(b, 'confirmation', 'Occurrence confirmation', 'Creation evidence and report state', 'Proposed description states are reported, corroborated, disputed, superseded or retracted. These describe evidence, not whether the memory is trustworthy or permitted for recall. Failed attempts with no created version belong to the activity log.', [1,3,6], [
    ('state', 'What evidence state applies to this occurrence description?', 'report-state', 'code', 'Required proposed report-state code and vocabulary version; corroboration requires a receipt or equivalent evidence.', True),
    ('evidence', 'Which authoritative record confirms the output existed at the stated point?', 'receipt-binding', 'reference', 'Creation receipt, version and issuer reference; acknowledgment of message delivery alone does not qualify.', False),
    ('exception', 'How is an ambiguous persistence result represented without inventing success?', 'ambiguity', 'object', 'Unknown or disputed persistence claim, missing evidence and externally owned reconciliation task reference.', False),
    ('lifecycle', 'Which later report supersedes or retracts an incorrect formation description?', 'successor-report', 'reference', 'Correction record, reason and observer; changing a description does not undo the historical occurrence or delete the item.', False),
], 'Occurrence confirmation statement')

b = bundle('quality', 'Confidence and review evidence', 'Expose what a reported confidence value measures and what review actually established.', 'Attribution and metric context support scrutiny without converting quality metadata into truth.', [5,7])
finding(b, 'confidence', 'Confidence semantics', 'Formation-time confidence descriptor', 'A reported extraction confidence is captured with its metric definition and assessed target. Trust, factual truth, policy permission and retrieval rank are different concepts.', [5], [
    ('measurement', 'What claim or output segment does the confidence assessment concern?', 'assessed-target', 'reference', 'Memory version or identified claim segment and assessment scope; confidence is optional.', False),
    ('definition', 'How is the confidence value defined and interpreted?', 'metric-definition', 'object', 'Metric identifier and version, scale, unit, direction, expected type and meaning; a number without these is uninterpreted.', False),
    ('quality', 'What value and evaluator were reported at formation time?', 'reported-assessment', 'object', 'Value or absent state, evaluator, assessment time and method reference. Absence is not zero and scores from different metrics are not pooled.', False),
    ('validation', 'What calibration evidence and limitations support interpreting that value?', 'calibration-evidence', 'object', 'Evaluation reference, population, conditions and limits or explicit uncalibrated state; no probability-of-truth claim without applicable evidence.', False),
], 'Confidence descriptor')
finding(b, 'review', 'Review and decision references', 'Formation review evidence', 'Capture already made reviews and write-time decisions as references. Assessment, conflict resolution and quarantine execution belong to separate owners.', [5,7], [
    ('decision', 'Which review decision was linked to creation of this version?', 'decision-reference', 'reference', 'External decision identity and version, decision kind and issuer; no decision means unknown, not approval.', False),
    ('evidence', 'What evidence did that review cite and what remained unresolved?', 'review-evidence', 'object', 'Evidence references, reviewed scope, reviewer and unresolved limitations; raw sensitive material excluded by default.', False),
    ('security', 'Which concern or quarantine record was associated with the formation?', 'concern-reference', 'reference', 'Policy-level reference to external trust, conflict, incident or quarantine record; no detection, remediation or exploitation procedure.', False),
    ('constraint', 'What prevents a favorable review from being interpreted as blanket recall permission?', 'decision-scope', 'object', 'Decision purpose, time, scope and applicable grant reference; current recall authorization remains external.', False),
], 'Formation review reference record')

b = bundle('governance', 'Purpose and controlled disclosure', 'Bind the occurrence description to purpose, authority and its own records policy.', 'Lineage can reveal sensitive information even when the created item is broadly readable.', [7])
finding(b, 'purpose', 'Formation authority context', 'Purpose and scope binding', 'The description records the applicable formation authority context without granting access or evaluating permission. Tenant and subject scopes cannot be inferred from source authorship.', [7], [
    ('authority', 'Which policy or grant version authorized the relevant formation activity?', 'authority-reference', 'reference', 'External policy or grant identity, effective version and decision evidence, or explicit unresolved status.', False),
    ('privacy', 'For which declared purpose was this memory formed?', 'formation-purpose', 'text', 'Purpose declaration at formation and its owner; a purpose is not itself a legal basis.', True),
    ('relationship', 'Which tenant and subject scope constrain the event description?', 'scope-binding', 'object', 'Required governing Dimension, tenant and subject references with confidentiality labels. No cross-tenant identity collapse.', True),
    ('exception', 'How is missing or subsequently revoked authority recorded?', 'authority-exception', 'object', 'Historical authorization state plus revocation or dispute reference. Current access decisions must use current external policy.', False),
], 'Formation purpose and scope record')
finding(b, 'disclosure', 'Description minimization and retention', 'Lineage disclosure and disposition', 'Policy governs event metadata independently of source and output payloads. Correction history must not become a reason for unlimited retention of personal data.', [7], [
    ('access', 'Which audience may inspect each lineage component?', 'view-policy', 'object', 'Policy references for event, selector, participant, metric and artifact views; deny by default and avoid existence leaks.', True),
    ('retention', 'Which retention and disposition rule applies to this event description?', 'retention-binding', 'reference', 'External retention policy and version, trigger, lawful hold reference and disposition owner.', True),
    ('privacy', 'Which identifying details can be replaced by restricted references?', 'minimization', 'object', 'Field-level redaction or reference choices and residual linkability assessment. Digests can still disclose sensitive equality.', False),
    ('lifecycle', 'What minimal evidence may remain after authorized description disposal?', 'disposition-evidence', 'object', 'Authorized minimal tombstone or no retained record, reason, actor and external execution receipt. Item, source and backup deletion are not implied.', False),
], 'Description access and disposition profile')

b = bundle('continuity', 'Correction and exchange', 'Keep descriptions versioned and projections honest about what they retain.', 'Stable occurrence identity survives report revision; exchanged evidence needs explicit mappings and consistency checks.', [2,3,6,7])
finding(b, 'revision', 'Description revision control', 'Correction provenance', 'Correction changes the description of the event. A genuinely new item version has its own formation occurrence. The event model does not consolidate memory or choose which conflicting item is true.', [1,2,7], [
    ('identity', 'Which immutable revision identifies this occurrence description?', 'revision-key', 'identifier', 'Master-scoped report revision tied to stable occurrence key; distinct from the memory-item version.', True),
    ('provenance', 'Which prior description is corrected and on what evidence?', 'correction-basis', 'object', 'Prior revision, changed claims, reason, author and supporting evidence references.', False),
    ('constraint', 'How are concurrent conflicting corrections surfaced?', 'concurrency-basis', 'object', 'Expected prior revision, observed competing revisions and conflict reference; reject stale replacement instead of silent last-write-wins.', False),
    ('relationship', 'Which separate formation occurrence describes a newly derived memory version?', 'derived-event', 'reference', 'New event and item-version references; consolidation or precedence behavior remains outside this model.', False),
], 'Description revision statement')
finding(b, 'exchange', 'Interchange and validation', 'Projection and consistency evidence', 'Proposed PROV-O and CloudEvents bindings are conceptual. A transport envelope, a provenance graph and this description have different identities and constraints.', [2,3,4,6], [
    ('interoperability', 'How does the selected profile map occurrence, activity and output into PROV-O?', 'prov-mapping', 'object', 'Profile version, qualifiedGeneration, activity and output entity mappings plus unmapped fields. Multiple activities may describe simultaneous co-generation under PROV constraints.', False),
    ('identity', 'Which transport identity carries a report of the occurrence?', 'transport-binding', 'object', 'CloudEvents source, id, type, specversion and explicit occurrence-key mapping; redelivery does not create another occurrence.', False),
    ('validation', 'Which checks establish internal consistency of the exchanged description?', 'validation-evidence', 'object', 'Versioned validator reference and results for IDs, required bindings, references, temporal claims and access-safe projection. Schema validity is not fact verification.', False),
    ('exception', 'Which distinctions would be lost or unresolved in this projection?', 'projection-loss', 'collection', 'Unmapped claims, unknown values, redactions, unavailable targets and rejected conversions; do not silently discard these.', False),
], 'Projection validation report')

model = dict(registry_id='vr.wm-mem-006', model_id='WM-MEM-006', name='Memory Formation Event', entry_kind='event',
    purpose='Explain how one memory-item version came to exist through source lineage, method, time, responsibility and qualified confidence evidence.',
    scope_statement='A proposed format-neutral description of the occurrence completing creation of one agent-held memory-item version. The occurrence, its revisable description, generating activity and persistent item have separate identities. This is a reviewable research draft, not an execution engine or a biological memory model.',
    in_scope=['Occurrence and output-version identity, source-use and influence references, method and participant declarations.', 'Formation time, evidence state, qualified confidence and review references.', 'Purpose, scope, correction provenance and policies for this description and its artifacts.'],
    out_of_scope=['Memory store operation and item content or lifecycle management.', 'Extraction execution, training or biological memory formation; failed attempts without a created version are activity records.', 'Recall ranking, context assembly, consolidation, precedence decisions, trust evaluation, quarantine and incident response.', 'Grant enforcement, source deletion, item erasure and portability execution.'], boundary_notes=[])

links = [
    ('WM-MEM-002', 'Memory Item', True, [1,2], 'The created item version is externally mastered. Registry parent_ids is interpreted as a required reference, not event inheritance from a persistent item.'),
    ('WM-MEM-001', 'Memory Store', False, [1,7], 'Store context may be referenced; persistence, transaction and tenant administration remain at the store.'),
    ('WM-MEM-003', 'Interaction Episode', False, [1,2], 'An episode can be a versioned input; its participant and episode lifecycle remain external.'),
    ('WM-MEM-007', 'Memory Recall Event', False, [1,2], 'Recall uses existing memory; it does not prove formation. Reference a triggering recall only when evidenced.'),
    ('WM-MEM-008', 'Memory Consolidation', False, [1,2], 'Consolidation can generate a new version and linked formation occurrence; merging and retirement belong there.'),
    ('WM-MEM-009', 'Memory Conflict and Precedence Rule', False, [5], 'Reference conflict or precedence outcomes; do not choose winners here.'),
    ('WM-MEM-010', 'Memory Retention and Forgetting Policy', False, [7], 'Policy and disposal execution stay external; bind rules and receipts for this description.'),
    ('WM-MEM-011', 'Memory Scope and Sharing Grant', False, [7], 'Reference historical authority and current scope. This event never creates or enforces a grant.'),
    ('WM-MEM-012', 'Memory Portability Package', False, [2,6], 'Import lineage and external portability receipts can be linked; packaging and transfer remain external.'),
    ('WM-MEM-018', 'Memory Trust Assessment', False, [5], 'Formation-time confidence is a recorded descriptor, not an owned trust assessment or its lifecycle.'),
    ('WM-MEM-019', 'Memory Poisoning Incident', False, [7], 'Reference only an externally handled concern at policy level; investigation and remediation stay external.'),
    ('WM-MEM-020', 'Memory Quarantine and Redaction', False, [7], 'Write-time review and quarantine outcomes are referenced, never executed by a formation description.'),
]
composition = []
for target, name, required, sr, distinction in links:
    model['boundary_notes'].append(dict(neighbor=target+' '+name, distinction=distinction, source_refs=refs(*sr)))
    composition.append(dict(target=target, relation='REFERENCE', purpose='Proposed local binding based on registry purpose; semantic grounding only, not external-standard endorsement of model IDs. '+distinction, required=required, source_refs=refs(*sr)))
for target, sr, purpose in [('W3C PROV-O', [1,2,3], 'Conceptually align an output version to an entity, the generating run to an activity and the occurrence to qualified generation.'), ('CloudEvents v1.0.2', [6], 'Optional envelope for a report; retain explicit occurrence identity and do not infer exactly-once creation.'), ('W3C Data Quality Vocabulary', [5], 'Optional measurement descriptor for confidence; no universal truth or trust scale.')]:
    composition.append(dict(target=target, relation='ALIGN', purpose=purpose+' Conformance is not asserted.', required=False, source_refs=refs(*sr)))

functions = []
for key, name, detail, inputs, outputs, preconditions, effects, sr in [
    ('record', 'Record formation description', 'Record a claim about one created version; never execute extraction or create the memory item.', ['Occurrence key', 'Output version binding', 'Purpose, scope and accountable role', 'Evidence state and observation time'], ['Versioned description or refusal with reason'], ['Authorized writer and permitted purpose', 'Resolvable version binding or explicitly disputed reference', 'No failed attempt disguised as creation'], ['Creates only a local description revision; reported state does not grant recall permission'], [1,7]),
    ('lineage', 'Attach lineage and method evidence', 'Attach output-specific input influence and method declarations.', ['Event and expected revision', 'Input and activity references', 'Method declaration'], ['New description revision or conflict report'], ['Authorized access to cited evidence', 'Current expected revision', 'Unknown influence remains unknown'], ['Adds scoped evidence pointers without copying source masters or rerunning the method'], [1,2,7]),
    ('confidence', 'Record confidence descriptor', 'Preserve reported metric context and assessment limits.', ['Event and expected revision', 'Target, metric, value and evaluator', 'Calibration reference or unknown state'], ['Versioned descriptor or rejected incomplete interpretation'], ['Write authority', 'Defined target and metric for interpretable numeric claims', 'No automatic conversion to truth probability'], ['Records a reported assessment without executing a trust evaluation'], [5]),
    ('review', 'Link formation review result', 'Bind an already made decision and its scope.', ['Event and expected revision', 'Decision identity and issuer', 'Evidence and scope references'], ['Review linkage or unresolved-reference report'], ['Authorized writer', 'Decision provenance and version available', 'No implicit permission expansion'], ['Records decision evidence only; does not quarantine, release, rank or authorize memory'], [5,7]),
    ('correct', 'Correct formation description', 'Append a justified correction while preserving lawful minimum provenance.', ['Event and expected revision', 'Changed claims and supporting evidence', 'Correction authority and retention policy'], ['New revision or stale-write refusal'], ['Authorized correction role', 'Expected revision matches', 'Retention and minimization rules resolved'], ['Supersedes the prior description; never reverses the occurrence or mutates the item'], [1,7]),
    ('project', 'Validate and project a permitted view', 'Check a description against a selected local profile and produce an access-filtered representation.', ['Description revision', 'Mapping and validator version', 'Audience and current policy'], ['Consistency report and filtered projection, or refusal'], ['Read and projection authority', 'Selected mapping declares losses', 'Referenced records are not followed beyond access scope'], ['Produces local evidence only; no conformance certification, publication or external write'], [2,3,4,6,7]),
]:
    functions.append(dict(id='function-'+key, name=name, description='Proposed and unimplemented local operation. '+detail, inputs=inputs, outputs=outputs, preconditions=preconditions, effects=effects, source_refs=refs(*sr)))

service = dict(
    dimension=dict(owner_package_requirements=['Declare a role-based memory-system owner, governing Dimension and tenant namespace.', 'Pin the item master, event master, evidence resolvers and accountable operator role.', 'Pin purpose, access, retention and correction policies plus their effective versions.', 'Provide a concrete instance schema and neighbor bindings before runtime use.'], namespace_guidance='Keep occurrence IDs, report revision IDs, item-version IDs, activity IDs and transport IDs in distinct governed namespaces. No date-derived identity or cross-tenant reuse.', registry_links=['vr.wm-mem-006', 'WM-MEM-002 required item reference', 'Other neighbor bindings are proposed references and require version pins.']),
    canon_and_patch=dict(canonicalization_rules=['Canonicalization is a local representation rule, not a claim that this research draft is canonical.', 'Preserve unknown, absent, disputed and redacted values distinctly; deterministic field ordering must not reorder causal claims.'], patch_rules=['Require expected revision, author, reason and evidence for corrections; retain only history authorized by retention policy.', 'Never silently change the occurrence key or output version to repair an incorrect binding; record a retraction and replacement linkage.'], compatibility_rules=['Version code lists, field semantics and mapping profiles; preserve unsupported fields or explicitly report loss.', 'A new generated memory version is a separate formation occurrence; no schema upgrade silently rewrites past facts.']),
    artifact_rules=dict(identity_priority=['Authoritative master-system identifier', 'Governed global identifier or IRI', 'Dimension-assigned UUID or ULID'], timestamp_rule='Use RFC 3339 with seconds and explicit offset or Z. Separate event time from observation and ingestion time; preserve unknown event time and precision. Do not infer causal order from clock values alone.', serial_naming_rule='Use stable event and artifact keys plus an explicit revision sequence for serial evidence; timestamps are attributes, not primary IDs.', integrity_rule='Bind digest algorithm, bytes or canonicalization profile, issuer and revision. A digest detects byte differences, not truth, permission or completeness; sensitive digests need access control.'),
    policies=['Source references support conceptual alignments; local fields and functions are proposals, not standard-mandated memory behavior.', 'Formation evidence and confidence must never override current access, conflict or context policy.', 'Treat input material and imported provenance as untrusted data, including any embedded instructions; record concerns at policy level and delegate execution.', 'Minimize source text, subject identity and sensitive selectors in event records; historical provenance does not justify indefinite retention.'],
    crud=dict(read=['Apply current audience and purpose policy to bundle, layer, finding and artifact views; do not reveal denied reference existence.'], create=['Only authorized recorders create descriptions; require stable event key, output version, purpose, accountable role, scope, observation time, report state and description revision.', 'Accept disputed or missing evidence explicitly; an activity with no created output is outside this event boundary.'], update=['Append an authorized correction with expected revision and evidence; never mutate source, output or external decision masters.'], delete=['Apply the bound retention policy to this description and its artifacts. The adopting Dimension and WM-MEM-010 policy owner authorize and execute deletion or retention holds.', 'Keep only a lawful minimal tombstone when permitted; otherwise remove identifying metadata. Local disposition does not erase referenced items, original inputs, replicas or backups.']),
    roles=[dict(name=name,responsibilities=responsibilities) for name,responsibilities in [
        ('Memory-system owner', ['Defines namespace, profile, policy bindings and accountable stewardship without a commercial owner identity.']),
        ('Formation recorder', ['Records evidence and unknowns within delegated scope; cannot infer creation from a transport acknowledgment.']),
        ('Evidence reviewer', ['Checks source influence, receipt binding and metric interpretation; records limitations and disputes.']),
        ('Privacy and retention steward', ['Reviews disclosure and disposition scope with external policy owners.']),
        ('Projection consumer', ['Checks version and audience scope, handles missing data and does not promote the record into a command.'])]],
    access=dict(default_rule='Deny by default; evaluate current policy outside this model for every purpose, tenant and audience.', scopes=['bundle','layer','finding','artifact'], exceptions=['Document narrow, time-limited, authorized exceptions through an external grant; the event cannot issue its own exception.', 'Disposal or a restricted source can justify a redacted view, never fabricated evidence.'], audit_requirements=['Reference externally governed audit records for reads, changes and disposition; this model does not own audit-trail execution.', 'Record actor, purpose, policy version, revision and result with minimum necessary detail and bounded retention.']),
    agents_bootstrap=dict(filename='AGENTS.md', required_fields=['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL'], read_order=['Read AGENTS.md and the owning Dimension policy.', 'Read spec.yaml, review holds and pinned item and policy references.', 'Resolve authorized evidence before filling unknown fields; validate profile and access before writes.']))

omissions = ['Independent second-provider review is absent under the owner waiver.', 'Direct HTTP checks are unattempted because the sandbox blocks them; HTTP status and body digests remain unmeasured. Browser-mediated selected content was reviewed, not independently verified.', 'Dated DQV edition, current source versions and errata, licenses and profile applicability still need verification.', 'Concrete nested instance schemas, executable mappings, conformance fixtures and pinned neighbor versions are not implemented.', 'No validated calibration profile, identity federation scheme, exactly-once persistence guarantee or legal basis determination is supplied.']
checklist = []
for dimension, status, notes in [
    ('identity','covered','Occurrence, description revision, created item version and transport identity are distinct.'),
    ('lifecycle','covered','Description evidence states and corrections only; item lifecycle stays external.'),
    ('relationships','covered','Required item reference and optional neighbor bindings; no containment inferred from parent_ids.'),
    ('temporal','covered','Formation, observation, ingestion, precision and causal evidence are distinct.'),
    ('provenance','covered','Output-specific input influence, method and responsible participants are captured as evidence.'),
    ('ownership','covered','Role-based operator accountability and external master ownership remain explicit.'),
    ('validation','gap','Research structure is validated; executable instance rules and conformance mappings remain deferred.'),
    ('access','covered','Current externally evaluated purpose and tenant scope protect each evidence view.'),
    ('retention and deletion','covered','Description-specific disposal with external authority and minimal lawful history.'),
    ('interoperability','gap','Conceptual PROV-O, DQV and CloudEvents alignments require implementation and loss tests.'),
    ('confidence','covered','Optional value requires target, metric, evaluator and interpretation limits; no universal truth score.'),
    ('physical properties','not-applicable','An information formation occurrence has no intrinsic mass or geometry; any source observation location stays an external reference.'),
    ('capabilities and actions','covered','Six proposed description operations have authority preconditions and bounded local effects.'),
    ('source verification','gap','Selected official content accessible through web tooling; direct HTTP, hashes and latest-version assurance remain open.')]:
    checklist.append(dict(dimension=dimension,status=status,notes=notes))
result = dict(schema_version='1.0.0',model=model,sources=sources,structure=dict(bundles=bundles),functions=functions,composition=composition,service_layers=service,coverage=dict(claim='Source-grounded proposed structure for describing one agent-memory formation occurrence. Local design choices are distinguished from standards. Reviewable draft with incomplete source verification, executable conformance and independent review.',confidence='medium',checklist=checklist,known_omissions=omissions,conflicts=[],regional_assumptions=['No universal legal basis, consent rule or retention duration is assumed. Adopting jurisdictions require profile review.', 'NIST Privacy Framework 1.0 is a selected voluntary historical baseline; it is not asserted to be the latest edition.'],adversarial_checks=['A redelivered event message does not create a second formation occurrence.', 'A failed write with no created version is an activity attempt, not a formation event.', 'An input used by a batch is not automatically a derivation source for every output.', 'A high extraction confidence does not authorize recall or prove truth.', 'A correction of the event description does not create a new item version or erase history of an occurrence.', 'Retention and privacy can remove sensitive lineage; immutable revision semantics do not require perpetual retention.', 'PROV can allow simultaneous generation descriptions from different activities; no universal one-activity-per-item restriction is asserted.']))
write('codex.result.json', result)
write('codex.manifest.json', dict(contract_version='1.0.0',model_id='WM-MEM-006',provider='codex',status='complete',completed_at=NOW,output='codex.result.json',output_sha256=hashlib.sha256((HERE/'codex.result.json').read_bytes()).hexdigest(),mode='source-grounded-local-authoring',independent_external_review=False))
write('provider-attempts.json', dict(model_id='WM-MEM-006',sequence=96,policy='research/provider-policy.json',mode='single-provider-waiver',recorded_at=NOW,owner_override='Skip external passes; local source-grounded research followed by separate no-tools self-audit.',providers=[dict(provider=p,status='skipped',attempt_count=0,result_admitted=False,reason='Owner instruction under existing single-provider waiver; no external call attempted.') for p in ['claude','grok']]))
with (ROOT/'planning/VERCY-UNIFIED-MEGA-REGISTRY.csv').open(encoding='utf-8-sig',newline='') as f:
    row=next(row for row in csv.DictReader(f) if row['model_id']=='WM-MEM-006')
with (ROOT/'planning/VERCY-MODEL-RELATIONS.csv').open(encoding='utf-8-sig',newline='') as f:
    relations=[r for r in csv.DictReader(f) if any('WM-MEM-006' in v for v in r.values() if isinstance(v,str))]
context=dict(registry_record=row,relation_ledger_rows=relations,legacy_alias=row['legacy_alias'],supplement_present=(ROOT/'card-supplements/wm-mem-006-memory-formation-event.json').exists(),interpretation='No explicit ledger rows found. Parent WM-MEM-002 interpreted as required reference, not event/entity inheritance. Other links are proposals based on read registry purposes; external citations support distinctions, not registry IDs.')
write('registry-context.json',context)
(HERE/'codex.prompt.md').write_text('# WM-MEM-006 local research boundary\n\nExactly sequence 96. Writes limited to this run and its publication folder. No external providers, deployment or shared bookkeeping.\n\n## Registry context\n\n'+json.dumps(row,indent=2)+'\n\n## Known relations\n\n'+json.dumps(context,indent=2)+'\n\n## Previous-version material (non-authoritative)\n\nNo legacy alias or existing specification reference. No matching card supplement found.\n\n## Machine-gate preflight\n\nUse the repository schema, source diversity, unique IDs and complete service layers. Preserve noncanonical review state and all holds.\n',encoding='utf-8')
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-MEM-006')
(HERE/'check_sources.py').write_text(checker,encoding='utf-8')
write('source-http-checks.json',dict(model_id='WM-MEM-006',status='not-run-sandbox-blocked',method='No direct HTTP attempted under owner instruction; coordinator checker prepared.',attempt_count=0,source_count=len(sources),http_200_count=0,http_status_measured=False,sources=[dict(source_id=s['id'],url=s['url'],http_status=None,status='not-attempted',reason='Direct HTTP blocked by sandbox; coordinator run pending.') for s in sources]))
print('Serialized WM-MEM-006 only: 7 sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts, 6 functions.')
