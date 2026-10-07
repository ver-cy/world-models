"""Serialize the locally researched WM-SPC-004 proposal; no external calls."""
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
def write(name, value):
    (HERE/name).write_text(json.dumps(value, ensure_ascii=True, indent=2)+'\n', encoding='utf-8')
def refs(*numbers):
    return [f'SRC-{n:03d}' for n in numbers]

source_rows = [
('SEH 3.0 NASA Program/Project Life Cycle','National Aeronautics and Space Administration','https://www.nasa.gov/reference/3-0-nasa-program-project-life-cycle/','Systems Engineering Handbook web chapter; retrieved 2026-10-07; cited framework includes historical NPR versions','first-party-doc','Programme/project distinction, review gates, extension and closeout. Selected chapter sections read; not a current mandatory directive.'),
('SEH 6.0 Crosscutting Technical Management','National Aeronautics and Space Administration','https://www.nasa.gov/reference/6-0-crosscutting-technical-management/','Systems Engineering Handbook web chapter; retrieved 2026-10-07','first-party-doc','Requirements, interfaces, risk, configuration and technical data management; selected sections read.'),
('ECSS-E-ST-70C Ground systems and operations','European Cooperation for Space Standardization','https://ecss.nl/wp-content/uploads/standards/ecss-e/ECSS-E-ST-70C31July2008.pdf','31 July 2008; selected sections 4, 5, 6.7 and Annex C','standard','Ground systems, operations roles and concept, validation and post-operational data access; historical edition alignment only.'),
('Toolkit on Good Registration Practices','United Nations Office for Outer Space Affairs','https://www.unoosa.org/res/oosadoc/data/documents/2025/stspace/stspace95_0_html/st_space_095E.pdf','ST/SPACE/95, 2025; indexed excerpt only','public-authority','Limited support: Article IV registration information is submitted for objects a State carries on its registry. Full text browser open failed; legal applicability unverified.'),
('Satellite regulation and coordination','International Telecommunication Union','https://www.itu.int/en/mediacentre/backgrounders/Pages/Regulation-of-Satellite-Systems.aspx','Undated backgrounder retrieved 2026-10-07; discusses WRC-19 and WRC-23','public-authority','International coordination and notification by national administrations; MIFR frequency assignment status. No universal coordination or licensing shortcut.'),
('Orbit Data Messages','Consultative Committee for Space Data Systems','https://ccsds.org/Pubs/502x0b3e1.pdf','CCSDS 502.0-B-3, April 2023, e1 URL; catalogue points to e2 with May 2023 metadata','standard','Orbit exchange metadata, object references, reference frames and time systems; selected PDF content read. Later errata and exact current edition unresolved.'),
('Space Debris Mitigation Guidelines of the United Nations Committee on the Peaceful Uses of Outer Space','United Nations Office for Outer Space Affairs','https://www.unoosa.org/documents/pdf/spacelaw/sd/COPUOS_space_debris_mitigation_guidelines.pdf','Compendium summary of 2007 guidelines; indexed excerpt only; summary date not established','public-authority','Voluntary guideline themes covering debris, accidental collision and post-mission persistence. Full browser retrieval failed; not a universal legal rule or disposal deadline.'),
('SEH 5.0 Product Realization','National Aeronautics and Space Administration','https://www.nasa.gov/reference/5-0-product-realization/','Systems Engineering Handbook web chapter; retrieved 2026-10-07','first-party-doc','Verification against specifications, validation against expectations and transition evidence; selected chapter content read.')
]
sources = [dict(id=f'SRC-{i:03d}', title=t, organization=o, url=u, version_or_date=v, source_type=k, primary_source=True, authority_tier=1, accessed_at=NOW, relevance=r) for i,(t,o,u,v,k,r) in enumerate(source_rows,1)]

model = dict(registry_id='vr.wm-spc-004',model_id='WM-SPC-004',name='Satellite Mission / Programme',entry_kind='aggregate',
purpose='Describe one governed satellite undertaking, its objectives, participants, baselines, decision evidence and continuing obligations.',
scope_statement='A logical mission or programme aggregate with a persistent undertaking identity and an explicit undertaking_kind. A programme and each constituent mission have different records and identifiers; a mission may be standalone. The aggregate owns its membership assertions and governance evidence, while physical spacecraft, payloads, facilities, observations and operational systems retain their own masters. Proposed local record operations do not control spacecraft.',
in_scope=['Mission or programme identity, hierarchy, purpose, governance and resource commitments','Time-qualified participant references, requirements and interface baselines, review and operational assurance evidence','Regulatory evidence references, mission-level performance assertions, safety obligations and record closeout'],
out_of_scope=['Physical spacecraft and orbit master records, orbit propagation and hardware configuration execution','Payload product processing, observation master data, command generation or transmission, manoeuvre and collision-avoidance execution','Launch execution, licence issuance, legal liability determination, spectrum assignment and financial accounting','Weapon functionality, targeting, restricted technical procedures and control-system credentials'],
boundary_notes=[
dict(neighbor='WM-SPC-001 Space Object / Orbit',distinction='Registry CONTAINS is represented by conditional COMPOSE membership references. Membership is neither ownership nor physical containment. Registry parent_ids does not establish inheritance: an undertaking is not an orbital object. Space-object lifecycle and orbital measurements remain delegated.',source_refs=refs(1,3,6)),
dict(neighbor='WM-SPC-004 programme and mission instances',distinction='A kind discriminator separates programme governance from mission delivery. Programme-to-mission links use separate identity and time-qualified membership, without cloning child governance or collapsing all child phases into one state.',source_refs=refs(1)),
dict(neighbor='Payload, ground facility and observation/product masters',distinction='The undertaking records participation and delivery evidence links; it does not own payload calibration, facility operation or scientific product truth.',source_refs=refs(2,3,8)),
dict(neighbor='Regulatory authority, operator, sponsor and registering State',distinction='Role references are distinct and time scoped. A registration entry or spectrum filing is evidence with limited scope, not universal mission authorization or proof of ownership.',source_refs=refs(4,5))])

# Each tuple is an independently answerable finding, followed by typed questions.
rows = [
('mandate','Mandate and governance','identity','Undertaking identity',refs(1),
'Keep mission and programme identities separate and reconcile aliases without merging by spacecraft name. A pre-launch or cancelled undertaking remains representable.',
[
('identity','Which master record identifies this undertaking independently of its spacecraft and public names?','master system; undertaking identifier; alias provenance; duplicate-review state'),
('classification','Is this record a mission or a programme, and what charter defines that choice?','undertaking_kind; charter reference; classification rationale'),
('relationship','Which separately identified programme or mission records participate in its hierarchy?','parent or member references; link type; validity interval; cycle-check result'),
('ownership','Who stewards this record and who sponsors the undertaking during the stated interval?','steward role reference; sponsor reference; delegation evidence; effective interval')]),
('mandate','Mandate and governance','objectives','Objectives and commitments',refs(1,2),
'An objective baseline links intended outcomes to accountable decisions and resource commitments. Commitments, forecasts and actual spending remain distinct; this is not an accounting ledger.',
[
('definition','What mission outcomes and beneficiaries define success for this charter revision?','objective identifiers; beneficiary roles; scope; charter revision'),
('measurement','Which measures and acceptance thresholds will demonstrate each objective?','measure definition; units; threshold; observation window; evaluator reference'),
('authority','Which role approved the objective baseline and its delegated decision limits?','decision reference; approver role; authority scope; effective time'),
('constraint','Which schedule and resource commitments constrain the approved scope?','milestone references; budget baseline reference; currency and period; assumptions; margin owner')]),
('architecture','Participants and interfaces','membership','Space and ground participants',refs(2,3),
'Time-qualified membership links express participation, not ownership. Planned hardware and shared ground services may be referenced before deployment; capabilities are conditional on their supporting evidence.',
[
('composition','Which spacecraft, payload and ground-service records support each objective?','participant master references; role; objective allocation; planned or actual status'),
('temporal','When did each participant join, leave or change its mission role?','membership assertion identifier; valid-from and valid-to; event and recording times'),
('exception','How is a shared spacecraft, hosted payload or service reassignment represented without duplicate masters?','shared participant reference; distinct role links; allocation rules; conflict decision'),
('requirement','What evidence establishes a participant capability and its current limitations?','capability assertion; source revision; conditions; freshness; unavailable or unknown state')]),
('architecture','Participants and interfaces','interfaces','Requirements and interface baselines',refs(2,3,6),
'Requirements and interface agreements are versioned references allocated to participants. Orbit exchange is an alignment; receiving an orbit message does not validate its physical accuracy or authorize use in operations.',
[
('requirement','Which approved requirements trace objectives to participant and interface obligations?','requirement and baseline references; allocation; rationale; verification reference'),
('interoperability','Which versions and profiles govern exchanges between space, ground and external partners?','interface agreement; schema and standard version; units; encoding; compatibility result'),
('spatial','Which referenced orbital or coverage assertion supplies the frame, epoch, origin and uncertainty needed for its stated use?','object master; assertion reference; reference frame; center; time system; epoch; units; uncertainty; prediction flag'),
('validation','How are interface changes and unresolved incompatibilities accepted or held?','change request; affected baseline; reviewer; exception scope; acceptance evidence')]),
('assurance','Lifecycle and assurance','reviews','Phase and review decisions',refs(1,8),
'The phase is an assertion under a declared lifecycle profile, not a universal ladder. Review evidence, authorized transition and actual event are separate; programme and mission phases need not coincide.',
[
('lifecycle','Which phase or exceptional lifecycle state currently applies under the adopted profile?','profile version; phase; suspended cancelled extended or unknown state; effective time'),
('decision','What review decision and conditions authorize the recorded phase transition?','review reference; decision maker; conditions; unresolved actions; decision time'),
('temporal','How do planned, forecast and actual dates differ for the mission milestones?','milestone identity; date category; time precision; evidence; recording time'),
('exception','What evidence records a failed review, launch loss or extension without erasing earlier baselines?','exception event reference; disposition; retained revisions; successor baseline')]),
('assurance','Lifecycle and assurance','acceptance','Verification and readiness evidence',refs(8,3),
'Verification and validation answer different assurance questions. Acceptance is scoped to a tested configuration and environment; a passed document check cannot demonstrate flight readiness.',
[
('evidence','Which evidence verifies each applicable requirement against the identified configuration?','requirement reference; test or analysis reference; configuration; method; result; reviewer'),
('quality','What validation evidence addresses intended use and stakeholder expectations?','use scenario; stakeholder criterion; environment; limitations; result reference'),
('authority','Who accepted readiness and which unresolved deviations or waivers remain?','acceptance reference; authority role; waiver scope; expiry; open issue references'),
('validation','What changed after testing that requires an impact review or renewed evidence?','baseline difference; affected claims; reassessment decision; superseded evidence')]),
('delivery','Operations and outcomes','operations','Operational responsibility and status',refs(3),
'Mission-level status links to a controlled operations concept and externally recorded events. Planned activity, accepted request, executed action and observed outcome are different assertions. This model has no command channel.',
[
('process','Which approved operations concept assigns mission control and partner responsibilities?','concept revision; role assignments; handover evidence; operating constraints'),
('state','What evidence supports the current mission service state and its freshness?','state assertion; source system; observation time; validity; unavailable or stale flag'),
('event','How are planned activities and actual reported outcomes linked without inferring execution?','plan reference; event reference; correlation identifier; outcome evidence; unknown status'),
('security','Which local roles may read operational evidence and escalate anomalies?','access scope; escalation role; release restrictions; policy and exception references')]),
('delivery','Operations and outcomes','outcomes','Mission results and data stewardship',refs(2,3,8),
'Result claims point to product masters and measurement evidence. Planned capacity is not achieved performance. Technical data custody and release rules continue beyond the end of service.',
[
('provenance','Which product or service evidence supports a reported mission outcome?','product master and revision; participant; processing provenance reference; outcome link'),
('measurement','How was achieved performance measured and compared with its declared objective?','measure reference; value and units; method; conditions; observation interval; uncertainty'),
('access','Which rights and disclosure rules govern delivery to each recipient class?','rights reference; recipient scope; restrictions; release decision; expiry'),
('retention','Which custodian and retention agreement preserve usable mission records and products?','custodian role; archive reference; retention trigger; access obligation; disposition authority')]),
('obligations','Regulatory and safety obligations','regulatory','Registration and spectrum evidence',refs(4,5),
'Track separate object-registration and radio-assignment evidence with applicable scope and unresolved status. The reviewed toolkit excerpt supports a State/object register link only. This proposal makes no treaty liability determination.',
[
('relationship','Which spacecraft reference has linked registration evidence or an explicitly unresolved registration state?','object master; State register reference; submission reference; evidence status'),
('authority','Which national administration and authorization records are relevant to the mission profile?','administration role; jurisdiction; authorization references; reviewer; applicability rationale'),
('constraint','Which spectrum coordination, notification and assignment records apply to the service?','service scope; filing references; MIFR status reference; effective interval; unresolved conditions'),
('exception','What discrepancies between operator claims and authority records require qualified review?','conflicting assertions; evidence dates; issue owner; resolution reference; review hold')]),
('obligations','Regulatory and safety obligations','risk','Risk and sustainability commitments',refs(2,7),
'Mission governance indexes risk acceptance and sustainability commitments at policy level. The cited debris guidelines are voluntary international guidance; adopting law and mission-specific rules require separate review. No universal manoeuvring capability or disposal deadline is assumed.',
[
('constraint','Which safety and sustainability obligations are applicable to this undertaking and why?','obligation reference; jurisdiction or adoption basis; applicable participants; version'),
('quality','What assessment records the likelihood, consequence and uncertainty of a mission risk?','risk reference; assessment method; assumptions; confidence; assessment date'),
('decision','Who accepted residual risk and which conditions or review triggers remain?','acceptance authority; residual-risk reference; conditions; trigger; expiry'),
('process','Which external response owner handles collision, interference or other safety escalations?','hazard category; response role; escalation policy; event reference; acknowledgement status')]),
('continuity','Change and closeout','changes','Configuration and governance changes',refs(2),
'Proposed change, authorized baseline and implemented external state remain distinct. Record-level concurrency checks protect references without asserting that a hardware or operations change has occurred.',
[
('provenance','Which approved baseline and source revisions support this aggregate view?','baseline identifier; source revisions; assertion authors; ingestion time'),
('decision','What objective, interface, cost, schedule and safety impacts informed a change decision?','change reference; impacted items; assessment references; approver; decision rationale'),
('validation','How are concurrent changes, rejected changes and superseded assertions retained?','expected revision; conflict outcome; rejected proposal reference; supersession link'),
('ownership','How does a change of operator or steward transfer record responsibility and obligations?','predecessor and successor roles; effective interval; handover evidence; unresolved obligations')]),
('continuity','Change and closeout','closeout','Termination and continuing obligations',refs(1,3,7),
'Mission closure does not establish physical disposal, erase space-object records or end every obligation. Disposal planning, independently reported outcome and unknown outcome are separate; post-mission archive and safety responsibilities remain explicit.',
[
('lifecycle','What decision closes, cancels or transfers this mission or programme record?','closure decision; authority; effective date; successor reference; retained identity'),
('evidence','Which linked records distinguish disposal intent from confirmed participant outcomes?','participant master; plan reference; outcome evidence; confirmation source; unknown state'),
('requirement','Which unresolved safety, regulatory, data-access or partner obligations survive closeout?','obligation reference; responsible role; due or review date; current evidence state'),
('retention','When may local payloads be erased and what minimal lawful tombstone remains?','retention rule; hold check; disposition approval; erased scope; tombstone and external master references')])
]

bundles = []
for bkey,bname,fkey,fname,srefs,description,qs in rows:
    if not bundles or bundles[-1]['id'] != 'bundle-'+bkey:
        bundles.append(dict(id='bundle-'+bkey,name=bname,description='Mission-specific '+bname.lower()+' assertions and supporting references.',rationale='Separate this concern so its authority, time and evidence remain explicit within the undertaking boundary.',source_refs=[],layers=[]))
    bundle=bundles[-1]
    bundle['source_refs']=sorted(set(bundle['source_refs']+srefs))
    finding=dict(id='finding-'+fkey,name=fname,description=description,source_refs=srefs,questions=[],data_elements=[],artifacts=[dict(id='artifact-'+fkey,name=fname+' evidence index',description='A versioned local index of the assertions and external evidence elicited by this finding; source records retain their own identity and access policy.',media_or_form=['structured record','human-readable evidence index'],serial=True,identity_strategy='Authoritative master-system record identifier, then governed IRI, then Dimension UUID or ULID. Artifact revision and content digest are separate from logical identity; filenames and dates are not identity.',source_refs=srefs)],inline_only_rationale=None)
    for i,(kind,question,answer) in enumerate(qs,1):
        fields=answer.split('; ')
        finding['questions'].append(dict(id=f'question-{fkey}-{i}',text=question,kind=kind,answer_data=fields))
        finding['data_elements'].append(dict(id=f'data-{fkey}-{i}',name=fields[0],description='Candidate answer group: '+answer+'. Preserve unknown, withheld and not-applicable with reasons; nested executable schema remains a profile task.',value_kind='object',cardinality='0..n',required=False,source_refs=srefs))
    bundle['layers'].append(dict(id='layer-'+fkey,name=fname,description=description,source_refs=srefs,findings=[finding]))

functions=[]
operations=[
('register','Register undertaking',['charter reference','undertaking kind','master identifier','steward role'],['new local undertaking record','duplicate or invalid-boundary refusal'],'Creates local identity after checking mission/programme distinction; no physical asset or legal registration is created.',refs(1)),
('link','Record participant membership',['undertaking revision','participant master reference','role and validity interval'],['membership assertion','unresolved reference or cycle refusal'],'Adds a time-qualified local link; does not transfer ownership, allocate hardware or control a participant.',refs(2,3)),
('baseline','Record baseline decision',['decision evidence','expected revision','requirements and interface references'],['new baseline index','conflict or missing-authority refusal'],'Versions the local baseline index; does not approve engineering work or change external configuration.',refs(2)),
('assurance','Attach assurance evidence',['requirement or objective reference','evidence revision','scope and reviewer'],['evidence link with applicability state','mismatch or insufficient-evidence refusal'],'Records scoped assurance; does not certify readiness, conformity or mission success.',refs(8)),
('status','Record mission status assertion',['source event reference','observed and effective times','freshness rule','expected revision'],['attributed status assertion','stale or conflicting-evidence flag'],'Appends local reported state while preserving conflicting evidence; does not send commands or infer an action from a plan.',refs(3)),
('close','Record closeout decision',['closure decision reference','obligation inventory','custodian and retention policy','expected revision'],['closed local view with continuing obligations','unresolved authority or retention refusal'],'Retires a local view while retaining required evidence; does not dispose of spacecraft, terminate licences or erase external masters.',refs(1,3,7))]
for key,name,inputs,outputs,effects,srefs in operations:
    functions.append(dict(id='function-'+key,name=name,description='Proposed unimplemented local record operation. '+effects,inputs=inputs,outputs=outputs,preconditions=['Authenticated role with purpose-scoped write permission','Resolved undertaking identity and expected revision; reject concurrency mismatch','Evidence and decision authority verified for the stated scope; unknown authority cannot approve a mutation'],effects=[effects,'Append attribution and revision history subject to the adopted retention and lawful erasure policy; no external side effects.'],source_refs=srefs))

composition=[
dict(target='WM-SPC-001',relation='COMPOSE',purpose='Reconcile candidate CONTAINS as optional time-qualified participation references to independently mastered space objects. Physical data and orbit functions remain in the target. Empty membership is allowed before assignment or after cancellation.',required=False,source_refs=refs(1,3,6)),
dict(target='WM-SPC-004',relation='REFERENCE',purpose='Separate programme and mission instances linked by governed hierarchy; reject self-membership and cycles. No automatic child-state rollup.',required=False,source_refs=refs(1)),
dict(target='External payload, ground-service and product master bindings',relation='REFERENCE',purpose='Adopting profile must pin namespaces, versions and access rules before operational use; retain participant and evidence links only.',required=False,source_refs=refs(2,3,8)),
dict(target='CCSDS 502.0-B-3',relation='ALIGN',purpose='Orbit exchange metadata reference only; e1/e2 and edition status unresolved. Not a parser, propagator or conformance claim.',required=False,source_refs=refs(6)),
dict(target='External registration and spectrum authority records',relation='REFERENCE',purpose='Preserve separately scoped legal evidence and review status; no authority-record mutation or legal-effect inference.',required=False,source_refs=refs(4,5))]

service=dict(
dimension=dict(owner_package_requirements=['Name an accountable undertaking record steward by role, a master-system namespace and the evidence for delegation.','Declare undertaking kind, hierarchy rules, lifecycle profile and profile version.','Bind applicable authority, access, retention, safety and external-master policies with responsible roles.','Pin external schema and model references before executable adoption; no company or brand serves as a generic owner.'],namespace_guidance='Use stable Dimension-owned mission/programme namespaces. Spacecraft catalogue designators are external identifiers and cannot substitute for undertaking identity.',registry_links=['vr.wm-spc-004','WM-SPC-001','Adopting Dimension profile registry']),
canon_and_patch=dict(canonicalization_rules=['Canonicalize local representation only; do not claim canonical research status. Keep master identity, undertaking kind, source attribution and evidence state.','Keep original units and orbital time systems with typed conversions and provenance. Planned, reported, predicted and confirmed remain distinct.'],patch_rules=['Require expected revision, authorized purpose and attributable evidence; preserve before/after links.','Mission/programme reclassification or membership changes require explicit boundary and downstream impact review.'],compatibility_rules=['Additive optional fields may preserve compatibility after profile review; identity, cardinality, unit, frame or lifecycle changes require versioned migration.','Do not silently apply a newer standard or erratum; retain the version used for each assertion.']),
artifact_rules=dict(identity_priority=['Authoritative master-system identifier','Governed global identifier or IRI','Dimension-issued UUID or ULID'],timestamp_rule='Record administrative event, observation and ingestion times separately using RFC 3339 with seconds and an explicit offset or Z. Preserve date-only precision without invented time. Orbital epochs also retain their native time system, reference frame and precision; a typed, evidenced conversion is needed before any RFC 3339 projection.',serial_naming_rule='Stable artifact identifier plus revision and optional human label; dates and filenames are display metadata, never primary identity.',integrity_rule='Hash each immutable evidence revision and record provenance, media type, access and verification state. A digest proves byte correspondence, not truth, lawful access or flight safety.'),
policies=['Local research and record operations confer no command, manoeuvre, launch, disposal, spectrum or legal decision authority.','Apply purpose limitation to operational, personal, commercial and observation data; redact derived views under the same access restrictions.','Keep hazards and controlled uses at policy level; store no credentials, targeting procedures or command sequences.','Reviewable draft only: independent external review, source/version verification, mission/jurisdiction profiles and executable conformance remain open.','Adopt lawful retention schedules and holds; immutable revision semantics do not require retaining sensitive payloads forever.'],
crud=dict(read=['Resolve caller purpose and access at bundle, layer, finding and artifact levels; report redaction, freshness and unresolved references.'],create=['Create one undertaking with a distinct kind and master identity; reject aliases as sole duplicate evidence.'],update=['Validate role, evidence, expected revision and boundary; append a scoped assertion or supersession and preserve contrary evidence.'],delete=['Retire the aggregate view and preserve minimal lawful tombstones under retention policy. Payload deletion requires hold checks, disposition authority and an audit reference. External archive and spacecraft masters own their own retention and disposal execution.']),
roles=[dict(name=n,responsibilities=r) for n,r in [('Undertaking steward',['Maintain identity, charter and record scope.']),('Decision authority',['Supply scoped baseline and lifecycle decision evidence.']),('Operations evidence custodian',['Attribute operational status and route anomalies to authorized external systems.']),('Assurance reviewer',['Assess evidence applicability, uncertainty and open conditions.']),('Regulatory liaison',['Obtain qualified applicability review and authority-record references.']),('Archive and access custodian',['Apply disclosure, preservation and lawful disposition policies.'])]],
access=dict(default_rule='Deny by default; grant role and purpose scoped access with inherited restrictions on derived products and exports.',scopes=['bundle','layer','finding','artifact'],exceptions=['Emergency evidence access requires a documented lawful basis, minimum scope, expiry and later review; it grants no control authority.'],audit_requirements=['Record requester role, purpose, policy version, scope, decision, timestamp and evidence references; preserve denial and redaction metadata without disclosing protected content.']),
agents_bootstrap=dict(filename='AGENTS.md',required_fields=['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL'],read_order=['AGENTS.md','Dimension authority, access and retention policies','spec.yaml and all research holds','Pinned external models and profile contracts','Evidence revisions before any local mutation']))

checklist={
'identity':'Master undertaking identity and mission/programme kind; no physical-object identity collapse.',
'lifecycle':'Profile-qualified phases, cancellation, failure, extension and closeout with continuing obligations.',
'relationships':'Conditional membership, shared participants and acyclic programme/mission references.',
'temporal':'Planned versus actual time, valid intervals, observation freshness and native orbital time systems.',
'provenance':'Evidence source, revision, method and contrary assertions retained.',
'ownership':'Steward, sponsor, operator and authority roles are distinct; membership is not title.',
'validation':'Requirement verification, intended-use validation and scoped acceptance evidence distinguished.',
'access':'Role and purpose scoped access, disclosure constraints and emergency review.',
'retention and deletion':'Profile-specific archival access, holds, controlled erasure and minimal tombstones.',
'interoperability':'Versioned interface and orbit-message alignment with explicit conversion and errata gaps.',
'direct properties':'Objectives, kind, phase and commitments belong to the undertaking; physical measurements belong to participants.',
'recognition and observation':'Master identity resolution and attributed operational evidence; public names and tracking do not identify a programme.',
'capabilities and actions':'Conditional capability assertions and proposed local operations; permissions and physical effects are external.',
'hazards and failures':'Policy-level safety, debris, interference, loss and residual-risk evidence.'}
coverage=dict(claim='Source-grounded proposed structure for a satellite undertaking aggregate with separate mission and programme instances. Selected engineering and authority evidence supports bounded research questions, not universal legal applicability, flight safety certification or executable conformance.',confidence='medium',checklist=[dict(dimension=k,status='covered',notes=v) for k,v in checklist.items()],known_omissions=['Independent external review absent; local no-tools self-audit is a separate phase only.','Full UNOOSA toolkit and debris-summary retrieval failed; exact current versions and legal profiles remain unverified.','Direct HTTP requests not attempted under owner-reported sandbox restriction; coordinator verification pending.','Nested instance schemas, cardinality constraints, pinned external model bindings, unit/time conversions and executable acceptance fixtures remain unimplemented.','Mission-specific finance, insurance, procurement, human-spaceflight and spectrum technical analysis are external profile concerns.','No global registration completeness, disposal compliance or universal participant capability claim.'],conflicts=[],regional_assumptions=['Engineering handbooks and the historical ECSS edition are conceptual evidence, not globally applicable mandates.','Registration evidence is excerpt-limited; current treaty applicability, national licences and legal responsibility require qualified review.','ITU background material supports procedural distinctions only; applicable Radio Regulations and national authorization must be pinned per profile.'],adversarial_checks=['Cancelled pre-launch mission has identity without spacecraft or registration.','A programme with missions in different phases does not inherit one child state.','Shared spacecraft and hosted payload preserve one physical master and multiple membership intervals.','A received predicted orbit or stale status cannot establish current physical truth.','A passed test on an old configuration cannot silently qualify the changed system.','Mission termination does not prove disposal, erase liability questions or authorize product deletion.'])

result=dict(schema_version='1.0.0',model=model,sources=sources,structure=dict(bundles=bundles),functions=functions,composition=composition,service_layers=service,coverage=coverage)
write('codex.result.json',result)
row=load_registry_row('WM-SPC-004'); relations=load_relations('WM-SPC-004')
write('boundary-context.json',dict(registry_record=row,relations=relations,legacy_material=legacy_excerpt(row),supplement_status='Untrusted lead reviewed and reconciled; not admitted as evidence.'))
(HERE/'codex.prompt.md').write_text('# Local Codex research boundary\n\nExactly WM-SPC-004, sequence 399. Owner override: local package only; external providers skipped; no shared writes.\n\n## Registry context\n\n'+json.dumps(row,indent=2)+'\n\n## Known relations\n\n'+json.dumps(relations,indent=2)+'\n\n## Previous-version material (non-authoritative)\n\n'+legacy_excerpt(row)+'\n\n## Machine-gate preflight\n\nUse repository schema, semantic validation and a separate frozen local no-tools self-audit. Preserve source and provider holds.\n',encoding='utf-8')
write('provider-attempts.json',dict(model_id='WM-SPC-004',sequence=399,policy='single-provider-waiver',date='2026-10-07',providers=[dict(provider=p,status='skipped',attempt_count=0,result_admitted=False,reason='Explicit owner override under research/provider-policy.json; no external call made.') for p in ('claude','grok')]))
write('codex.manifest.json',dict(model_id='WM-SPC-004',provider='codex',status='complete',completed_at=NOW,result='codex.result.json',method='Local source-grounded research; browser readings and indexed-excerpt limits in source-review.md.',independent_external_review=False))
write('source-http-checks.json',dict(model_id='WM-SPC-004',method='Not attempted: direct HTTP blocked according to owner sandbox instruction; coordinator checker prepared.',attempt_count=0,source_count=len(sources),http_200_count=0,sources=[dict(source_id=s['id'],url=s['url'],http_status=None,status='not-attempted',reason='Owner-reported sandbox restriction; no HTTP response measured.') for s in sources]))
original=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8')
(HERE/'check_sources.py').write_text(original.replace('WM-POL-017','WM-SPC-004'),encoding='utf-8')
print('Serialized WM-SPC-004 only: 8 sources, 6 bundles, 12 layers/findings, 48 questions, 6 functions.')
