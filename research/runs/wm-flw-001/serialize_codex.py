"""Serialize the locally researched Energy proposal; writes only this run."""
import csv
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / 'tools'))
from run_model_research import load_registry_row, load_relations, legacy_excerpt

NOW = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def write(name, value):
    (HERE/name).write_text(json.dumps(value, ensure_ascii=True, indent=2)+'\n', encoding='utf-8')
def refs(*numbers):
    return [f'SRC-{n:03d}' for n in numbers]
def candidate_type(field):
    if field.endswith(('Refs','Intervals','Issues','Terms','Fields')) or field in ['exclusions','blockingIssues','coverageGaps','restrictions','termBindings','sourceLimitations']:
        return 'collection'
    if field.endswith('Ref'):
        return 'reference'
    if field.endswith('Id') or field == 'masterNamespace':
        return 'identifier'
    if field.endswith('Time') or field in ['intervalStart','intervalEnd']:
        return 'timestamp'
    if field in ['duration','elapsedDuration']:
        return 'duration'
    if field in ['rawValue','factorValue','normalizedValue']:
        return 'number'
    if field in ['grossOutput','ownUse','netOutput','openingStock','closingStock','deliverableEnergy','powerLimit','difference','residual']:
        return 'quantity'
    if field.endswith(('Basis','Convention','Report','Conditions')) or field in ['uncertainty','conditions','interval','stockTimes']:
        return 'object'
    if field.endswith(('Code','State','Class','Kind')):
        return 'code'
    if field == 'cumulativeFlag':
        return 'boolean'
    return 'text'

source_rows = [
('International Recommendations for Energy Statistics (IRES)', 'United Nations Statistics Division', 'https://unstats.un.org/unsd/energystats/methodology/documents/IRES-web.pdf', '2018, ST/ESA/STAT/SER.M/93; adopted 2011', 'public-authority', 'Selected chapters 3-5 and 8: product classification, quantities, flows, stock changes and statistical balance. Profile design inspiration, not universal settlement rules.'),
('NIST Guide to the SI, Chapter 4: The Two Classes of SI Units and the SI Prefixes', 'National Institute of Standards and Technology', 'https://www.nist.gov/pml/special-publication-811/nist-guide-si-chapter-4-two-classes-si-units-and-si-prefixes', 'SP 811 web chapter; accessed 2026-10-06; latest revision unverified', 'public-authority', 'Derived unit tables distinguish energy from power and warn that a unit alone does not define the measured quantity. No current SI prefix catalogue is imported.'),
('Heat Content of Natural Gas Consumed: Definitions, Sources and Explanatory Notes', 'U.S. Energy Information Administration', 'https://www.eia.gov/dnav/ng/TblDefs/ng_cons_heat_tbldef2.asp', 'Undated live definitions page accessed 2026-10-06', 'public-authority', 'Heat content per physical quantity and gross versus net heat content support explicit conversion basis. No fixed fuel factor is adopted.'),
('IEC 61968-9:2024 - Interfaces for meter reading and control', 'International Electrotechnical Commission', 'https://webstore.iec.ch/en/publication/75041', 'Edition 3.0, 2024-07-18; public abstract only', 'standard', 'Public scope supports meter-data exchange alignment and separates message semantics from communication protocols. Full paid clauses and conformance were not reviewed.'),
('Form EIA-930: Hourly and Daily Balancing Authority Operations Report - Instructions', 'U.S. Energy Information Administration', 'https://www.eia.gov/survey/form/eia_930/instructions.pdf', 'Retrieved form displays approval expiration 2029-07-31; revision date not stated', 'public-authority', 'Selected data definitions and quality sections support a US electricity profile: physical boundary, forecast versus actual, signed interchange, storage treatment and revisions. Not a worldwide requirement.'),
('Guidelines for Smart Grid Cybersecurity', 'National Institute of Standards and Technology', 'https://csrc.nist.gov/pubs/ir/7628/r1/final', 'NIST IR 7628 Revision 1, September 2014; landing abstract only', 'public-authority', 'Risk-based security and privacy guidance motivates access controls on energy information. Detailed controls and current adequacy require separate review.'),
('PROV-O: The PROV Ontology', 'World Wide Web Consortium', 'https://www.w3.org/TR/prov-o/', 'W3C Recommendation, 2013-04-30', 'ontology', 'Entities, activities, attribution, derivation and revision provide conceptual evidence lineage. No implemented RDF binding or authenticity guarantee is claimed.'),
('Energy storage for electricity generation', 'U.S. Energy Information Administration', 'https://www.eia.gov/energyexplained/electricity/energy-storage-for-electricity-generation.php', 'Explanatory page accessed 2026-10-06; historical statistics not imported', 'public-authority', 'Storage explanation distinguishes stored energy, power capability and duration. Used for concepts only; no historical fleet totals or forecasts are adopted.')
]
sources = [dict(id=f'SRC-{i:03d}', title=t, organization=o, url=u, version_or_date=v, source_type=k, primary_source=True, authority_tier=1, accessed_at=NOW, relevance=r) for i,(t,o,u,v,k,r) in enumerate(source_rows,1)]

model = dict(registry_id='vr.wm-flw-001', model_id='WM-FLW-001', name='Energy', entry_kind='aggregate',
 purpose='Describe a governed energy account that brings carrier quantities, observations and reconciliations together for a declared boundary and period.',
 scope_statement='The proposed aggregate root is an energy account for a named physical or statistical boundary, reporting interval and accounting profile. It owns local quantity assertions, derivations and balance revisions. A multi-carrier account retains separate carrier ledgers and explicit transformation links. It is an information model, not energy itself, a physical network, a settlement authority or a control system.',
 in_scope=['Account identity and revision, carrier classification, quantity basis, measurement evidence and time semantics', 'Production, transformation, end use, stock and interchange assertions within an explicit accounting perimeter', 'Reconciliation results, discrepancies, review state and governed evidence projections'],
 out_of_scope=['Asset, meter, site, network topology, organization and contract master lifecycles', 'Dispatch, switching, load shedding, disconnection, physical plant operation and real-time stability protection', 'Tariffs, market clearing, imbalance settlement, payment execution, emissions calculation and environmental certificates', 'Detailed controlled-material handling or hazardous engineering procedures; only policy and qualified external references'],
 boundary_notes=[
 dict(neighbor='Legacy F1 Energy', distinction='Retain carrier, production, consumption, balance and storage concerns as account assertions. Move asset masters and operations outside. Wildcard imports and legacy conformance labels are not carried forward.', source_refs=refs(1,4,5)),
 dict(neighbor='Physical asset, metering point and network models', distinction='Account membership references an external master and its effective revision. Referencing capacity or an outage does not grant authority to maintain or operate equipment.', source_refs=refs(4,5,8)),
 dict(neighbor='Money, trading contract and settlement models', distinction='Commercial schedules may be compared as labeled evidence; local closure has no settlement or legal effect. Legacy mandatory money composition is rejected for accounts without money.', source_refs=refs(5,7)),
 dict(neighbor='Emission and environmental claim models', distinction='Export qualified activity-data references only. Neither energy balance nor fuel classification establishes an emission value or renewable ownership claim.', source_refs=refs(1,7)),
 dict(neighbor='Statistical and electricity operating profiles', distinction='Territorial annual statistics and physical electricity intervals are distinct profiles. No universal sign, interval, storage convention or residence/territory mapping is inferred.', source_refs=refs(1,5))])

# Each row defines a proposed finding and four answerable design questions.
rows = [
('account','Account boundary','identity','Account identity and perimeter','account-scope','Governed account perimeter',
 'Proposed account key binds the steward, perimeter revision, period and profile. Physical connectivity, territory and organizational ownership must not silently substitute for each other.',[1,5,7],[
 ('identity','Which authoritative account identifier and steward namespace distinguish this account from another view of the same energy?', 'accountId|masterNamespace|stewardRef'),
 ('spatial','Which included points, excluded flows and effective boundary revision define this accounting perimeter?', 'boundaryRef|boundaryRevision|membershipRefs|exclusions'),
 ('temporal','What are the exact start and end instants and the interval inclusion convention for this account?', 'startTime|endTime|timeZone|endpointConvention'),
 ('classification','Which pinned profile makes this a statistical, operational or other qualified account?', 'profileRef|profileVersion|accountClass')],
 'Account boundary declaration','A versioned local declaration of the perimeter, time interval and externally governed profile.'),
('account','Account boundary','authority','Revision and review','account-revision','Account revision authority',
 'Proposed local states are draft, reviewed, closed, superseded and withdrawn. State changes record accountable decisions and never certify physical balance, regulatory filing or financial settlement.',[5,7],[
 ('authority','Who may approve a local account revision and on what delegated authority?', 'approverRef|authorityEvidence|approvalScope'),
 ('lifecycle','Which prior revision is superseded and which review state applies to this revision?', 'revisionId|predecessorRef|reviewState'),
 ('exception','What discrepancy or late evidence prevents local closure or requires a new revision?', 'blockingIssues|lateEvidenceRefs|reopenReason'),
 ('retention','Which retention rule and hold govern disposal of this account revision and its restricted payloads?', 'retentionPolicyRef|holdRefs|dispositionDecisionRef')],
 'Account review record','Revision-specific decision with reasons, unresolved issues and separate effective and recorded times.'),
('basis','Carrier and quantity basis','classification','Carrier classification','carrier-basis','Carrier identity and quality basis',
 'Use versioned product codes and distinguish carrier from primary source, technology and environmental claim. This proposed mapping can preserve local grades without inventing equivalence.',[1,3],[
 ('classification','Which carrier code, code-list version and local grade describe this quantity?', 'carrierCode|schemeRef|schemeVersion|grade'),
 ('definition','Is the asserted concept an energy product, a primary source or a generating technology?', 'conceptRole|definitionRef|mappingStatus'),
 ('measurement','Which composition, moisture or reference-condition evidence controls this fuel quantity basis?', 'qualityEvidenceRef|conditions|qualityValidity'),
 ('interoperability','What information is lost or unmapped when the local carrier code is projected to the selected classification?', 'mappingRef|unmappedTerms|lossReport')],
 'Carrier mapping record','Explicit code and quality mappings scoped to the account; not a replacement product registry.'),
('basis','Carrier and quantity basis','units','Quantity normalization','quantity-basis','Dimensionally qualified quantity',
 'Keep source values and their quantity kinds. Power, interval energy, mass and volume are distinct. Unit normalization cannot transform a physical carrier; calorific conversion requires a stated factor and conditions.',[2,3],[
 ('measurement','What quantity kind, numerical value, unit and uncertainty were originally reported?', 'quantityKind|rawValue|rawUnit|uncertainty'),
 ('constraint','Which factor, gross or net calorific basis and reference conditions permit this conversion?', 'factorValue|factorUnit|factorSource|calorificBasis|referenceConditions'),
 ('temporal','If power is integrated to energy, which sampling, duration and missing-interval method applies?', 'integrationMethod|sampleIntervals|elapsedDuration|gapPolicy'),
 ('validation','Does the normalized value retain dimensional consistency and a reversible trail to the original report?', 'normalizedValue|normalizedUnit|derivationRef|validationIssues')],
 'Quantity derivation sheet','Inputs, factors, precision, method and output of a proposed conversion with refusal reasons for unsupported conversions.'),
('evidence','Observation and demand','metering','Observation evidence','observation-quality','Qualified observation',
 'The account holds a revision-pinned observation reference and local acceptance assessment. A meter, register, delivery point and observation are different identities. Missing, estimated and invalid values are not zero.',[4,5,7],[
 ('identity','Which meter or source system, register channel and delivery point identify the observation?', 'sourceSystemRef|meterRef|channelRef|pointRef|observationId'),
 ('temporal','Which observation interval, reading time and ingestion time apply, including offset and daylight-saving ambiguity?', 'intervalStart|intervalEnd|readingTime|ingestionTime|clockIssue'),
 ('quality','Is this an actual, estimated, substituted, missing or rejected value and what method justifies that status?', 'qualityState|methodRef|uncertainty|reason'),
 ('evidence','Which source revision and integrity evidence allow a corrected or cumulative reading to be checked without double counting?', 'sourceRevision|digest|cumulativeFlag|resetEvidence|acceptanceRef')],
 'Observation acceptance record','Acceptance or quarantine decision for external reading evidence; raw source records remain separately mastered.'),
('evidence','Observation and demand','demand','Consumption and profiles','demand-allocation','Qualified demand allocation',
 'Proposed allocations retain consumption role and measurement coverage. Separate actual consumption, forecasts and scenarios; avoid counting both a meter and the profile estimate for the same coverage.',[1,5],[
 ('classification','Which use sector and energy or non-energy use category applies to this quantity?', 'sectorCode|sectorScheme|useCategory'),
 ('provenance','Was demand measured, allocated from a profile or forecast, and which evidence and method support it?', 'assertionClass|evidenceRefs|profileRef|methodVersion'),
 ('composition','Which points and intervals contribute to the allocation and how are overlaps or behind-the-meter gaps identified?', 'memberPointRefs|coverageIntervals|overlapReport|coverageGaps'),
 ('validation','Are forecast and actual demand comparable in boundary, interval, unit and gross or net treatment?', 'comparisonBasis|forecastRevision|actualRevision|comparabilityIssues')],
 'Demand allocation worksheet','Locally proposed mapping of accepted quantities to use categories, with overlap checks and unresolved coverage.'),
('conversion','Production and transformation','production','Production assertions','production-entry','Production contribution',
 'Reference a generating or extraction source and keep gross output, own use and net contribution distinguished by profile. A capacity rating is context, not a measured amount generated.',[1,5,8],[
 ('relationship','Which external production source and effective asset revision support this contribution?', 'assetRef|assetRevision|productionEvidenceRef'),
 ('measurement','What gross, own-use and net output quantities are reported and which convention relates them?', 'grossOutput|ownUse|netOutput|profileConvention'),
 ('state','Which availability or outage assertion affects this period without changing the asset master?', 'availabilityEvidenceRef|validInterval|unknownStatus'),
 ('constraint','Which observed or rated power limit is relevant and why cannot it be substituted for energy produced?', 'capacityRef|capacityUnit|capacityBasis|applicability')],
 'Production contribution record','Account-specific inclusion of source output and coverage; no asset commissioning or dispatch authority.'),
('conversion','Production and transformation','transformation','Transformation accounting','transformation-entry','Linked conversion inputs and outputs',
 'A proposed transformation assertion links qualified carrier inputs and outputs over the same declared process boundary. Losses, own use, coproducts and unmeasured terms remain explicit; conversion is not a unit change.',[1,2,3],[
 ('composition','Which input and output quantity references belong to the same transformation boundary and interval?', 'processRef|inputRefs|outputRefs|boundaryRef|interval'),
 ('measurement','Which losses, own use and coproduct allocations are included or excluded from the calculation?', 'lossRefs|ownUseRefs|coproductRule|excludedTerms'),
 ('validation','What denominator, calorific basis and system boundary make an efficiency or performance ratio interpretable?', 'ratioKind|numeratorRefs|denominatorRefs|basis|conditions'),
 ('exception','Which missing input, ambient heat term or allocation ambiguity prevents treating this ratio as comparable efficiency?', 'unmeasuredTerms|ambientContribution|allocationIssue|comparisonStatus')],
 'Transformation reconciliation sheet','Linked input and output evidence plus a named ratio definition; heat-pump performance ratios are not silently constrained as fuel efficiency.'),
('continuity','Storage and exchange','stocks','Stocks and availability','storage-continuity','Stock continuity and deliverability',
 'Proposed stock assertions separate opening and closing quantities, movements and losses from available power. Storage discharge is not new primary production. Strategic stock designation and operating reserve capability remain qualified references.',[1,8],[
 ('measurement','What opening and closing stock or stored-energy values, times and common basis are evidenced?', 'openingStock|closingStock|stockTimes|quantityBasis'),
 ('process','Which charge, discharge, loss and adjustment terms explain the change without being counted twice?', 'chargeRefs|dischargeRefs|lossRefs|adjustmentRefs|accountingConvention'),
 ('constraint','What deliverable energy, power limit, duration and observation time qualify claimed availability?', 'deliverableEnergy|powerLimit|duration|availabilityTime|conditions'),
 ('authority','Which external policy or commitment supports a strategic-stock or reserve designation and its limits?', 'designationType|policyRef|commitmentRef|validity|restrictions')],
 'Storage continuity worksheet','Proposed local reconciliation with opening/closing evidence and a separate capability context; no storage control instructions.'),
('continuity','Storage and exchange','interchange','Boundary exchanges','boundary-flow','Directed boundary exchange',
 'Proposed transfer assertions name both boundaries, direction, time and measurement point. Schedule, physical observation and commercial obligation are different claims. Netting preserves traceable gross contributions when available.',[1,5,7],[
 ('relationship','Which origin, destination and boundary-point identifiers define the directed exchange?', 'originRef|destinationRef|boundaryPointRef|flowId'),
 ('classification','Is this quantity scheduled, measured, estimated or commercially nominated?', 'flowClass|sourceRef|revisionRef'),
 ('constraint','Which import/export sign and gross/net convention applies on each side of the interface?', 'localSignConvention|counterpartySignConvention|nettingBasis'),
 ('exception','Which time, loss allocation or counterparty-report difference prevents reciprocal reconciliation?', 'localInterval|counterpartyInterval|lossAllocation|difference|issueRefs')],
 'Interchange comparison record','Local comparison of two reported sides or of schedule and actual; disagreement does not assign liability.'),
('assurance','Balance and release','balance','Profile-bound reconciliation','balance-residual','Explained balance residual',
 'A proposed balance calculation uses one pinned profile and explicit term membership. Report residuals and unknowns instead of forcing equality. A statistical difference is not automatically a physical loss or a settled imbalance.',[1,5,7],[
 ('definition','Which signed equation and profile version define this carrier balance and its allowed transformations?', 'equationRef|profileVersion|carrierRef|signConvention'),
 ('composition','Which accepted revisions supply each balance term and which terms are excluded to avoid double counting?', 'termBindings|acceptedRevisionRefs|exclusions|coverageReport'),
 ('validation','What residual, uncertainty and tolerance result and which unexplained contributions remain?', 'residual|residualUnit|uncertainty|toleranceBasis|unresolvedTerms'),
 ('decision','Who assessed the residual and what qualified conclusion or correction request was recorded?', 'reviewerRef|decision|reason|correctionRequestRefs')],
 'Balance assessment report','Reproducible local calculation and reviewer assessment, distinct from a grid stability assessment or settlement decision.'),
('assurance','Balance and release','release','Evidence projection','release-evidence','Authorized evidence projection',
 'Proposed release manifests identify exactly which account revision and derivations a recipient can see. Aggregation alone is not proof of confidentiality. Public, operator and consumer views require separate authority and disclosure review.',[4,6,7],[
 ('access','Which recipient, purpose and field-level grant authorize this projection of energy information?', 'recipientRef|purpose|grantRef|fieldScope'),
 ('privacy','Which fine-grained observations or infrastructure details must be withheld or aggregated for this recipient?', 'restrictedFields|aggregationRule|disclosureAssessmentRef'),
 ('provenance','Which revision, derivations and source limitations must travel with this released view?', 'accountRevision|derivationRefs|sourceLimitations|releaseDigest'),
 ('interoperability','Which pinned exchange profile, mapping and validation evidence describe the projection without claiming untested conformance?', 'exchangeProfileRef|mappingVersion|validationEvidence|knownLosses')],
 'Projection manifest','Local release candidate and authorization evidence; no automatic transmission or external publication.')
]

bundles=[]
for b,bname,l,lname,f,fname,desc,src,questions,aname,adesc in rows:
    b_id='energy-'+b
    bundle=next((x for x in bundles if x['id']==b_id),None)
    if bundle is None:
        bundle=dict(id=b_id,name=bname,description='Proposed account concern: '+bname.lower()+'.',rationale='Keep '+bname.lower()+' explicit so the account remains interpretable and independently reviewable.',source_refs=[],layers=[])
        bundles.append(bundle)
    sr=refs(*src)
    bundle['source_refs']=sorted(set(bundle['source_refs']+sr))
    finding=dict(id=f,name=fname,description=desc,source_refs=sr,questions=[],data_elements=[],artifacts=[dict(id=f+'-artifact',name=aname,description=adesc,media_or_form=['structured record','human-readable report'],serial=True,identity_strategy='Authoritative master-system ID first; governed IRI second; otherwise Dimension UUID or ULID. Keep stable artifact ID separate from revision and digest; dates are metadata, never sole identity.',source_refs=sr)],inline_only_rationale=None)
    for i,(kind,text,fields) in enumerate(questions,1):
        fields=fields.split('|')
        finding['questions'].append(dict(id=f+'-q'+str(i),text=text,kind=kind,answer_data=fields))
        for field in fields:
            kind_hint=candidate_type(field)
            finding['data_elements'].append(dict(id=f+'-data-'+field.lower(),name=field,description='Candidate '+field+' value for: '+text+' Nested typing, controlled values and conditional requirements must be specified by an adopting profile.',value_kind=kind_hint,cardinality='0..n' if kind_hint=='collection' else '0..1',required=False,source_refs=sr))
    bundle['layers'].append(dict(id=b_id+'-'+l,name=lname,description=desc,source_refs=sr,findings=[finding]))

functions=[]
function_rows=[
('register-account','Register account revision','Create a proposed local account revision with stable identity and immutable boundary and profile bindings.',['Account declaration','Authority evidence','Expected predecessor revision'],['Draft account revision','Refusal report'],['Account identity is resolved','Boundary, interval and pinned profile are explicit'],['Adds a local draft; does not create an asset or legal obligation'],[1,5,7]),
('admit-observation','Assess observation evidence','Assess a source observation for local account inclusion while retaining its raw value and revision.',['Observation reference and revision','Point/channel mapping','Quality evidence'],['Accepted or quarantined local reference','Coverage and duplication issues'],['Source access authorized','Observation identity and time basis resolved'],['Records a local assessment only; does not modify a meter or upstream observation'],[4,5,7]),
('normalize-quantity','Derive normalized quantity','Proposed dimensional conversion using a documented factor or power integration method.',['Original quantity and unit','Factor and conditions','Method version and interval'],['Derived quantity and provenance','Refusal on incompatible or missing basis'],['Quantity kind known','Calorific basis, conditions and uncertainty policy explicit where applicable'],['Appends a derivation; preserves original values; cannot physically convert a carrier'],[2,3,7]),
('reconcile-account','Assess account balance','Proposed computation of a profile-specific residual from accepted revisions.',['Pinned signed equation','Quantity revisions','Coverage, stock and transformation bindings'],['Balance assessment and residual','Unknown terms and overlap report'],['Compatible carrier, interval, units and profile','No unidentified duplicate contribution','Tolerance source stated'],['Appends local assessment; never forces residual to zero, dispatches equipment or settles money'],[1,5,8]),
('revise-account','Supersede account revision','Record a justified correction and mark dependent projections stale.',['Prior revision','Correction evidence','Reviewer authority'],['New account revision','Impacted derivation and projection references'],['Expected revision matches','Closed-account correction policy satisfied'],['Supersedes rather than overwrites; does not revise external settlement or evidence masters'],[5,7]),
('prepare-projection','Prepare authorized projection','Build a local view candidate for a specific recipient with full assurance limitations.',['Account revision','Recipient grant','Disclosure and mapping profiles'],['Local projection candidate','Manifest and withheld-field report'],['Purpose and access evaluated by authorized policy owner','Disclosure assessment completed','No unresolved critical mapping issue'],['Creates local candidate only; transmission and external publication require separate authority'],[4,6,7])]
for fid,name,desc,inputs,outputs,pre,effects,src in function_rows:
    functions.append(dict(id=fid,name=name,description=desc+' Proposed function contract only; no implementation is claimed.',inputs=inputs,outputs=outputs,preconditions=['Authorized adopting-Dimension role and concurrency precondition satisfied']+pre,effects=effects,source_refs=refs(*src)))

composition=[dict(target=t,relation=r,purpose=p,required=False,source_refs=refs(*s)) for t,r,p,s in [
('Physical asset and metering point master','REFERENCE','Candidate binding for equipment, source and delivery point identifiers and revisions. Target owns maintenance, topology and operation.',[4,5]),
('Organization and authority master','REFERENCE','Candidate binding for steward, operator and reviewer identity; local account assignments do not create external authority.',[6,7]),
('Site or land parcel master','REFERENCE','Optional location evidence for included assets; energy perimeter is not necessarily a parcel boundary.',[1,5]),
('Money and settlement record','REFERENCE','Optional link if a separate settlement uses the account; mandatory legacy money composition is not retained.',[5,7]),
('Emission activity-data consumer','REFERENCE','Optional outgoing revision-pinned evidence; external model owns factors, calculations and environmental claims.',[1,7]),
('IRES 2018 / SIEC','ALIGN','Conceptual statistical category alignment, with explicit mapping gaps and no blanket conformance claim.',[1]),
('IEC 61968-9:2024','ALIGN','Meter exchange scope alignment based only on public abstract; licensed clauses and executable mapping deferred.',[4]),
('PROV-O 2013','ALIGN','Conceptual derivation and revision mapping; not an implemented provenance store or truth certification.',[7])]]

service=dict(
 dimension=dict(owner_package_requirements=['Adopting Dimension declares a generic account steward role, authority delegations and namespace; no company is designated owner','Pin the boundary, time, carrier, quantity and accounting profiles plus mappings to external masters','Declare access, retention, audit and disclosure policies before any instance population','Record research status as reviewable-draft; Codex only, Claude and Grok skipped, separate self-audit is not independent review'],namespace_guidance='Use a governed namespace for account, assertion and artifact identifiers. Revisions and timestamps are separate metadata; prohibit collisions across operator and statistical scopes.',registry_links=['vr.wm-flw-001','Legacy F1 / world.energy is a migration input, not a conformance authority']),
 canon_and_patch=dict(canonicalization_rules=['Preserve raw values, original units, original profile signs and source revisions alongside derived values','Bind every derived value to immutable inputs, method and profile version; never infer missing values as zero','A local accepted instance revision does not promote this research specification to canonical'],patch_rules=['Use explicit expected-revision checks, correction reason, actor and evidence; corrections create successor revisions','Changes of perimeter, calorific basis or accounting convention invalidate affected calculations and projections'],compatibility_rules=['Schema-compatible fields can still be semantically incompatible when profile, basis or interval changes','Do not merge territorial statistics and operating grid data without an evidenced transformation; retain unmapped terms']),
 artifact_rules=dict(identity_priority=['Authoritative master-system identifier','Governed global identifier or IRI','UUID or ULID assigned by the adopting Dimension'],timestamp_rule='Use RFC 3339 timestamps with seconds and explicit offset or Z; distinguish event or interval time from observation and ingestion time. Preserve source timezone and endpoint convention; ambiguous time stays unresolved.',serial_naming_rule='Stable artifact ID plus explicit revision; export names may include sequence and display date but neither is sole identity.',integrity_rule='Digest each released revision and retain origin, derivation and correction lineage. A digest proves byte identity, not measurement truth or authority.'),
 policies=['Maintain a strict information-only boundary: no asset dispatch, disconnection, plant control or market execution','Minimize fine-grained consumption and infrastructure exposure; authorize each recipient and purpose before projection','Document scientific and statistical assumptions, missing coverage and uncertainty; do not disguise residuals as losses','Hazardous or controlled subjects remain at policy level with qualified external references; no operational instructions','Independent review, source/version checks, adoption profiles and executable conformance remain open holds'],
 crud=dict(read=['Resolve account revision and access grant; return source and profile limitations with each view'],create=['Create a draft only after account identity, boundary, interval and authority are present; optional candidate fields do not relax profile prerequisites'],update=['Create a revision with evidence, reason and concurrency check; preserve or lawfully dispose prior payload according to policy'],delete=['Adopting-Dimension retention and disposition authority executes deletion of local account payloads after holds and downstream dependencies are checked','Retain only policy-permitted minimal tombstones and reference continuity; deletion never erases external meter, asset, settlement or audit masters and is not a physical reversal']),
 roles=[dict(name=n,responsibilities=r) for n,r in [('Account steward',['Defines account boundary, profile and delegated roles']),('Observation custodian',['Maintains source identity and quality evidence; owns no external account approval']),('Account analyst',['Proposes conversions, allocations and residual assessments without control authority']),('Independent account reviewer',['Reviews local revisions and unresolved discrepancies; a proposed operational role, not a claim of independent research review']),('Access and records custodian',['Applies recipient grants, retention, holds and lawful disposition through Dimension policy'])]],
 access=dict(default_rule='Deny by default; authorize by owner delegation, purpose, revision and field scope. An aggregate is not automatically safe for public release.',scopes=['bundle','layer','finding','artifact'],exceptions=['Emergency access requires an externally authorized bounded grant, expiry and subsequent review; it never implies actuation permission','A public statistical profile can authorize a reviewed aggregate without releasing underlying household observations'],audit_requirements=['Record accesses, approval evidence, conversion inputs and correction reasons through the external audit service','Protect audit metadata and logs under their own retention policy; local digest and event references do not replace an audit master']),
 agents_bootstrap=dict(filename='AGENTS.md',required_fields=['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL'],read_order=['AGENTS.md','spec.yaml research assurance and scope','Adopting Dimension ownership and policy package','Pinned accounting and exchange profiles','External master references before local changes']))

coverage=dict(claim='Source-grounded proposal for energy-account records across selected statistical and electricity contexts. It covers carrier basis, evidence, production, consumption, storage, exchange and reconciliation without claiming a universal physical model, runtime implementation or independent external review.',confidence='medium',
 checklist=[dict(dimension=d,status=s,notes=n) for d,s,n in [
 ('identity','covered','Account, boundary, point, source and artifact identities are distinct'),('lifecycle','covered','Local revision, review, closure and withdrawal are defined as proposed states'),('relationships','covered','External masters remain references; no registry relation rows exist for this model'),('temporal','covered','Intervals, endpoints, observations, ingestion, clock ambiguity and profile validity are explicit'),('provenance','covered','Raw values, derivations, source revisions and correction evidence retained'),('ownership','covered','Generic steward and custodial roles; identity does not imply operating authority'),('validation','covered','Dimension, coverage, profile and residual checks proposed; executable engine absent'),('access','covered','Purpose-bound, scoped projections and restricted evidence'),('retention and deletion','covered','Dimension authority owns disposal with holds and minimal lawful tombstones'),('interoperability','gap','Only conceptual alignments; exact versioned bindings and fixtures required'),('direct properties','covered','Carrier, quantity, basis, time, quality and state are explicit; account is informational'),('recognition and observation','covered','Source and channel references plus evidence quality distinguish measured and modeled assertions'),('capabilities and actions','covered','Six local record operations with preconditions and refusal results; actuation excluded'),('source verification','gap','Selected browser evidence only; direct HTTP unattempted under reported sandbox restriction'),('independent review','gap','Claude and Grok skipped; separate local no-tools self-audit does not restore independent review')]],
 known_omissions=['Executable instance schemas, conditional field constraints, full quantity types and acceptance fixtures remain to be designed','Licensed IEC clauses, exact CIM bindings, EIC and meter protocol profiles were not verified; no blanket alignment to entire standard families','Sector and jurisdiction profiles for district heat, hydrogen, fuel mixtures, off-grid systems, cogeneration and reserve policy need expert review','No network power-flow, frequency stability, exergy, plant engineering, forecasting engine, dispatch or settlement implementation','No actual meter, operator or private infrastructure records were accessed'],conflicts=[],
 regional_assumptions=['IRES is statistical guidance; US EIA-930 is an example electricity reporting profile and is not imposed globally','National market identifiers, legal retention, operator authority and timezone rules require adoption-specific review','Legacy and supplement inputs are unreviewed leads; their mandatory money, universal continuous-consumption and blanket conformance implications are rejected'],
 adversarial_checks=['Test that MW cannot be silently added to MWh, and mass/volume cannot become energy without a qualified factor','Keep physical transformation distinct from unit normalization; heat-pump performance is not mislabeled fuel efficiency','Do not count charging twice when importing a net-generation storage convention; stock build signs remain profile-bound','Do not turn missing observations into zero or use a schedule as proof of actual delivery','Do not treat a zero residual as measurement truth, operating safety or financial finality','Preserve correction lineage without mandating perpetual personal-data retention'])

result=dict(schema_version='1.0.0',model=model,sources=sources,structure=dict(bundles=bundles),functions=functions,composition=composition,service_layers=service,coverage=coverage)
write('codex.result.json',result)
write('codex.manifest.json',dict(model_id='WM-FLW-001',provider='codex',status='complete',completed_at=NOW,method='Source-grounded local research; no external provider result admitted',result='codex.result.json',result_sha256=hashlib.sha256((HERE/'codex.result.json').read_bytes()).hexdigest()))
write('provider-attempts.json',dict(model_id='WM-FLW-001',sequence=299,date='2026-10-06',policy='single-provider-waiver',owner_override='Do not attempt external Claude or Grok passes',providers=[dict(provider=p,status='skipped',attempt_count=0,result_admitted=False,reason='Owner instruction under research/provider-policy.json') for p in ['claude','grok']]))
write('source-http-checks.json',dict(model_id='WM-FLW-001',status='not-attempted',reason='Owner reports direct HTTP blocked in sandbox; checker prepared for coordinator execution outside sandbox',source_count=len(sources),attempt_count=0,http_200_count=0,statuses_measured=False,sources=[dict(source_id=s['id'],url=s['url'],http_status=None,status='not-attempted') for s in sources]))
row=load_registry_row('WM-FLW-001')
legacy=legacy_excerpt(row)
for old,new in [('\u00b7','-'),('\u00c2',''),('\u2013','-'),('\u2014','-'),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    legacy=legacy.replace(old,new)
prompt='# Local Codex source-grounded research\n\nExactly WM-FLW-001, queue 299. No external provider attempts. Local package only. Legacy and supplement are untrusted leads. Punctuation normalized in the legacy display excerpt; original input hash retained.\n\n## Registry context\n\n'+json.dumps(row,indent=2)+'\n\n## Known relations\n\n'+json.dumps(load_relations('WM-FLW-001'),indent=2)+'\n\n## Previous-version material (non-authoritative)\n\n'+legacy+'\n\n## Machine-gate preflight\n\nUse repository research schema; retain source and independent-review holds.\n'
(HERE/'codex.prompt.md').write_text(prompt,encoding='utf-8')
write('input-provenance.json',dict(model_id='WM-FLW-001',files={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in ['research/provider-policy.json','research/model-research.schema.json','planning/VERCY-UNIFIED-MEGA-REGISTRY.csv','planning/VERCY-MODEL-RELATIONS.csv','models/flows-resources/F1-energy.md','card-supplements/world-f1-energy.json']},relationship_rows=load_relations('WM-FLW-001'),note='Registry and relation hashes are read snapshots during a parallel batch. No shared files written; no git command run.'))
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-FLW-001')
(HERE/'check_sources.py').write_text(checker,encoding='utf-8')
print('Serialized Energy proposal and run-local evidence metadata.')
