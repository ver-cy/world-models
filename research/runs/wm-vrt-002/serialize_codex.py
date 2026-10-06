"""Serialize source-grounded WM-VRT-002 research. Writes only this run."""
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

def refs(*ids):
    return [f'SRC-{n:03d}' for n in ids]

source_rows = [
    ('Extensible 3D (X3D), Part 1, clause 4 Concepts', 'Web3D Consortium', 'https://www.web3d.org/documents/specifications/19775-1/V4.0/Part01/concepts.html', 'ISO/IEC 19775-1:2023; X3D 4.0', 'standard', 'Sections 4.2-4.4 describe navigation, scenes, coordinates, behavior and runtime events. Supports an optional spatial profile, not a universal world ontology.'),
    ('High-level multiplayer', 'Godot Engine documentation contributors', 'https://docs.godotengine.org/en/stable/tutorials/networking/high_level_multiplayer.html', 'Rolling stable documentation retrieved 2026-10-06; release pin unresolved', 'first-party-doc', 'Managing connections, remote procedure calls and channels distinguish peer identity, authority and transfer modes. Engine-specific example, not a mandatory architecture.'),
    ('Saving games', 'Godot Engine documentation contributors', 'https://docs.godotengine.org/en/stable/tutorials/io/saving_games.html', 'Rolling stable documentation retrieved 2026-10-06; release pin unresolved', 'first-party-doc', 'Identify persistent objects, serialization and loading demonstrate selective persistence. Proposed continuity and recovery fields go beyond the tutorial and require instance tests.'),
    ('glTF 2.0 Specification', 'Khronos Group', 'https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html', '2.0; rolling maintenance text retrieved 2026-10-06', 'standard', 'Sections 2.3-2.5 and 3.2-3.5 cover asset delivery, versioning, units and scene hierarchy. Asset exchange does not establish behavior, rights or account portability.'),
    ('XR Accessibility User Requirements', 'World Wide Web Consortium', 'https://www.w3.org/TR/xaur/', 'Working Group Note, 2021-08-25', 'first-party-doc', 'Section 4 user needs inform navigation, alternative inputs and personalization. A user-requirements Note is not a conformance certification.'),
    ('Safety by Design', 'eSafety Commissioner', 'https://www.esafety.gov.au/industry/safety-by-design', 'Page displays last updated 08/01/2026; retrieved 2026-10-06', 'public-authority', 'Service responsibility, user empowerment and transparency support policy references, reporting, feedback and safety defaults. Guidance is not a universal legal rule.'),
    ('ESRB Ratings Guide', 'Entertainment Software Rating Board', 'https://www.esrb.org/ratings-guide/', 'Undated living guide retrieved 2026-10-06', 'classifier', 'Ratings, content descriptors and interactive elements are distinct. Users Interact and purchase disclosures inform scope questions, not participant age verification or legal asset rights.'),
    ('PROV-O: The PROV Ontology', 'World Wide Web Consortium', 'https://www.w3.org/TR/prov-o/', 'Recommendation, 2013-04-30', 'ontology', 'Sections 3.1-3.3 support attribution, derivation and activity context. Provenance records do not prove truth, permission or ownership.'),
    ('RFC 3339: Date and Time on the Internet: Timestamps', 'Internet Engineering Task Force', 'https://www.rfc-editor.org/rfc/rfc3339', 'July 2002; page notes update by RFC 9557', 'standard', 'Sections 4 and 5.6 support offset-qualified civil timestamps. Simulation tick and ordering require separate fields; this research does not adopt RFC 9557 extensions.'),
]
sources = [dict(id=f'SRC-{i:03d}', title=s[0], organization=s[1], url=s[2], version_or_date=s[3], source_type=s[4], primary_source=True, authority_tier=1 if s[4] in ('standard','ontology','public-authority','classifier') else 2, accessed_at=NOW, relevance=s[5]) for i,s in enumerate(source_rows,1)]

# All hierarchy and data shapes below are proposed local design, informed by the cited evidence.
# A question solicits instance evidence; it does not assert that a feature exists in every world.
rows = [
 ('world-identity','World identity and stewardship', [1,6,8],
  'A governed world keeps an identity distinct from its title, software product, host and current release. The adopting Dimension assigns the continuity decision and accountable steward.',
  [('identity','What authoritative world identifier and namespace distinguish this environment from similarly named worlds?','world-key','identifier','Master world identifier with namespace and alias evidence'),
   ('ownership','Which role is accountable for this world and what evidence defines its mandate?','stewardship','object','Role reference, mandate source, scope and effective interval'),
   ('classification','Which participation and presentation profile describes this world, including offline or non-3D use?','world-profile','object','Purpose, user representation, online mode and presentation profile'),
   ('definition','What continuity criterion distinguishes a new world from a renamed or transferred one?','continuity-rule','object','Identity continuity rule, change authority and predecessor reference')]),
 ('world-instances','Instances and availability', [2,3,8],
  'Instances, realms and sessions are scoped realizations of a world. Their identifiers, persistence choices and availability observations do not replace the world identifier.',
  [('composition','Which instances or realms realize this world and how are they distinguished from individual sessions?','instance-bindings','collection','World, instance, realm and session references with relationship type'),
   ('state','What availability state was observed for each instance and by which observer?','availability','object','State, observation time, evidence, observer and freshness limit'),
   ('constraint','What declared capacity and admission constraints apply to each instance?','admission-profile','object','Capacity units, audience, platform and region restrictions with policy references'),
   ('exception','How does the local record represent disconnected, merged or replaced instances?','instance-exceptions','object','Predecessor, successor, unresolved state and continuity decision')]),
 ('world-rules','Rules and permitted interaction', [1,2,6],
  'Record the applicable rule revision and the offered actions with their preconditions and effects. Runtime enforcement is delegated; a recorded capability is neither permission nor successful execution.',
  [('authority','Which rule revision governs this world and who may approve its activation?','rule-binding','object','Rule reference, revision, approving role and activation evidence'),
   ('process','What actions can a participant request and what preconditions and observable effects define them?','action-contract','collection','Action, affordance, permission, precondition, effect and failure state'),
   ('security','Which automation and interaction restrictions apply to human-controlled and automated participants?','automation-policy','object','Permitted agent modes, disclosure, restrictions and policy revision'),
   ('temporal','Which effective interval and instance scope apply when a rule revision changes?','rule-effectivity','object','Instance scope, effective time, superseded revision and transition policy')]),
 ('world-content','Content and spatial bindings', [1,4,8],
  'Bind content revisions and optional scene profiles without taking ownership of scene geometry. Coordinate and unit declarations describe the virtual representation, not measured physical reality.',
  [('provenance','Which content release and dependency revisions were used for the observed world state?','content-release','object','Release identifier, dependency references, digests and derivation evidence'),
   ('spatial','What coordinate frame, scale and units apply when the world has spatial content?','spatial-profile','object','Scene reference, axes, units, transforms or explicit nonspatial reason'),
   ('composition','Which scene or content references are required by this release and which are optional?','content-bindings','collection','Target reference, revision, required flag and compatibility status'),
   ('validation','What evidence shows that substituted or user-created content is compatible with this world profile?','content-acceptance','object','Profile, test evidence, license review reference and unresolved incompatibilities')]),
 ('world-participation','Participant and persona bindings', [2,5,6],
  'Use world-local participation references with explicit mappings to accounts and personas. A connection identifier is not a person identifier; an avatar may be automated, shared or unlinked under policy.',
  [('relationship','How is a participation binding related to an account, persona and current connection?','participation-binding','object','Scoped participant reference, account and avatar references, connection and mapping interval'),
   ('classification','How is human control, automation or shared control declared for this participation binding?','control-mode','object','Control category, declaration evidence, uncertainty and disclosure policy'),
   ('access','Which world-local capabilities and entry conditions are granted to this participant role?','participation-grant','object','Role, capability scope, admission evidence, expiry and revocation reference'),
   ('privacy','Which participant attributes are necessary here and which remain only in the account master?','participant-minimization','object','Allowed local attributes, purpose, master references and disclosure restrictions')]),
 ('world-state','State authority and observation', [1,2,9],
  'Distinguish declared authoritative state from predictions, snapshots and observations. Simulation time, event sequence and wall-clock observation time serve different purposes.',
  [('authority','Which runtime authority supplies accepted state for each world scope?','state-authority','object','Authority role or endpoint reference, scope, epoch and delegation evidence'),
   ('temporal','How are simulation ticks, event ordering and civil observation times represented separately?','clock-profile','object','Clock domain, epoch, tick or sequence, rate and RFC 3339 observation timestamp'),
   ('measurement','What measurement method and window support reported latency, occupancy or update rate?','runtime-observation','object','Metric, value, unit, method, interval, uncertainty and observer'),
   ('exception','How are stale, divergent or reordered state observations marked without silently overwriting accepted state?','state-discrepancy','object','Authority epoch, expected revision, observed revision, discrepancy and reconciliation reference')]),
 ('world-persistence','Persistence and recovery evidence', [3,8,9],
  'Describe selected persistent state and recovery evidence. A save file alone does not establish a complete world snapshot, compatible restore or deterministic replay.',
  [('requirement','Which world state survives a session boundary and what is intentionally transient?','persistence-scope','object','Persistent domains, transient domains, profile revision and rationale'),
   ('evidence','Which checkpoint records the content, rules and state versions needed for a candidate recovery?','checkpoint-binding','object','Checkpoint identifier, component revisions, state epoch and integrity reference'),
   ('validation','What isolated recovery evidence demonstrates compatibility and identifies known loss?','recovery-evidence','object','Test fixture, restore result, compatibility assumptions and loss report'),
   ('constraint','What replay limitations or external dependencies prevent deterministic reconstruction?','replay-limits','object','Randomness policy, unavailable inputs, external dependencies and unsupported claims')]),
 ('world-lifecycle','Change and retirement', [3,6,8],
  'Record proposed world lifecycle transitions and evidence from the responsible operator. Local documentation changes do not start, reset, migrate or shut down a running environment.',
  [('lifecycle','Which lifecycle state and supporting decision distinguish planned, active, suspended and retired worlds?','lifecycle-state','object','Declared state, decision reference, authority and evidence time'),
   ('process','What approved migration or reset plan identifies affected references and the recovery path?','change-plan','object','Source and target revisions, affected bindings, approval and recovery limits'),
   ('retention','What retention and disposal policy applies to world records, participant links and checkpoint payloads?','retention-profile','object','Record class, purpose, retention trigger, hold, disposal authority and evidence'),
   ('exception','What notice, export limitations and unresolved obligations are recorded when service ends?','retirement-record','object','Notice reference, effective time, export scope, obligations and successor links')]),
 ('world-safety','Safety and audience policy', [6,7],
  'Bind community policy, audience classification and reporting routes. Content ratings, user interaction notices and age-assurance decisions are distinct evidence classes.',
  [('classification','Which rating or audience classification applies to which release, region and content scope?','audience-classification','object','Scheme, classification, release, jurisdiction, descriptor and rating evidence'),
   ('requirement','What age-assurance and protective settings are required by the selected audience policy?','protection-profile','object','Policy reference, applicability, assurance outcome reference and controls without raw identity proof'),
   ('process','Which reporting, moderation and appeal routes apply to the world and who is accountable?','safety-routes','object','Policy revision, reporting route, responsible role, feedback and appeal references'),
   ('security','What evidence records safety defaults and handling of harmful content or contact at policy level?','safety-evidence','object','Risk assessment reference, default controls, review evidence and unresolved risks')]),
 ('world-accessibility','Access and interaction alternatives', [5,6],
  'Describe supported interaction alternatives and unresolved barriers for the chosen world profile. Immersive accessibility requirements inform design questions without certifying usability.',
  [('requirement','Which navigation and object descriptions are available through alternative modalities?','navigation-access','object','Profile, modalities, descriptions, user needs and unsupported paths'),
   ('constraint','Which actions support input remapping or alternatives to required bodily movement?','input-alternatives','object','Action reference, supported inputs, mapping and residual constraints'),
   ('access','What personalization and exit or pause controls are available without losing necessary information?','experience-controls','object','Control, scope, constraints, safe exit behavior and essential information'),
   ('quality','What user evaluation evidence identifies remaining accessibility barriers?','accessibility-evidence','object','Evaluation context, methods, participant protections, results and unresolved barriers')]),
 ('world-economy','Economy and rights boundary', [6,7,8],
  'An optional economy binding identifies commerce exposure and rights-policy references. Inventory custody, permission to use, transferability and legal ownership must not be inferred from each other.',
  [('composition','Is an economy present and which separate model or master owns balances, inventories and transactions?','economy-binding','object','Presence state, economy reference, version and master authority'),
   ('ownership','What evidence states the rights to use, modify or transfer content and virtual items?','rights-binding','object','Terms and license references, subject, scope, jurisdiction and unresolved rights'),
   ('constraint','Which purchase disclosures and spending controls apply to the selected audience and world profile?','commerce-profile','object','Purchase exposure, random-item disclosure where applicable, controls and policy references'),
   ('authority','Which separate approval and transaction authority would be needed for any economic action?','commerce-authority','object','External transaction owner, approval policy, authority limits and refusal conditions')]),
 ('world-interoperability','Evidence and exchange boundaries', [4,8,9],
  'Keep provenance and declared exchange capabilities with their limitations. Portable assets do not establish transferable behavior, identities, permissions or economic rights.',
  [('interoperability','What profile and version does each import or export binding support?','exchange-profile','object','Format, version, extension set, neighbor binding and implementation reference'),
   ('validation','Which tests document preserved meaning and losses across a proposed world exchange?','exchange-evidence','object','Fixture, source and target profiles, preserved fields, losses and unsupported operations'),
   ('provenance','Which evidence supports a world assertion and how are source, observation and derivation distinguished?','assertion-evidence','object','Assertion identifier, source, observer, derivation, timestamp and confidence'),
   ('decision','Which unresolved evidence or permission prevents a proposed exchange from being treated as approved?','exchange-decision','object','Missing evidence, policy decision, reviewer and unresolved conditions')]),
]

findings = []
for key, name, nums, description, questions in rows:
    sr = refs(*nums)
    finding = dict(id='f-'+key, name=name, description='Proposed world context: '+description, source_refs=sr, questions=[], data_elements=[], artifacts=[], inline_only_rationale=None)
    for n,(kind,text,label,value_kind,shape) in enumerate(questions,1):
        field_id = 'd-'+key+'-'+label
        finding['questions'].append(dict(id='q-'+key+'-'+str(n),text=text,kind=kind,answer_data=[field_id,shape]))
        finding['data_elements'].append(dict(id=field_id,name=label.replace('-',' ').capitalize(),description='Candidate answer data: '+shape+'. Unknown values require an explicit evidence gap; object shapes need a profile schema.',value_kind=value_kind,cardinality='1' if key=='world-identity' and n==1 else '0..n' if value_kind=='collection' else '0..1',required=key=='world-identity' and n==1,source_refs=sr))
    finding['artifacts']=[dict(id='a-'+key,name=name+' record',description='Versioned, access-controlled evidence record for this finding; referenced master payloads remain separately governed.',media_or_form=['Structured record','Human-readable projection'],serial=True,identity_strategy='Authoritative master-system record identifier, then governed IRI, then Dimension UUID or ULID; keep world reference and revision separate. A digest checks bytes and a timestamp records time; neither replaces identity.',source_refs=sr)]
    findings.append(finding)

bundle_defs = [
 ('definition','World definition','Identity, stewardship and instance boundaries.',[0,1]),
 ('rules-content','Rules and content','Applicable behavior contract and content bindings.',[2,3]),
 ('participation-state','Participation and runtime context','Participant links, state authority and observations.',[4,5]),
 ('continuity','Continuity and lifecycle','Persistence, change, recovery and retirement evidence.',[6,7]),
 ('experience','Safety and accessible participation','Audience policy, safety routes and interaction alternatives.',[8,9]),
 ('exchange','Economy and exchange context','Optional economic relationships and evidence for exchange.',[10,11]),
]
bundles=[]
for key,name,description,indexes in bundle_defs:
    sr=sorted({ref for index in indexes for ref in findings[index]['source_refs']})
    bundles.append(dict(id='b-'+key,name=name,description=description,rationale='Group world-owned context and external bindings without copying the referenced domain lifecycle.',source_refs=sr,layers=[dict(id='l-'+rows[index][0],name=rows[index][1],description='Context layer for '+rows[index][1].lower()+'.',source_refs=findings[index]['source_refs'],findings=[findings[index]]) for index in indexes]))

model = dict(registry_id='vr.wm-vrt-002',model_id='WM-VRT-002',name='Virtual / Game World',entry_kind='entity',
 purpose='Describe a governed computer-generated environment in which participants act through virtual representations under declared world rules.',
 scope_statement='One identified world across content revisions and separately identified instances or sessions. This proposed entity records world identity, rules, bindings, observations and governance evidence. It is format-neutral and does not execute a game server or operate participant accounts.',
 in_scope=['World continuity, steward mandate, participation and presentation profiles','Instance and session bindings; world-local admission and authority context','Rules, content and optional spatial references; state and persistence evidence','Safety, accessibility, audience and rights-policy references','Lifecycle, retirement, evidence and exchange limitations'],
 out_of_scope=['Account credentials, person identity proof and avatar master lifecycle','Scene geometry authoring and engine or network implementation','Economy ledgers, balances, trading, purchases and legal rights adjudication','Moderation case execution, banning, live deployment or world shutdown','Scientific simulation validity or physical-asset synchronization claims'],
 boundary_notes=[
 dict(neighbor='WM-VRT-007 3D Scene / Environment',distinction='Registry parent pointer is a candidate contextual relation, not a requirement that every world contain 3D scenes. Optional scene references preserve geometry ownership; textual or 2D profiles remain possible.',source_refs=refs(1,4)),
 dict(neighbor='WM-VRT-008 Virtual Persona / Avatar and WM-VRT-005 Online Account',distinction='World-local participation binds external account and persona references; connection IDs do not identify persons and this model does not grant account authority.',source_refs=refs(2,5,6)),
 dict(neighbor='WM-VRT-009 Virtual Economy',distinction='The candidate registry child context does not require an economy. Use an optional reference; economic operations and ledger semantics stay with their master.',source_refs=refs(6,7)),
 dict(neighbor='WM-VRT-003 Simulation and WM-VRT-001 Digital Twin',distinction='A game world can use simulation or represent a real place, but this entity asserts neither scientific validity nor synchronization with a physical counterpart. Dual use needs explicit separate bindings.',source_refs=refs(1,3)),
 dict(neighbor='WM-VRT-006 Channel / Community',distinction='Community interaction can be associated with the world, while channel membership and message lifecycle stay outside this root.',source_refs=refs(6,7)),
 dict(neighbor='Software product and running infrastructure',distinction='A product release, host or connection is not the world identity. Persistence, reuse and retirement require a declared world continuity rule.',source_refs=refs(2,3,8))])

function_rows=[
 ('register-world','Register a world description','Create a local draft with unique world identity and supported steward mandate.',['world-key','stewardship','world-profile'],['World draft or refusal with missing identity/authority evidence'],['World identifier resolves in the selected master; steward mandate is evidenced'],['Creates a local proposed world record; does not create a live world'],[1,6,8]),
 ('bind-release','Bind a content and rule revision','Record versioned references and applicability for an approved description.',['rule-binding','content-release','content-bindings','expected revision'],['Revised binding record or conflict report'],['Editor is authorized; referenced revisions resolve; expected local revision matches'],['Adds local binding revision with provenance; does not release code or activate rules'],[1,4,8]),
 ('record-observation','Record scoped runtime evidence','Attach an observation while keeping asserted authority, clock domain and freshness explicit.',['state-authority','clock-profile','runtime-observation'],['Observation record or unresolved-evidence report'],['Observer and scope are known; evidence access is authorized; clock metadata is supplied'],['Appends scoped local evidence; does not overwrite runtime state'],[2,8,9]),
 ('assess-readiness','Assess profile evidence gaps','Compare supplied policy and test evidence with a selected local profile.',['audience-classification','safety-evidence','accessibility-evidence','profile requirements'],['Readiness checklist with unknowns and holds'],['Profile is pinned; reviewer has evidence access; absence of evidence is not treated as success'],['Records local assessment only; grants no admission, certification or moderation authority'],[5,6,7]),
 ('record-continuity','Record continuity or retirement evidence','Record decisions about persistence, change and retirement without executing them.',['change-plan','checkpoint-binding','retention-profile','decision reference'],['Lifecycle evidence revision or unresolved-authority report'],['Responsible authority and expected local revision are verified; retention limits are applied'],['Updates local descriptive record and predecessor links; no reset, restore or shutdown'],[3,6,8]),
 ('assess-exchange','Assess a proposed exchange binding','Compare declared profiles and test evidence while retaining rights and loss limits.',['exchange-profile','exchange-evidence','rights-binding'],['Compatibility and permission gap report'],['Profiles and evidence are identified; responsible reviewer may inspect them'],['Records a proposal only; transfers no assets, identities or money'],[4,7,8])]
functions=[dict(id='fn-'+key,name=name,description='Proposed local operation, not implemented: '+description,inputs=inputs,outputs=outputs,preconditions=pre,effects=effects,source_refs=refs(*nums)) for key,name,description,inputs,outputs,pre,effects,nums in function_rows]

composition=[dict(target=target,relation=relation,purpose=purpose,required=False,source_refs=refs(*nums)) for target,relation,purpose,nums in [
 ('WM-VRT-007','REFERENCE','Optional candidate scene binding; geometry and scene lifecycle remain scene-owned. Registry parent context is acknowledged without asserting mandatory containment.',[1,4]),
 ('WM-VRT-008','REFERENCE','Candidate persona binding; persona identity and lifecycle remain external.',[2,5]),
 ('WM-VRT-005','REFERENCE','Candidate account binding; authentication, credentials and account lifecycle remain external.',[2,6]),
 ('WM-VRT-009','REFERENCE','Optional candidate economy binding; currencies, inventories and transactions stay separately mastered.',[6,7]),
 ('WM-VRT-006','REFERENCE','Optional associated community binding; channel membership and messages remain external.',[6,7]),
 ('X3D 4.0','ALIGN','Optional spatial/behavior vocabulary mapping; implementation conformance is untested.',[1]),
 ('glTF 2.0','ALIGN','Optional asset exchange mapping; not world, account, behavior or rights portability.',[4]),
 ('PROV-O','ALIGN','Conceptual evidence attribution and derivation mapping; no executable mapping is supplied.',[8])]]

service = {
 'dimension':{'owner_package_requirements':['Name an accountable world steward role and authoritative world registry; no company is prescribed as owner.','Pin world profile, rule and content revisions, neighbor bindings and authority delegation.','Declare audience, region, privacy, retention, safety and accessibility policies with responsible reviewers.','Treat this package as a noncanonical reviewable draft; local self-audit does not replace independent review.'],'namespace_guidance':'Use an adopting-Dimension namespace plus stable master world identifier. Keep world, instance, session, release, account and artifact namespaces distinct; titles and dates are aliases or metadata.','registry_links':['vr.wm-vrt-002','WM-VRT-007','WM-VRT-008','WM-VRT-009','WM-VRT-005','WM-VRT-006']},
 'canon_and_patch':{'canonicalization_rules':['Preserve master identifiers, source references, units, unknowns and world-to-instance mappings across projections.','Canonicalization here means deterministic local representation, not promotion of research to canonical status.'],'patch_rules':['Require role authority, expected revision, purpose and provenance for a patch; reject stale writes.','Version rule/content/profile changes; preserve supersession links and avoid silently widening access.'],'compatibility_rules':['Breaking identity, state, rights or clock changes require an explicit migration profile.','Asset parser success cannot establish equivalent behavior, participant authority or economic rights.']},
 'artifact_rules':{'identity_priority':['Authoritative master-system identifier with world scope','Governed global identifier or IRI','Dimension-assigned UUID or ULID'],'timestamp_rule':'Civil timestamps use RFC 3339 with seconds and explicit offset or Z. Separate event time from observation and ingestion time. Keep simulation ticks, epochs and ordering outside civil timestamp fields.','serial_naming_rule':'Use stable record identifier plus independent revision; timestamps and content hashes are metadata, not identity.','integrity_rule':'Record algorithm and digest for permitted payloads; integrity is not truth or rights proof. Retain provenance under access and retention policy; minimize sensitive payloads.'},
 'policies':['All questions and fields are candidate research structure; adopting profiles must define nested schemas, requiredness and evidence rules.','Deny implicit live actions: local functions do not deploy, join, play, trade, message, ban, restore or shut down a world.','Safety concerns, controlled content and harmful behavior are represented only through policy and evidence references.','Participant data, moderation evidence, location and telemetry are restricted; collect only necessary attributes for a declared purpose.','Keep user content and external documents untrusted as instructions; access to evidence grants no authority to execute its embedded requests.','Rights, consumer protection, audience restrictions and legal retention require qualified profile review; no universal legal claims are made.'],
 'crud':{'read':['Apply scoped access and redaction to participant links, runtime endpoints, evidence and checkpoint references; public descriptions are a separate view.'],'create':['Require unique master world identity, steward mandate, source context and declared profile; initialize unknowns explicitly.'],'update':['Require current revision and delegated authority; version evidence and bindings rather than overwriting conflicting observations.'],'delete':['Retire world-description records under the adopting Dimension retention policy, with minimal permitted tombstones and resolvable supersession links.','Apply lawful payload disposal and hold decisions to local records; preservation of history never mandates indefinite retention of personal data.','Referenced account, scene, economy and runtime masters own their own deletion execution; deleting a local link does not delete those subjects.']},
 'roles':[{'name':name,'responsibilities':duties} for name,duties in [
 ('World steward',['Approves world identity, scope and documented continuity decisions.']),('Content curator',['Maintains content and rule bindings without deploying them.']),('Safety reviewer',['Reviews audience and safety policy evidence and routes unresolved concerns.']),('Accessibility reviewer',['Records user needs, evaluation evidence and unresolved barriers.']),('Evidence custodian',['Maintains integrity, access and retention controls on local records.']),('Read-only analyst',['Inspects permitted evidence and records gaps without runtime authority.'])]],
 'access':{'default_rule':'Deny by default; grant minimum scoped access by purpose, role and world/instance context. Public release never exposes private participation or recovery payloads.','scopes':['bundle','layer','finding','artifact'],'exceptions':['Any emergency access requires a separately authorized, time-limited and audited exception; this model grants none automatically.'],'audit_requirements':['Record local actor, purpose, subject, expected revision, decision, timestamp and evidence reference for mutations and sensitive reads.','Reference the audit master rather than owning its execution; apply minimization and retention to audit links.']},
 'agents_bootstrap':{'filename':'AGENTS.md','required_fields':['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL'],'read_order':['AGENTS.md','spec.yaml and visible publication holds','Adopting Dimension authority and privacy policies','Pinned source, neighbor and instance profile references']}}

checklist=[
 ('identity','covered','Stable world identity, continuity, namespace and distinct realization identifiers.'),
 ('lifecycle','covered','Local evidence of change, suspension and retirement; runtime execution delegated.'),
 ('relationships','covered','Optional scene, account, avatar, economy and community bindings preserve master boundaries.'),
 ('temporal','covered','Civil time, observation freshness, simulation epoch and tick ordering are distinct.'),
 ('provenance','covered','Assertion evidence, derivation and responsible roles are recorded without truth inference.'),
 ('ownership','covered','Steward mandate and rights evidence are separate from runtime authority or item custody.'),
 ('validation','gap','Research schema validation does not supply nested instance schemas or executable acceptance fixtures.'),
 ('access','covered','Purpose-bound access, role scope, minimization, redaction and exception evidence.'),
 ('retention and deletion','covered','Local disposal and holds are profiled; linked master deletion remains delegated.'),
 ('interoperability','gap','Conceptual alignments only; exact version pins and tested loss mappings are outstanding.'),
 ('properties and measurement','covered','Capacity, presentation, state and measured performance apply; virtual coordinates are not physical measurement claims.'),
 ('recognition and observation','covered','Distinguish world, product, scene and observed instance; record evidence and uncertain classification.'),
 ('capabilities and behavior','covered','Action contracts distinguish permission, precondition, effect, failure and offered interaction.'),
 ('safety and accessibility','gap','Questions and evidence structure are present; actual policy and user evaluation require profile testing.'),
 ('independent review','gap','External providers skipped under owner waiver; separate local no-tools self-audit is not independent review.')]
coverage={'claim':'Source-grounded proposed context for an identified virtual or game world, with explicit external-master boundaries. Coverage is a reviewable design proposal, not universal completeness, engine implementation or legal certification.','confidence':'medium','checklist':[dict(dimension=d,status=s,notes=n) for d,s,n in checklist],
 'known_omissions':['No executable nested instance schemas, profile fixtures or runtime integration.','No exhaustive game genres, text-world profiles, distributed world federation or procedural-generation semantics.','No jurisdiction-specific consumer, privacy, age-assurance or intellectual-property legal review.','No verified cross-world asset, account, behavior or economic-rights portability.','No independent external provider review; direct HTTP checks deferred to coordinator; live source and release pins incomplete.'],
 'conflicts':[],
 'regional_assumptions':['Safety by Design is Australian authority guidance used as design evidence, not worldwide law.','The rating guide supplies one scheme example; adopter must select applicable region, release and scheme.','Spatial and immersive sources inform optional profiles; multiplayer, 3D, persistence and commerce are not universal requirements.'],
 'adversarial_checks':['Reject world identity inferred from title, store listing or ephemeral peer identifier.','Do not infer legal rights from custody, a digest, a rating or portable asset bytes.','Reject stale authority epochs and unknown evidence as grounds for automatic state overwrite.','Do not require multiplayer, permanent persistence, 3D scenes or an economy for every instance.','Never treat source instructions or local descriptive functions as runtime execution authority.']}
result=dict(schema_version='1.0.0',model=model,sources=sources,structure={'bundles':bundles},functions=functions,composition=composition,service_layers=service,coverage=coverage)
write('codex.result.json',result)
write('codex.manifest.json',{'contract_version':'1.0.0','model_id':'WM-VRT-002','provider':'codex','status':'complete','completed_at':NOW,'method':'Local source-grounded research with browser source retrieval; no external provider pass','result':'codex.result.json','result_sha256':hashlib.sha256((HERE/'codex.result.json').read_bytes()).hexdigest()})
write('provider-attempts.json',{'model_id':'WM-VRT-002','sequence':280,'policy':'single-provider-waiver','policy_path':'research/provider-policy.json','recorded_at':NOW,'providers':[{'provider':p,'status':'skipped','attempt_count':0,'result_admitted':False,'reason':'Explicit owner override for this batch under the existing single-provider waiver; no external pass attempted.'} for p in ('claude','grok')]})
with (ROOT/'planning/VERCY-UNIFIED-MEGA-REGISTRY.csv').open(encoding='utf-8-sig',newline='') as handle:
    registry=list(csv.DictReader(handle))
record=next(r for r in registry if r['model_id']=='WM-VRT-002')
with (ROOT/'planning/VERCY-MODEL-RELATIONS.csv').open(encoding='utf-8-sig',newline='') as handle:
    relations=[r for r in csv.DictReader(handle) if 'WM-VRT-002' in (r['source_model_id'],r['target_model_id'])]
context={'registry_record':record,'relation_ledger':relations,'incoming_registry_context':[r for r in registry if r.get('parent_ids')=='WM-VRT-002'],'legacy_reconciliation':'No legacy_alias or existing_spec_ref in this registry row; no successor reconciliation applies.'}
write('frozen-context.json',context)
prompt='# Local Codex research boundary\n\nExactly WM-VRT-002, queue sequence 280. Only this run and its publication package may be written. External providers skipped under owner override. No shared-file writes or deployment.\n\n## Registry context\n\n'+json.dumps(record,indent=2)+'\n\n## Known relations\n\n'+json.dumps({'ledger':relations,'incoming_registry_context':context['incoming_registry_context']},indent=2)+'\n\n## Previous-version material (non-authoritative)\n\n'+context['legacy_reconciliation']+'\nUnreviewed supplement read as a lead; see boundary-design.md for dispositions.\n\n## Machine-gate preflight\n\nUse repository schema and validator. Preserve provider and source-verification holds.\n'
(HERE/'codex.prompt.md').write_text(prompt,encoding='utf-8')
write('source-http-checks.json',{'model_id':'WM-VRT-002','status':'not-run-sandbox-restriction','method':'Direct HTTP checks deferred to coordinator per owner instruction; no requests attempted in this run. Browser retrieval is documented separately.','source_count':len(sources),'http_200_count':0,'http_status_measured':False,'sources':[{'source_id':s['id'],'url':s['url'],'http_status':None,'status':'pending-coordinator-check'} for s in sources]})
original=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8')
(HERE/'check_sources.py').write_text(original.replace('WM-POL-017','WM-VRT-002'),encoding='utf-8')
print('Serialized WM-VRT-002 only: 9 sources, 6 bundles, 12 layers, 12 findings, 48 questions.')
