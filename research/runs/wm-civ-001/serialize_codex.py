"""Serialize the locally researched Sport draft. Writes only this run directory."""
import csv
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
NOW = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / 'tools'))
from run_model_research import load_registry_row, load_relations

def write(name, value):
    (HERE / name).write_text(json.dumps(value, ensure_ascii=True, indent=2) + '\n', encoding='utf-8')

def refs(*numbers):
    return [f'SRC-{n:03d}' for n in numbers]

sources = [
    ('SportsML-G2 Guidelines', 'International Press Telecommunications Council', 'https://www.iptc.org/std/SportsML/guidelines/', 'Guide 2.0, revised 2023-06-19; describes SportsML 3.1', 'standard', 'Sections 4, 8, 9 and 10 support identifiers, participants, tournament context, schedules, results and standings. Alignment only; no universal sporting rules.'),
    ('SportsEvent', 'Schema.org community', 'https://schema.org/SportsEvent', 'Living vocabulary observed 2026-10-07; release pin unresolved', 'schema', 'Public event projection with competitors, location, schedule, organizer and changed dates. Does not establish result authority or eligibility.'),
    ('International Charter of Physical Education, Physical Activity and Sport', 'UNESCO', 'https://www.unesco.org/en/sport-and-anti-doping/international-charter-sport', '2015 revised Charter; official overview observed 2026-10-07', 'public-authority', 'Official article overview supports lifelong participation, inclusion, qualified personnel, safe provision, evidence, sustainability and integrity. Full normative text not reviewed.'),
    ('Revised European Sports Charter', 'Council of Europe', 'https://rm.coe.int/revised-european-sports-charter-web-a6/1680a7534b', 'Recommendation CM/Rec(2021)5; June 2022 publication', 'public-authority', 'Articles 1-2, 6-10 and 12-17 provide a regional policy frame for casual and organized participation, rights, facilities, integrity and sustainable provision; not universal law.'),
    ('Classification Code', 'International Paralympic Committee', 'https://www.paralympic.org/classification-code', '2025 Code implementation overview observed 2026-10-07', 'first-party-doc', 'Scope, implementation dates, covered competitions and classification data protection support explicit sport-specific classification references; not medical inference or a full code implementation.'),
    ('World Anti-Doping Code', 'World Anti-Doping Agency', 'https://www.wada-ama.org/sites/default/files/resources/files/2021_wada_code.pdf', '2021 edition effective 2021-01-01; current applicability unresolved', 'standard', 'Articles 8-14 support decision provenance, result consequences, appeal and qualified disclosure. Policy-level links only; no testing, treatment or controlled-item instructions.'),
    ('Competition and Technical Rules - 2026 Edition', 'World Athletics', 'https://worldathletics.org/download/download?filename=e7faf2e8-0385-4686-bbd0-acdb5d958e8f.pdf&urlslug=Competition+and+Technical+Rules+%E2%80%93+2026+Edition', '2026 edition; selected indexed official excerpts only; amendments unresolved', 'standard', 'Indexed CR31 evidence distinguishes performance from record ratification. Related official TR8 indexed evidence supports protest and appeal. Full PDF retrieval failed; no current consolidated rule claim.'),
    ('PROV-O: The PROV Ontology', 'World Wide Web Consortium', 'https://www.w3.org/TR/prov-o/', 'Recommendation 2013-04-30', 'ontology', 'Conceptual provenance alignment for entities, activities, agents, derivation and revision. Does not authenticate facts or confer authority.'),
]
source_rows = [dict(id=f'SRC-{i:03d}', title=s[0], organization=s[1], url=s[2], version_or_date=s[3], source_type=s[4], primary_source=True, authority_tier=1 if s[4] in ('standard','ontology') else 2, accessed_at=NOW, relevance=s[5]) for i,s in enumerate(sources,1)]

model = {
    'registry_id':'vr.wm-civ-001', 'model_id':'WM-CIV-001', 'name':'Sport', 'entry_kind':'aggregate',
    'purpose':'Represent a governed sport context across disciplines, competition and recreational participation with evidence-backed sporting roles and outcomes.',
    'scope_statement':'A Sport context is a bounded collection maintained for a declared discipline, competition programme or recreation programme. It groups separately identified sport records without requiring one global sport authority, one season, a federation or a competitive outcome. Its collection identity does not replace child master identities.',
    'in_scope': ['Discipline and ruleset references, local variations and recognition assertions', 'League, season, competition, round and fixture sporting context', 'Team and individual entry roles, roster validity and referenced eligibility decisions', 'Performance observations, versioned results, standing snapshots and record claims', 'Recreational sessions, minimal participation evidence, inclusion and safe-provision references', 'Sport-specific integrity disposition references, restricted release decisions and exchange lineage'],
    'out_of_scope': ['Person identity masters, medical records, diagnosis and training prescriptions', 'Organization, venue, equipment, land, tourism, finance and ticketing lifecycles', 'Anti-doping testing or investigation, disciplinary adjudication, legal enforcement and betting operations', 'Automatic determination of eligibility, classification, sanctions, official standings or record ratification', 'Universal taxonomy of all games; esports and nonphysical games require an explicitly reviewed extension', 'Operational control of hazardous equipment or controlled items; policy references only'],
    'boundary_notes': [
        {'neighbor':'Person and organization masters', 'distinction':'Keep scoped sporting roles and time-bounded references; a team entry is not necessarily a legal organization, and a bib or jersey number is not a person identifier.', 'source_refs':refs(1,2)},
        {'neighbor':'Event and facility models', 'distinction':'Sport retains contest status, applicable rules and sporting outcomes; generic event logistics and physical venue maintenance remain externally mastered.', 'source_refs':refs(1,2,3)},
        {'neighbor':'Health, classification and integrity case systems', 'distinction':'Use minimum authorized decision references and effect scope, without reproducing assessments, laboratory evidence or investigation workflows.', 'source_refs':refs(5,6)},
        {'neighbor':'Legacy D5 and unreviewed card supplement', 'distinction':'Reconcile as leads only. Remove mandatory season and federation assumptions, single-result cardinality and blanket participant-consent publication rules. No inherited conformance claim survives.', 'source_refs':refs(1,3,4,6)},
    ]
}

def q(kind, text, *answer):
    return {'kind':kind,'text':text,'answer_data':list(answer)}

def finding(key, name, description, citations, questions, fields, artifact):
    return {'id':key,'name':name,'description':description,'source_refs':refs(*citations),
        'questions':[dict(id=f'{key}-q{i}',**item) for i,item in enumerate(questions,1)],
        'data_elements':[{'id':f'{key}-data{i}','name':label,'description':desc,'value_kind':kind,'cardinality':'0..n' if kind in ('collection','reference') else '0..1','required':False,'source_refs':refs(*citations)} for i,(label,kind,desc) in enumerate(fields,1)],
        'artifacts':[{'id':f'{key}-evidence','name':artifact,'description':'Proposed local evidence artifact for '+name.lower()+'. Restricted fields and original-source rights remain attached.','media_or_form':['Structured record','Human-readable evidence view'],'serial':True,'identity_strategy':'Authoritative master-system identifier plus issuer namespace; otherwise governed IRI, then Dimension UUID or ULID. Separate logical artifact identity from immutable revision identifier and content digest. Dates and sequence labels are not identity.','source_refs':refs(*citations)}], 'inline_only_rationale':None}

F=[]
F.append(finding('context-identity','Context identity and discipline placement','Bind the local collection and each discipline to issuer-scoped identities. Recognition is an assertion with scope, not universal ownership of sport.',[1,4],[
 q('identity','Which master identifiers distinguish the context, sport and discipline across aliases?','context_id','discipline_ref','issuer_namespace','alias_mapping'),
 q('classification','Which taxonomy and recognition scope classify this practice?','taxonomy_version','classification_code','recognizing_body_ref','recognition_scope'),
 q('exception','How is an informal or disputed discipline represented without a recognized federation?','local_definition','dispute_state','local_steward_role','evidence_ref')],
 [('Identity map','object','Context and child identifiers, issuer scope and alias evidence.'),('Discipline assertion','object','Taxonomy version, recognition scope and explicitly unresolved classifications.')],'Context and discipline register'))
F.append(finding('rules-binding','Applicable rules and local variation','Pin rules by discipline and applicability interval. A source edition is not proof that it governed a particular event.',[1,7],[
 q('requirement','Which rule edition and approved variations governed this activity?','ruleset_ref','edition','variation_ref','approval_ref'),
 q('temporal','When did this rule binding take effect and which contests retain an earlier edition?','effective_interval','contest_refs','transition_policy'),
 q('constraint','Which scoring, tie-break and progression provisions need a sport-specific profile?','scoring_ref','tie_break_ref','progression_ref','unresolved_parameters')],
 [('Rule binding','object','Edition, applicability, local exception and approval evidence.'),('Profile requirements','collection','Sport-specific provisions pending implementation and review.')],'Rule applicability statement'))
F.append(finding('competition-topology','Competition structure and sanction scope','Represent seasons, divisions and rounds as optional scoped relationships; a standalone meet and a multi-sport programme must remain possible.',[1,2],[
 q('composition','Which competitions, divisions and rounds belong to this programme?','child_refs','relationship_types','scope','cycle_check'),
 q('authority','Who recorded sanction or organizing responsibility and for which scope?','organizer_ref','sanction_assertion_ref','authority_scope','status'),
 q('exception','How is a standalone contest represented without a league or season?','context_ref','optional_parent_refs','standalone_rationale')],
 [('Competition graph','collection','Child identifiers, relation types and optional season links.'),('Authority assertion','object','Recorded issuer and scope; absence does not imply an unauthorized activity.')],'Competition structure register'))
F.append(finding('fixture-state','Fixture scheduling and sporting state','Separate planned and actual timing from contest status; rescheduling preserves identity unless an authorized replacement is declared.',[1,2],[
 q('temporal','What are the planned, revised and actual start times of the fixture?','schedule_revisions','actual_start','time_zone','observed_at'),
 q('spatial','Which venue or course reference and conditions apply to this contest?','venue_ref','course_ref','condition_observation_refs','location_precision'),
 q('lifecycle','Which evidence supports postponement, abandonment, cancellation, resumption or completion?','state','state_evidence','effective_at','replacement_fixture_ref')],
 [('Schedule history','collection','RFC 3339 times where known; unknown times remain unknown, with local timezone context.'),('Fixture state','object','Sport-specific state and authorized transition evidence; completion does not certify results.')],'Fixture revision log'))
F.append(finding('entry-roles','Competitor entries and roster intervals','Maintain individual, pair, relay and team entries separately from people and organizations. Enrollment and participation are distinct.',[1,2],[
 q('relationship','Which persons or teams occupy each entry and sporting role?','entry_id','person_refs','team_entry_ref','role_code'),
 q('temporal','Which roster interval and substitution evidence apply at the contest time?','valid_from','valid_until','substitution_ref','contest_ref'),
 q('identity','How are duplicate registrations and reused bib numbers distinguished?','issuer_scoped_registration','bib_scope','deduplication_evidence','unresolved_matches')],
 [('Entry membership','collection','Participant references and sporting roles by validity interval.'),('Entry evidence','object','Registration, substitution and reconciliation assertions without personal dossiers.')],'Entry and roster snapshot'))
F.append(finding('eligibility-reference','Eligibility and classification decision references','Record minimum scoped eligibility and classification assertions. Neither model population nor physiological inference determines admission.',[5,6,7],[
 q('authority','Which competent decision reference establishes eligibility for this category and event?','decision_ref','issuer_role','category_ref','event_scope','decision_state'),
 q('validation','Is the classification or eligibility assertion applicable at the participation date?','validity_interval','ruleset_version','review_state','applicability_check'),
 q('privacy','Which minimum classification fields may this recipient access without underlying medical evidence?','authorized_fields','purpose','recipient_scope','withheld_field_categories')],
 [('Eligibility assertion','object','Decision reference, scope, validity and review status; unknown differs from eligible.'),('Classification reference','reference','Sport-specific authorized class/status reference; no diagnosis or medical attachment.')],'Restricted eligibility index'))
F.append(finding('performance-observation','Performance measurement and observation','A measured or scored performance is evidence with conditions and provenance, not an official result by itself.',[1,7,8],[
 q('measurement','What measured value or judged score was observed and under which conditions?','value','unit_or_score_scale','method','conditions','precision_or_uncertainty'),
 q('provenance','Which observer or instrument produced the performance assertion?','observer_ref','instrument_ref','event_time','ingestion_time','source_ref'),
 q('quality','How are missing splits, invalid attempts and corrections distinguished from zero values?','attempt_state','missing_reason','superseded_observation_ref','quality_note')],
 [('Observed performance','object','Value, scale, method, rounding, timing precision, conditions and provenance.'),('Attempt status','code','Profile-defined status codes must not be silently converted to a numeric score.')],'Performance observation sheet'))
F.append(finding('result-disposition','Result versions and dispute effects','Store asserted outcomes with source status, effective scope and revision history. Final in a feed does not mean immune to later review.',[1,6,7,8],[
 q('state','Is this result provisional, confirmed, disputed, corrected or withdrawn under the applicable profile?','result_id','revision_id','status','profile_version'),
 q('decision','Which decision or source correction changes the result and which entries does it affect?','decision_ref','affected_entry_refs','effect_scope','supersedes_ref'),
 q('evidence','What source and review evidence justify presenting this result version?','source_artifact_ref','authority_ref','review_note','effective_at','observed_at')],
 [('Result revision','object','Logical result identity, revision chain, status and affected entries.'),('Disposition reference','reference','External decision evidence and effect scope without local adjudication.')],'Result revision statement'))
F.append(finding('standing-snapshot','Standings and ranking snapshots','Treat standings as scoped derived assertions with input versions. A model function may inspect a snapshot but cannot certify the sporting outcome.',[1,8],[
 q('composition','Which result versions and period define this standing or ranking snapshot?','input_result_refs','period','competition_scope','snapshot_id'),
 q('process','Which points, tie-break, exclusion and carry-over rules produced the ordering?','calculation_profile_ref','rule_version','excluded_inputs','derivation_ref'),
 q('validation','How is a snapshot marked stale after an upstream result changes?','dependency_refs','stale_state','replacement_snapshot_ref','review_status')],
 [('Ranking derivation','object','Input versions, calculation profile and tie treatment.'),('Snapshot status','code','Provisional, reviewed or stale under a named local profile.')],'Standing provenance snapshot'))
F.append(finding('record-claim','Record claim and ratification','A performance claim and its recognition as a record are separate. Athletics provides one bounded example, not universal record criteria.',[7,8],[
 q('classification','Which discipline, category and comparison scope define the claimed record?','discipline_ref','category_ref','record_scope','comparison_basis'),
 q('evidence','Which conditions and supporting references are required by the selected record profile?','profile_ref','condition_evidence_refs','missing_evidence','performance_ref'),
 q('authority','Who ratified, rejected or revoked the record claim and when?','decision_ref','recognizing_role','decision_state','effective_at')],
 [('Record claim','object','Performance reference, comparison scope and unmet evidence requirements.'),('Recognition decision','reference','Ratification, rejection or revocation assertion with authority and time.')],'Record recognition register'))
F.append(finding('recreation-context','Recreation programme and session context','Support informal and organized noncompetitive activity without requiring sanction, a season, a winner or individual surveillance.',[3,4],[
 q('definition','What activity and participation purpose define the recreational session?','activity_description','purpose','programme_ref','competitive_flag'),
 q('event','Was a session planned, held or cancelled and what evidence distinguishes these states?','session_id','state','time_window','occurrence_evidence'),
 q('ownership','Who stewards the session record when no club or federation is involved?','steward_role','authority_basis','record_scope','contact_reference_policy')],
 [('Session description','object','Activity, setting, purpose and planned versus actual occurrence.'),('Stewardship reference','object','Local participant or programme stewardship without assumed governing federation.')],'Recreation session record'))
F.append(finding('participation-evidence','Minimal participation and inclusion evidence','Use attendance or aggregate evidence proportionate to purpose; registration, attendance, engagement and health benefit are different claims.',[3,4],[
 q('measurement','What does the participation count measure and how are repeat visits handled?','count_unit','deduplication_method','time_window','uncertainty'),
 q('access','Which accommodations or access barriers are recorded for programme improvement?','barrier_categories','accommodation_refs','accessible_view','restricted_details'),
 q('retention','When should identifiable participation evidence be removed or replaced with aggregates?','purpose','retention_trigger','disposal_authority','aggregation_method')],
 [('Participation measure','object','Defined count unit, method, window and limitations without default person-level tracking.'),('Inclusion observations','collection','Minimal barrier and accommodation references with restricted sensitive fields.')],'Participation evidence summary'))
F.append(finding('safe-provision','Safe and sustainable provision references','Capture accountable policy and assurance references for spaces, equipment, qualified personnel and environmental impacts. This is not safety certification or clinical advice.',[3,4],[
 q('requirement','Which safeguarding and risk policies apply to this activity and participant group?','policy_refs','scope','review_date','responsible_role'),
 q('evidence','Which competent assurance references cover facilities, equipment and supervising personnel?','assurance_refs','validity','limitations','escalation_route'),
 q('constraint','Which environmental or resource limits constrain the session or competition plan?','impact_assessment_ref','resource_constraints','mitigation_ref','unresolved_conditions')],
 [('Provision assurances','collection','External policy, facility and competence assurance references; no hazardous operating instructions.'),('Impact constraints','object','Proportionate environmental constraints and responsible review role.')],'Provision assurance index'))
F.append(finding('integrity-interface','Integrity policy and disposition interface','Keep report routes and sporting effect references separate from allegations, investigations and findings of misconduct. No automated sanction follows a report.',[4,6],[
 q('security','Which protected reporting route and integrity policy govern a concern?','policy_ref','reporting_route_ref','authorized_recipient_role','confidentiality_rule'),
 q('decision','What sporting effect has a competent external decision established?','decision_ref','effect_scope','effective_interval','appeal_or_stay_state'),
 q('exception','Which unresolved or stayed decision must be withheld from automatic result changes?','decision_state','stay_ref','affected_results','review_required')],
 [('Integrity binding','object','Policy and protected route references without copying investigation payloads.'),('Sporting effect','reference','Authorized external disposition and any appeal or stay limiting its effect.')],'Restricted integrity effect index'))
F.append(finding('disclosure-scope','Disclosure, retention and rights','Public visibility of sport does not make every linked record public. Apply adopted law, purpose, data rights and specific disclosure authority; consent is not the only possible basis.',[5,6,8],[
 q('privacy','Which fields are authorized for this audience and purpose?','recipient_scope','field_allowlist','lawful_basis_ref','release_authority'),
 q('exception','Which minor, protected-person or recreational-participant exceptions affect disclosure?','applicable_profile','exception_ref','redaction_decision','review_role'),
 q('retention','Which retention schedule and lawful hold govern deletion of these local records?','record_class','schedule_ref','hold_ref','disposal_due','minimal_tombstone_policy')],
 [('Release policy binding','object','Audience, purpose, field scope, legal or other authority and review.'),('Retention binding','object','Applicable local schedule, hold and disposal evidence; no default perpetual storage.')],'Disclosure and disposition register'))
F.append(finding('exchange-lineage','Exchange mapping and evidence lineage','Align sports data and public event views without claiming lossless interoperability. Preserve issuer identity, source revisions and mapping losses.',[1,2,8],[
 q('interoperability','Which pinned vocabulary and mapping profile represent this exported sport record?','target_vocabulary','version','mapping_profile_ref','record_kind'),
 q('provenance','Which source revisions and transformation activity produced the projection?','source_refs','revision_refs','transformation_ref','mapping_version'),
 q('validation','Which statuses, restrictions or relationships are lost in the target representation?','loss_report','unsupported_fields','restriction_check','release_review')],
 [('Exchange binding','object','Versioned target mapping and declared scope; no wildcard import.'),('Projection lineage','object','Source versions, transformation, rights and mapping loss report.')],'Exchange mapping and loss report'))

def layer(key,name,desc,indices):
    items=[F[i] for i in indices]
    return {'id':key,'name':name,'description':desc,'source_refs':sorted({s for f in items for s in f['source_refs']}),'findings':items}

groups = [
 ('discipline','Discipline and rules','Define the context and its applicable sporting rules.', [('identity-layer','Identity and classification','Context and discipline identity.',[0]),('rules-layer','Rules and variations','Applicable rules and variations.',[1])]),
 ('competition','Competition context','Represent competitive structure and fixture changes.', [('topology-layer','Programme structure','Optional leagues, seasons and rounds.',[2]),('fixture-layer','Staging and state','Time, location and contest state.',[3])]),
 ('participants','Sporting participation','Bind participant roles and externally determined admission.', [('entry-layer','Entries and rosters','Sporting entry membership.',[4]),('eligibility-layer','Eligibility bindings','Scoped decision and classification references.',[5])]),
 ('outcomes','Performance and outcomes','Distinguish observations, result dispositions and derived recognition.', [('result-layer','Observed and decided outcomes','Performance evidence and result versions.',[6,7]),('recognition-layer','Standings and records','Derived rankings and recognized records.',[8,9])]),
 ('recreation','Recreation and provision','Represent noncompetitive activity and proportionate participation evidence.', [('session-layer','Sessions and participation','Activity context and minimal participation evidence.',[10,11]),('provision-layer','Safe and inclusive provision','Assurance and sustainability references.',[12])]),
 ('assurance','Integrity and exchange','Govern sporting effect references and evidence release.', [('integrity-layer','Integrity and rights','Restricted policy and disclosure context.',[13,14]),('exchange-layer','Exchange and provenance','Versioned mappings and projection loss.',[15])]),
]
bundles=[]
for key,name,desc,layers in groups:
    ls=[layer(*l) for l in layers]
    bundles.append({'id':key,'name':name,'description':desc,'rationale':'Separates '+name.lower()+' from neighboring responsibilities while retaining auditable sport-specific evidence.','source_refs':sorted({s for l in ls for s in l['source_refs']}),'layers':ls})

function_specs=[
 ('bind-context','Bind sport context references','context identifiers, discipline references and rule applicability','A versioned local context binding or unresolved-reference report','Does not recognize a sport or sanction a competition.',[1,4]),
 ('record-fixture-revision','Record fixture revision','fixture identity, prior revision, schedule/state evidence and change authority','A local fixture revision and affected-view list','Does not reschedule an external event or notify subscribers.',[1,2]),
 ('link-entry-decision','Link entry decision evidence','entry identity, applicable decision reference, scope and validity','A restricted eligibility reference or refusal report','Does not determine eligibility, infer a class or admit a participant.',[5,6]),
 ('record-outcome-revision','Record outcome revision','observation or result identity, evidence, authority and superseded revision','A versioned local outcome assertion and dependency warning','Does not adjudicate protests, impose sanctions or certify records.',[1,6,8]),
 ('inspect-standing-lineage','Inspect standing lineage','standing snapshot, pinned input versions and calculation profile','A stale-input and missing-provenance report','Does not compute or ratify official standings or award promotions.',[1,8]),
 ('prepare-sport-view','Prepare authorized sport view','record versions, field authorization, target mapping and rights references','A local preview with redactions and mapping losses','Does not publish, transmit, notify or expand access.',[1,2,5,6,8]),
]
functions=[]
for key,name,inp,out,limit,citations in function_specs:
    functions.append({'id':key,'name':name,'description':'Proposed, unimplemented local operation. '+limit,'inputs':[inp,'actor role and adopting-Dimension policy','expected current revision'],'outputs':[out,'Refusal with reasons if authority, evidence, references or revision checks fail'],'preconditions':['Authorized purpose and minimum necessary fields','Resolvable issuer-scoped identities and evidence','Current revision matches expected revision; unresolved conflict blocks mutation'],'effects':['Produces a local draft record or report with provenance only','No external master write; supersession preserves authorized history subject to lawful disposal',limit],'source_refs':refs(*citations)})

composition=[
 {'target':t,'relation':r,'purpose':p,'required':False,'source_refs':refs(*s)} for t,r,p,s in [
 ('world.person','REFERENCE','Legacy H1 candidate binding for participant and official masters; pin current registry identifier before implementation. Sport retains roles only.',[1,2]),
 ('world.organization','REFERENCE','Legacy O1 candidate binding for clubs, federations and organizers; corporate lifecycle remains external.',[1,2,4]),
 ('world.buildingAndFacility','REFERENCE','Legacy U candidate binding for facilities; retain only venue and assurance references.',[2,3]),
 ('world.tourismHospitality','REFERENCE','Legacy D7 candidate for visitor experiences when applicable; no tourism operations in Sport.',[2]),
 ('SportsML 3.1','ALIGN','Conceptual mapping for events, tournament structure, participants and outcomes; validation fixtures and schema pins remain incomplete.',[1]),
 ('Schema.org SportsEvent','ALIGN','Public event view only; mapping must preserve or report omitted status and rights context.',[2]),
 ('PROV-O','ALIGN','Evidence lineage mapping without claiming provenance proves truth or permission.',[8]),
 ('External eligibility and integrity decision system','REFERENCE','Implementation-selected authoritative system; record only minimum sporting effect references, not its case workflow.',[5,6]),
 ]]

service={
 'dimension':{'owner_package_requirements':['Declare an accountable adopting-Dimension steward role and issuer namespaces; no named commercial owner is prescribed.','State discipline, jurisdiction, participant group and purpose; identify authorized sporting decision roles separately from data editors.','Pin source rights, retention schedules, disclosure rules, contact references and operational dependency bindings.','Require explicit profile review for nonphysical games, hazardous activities and sensitive participant categories.'],'namespace_guidance':'Use a governed sport context namespace with stable child and artifact identities. Preserve foreign master IDs and source issuer scope; dates and names are labels.','registry_links':['vr.wm-civ-001','Legacy D5 mapping is non-authoritative','No WM-CIV-001 edges were present in the inspected relationship ledger; composition candidates require resolved pins.']},
 'canon_and_patch':{'canonicalization_rules':['Research remains reviewable-draft under a single-provider waiver; no canonical or conformance claim.','Canonical local record selection is issuer- and scope-specific; disagreeing authorities remain separate assertions.','Never equate latest ingestion with authoritative finality.'],'patch_rules':['Use expected revision, actor, purpose, evidence and affected scope for each change.','Preserve supersession and invalidate dependent views; do not silently rewrite historical result meaning.'],'compatibility_rules':['Additive optional fields require mapping review; changed category, score semantics or authority scope require a versioned profile.','No wildcard standards imports; record unknown values and explicit mapping losses.']},
 'artifact_rules':{'identity_priority':['Authoritative master-system identifier with issuer namespace','Governed global identifier or IRI','Adopting-Dimension UUID or ULID'],'timestamp_rule':'Use RFC 3339 with seconds and an explicit offset or Z for known instants. Distinguish event time, decision-effective time and observation or ingestion time. Keep date-only or unknown schedule precision explicit; do not fabricate an instant.','serial_naming_rule':'Stable logical artifact ID plus separately identified revisions; sequence and date are display labels only.','integrity_rule':'Hash authorized source renditions and revisions; preserve issuer, rights and provenance. A digest detects changed bytes but proves neither truth nor sporting authority. Dispose of restricted payloads under the adopted retention policy.'},
 'policies':['Require qualified jurisdiction and sport profile review before operational use; charters, federation rules and law have different scopes.','Keep child safeguarding, health and classification evidence restricted; store minimum decision references rather than sensitive source dossiers.','Integrity concerns are allegations unless established by competent evidence; no automatic sanction, eligibility inference or record ratification.','Controlled items and hazardous activities remain at policy and assurance-reference level.','License and audience authorization must both permit a projection. A public result does not make its linked records public.','Retain independent-review, source/version and executable-conformance holds in every distribution.'],
 'crud':{'read':['Resolve purpose and authorization at bundle, layer, finding and artifact levels; use redacted sport views.'],'create':['Create local draft records with stable identity, issuer, source evidence and explicit unknowns after authority checks.'],'update':['Validate expected revision and evidence; append a new scoped assertion, preserve lawful provenance and mark dependent views stale.'],'delete':['Apply the adopted retention schedule, lawful holds and authorized disposition to local participation, release and outcome records.','Adopting-Dimension records policy and its authorized storage operator own deletion execution; referenced person, case and venue masters are not deleted here.','Erase or anonymize restricted payloads when required; retain only a legally justified minimal tombstone and disposal evidence, not perpetual identifying history.']},
 'roles':[{'name':n,'responsibilities':v} for n,v in [
 ('Context steward',['Defines scope, namespace, dependency pins and accountable local policies.']),
 ('Sporting authority liaison',['Verifies issuer and scope of external rule, eligibility and result decisions without issuing those decisions locally.']),
 ('Evidence editor',['Records minimum evidence with revisions and flags unresolved claims.']),
 ('Privacy and safeguarding reviewer',['Approves necessary disclosure and retention bindings for the applicable population.']),
 ('Mapping reviewer',['Checks projections, licenses, redactions and transformation loss.']),
 ('Authorized reader',['Uses permitted views and reports stale or conflicting assertions.'])]],
 'access':{'default_rule':'Deny access to participant-level, eligibility and integrity artifacts unless an explicit purpose and field scope authorize it. Public sport views require an approved release binding.','scopes':['bundle','layer','finding','artifact'],'exceptions':['Emergency or statutory disclosures require separately recorded lawful authority, recipient, minimum fields and review; this model grants no blanket override.','Minor, protected-person and recreational-athlete rules depend on the applicable regime; adult elite disclosure rules are not defaults for all sport.'],'audit_requirements':['Record actor, purpose, policy version, fields, action and outcome in the adopting-Dimension audit system; this model stores its audit reference only.','Track release and correction provenance without making restricted payloads public or retaining them forever.']},
 'agents_bootstrap':{'filename':'AGENTS.md','required_fields':['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL'],'read_order':['AGENTS.md','spec.yaml','adopting-Dimension owner and access policies','pinned sport profile, source evidence and external decision references','current record revisions and publication holds']}
}
coverage={
 'claim':'Bounded source-grounded reviewable draft for sport contexts spanning competition and recreation. The hierarchy and local functions are proposed design, not assertions that cited standards prescribe this exact model. No universal coverage, legal compliance or executable conformance is claimed.', 'confidence':'medium',
 'checklist':[{'dimension':d,'status':s,'notes':n} for d,s,n in [
 ('identity','covered','Issuer-scoped collection and child identities; unresolved aliases are explicit.'),('lifecycle','covered','Fixture, entry, result and record states with correction and review context.'),('relationships','covered','Optional competition topology; external person, organization and venue masters.'),('temporal','covered','Schedule versus actual time, rule validity and observation time.'),('provenance','covered','Sources, derivations and supersession remain distinct from authority.'),('ownership','covered','Generic steward and authority roles with local scope; no universal sport owner.'),('validation','gap','Research structure validated; nested instance schemas and sport profile fixtures incomplete.'),('access','covered','Purpose, field scope, safeguarding and qualified disclosure.'),('retention and deletion','covered','Adopted schedules, holds, lawful payload disposal and minimal tombstones.'),('interoperability','gap','SportsML, public event and provenance alignments are conceptual only.'),('direct properties','covered','Discipline, format, status and measurable performance properties with units and conditions.'),('recognition and observation','covered','Recognition assertions, performance evidence and ratification kept separate.'),('capabilities and actions','covered','Six proposed local operations with authority, concurrency, refusal and effect limits.'),('recreation and inclusion','covered','Noncompetitive sessions, aggregate participation and assurance references.'),('source verification','gap','Selected browser and indexed evidence only; direct HTTP checks not attempted in the blocked sandbox.'),('independent review','gap','Claude and Grok skipped by owner instruction; separate Codex audit is not an independent provider.')]],
 'known_omissions':['No comprehensive sport taxonomy, scoring engine or validated instance schema.','Specific federation amendments and current consolidated rule applicability remain unverified, particularly athletics PDF retrieval.','Nonphysical games, esports, animal participation and equipment-rich disciplines need separate reviewed profiles.','Local data protection law, safeguarding duties, accessibility standards and retention schedules need qualified review.','No implementation or conformance tests for SportsML, public event, classification or provenance mappings.','Historical performance comparability, detailed biomechanics and clinical fitness are outside this draft.'],
 'conflicts':[],
 'regional_assumptions':['The European charter is a regional policy frame, not universal law.','The classification and anti-doping sources apply only where their scope and adopted rules bind the activity.','Athletics record rules demonstrate a discipline-specific distinction, not global record criteria.'],
 'adversarial_checks':['An informal recreation session can exist without a season, federation, individual attendance list or winner.','A canceled fixture need not have a score; missing, invalid and zero outcomes differ.','A result can be revised after confirmation; a linked appeal or stay needs its own effect scope.','A bib number or team membership must not merge person identities.','A fast performance is not automatically a ratified record; a valid data schema does not certify it.','Public disclosure of a result does not authorize publication of classification or integrity case payloads.']}

result={'schema_version':'1.0.0','model':model,'sources':source_rows,'structure':{'bundles':bundles},'functions':functions,'composition':composition,'service_layers':service,'coverage':coverage}
write('codex.result.json',result)
write('codex.manifest.json',{'contract_version':'1.0.0','model_id':'WM-CIV-001','provider':'codex','status':'complete','completed_at':NOW,'method':'Local source-grounded research with web browsing; no external provider result admitted','result':'codex.result.json','result_sha256':hashlib.sha256((HERE/'codex.result.json').read_bytes()).hexdigest()})
write('provider-attempts.json',{'model_id':'WM-CIV-001','sequence':367,'provider_policy':'research/provider-policy.json','mode':'single-provider-waiver','recorded_at':NOW,'providers':[{'provider':p,'status':'skipped','attempt_count':0,'result_admitted':False,'reason':'Owner override: do not attempt external passes; existing single-provider waiver applies.'} for p in ['claude','grok']]})
row=load_registry_row('WM-CIV-001')
relations=load_relations('WM-CIV-001')
assert not relations, 'Revisit newly present relationship contract before proceeding'
write('registry-context.json',{'registry_record':row,'known_relations':relations,'legacy_sha256':hashlib.sha256((ROOT/row['existing_spec_ref']).read_bytes()).hexdigest(),'supplement_sha256':hashlib.sha256((ROOT/'card-supplements/world-d5-sport-games-and-recreation.json').read_bytes()).hexdigest()})
# Preserve the exact legacy input by hash, with an English ASCII reconciliation in the prompt.
prompt='# Local Codex research boundary\n\nExactly WM-CIV-001, sequence 367. External providers skipped. Local package only.\n\n## Registry context\n\n'+json.dumps(row,ensure_ascii=True,indent=2)+'\n\n## Known relations\n\n'+json.dumps(relations)+'\n\n## Previous-version material (non-authoritative)\n\nLegacy D5, version 0.2.0, describes disciplines, leagues, fixtures, results, teams and recreation. It uses organization, person, facility and tourism references and SportsML/public vocabulary alignments. Original file and unreviewed supplement were read and hashed in registry-context.json. See boundary-design.md for explicit reconciliations. No legacy conformance, mandatory federation, season or single-result assumption is admitted.\n\n## Machine-gate preflight\n\nUse research/model-research.schema.json and repository validators. Preserve all review and source holds.\n'
(HERE/'codex.prompt.md').write_text(prompt,encoding='utf-8')
original=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8')
(HERE/'check_sources.py').write_text(original.replace('WM-POL-017','WM-CIV-001'),encoding='utf-8')
write('source-http-checks.json',{'model_id':'WM-CIV-001','method':'Not run: owner states direct HTTP checks are blocked in this sandbox. Coordinator may run check_sources.py outside the sandbox.','attempt_count':0,'source_count':len(sources),'http_200_count':0,'http_status_measured':False,'sources':[{'source_id':s['id'],'url':s['url'],'http_status':None,'status':'not-attempted-sandbox-restriction'} for s in source_rows]})
print('Serialized WM-CIV-001 only; HTTP checker prepared but not executed.')
