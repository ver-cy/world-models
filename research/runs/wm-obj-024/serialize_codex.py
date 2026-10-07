"""Serialize this model's proposed research structure; never writes shared files."""
import csv
import json
import hashlib
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
NOW = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def write(name, value):
    (HERE / name).write_text(json.dumps(value, ensure_ascii=True, indent=2) + '\n', encoding='utf-8')

def refs(*numbers):
    return [f'SRC-{n:03d}' for n in numbers]

sources = [
 ('ISO 8373:2021 - Robotics - Vocabulary', 'International Organization for Standardization', 'https://www.iso.org/standard/75539.html', '2021-11, edition 3; catalogue lists revision in development', 'standard', 'Vocabulary alignment only. Catalogue abstract and edition metadata read; normative definitions not retrieved.'),
 ('ISO 10218-2:2025 - Robotics - Safety requirements - Part 2: Industrial robot applications and robot cells', 'International Organization for Standardization', 'https://www.iso.org/standard/73934.html', '2025-02, edition 2', 'standard', 'Public scope distinguishes industrial application integration from robot manufacture; exclusions prevent universal safety claims. Full paid standard not read.'),
 ('OPC UA for Robotics - Part 1: Vertical Integration', 'OPC Foundation', 'https://reference.opcfoundation.org/specs/OPC-40010-1/full', 'OPC 40010-1, displayed v1.02', 'schema', 'Sections 1, 3 and 7 distinguish motion device systems, devices, controllers, safety states and task control; conceptual mapping only.'),
 ('Autonomy Levels for Unmanned Systems Framework, Volume II: Framework Models', 'National Institute of Standards and Technology', 'https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication1011-II-1.0.pdf', 'NIST SP 1011-II-1.0, version 1.0, 2007', 'public-authority', 'Sections 2.1 C-F contextualize capability using mission, environment and human independence. Historical framework, not certification or a universal scale.'),
 ('Guide to Operational Technology Security', 'National Institute of Standards and Technology', 'https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-82r3.pdf', 'NIST SP 800-82 Rev. 3, September 2023', 'public-authority', 'Selected security architecture and recovery guidance in section 5.3 supports separation of observation, access and physical control. Not a robot safety standard.'),
 ('OSHA Technical Manual, Section IV, Chapter 4: Industrial Robot Systems and Industrial Robot System Safety', 'Occupational Safety and Health Administration', 'https://www.osha.gov/otm/section-4-safety-hazards/chapter-4', 'Online chapter accessed 2026-10-07; references include older industrial standards', 'public-authority', 'Sections VI-VIII support application-specific risk, maintenance evidence and competent review. Guidance is US industrial context; dated citations are not current global law.'),
 ('Semantic Sensor Network Ontology', 'World Wide Web Consortium', 'https://www.w3.org/TR/2017/REC-vocab-ssn-20171019/', 'W3C Recommendation, 19 October 2017', 'ontology', 'Observation, result, procedure, sensor, feature of interest and time distinctions support evidence modelling; no safety truth guarantee.'),
 ('VDA 5050 - Interface for communication between mobile robots and central master control systems', 'German Association of the Automotive Industry', 'https://www.vda.de/en/topics/automotive-industry/vda-5050.', 'Official overview displays version 3.0.0, March 2026', 'first-party-doc', 'Overview supports fleet-interface boundary and version pinning only. Full protocol, patches and schema compatibility not verified.'),
]
source_rows = [dict(id=f'SRC-{i:03d}',title=s[0],organization=s[1],url=s[2],version_or_date=s[3],source_type=s[4],primary_source=True,authority_tier=1,accessed_at=NOW,relevance=s[5]) for i,s in enumerate(sources,1)]

model = dict(
 registry_id='vr.wm-obj-024', model_id='WM-OBJ-024', name='Robot / Autonomous Machine', entry_kind='entity',
 purpose='Describe one identifiable physical robot or autonomous machine through configuration, contextual capabilities, observations and linked assurance evidence.',
 scope_statement='A persistent physical equipment instance with programmed physical action and a documented robotic or autonomous-machine classification. The root can persist through manual operation, repair and software change. This is a proposed evidence model, not a controller, safety system, fleet planner or compliance certificate.',
 in_scope=['Machine identity and classification with evidence and disputed matches', 'Time-qualified component, controller and software configuration references', 'Measured physical properties, observation quality and coordinate context', 'Declared capabilities, operating context, authority and reported behaviour', 'Links to application risk assessments, safety validation, incidents and maintenance records'],
 out_of_scope=['Pure software agents, AI model internals and training data governance', 'Ordinary equipment without a supported robotic or autonomous classification', 'Fleet orchestration, route planning, task execution, motion commands and safety control', 'Generic asset ownership transactions, vehicle registration and maintenance execution', 'Certification, legal advice and detailed jurisdiction-specific operational rules', 'Weapon, detention and controlled-item operations; only policy restrictions and authority references may be represented'],
 boundary_notes=[
  dict(neighbor='WM-OBJ-006 Equipment / Machinery',distinction='Registry parent retained as candidate alignment. Generic asset identity and lifecycle stay in the asset master; this specialization stores robot-specific assertions and master references. No executable inheritance is pinned.',source_refs=refs(2,3)),
  dict(neighbor='WM-OBJ-012 Assembly Instance / As-built BOM',distinction='Reference installed components and configuration revisions; do not reproduce the assembly occurrence master or imply one robot equals one controller.',source_refs=refs(3)),
  dict(neighbor='WM-OBJ-008 Device / Sensor / Compute HW',distinction='Sensors and controllers can have separate identities; observations and installed-role bindings do not transfer ownership of device lifecycle.',source_refs=refs(3,7)),
  dict(neighbor='WM-OBJ-007 Vehicle',distinction='A mobile or aerial instance can also reference a vehicle profile. Do not create a second physical identity or infer transport authorization from robotic classification.',source_refs=refs(2,8)),
  dict(neighbor='WM-ACT-013 Maintenance',distinction='Carry maintenance evidence references and machine impact. Work scheduling, permits, isolation and physical repair remain external.',source_refs=refs(6)),
  dict(neighbor='Software, AI and fleet systems',distinction='Installed control software is part of the configuration, but software release identity, mission lifecycle and execution remain separately mastered. Physical embodiment does not require learned AI.',source_refs=refs(3,4,8)),
 ])

# Each question tuple is (kind, question, answer-field descriptions).
# Fields and operations below are original local modelling proposals motivated by
# the cited concepts, not claimed transcriptions of any external standard.
design = [
 ('identity','Identity and configuration', 'Persistent machine identity and its changing installation context.', [
 ('unit','Unit identity and classification', 'Keep a physical occurrence distinct from a product type, controller address and marketing autonomy label.', refs(1,3), [
 ('identity','Which asset master identifies this physical machine and resolves its aliases?', ['asset master URI', 'master unit identifier', 'issuer-qualified serial', 'aliases and match confidence']),
 ('classification','Which evidenced classification admits this unit as a robot or autonomous machine?', ['classification vocabulary and edition', 'assigned class', 'evidence reference', 'uncertain or disputed status']),
 ('quality','How was the observed machine matched to its record when labels or network identifiers disagree?', ['observation reference', 'matching method', 'conflicting identifiers', 'review outcome']),
 ('lifecycle','Which identity-continuity decision applies after rebuild, replacement or reconfiguration?', ['external asset decision reference', 'predecessor or successor reference', 'effective interval', 'unresolved continuity reason']),
 ], 'Machine identity assertion'),
 ('configuration','Installed configuration', 'Record a dated binding to components and controller releases; a snapshot does not overwrite the external assembly or software master.', refs(3,5), [
 ('composition','Which components, controllers and tools were installed for this configuration?', ['assembly revision reference', 'component identifiers', 'installed roles', 'effective interval']),
 ('provenance','Which software, firmware and optional learned-model revisions were reported on each controller?', ['controller reference', 'release identifiers', 'reported digest', 'collection evidence']),
 ('temporal','When did the configuration become effective and when was it observed?', ['configuration revision', 'effective time', 'observation time', 'ingestion time and clock quality']),
 ('validation','Which external change review covers this configuration and which differences remain unresolved?', ['approved baseline reference', 'difference set', 'review reference', 'unverified changes']),
 ], 'Configuration binding snapshot'),
 ]),
 ('physical','Physical properties and observation', 'Qualify measured properties and machine observations before using them as context.', [
 ('properties','Physical and performance properties', 'Separate declared ratings from observed values and applicability; fixed machines need not have batteries or navigation.', refs(3,7), [
 ('measurement','Which mass, geometry, reach and payload properties apply to this configuration?', ['property kind', 'value and unit', 'reference frame where needed', 'configuration reference', 'not-applicable reason']),
 ('measurement','Under which method and conditions were speed, force, precision or repeatability reported?', ['measurand', 'unit', 'method', 'conditions', 'tolerance and uncertainty', 'evidence reference']),
 ('constraint','Which energy or environmental constraints limit the declared performance?', ['energy source and capacity if applicable', 'temperature or ingress profile', 'duty constraints', 'rating source']),
 ('quality','Which apparent property conflicts arise from different tools, loads or test conditions?', ['competing assertions', 'load and tooling context', 'comparison validity', 'unresolved evidence']),
 ], 'Qualified property record'),
 ('observation','Observation and location context', 'Keep sensed, inferred and externally supplied facts distinct; absence of a fresh observation is not proof of a safe environment.', refs(7,5), [
 ('spatial','What location or pose was reported and in which map or coordinate frame?', ['pose or geometry', 'frame identifier', 'map revision', 'uncertainty', 'observation reference']),
 ('evidence','Which sensor or estimator produced an observation and what did it actually concern?', ['producer reference', 'feature of interest', 'observed property', 'procedure', 'result reference']),
 ('temporal','How old is the observation relative to the represented event and the consuming record?', ['phenomenon time', 'result time', 'ingestion time', 'clock uncertainty', 'freshness policy reference']),
 ('exception','How are missing, occluded, contradictory or stale observations represented?', ['quality flag', 'known limitation', 'conflict references', 'unknown state', 'review route']),
 ], 'Observation context envelope'),
 ]),
 ('capability','Capabilities and authority', 'Keep what a machine may do separate from its present control state and what has been observed.', [
 ('envelope','Contextual capability envelope', 'Describe claimed capability relative to a task, environment, configuration and human role instead of one universal autonomy score.', refs(4,2), [
 ('definition','Which task family and physical effect does this capability describe?', ['capability identifier', 'task family', 'intended effect', 'configuration reference']),
 ('constraint','Which workspace, terrain, weather, payload and interaction conditions bound that claim?', ['operating context profile', 'limits with units', 'exclusions', 'test context reference']),
 ('authority','Which human supervision and intervention responsibilities accompany the capability?', ['responsible role reference', 'delegation scope', 'intervention assumptions', 'authority record reference']),
 ('evidence','Which evidence supports the capability and where has it failed or remained untested?', ['test or evaluation reference', 'coverage limits', 'failure observations', 'claim confidence']),
 ], 'Capability envelope assertion'),
 ('mode','Mode and authority assertions', 'Distinguish supported modes, reported active mode, permission and collaborative application conditions. This model cannot grant authority or change mode.', refs(3,4,6), [
 ('state','Which control mode was reported active at a stated time?', ['reported mode', 'controller reference', 'observation time', 'quality and freshness']),
 ('authority','Which external authorization permits a task or mode for the current installation?', ['authorization reference', 'subject and role binding', 'scope', 'expiry or withdrawal status']),
 ('relationship','How are local, remote and automatic control responsibilities allocated?', ['control-role assignments', 'external arbitration policy', 'handover record', 'unresolved concurrent claims']),
 ('constraint','Which constraints apply to collaborative interaction independently of the autonomy label?', ['application safety profile reference', 'interaction conditions', 'validation evidence', 'unassessed conditions']),
 ], 'Mode and authority snapshot'),
 ]),
 ('assurance','Safety and operational assurance', 'Index scope-qualified safety evidence without turning observations into certification.', [
 ('safety','Application risk and safeguards', 'Bind the machine configuration to the installation assessment and its safety evidence. Public source scopes do not establish installation conformance.', refs(2,6), [
 ('requirement','Which risk assessment and applicability profile cover the installed task and environment?', ['risk assessment reference', 'configuration and installation binding', 'profile edition', 'review authority']),
 ('evidence','Which safeguard and safety-function validation records apply to that configuration?', ['safeguard reference', 'validation record', 'tested configuration', 'scope and expiry criteria']),
 ('exception','Which hazards or use cases remain outside the assessed application?', ['unassessed use', 'hazard category', 'restriction reference', 'responsible reviewer']),
 ('validation','Which change or failed check triggers renewed external review?', ['change condition', 'failed check evidence', 'external review process', 'unresolved hold']),
 ], 'Application assurance index'),
 ('failure','Failure, stop and recovery evidence', 'Keep reported stop state, energy isolation evidence and permission to restart distinct. Local records neither stop a machine nor prove a safe state.', refs(3,5,6), [
 ('event','Which fault, protective stop, emergency stop or loss of communication was reported?', ['event reference', 'reported category', 'affected component', 'event time', 'report source']),
 ('state','What residual-energy or motion uncertainty remains after a reported stop?', ['observed status', 'isolation evidence reference', 'residual hazard assertion', 'unknown conditions']),
 ('process','Which approved external recovery procedure and reviewer govern the next action?', ['procedure reference and revision', 'responsible qualified role', 'review state', 'unmet preconditions']),
 ('evidence','What distinguishes a requested recovery from an acknowledged or physically verified result?', ['request reference', 'acknowledgement reference', 'observed result', 'verification evidence', 'replay or ordering concern']),
 ], 'Failure and recovery evidence link'),
 ]),
 ('operation','Operation and lifecycle evidence', 'Represent machine-specific consequences while referencing event and maintenance masters.', [
 ('mission','Task and incident outcomes', 'A task assignment, reported completion and verified physical outcome are separate assertions; causes remain hypotheses until reviewed.', refs(8,7,6), [
 ('relationship','Which external mission or work record assigned activity to this machine?', ['mission master reference', 'machine-role binding', 'assignment interval', 'configuration reference']),
 ('event','Which reported actions and observations support or contradict the stated outcome?', ['event references', 'reported status', 'physical outcome observations', 'discrepancy']),
 ('quality','What is established, alleged or unknown about a fault, contact or near miss?', ['incident reference', 'evidence status', 'causal hypothesis', 'review state']),
 ('provenance','How are late, duplicate or out-of-order reports linked without rewriting the original record?', ['producer sequence', 'event identifier', 'superseding assertion', 'ingestion time', 'deduplication basis']),
 ], 'Task outcome and incident index'),
 ('service','Maintenance and retirement impact', 'Bind service and retirement evidence to affected capability claims; recording a release does not execute maintenance or restore physical readiness.', refs(2,6,5), [
 ('lifecycle','Which service or inspection records affect this machine now?', ['maintenance master references', 'affected configuration', 'due or completed status', 'evidence time']),
 ('validation','Which calibration, repair or replacement invalidates earlier performance or safety evidence?', ['changed component', 'affected claim identifiers', 'external reassessment reference', 'unknown impact']),
 ('decision','Which authority recorded release from service restrictions and on what evidence?', ['release decision reference', 'reviewer role', 'scope and time', 'remaining restrictions']),
 ('retention','What retirement, transfer and data-disposition obligations remain attached to the machine record?', ['asset retirement reference', 'record retention policy', 'credential revocation evidence', 'lawful payload deletion or hold reference']),
 ], 'Lifecycle impact record'),
 ]),
 ('governance','Information governance and interchange', 'Preserve responsibility, access and the meaning of external bindings.', [
 ('responsibility','Roles, privacy and access', 'Owner, custodian, integrator, operator and reviewer can differ. This package defines role requirements rather than naming companies as owners.', refs(5,6), [
 ('ownership','Which external records identify the asset owner, custodian and operating organization?', ['party references', 'role types', 'authority source', 'effective intervals']),
 ('access','Who may view telemetry, revise assertions or review safety evidence?', ['role binding', 'scope', 'purpose', 'access policy reference', 'revocation status']),
 ('privacy','Which observations contain personal or sensitive location data and what handling applies?', ['data classification', 'purpose', 'minimization choice', 'retention basis', 'authorized recipients']),
 ('security','How are compromised credentials, altered reports or exceptional access handled by the responsible service?', ['security incident reference', 'trust status', 'exception authority', 'review deadline', 'access audit reference']),
 ], 'Responsibility and access binding'),
 ('binding','Interface and evidence bindings', 'Pin the observed protocol and mapping revision. A protocol connection is neither semantic agreement nor authority to execute actions.', refs(3,8,7), [
 ('interoperability','Which interface and revision describe the external machine or fleet record?', ['protocol identifier', 'revision', 'endpoint reference without credentials', 'binding profile']),
 ('validation','Which mapping losses or unsupported concepts must accompany an exported view?', ['mapping revision', 'source and target paths', 'loss report', 'unmapped state']),
 ('provenance','Which evidence identifiers and integrity checks support a reproduced assertion?', ['master evidence identifier', 'revision', 'digest and algorithm', 'access-controlled location']),
 ('exception','Which incompatible revision or ambiguous identity blocks a proposed binding?', ['conflicting versions', 'identity ambiguity', 'refusal reason', 'external resolution reference']),
 ], 'Interface mapping declaration'),
 ]),
]

bundles=[]
for bkey,bname,bdesc,layers in design:
    output_layers=[]
    for lkey,lname,desc,srefs,qs,artifact_name in layers:
        fid='robot-'+lkey
        elements=[]
        questions=[]
        for i,(kind,q,fields) in enumerate(qs,1):
            eid=f'{fid}-data{i:02d}'
            questions.append(dict(id=f'{fid}-q{i:02d}',text=q,kind=kind,answer_data=[eid]+fields))
            elements.append(dict(id=eid,name=f'{lname} - {kind} answer',description='Proposed answer group: '+ '; '.join(fields)+'. Preserve unknown, disputed and not-applicable values explicitly; nested schema remains a profile task.',value_kind='object',cardinality='0..1',required=False,source_refs=srefs))
        finding=dict(id=fid,name=lname,description='Proposed finding: '+desc,source_refs=srefs,questions=questions,data_elements=elements,artifacts=[dict(id=fid+'-artifact',name=artifact_name,description='Versioned local assertion or external evidence index for '+lname.lower()+'. Carries machine ID, configuration, provenance and review status; does not replace the referenced master.',media_or_form=['Structured record','Human-readable evidence view'],serial=True,identity_strategy='Authoritative master-system identifier first; governed IRI second; Dimension-assigned UUID or ULID otherwise. Revision and event time are separate from stable identity.',source_refs=srefs)],inline_only_rationale=None)
        output_layers.append(dict(id=fid+'-layer',name=lname,description=desc,source_refs=srefs,findings=[finding]))
    bundles.append(dict(id='robot-'+bkey+'-bundle',name=bname,description=bdesc,rationale='Proposed grouping that keeps '+bname.lower()+' answerable without taking over external master systems.',source_refs=sorted(set(r for l in output_layers for r in l['source_refs'])),layers=output_layers))

function_design=[
 ('bind-unit','Bind machine evidence', 'Resolve an evidence-backed reference to an existing asset identity.', ['asset master reference','issuer-qualified identifiers','matching evidence'], ['binding revision','unresolved-match report'], ['Create or revise only a local identity assertion; never merge asset masters.'], refs(3,7)),
 ('record-configuration','Record configuration snapshot', 'Index reported installation and software bindings for a specified effective time.', ['machine binding','assembly and controller references','configuration evidence','expected local revision'], ['configuration assertion','unverified-difference list'], ['Append a local snapshot; never install software or modify controller settings.'], refs(3,5)),
 ('attach-observation','Attach qualified observation', 'Associate a received observation with its machine, procedure, frame and time.', ['observation reference','feature binding','time and quality metadata'], ['qualified observation link','staleness or ambiguity report'], ['Append an evidence link; never infer physical safety or actuate equipment.'], refs(7)),
 ('review-envelope','Prepare capability review view', 'Collect existing capability, permission and assurance assertions for an external reviewer.', ['capability references','context profile','authority references','assurance evidence'], ['review view','missing or conflicting evidence list'], ['Create a review artifact only; never approve use, compute safe limits or dispatch a task.'], refs(4,2,6)),
 ('link-event','Link outcome and lifecycle evidence', 'Connect external task, incident and service records to affected machine assertions.', ['event or work record reference','affected machine/configuration','source status'], ['impact link','unresolved-cause or continuity report'], ['Append local evidence and review flags; never execute recovery, restart or maintenance.'], refs(6,8)),
 ('export-view','Export scoped evidence view', 'Project authorized local records through a declared binding profile.', ['authorized scope','binding revision','target vocabulary','evidence access policy'], ['scoped view','mapping loss report','refusal report'], ['Create a local export artifact; no network transmission or broadened access is authorized.'], refs(3,5,7)),
]
functions=[]
for key,name,desc,inputs,outputs,effects,srefs in function_design:
    functions.append(dict(id='robot-fn-'+key,name=name,description='Proposed, unimplemented local operation. '+desc,inputs=inputs,outputs=outputs+['explicit refusal with reason if preconditions fail'],preconditions=['Authorized scoped role and purpose verified by the adopting service','Machine identity, source access and expected revision resolved','Conflicts retained as conflicts; missing evidence cannot become approval'],effects=effects,source_refs=srefs))

composition=[
 dict(target='WM-OBJ-006',relation='ALIGN',purpose='Candidate registry parent: specialize robot context while preserving generic equipment identity and lifecycle in the asset master; pin a revision before use.',required=False,source_refs=refs(2,3)),
 dict(target='WM-OBJ-012',relation='REFERENCE',purpose='Candidate assembly binding for installed components and revision history; no assembly lifecycle copied.',required=False,source_refs=refs(3)),
 dict(target='WM-OBJ-008',relation='REFERENCE',purpose='Candidate device references for sensors, controllers and compute hardware; device master remains authoritative.',required=False,source_refs=refs(3,7)),
 dict(target='WM-OBJ-007',relation='REFERENCE',purpose='Optional vehicle profile for a mobile or aerial machine; one physical identity, separately reviewed transport authority.',required=False,source_refs=refs(2,8)),
 dict(target='WM-ACT-013',relation='REFERENCE',purpose='Candidate maintenance evidence and impact links; work execution remains activity-owned.',required=False,source_refs=refs(6)),
 dict(target='OPC 40010-1 v1.02',relation='ALIGN',purpose='Conceptual motion-device/controller/safety-state mapping; no NodeSet conformance or control implementation.',required=False,source_refs=refs(3)),
 dict(target='VDA 5050',relation='ALIGN',purpose='Optional mobile-fleet interface alignment. Overview lists 3.0.0; deployed revision, patch and actual mappings require verification.',required=False,source_refs=refs(8)),
 dict(target='W3C SSN/SOSA 2017',relation='ALIGN',purpose='Conceptual observation and actuation evidence vocabulary; does not make an observed result reliable or authorize actuation.',required=False,source_refs=refs(7)),
]

service=dict(
 dimension=dict(owner_package_requirements=['Role-based accountable asset steward and authoritative machine master reference','Installation operator, integrator and qualified safety reviewer references with separate responsibilities','Adopting profile for sector, jurisdiction, retention, access and configuration authority','Pinned neighboring models and interface bindings before operational integration'],namespace_guidance='Use a governed Dimension namespace for assertions. Retain issuer-qualified machine, component and controller identifiers. Neither a serial alone nor an endpoint address establishes global identity.',registry_links=['vr.wm-obj-024','Candidate parent WM-OBJ-006; no executable inheritance pinned']),
 canon_and_patch=dict(canonicalization_rules=['Keep measured, declared, inferred, approved and unknown assertions distinct. Preserve units, frames, conditions and evidence.','A current view may select a revision but cannot erase contrary evidence or turn a stale value into a current fact.'],patch_rules=['Use expected-revision checks, attributed change reasons and before/after evidence links for local record edits.','Configuration changes create new effective intervals and flags for impacted claims; no physical update is performed.'],compatibility_rules=['Pin vocabulary and mapping versions; expose loss and reject ambiguous identity mappings.','Mode labels and autonomy scales from different profiles are not automatically equivalent.']),
 artifact_rules=dict(identity_priority=['Authoritative master-system identifier with issuer scope','Governed global identifier or IRI','Dimension-assigned UUID or ULID'],timestamp_rule='Use RFC 3339 with seconds and explicit offset or Z; distinguish event/effective time, observation/result time and ingestion time. Preserve clock uncertainty.',serial_naming_rule='Use stable evidence ID plus separate revision and sequence. Dates are attributes, never sole identifiers.',integrity_rule='Record digest algorithm, digest, provenance and access-controlled master location; integrity does not prove truth, calibration, safety or legal approval.'),
 policies=['Proposed local evidence operations only. Motion, stop, restart, autonomy changes, software installation and safety bypass are outside this package authority.','Apply installation-specific safety and regulatory review. Industrial guidance cannot be generalized to medical, road, aerial or public-service use.','Record unknown or stale safety evidence as unresolved; do not compute an operational permission from this research structure.','Minimize bystander imagery and precise location data; adopting privacy and retention policies govern access and disposal.','Weapons, detention and controlled-item uses remain policy-level restrictions and authority references only.'],
 crud=dict(read=['Read only authorized projections with time, evidence quality, holds and redaction indicators.'],create=['Create attributed local assertions only after resolving subject identity, intended purpose and source authority; uncertain evidence can be recorded as uncertain.'],update=['Check local revision and role; append corrections with provenance and retain conflicting assertions according to retention policy.'],delete=['Retire local assertions with lawful minimal tombstones; retention schedules and evidence holds govern deletion of payloads.','The adopting records service executes authorized erasure; external asset, mission and incident records remain under their masters. Local deletion cannot retire a physical machine or erase an external obligation.']),
 roles=[dict(name=n,responsibilities=r) for n,r in [
 ('Asset steward',['Resolve physical identity and master references without determining operational safety.']),
 ('Installation operator',['Provide context and externally authorized role and use records.']),
 ('Qualified safety reviewer',['Review application-specific evidence and record unresolved scope or configuration gaps externally.']),
 ('Maintainer or integrator',['Supply installation and service evidence through the designated master systems.']),
 ('Information custodian',['Apply access, retention and integrity policies to evidence and personal data.']),
 ('Local model agent',['Record and validate authorized assertions; refuse control, certification and unsupported factual inference.'])]],
 access=dict(default_rule='Deny access unless a scoped role, purpose and evidence policy permit it; read access never grants machine-control authority.',scopes=['bundle','layer','finding','artifact'],exceptions=['An authorized emergency disclosure must record purpose, minimal scope, expiry and retrospective review; it cannot bypass physical safety controls.'],audit_requirements=['The external access service records principal, purpose, scope, decision, time and evidence revision; this model keeps references, not a competing audit master.','Log exports, redactions, exceptional access and policy-driven deletions without retaining unnecessary sensitive payloads.']),
 agents_bootstrap=dict(filename='AGENTS.md',required_fields=['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL'],read_order=['AGENTS.md','spec.yaml and publication holds','Adopting Dimension roles and policies','Pinned master references and evidence access rules']))

coverage=dict(claim='Source-grounded proposed entity structure for physical robot and autonomous-machine evidence. Coverage is strongest for industrial and mobile-system concepts; no operational control, certification or universal completeness is claimed.',confidence='medium',checklist=[dict(dimension=d,status=s,notes=n) for d,s,n in [
 ('identity','covered','Unit, type, aliases and rebuild continuity are separated.'),
 ('lifecycle','covered','Maintenance and retirement impacts reference external masters.'),
 ('relationships','covered','Equipment, assembly, device, vehicle and maintenance links remain candidate bindings.'),
 ('temporal','covered','Effective, event, observation and ingestion times preserve uncertainty.'),
 ('provenance','covered','Source, method, revision and contrary assertions remain visible.'),
 ('ownership','covered','Owner, custodian, operator and reviewer roles are distinct.'),
 ('validation','gap','Research validation exists; nested instance schemas, safety review and executable conformance are incomplete.'),
 ('access','covered','Scoped access and local-agent restrictions cover sensitive evidence.'),
 ('retention and deletion','covered','Adopting records policy governs payload erasure and evidence holds.'),
 ('interoperability','gap','Conceptual OPC, SSN and fleet alignments need tested mappings and exact deployed versions.'),
 ('physical properties','covered','Units, method, conditions, frames and uncertainty accompany proposed property answers.'),
 ('recognition and observation','covered','Identity observations and sensed versus inferred results are distinguished.'),
 ('capabilities and behaviour','covered','Capability, mode, permission, task report and observed outcome are separate.'),
 ('hazards and authority','covered','Only scoped evidence and restrictions; all physical and safety control remains external.'),
 ('sector and regional profiles','gap','Personal-care, medical, aerial, marine, agricultural and road details require separate qualified review.'),
 ]],known_omissions=['Full ISO texts, legal applicability and licensed clause review remain incomplete.','Nested answer schemas, controlled vocabularies, cardinality profiles and adversarial instance fixtures are not implemented.','Calibration traceability, human factors, energy hazards and sector-specific assessment methods need profile work.','Exact neighbor versions, protocol patches, mapping loss and operational runtime conformance need verification.','Independent external review and direct HTTP source checks are absent.'],conflicts=[],regional_assumptions=['International standards are alignments, not automatically applicable law. OSHA evidence is US industrial guidance with older standard references.','Historical ALFUS context provides modelling distinctions only; no universal autonomy rating is adopted.','No comprehensive jurisdictional law or operational certification assessment was performed.'],adversarial_checks=['A robot operating manually remains the same physical entity; autonomy is contextual rather than its stable identifier.','An active controller or connected interface is not permission to move or evidence of a safe installation.','A stopped report cannot establish isolation, absence of residual energy or restart approval.','A tool change can invalidate previous capability and safety evidence without changing machine identity.','A mobile platform and manipulator with separate masters must not be merged solely because one controller reports both.','Loss of localization, stale telemetry and conflicting safety assertions stay unknown or disputed.','Collaborative use and learned AI are not required or universal autonomy levels.'])

result=dict(schema_version='1.0.0',model=model,sources=source_rows,structure=dict(bundles=bundles),functions=functions,composition=composition,service_layers=service,coverage=coverage)
write('codex.result.json',result)
write('codex.manifest.json',dict(model_id='WM-OBJ-024',provider='codex',status='complete',completed_at=NOW,result='codex.result.json',method='Local source-grounded research; not an external provider call',result_sha256=hashlib.sha256((HERE/'codex.result.json').read_bytes()).hexdigest()))
write('provider-attempts.json',dict(model_id='WM-OBJ-024',sequence=401,recorded_at=NOW,provider_policy='single-provider-waiver',owner_override='Skip Claude and Grok external passes; local package only.',providers=[dict(provider=p,status='skipped',attempt_count=0,result_admitted=False,reason='Owner instruction under research/provider-policy.json') for p in ('claude','grok')]))
write('source-http-checks.json',dict(model_id='WM-OBJ-024',method='Not attempted under owner-reported sandbox restriction; coordinator must run check_sources.py outside sandbox.',attempt_count=0,source_count=len(sources),http_200_count=0,sources=[dict(source_id=s['id'],url=s['url'],http_status=None,status='not-attempted',reason='Direct HTTP blocked by sandbox as stated by owner; no status measured.') for s in source_rows]))
registry=list(csv.DictReader((ROOT/'planning/VERCY-UNIFIED-MEGA-REGISTRY.csv').open(encoding='utf-8-sig',newline='')))
row=next(r for r in registry if r['model_id']=='WM-OBJ-024')
relations=[r for r in csv.DictReader((ROOT/'planning/VERCY-MODEL-RELATIONS.csv').open(encoding='utf-8-sig',newline='')) if 'WM-OBJ-024' in (r['source_model_id'],r['target_model_id'])]
assert not row['legacy_alias'] and not relations
write('registry-context.json',dict(registry_record=row,relations=relations,legacy_reconciliation='Not applicable: registry legacy_alias and existing_spec_ref are empty.',parent_disposition='WM-OBJ-006 candidate alignment only; no parent schema inheritance claimed.'))
prompt='# Local Codex research boundary\n\nExactly WM-OBJ-024, sequence 401. Only this run and its publication folder may be written. Provider passes skipped under owner waiver. No git or deployment.\n\n## Registry context\n\n'+json.dumps(row,indent=2)+'\n\n## Known relations\n\n'+json.dumps(relations)+'\n\nRegistry parent WM-OBJ-006 is a candidate alignment; no relation-ledger rows apply.\n\n## Previous-version material (non-authoritative)\n\nNo legacy alias or existing specification. Unreviewed supplement read as leads only; see source-review.md.\n\n## Machine-gate preflight\n\nFollow the research schema and preserve source, profile, conformance and review holds.\n'
(HERE/'codex.prompt.md').write_text(prompt,encoding='utf-8')
with (HERE/'source-verification.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=['source_id','url','version_or_date','browser_access','direct_http_status','review_status','notes']);w.writeheader()
    for s in source_rows:
        w.writerow(dict(source_id=s['id'],url=s['url'],version_or_date=s['version_or_date'],browser_access='Official text returned by web service; selected sections reviewed',direct_http_status='unmeasured',review_status='pending-independent-verification',notes=s['relevance']))
print('Serialized WM-OBJ-024 only: 8 sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts, 6 proposed functions.')
