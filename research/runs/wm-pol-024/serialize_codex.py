"""Serialize a bounded, source-grounded custody research proposal."""
import csv
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
MID = 'WM-POL-024'
NOW = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def write(name, value):
    (HERE / name).write_text(json.dumps(value, ensure_ascii=True, indent=2)+'\n', encoding='utf-8')

def refs(*nums):
    return [f'SRC-{n:03d}' for n in nums]

source_defs = [
    ('General comment No. 35: Article 9 (Liberty and security of person)', 'United Nations', 'https://docstore.ohchr.org/SelfServices/FilesHandler.ashx?enc=9JW1tJOQ1Coin5kUXbMaNpU3rJLDvn1rcQFYbybAOWkhVAJ99Ht8Yplx9RY8CR2a1PsFfTNwQHJQdTjgTj%2BvzQ%3D%3D', 'CCPR/C/GC/35, 16 December 2014', 'public-authority', 'Human Rights Committee interpretation of ICCPR article 9. Sections I, II, IV and V support deprivation classification, arbitrary detention concerns and differentiated review. This is interpretation, not a custody authorization or a universal procedural calendar.'),
    ('Body of Principles for the Protection of All Persons under Any Form of Detention or Imprisonment', 'United Nations', 'https://www.refworld.org/policy/legalguidance/unga/1988/18881', 'General Assembly resolution 43/173, 9 December 1988', 'public-authority', 'Principles 2, 4, 10-18, 23-26 and 29-35 support authority, chronology, rights, health access and remedies. Official UNHCR-hosted reproduction of UN guidance; normative principles are distinguished from locally applicable law.'),
    ('United Nations Standard Minimum Rules for the Treatment of Prisoners (the Nelson Mandela Rules)', 'United Nations', 'https://www.refworld.org/sites/default/files/legacy-pdf/en/2016-1/5698a3a44.pdf', 'A/RES/70/175 adopted 17 December 2015; distributed 8 January 2016', 'public-authority', 'Selected rules 5-10, 24-32, 54-57, 68-72 and 83-85 support prison records, health confidentiality, complaints and independent oversight. Prison-oriented minimum standards; applicability to other custody settings requires profile review.'),
    ('Police custody', 'Council of Europe', 'https://rm.coe.int/16806cea2f', 'CPT/Inf(92)3-part1, 1992; official landing page dated 13 April 2017', 'public-authority', 'Paragraphs 36-42 support early access safeguards, information, interview record references and an individual custody record. CPT standards do not confer legal authority or certify an adopting system.'),
    ('Immigration detention', 'Council of Europe', 'https://rm.coe.int/16806fbf12', 'CPT/Inf(2017)3, March 2017', 'public-authority', 'Introduction and sections 1-2 distinguish non-punitive immigration detention, individual review, alternatives and safeguards. Historical factsheet is not a current national immigration-law profile.'),
    ('Directive 2013/48/EU on access to a lawyer and communication during deprivation of liberty', 'European Union', 'https://eur-lex.europa.eu/eli/dir/2013/48/oj/eng', '22 October 2013; OJ L 294, 6 November 2013', 'legislation', 'Articles 1-9 and 13 provide a scoped EU criminal-procedure example for counsel, communication, confidentiality, recorded derogations, waiver and vulnerability. National implementation and territorial applicability remain unverified.'),
    ('Directive (EU) 2016/680 on personal data processing by competent authorities', 'European Union', 'https://eur-lex.europa.eu/eli/dir/2016/680/oj/eng', '27 April 2016; OJ L 119, 4 May 2016; current consolidation unverified', 'legislation', 'Selected official indexed excerpts for articles 5, 7 and 16 support storage review, data quality and correction/restriction. Full retrieval returned a challenge. Used only as a limited criminal-law processing example; not a universal custody privacy regime.'),
]
sources = [dict(id=f'SRC-{i:03d}', title=s[0], organization=s[1], url=s[2], version_or_date=s[3], source_type=s[4], primary_source=True, authority_tier=1, accessed_at=NOW, relevance=s[5]) for i,s in enumerate(source_defs,1)]

model = {
 'registry_id':'vr.wm-pol-024', 'model_id':MID, 'name':'Detention / Custody', 'entry_kind':'entity',
 'purpose':'Describe one person-specific episode of deprivation of liberty through qualified authority references, custody continuity, safeguards and accountable records.',
 'scope_statement':'A persistent custody episode record, potentially spanning several custodians and places, for deprivation of liberty by or attributable to public authority. Recording includes alleged, disputed or apparently unlawful custody and does not recognize its legality. Policy-level structure only: no detention, transfer, interrogation, restraint, release or clinical action is executed by this model. Selected police, prison and immigration evidence supports a shared research core; specialized profiles remain incomplete.',
 'in_scope':['Episode identity and uncertain person linkage, observed deprivation and legal-status assertions','Authority and review references, chronology, transfers, location accountability and actual end-of-custody evidence','Rights communication, counsel, contact, health-access metadata, accommodations, complaints and controlled record continuity'],
 'out_of_scope':['Person, facility, authority, judgment, sentence, investigation and clinical master records','Tactical confinement, surveillance, interrogation, transport, restraint, force, escape prevention or evasion instructions','Deciding lawfulness, computing an authoritative release date, issuing or executing custody orders or making clinical decisions','Private child-custody arrangements and property chain of custody; comprehensive armed-conflict, mental-health and juvenile detention profiles'],
 'boundary_notes':[
  {'neighbor':'WM-POL-023 Enforcement Action','distinction':'Registry parent is a candidate alignment, not a mandatory sentence-enforcement parent. Immigration custody and disputed deprivation need not implement a judgment. No enforcement execution is owned here.','source_refs':refs(1,5)},
  {'neighbor':'WM-POL-021 Judgment / Legal Decision and WM-POL-022 Sanction / Sentence','distinction':'Reference separately mastered acts and sentences when relevant. An order, sentence or release decision is distinct from observed custody and its actual cessation.','source_refs':refs(1,2)},
  {'neighbor':'Person, facility, health record and independent investigation','distinction':'Local custody assertions point to external masters. Care-access status never copies clinical notes or privileged legal advice; an oversight referral is not an investigation outcome.','source_refs':refs(3,4)},
  {'neighbor':'Non-custodial restriction and specialized deprivation profiles','distinction':'Classification follows facts and applicable legal interpretation rather than building type or administrative label. House arrest can be deprivation; voluntary presence can be non-custodial. Specialized settings need additional reviewed profiles.','source_refs':refs(1,5)},
 ],
}

# Findings and question shapes are local research design, not quoted schemas.
rows = [
 ('identity','Episode identity', 'Person and episode binding', [2,3,4],
  'Keep episode identity independent of person identity, local booking numbers and later corrections. A disputed or unknown identity is an explicit state, not grounds to omit the episode.',
  [('identity','Which master episode reference and qualified person reference identify this record?','episode_id,person_ref,issuing_authority'),
   ('quality','Which identity assertions are provisional, disputed or reconciled?','assertion_ref,verification_state,correction_ref'),
   ('relationship','Which earlier or concurrent episodes are related without being merged?','related_episode_ref,relation_basis,reviewer'),
   ('ownership','Which custodian maintains this episode record and which authority controls its processing?','record_steward_ref,controller_ref,responsibility_period')],
  'Episode binding record','Identifiers and matching evidence references; no automatic biometric or demographic matching.'),
 ('classification','Custody classification', 'Observed deprivation and profile', [1,5],
  'Separate observed deprivation, asserted legal category and disputed legality. Police, remand, sentenced and immigration labels select candidate profiles; neither an order nor a facility label proves lawfulness.',
  [('definition','What reported facts establish deprivation of liberty rather than a lesser restriction?','observation_ref,reporter,classification_rationale'),
   ('classification','Which custody category and jurisdiction profile are asserted for each interval?','category_code,profile_ref,effective_interval'),
   ('constraint','Which profile limitations or disputes prevent relying on the current classification?','dispute_ref,missing_profile,review_status'),
   ('composition','Which specialist profile is needed for a child or another setting outside this reviewed core?','specialist_profile_ref,applicability_reason,unresolved_gap')],
  'Classification assessment reference','Qualified assessment, profile version and uncertainty; no machine determination of legality.'),
 ('authority','Legal authority', 'Grounds and decision references', [1,2,5],
  'Record asserted grounds and responsible authorities separately from their validation. Missing or conflicting authority evidence triggers a review flag while the reported custody remains recordable.',
  [('authority','Which legal provision and competent authority are cited for the current deprivation?','legal_basis_ref,authority_ref,applicability_interval'),
   ('evidence','Which order or other authority evidence is available and which is missing or disputed?','act_ref,version,evidence_state'),
   ('decision','Which recorded assessment addresses necessity or alternatives where the applicable profile requires it?','assessment_ref,profile_requirement,reviewer'),
   ('provenance','Who asserted each ground and when was its supporting evidence observed?','assertor_ref,observed_at,evidence_ref')],
  'Authority evidence index','External legal acts and assessments remain authoritative in their own systems.'),
 ('review','Review and time', 'Liberty review obligations', [1,2,5],
  'Track applicable review and time-limit assertions with source rules, triggers and uncertainty. Review at the instance of the person, automatic appearance and periodic review are distinct. No universal duration or clock reset is assumed.',
  [('temporal','Which event starts each applicable review or duration rule and what time uncertainty remains?','trigger_ref,event_time,precision,rule_version'),
   ('requirement','Which automatic, requested or periodic review duties apply to this custody category?','review_type,rule_ref,applicability_decision'),
   ('process','What review was requested or held and which decision and communication evidence exist?','request_ref,hearing_ref,decision_ref,communication_ref'),
   ('exception','Which missing, disputed or overdue review matters require qualified human attention?','unresolved_issue,due_time_basis,responsible_role')],
  'Review obligation register','An evidence-backed reminder register, not an authoritative legal deadline calculator.'),
 ('continuity','Custody continuity', 'Admission and transfer intervals', [2,3,4],
  'Distinguish onset of deprivation from facility admission, handover and record entry. A change of place or custodian does not itself terminate deprivation or restart its legal clock.',
  [('event','Which evidence records the onset of deprivation and each later admission?','event_ref,event_kind,reported_time,source_ref'),
   ('spatial','Which place and responsible custodian are evidenced for each interval?','place_ref,custodian_ref,interval,confidence'),
   ('relationship','Which sending and receiving records support a transfer and continuity of responsibility?','transfer_ref,sending_record_ref,receiving_record_ref'),
   ('validation','Where do chronology, custody acknowledgment or location records conflict or leave a gap?','gap_interval,conflicting_refs,review_status')],
  'Custody continuity ledger','Only accountability metadata and referenced records; no routes, staffing plans or transport procedures.'),
 ('cessation','End of custody', 'Cessation and continuing obligations', [1,2,3],
  'Separate a release decision from actual cessation and from administrative record closure. Transfer can continue custody; death or disappearance is not successful release. Open inquiries and record duties can survive the episode.',
  [('state','Is deprivation continuing, reported ended, disputed or unknown at the latest observation?','custody_state,observed_at,evidence_ref'),
   ('lifecycle','What event actually ended this episode and how is it distinguished from transfer or file closure?','end_event_ref,end_category,successor_episode_ref'),
   ('evidence','Which evidence supports actual release separately from any release instruction?','release_decision_ref,cessation_evidence_ref,unresolved_delay'),
   ('requirement','Which care, property, record-access or inquiry obligations remain after the reported end?','continuing_obligation_ref,responsible_role,status')],
  'Episode outcome record','References to cessation evidence and continuing responsibilities; no release authorization.'),
 ('information','Rights information', 'Explanation and understanding', [2,4,6],
  'Record what rights information was communicated and whether it was accessible. A form receipt is evidence of a step, not proof of understanding or a waiver of rights.',
  [('requirement','Which reasons and rights information were due under the pinned profile?','information_requirement_ref,profile_version,trigger_ref'),
   ('event','What information was actually given and when?','notice_ref,provided_at,communicator_ref'),
   ('access','Which language, interpretation or accessible format was requested and supplied?','language,accommodation_ref,provision_evidence'),
   ('quality','Which evidence or dispute concerns comprehension, missing explanation or a declined acknowledgment?','understanding_evidence_ref,dispute_ref,followup_status')],
  'Rights information record','Notice version and provision evidence; no presumption that a signature establishes effective exercise.'),
 ('contact','Counsel and contact', 'Access and qualified restrictions', [4,5,6],
  'Track requested and effective access to counsel, chosen contacts and consular assistance. Keep advice confidential and distinguish personal choice, valid waiver, inability to communicate and a reasoned restriction.',
  [('access','Which counsel or communication requests were made and when was access actually available?','request_ref,recipient_role,requested_at,access_evidence'),
   ('privacy','Which recipient was chosen or lawfully designated and what disclosure preference applies?','recipient_ref,choice_or_designation_ref,scope'),
   ('exception','Which restriction or waiver is asserted and what basis, duration, review and revocation evidence exists?','restriction_ref,waiver_ref,time_limit,review_ref,revocation_ref'),
   ('security','Which metadata can evidence confidential access without exposing advice or endangering a protected contact?','minimum_metadata,restricted_reference,recipient_policy')],
  'Safeguard access record','No counsel conversation content; consular contact is not automatically authorized by nationality.'),
 ('health','Health and support', 'Care access and accommodations', [2,3,4],
  'Represent care requests, timely access and support needs at a minimum-necessary level. Clinical decisions and medical files remain under health-professional governance, including continuity on transfer.',
  [('process','Which care request or admission assessment is referenced and what access outcome is evidenced?','care_request_ref,assessment_ref,access_status'),
   ('authority','Which independent health service is responsible for the referenced clinical record?','health_service_ref,clinical_record_ref,access_policy'),
   ('requirement','Which disability, age, pregnancy, communication or dependent-support need calls for an individualized accommodation?','need_reference,accommodation_ref,review_status'),
   ('relationship','Which receiving care service acknowledgment supports continuity at transfer or release?','handover_ref,receiving_service_ref,acknowledgment_state')],
  'Care and support access summary','Restricted references and service status only; no diagnoses, clinical triage algorithm or treatment instructions.'),
 ('conditions','Conditions and treatment', 'Safeguard concerns and restrictions', [3,4,5],
  'Link episode-specific concerns about treatment and living conditions to accountable review. Facility assessment, disciplinary adjudication and incident investigation remain separate. No force or restraint technique is described.',
  [('evidence','Which reported treatment or material-condition concern affects this person and interval?','concern_ref,affected_interval,reporter_ref'),
   ('constraint','Which referenced measure restricts the person further and which safeguard review is applicable?','measure_ref,profile_rule_ref,review_ref'),
   ('measurement','Which external observation supports a conditions claim and records method, time, units and uncertainty where relevant?','observation_ref,method,units,observed_at,uncertainty'),
   ('validation','Which corrective response is evidenced and which unresolved concern remains?','response_ref,verification_ref,unresolved_issue')],
  'Treatment concern register','References to observations and responses; completing the register never certifies safe or lawful conditions.'),
 ('oversight','Complaints and oversight', 'Protected challenge and inquiry', [2,3],
  'Preserve confidential complaint and oversight pathways independently of ordinary staff visibility. Referrals, investigation results and remedies are different evidence states. Death, disappearance and serious harm require separate accountability records.',
  [('access','Which confidential route allowed the person or representative to raise a complaint without ordinary custodian screening?','complaint_ref,recipient_role,access_route_ref'),
   ('authority','Which body received the referral and how is its independence or competence evidenced?','oversight_body_ref,mandate_ref,referral_receipt'),
   ('state','Which allegations, inquiries, findings and remedies remain pending, contested or concluded?','allegation_ref,inquiry_ref,outcome_ref,remedy_ref,status'),
   ('requirement','Which preservation and follow-up obligations apply to a reported death, disappearance, serious injury or ill-treatment concern?','incident_ref,preservation_ref,followup_owner,due_basis')],
  'Protected oversight index','Confidential payload remains outside general episode views; a referral does not prove investigation or resolution.'),
 ('records','Record governance', 'Correction, disclosure and retention', [3,7],
  'Maintain a qualified history, recipient-specific access and lawful disposal. Local record versioning is a design proposal; cited standards do not prescribe this schema. Legal holds do not justify indefinite retention of all personal data.',
  [('provenance','Which source, author and revision support each fact or assessment and its correction?','assertion_ref,source_ref,author_ref,revision_ref,assessment_flag'),
   ('privacy','Which requestor can access which record view under what purpose and applicable rule?','requestor_role,purpose,view_scope,rule_ref,redaction_basis'),
   ('retention','Which retention review, preservation hold or lawful disposal decision governs each record category?','category,retention_rule_ref,hold_ref,review_at,disposal_ref'),
   ('interoperability','Which external identifiers, profile versions and meaning losses accompany a record exchange?','master_refs,profile_version,mapping_ref,loss_report')],
  'Record governance register','Evidence of correction and disclosure decisions with restricted payloads, version references and policy-qualified retention.'),
]

bundles=[]
bundle_defs=[('episode','Episode and classification','Identify the episode and its reviewed scope.'),('legal','Authority and review','Separate asserted power from actual and continuing justification.'),('timeline','Continuity and cessation','Represent custody across places and distinguish true cessation.'),('rights','Information and communication','Evidence practical access without treating documentation as waiver.'),('welfare','Care and treatment','Track person-specific safeguards at policy level.'),('accountability','Oversight and record governance','Protect challenge routes and accountable handling of sensitive records.')]
for b,(bid,bname,bdesc) in enumerate(bundle_defs):
    layers=[]
    for key,lname,fname,ns,desc,questions,aname,adesc in rows[b*2:b*2+2]:
        sr=refs(*ns)
        qs=[{'id':f'q-{key}-{i}','text':q,'kind':kind,'answer_data':fields.split(',')} for i,(kind,q,fields) in enumerate(questions,1)]
        elements=[]
        for i,(_,_,fields) in enumerate(questions,1):
            elements.append({'id':f'de-{key}-{i}','name':f'{fname} answer group {i}','description':'Candidate fields: '+fields.replace(',', ', ')+'. Distinguish unknown, disputed, not applicable and withheld; nested executable schema remains a hold.','value_kind':'object','cardinality':'0..n','required':False,'source_refs':sr})
        finding={'id':f'f-{key}','name':fname,'description':desc,'source_refs':sr,'questions':qs,'data_elements':elements,'artifacts':[{'id':f'a-{key}','name':aname,'description':adesc,'media_or_form':['Structured record or restricted reference index'],'serial':True,'identity_strategy':'Authoritative master-system record ID first; governed IRI second; Dimension-assigned UUID or ULID third. Revisions retain stable logical identity and explicit version; date and digest are not sole identity.','source_refs':sr}],'inline_only_rationale':None}
        layers.append({'id':f'l-{key}','name':lname,'description':desc,'source_refs':sr,'findings':[finding]})
    bundles.append({'id':f'b-{bid}','name':bname,'description':bdesc,'rationale':'Proposed grouping of related episode evidence; not a required hierarchy in the cited instruments.','source_refs':list(dict.fromkeys(r for l in layers for r in l['source_refs'])),'layers':layers})

function_defs=[
 ('register','Register reported episode','Create a local episode record, including reported custody with missing authority evidence.',['episode reference','qualified or provisional person reference','report and its provenance'],['provisional episode record','missing authority and identity flags'],[2,3]),
 ('link-authority','Link authority and review evidence','Attach versioned external grounds, review or decision references without determining their legal effect.',['episode revision','authority or review reference','assertor and evidence status'],['updated reference index','unresolved or conflicting evidence report'],[1,2]),
 ('record-continuity','Record custody observation','Append an admission, transfer, cessation or uncertain continuity observation without executing any physical action.',['episode revision','event reference and kind','event and observation times','custodian acknowledgment when available'],['qualified continuity revision','gap or contradiction report'],[2,3,4]),
 ('record-safeguard','Record safeguard access evidence','Record provision, request, restriction or unresolved gap using minimum necessary metadata.',['episode revision','safeguard event reference','profile and recipient policy'],['safeguard evidence revision','human review flags'],[3,4,6]),
 ('review-obligations','Review supplied obligation dates','Compare evidenced review dates and current observations using a pinned human-approved rule interpretation; return unknown when triggers or rules are unresolved.',['episode revision','approved obligation and due-date evidence','reference time and uncertainty'],['non-authoritative reminder or unknown status','missing input report'],[1,5]),
 ('prepare-view','Prepare authorized record view','Build a local purpose-limited view and loss report, subject to applicable access and confidentiality duties. No transmission occurs.',['episode revision','requestor entitlement evidence','purpose and approved view policy'],['local redacted view or refusal','disclosure review record and mapping losses'],[3,7]),
]
functions=[]
for key,name,desc,inputs,outputs,ns in function_defs:
    functions.append({'id':'fn-'+key,'name':name,'description':'Proposed, unimplemented local operation. '+desc,'inputs':inputs,'outputs':outputs+['refusal with reason when local write or access authority is absent'], 'preconditions':['Authorized record-processing role and lawful purpose; this grants no power over the person','Current revision checked for concurrency and referenced evidence preserved with uncertainty','Applicable profile and confidentiality boundaries are explicit; missing facts are not manufactured'],'effects':['Only the permitted local projection changes; an attributable revision records the reason','No detention, extension, release, transfer, contact, adjudication or clinical act is performed','Failure leaves prior record intact and returns unresolved inputs for qualified review'],'source_refs':refs(*ns)})

composition=[
 {'target':'WM-POL-023','relation':'ALIGN','purpose':'Candidate registry-parent alignment to Enforcement Action. Custody is not universally sentence enforcement; execution remains external.','required':False,'source_refs':refs(1,5)},
 {'target':'WM-POL-021','relation':'REFERENCE','purpose':'Optional judgment, custody-review or release-decision reference; local chronology does not author legal acts.','required':False,'source_refs':refs(1,2)},
 {'target':'WM-POL-022','relation':'REFERENCE','purpose':'Optional sentence reference for sentenced custody; sentence calculation and sanction lifecycle stay external.','required':False,'source_refs':refs(1,3)},
 {'target':'Person identity master','relation':'REFERENCE','purpose':'Qualified or provisional subject identity; do not duplicate person lifecycle or infer guilt. Binding identifier remains an adopting-profile hold.','required':False,'source_refs':refs(3)},
 {'target':'Facility and authority masters','relation':'REFERENCE','purpose':'Place and accountable organization references with valid-time intervals; no facility operations or tactics.','required':False,'source_refs':refs(2,4)},
 {'target':'Clinical and independent oversight record masters','relation':'REFERENCE','purpose':'Restricted care-access and inquiry references only. Medical decisions, confidential complaint payloads and investigations stay separately governed.','required':False,'source_refs':refs(2,3)},
]

service={
 'dimension':{'owner_package_requirements':['Accountable custodial record steward and lawful data controller roles, distinct from authority to detain','Pinned jurisdiction and custody-category profile with human responsibility for legal interpretation','Master bindings, access policy, independent oversight route and lawful retention schedule','Unknown and disputed identity, authority and whereabouts must remain representable without legitimizing custody'],'namespace_guidance':'Use stable Dimension-owned episode and artifact namespaces without person names, locations or sensitive statuses in public identifiers. Sources motivate safeguards; namespaces and operations are local design proposals.','registry_links':['vr.wm-pol-024','WM-POL-023 candidate alignment','WM-POL-021 and WM-POL-022 optional references']},
 'canon_and_patch':{'canonicalization_rules':['Keep episode ID stable across local booking aliases, custodian changes and corrections; scope any episode split and cross-link without resetting legal time','Separate effective event time, observation time and record time; retain unknown precision and conflicting assertions','Never canonicalize an allegation into a proven fact or a complete record into lawful custody'],'patch_rules':['Require role, purpose, current revision and evidence for edits; preserve attributable corrections and contested assertions','Link superseded versions without overwriting original evidentiary meaning; restrict or erase payload when applicable law requires, with a minimal lawful audit record'],'compatibility_rules':['Version jurisdiction profiles and mappings; disclose unsupported categories and lossy projections','No mandatory order or sentence field may prevent documenting apparent unlawful deprivation; machine schema is not a legal permission gate']},
 'artifact_rules':{'identity_priority':['Authoritative master-system identifier qualified by issuer','Governed global identifier or IRI','Dimension-assigned UUID or ULID when no master identity exists'],'timestamp_rule':'Use RFC 3339 with seconds and an explicit offset or Z for precise timestamps. Keep event time separate from observation and ingestion time. If seconds or an offset are unknown, preserve the raw time, precision and uncertainty instead of inventing them.','serial_naming_rule':'Serial artifacts use episode ID, stable artifact ID and revision; timestamps are metadata and never the sole identifier.','integrity_rule':'Record digest and provenance for received versions and authorized corrections; a digest proves byte integrity only. Confidential content is not placed in general audit logs. Retention and erasure rules also apply to replicas and exports.'},
 'policies':['Policy-level research only. No operational confinement, force, interrogation or evasion guidance and no autonomous decisions affecting liberty.','Do not infer guilt, legal validity, compliance or effective access from a booking code, signed form or completed checklist.','Record unknown and contested authority, identity and continuity; preserve allegation attribution and permit protected review without granting a custodian a veto.','Clinical content, privileged advice and protected complaints are separate from routine custody metadata.','Source 7 is a limited EU criminal-law data example. Immigration, health, juvenile and other records need their own reviewed legal bases; no universal retention period is asserted.','Do not treat public package metadata as permission to disclose personal custody instances.'],
 'crud':{'read':['Authenticate and verify purpose and entitlement for the particular view; provide legally required person, counsel and oversight access through a timely controlled route','Log access without privileged content; expose unknown evidence states and source holds'], 'create':['Register a reported episode with provisional identity when necessary; record missing authority rather than suppressing the report','Require authority to process the record, not proof that the underlying deprivation is lawful'], 'update':['Use attributable revisions, concurrency checks and correction propagation to authorized recipients','Keep underlying reports, disputed conclusions and resolved corrections distinguishable subject to lawful retention'], 'delete':['Retire obsolete projections and apply a reviewed retention and deletion schedule with explicit preservation holds','Authorized erasure or restriction may remove sensitive payloads while retaining only lawful minimal tombstones; no indefinite history mandate','Local record deletion never ends custody, nullifies an order or cancels an inquiry']},
 'roles':[{'name':n,'responsibilities':r} for n,r in [
 ('Record steward',['Maintain episode identity, evidence quality and correction continuity']),
 ('Competent legal reviewer',['Assess applicable grounds, time rules and legal effects outside automated local functions']),
 ('Independent health professional',['Control clinical records and communicate only necessary care-access information']),
 ('Person or authorized representative',['Exercise applicable information, challenge and correction rights through protected views']),
 ('Independent oversight reviewer',['Receive protected complaints and inspect evidence within a verified mandate']),
 ('Data protection and records officer',['Review purpose, access, retention, holds and lawful disposal'])]],
 'access':{'default_rule':'No public access to custody instances. Deny unauthorized access while supporting legally required person, counsel, health and oversight access through verified purpose-specific views; routine custodian permission is not a universal prerequisite.','scopes':['bundle','layer','finding','artifact'],'exceptions':['Applicable-law access and disclosure duties take precedence over a routine role default when documented by a competent reviewer','Urgent safeguarding disclosure needs a lawful basis, minimum necessary scope and prompt accountable review; it is not unrestricted access','Protect person-chosen recipients and consular preferences; no automatic notification based only on nationality','Any denial or redaction needs an attributable legal basis and available challenge route'],'audit_requirements':['Record actor, purpose, applicable rule, scope, time and outcome for reads, edits and disclosures','Protect the audit trail and complaint identities; avoid copying clinical or privileged content','Review unauthorized access attempts and disputed disclosures with a role independent of the subject of the complaint']},
 'agents_bootstrap':{'filename':'AGENTS.md','required_fields':['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL'],'read_order':['AGENTS.md and owner/Dimension access policies','spec.yaml with researchAdjudication publication holds','Pinned jurisdiction profile and authorized external master references']},
}
checklist=[
 ('identity','covered','Episode and person references remain distinct and provisional linkage is representable.'),
 ('lifecycle','covered','Onset, continuity, actual cessation and record retirement are separated.'),
 ('relationships','covered','Optional authority, sentence, person, care and oversight references preserve external masters.'),
 ('temporal','covered','Observation, event and ingestion times differ; legal clocks are profile dependent.'),
 ('provenance','covered','Attribution, evidence status and corrections accompany assertions.'),
 ('ownership','covered','Accountable record stewardship is distinct from legal power and clinical authority; persons are not property.'),
 ('validation','gap','Research schema can be validated; instance schema, legal applicability and adverse-case fixtures remain incomplete.'),
 ('access','covered','Recipient-specific controlled views include protected person, counsel and oversight rights.'),
 ('retention and deletion','covered','Review schedules, holds and lawful payload erasure coexist with minimal accountable history.'),
 ('interoperability','gap','Conceptual master references only; versioned mappings and runtime bindings remain unimplemented.'),
 ('direct properties','covered','Episode category, status, intervals and custodian references are nonphysical properties; root geometry or mass is inapplicable.'),
 ('recognition and observation','covered','Records are evidence claims; administrative labels and forms do not prove lawful deprivation.'),
 ('capabilities and actions','covered','Six proposed local operations have preconditions, effects and refusal outputs; all physical and legal acts stay external.'),
 ('specialized populations','gap','Child, disability, pregnancy and dependent-support prompts are included but comprehensive juvenile, mental-health and armed-conflict profiles are not established.'),
 ('source verification','gap','Six browser-readable sources and one indexed-excerpt source. Direct HTTP checks unattempted under owner-reported sandbox block; current law and applicability unverified.'),
]
coverage={'claim':'Source-grounded proposal for a policy-level, person-specific custody episode using selected UN, Council of Europe and EU evidence. A bounded reviewable draft, not a universal detention system, legal opinion, instance validator or compliance certificate.','confidence':'medium','checklist':[{'dimension':d,'status':s,'notes':n} for d,s,n in checklist],
 'known_omissions':['Independent external provider review is absent under the owner-authorized single-provider waiver.','Live direct HTTP and current-version checks remain pending; source 7 has only indexed official excerpts after browser challenges.','National implementation, treaty applicability, reservations, translations and precise review or release calendars need qualified verification.','Specialized juvenile, mental-health, military, armed-conflict and private-actor deprivation profiles require separate research; this scope must not erase such reports.','Nested instance schemas, resolved model bindings, access enforcement, legal deadline computation and executable conformance fixtures are not implemented.','Facility operations, clinical care, disciplinary decisions, property inventories and investigations remain delegated; only episode evidence and references are modeled.'],
 'conflicts':[], 'regional_assumptions':['UN interpretive and minimum-standard instruments motivate the research core but do not supply a local detention power.','Council of Europe CPT texts are scoped standards and historical guidance, not national legislation.','EU criminal-procedure and data rules are regional examples with unverified national implementation; they do not automatically govern immigration or health detention.'],
 'adversarial_checks':['A person with unknown identity and no order can still be recorded as reportedly deprived of liberty; legal review remains unresolved.','Transfer without receiving acknowledgment yields a continuity gap, never an automatic release or clock reset.','A release order without evidence of actual cessation leaves a custody-state discrepancy.','Death or disappearance cannot be encoded as a successful release; inquiry and preservation duties remain.','No signed rights form automatically proves understanding or waiver, and a missing complaint is not proof of humane treatment.','Generic public metadata cannot expose clinical records, protected contacts or confidential complaints.','Fixed-sentence review and requested liberty challenge are not collapsed into a universal periodic judicial review rule.']}
result={'schema_version':'1.0.0','model':model,'sources':sources,'structure':{'bundles':bundles},'functions':functions,'composition':composition,'service_layers':service,'coverage':coverage}
write('codex.result.json',result)
write('codex.manifest.json',{'contract_version':'1.0.0','model_id':MID,'provider':'codex','status':'complete','completed_at':NOW,'output':'codex.result.json','output_sha256':hashlib.sha256((HERE/'codex.result.json').read_bytes()).hexdigest(),'mode':'source-grounded-local-authoring','independent_external_review':False})
with (ROOT/'planning/VERCY-UNIFIED-MEGA-REGISTRY.csv').open(encoding='utf-8-sig',newline='') as f:
    registry=next(r for r in csv.DictReader(f) if r['model_id']==MID)
with (ROOT/'planning/VERCY-MODEL-RELATIONS.csv').open(encoding='utf-8-sig',newline='') as f:
    relations=[r for r in csv.DictReader(f) if MID in (r['source_model_id'],r['target_model_id'])]
write('registry-context.json',{'registry':registry,'relations':relations,'sequence':355,'legacy_note':'No legacy_alias or existing_spec_ref; no legacy specification is a successor input.','branch_check':'Read .git/HEAD: refs/heads/feat/mega-model-registry. No git command executed; concurrent tree cleanliness not assessed.'})
(HERE/'codex.prompt.md').write_text('# Local Codex research boundary\n\nExactly WM-POL-024, queue sequence 355. Only this run and its local publication may be written. External providers skipped under owner override. No external deployment or shared bookkeeping.\n\n## Registry context\n\n'+json.dumps(registry,indent=2)+'\n\n## Known relations\n\n'+json.dumps(relations,indent=2)+'\n\nRegistry parent WM-POL-023 is a candidate alignment and is assessed explicitly.\n\n## Previous-version material (non-authoritative)\n\nNo legacy alias or existing specification. The 2026-10-06 card supplement is an untrusted lead only; see boundary-design.md for reconciliation.\n\n## Machine-gate preflight\n\nFollow research/model-research.schema.json; every structural node cites source IDs. Keep independent-review, source/version, legal-profile and executable-conformance holds visible.\n',encoding='utf-8')
write('provider-attempts.json',{'contract_version':'1.0.0','model_id':MID,'queue_sequence':355,'policy':'research/provider-policy.json','mode':'single-provider-waiver','recorded_at':NOW,'owner_override':'Skip Claude and Grok; perform Codex source-grounded research and separate local no-tools audit.','providers':[{'provider':p,'status':'skipped','attempt_count':0,'result_admitted':False,'reason':'Explicit owner override under existing single-provider waiver'} for p in ('claude','grok')]})
write('source-http-checks.json',{'model_id':MID,'method':'Not attempted in sandbox under owner-reported direct HTTP block. Run check_sources.py outside sandbox.','attempt_count':0,'source_count':len(sources),'http_200_count':0,'sources':[{'source_id':s['id'],'url':s['url'],'http_status':None,'status':'not-attempted','reason':'Owner-reported sandbox restriction; no direct response measured'} for s in sources]})
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017',MID)
(HERE/'check_sources.py').write_text(checker,encoding='utf-8')
print('Wrote WM-POL-024 research, frozen context inputs, skipped-provider record and coordinator HTTP checker.')
