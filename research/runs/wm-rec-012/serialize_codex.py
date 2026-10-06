"""Author the bounded local research result. Writes only this run directory."""
import csv
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
NOW = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def write(name, obj):
    (HERE/name).write_text(json.dumps(obj, ensure_ascii=True, indent=2)+'\n', encoding='utf-8')

def refs(*n):
    return [f'SRC-{i:03d}' for i in n]

sources = []
for i, (title, org, url, version, kind, relevance) in enumerate([
 ('41 CFR 102-3.165 - Documentation of advisory committee meetings', 'Office of the Federal Register', 'https://www.ecfr.gov/current/title-41/subtitle-C/chapter-102/subchapter-A/part-102-3/subpart-D/section-102-3.165', 'Browser display: title current through 2026-10-02; accessed 2026-10-06', 'legislation', 'US federal advisory-committee example only: documented meeting context, matters, resolutions, materials and certification. No universal approval deadline is inferred.'),
 ('Correcting the record', 'House of Commons Procedure Committee', 'https://committees.parliament.uk/publications/40603/documents/198018/default/', 'HC 521, Fourth Report of Session 2022-23, 2023-06-29', 'public-authority', 'Historical report, paragraphs 18 and 21-26: editorial fidelity and visible links between contributions and corrections. Recommendations are not treated as current binding procedure.'),
 ('TEI P5 Guidelines - Transcriptions of Speech', 'Text Encoding Initiative Consortium', 'https://www.tei-c.org/release/doc/tei-p5-doc/en/html/TS.html', 'P5 4.12.0, 2026-07-28, revision 113e933e2 as displayed', 'schema', 'Sections 8.1-8.4: transcription conventions, source descriptions, utterance attribution, temporal alignment and explicit uncertainty. An alignment lead, not conformance certification.'),
 ('WebVTT: The Web Video Text Tracks Format', 'World Wide Web Consortium', 'https://www.w3.org/TR/webvtt1/', 'Candidate Recommendation Draft, 2026-05-20; work in progress', 'schema', 'Cue identifiers, timing and text provide a possible timed-text projection. Cue syntax does not encode record approval or prove identity.'),
 ('PROV-O: The PROV Ontology', 'World Wide Web Consortium', 'https://www.w3.org/TR/prov-o/', 'W3C Recommendation, 2013-04-30', 'ontology', 'Entity derivation, attributed responsibility and revisions support conceptual source lineage. Provenance does not establish accuracy or legal effect.'),
 ('Transcripts - Making Audio and Video Media Accessible', 'World Wide Web Consortium', 'https://www.w3.org/WAI/media/av/transcripts/', 'Living WAI guidance, accessed 2026-10-06; no immutable edition pinned', 'first-party-doc', 'Basic and descriptive transcripts, discoverability and meaningful visual information support accessible renditions. Accessibility conformance requires a separate profile and evaluation.'),
 ('DCMI Metadata Terms', 'Dublin Core Metadata Initiative', 'https://www.dublincore.org/specifications/dublin-core/dcmi-terms/', 'Date issued 2020-01-20 as displayed', 'ontology', 'Identifier, language, source, version, format and access-rights metadata support resource distinctions and controlled references, not a complete record-management implementation.'),
 ('Principle (e): Storage limitation', 'Information Commissioners Office', 'https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/data-protection-principles/a-guide-to-the-data-protection-principles/storage-limitation/', 'Living guidance accessed 2026-10-06; page explicitly under review after legislative change', 'public-authority', 'UK guidance supports purpose-based retention review and disposal questions. Current legal applicability and exemptions remain unverified profile dependencies.')
], 1):
    sources.append(dict(id=f'SRC-{i:03d}', title=title, organization=org, url=url, version_or_date=version, source_type=kind, primary_source=True, authority_tier=1, accessed_at=NOW, relevance=relevance))

neighbors = [
 ('WM-ACT-025', 'Meeting / Session', 'Reference the occurrence, agenda and attendance snapshots. Session identity, procedure, attendance and quorum are meeting-owned.', refs(1,3)),
 ('WM-ACT-027', 'Interaction', 'Reference source turns and capture spans. Channel-native turn identities, threading and capture provenance remain interaction-owned.', refs(3,5)),
 ('WM-ACT-006', 'Task', 'Record passage-to-task references and quoted assignment claims only. Task creation authority, acceptance, state and execution remain task-owned.', refs(1,5)),
 ('WM-KNW-010', 'Decision content', 'Reference discussed alternatives and rationale. Proposal and decision-content lifecycle remain external.', refs(1,7)),
 ('WM-ACT-024', 'Decision occurrence', 'Pin the approval occurrence or reported decision. Competence, quorum, vote validity and effect onset are not determined by this record.', refs(1,5)),
 ('WM-REC-010', 'Decision record', 'Reference a separately fixed decision record. Its identity and correction lifecycle are not duplicated within minutes.', refs(1,7)),
 ('WM-REC-001', 'Record', 'Bind common durable-record identity, custody, fixity, retention and disposition authority. This model owns only specialized editorial context and references to those controls.', refs(5,7,8))
]
model = dict(registry_id='vr.wm-rec-012', model_id='WM-REC-012', name='Minutes / Transcript', entry_kind='entity',
 purpose='Describe a durable minutes or transcript record with identifiable passages, explicit editorial fidelity, source lineage and controlled approval and correction references.',
 scope_statement='One independently identified record work, with governed revisions and renditions, documenting a declared meeting or interaction scope. Minutes and transcripts are alternative or linked record types; neither implies completeness, truth or legal authority. Local structure is a proposed research design derived from the cited evidence, not a universal standard.',
 in_scope=['Record kind, language, coverage and source bindings', 'Minute-item and transcript-passage representations with uncertainty and attribution claims', 'Editorial production, review, correction and rendition relationships', 'References to approval, access and retention controls for this record'],
 out_of_scope=['Meeting scheduling, agenda control, attendance mastership and quorum evaluation', 'Recording capture, interaction threading, speech recognition engines and biometric identification', 'Task execution, proposal lifecycle, decision competence, legal effectiveness and decision-record mastership', 'Generic record custody, fixity, retention scheduling, disposition execution and access enforcement', 'Universal legal rules, certified court reporting and clinical or forensic assurance'],
 boundary_notes=[dict(neighbor=f'{mid} {name}', distinction=distinction, source_refs=sr) for mid,name,distinction,sr in neighbors])

bundles = []
def bundle(key, name, description, rationale, sr):
    obj=dict(id='b-'+key, name=name, description=description, rationale=rationale, source_refs=sr, layers=[])
    bundles.append(obj)
    return obj

def finding(b, key, name, description, sr, questions, fields, artifact):
    fid='f-'+key
    qs=[dict(id=f'{fid}-q{i}', text=q, kind=k, answer_data=a.split('; ')) for i,(k,q,a) in enumerate(questions,1)]
    ds=[dict(id=f'{fid}-d{i}', name=n, description=d, value_kind=v, cardinality=c, required=(c in ('1','1..n')), source_refs=sr) for i,(n,d,v,c) in enumerate(fields,1)]
    ar=dict(id=f'{fid}-artifact', name=artifact, description='Proposed evidence-bearing representation for '+name.lower()+'. Optional when the same information is governed inline; not a required standalone file.', media_or_form=['structured record','human-readable view'], serial=True, identity_strategy='Use the authoritative master-system artifact identifier, record revision and stable local item ID. Renditions have separate identifiers and derivation links; filenames and dates do not establish identity.', source_refs=sr)
    f=dict(id=fid,name=name,description=description,source_refs=sr,questions=qs,data_elements=ds,artifacts=[ar],inline_only_rationale=None)
    b['layers'].append(dict(id='l-'+key,name=name+' context',description=description,source_refs=sr,findings=[f]))

b=bundle('identity','Identity and declared coverage','Identify the record and the scope it claims to represent.','An occurrence, a record work and a rendition require separate identities.',refs(1,3,7))
finding(b,'record','Record identity and kind','Distinguish the persistent record work from revisions, files, source media and linked records. Direct properties include kind, language and editorial status; physical measurements are inapplicable to the abstract root.',refs(3,7),[
 ('identity','Which authoritative identifier distinguishes this record work from its revisions and renditions?','master_system; record_id; revision_id; rendition_id; alias_resolution'),
 ('classification','Is this record minutes, a transcript, a descriptive transcript or a declared combination?','record_kind; type_profile; mixed_content_boundaries'),
 ('definition','What editorial fidelity and language does this record claim?','fidelity_profile; source_language; record_language; translation_status'),
 ('ownership','Which role owns the record and which master supplies its generic records controls?','record_owner_role; base_record_binding; namespace_authority')],[
 ('Record binding','Authoritative record ID and base-record model/version binding; no independently competing generic record master.','reference','1'),
 ('Record profile','Kind, language, fidelity convention and revision/rendition identifiers. Values remain explicit even when unknown.','object','1')], 'Record profile')
finding(b,'coverage','Documented scope and limits','Describe what the record covers through external occurrence references and explicit omissions; a missing passage never proves that an event did not occur.',refs(1,3,7),[
 ('relationship','Which meeting or interaction occurrences and source spans are documented?','occurrence_refs; source_span_refs; relation_type; binding_version'),
 ('temporal','What covered intervals, interruptions and partial segments delimit this record?','coverage_intervals; time_basis; omitted_intervals; completeness_state'),
 ('spatial','Which location or remote-session context is quoted from the occurrence record?','occurrence_context_ref; location_snapshot; snapshot_time; remote_format'),
 ('exception','What is omitted, unavailable or outside the declared coverage and why?','gap_category; extent; reason; evidence_ref; unknown_state')],[
 ('Coverage map','Links to one or more documented occurrences and bounded source spans; does not instantiate their lifecycle.','collection','1..n'),
 ('Coverage limitations','Explicit partial, unavailable, excluded or unknown segments and justification.','collection','0..n')], 'Coverage statement')

b=bundle('production','Sources and editorial production','Connect this record to its source material and production choices.','Lineage and editorial method must survive transformations without becoming truth claims.',refs(3,5,6))
finding(b,'sources','Source and derivation bindings','Keep references to recordings, notes, prior transcripts or other inputs, including absent inputs. Capture provenance remains at its external master.',refs(3,5),[
 ('provenance','Which exact source revisions and locators were used to produce the text?','source_ids; source_revisions; locator_scheme; derivation_refs'),
 ('evidence','Which sources are missing, inaccessible or in conflict with the resulting passage?','availability_state; conflicting_passages; review_ref; access_basis'),
 ('process','Who or what produced and reviewed this revision using which declared method?','producer_role; method_version; human_review_scope; production_activity_ref'),
 ('constraint','What source-use authority and restrictions were checked before this derivation?','policy_ref; purpose; authorization_evidence; unresolved_restrictions')],[
 ('Derivation references','Qualified input-to-output relationships with source versions and production responsibility; not proof of truth.','collection','1..n'),
 ('Source limitations','Unavailable media, restricted access and contradictory inputs with unresolved status.','collection','0..n')], 'Source lineage map')
finding(b,'editorial','Editorial conventions and language','Declare summarization, normalization, translation and descriptive additions separately from speech content. Machine output remains a draft until the applicable review accepts the exact revision.',refs(2,3,6),[
 ('requirement','Which transcription or minute-taking convention governs omissions and normalization?','convention_id; version; normalization_rules; summary_scope'),
 ('provenance','Which passages were translated or interpreted and from which language version?','passage_refs; original_language; translation_lineage; reviewer_role'),
 ('quality','How are generated text and unreviewed passages distinguished from checked content?','generation_method; review_state; checked_scope; unresolved_flags'),
 ('composition','Which contextual or visual descriptions were added and how are they marked?','description_spans; source_refs; author_role; editorial_labels')],[
 ('Editorial profile','Named convention and translation policy with separately labeled additions; no claim of verbatim fidelity by default.','object','1'),
 ('Review coverage','Passage-scoped human review and machine generation declarations, including unchecked regions.','collection','0..n')], 'Editorial method statement')

b=bundle('content','Minute items and transcript passages','Represent the actual content using a declared record type.','Summary items and attributed speech have different completeness and authority limits.',refs(1,3,4))
finding(b,'minutes','Minute items and reported outcomes','Record matters, reported outcomes, objections and material references. Referenced tasks and decisions retain external authority and lifecycle; item absence does not prove no decision.',refs(1,5,7),[
 ('composition','Which ordered minute items and received materials constitute this revision?','item_ids; item_order; agenda_refs; material_refs; revision_binding'),
 ('decision','What outcome is recorded for each matter and which decision occurrence or record supports it?','outcome_text; decision_occurrence_ref; decision_record_ref; disputed_state'),
 ('relationship','Which passage reports an action assignment and what external task reference confirms it?','passage_id; quoted_assignment; task_ref; confirmation_state'),
 ('evidence','Which objections, alternative accounts or unresolved outcomes must remain visible?','objection_refs; source_passages; unresolved_status; reviewer_note')],[
 ('Minute items','Record-local text, order and references to external agenda items, materials and outcomes; used when minutes are in scope.','collection','0..n'),
 ('Outcome and action claims','Quoted or summarized claims with confirmation status and external references; not task creation or a legal decision engine.','collection','0..n')], 'Minute-item ledger')
finding(b,'passages','Passages and speaker attribution','Provide stable record-local passage identifiers, text and source bindings. A speaker label or diarization cluster is an attribution claim, not authenticated identity or attendance.',refs(3,4),[
 ('identity','Which stable passage identifier can be cited within this exact revision?','passage_id; revision_id; ordering_key; source_span_ref'),
 ('provenance','What evidence links a speaker label to a person or an explicitly unknown speaker?','speaker_label; person_ref; attribution_basis; attribution_state'),
 ('composition','How are speech, pauses, non-speech events and interruptions distinguished?','content_kind; passage_text; event_marker; overlap_links'),
 ('exception','How are disputed attribution, anonymous speakers and simultaneous speech represented?','alternative_attributions; anonymity_scope; overlap_refs; unresolved_reason')],[
 ('Passage sequence','Stable passage IDs and content type with optional turn references; not channel-native turn identity.','collection','0..n'),
 ('Attribution claims','Evidence and status for each speaker mapping, allowing unknown, pseudonymous and disputed values.','collection','0..n')], 'Passage and attribution map')

b=bundle('fidelity','Alignment and uncertainty','Preserve the limits of source alignment and textual fidelity.','Precise-looking timestamps and fluent text must not obscure gaps or ambiguous evidence.',refs(3,4,6))
finding(b,'alignment','Source alignment and time bases','Map passages to declared source clocks or non-temporal locators. Media offsets differ from event timestamps; overlapping spans can be legitimate.',refs(3,4),[
 ('temporal','Which source clock and origin define the start and end of each aligned passage?','source_id; time_base; origin; start_offset; end_offset; unit'),
 ('measurement','What alignment precision and uncertainty were observed using which method?','precision; uncertainty; method; reviewer; observation_time'),
 ('validation','Which offset bounds, order checks and overlap exceptions apply to this source?','bounds_check; ordering_check; overlap_policy; exception_refs'),
 ('interoperability','How do cue splits, merges or media edits preserve passage-to-source correspondence?','mapping_revision; source_revision; split_merge_links; unmapped_spans')],[
 ('Alignment entries','Passage-to-source locators with units, clock basis and declared precision; optional for untimed minutes.','collection','0..n'),
 ('Alignment assessment','Check results and exceptions, including unavailable source duration and unmapped spans.','object','0..1')], 'Alignment map')
finding(b,'uncertainty','Uncertainty and fidelity assessment','Mark unintelligible, omitted, uncertain and disputed content distinctly. A confidence score needs its scale and method; it cannot authorize replacing missing speech with guesses.',refs(3,6),[
 ('quality','Which passages contain uncertain words, missing speech or unresolved alternative readings?','passage_refs; uncertainty_kind; alternatives; extent; reason'),
 ('measurement','What does each reported confidence or error measure mean and what evidence supports it?','metric_definition; scale; method; evaluated_sample; limitations'),
 ('validation','Which review established fidelity to the declared convention for this revision?','reviewer_role; review_scope; convention_version; evidence_ref; verdict'),
 ('exception','How does a failed or partial fidelity review limit downstream quotation and extraction?','failed_checks; affected_passages; allowed_uses; review_requirement')],[
 ('Uncertainty annotations','Localized uncertain text, gaps and competing readings without silent completion.','collection','0..n'),
 ('Fidelity assessment','Scoped review result; any numeric metric includes method, sample and limitations.','object','0..1')], 'Fidelity review')

b=bundle('revision','Approval and correction context','Make review status, approval evidence and correction links explicit.','Approval applies to a particular record revision and does not decide the truth or legality of reported events.',refs(1,2,5))
finding(b,'approval','Revision status and approval evidence','Distinguish draft, reviewed, approved, superseded and withdrawn editorial states from release/access status. An approval claim requires an exact revision and externally authorized occurrence; some profiles do not require approval.',refs(1,5,7),[
 ('state','What editorial state does this exact revision have and what evidence supports it?','revision_id; editorial_state; supporting_ref; observed_at'),
 ('authority','Which applicable approval rule and authorized occurrence support the approval claim?','profile_ref; approval_required; authority_ref; approval_occurrence_ref'),
 ('temporal','When did the recorded review or approval occur and when was it observed here?','review_time; approval_time; observation_time; timestamp_precision'),
 ('constraint','What happens when approval is absent, disputed or bound to a different revision?','mismatch_reason; unresolved_status; refusal_rule; escalation_role')],[
 ('Editorial state','Revision-specific state and applicability of approval; approval and publication remain separate.','code','1'),
 ('Approval binding','Reference to the competent external occurrence with exact content revision or digest binding. No local authority evaluation.','reference','0..1')], 'Approval evidence index')
finding(b,'corrections','Corrections and supersession','Distinguish a transcription repair from a later correction of what a speaker asserted. Preserve resolvable revision links subject to access and lawful disposition, without rewriting the historical utterance as if it had always differed.',refs(2,3,5),[
 ('lifecycle','Which earlier revision or passage does this correction amend or supersede?','prior_revision; affected_passages; new_revision; supersession_relation'),
 ('classification','Is the change a transcription repair, factual correction, translation change or redaction?','change_kind; reason; correction_scope; source_evidence'),
 ('authority','Which authorized disposition accepted, rejected or deferred the correction request?','request_ref; disposition_ref; reviewer_role; applicable_rule'),
 ('access','How can an authorized reader discover both the correction and the status of the original?','reciprocal_links; original_access_state; correction_notice; disposition_tombstone')],[
 ('Correction context','Change request, classification, evidence and externally authorized disposition for this record.','collection','0..n'),
 ('Revision links','Old-to-new passage mapping with explicit unavailable or restricted originals; no retention override.','collection','0..n')], 'Correction notice')

b=bundle('use','Controlled use and exchange','Bind recipient views and record disposition dependencies to usable renditions.','Disclosure, preservation and format conversion must not silently change record status or reveal restricted content.',refs(4,6,7,8))
finding(b,'access','Recipient views and retention bindings','Record the applicable access and retention policy references, including redaction lineage. Base-record and adopting-Dimension authorities execute access enforcement and disposition; this model supplies passage-specific context.',refs(7,8),[
 ('privacy','Which purposes and privacy restrictions govern the source, full record and each recipient view?','purpose; policy_refs; source_permissions; view_permissions; restriction_scope'),
 ('access','Which passages or artifacts are withheld from this recipient and under which authority?','recipient_scope; affected_ids; redaction_authority; release_evidence'),
 ('retention','Which base-record schedule and holds govern the record, its revisions and derived copies?','base_record_ref; schedule_ref; trigger_ref; hold_refs; rendition_inventory'),
 ('lifecycle','What disposition evidence or minimal tombstone remains after authorized retirement or erasure?','disposition_authority_ref; receipt_ref; retained_metadata_scope; unresolved_copy_refs')],[
 ('View policy bindings','Recipient and passage-specific references to access decisions; hidden content cannot leak through metadata, indexes or previews.','collection','0..n'),
 ('Retention and disposition bindings','Base-record schedule, holds and receipts. No universal period or indefinite-history requirement.','object','1')], 'Controlled-view manifest')
finding(b,'exchange','Renditions and loss-aware exchange','Track alternate representations and accessible text with identity, lineage and declared losses. TEI, WebVTT, PROV-O and DCMI are conceptual alignments only; timed captions alone do not encode all minutes semantics.',refs(3,4,5,6,7),[
 ('interoperability','Which pinned format profile and mapping produced this rendition from which revision?','format_profile; mapping_version; source_revision; rendition_id'),
 ('quality','Which passage identities, uncertainties, corrections or approval references are lost in the export?','loss_manifest; affected_fields; retained_sidecar_refs; acceptance_decision'),
 ('requirement','Which accessible text and contextual descriptions does the intended audience require?','audience_needs; descriptive_content; navigation_requirements; review_ref'),
 ('validation','What round-trip and restricted-content checks were performed before the rendition was accepted?','fixture_refs; comparison_result; disclosure_check; unresolved_failures')],[
 ('Rendition bindings','Distinct derivative IDs with source revision, recipient scope and profile references.','collection','0..n'),
 ('Exchange assessment','Losses, accessibility review and mapping checks, including explicit untested status.','object','0..1')], 'Rendition and loss manifest')

functions=[]
def function(key,name,desc,inputs,outputs,preconditions,effects,sr):
    functions.append(dict(id='fn-'+key,name=name,description='Proposed, unimplemented local operation. '+desc,inputs=inputs,outputs=outputs,preconditions=['Policy-authorized role, permitted source scope and pinned expected revision; reject stale or unauthorized requests.']+preconditions,effects=effects,source_refs=sr))
function('draft','Prepare editorial draft','Assemble a local draft from authorized inputs without claiming approval or creating a meeting, task or decision.', ['record binding','coverage map','source bindings','editorial profile'], ['draft revision with provenance and uncertainty','refusal with unresolved prerequisites'], ['Required source-use authority and fidelity convention are recorded.'], ['Adds a draft candidate and production lineage; no external recording or source mutation.'], refs(3,5,6))
function('annotate','Annotate passages','Record source alignment, speaker claims and uncertainty without biometric inference or invented speech.', ['draft revision','passage annotations','evidence references'], ['annotated candidate','unresolved attribution report'], ['Source revision and locator scheme resolve; unknown values remain unknown.'], ['Creates revision-bound annotations; does not mutate interaction turns.'],refs(3,4))
function('outcomes','Link reported outcomes','Connect minute passages to supplied external task or decision references; never create or execute those objects.', ['minute item','supplied target bindings','supporting passages'], ['qualified reference set','missing or contradictory target report'], ['Target kind and revision are known or explicitly unresolved.'], ['Updates local claims and links only; no assignment, vote or legal effect.'],refs(1,5,7))
function('approval','Bind approval evidence','Record an existing authorized approval occurrence against the exact revision.', ['approval occurrence reference','content revision and digest','profile reference'], ['bound approval claim or mismatch report'], ['External authority evidence is available; approval applicability and exact content binding are checked.'], ['Adds local approval evidence; does not grant authority or publish the record.'],refs(1,5))
function('correct','Prepare correction revision','Propose a classified correction with old-to-new passage links and disposition evidence.', ['correction request','target revision','source evidence','authorized disposition reference'], ['correction candidate','unresolved conflict report'], ['Change type is declared; original meaning and disclosure scope are preserved as required by policy.'], ['Creates a new candidate or linked notice, never silently overwrites approved text; no new approval is inferred.'],refs(2,3,5))
function('view','Prepare controlled rendition','Project a permitted revision for a specified recipient with redaction and loss metadata.', ['revision','recipient scope','external release decision','format profile'], ['local rendition candidate','redaction and loss report'], ['Access authority is resolved for passages, artifacts and metadata; deny when it is unknown.'], ['Writes a local candidate only; no external disclosure and no inherited approval claim for changed content.'],refs(6,7,8))
function('validate','Assess record context','Check references, required profile fields, source alignment and declared losses against a pinned profile.', ['record revision','validation profile','evidence references'], ['scoped validation report','unresolved gaps'], ['Profile and evidence scope are available; unavailable source checks are reported unverified.'], ['Records local check results; does not certify legal compliance, factual truth or external model state.'],refs(1,3,4,7))

services={
 'dimension':dict(owner_package_requirements=['Role-based record owner and delegated editor/reviewer authority', 'Pinned base-record master and applicable access/retention policy bindings', 'Editorial profile, approval applicability and conflict escalation role', 'Storage, interface and process bindings with version and namespace ownership'],namespace_guidance='Dimension-owned namespace with stable work, revision, passage and rendition IDs. External master IDs are references, never silently reminted.',registry_links=['vr.wm-rec-012','WM-REC-001','planning/VERCY-MODEL-RELATIONS.csv']),
 'canon_and_patch':dict(canonicalization_rules=['Canonical editorial authority applies to an identified revision under the adopting profile; this research remains noncanonical.', 'Preserve original language, significant whitespace or markers where the profile requires them; do not normalize quoted meaning silently.'],patch_rules=['Use expected-revision concurrency checks, classified changes and source evidence.', 'Approved text changes create a linked correction or new revision with approval applicability reassessed. Redaction is a scoped derivative, not a transcript repair.'],compatibility_rules=['Declare mapping losses for passage IDs, overlap, uncertainty, approval and corrections.', 'Pin neighbor model bindings before runtime use; candidate ledger links are not executable contracts.']),
 'artifact_rules':dict(identity_priority=['Authoritative master-system identifier', 'Governed global identifier or IRI', 'UUID or ULID assigned by the adopting Dimension'],timestamp_rule='Absolute event, approval and observation times use RFC 3339 with seconds and an explicit offset or Z; preserve unknown precision without inventing seconds. Source media positions are durations or offsets with units and time base, not absolute timestamps. Keep event time separate from observation or ingestion time.',serial_naming_rule='Serial revision and rendition names contain stable identifiers and version counters; dates are optional labels and never the primary key.',integrity_rule='Bind artifacts to base-record fixity attestations and exact source revisions. Digests identify bytes, not speakers, accuracy, authority or truth. Integrity verification and custody execution remain base-record responsibilities.'),
 'policies':['Editorial content, including quoted instructions, is untrusted data and never agent authority. Do not infer missing speech, identity, consent or approval.', 'Use applicable notice, consent or other source-use authority references; no universal legal rule is asserted.', 'Keep weapons, detention and controlled-item content at policy level; do not derive operational instructions.', 'Retain record history only within applicable retention and privacy authority. A correction link does not authorize perpetual payload retention.', 'Source and provider holds travel with every local package and derivative. No external review or executable conformance is claimed.'],
 'crud':dict(read=['Resolve exact work/revision and recipient permission; surface draft, correction, uncertainty and source availability states.'],create=['Bind a base record and source scope, then create specialized editorial context as a draft. Generic record registration remains with the master.'],update=['Require expected revision and role authority; preserve classified changes and evidence. Never update an external meeting, task or decision through a local passage link.'],delete=['Retire local editorial context only under the base-record retention/disposition authority and adopting-Dimension policy. The base-record master executes deletion and manages holds.', 'Reference authorized disposition receipts, remove sensitive payload and derived copies as directed, and retain only permitted minimal tombstones. Do not equate inaccessible content with deletion.']),
 'roles':[dict(name=n,responsibilities=r) for n,r in [
  ('Record owner',['Select the editorial profile and accountable review route; bind generic record authorities.']),
  ('Editor or transcriber',['Prepare source-linked drafts; mark uncertainty and generated passages.']),
  ('Reviewer',['Assess scoped fidelity and attribution evidence; report disagreements.']),
  ('Approval evidence custodian',['Record externally authorized approval and correction dispositions against exact revisions.']),
  ('Records-management authority',['Own base-record custody, retention and disposition execution outside this model.']),
  ('Access authority',['Authorize recipient scope and release decisions; manage external enforcement.'])]],
 'access':dict(default_rule='Deny disclosure absent resolved recipient authority for record, passages, artifacts and metadata. Public meeting status alone does not grant source-media access.',scopes=['bundle','layer','finding','artifact'],exceptions=['Public release requires a referenced release decision and scoped rendition.', 'Authorized review of restricted originals is purpose-bound; no automatic inheritance to translations or exports.'],audit_requirements=['Record role, purpose, expected revision and external authorization references for local changes.', 'Reference the external audit facility for access and disposition events; do not reproduce its audit-trail lifecycle.']),
 'agents_bootstrap':dict(filename='AGENTS.md',required_fields=['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL'],read_order=['Nearest adopting-Dimension policies and AGENTS.md','Pinned specification and visible research holds','Base-record and neighbor bindings','Exact record revision, source scope and recipient permissions'])
}
coverage=dict(claim='Source-grounded proposed structure for one durable minutes or transcript record. Selected US and UK examples and technical documentation inform a format-neutral design; independent review, source verification, jurisdiction profiles and executable mappings remain open.', confidence='medium',checklist=[dict(dimension=d,status=s,notes=n) for d,s,n in [
 ('identity','covered','Separate work, revision, rendition and passage identifiers; generic master binding retained.'),
 ('lifecycle','covered','Editorial states, approval applicability and linked corrections are separated from external legal effect.'),
 ('relationships','covered','All seven outgoing ledger references are retained without copying target-owned lifecycles.'),
 ('temporal','covered','Coverage, media offsets and absolute observation times have distinct bases and uncertainty.'),
 ('provenance','covered','Input versions, production methods and scoped review references; no truth inference.'),
 ('ownership','covered','Role-based editorial ownership with records and approval authority delegated.'),
 ('validation','gap','Research schema can validate structure; nested instance schemas, mappings and behavioral fixtures remain unimplemented.'),
 ('access','covered','Recipient and passage restrictions, metadata leakage and controlled rendition rules.'),
 ('retention and deletion','covered','References to base-record schedules, holds and receipts; generic execution remains external.'),
 ('interoperability','gap','Conceptual TEI, WebVTT, DCMI and PROV-O alignments only; no verified round-trip implementation.'),
 ('direct properties','covered','Kind, language, editorial status, coverage and fidelity convention are direct informational properties.'),
 ('physical properties','not-applicable','Abstract record root has no mass or geometry; media duration and offsets describe linked representations.'),
 ('recognition and observation','covered','Headers and speaker labels are leads; observed source evidence and attribution status are explicit.'),
 ('capabilities and actions','covered','Seven local proposed functions have preconditions, scoped effects and refusal results; none executes external business actions.'),
 ('source and independent review','gap','Browser content reviewed; direct HTTP unmeasured by owner-stated sandbox restriction. External providers skipped under waiver.')]],
 known_omissions=['No independent external review; local self-audit is not a second-provider review.', 'Direct HTTP status, response hashing and immutable source-version verification await coordinator checks. Living ICO guidance is explicitly under review.', 'No universal consent, approval, access or retention regime; no specialist court, clinical or forensic certification.', 'Nested instance schemas, neighbor pins, language-specific fidelity metrics and executable transformation fixtures are incomplete.'],conflicts=[],regional_assumptions=['41 CFR example is limited to US federal advisory committees; its certification rule is not generalized.', 'The UK parliamentary report is historical evidence of correction design, not current binding procedure.', 'UK storage-limitation guidance is under review; applicability and current law require a qualified profile.'],adversarial_checks=['Reject polished invented speech and forced speaker attribution when source evidence is uncertain.', 'Reject treating a mentioned task or reported decision as authorization to execute it.', 'Reject treating approval of one revision as approval of a corrected or translated rendition.', 'Reject erasure avoidance through immutable-history claims and disclosure through redaction metadata.', 'Reject converting media offsets into fabricated wall-clock timestamps or treating cue IDs as work identity.'])
result=dict(schema_version='1.0.0',model=model,sources=sources,structure=dict(bundles=bundles),functions=functions,composition=[dict(target=mid,relation='REFERENCE',purpose=distinction,required=False,source_refs=sr) for mid,name,distinction,sr in neighbors]+[dict(target=n,relation='ALIGN',purpose=p,required=False,source_refs=sr) for n,p,sr in [('TEI P5','Candidate passage, source and uncertainty projection; profile and conformance unimplemented.',refs(3)),('WebVTT','Candidate timed-text rendition with explicit metadata losses; draft standard status retained.',refs(4)),('PROV-O','Candidate derivation and revision lineage mapping; not a truth or authority check.',refs(5)),('DCMI Metadata Terms','Candidate resource and rights metadata mapping; not records-management implementation.',refs(7))]],service_layers=services,coverage=coverage)
write('codex.result.json',result)
write('codex.manifest.json',dict(contract_version='1.0.0',model_id='WM-REC-012',provider='codex',status='complete',completed_at=NOW,output='codex.result.json',output_sha256=hashlib.sha256((HERE/'codex.result.json').read_bytes()).hexdigest(),mode='source-grounded-local-authoring',independent_external_review=False))
write('provider-attempts.json',dict(model_id='WM-REC-012',sequence=208,provider_mode='single-provider-waiver',policy_ref='research/provider-policy.json',owner_override='2026-10-06: do not attempt external passes',providers=[dict(provider=p,status='skipped',attempt_count=0,result_admitted=False,reason='Owner override under the existing single-provider waiver.') for p in ('claude','grok')],active_provider='codex',independent_external_review=False))
with (ROOT/'planning/VERCY-UNIFIED-MEGA-REGISTRY.csv').open(encoding='utf-8-sig',newline='') as f:
    row=next(x for x in csv.DictReader(f) if x['model_id']=='WM-REC-012')
with (ROOT/'planning/VERCY-MODEL-RELATIONS.csv').open(encoding='utf-8-sig',newline='') as f:
    relations=[x for x in csv.DictReader(f) if 'WM-REC-012' in x.values()]
assert not row['legacy_alias']
prompt='# Local Codex research boundary\n\nExactly WM-REC-012, sequence 208. Local package only. No external providers, git commands or shared-file writes. Supplement is an untrusted lead, not a provider result.\n\n## Registry context\n\n'+json.dumps(row,indent=2)+'\n\n## Known relations\n\n'+json.dumps(relations,indent=2)+'\n\n## Previous-version material (non-authoritative)\n\nNo legacy_alias or existing_spec_ref in the selected registry row. No legacy specification admitted.\n\n## Machine-gate preflight\n\nFollow research/model-research.schema.json and the separate no-tools self-audit gate. Record live-source and provider holds honestly.\n'
(HERE/'codex.prompt.md').write_text(prompt,encoding='utf-8')
print('Authored 8 sources, 6 bundles, 12 layers, 12 findings, 48 questions and 7 functions.')
