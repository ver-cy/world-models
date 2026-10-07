"""Serialize the source-grounded Science System research, with local-only writes."""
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
def refs(*nums):
    return [f'SRC-{n:03d}' for n in nums]

source_rows = [
 ('Frascati Manual 2015: Guidelines for Collecting and Reporting Data on Research and Experimental Development', 'OECD', 'https://www.oecd.org/content/dam/oecd/en/publications/reports/2015/10/frascati-manual-2015_g1g57dcb/9789264239012-en.pdf', '2015 edition; selected chapters 3-5', 'standard', 'Statistical units, expenditure boundaries and personnel measurement; selected passages, not full-manual verification.'),
 ('Recommendation on Science and Scientific Researchers', 'UNESCO', 'https://www.unesco.org/en/legal-affairs/recommendation-science-and-scientific-researchers', '2017-11-13', 'public-authority', 'System governance, researcher conditions, participation and policy mandates; recommendation requires contextual adoption.'),
 ('Recommendation on Open Science', 'UNESCO', 'https://www.unesco.org/en/legal-affairs/recommendation-open-science', '2021-11-23', 'public-authority', 'Infrastructure, inclusive participation, research outputs and justified access restrictions.'),
 ('Main features of CERIF', 'euroCRIS', 'https://eurocris.org/services/main-features-cerif/', 'Unversioned overview accessed 2026-10-07; implementation release not pinned', 'first-party-doc', 'Research information interchange alignment only; does not establish implemented conformance.'),
 ('DataCite Metadata Schema 4.6', 'DataCite', 'https://schema.datacite.org/meta/kernel-4.6/', '4.6, released 2024-12-05; deliberately selected, not claimed latest', 'schema', 'Output identifiers, related resources and funding references; linked versioned property documentation inspected.'),
 ('San Francisco Declaration on Research Assessment', 'Declaration on Research Assessment', 'https://sfdora.org/read/', 'Declaration developed 2012; English web text accessed 2026-10-07', 'first-party-doc', 'Assessment purpose and criteria, multiple outputs and limits of journal metrics as quality proxies.'),
 ('PROV-O: The PROV Ontology', 'World Wide Web Consortium', 'https://www.w3.org/TR/prov-o/', 'W3C Recommendation 2013-04-30', 'ontology', 'Entities, activities, agents and qualified attribution as conceptual provenance alignment.'),
 ('The European Code of Conduct for Research Integrity', 'ALLEA', 'https://allea.org/wp-content/uploads/2023/06/European-Code-of-Conduct-Revised-Edition-2023.pdf', '2023 revised edition', 'standard', 'Integrity governance and responsible research environment; European framework, not universal legal authority.'),
]
sources = [dict(id=f'SRC-{i:03d}', title=t, organization=o, url=u, version_or_date=v, source_type=k, primary_source=True, authority_tier=1 if k in ('standard','public-authority','ontology','schema') else 2, accessed_at=NOW, relevance=r) for i,(t,o,u,v,k,r) in enumerate(source_rows,1)]

# Questions and candidate fields are original model-design proposals informed by sources.
# Source citations do not claim that these local identifiers or functions are prescribed.
items = [
 ('boundary','System identity and extent',[1,2],
  'Maintain a stable system identifier and a versioned inclusion rule for territorial, disciplinary or network scope. A reporting period selects a view; it does not create a new science system. Overlapping systems need not have disjoint membership.',
  [('identity','Which master identifier distinguishes this science system from its reporting snapshots?','system identifier; master authority; aliases'),
   ('spatial','What territory, field or network defines the inclusion boundary?','scope kind; geographic or field references; inclusion and exclusion rule'),
   ('classification','Which research definition and sector classification delimit the statistical population?','definition version; classification scheme; sector assignment rule; borderline cases'),
   ('temporal','When did each scope revision apply and which series become incomparable?','effective interval; predecessor revision; break-in-series flag')],
  [('system-key','System key','identifier','1',True),('scope-revision','Scope revision','object','1',True),('scope-history','Scope history','collection','0..n',False)],'System boundary charter'),
 ('actors','Actor roles and mandates',[2,4,7],
  'Record membership assertions and role-specific mandates without assuming one governing body owns all research. A performer may also fund or host infrastructure. System membership neither transfers organizational identity nor establishes legal authority.',
  [('relationship','Which actor references perform, fund, coordinate or support research within this scope?','actor reference; role code; membership interval; evidence'),
   ('authority','What instrument supports each policy or coordination mandate?','mandate reference; issuing authority; remit; effective interval'),
   ('ownership','Who is accountable for the system description and each contributed observation?','description steward; contributing custodian; approval role; contact reference'),
   ('exception','How are disputed membership and overlapping jurisdictions represented?','competing assertions; dispute status; review reference; scope qualification')],
  [('role-links','Role links','collection','0..n',False),('mandate-links','Mandate links','collection','0..n',False),('steward-ref','Description steward','reference','1',True)],'Actor and mandate map'),
 ('funding','Funding and expenditure observations',[1,5],
  'Keep grants, commitments, disbursements and measured research expenditure as distinct observations. Transfers through intermediaries must not be added again to performer expenditure. Statistical aggregates require an explicit population, basis and reporting period.',
  [('measurement','What amount is reported on which funding or expenditure basis?','amount; currency; price basis; observation kind; period'),
   ('provenance','Which funder, intermediary and performer references support the flow observation?','source record; typed party links; award reference; observation provenance'),
   ('validation','Which reconciliation rule prevents counting the same resources at multiple transfer stages?','aggregation rule; intramural or extramural basis; exclusions; unresolved differences'),
   ('quality','What uncertainty or missing coverage qualifies the resource estimate?','estimate status; missing sectors; revision flag; uncertainty method')],
  [('resource-observations','Resource observations','collection','0..n',False),('accounting-basis','Observation basis','object','0..1',False),('reconciliation','Reconciliation evidence','reference','0..n',False)],'Resource observation statement'),
 ('workforce','Research workforce and participation',[1,2,3],
  'Describe research capacity through qualified workforce observations and participation barriers. Headcounts, research full-time equivalents and career indicators remain distinct. Aggregate observations do not require copying identifiable employment or education records.',
  [('measurement','Which personnel measure and reference population are being reported?','headcount or FTE; researcher or support category; period; unit; denominator'),
   ('constraint','How are multiple affiliations and part-time research treated in the workforce estimate?','allocation method; overlap handling; research-time basis; coverage exclusions'),
   ('requirement','Which training, career support or mobility needs are evidenced at system level?','capacity gap; supporting observation; programme reference; responsible role'),
   ('privacy','Which participation breakdowns can be released without exposing small or vulnerable groups?','purpose; aggregation threshold; disclosure review; withheld cells; justified access')],
  [('workforce-series','Workforce observations','collection','0..n',False),('capacity-needs','Capacity needs','collection','0..n',False),('disclosure-profile','Disclosure profile','reference','0..1',False)],'Workforce and inclusion profile'),
 ('infrastructure','Infrastructure capacity and access',[3,4],
  'Link physical facilities, collections and digital research services to their operators, access conditions and time-qualified capacity. An available service is a reported capability, not a booking permission or a claim about equipment safety.',
  [('composition','Which infrastructure and operator references support research in this system?','facility or service reference; operator reference; service role'),
   ('state','What capacity or disruption is reported for each infrastructure dependency?','capability statement; unit if quantitative; observation time; downtime or uncertainty'),
   ('access','Which eligibility rules and restrictions qualify reported access to a research service?','access policy reference; eligibility; cost basis; restriction reason; expiry'),
   ('lifecycle','What continuity or replacement evidence exists for a threatened infrastructure service?','sustainability plan reference; review date; successor service; unresolved risk')],
  [('infrastructure-links','Infrastructure links','collection','0..n',False),('service-observations','Service observations','collection','0..n',False),('continuity-links','Continuity evidence','reference','0..n',False)],'Infrastructure dependency profile'),
 ('collaboration','Research portfolio and collaboration',[2,3,4],
  'Represent links between the system, studies, programmes and collaborating actors, including cross-border and public participation contexts. The system holds attribution and scope claims; study protocols, participant consent and project execution remain externally mastered.',
  [('relationship','Which studies or programmes are attributed to this system under the inclusion rule?','study or programme reference; inclusion rationale; interval; source'),
   ('composition','What collaboration role does each linked actor contribute?','collaboration reference; actor role; contribution evidence; validity interval'),
   ('security','Which policy restrictions limit the visibility of sensitive collaborations?','restriction authority; metadata visibility; review deadline; permitted audience'),
   ('evidence','How is public or community participation evidenced without assuming consent or ownership transfer?','participation arrangement reference; represented groups; permission evidence; limits')],
  [('portfolio-links','Portfolio links','collection','0..n',False),('collaboration-links','Collaboration links','collection','0..n',False),('participation-evidence','Participation evidence','reference','0..n',False)],'Portfolio and collaboration map'),
 ('outputs','Research output attribution',[5,6,7],
  'Link publications, data, software and other declared output types with versioned attribution evidence. A persistent identifier identifies a resource; it does not prove contribution, validity or system impact. Counting rules must address versions and multiple affiliations.',
  [('identity','Which resource identifier and version identify the output being counted?','output reference; identifier scheme; version; duplicate or version links'),
   ('provenance','What evidence links the output to contributors, affiliations or awards?','asserting source; contribution role; affiliation interval; award reference; confidence'),
   ('measurement','Which counting method handles jointly attributed and revised outputs?','whole or fractional rule; denominator; eligible output types; version policy'),
   ('exception','How do disputed attribution, corrections and withdrawn outputs affect the series?','status reference; observation date; correction reason; affected release; counting disposition')],
  [('output-links','Output links','collection','0..n',False),('attribution-claims','Attribution claims','collection','0..n',False),('count-rule','Counting rule','reference','0..1',False)],'Output attribution ledger'),
 ('openness','Sharing and knowledge exchange',[3,5],
  'Describe dissemination channels, reuse conditions and justified restrictions at system level. Accessible metadata does not imply an open payload licence. Community participation and knowledge exchange are recorded with consent and authority references, not assumed from public availability.',
  [('access','What licence or access condition applies separately to metadata and the research resource?','metadata licence; payload licence; embargo; access mechanism; review date'),
   ('constraint','What documented reason justifies an exception to open sharing?','rights or confidentiality basis; decision reference; scope; duration'),
   ('process','Which dissemination or engagement channel connects the research to its intended audience?','channel reference; audience; accessibility or language requirement; responsible role'),
   ('evidence','What observed use supports a knowledge-exchange claim without proving causal impact?','use evidence; observer; date; alternative explanations; attribution limitations')],
  [('sharing-policies','Sharing policies','reference','0..n',False),('exchange-observations','Exchange observations','collection','0..n',False),('access-exceptions','Access exceptions','collection','0..n',False)],'Sharing and exchange profile'),
 ('integrity','Integrity and responsibility governance',[2,8],
  'Index applicable integrity, ethics and conflict-of-interest arrangements, review routes and policy-level risk controls. Allegations, findings and corrective action references are distinct. The system neither adjudicates misconduct nor authorizes hazardous research.',
  [('requirement','Which integrity and ethics policies apply to the declared actors and research context?','policy version; applicability scope; responsible authority; exceptions'),
   ('authority','Which independent review or escalation route handles a reported integrity concern?','competent body reference; jurisdiction; route; confidentiality terms'),
   ('state','Is an integrity signal an allegation, an established finding or an unresolved report?','signal type; source; decision reference; status date; contested flag'),
   ('security','What policy-level safeguards govern sensitive or dual-use research information?','risk policy reference; oversight role; disclosure restriction; review status')],
  [('integrity-policy-links','Integrity policies','reference','0..n',False),('oversight-routes','Oversight routes','collection','0..n',False),('integrity-summaries','Restricted integrity summaries','collection','0..n',False)],'Integrity governance register'),
 ('assessment','Assessment purpose and limitations',[6,2],
  'Record the purpose, criteria and decision authority of assessment exercises with quantitative and qualitative evidence references. Journal prestige or output volume alone cannot stand for research quality. Indicator changes do not themselves make funding or career decisions.',
  [('definition','What subject and decision purpose does the assessment address?','assessment reference; unit of assessment; intended decision; scope'),
   ('requirement','Which disclosed criteria and evidence types guide the assessment?','criteria version; qualitative review; permitted indicators; stakeholder input'),
   ('quality','What field, language, coverage or incentive bias limits the proposed indicators?','bias assessment; missing outputs; uncertainty; misuse warning; mitigation'),
   ('decision','Who may approve, contest or revise the assessment conclusion?','decision authority; review route; approval status; appeal or correction reference')],
  [('assessment-links','Assessment links','collection','0..n',False),('criteria-profile','Criteria profile','reference','0..1',False),('indicator-limitations','Indicator limitations','collection','0..n',False)],'Assessment context statement'),
 ('evidence','Observation provenance and comparability',[1,4,7],
  'Store evidence lineage, collection method and comparability qualifications for system observations. Preserve missing, suppressed, estimated and zero values separately. Provenance describes derivation and responsibility; it does not certify factual truth.',
  [('provenance','Which source release and transformation produced this observation?','source reference; release identifier; transformation version; responsible agent'),
   ('temporal','What reference period, collection time and ingestion time qualify the observation?','reference interval; collection timestamp; ingestion timestamp; revision time'),
   ('interoperability','Which classification or exchange mapping was used and what information was lost?','source and target versions; mapping reference; loss report; unresolved codes'),
   ('validation','Which comparability checks distinguish zero, unavailable, estimated and suppressed values?','value status; validation rule; uncertainty; method break; reviewer result')],
  [('observation-lineage','Observation lineage','collection','0..n',False),('mapping-report','Mapping report','reference','0..n',False),('value-status','Value status vocabulary','reference','0..1',False)],'Evidence and comparability report'),
 ('revision','System description revisions and disposition',[7,3],
  'Govern revisions of the system description, evidence views and local releases without rewriting external research records. Retiring a description does not terminate institutions or erase publications. Provenance preservation remains subject to lawful retention and payload disposal.',
  [('lifecycle','What revision supersedes the current system description and why?','revision identifier; predecessor; change rationale; steward approval; effective interval'),
   ('event','Which reorganization or evidence correction triggered a revised membership or indicator view?','event reference; affected assertions; valid time; recorded time; review status'),
   ('retention','Which local evidence payloads must be retained, restricted or disposed of under the applicable schedule?','payload category; retention rule; hold reference; disposal authority; minimal tombstone'),
   ('validation','What release checks confirm internal references, access limits and unresolved gaps before distribution?','validation report; unresolved references; disclosure approval; source holds; release status')],
  [('revision-chain','Revision chain','collection','1..n',True),('disposition-profile','Disposition profile','reference','0..1',False),('release-evidence','Release evidence','reference','0..n',False)],'System description revision record'),
]
groups = [
 ('system-context','System boundary and institutions','Define the governed system view and the actors it relates.',[0,1]),
 ('resources-people','Resources and research workforce','Qualify financial inputs and human research capacity.',[2,3]),
 ('capacity-networks','Infrastructure and research networks','Describe supporting services and portfolio relationships.',[4,5]),
 ('outputs-exchange','Outputs and knowledge exchange','Trace output attribution and conditions of dissemination.',[6,7]),
 ('governance-assessment','Integrity and assessment','Describe oversight and evaluation without executing decisions.',[8,9]),
 ('evidence-continuity','Evidence and description continuity','Preserve qualified observations and controlled local revisions.',[10,11]),
]
bundles=[]
for bid,bname,bdesc,indices in groups:
    layers=[]
    for idx in indices:
        key,name,nums,description,questions,fields,artifact=items[idx]
        sr=refs(*nums)
        finding=dict(id=f'{key}-finding',name=name,description=description,source_refs=sr,
          questions=[dict(id=f'{key}-q{i}',text=text,kind=kind,answer_data=answer.split('; ')) for i,(kind,text,answer) in enumerate(questions,1)],
          data_elements=[dict(id=f'{key}-{fid}',name=fn,description=f'Candidate {fn.lower()} for {name.lower()}; preserve evidence, effective interval and unknown status where relevant. Nested instance schema remains a profile task.',value_kind=vk,cardinality=card,required=req,source_refs=sr) for fid,fn,vk,card,req in fields],
          artifacts=[dict(id=f'{key}-artifact',name=artifact,description=f'Versioned evidence view for {name.lower()}; records assertions and qualifications rather than transferring authority over referenced masters.',media_or_form=['structured record','human-readable report'],serial=True,identity_strategy='Authoritative master-system artifact ID first; governed global identifier second; otherwise Dimension-assigned UUID or ULID. Stable series ID plus separate revision ID; date is metadata, not identity.',source_refs=sr)],inline_only_rationale=None)
        layers.append(dict(id=f'{key}-layer',name=name,description=description,source_refs=sr,findings=[finding]))
    sr=sorted({r for layer in layers for r in layer['source_refs']})
    bundles.append(dict(id=bid,name=bname,description=bdesc,rationale='This concern needs a separate context view because its evidence and revision rules differ from adjacent system concerns.',source_refs=sr,layers=layers))

composition=[]
for target,purpose,nums in [
 ('WM-ORG-001','Candidate reference to organization masters for performer, funder, policy and infrastructure roles; organization lifecycle remains external.',[2,4]),
 ('WM-PER-001','Candidate reference for justified researcher identity links; use aggregate data by default and do not copy employment or sensitive personal profiles.',[1,2]),
 ('WM-ACT-036','Candidate reference to study identity and portfolio attribution; protocol, execution, participant consent and study findings remain study-owned.',[2,4]),
 ('WM-ECO-030','Candidate reference to award or donation records used as evidence of funding; allocation, disbursement and financial control remain externally mastered.',[1,5]),
 ('WM-REC-004','Candidate reference to publication versions and correction status; publication content and editorial lifecycle remain external.',[5,6]),
]:
    composition.append(dict(target=target,relation='REFERENCE',purpose=purpose,required=False,source_refs=refs(*nums)))
for target,purpose,nums in [
 ('CERIF research information profile','Conceptual interchange alignment; choose and pin a release and test mapping losses before an implementation claim.',[4]),
 ('DataCite Metadata Schema 4.6','Selected output and funding metadata alignment only, with no latest-version or schema-conformance claim.',[5]),
 ('PROV-O','Conceptual provenance mapping for observed entities, transformations and responsible agents; truth assessment remains separate.',[7]),
]:
    composition.append(dict(target=target,relation='ALIGN',purpose=purpose,required=False,source_refs=refs(*nums)))

functions=[]
for fid,name,description,inputs,outputs,effects,nums in [
 ('register-scope','Register system description','Create a proposed local system boundary revision.', ['master identifier','scope and inclusion rule','steward authority evidence'],['draft boundary revision','unresolved-scope report'],['Creates only a local description; does not establish a governing institution.'],[1,2]),
 ('link-actor','Record actor role evidence','Attach a time-qualified role or mandate claim to a resolved actor reference.', ['actor reference','role and interval','mandate or membership evidence'],['role assertion revision','conflict report'],['Records attribution only; does not appoint an actor or alter its external master.'],[2,4,7]),
 ('record-observation','Record resource or workforce observation','Import an authorized evidence observation with statistical basis and value status.', ['source release','amount or personnel measure','unit and reference period','scope and method'],['qualified observation','incompatibility report'],['Creates a local observation; does not spend funds, allocate staff or certify official statistics.'],[1,7]),
 ('link-output','Record output attribution','Attach output and award references with evidence and counting qualifications.', ['resource version reference','attribution evidence','counting rule','correction status'],['attribution assertion','unresolved-identity report'],['Creates a local link; does not claim authorship, judge validity or change the output.'],[5,6,7]),
 ('assess-view','Check evidence view','Check a local view for incompatible bases, missing data, duplicated references and unsupported interpretation.', ['view revision','declared validation profile','evidence lineage'],['validation findings','unresolved-gaps report'],['Reports inconsistencies only; does not rank researchers, decide funding or adjudicate integrity.'],[1,6,7]),
 ('prepare-release','Prepare reviewable description release','Prepare a versioned local release after evidence, access and retention checks.', ['description revision','approval and disclosure evidence','open holds','disposition profile'],['reviewable release candidate','refusal reasons'],['Creates a local candidate only; external publication, deletion and access changes require their own authorized process.'],[3,7,8]),
]:
    functions.append(dict(id=fid,name=name,description='Proposed, unimplemented operation. '+description,inputs=inputs,outputs=outputs+['refusal result for missing authority, evidence or revision mismatch'],preconditions=['Authorized local curator and purpose-limited access.','Current revision token, resolvable master references and cited evidence.','Refuse unsupported inference, incompatible measurement bases or restricted payload disclosure.'],effects=effects,source_refs=refs(*nums)))

service={
 'dimension':{'owner_package_requirements':['Owner and steward are roles designated by the adopting Dimension, not a commercial brand.','Package declares scope, accountable curator, evidence policy and local approval process.','Package binds applicable privacy, statistical confidentiality, licensing and retention profiles before instance use.','Master systems for organizations, people, studies, awards and outputs remain separately authoritative.'], 'namespace_guidance':'Use a Dimension-controlled namespace with persistent system, assertion, artifact and revision identifiers. Never use reporting date or geographic label alone as identity.','registry_links':['vr.wm-civ-006','WM-ORG-001','WM-ACT-036','WM-ECO-030','WM-REC-004']},
 'canon_and_patch':{'canonicalization_rules':['Normalize identity references and explicit units while retaining original values and classification versions.','Never collapse unknown, withheld, not applicable, estimated and zero states. A schema-valid record is not scientific truth.'], 'patch_rules':['Use revision-checked patches with reason, actor, evidence and affected intervals. Corrected observations supersede rather than silently replace public series.','Privacy or legal disposal may remove restricted payloads while retaining only permitted minimal revision metadata.'], 'compatibility_rules':['Boundary, sector, counting-rule or measurement-basis changes require a versioned profile and comparability note.','Exchange alignments are conceptual until release-pinned mappings and round-trip tests are approved.']},
 'artifact_rules':{'identity_priority':['Authoritative master-system identifier','Governed global identifier or IRI','UUID or ULID assigned by the adopting Dimension'], 'timestamp_rule':'Use RFC 3339 timestamps with seconds and an explicit offset or Z. Separate event/effective time from observation and ingestion time. Preserve date-only source precision separately instead of inventing seconds.', 'serial_naming_rule':'Stable artifact-series ID and separate revision ID; human labels may include a reporting period but dates never replace identity.', 'integrity_rule':'Record source reference, collector, transformation version and payload digest where permitted. A matching digest proves byte consistency, not truth, legal authority or research quality.'},
 'policies':['This model is a noncanonical reviewable draft under a single-provider waiver; retain independent-review and source/version holds.','Treat metadata access and payload reuse permission independently; withhold confidential grants, reviewer identities and sensitive small-cell statistics.','Do not infer quality, misconduct, funding approval or causal impact from output counts, affiliation links or allegation metadata.','Sensitive research and controlled subjects remain at policy and oversight level; do not store operational harmful instructions in this package.','No common worldwide authority, reporting mandate or retention period is assumed. Validate adopting jurisdiction and discipline.'],
 'crud':{'read':['Apply purpose and recipient filters before resolving links or rendering a view. Preserve missing-data and uncertainty annotations.'], 'create':['Resolve the system master ID and create a draft with scope, evidence and steward; decline unsupported role or output assertions.'], 'update':['Require authority, prior revision and reason; retain qualified history subject to lawful payload minimization and disposal.'], 'delete':['Retire local descriptions through an approved retention and disposition schedule; honor scoped holds and maintain only lawful minimal tombstones.','The adopting Dimension records policy and the authorized storage custodian executes disposal. Deleting a local link never deletes an external study, person, award or publication.']},
 'roles':[{'name':n,'responsibilities':r} for n,r in [
 ('System steward',['Approve scope and description revisions without claiming ownership of all research actors.']),
 ('Evidence curator',['Record source releases, attribution and measurement qualifications; resolve or flag ambiguity.']),
 ('Statistical reviewer',['Review comparability, aggregation, disclosure risks and breaks in series.']),
 ('Integrity and access reviewer',['Verify oversight routes, confidentiality and release permissions; do not adjudicate misconduct through this model.']),
 ('Reader or analyst',['Use qualified views within purpose limits and preserve uncertainty and holds.'])]],
 'access':{'default_rule':'Deny access to nonpublic evidence by default. Release only approved, minimized views; public source metadata is not blanket permission to disclose linked payloads.', 'scopes':['bundle','layer','finding','artifact'],'exceptions':['Time-limited approved access may apply to confidential statistics or integrity evidence under a verified policy; do not assume open science overrides confidentiality.','Suppress or coarsen identifying breakdowns when disclosure review requires it.'],'audit_requirements':['Record requester role, purpose, view version and authorization decision in the external audit service.','Record changes to access exceptions and release status without copying sensitive payloads into audit metadata.']},
 'agents_bootstrap':{'filename':'AGENTS.md','required_fields':['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL'],'read_order':['AGENTS.md and adopting Dimension policies','spec.yaml and research adjudication holds','Bound source versions and neighbor master contracts','Instance revision and authorized operation profile']}
}
coverage_notes={
 'identity':'Persistent system, actor-reference and revision identities are separated from periods and names.',
 'lifecycle':'System descriptions and views evolve; external organizations and studies retain their lifecycles.',
 'relationships':'Typed roles, membership, collaborations, awards and outputs carry interval and evidence.',
 'temporal':'Reference periods, validity and collection or ingestion times remain distinct.',
 'provenance':'Source release, transformation and responsible role accompany observations.',
 'ownership':'Dimension-appointed description steward does not own all referenced actors or outputs.',
 'validation':'Research structure validated locally; executable instance schema and fixtures are missing.',
 'access':'Purpose-limited views and distinct metadata/payload permissions are required.',
 'retention and deletion':'Scoped holds, minimal tombstones and external custodian execution are explicit.',
 'interoperability':'CERIF, DataCite and PROV-O are conceptual alignments; release-pinned mappings remain missing.',
 'direct properties':'Scope, role distribution, resource quantities and time-qualified capacities are direct properties; the root has no intrinsic physical mass or dimensions.',
 'recognition and observation':'Membership and statistical evidence recognize the system; a university or a reporting table alone is not the system.',
 'capabilities and actions':'Research capacity is observed; proposed local functions do not execute research, allocate funds or approve findings.',
 'context and evidence':'Profile scope, rights, governance, uncertainty and omitted populations condition every view.',
}
omissions=['Independent second-provider review is absent; a separate local no-tools self-audit cannot substitute for it.',
 'Direct HTTP checks were not attempted under the owner-reported sandbox block; statuses and response hashes are unmeasured. Browser evidence supports selected content only.',
 'Complete source currency and implementation version checks remain open. DataCite 4.6 is selected, not asserted latest; CERIF overview has no implementation release pin.',
 'Executable nested instance schemas, exact neighbor-version bindings, mappings, population fixtures and conformance tests are not implemented.',
 'Jurisdiction-specific official-statistics mandates, funding law, privacy, ethics and retention rules require qualified profile review.',
 'Causal societal impact, detailed research quality judgments, mobility models and infrastructure engineering reliability are outside the demonstrated coverage.',
 'Discipline, language and regional coverage, informal research, indigenous knowledge protocols and equity measurements need stakeholder validation.']
result={'schema_version':'1.0.0','model':{
 'registry_id':'vr.wm-civ-006','model_id':'WM-CIV-006','name':'Science System','entry_kind':'aggregate',
 'purpose':'Describe the institutions, people, resources, infrastructure and governance through which a bounded research system operates, with traceable observations and explicit limits.',
 'scope_statement':'A persistent, scoped science-system description aggregates time-qualified membership, resource observations, portfolio links, output attribution and governance context. It owns its description and evidence views, not the independent masters it references. National, regional, disciplinary and transnational profiles may overlap.',
 'in_scope':['System identity, inclusion rules, observation population and description revisions.','Actor roles, mandates, resources, workforce and infrastructure context.','Study and collaboration references, output attribution, sharing and policy-level oversight.','Assessment context, evidence quality, release and access qualifications.'],
 'out_of_scope':['Organization, person, grant, publication and study master lifecycles and operational execution.','Research protocols, participant records, funding allocation, recruitment, misconduct adjudication and official-statistics certification.','Universal ranking, automatic quality scoring or causal impact claims from bibliometric counts.','Detailed hazardous research methods and operational controlled-item guidance.'],
 'boundary_notes':[
 {'neighbor':'Organization and Person','distinction':'System membership and role evidence reference separately mastered actors; affiliations can overlap and change without changing system identity.','source_refs':refs(2,4)},
 {'neighbor':'Research Study','distinction':'The system holds portfolio links and scope assertions, not protocols, experiments, participants or study execution.','source_refs':refs(2,4)},
 {'neighbor':'Grant / Donation','distinction':'Funding evidence and resource observations do not own award authorization, payment or accounting ledgers.','source_refs':refs(1,5)},
 {'neighbor':'Scholarly Publication and research outputs','distinction':'The system attributes and counts referenced outputs under stated rules without owning publication revisions or scientific claims.','source_refs':refs(5,6)},
 {'neighbor':'Education and innovation systems','distinction':'Institutions and training pathways can overlap, but teaching delivery and commercialization are not treated as identical to research performance.','source_refs':refs(1,2)},
 {'neighbor':'Statistical release or information platform','distinction':'Neither one periodic table nor its storage software is the science system. Stable scope and governance context persist across views and projections.','source_refs':refs(1,4,7)}]},
 'sources':sources,'structure':{'bundles':bundles},'functions':functions,'composition':composition,'service_layers':service,
 'coverage':{'claim':'A bounded source-grounded reviewable draft for science-system descriptions and evidence views. Covers major institutional, resource, output and governance concerns without claiming universal completeness, executable conformance or independent external review.','confidence':'medium','checklist':[dict(dimension=k,status='gap' if k in ('validation','interoperability') else 'covered',notes=v) for k,v in coverage_notes.items()], 'known_omissions':omissions,'conflicts':[], 'regional_assumptions':['International recommendations and statistical guidance are reference frameworks, not directly applicable universal law.','The integrity code is a European reference; DORA is a voluntary assessment declaration.','Adopting profiles must test whether national, field-based and cross-border scopes share comparable definitions.'], 'adversarial_checks':['A renamed reporting period must not create a new system identity.','A grant transfer and performer expenditure must not be added twice.','Multiple affiliations and output versions must not silently inflate counts.','A policy mandate, membership link and legal authority must not be conflated.','A misconduct allegation or journal metric must not establish research quality.','Public metadata must not expose confidential grants, restricted data or small groups.']}}
write('codex.result.json',result)
write('codex.manifest.json',{'model_id':'WM-CIV-006','provider':'codex','status':'complete','completed_at':NOW,'method':'Local source-grounded research with browser tool; no external provider calls.','result':'codex.result.json','result_sha256':hashlib.sha256((HERE/'codex.result.json').read_bytes()).hexdigest()})
write('provider-attempts.json',{'model_id':'WM-CIV-006','sequence':372,'policy':'single-provider-waiver','policy_path':'research/provider-policy.json','recorded_at':NOW,'providers':[{'provider':p,'status':'skipped','attempt_count':0,'result_admitted':False,'reason':'Explicit owner override: skip external passes under the existing single-provider waiver.'} for p in ('claude','grok')]})
write('source-http-checks.json',{'model_id':'WM-CIV-006','status':'not-attempted','reason':'Direct HTTP checks are blocked per owner sandbox instruction; coordinator must run check_sources.py outside sandbox.','source_count':len(sources),'attempt_count':0,'http_200_count':0,'http_200_count_interpretation':'Zero measured responses, not zero reachable URLs.','sources':[{'source_id':s['id'],'url':s['url'],'http_status':None,'status':'not-attempted'} for s in sources]})
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-CIV-006')
(HERE/'check_sources.py').write_text(checker,encoding='utf-8')
with (ROOT/'planning/VERCY-UNIFIED-MEGA-REGISTRY.csv').open(encoding='utf-8-sig',newline='') as f:
    row=next(r for r in csv.DictReader(f) if r['model_id']=='WM-CIV-006')
with (ROOT/'planning/VERCY-MODEL-RELATIONS.csv').open(encoding='utf-8-sig',newline='') as f:
    relations=[r for r in csv.DictReader(f) if 'WM-CIV-006' in (r['source_model_id'],r['target_model_id'])]
assert not row['legacy_alias'] and not relations
(HERE/'codex.prompt.md').write_text('# Local Codex research boundary\n\nExactly WM-CIV-006, sequence 372. Owner override: model-local files only, external providers skipped, local publication only. No git, deployment or shared bookkeeping.\n\n## Registry context\n\n'+json.dumps(row,indent=2)+'\n\n## Known relations\n\n'+json.dumps(relations)+'\n\nNo declared relation ledger rows. Research composition links are proposed references and alignments, not approved registry changes.\n\n## Previous-version material (non-authoritative)\n\nNo legacy_alias or existing_spec_ref in the registry. The unreviewed card supplement was considered only as a lead; see boundary-design.md.\n\n## Machine-gate preflight\n\nFollow research/model-research.schema.json, source policy and all owner overrides.\n',encoding='utf-8')
print('Serialized WM-CIV-006: 6 bundles, 12 layers, 12 findings, 48 questions, 8 sources.')
