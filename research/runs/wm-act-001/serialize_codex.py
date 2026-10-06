"""Serialize the locally researched WM-ACT-001 proposal; writes only this run."""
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
    return [f'SRC-{i:03d}' for i in ids]

sources = [
    ('ESCO skills pillar', 'European Commission', 'https://esco.ec.europa.eu/en/about-esco/escopedia/escopedia/skills-pillar', 'Undated explanatory page accessed 2026-10-06; dataset release not imported', 'public-authority', 'Skill and knowledge concepts, scheme identifiers and occupational links support definition references, not proof that a particular bearer is capable.'),
    ('O*NET Content Model', 'U.S. Department of Labor', 'https://www.onetcenter.org/content.html', 'Live content-model overview accessed 2026-10-06; no database release imported', 'public-authority', 'Distinguishes worker abilities, skills, work activities, context and licensing. Occupational descriptors cannot establish individual competence.'),
    ('Semantic Sensor Network Ontology', 'World Wide Web Consortium', 'https://www.w3.org/TR/2017/REC-vocab-ssn-20171019/', 'Recommendation 2017-10-19, section 5.1 systems module', 'ontology', 'Conditional system capabilities and operating properties ground the machine profile. Generalizing this conditional pattern to other bearers is a local design proposal.'),
    ('SKOS Simple Knowledge Organization System Reference', 'World Wide Web Consortium', 'https://www.w3.org/TR/2009/REC-skos-reference-20090818/', 'Recommendation 2009-08-18, sections 4, 8 and 10', 'ontology', 'Concept schemes and qualified mapping relations inform external definition binding; similarity is not instance identity or operational substitutability.'),
    ('PROV-O: The PROV Ontology', 'World Wide Web Consortium', 'https://www.w3.org/TR/2013/REC-prov-o-20130430/', 'Recommendation 2013-04-30, sections 3 and 4', 'ontology', 'Entity, activity, agent, derivation and revision relations inform evidence provenance. Attribution of a record to its author differs from a capability attributed to a bearer.'),
    ('Verifiable Credentials Data Model v2.0', 'World Wide Web Consortium', 'https://www.w3.org/TR/2025/REC-vc-data-model-2.0-20250515/', 'Recommendation 2025-05-15, sections 2, 4.8, 4.10, 5.1 and 8.9', 'standard', 'Issuer, subject, validity and status separate claim authenticity from claim truth; privacy guidance informs disclosure policy. No credential verification implementation is provided.'),
    ('Web of Things Thing Description 1.1', 'World Wide Web Consortium', 'https://www.w3.org/TR/2023/REC-wot-thing-description11-20231205/', 'Recommendation 2023-12-05, sections 5.3.1.4, 5.3.1.6 and security vocabulary', 'standard', 'Action affordances distinguish interface descriptions, inputs, outputs and behavior hints from execution and security. The model uses conceptual alignment only.'),
    ('RFC 3339: Date and Time on the Internet: Timestamps', 'Internet Engineering Task Force', 'https://www.rfc-editor.org/rfc/rfc3339', 'July 2002, section 5.6; update applicability remains a profile review item', 'standard', 'Timestamp grammar supports seconds and explicit time offsets. Interval boundaries, recurring calendars and unknown dates require additional local policy.')
]
source_rows = [dict(id=f'SRC-{i:03d}', title=t, organization=o, url=u, version_or_date=v, source_type=s, primary_source=True, authority_tier=1, accessed_at=NOW, relevance=r) for i,(t,o,u,v,s,r) in enumerate(sources,1)]

model = dict(
    registry_id='vr.wm-act-001', model_id='WM-ACT-001', name='Function / Capability', entry_kind='aggregate',
    purpose='Describe a function and the context-qualified capability claims about bearers that may realize it, with evidence, capacity and explicit limits.',
    scope_statement='One governed function/capability dossier, identified independently of its revisions, contains one function description and separately identified capability specifications, bearer attributions and capacity statements relevant to that function. Function is the intended behavior or result; capability is the ability claimed to realize it. A dossier can exist without a bearer claim. The aggregate is a local proposed boundary, not an external standard class.',
    in_scope=['Stable dossier identity and versioned function input, output, intended effect and limitation descriptions.', 'Capability realization alternatives, bearer-specific claims, evidence links, conditional proficiency and capacity declarations.', 'Local status, comparison records, disclosure projections and revision traceability for these records.'],
    out_of_scope=['Skill and competency scheme definitions, canonical proficiency scales and their mapping governance belong to WM-PER-009 and scheme authorities.', 'Person, organization, asset and software master data; assessment execution, credential issuance and revocation systems.', 'Actual acts, workflow execution, scheduling, reservations, task assignment, permission enforcement, hiring decisions and service delivery.', 'Domain-specific operating instructions for hazardous or controlled activities; this model records only policy constraints and qualified authority references.'],
    boundary_notes=[
        dict(neighbor='WM-PER-009 Skill / Competency Definition', distinction='Reference pinned skill concepts and scale definitions when a human competency profile applies. Do not recreate the legacy skill taxonomy or infer bearer proficiency from an occupation.', source_refs=refs(1,2,4)),
        dict(neighbor='WM-ACT-002 Act; WM-ACT-003 Process / Workflow; WM-ACT-009 Method / Procedure', distinction='Function is a behavior description, capability is conditional potential, and an act is an occurrence. Link method and performance records without executing or owning them.', source_refs=refs(5,7)),
        dict(neighbor='WM-ACT-034 Assessment / Evaluation', distinction='Assessment outcomes can support a claim; local acceptance records do not conduct an assessment or certify competence.', source_refs=refs(5,6)),
        dict(neighbor='WM-PER-001 Person; WM-ORG-001 Organization; adopting asset or software master', distinction='Bearer identity and configuration are external. Collective capability is not inherited from every member, and membership alone supplies no realization evidence.', source_refs=refs(2,3,5)),
        dict(neighbor='WM-ACT-008 Plan / Schedule; WM-ACT-004 Service Definition', distinction='Conditional capacity declarations are neither reservations nor promises to deliver a service. Available time and contractual commitments remain externally mastered.', source_refs=refs(3,7,8)),
        dict(neighbor='Credential, authority and access systems', distinction='Issuer, bearer, local custodian and relying party are distinct roles. A capability claim or accessible endpoint grants no permission to act. Local withdrawal does not revoke an external credential.', source_refs=refs(6,7))
    ])

# All hierarchy, questions and local controls below are proposed design, not normative
# requirements of the cited standards. Source-review.md identifies the narrow anchors.
definitions = [
 ('definition','Definition and binding','Keep the function description separate from the capabilities and schemes that can realize it.',[
  ('identity','Dossier identity','A stable dossier has one function scope and separately identified subordinate records.',refs(4,5,7),[
   ('identity','Which authoritative identifier and revision identify this dossier and its function description?',['master namespace','dossier ID','function ID','revision ID']),
   ('definition','What intended behavior or result makes this a function description rather than an occurrence?',['purpose','boundary','expected outcome','excluded act IDs']),
   ('classification','Which bearer classes and domain profile does this function scope permit?',['person/organization/system class','profile reference','scope exclusions']),
   ('lifecycle','When does a changed function meaning require a successor dossier instead of a compatible revision?',['identity policy','breaking change criteria','successor link'])],
   [('dossier-key','Dossier key','identifier','1',True,'Authoritative master identifier; never synthesized from name, level and date.'),('function-contract','Function description','object','1',True,'Own function ID and revision, purpose, expected inputs, outputs and domain scope.')], 'Function scope record'),
  ('binding','Capability and skill binding','Link capability specifications to the function; skill and scale masters remain external.',refs(1,2,4),[
   ('relationship','Which capability specification is claimed to realize this function, and is the link necessary, sufficient or only proposed?',['capability ID and revision','realization role','conditions','review status']),
   ('interoperability','Which scheme concept, version and language are referenced for an applicable human skill?',['WM-PER-009 binding','scheme URI','release','concept URI','language']),
   ('quality','What information is lost when a broader, narrower or close external concept is used?',['mapping reference','relation type','loss notes','use restrictions']),
   ('exception','How is a capability represented when no suitable external skill concept exists?',['local capability specification','scope note','unmapped status','review request'])],
   [('capability-link','Capability realization link','object','1..n',True,'Separately identified capability specification and qualified function relation; this can remain a proposal without any bearer attribution.'),('skill-binding','Skill definition binding','reference','0..n',False,'Versioned external concept and mapping references; local labels are display aliases only.')], 'Definition binding record')]),
 ('claims','Bearer claims','State who claims which bearer can realize the function without merging the bearer and issuer.',[
  ('attribution','Claim attribution','Each attribution has its own identity, author, bearer, capability revision and evidential state.',refs(5,6),[
   ('identity','Which claim identifier links exactly which bearer to which capability revision?',['claim ID','bearer master reference','capability revision','claim scope']),
   ('provenance','Is this claim self-declared, assessed, inferred or imported, and who made it?',['claim basis','asserting party','source record','derivation method']),
   ('ownership','Who stewards the local claim and who controls correction of its external evidence?',['custodian role','bearer rights channel','issuer authority','correction route']),
   ('evidence','What supports, contradicts or leaves this capability attribution unknown?',['evidence references','contrary evidence','acceptance status','unknown reason'])],
   [('attribution','Attribution record','object','0..n',False,'Independent claim ID, bearer reference, capability reference, asserting role, evidence status and scope; separate competing claims are retained.')], 'Capability attribution record'),
  ('qualification','Proficiency and acceptance','Scale-based competence and quantitative system performance are different kinds of claim.',refs(1,2,3,6),[
   ('measurement','Which applicable proficiency scale and descriptor qualify the claim, or why is a scale inapplicable?',['external scale reference','version','level','descriptor','not-applicable reason']),
   ('constraint','Under which task conditions and assessment scope can this qualification be relied on?',['task scope','assessment reference','conditions','limitations']),
   ('validation','What acceptance rule distinguishes claimed, supported, disputed and unknown ability?',['profile rule revision','evidence sufficiency','acceptance status','reviewer role']),
   ('exception','How is a claim handled when scales disagree or have no validated conversion?',['original values','incomparability reason','mapping evidence','review route'])],
   [('qualification','Qualification statement','object','0..n',False,'Scale binding or explicit inapplicability, level or descriptor, method reference, limitations and acceptance status. No mandatory universal numeric score.')], 'Qualification basis record')]),
 ('conditions','Operating conditions and capacity','Represent where and when a claim applies without scheduling or authorizing work.',[
  ('envelope','Operating envelope','Conditions, resources and configuration bound realization claims.',refs(3,7),[
   ('requirement','Which resources, configuration and preconditions are necessary for the claimed capability?',['resource master references','configuration revision','preconditions','unknown prerequisites']),
   ('spatial','Which location or environmental conditions bound the capability statement?',['location reference','environment range','units','condition profile']),
   ('measurement','What observable criterion and uncertainty establish whether the operating envelope holds?',['observable','method reference','tolerance','uncertainty','observation time']),
   ('security','Which separate authorization and hazard policy checks are required before anyone may exercise the capability?',['policy references','qualified authority','prohibited contexts','external authorization status'])],
   [('envelope','Condition envelope','object','0..n',False,'Capability and bearer/configuration scope, required resources, environment ranges, observation basis and restriction references.')], 'Operating envelope record'),
  ('capacity','Capacity and availability','A declared rate or window is evidence-qualified and never silently becomes a booking.',refs(3,8),[
   ('measurement','What quantity per period or concurrent volume is declared, with which units and quality conditions?',['quantity','unit','denominator interval','concurrency limit','quality threshold']),
   ('temporal','For which effective window and observation time is this capacity declaration applicable?',['effective start/end','boundary convention','observation time','calendar reference']),
   ('quality','Is the capacity measured, estimated, theoretical or committed elsewhere, and what supports that status?',['capacity kind','evidence reference','uncertainty','external commitment reference']),
   ('constraint','Which shared resource or existing commitment prevents capacity statements from being added together?',['resource pool reference','overlap constraints','external allocation snapshot','unknown availability'])],
   [('capacity','Capacity statement','object','0..n',False,'Independently identified quantity/rate, units, quality conditions, capacity kind, effective window and shared-resource limitations.')], 'Capacity declaration')]),
 ('realization','Realization and effects','Describe realization alternatives and potential consequences without executing a plan.',[
  ('dependencies','Composition and alternatives','Requirements combine through explicit all-of or any-of relations, not an implicit sum of abilities.',refs(3,5,7),[
   ('composition','Which capabilities or resources are jointly required and which are alternatives for this function?',['dependency IDs','all-of/any-of expression','configuration scope','evidence references']),
   ('relationship','What evidence supports a collective bearer claim beyond the abilities of its members?',['collective bearer reference','integration evidence','member role references','scope']),
   ('validation','How are dependency cycles, unresolved references and incompatible alternatives reported?',['graph check result','unresolved IDs','cycle witness','compatibility reasons']),
   ('process','Which method or workflow reference describes realization while retaining its own execution ownership?',['method reference','workflow version','responsible external master','binding status'])],
   [('dependency','Realization dependency','object','0..n',False,'Qualified all-of/any-of requirements with stable endpoint references; aggregation and collective sufficiency are proposed and require domain evidence.')], 'Realization dependency map'),
  ('effects','Behavior and effect limits','Input/output descriptions and affordance hints do not prove successful execution or reversibility.',refs(7,3),[
   ('definition','What inputs and outputs describe the function at the required granularity?',['input schema reference','output schema reference','units','error shape']),
   ('state','Which expected effect or state transition is described and which remains an untested claim?',['pre-state','expected post-state','effect basis','uncertainty']),
   ('constraint','Which effects are reversible, compensable, irreversible or unknown under the stated profile?',['effect classification','compensation reference','limits','authority requirements']),
   ('exception','Which failure modes and missing prerequisites must be disclosed with the affordance?',['failure categories','exception conditions','hazard policy reference','unknown behavior'])],
   [('behavior','Behavior description','object','1',True,'Function-level inputs, outputs, preconditions, effects and failure categories; endpoint bindings are references only. Interface safe/idempotent hints are not physical safety certification.')], 'Function effect contract')]),
 ('assurance','Evidence and validity','Preserve evidence origin, contradictory observations and time-qualified acceptance.',[
  ('evidence','Evidence provenance','Link evidence to the exact claim; source attribution is not a claim of truth.',refs(5,6),[
   ('evidence','Which assessment, credential or observed act supports this specific claim and scope?',['evidence master ID','claim ID','scope correspondence','evidence type']),
   ('provenance','How was each evidence item obtained and transformed before use here?',['issuer','source locator','derivation chain','digest','retrieval time']),
   ('validation','What was checked for authenticity, status and substantive relevance, and what was not checked?',['verification report reference','check time','verifier role','unchecked aspects']),
   ('quality','Which contrary observations or sampling limitations prevent generalizing the evidence?',['contrary act references','sample conditions','selection limitations','review disposition'])],
   [('evidence','Evidence link','object','0..n',False,'Evidence master identity, claim binding, provenance, integrity and separately recorded authenticity, status and relevance checks.')], 'Claim evidence index'),
  ('validity','Claim lifecycle and time','Revision, withdrawal, expiry and knowledge about ability must not collapse into one state.',refs(5,6,8),[
   ('temporal','What effective interval, issue time and recording time belong to the claim revision?',['valid from/until','issue time','recorded time','offset','unknown boundary']),
   ('lifecycle','Which role and evidence authorize suspension, correction, supersession or withdrawal of this local claim?',['transition','reason','authorizing role','evidence','prior revision']),
   ('state','How does credential expiry or unavailable status affect reliance without asserting that actual ability disappeared?',['credential status','status freshness','reliance decision','ability unknown state']),
   ('event','Which observed change triggers reassessment without automatically fabricating a new result?',['configuration change reference','new contrary evidence','reassessment request','pending state'])],
   [('validity','Claim revision status','object','0..n',False,'Per-claim history with effective/recorded times, transition authority and separate credential status, reliance state and ability claim.')], 'Claim revision ledger')]),
 ('reliance','Reliance and stewardship','Create bounded comparisons and disclosure views under role-specific authority.',[
  ('matching','Requirement comparison','Comparison is a reviewable local record; absent evidence is not proof of inability.',refs(1,2,4,6),[
   ('requirement','Which external requirement and version is compared against the capability claim?',['requirement reference','task/service owner','criteria','required context']),
   ('decision','Which criteria are met, unmet, unknown or incomparable, and on what evidence?',['criterion-level results','claim revisions','rule revision','explanation']),
   ('interoperability','What approved mapping and unit or scale conversion permits this particular comparison?',['mapping master reference','conversion basis','loss report','unmapped fields']),
   ('authority','Who reviews a comparison before a consequential assignment or decision in the external system?',['review role','decision authority reference','appeal route','no-assignment marker'])],
   [('comparison','Comparison record','object','0..n',False,'External requirement binding, per-criterion evidence and four-state result. Not a universal ranking, assignment or decision engine.')], 'Capability comparison report'),
  ('disclosure','Disclosure and disposition','Protected bearer claims and evidence need purpose-limited views and record-specific retention.',refs(6,5),[
   ('access','Which recipient and purpose may access the function, claim and supporting artifact separately?',['recipient role','purpose','scope grants','expiry','redacted fields']),
   ('privacy','Which minimal view answers the request without exposing unnecessary bearer or assessor data?',['projection fields','pseudonymous reference','disclosure basis','correlation risk']),
   ('retention','Which retention rule and hold determine when local claim payloads and evidence links may be disposed of?',['record category','policy reference','hold status','disposition authority','tombstone scope']),
   ('ownership','How can a bearer dispute an attribution while preserving the issuer record and a traceable correction outcome?',['dispute reference','issuer correction route','local restriction','resolution reference'])],
   [('disclosure','Disclosure and retention binding','object','1',True,'Recipient/purpose policy bindings, redaction rules, retention schedule and dispute route for the dossier; external evidence remains under its own master.')], 'Disclosure and retention profile')])
]

bundles=[]
for bid,bname,bdesc,layers in definitions:
    built=[]
    for lid,lname,desc,srefs,qs,ds,artifact in layers:
        stem='act-cap-'+lid
        finding=dict(id=stem+'-finding',name=lname,description='Proposed local context: '+desc,source_refs=srefs,
            questions=[dict(id=stem+f'-q{i:02d}',kind=k,text=t,answer_data=a) for i,(k,t,a) in enumerate(qs,1)],
            data_elements=[dict(id=stem+'-data-'+key,name=name,description=d,value_kind=kind,cardinality=card,required=req,source_refs=srefs) for key,name,kind,card,req,d in ds],
            artifacts=[dict(id=stem+'-artifact',name=artifact,description='Versioned local representation of '+lname.lower()+'. Record explicit unknowns and external master references; this is a candidate artifact, not an implemented schema.',media_or_form=['structured record','human-readable review projection'],serial=True,identity_strategy='Authoritative master-system ID first; otherwise governed IRI, then assigned UUID/ULID. Artifact ID is separate from dossier, revision, source locator and content digest; time is metadata.',source_refs=srefs)],inline_only_rationale=None)
        built.append(dict(id=stem+'-layer',name=lname,description=desc,source_refs=srefs,findings=[finding]))
    bundles.append(dict(id='act-cap-'+bid+'-bundle',name=bname,description=bdesc,rationale='This proposed grouping separates '+bname.lower()+' from neighboring concerns and externally mastered processes.',source_refs=sorted(set(r for l in built for r in l['source_refs'])),layers=built))

functions=[]
for key,name,description,inputs,outputs,preconditions,effects,srefs in [
 ('register','Register dossier revision','Create the local function/capability description with subordinate IDs and explicit gaps.',['function scope','capability links','master identities','policy revision'],['draft revision or refusal reasons'],['Authorized dossier steward','No conflicting identifier; required scope fields supplied'],['Creates only a local draft; does not attribute a capability to a bearer'],refs(4,5,7)),
 ('attribute','Record capability attribution','Record a sourced assertion with issuer and bearer separated.',['claim source','bearer reference','capability revision','evidence state'],['claim revision or refusal reasons'],['Authorized claim writer','Claim basis explicit; external references resolve or are marked unresolved'],['Adds local claim without certifying ability or issuing a credential'],refs(5,6)),
 ('link-evidence','Link and qualify evidence','Attach evidence references and existing verification outcomes to a scoped claim.',['claim revision','evidence reference','check report','contrary material'],['qualified evidence link or refusal reasons'],['Authorized evidence role','Claim revision current; evidence access allowed'],['Records provenance and check limitations; does not run an assessment or infer truth from a signature'],refs(5,6)),
 ('declare-capacity','Record capacity declaration','Store a conditional rate or availability statement with measurement basis.',['claim revision','capacity quantity and units','effective window','conditions and shared resources'],['capacity revision or refusal reasons'],['Authorized capacity declarer','Denominator, quality conditions and evidence kind explicit; current revision matches'],['Changes local capacity declaration; does not allocate resources or accept work'],refs(3,8)),
 ('compare','Prepare bounded comparison','Record a criterion-level comparison for review using authorized pinned evidence.',['requirement reference','claim revisions','approved mapping/rules','use context'],['met/unmet/unknown/incomparable results with explanations, or refusal'],['Authorized purpose and read scope','Pinned rule set exists; missing or incompatible inputs produce unknown or incomparable'],['Creates reviewable report only; does not rank people or make an external assignment'],refs(1,2,4,6)),
 ('revise','Record local claim transition','Apply a permitted revision or local withdrawal without changing the external issuer record.',['claim ID and expected revision','requested transition','reason and authority evidence'],['new local revision or concurrency/authority refusal'],['Authorized transition role','Expected revision matches; retention and holds evaluated'],['Supersedes local reliance state with traceable history; never revokes external credentials or erases other masters'],refs(5,6,8))
]:
    functions.append(dict(id='act-cap-fn-'+key,name=name,description='Proposed, unimplemented local operation. '+description,inputs=inputs,outputs=outputs,preconditions=preconditions,effects=effects,source_refs=srefs))

composition=[]
for target,rel,purpose,srefs in [
 ('WM-PER-009','REFERENCE','Skill and competency concept, scale and mapping definitions remain with their scheme master; optional human profile binding.',refs(1,2,4)),
 ('WM-PER-001','REFERENCE','Bearer identity for person attributions; no copied person lifecycle or protected-trait inference.',refs(2,6)),
 ('WM-ORG-001','REFERENCE','Organization bearer and issuer references with independent collective-capability evidence.',refs(5,6)),
 ('WM-ACT-002','REFERENCE','Observed act evidence; own execution, event identity and effects remain external.',refs(5,7)),
 ('WM-ACT-003','REFERENCE','Workflow realization description only; no process orchestration.',refs(5,7)),
 ('WM-ACT-009','REFERENCE','Applicable method and prerequisites only; no procedure execution.',refs(3,7)),
 ('WM-ACT-034','REFERENCE','Assessment result and method evidence, without owning assessment lifecycle.',refs(5,6)),
 ('WM-ACT-008','REFERENCE','External calendar and commitment evidence; declarations are not reservations.',refs(3,8)),
 ('WM-ACT-004','REFERENCE','Service definition requiring or realizing the function; no service commitment inferred.',refs(7)),
 ('https://www.w3.org/TR/2017/REC-vocab-ssn-20171019/','ALIGN','Conditional system capability pattern for applicable machine profiles only; no universal equivalence.',refs(3)),
 ('https://www.w3.org/TR/2023/REC-wot-thing-description11-20231205/','ALIGN','Action affordance concept and effect hints where an interface binding exists; no execution permission.',refs(7)),
 ('https://www.w3.org/TR/2025/REC-vc-data-model-2.0-20250515/','ALIGN','Optional credential evidence carrier; proof/status validation is external and does not prove capability.',refs(6))
]:
    composition.append(dict(target=target,relation=rel,purpose='Proposed binding: '+purpose,required=False,source_refs=srefs))

service=dict(
 dimension=dict(owner_package_requirements=['Identify the accountable dossier steward, bearer reference authorities and claim issuers by role and master IDs.', 'Declare adopting domain, namespace, profile version, access basis and applicable retention policy.', 'Pin definition, scale, evidence and external model bindings before operational use; expose unresolved bindings.'],namespace_guidance='Use governed dossier, function, capability and claim namespaces with distinct IDs. Source URLs, labels, dates and content hashes are not interchangeable with identity.',registry_links=['vr.wm-act-001','WM-PER-009','WM-ACT-002','WM-ACT-034']),
 canon_and_patch=dict(canonicalization_rules=['Preserve one function scope per dossier, separate function/capability/claim/evidence IDs and explicit unknowns.', 'Normalize units only with recorded conversion and original values; retain scheme version and language.'],patch_rules=['Require writer authority and expected revision; create a new revision with reason and source evidence.', 'Breaking changes in function meaning require successor identity and migration review; do not rewrite issuer evidence.'],compatibility_rules=['A concept mapping does not establish interchangeable bearers or comparable levels.', 'Old comparisons retain pinned inputs; updated claims require fresh evaluation under the external decision process.']),
 artifact_rules=dict(identity_priority=['Authoritative master-system identifier','Governed global identifier or IRI','Assigned UUID or ULID in the adopting Dimension'],timestamp_rule='Use RFC 3339 timestamps with seconds and an explicit offset or Z. Separate effective/event time, issue time and observation/ingestion time. Preserve unknown times; interval and recurring-calendar semantics require a profile.',serial_naming_rule='Use stable dossier and artifact IDs plus separate revision IDs. Serial artifacts include evidence links, claims and capacity declarations. Dates may appear in display labels but never serve as identity.',integrity_rule='Record content digest, algorithm, provenance and authorized revision link. A matching digest verifies bytes only, not competence, currency or authority.'),
 policies=['All semantic structures and operations here are proposed local design; sources anchor distinctions and alignment, not compliance certification.', 'Ability, authority, availability, obligation and willingness are separate; do not derive one from another.', 'Do not infer individual ability from occupational averages, protected traits, group membership or a credential alone.', 'Use human review under the adopting policy for consequential decisions and contested evidence; preserve explanation and correction routes.', 'Hazardous domains remain at policy and restriction level. No operational instructions or automatic permission are provided.'],
 crud=dict(read=['Resolve dossier and source revisions under recipient/purpose scope. Redact protected bearer and assessor details; indicate withheld or stale evidence without treating it as absence.'],create=['Require authorized steward, stable ID, function scope and governing profile. Bearer attributions remain absent until an actual claim and source are recorded.'],update=['Use compare-and-swap revision checks, retain contrary evidence and append correction provenance. Recompute no external state.'],delete=['Retire or supersede local records under the adopting retention/disposition policy. Apply active holds, authorized payload deletion and minimal lawful tombstones; do not retain personal payloads indefinitely for history.', 'The adopting storage/disposition service executes deletion. Referenced credential, person, organization, assessment and act masters retain their own lifecycle; local deletion cannot revoke or erase them.']),
 roles=[dict(name=n,responsibilities=r) for n,r in [
 ('Dossier steward',['Own the local function boundary, revision policy and reference bindings.']),('Claim issuer',['Assert or correct only claims within evidenced authority; distinguish self-declaration from assessment.']),('Bearer or representative',['Provide authorized statements, request restricted views and dispute errors without silently rewriting issuer evidence.']),('Evidence reviewer',['Record scope, provenance, limitations and contradictory evidence; separate authenticity from substantive reliance.']),('Relying reviewer',['Use authorized views, document comparison purpose and route consequential decisions to their owner.']),('Access and retention administrator',['Enforce scoped access and authorized disposition through external services.'])]],
 access=dict(default_rule='Deny bearer-level claims and evidence access unless a role and purpose grant applies. Public function descriptions require an explicit publication decision; a public descriptor does not expose evidence.',scopes=['bundle','layer','finding','artifact'],exceptions=['Record authorized exception basis, approving role, scope, expiry and audit reference; exceptions do not override external issuer control.'],audit_requirements=['Log reading of protected evidence and all claim, mapping, status and disclosure changes in the adopting audit system.', 'Keep decision inputs and reason references sufficient for review subject to lawful minimization and retention.']),
 agents_bootstrap=dict(filename='AGENTS.md',required_fields=['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL'],read_order=['Adopting Dimension owner and access policies','AGENTS.md','Pinned specification and publication holds','Bound external definitions and authorized evidence'])
)

checklist=[
 ('identity','covered','Dossier, function, capability, claim and artifact IDs are distinct; revisions and dates are not identity.'),
 ('lifecycle','covered','Draft, corrected, disputed, suspended, withdrawn and superseded local records; external credential transitions are delegated.'),
 ('relationships','covered','Function realization, bearer claims, collective dependencies and external definitions use qualified references.'),
 ('temporal','covered','Effective, issue and recorded times remain distinct; recurring calendars are externally bound.'),
 ('provenance','covered','Evidence identity, derivation and verification limitations attach to exact claim revisions.'),
 ('ownership','covered','Steward, issuer, bearer, assessor and relying roles have different authority; no universal ownership claim.'),
 ('validation','gap','Research schema passes are distinct from executable instance schemas, mapping tests and domain assessments, which remain to be implemented.'),
 ('access','covered','Recipient/purpose restrictions and minimal projections apply down to artifacts.'),
 ('retention and deletion','covered','Local payload disposition and minimal lawful history follow external retention execution; issuer records are not erased here.'),
 ('interoperability','gap','Conceptual ESCO, O*NET, SKOS, SSN, PROV-O, credential and WoT alignments require version-pinned bindings and fixtures.'),
 ('direct properties','covered','Function purpose, input/output shape, effect claims, conditions and capacity are direct abstract-record properties.'),
 ('physical properties','not-applicable','The dossier itself has no mass, size or material. Bearer and environmental measurements are referenced with units, method, conditions, time and uncertainty.'),
 ('recognition and observation','covered','Definition, attribution, evidence and actual performance are distinguishable; observed acts do not prove unrestricted potential.'),
 ('capabilities and possible actions','covered','Realization alternatives, preconditions, effects, reversibility, failure modes and policy hazards are described without execution.'),
 ('independent review','gap','Claude and Grok skipped under the owner waiver; separate local Codex audit is not external review.'),
 ('source verification','gap','Eight official documents were accessible through the web tool with selected sections reviewed; direct HTTP status and current applicability were not measured.')
]
coverage=dict(claim='Source-grounded proposed aggregate for a function/capability dossier, with role-separated claims, context-qualified capacity and reference-owned skill definitions. Reviewable draft only; no claim of universal coverage, independent review or executable conformance.',confidence='medium',checklist=[dict(dimension=d,status=s,notes=n) for d,s,n in checklist],known_omissions=['Nested instance schemas, concrete adapter bindings, executable comparison rules and domain acceptance fixtures.', 'Empirical models of skill decay, calibrated proficiency conversion, team sufficiency and shared-resource capacity aggregation.', 'Qualified review of employment, licensing, privacy, accessibility, safety and sector-specific reliance policy in each adopting jurisdiction.', 'Verification of current source versions, licensing and complete domain applicability; restoration of independent review.'],conflicts=[],regional_assumptions=['ESCO and O*NET are illustrative European and United States occupational resources; neither supplies universal function definitions or bearer certifications.', 'SSN and WoT apply to system/interface profiles. Applying their distinctions to human and organizational claims is a local abstraction, not normative equivalence.'],adversarial_checks=['A valid credential about a bearer can support an authentic claim whose substantive competence remains unknown.', 'Expiry changes evidential reliance, not a proven fact that the bearer lost ability.', 'Two claims with the same bearer, capability, level and day can remain distinct issuer assertions.', 'A high occupational requirement score cannot be copied as a personal proficiency score.', 'Two nominal capacities sharing a resource cannot be summed without an external allocation model.', 'An accessible action affordance, idempotence hint or capability record grants no permission and proves no physical safety.', 'A hidden or absent assessment yields unknown rather than incapable; incompatible scales yield incomparable.', 'Withdrawal of a public profile does not revoke issuer evidence; retention history does not authorize perpetual personal data storage.'])
result=dict(schema_version='1.0.0',model=model,sources=source_rows,structure={'bundles':bundles},functions=functions,composition=composition,service_layers=service,coverage=coverage)
write('codex.result.json',result)
write('codex.manifest.json',dict(contract_version='1.0.0',model_id='WM-ACT-001',provider='codex',status='complete',completed_at=NOW,output='codex.result.json',output_sha256=hashlib.sha256((HERE/'codex.result.json').read_bytes()).hexdigest(),mode='source-grounded-local-authoring',independent_external_review=False))
write('provider-attempts.json',dict(model_id='WM-ACT-001',sequence=227,policy='single-provider-waiver',policy_path='research/provider-policy.json',owner_override_date='2026-10-06',providers=[dict(provider=p,status='skipped',attempt_count=0,result_admitted=False,reason='Owner explicitly prohibited external passes for this model under the existing waiver.') for p in ('claude','grok')],active_provider='codex'))
write('source-http-checks.json',dict(model_id='WM-ACT-001',method='Not attempted: direct HTTP blocked in sandbox per owner instruction. Coordinator checker prepared.',attempt_count=0,source_count=len(source_rows),http_200_count=0,sources=[dict(source_id=s['id'],url=s['url'],http_status=None,checked_at=None,status='not-attempted',reason='Owner-reported sandbox restriction; web content access is documented separately.') for s in source_rows]))

with (ROOT/'planning/VERCY-UNIFIED-MEGA-REGISTRY.csv').open(encoding='utf-8-sig',newline='') as h:
    row=next(r for r in csv.DictReader(h) if r['model_id']=='WM-ACT-001' and r['record_plane']=='world-model')
with (ROOT/'planning/VERCY-MODEL-RELATIONS.csv').open(encoding='utf-8-sig',newline='') as h:
    relations=[r for r in csv.DictReader(h) if r['source_model_id']=='WM-ACT-001' or r['target_model_id']=='WM-ACT-001']
context={'registry_record':row,'relations':relations,'legacy_path':row['existing_spec_ref'],'legacy_sha256':hashlib.sha256((ROOT/row['existing_spec_ref']).read_bytes()).hexdigest(),'supplement_path':'card-supplements/world-k1-function-and-capability.json','supplement_sha256':hashlib.sha256((ROOT/'card-supplements/world-k1-function-and-capability.json').read_bytes()).hexdigest(),'relation_review':'No ledger edges for WM-ACT-001 at read time. Proposed references reconcile the registered K1 split and preserve target ownership.'}
write('frozen-context.json',context)
# English context summary only: source files remain untouched and hashes identify them.
(HERE/'codex.prompt.md').write_text('# WM-ACT-001 local research input\n\nExactly sequence 227. Only this run and publications/wm-act-001-function-capability may be written. No Git, external provider calls or deployment.\n\n## Registry context\n\n'+json.dumps(row,ensure_ascii=True,indent=2)+'\n\n## Known relations\n\n'+json.dumps(relations,indent=2)+'\n\n## Previous-version material (non-authoritative)\n\nK1 describes function definitions, capability attributions, proficiency, evidence and capacity. Reconcile the registered split: WM-PER-009 owns skill/competency schemes. Reject wildcard imports, date-derived claim identity, guaranteed yes/no verification and blanket bearer authority over issuer records. Legacy hashes and paths are in frozen-context.json.\n\n## Machine-gate preflight\n\nFollow research/model-research.schema.json; separate local no-tools audit after freeze; expose source, profile, conformance and independent-review holds.\n',encoding='utf-8')
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-ACT-001')
(HERE/'check_sources.py').write_text(checker,encoding='utf-8')
print('Serialized WM-ACT-001 only; 8 sources, 6 bundles, 12 layers/findings, 48 questions, 12 artifacts, 6 proposed operations.')
