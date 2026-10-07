"""Serialize authored research for WM-CIV-007. No external provider calls."""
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
def refs(*ns):
    return [f'SRC-{n:03d}' for n in ns]

source_defs = [
 ('NewsML-G2 Guidelines', 'International Press Telecommunications Council', 'https://www.iptc.org/std/NewsML-G2/guidelines/', '2.35; revised 2025-10-13, displayed on reviewed page', 'standard', 'Sections 6, 21 and 24: item identity, scoped rights, status, embargo, geography and correction signals. Alignment only; canceled content deletion must not be replaced by an indefinite archive rule.'),
 ('ninjs User Guide', 'International Press Telecommunications Council', 'https://www.iptc.org/std/ninjs/userguide/', 'Guide revised 2025-11-05, covering 3.2, 2.3 and 1.7', 'schema', 'Sections 3, 5, 6 and 9: full/partial representations, metadata, renditions, associations and version-specific validation. Guide reviewed; schema execution and current-version verification pending.'),
 ('NewsArticle', 'Schema.org community', 'https://schema.org/NewsArticle', 'Mutable vocabulary page accessed 2026-10-07; release pin unresolved', 'schema', 'News article scope includes reporting and background context. Dateline/locationCreated differ from contentLocation. Headline, authorship, articleBody, dates and correction support conceptual web alignment.'),
 ('Global Charter of Ethics for Journalists', 'International Federation of Journalists', 'https://www.ifj.org/who/rules-and-policy/global-charter-of-ethics-for-journalists', 'Adopted 2019-06-12', 'first-party-doc', 'Articles 1-8 and 14 support traceability, verification, corrections, confidential sources, privacy and clear embargo commitments. An ethical reference, not a universal statute.'),
 ('PROV-O: The PROV Ontology', 'World Wide Web Consortium', 'https://www.w3.org/TR/2013/REC-prov-o-20130430/', 'Recommendation 2013-04-30', 'ontology', 'Entities, activities, attribution, derivation and revision relations support item-specific provenance links. Such links do not certify truth.'),
 ('Date and Time on the Internet: Timestamps', 'Internet Engineering Task Force', 'https://www.rfc-editor.org/rfc/rfc3339', 'RFC 3339, July 2002, section 5.6', 'standard', 'Seconds and offset syntax for known instants. Precision and unknown event dates require separate representation, not invented midnight timestamps.'),
 ('ODRL Information Model 2.2', 'World Wide Web Consortium', 'https://www.w3.org/TR/2018/REC-odrl-model-20180215/', 'Recommendation 2018-02-15', 'standard', 'Asset, party, permission, prohibition, duty and constraint concepts support scoped usage-policy references. Policy description is separate from evaluation and enforcement.'),
 ('SKOS Simple Knowledge Organization System Reference', 'World Wide Web Consortium', 'https://www.w3.org/TR/2009/REC-skos-reference-20090818/', 'Recommendation 2009-08-18', 'ontology', 'Concept schemes, labels and mapping relations support topic identifiers with qualified mapping strength; similar labels do not establish item identity.'),
]
sources = [dict(id=f'SRC-{i:03d}',title=s[0],organization=s[1],url=s[2],version_or_date=s[3],source_type=s[4],primary_source=True,authority_tier=1,accessed_at=NOW,relevance=s[5]) for i,s in enumerate(source_defs,1)]

model = dict(registry_id='vr.wm-civ-007',model_id='WM-CIV-007',name='News Item',entry_kind='entity',
 purpose='Describe one identifiable editorial news unit, its representations, attributed claims, corrections and publication evidence.',
 scope_statement='One persistent editorial unit of reporting or explanatory news context, including drafts and withdrawn items. It may be text, audio, video or composite. Versions and renditions are distinguished from the unit and from independently edited derivatives. This is a proposed information model, not a newsroom workflow engine or a truth certification system.',
 in_scope=['Item identity, editorial classification, language, content arrangement and party-role references','Qualified subject, time, place, source and claim assertions','Version, publication, correction and withdrawal records; item-specific rights and access bindings'],
 out_of_scope=['Reported events, people, organizations, media assets and publication activities as independently mastered subjects','Newsroom assignment planning, distribution execution, analytics platforms and general rights evaluation','Pure advertising or opinion without a reporting component; social posts and press releases are not automatically admitted as news','Legal adjudication, automated truth verdicts and operational instructions for dangerous subjects'],
 boundary_notes=[
  dict(neighbor='WM-ACT-015 Occurrence / Event',distinction='A story can reference multiple events or background topics, or none with a resolved event identifier. Reporting does not create or verify the event.',source_refs=refs(1,3)),
  dict(neighbor='WM-ACT-044 Content Publication',distinction='Keep references and observed channel outcomes here; the publication activity owns release execution, retries and external side effects.',source_refs=refs(1,5)),
  dict(neighbor='WM-MED-002 Media Asset / Rendition',distinction='Carry role, locator and version bindings for embedded assets. Encoding, media transformation and asset lifecycle remain externally mastered.',source_refs=refs(1,2)),
  dict(neighbor='Party, evidence and rights masters',distinction='Byline, editorial responsibility, custodian and rightsholder are separate roles. Local evidence links and policy bindings do not own party identity, contract validity or enforcement.',source_refs=refs(4,5,7)),
  dict(neighbor='News package, ongoing coverage and commentary',distinction='A package is a grouping, not automatically one news item. An ongoing item may link updates; separately edited derivatives get separate identity. Mixed commentary needs explicit labels and a profile decision.',source_refs=refs(1,2,3,4))])

bundles=[]
def bundle(identifier,name,description,ns):
    b=dict(id=identifier,name=name,description=description,rationale='Keep '+description[0].lower()+description[1:]+' This grouping is an authored model proposal supported by the cited concepts.',source_refs=refs(*ns),layers=[])
    bundles.append(b)
    return b
def finding(b,key,name,description,ns,questions,artifact):
    sr=refs(*ns)
    # Each answer group is a candidate record, not an executable nested schema.
    qs=[]; data=[]
    for i,(kind,text,field,shape) in enumerate(questions,1):
        eid=key+'-'+field
        qs.append(dict(id=key+f'-q{i:02d}',text=text,kind=kind,answer_data=[eid+': '+shape]))
        data.append(dict(id=eid,name=field.replace('-',' ').capitalize(),description=shape,value_kind='object',cardinality='0..1',required=False,source_refs=sr))
    f=dict(id=key+'-finding',name=name,description=description,source_refs=sr,questions=qs,data_elements=data,
      artifacts=[dict(id=key+'-record',name=artifact,description='Versioned evidence record for '+name.lower()+'. Payload access and retention are governed separately from item metadata.',media_or_form=['Structured record','Human-readable view'],serial=True,identity_strategy='Authoritative master-system record ID first; otherwise governed IRI, otherwise Dimension UUID or ULID. Bind item and item version; use a distinct record revision, never a date as identity.',source_refs=sr)],inline_only_rationale=None)
    b['layers'].append(dict(id=key+'-layer',name=name,description=description,source_refs=sr,findings=[f]))

b=bundle('item-identity','Identity and accountability','Stable editorial identity and accountable role bindings.',[1,2,5])
finding(b,'identity','Item and version identity','Separate stable item identity, version identity and distribution locators; resemblance cannot justify merging.',[1,2,5],[
 ('identity','Which master identifier and namespace identify this editorial unit?','master','Master ID, assigning authority, namespace and unresolved identity state'),
 ('lifecycle','Which immutable version is described and what earlier version does it supersede?','version','Version token, predecessor reference, authority and revision order evidence'),
 ('relationship','Is a matching copy the same item, a rendition or an independently edited derivative?','matching','Candidate ID, relation type, comparison basis, confidence and disputed mapping'),
 ('constraint','How are reused URLs, missing identifiers and conflicting upstream version orders handled?','exceptions','Quarantine decision, alias interval, local surrogate and reconciliation evidence')], 'Identity reconciliation record')
finding(b,'accountability','Editorial responsibility','Record role-specific attribution without inferring ownership or editorial approval from a byline.',[3,5,7],[
 ('ownership','Who is the designated item steward and which master system maintains the record?','steward','Role reference, mandate scope, master reference and effective interval'),
 ('provenance','Who is credited for reporting, editing, translation and automated assistance?','credits','Party references, contribution roles, credited text, version and disclosure state'),
 ('authority','Which editor approved this version and what evidence establishes that authority?','approval','Approver role, decision reference, scope, time and pending or refused state'),
 ('exception','How are anonymous authors, disputed attribution and rights claims represented separately?','disputes','Public credit, protected party reference, dispute status and rightsholder assertion')], 'Editorial accountability record')

b=bundle('editorial-content','Editorial form and composition','Item-specific meaning, labels and content arrangement.',[1,2,3,8])
finding(b,'classification','Genre and topic assertions','A topic or genre is a qualified classification, not proof of truth or a universal boundary decision.',[3,4,8],[
 ('classification','Which profile admits this item as reporting or explanatory news context?','profile','Profile ID, admission rationale, genre labels and uncertain classification'),
 ('classification','Which topics are assigned and from which vocabulary versions?','topics','Concept IRIs, scheme/version, labels, assigning actor and confidence'),
 ('quality','Which portions are analysis, commentary, sponsored material or unverified reporting?','labels','Version-bound segment anchors, disclosed labels, rationale and review state'),
 ('interoperability','How are ambiguous topic mappings distinguished from exact concept matches?','mappings','Source and target concept IDs, mapping strength, reviewer and unresolved differences')], 'Editorial classification record')
finding(b,'representation','Content and rendition bindings','Represent headlines, summaries, bodies and linked media by role and language; a partial view cannot erase omitted material.',[2,3],[
 ('composition','Which headline, summary and body components belong to this version?','components','Component IDs, ordered roles, language, locator and required/optional profile rule'),
 ('relationship','Which associated media renditions are selected and what are their editorial roles?','assets','External asset/version reference, caption, credit, role and locator'),
 ('validation','Is this a full item representation or a partial view with deliberately omitted fields?','completeness','Full/partial marker, supplied field set, omission reasons and source representation'),
 ('access','Which language variants and accessible alternatives are available to this audience?','alternatives','Language variant references, transcript/caption links, access scope and unresolved alternatives')], 'Content arrangement record')

b=bundle('reporting-evidence','Reporting evidence','Attributed assertions and the evidence used to assess them.',[4,5])
finding(b,'claims','Claim traceability','Link a claim to a stable version and evidence anchors; a cited source or digest does not establish factual truth.',[4,5],[
 ('evidence','Which material claims are attributed to which accessible or protected evidence?','claims','Claim IDs, version/segment anchors, source references, attribution and unknown support'),
 ('provenance','Is each statement a quotation, paraphrase, observation or inference?','origins','Statement form, original locator, speaker/source reference and transformation record'),
 ('quality','What corroboration, contradiction or uncertainty has the reviewer recorded?','assessment','Claim ID, reviewer, checked evidence, assessment time, uncertainty and contrary evidence'),
 ('exception','How is a claim revised when its source is unavailable or disputes the attribution?','challenge','Dispute reference, affected claims, review status and proposed correction linkage')], 'Claim evidence index')
finding(b,'source-protection','Source handling','Public attribution and confidential source identity need distinct projections and controlled evidence references.',[4,5],[
 ('provenance','What acquisition method and permitted use apply to the underlying source material?','acquisition','Evidence reference, origin, acquisition time, permitted-use assertion and reviewer'),
 ('privacy','Which source identity or contact details must remain protected?','protection','Protected reference, confidentiality commitment, authorized role and public alias'),
 ('quality','Were multiple reports derived from the same upstream source?','independence','Derivation links, common-source warning, assessment scope and uncertainty'),
 ('access','What public explanation of the reporting method can be disclosed safely?','explanation','Approved methods summary, redactions, reviewer and version binding')], 'Restricted sourcing record')

b=bundle('reported-context','Reported context','Qualified place, subject and time assertions.',[1,3,6])
finding(b,'subjects','Subjects and geography','Distinguish the subject of reporting, the place of content creation and places merely mentioned.',[1,3],[
 ('relationship','Which people, organizations, events or background subjects does this item concern?','subjects','External references, mention anchors, subject roles, unresolved names and confidence'),
 ('spatial','What does the dateline say and which place of filing or creation does it denote?','dateline','Original text, parsed place reference, interpretation evidence and ambiguity'),
 ('spatial','Which places are reported event locations or other content locations?','locations','Location references, semantic roles, source assertions and uncertainty'),
 ('privacy','Does a precise location create a disclosure risk requiring a coarser public view?','precision','Protected precision, approved public granularity, review basis and scope')], 'Subject and location assertion record')
finding(b,'time','Time and temporal precision','Keep occurrence, creation, publication, modification and ingestion times distinct; unknown precision stays explicit.',[2,3,6],[
 ('temporal','What occurrence time is asserted and with what precision or uncertainty?','occurrence','External event reference, reported interval/date/instant, timezone basis and uncertainty'),
 ('temporal','When were the item and this version created, first published and modified?','editorial-times','Named time roles, source evidence, RFC 3339 instants where known and unknowns'),
 ('provenance','When did the system observe or ingest the time assertions?','observation','Observation and ingestion timestamps, observer and upstream revision reference'),
 ('constraint','How are missing offsets, date-only values and contradictory timestamps preserved?','normalization','Original value, precision, normalization rule, unresolved conflict and no invented instant')], 'Temporal assertion record')

b=bundle('editorial-lifecycle','Release and correction history','Version-specific editorial decisions and observed public availability.',[1,3,5])
finding(b,'publication','Publication state evidence','Local editorial readiness, provider status, embargo and observed publication are separate dimensions.',[1,2,5],[
 ('state','What local workflow state and upstream publication status apply to this version?','state','Separate vocabularies, authority, effective version and mapping exceptions'),
 ('constraint','Which embargo or release conditions remain in force?','embargo','Time or permission condition, policy reference, scope, authority and unresolved conditions'),
 ('event','Which publication activity and channel observation demonstrate actual release?','release','External activity ID, item version, channel/edition locator, observed time and evidence'),
 ('exception','What happens when a newer withdrawal signal arrives before an older usable copy?','ordering','Provider order evidence, highest accepted revision, suppressed stale copy and review result')], 'Publication evidence record')
finding(b,'correction','Corrections and withdrawal','Preserve the meaning of changes without promising permanent retention of harmful or canceled content.',[1,3,4,5],[
 ('lifecycle','Is the change an update, correction, clarification, withdrawal or retraction?','change','Controlled change type, old/new version references, affected claims and stated reason'),
 ('authority','Who approved the corrective action and what public notice accompanies it?','notice','Decision reference, approved notice, correction link, scope and effective time'),
 ('process','Which downstream publications have acknowledged the corrective notice?','propagation','Destination references, sent/acknowledged/unknown observations and unresolved follow-up'),
 ('retention','What payload removal, restricted retention or minimal tombstone is required for canceled material?','disposition','Applicable provider/profile rule, deletion scope, legal conflict escalation, execution receipt and non-content tombstone')], 'Correction and disposition record')

b=bundle('item-governance','Rights and protective review','Item-specific use constraints and audience-sensitive disclosure.',[4,7])
finding(b,'rights','Usage-policy bindings','Record rights assertions at the item or component scope; no policy reference grants authority by itself.',[2,7],[
 ('ownership','Which rightsholder assertion applies to each item component?','rightsholders','Party reference, affected component/version, evidence and disputed or unknown claim'),
 ('requirement','Which uses, territories, audiences and time windows are covered by the cited terms?','terms','Policy reference/version, target, action, party scope, constraints and unresolved permission'),
 ('constraint','Which attribution or other duties must be satisfied for the proposed reuse?','duties','Duty references, evidence of fulfillment, reviewer and unmet obligations'),
 ('exception','What decision is recorded when terms conflict or no usable licence is known?','conflict','Conflict references, external rights reviewer, pending/refused outcome and no inferred grant')], 'Usage-policy binding record')
finding(b,'protective-review','Disclosure and harm review','Capture human review of sensitive disclosure without encoding a universal legal exemption.',[4,7],[
 ('security','Which item components or source details require restricted handling?','classification','Sensitivity labels, protected references, audiences and applicable policy'),
 ('decision','What accountable review addresses allegations, vulnerable subjects or manipulated material?','review','Reviewer role, harm and public-interest assessment references, unresolved issues and decision'),
 ('access','What redacted or limited view is approved for this recipient and purpose?','view','Recipient scope, purpose, included fields, redaction decisions and approval validity'),
 ('retention','Which schedule or hold governs private reporting material and its disposal?','retention','Policy/schedule reference, scope, review date, hold status and disposition authority')], 'Protective review record')

b=bundle('exchange-assurance','Exchange and record assurance','Traceable delivery observations and explicit limits of format mappings.',[1,2,3,5])
finding(b,'distribution','Syndication and edition references','A receiving edition may have independent editorial identity; dispatch does not prove delivery or publication.',[1,3,5],[
 ('relationship','Which upstream items and downstream adaptations are linked to this unit?','derivatives','Item/version references, translation or adaptation relation and responsible authority'),
 ('event','Which delivery, receipt and publication observations exist for each destination?','observations','External transaction references, distinct observation types, times and unknown outcomes'),
 ('composition','Which print edition, channel or collection contains the published instance?','placements','Edition/collection reference, page/section/locator, version and observation evidence'),
 ('measurement','What does any reported reach or delivery count measure and which system produced it?','metrics','External metric reference, unit, population, time window, method and uncertainty; no owned analytics engine')], 'Distribution observation record')
finding(b,'exchange','Projection and validation evidence','Format profiles must preserve semantics and report losses; research validation does not certify instance conformance.',[1,2,3,8],[
 ('interoperability','Which exact exchange schema and local profile govern this projection?','binding','Standard, version, schema/profile URI, field mapping and validator reference'),
 ('validation','Which identity, source-reference, status and required-field checks passed or failed?','checks','Input digest, profile version, check results, unresolved references and reviewer'),
 ('exception','Which semantics are lost or changed when mapping between exchange formats?','losses','Field paths, full/partial distinction, status defaults, unsupported values and blocking loss'),
 ('provenance','Can a recipient trace the export to its input revision without disclosing restricted evidence?','trace','Input/output digests with scope, transformation reference, export view and permitted provenance')], 'Projection assurance record')

function_defs=[
 ('register-item','Register an item reference','Master identity and supplied version','Identity mapping or quarantined conflict','Master authority is resolved; no inferred merge','Adds a local version-bound identity mapping', [1,2,5]),
 ('record-attribution','Record an attributed claim','Version anchor, source reference and assessment','Claim link or unresolved-evidence result','Actor may view the source; quotation and inference are distinguished','Records support and contradiction without declaring truth',[4,5]),
 ('bind-representation','Bind a content representation','Component roles, completeness marker and asset references','Arrangement record or missing-binding report','Rights and view scope are resolved; partial data cannot delete omitted fields','Records local component links; does not transform media',[2,3]),
 ('record-release','Record release evidence','Approved version, external publication activity and channel observation','Release record or uncertain-availability result','Authoritative status and embargo evidence are checked; observation has a source','Records observed availability; performs no external release',[1,5,6]),
 ('record-correction','Record a correction decision','Authorized decision, old/new versions and affected claim anchors','Correction record or refusal with reason','Reviewer authority and version order are established; canceled status cannot be silently reversed','Links notices and downstream observations; does not retract remote copies',[1,3,4]),
 ('prepare-view','Prepare a scoped local view','Recipient, purpose, approved redactions and policy bindings','Limited projection or denied/pending result','External access/rights decision is valid for the exact version and purpose','Creates a local projection without protected source identities or external transmission',[4,7]),
 ('validate-projection','Validate a proposed projection','Pinned mapping, schema, local profile and item revision','Validation/loss report or missing-profile result','Exact bindings and authorized input view are available','Records checks; no conformance is claimed for unimplemented mappings',[1,2,3,8]),
]
functions=[dict(id=i,name=n,description='Proposed local operation, not implemented. '+e+'.',inputs=[inp,'Expected current revision and authorized actor'],outputs=[out],preconditions=[pre,'Refuse stale revision, unresolved authority or prohibited disclosure'],effects=[e,'Preserve operation evidence under scoped retention; no external side effects'],source_refs=refs(*ns)) for i,n,inp,out,pre,e,ns in function_defs]
composition=[dict(target=t,relation=r,purpose=p,required=False,source_refs=refs(*ns)) for t,r,p,ns in [
 ('WM-ACT-015','REFERENCE','Proposed optional subject binding to an occurrence/event; keep event truth and lifecycle external.',[1,3]),
 ('WM-ACT-044','REFERENCE','Proposed publication activity binding; record results without executing release.',[1,5]),
 ('WM-MED-002','REFERENCE','Proposed media asset/rendition binding; keep media masters and transformations external.',[1,2]),
 ('IPTC NewsML-G2 2.35','ALIGN','Conceptual item, version, status and correction alignment; operational mapping and deletion profile unresolved.',[1]),
 ('IPTC ninjs 3.2','ALIGN','Conceptual exchange projection; full/partial handling and schema conformance need fixtures.',[2]),
 ('Schema.org NewsArticle','ALIGN','Conceptual web projection for article-like items; not all multimedia units fit this narrower type.',[3]),
 ('W3C PROV-O','ALIGN','Qualified provenance and derivation links, not a factual verification or generic audit engine.',[5]),
 ('W3C ODRL 2.2','ALIGN','External scoped usage-policy binding; evaluation and enforcement remain external.',[7]),
 ('W3C SKOS','ALIGN','Versioned topic concept mappings with explicit relation strength.',[8]),
]]

service=dict(
 dimension=dict(owner_package_requirements=['Name the owner designated by the adopting Dimension, item steward and editorial approval roles without commercial owner defaults','Declare the master identity namespace, record storage binding and independently maintained party/asset/publication references','Pin editorial, rights, privacy, correction, retention and exchange profiles with unresolved applicability states'],namespace_guidance='Use owner-governed namespaces and stable lower-kebab-case local identifiers. Model identity, item ID, version token, artifact ID and URL are distinct.',registry_links=['vr.wm-civ-007','WM-ACT-015','WM-ACT-044','WM-MED-002']),
 canon_and_patch=dict(canonicalization_rules=['Retain source assertions and uncertainty; a canonical local view is not a canonical truth claim','Use explicit status and completeness values. Do not apply exchange-format defaults to unknown untyped input','Headlines, dates, URL equality, source citations and digests cannot alone deduplicate editorial units'],patch_rules=['Require expected revision, authority, reason and affected component/claim anchors','An absent field in a partial representation does not mean deletion; explicit deletion instructions require authority','Corrections append supersession and notice links; restrict or remove harmful payload according to the applicable policy'],compatibility_rules=['Pin profile and vocabulary versions; report semantic losses and unknown fields','Breaking boundary or status changes require a new profile version and reviewed migration','A canceled NewsML-G2 item is not reactivated under the same identity. Conflicts between provider deletion requirements and lawful retention require qualified resolution; no conformance claim until resolved']),
 artifact_rules=dict(identity_priority=['Authoritative master-system identifier qualified by its namespace','Governed global identifier or IRI','UUID or ULID assigned by the adopting Dimension'],timestamp_rule='Known instants use RFC 3339 with seconds and explicit offset or Z. Distinguish occurrence, creation, version, publication, observation and ingestion times. Preserve date-only, approximate and unknown values without fabricated precision.',serial_naming_rule='Use item ID, artifact role and stable revision token; a date can be descriptive metadata but never the sole identifier.',integrity_rule='Record digest algorithm and covered bytes or canonicalization profile; preserve provenance and permitted-access scope. A matching digest proves neither authorship nor truth.'),
 policies=['Source standards inform an authored proposal; schema validation is not editorial, legal or exchange conformance certification','Preserve attribution, corrections and label distinctions; urgency never substitutes for evidence review','Default to protected handling of unpublished content, internal notes and confidential sources. Confirm recipient rights before projections','Treat dangerous subjects at policy level; no operational instructions are part of this model','Record applicable legal and ethical profiles; no universal privacy exception, licence grant or retention period is asserted'],
 crud=dict(read=['Resolve item version, policy bindings, access scope and correction status before presenting a view','Show uncertainty and public corrective notices; omit confidential evidence and internal notes'],create=['Allocate or resolve master identity and require authority, provenance and profile','Accept incomplete drafts with explicit unknowns; separate external masters from local references'],update=['Check expected revision and authorized editor; add a revision and justified change links','Record withdrawal/cancellation signals promptly and block stale-copy promotion in local views'],delete=['The adopting Dimension retention policy and master storage service own deletion execution, backups and legal holds','For canceled NewsML-G2 content, resolve the provider requirement to remove all versions including archives against any applicable retention duty; quarantine conflicts and make no conformance claim','Retain only permitted minimal non-content tombstones and correction links. Erase protected payload when authorized; revision history is not indefinite retention permission']),
 roles=[dict(name=n,responsibilities=rs) for n,rs in [
 ('Dimension owner',['Appoint stewards and approve applicable policies and boundaries']),('Item steward',['Maintain identity bindings, version consistency and controlled record continuity']),('Editorial reviewer',['Assess attribution, corrections, labels and release authority']),('Source custodian',['Protect confidential evidence and manage scoped access']),('Rights and privacy reviewer',['Resolve usage constraints, sensitive disclosure and retention conflicts']),('Projection maintainer',['Pin mappings and report validation failures and semantic losses'])]],
 access=dict(default_rule='Deny access unless actor, purpose, recipient and exact version are authorized; public release never implies access to source identities or internal notes.',scopes=['bundle','layer','finding','artifact'],exceptions=['An explicitly approved public view may expose selected item metadata and content within its usage terms','Emergency or legally compelled access requires a recorded applicable basis and qualified review; no automatic override'],audit_requirements=['Record actor, purpose, affected version, decision reference and result in an external audit service','Log protected-source access without copying secrets into broad logs; apply retention and minimization to audit payload']),
 agents_bootstrap=dict(filename='AGENTS.md',required_fields=['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL'],read_order=['AGENTS.md and adopting Dimension authority/access policy','spec.yaml, source limitations and publication holds','Pinned editorial/rights/exchange profile and authorized item version']))

checklist=[('identity','covered','Item, version, alias and artifact identities are separate.'),('lifecycle','covered','Draft, release, update, correction and withdrawal assertions are scoped.'),('relationships','covered','Optional neighbors and external master boundaries are explicit.'),('temporal','covered','Occurrence, editorial and observation times retain precision.'),('provenance','covered','Attribution, source protection, derivation and evidence links.'),('ownership','covered','Owner designated by adopting Dimension; role-specific credit and rights.'),('validation','gap','Research gate exists; nested instance schemas and operational fixtures remain unimplemented.'),('access','covered','Recipient/purpose/version views and confidential evidence separation.'),('retention and deletion','covered','Profile-driven payload disposition with cancellation conflicts escalated.'),('interoperability','gap','Conceptual mappings only; schema pins, field losses and status defaults require tests.'),('direct properties','covered','Language, headline, genre, topics, states and dates are nonphysical properties; physical measurements are inapplicable to the editorial unit.'),('recognition and observation','covered','Identity evidence and labels distinguish articles, press releases, advertisements, packages and derivatives.'),('capabilities and hazards','covered','Seven proposed local operations with refusal conditions; misinformation, stale corrections and private-source disclosure are hazards.'),('context and evidence','covered','Claims are attributed assertions with contrary evidence and unresolved applicability retained.')]
coverage=dict(claim='Source-grounded proposed structure for one editorial news unit. Selected primary references support a reviewable draft; source verification, operational profiles and independent review remain open.',confidence='medium',checklist=[dict(dimension=d,status=s,notes=n) for d,s,n in checklist],known_omissions=['Independent external review is absent under the provider waiver','Direct HTTP checks were not attempted under the owner-reported sandbox restriction; response statuses and body hashes are unmeasured','Mutable source versions, exact exchange schemas and adoption-specific legal/ethical applicability need verification','Nested instance schemas, pinned neighbor specifications, executable mappings, access enforcement and acceptance fixtures are not implemented','Live-blog segmentation, broadcast-specific editorial profiles, automated-content disclosure and regional journalism exceptions require further research'],conflicts=[],regional_assumptions=['IFJ is an ethical reference, not binding universal law; no jurisdiction-specific journalism exemption is claimed','English research does not impose an English-only instance model; translations require attribution and local profiles'],adversarial_checks=['Do not infer fact truth from source identity, provenance, a digest or a publication label','Do not infer event location from a dateline or actual publication from usable status','Do not apply a partial representation as a destructive full replacement','Do not restore canceled material through a stale version or assert permanent archives are universally permitted','Do not equate an item master, byline, source, publisher, custodian and rightsholder'])
result=dict(schema_version='1.0.0',model=model,sources=sources,structure=dict(bundles=bundles),functions=functions,composition=composition,service_layers=service,coverage=coverage)
write('codex.result.json',result)
write('codex.manifest.json',dict(model_id='WM-CIV-007',provider='codex',status='complete',completed_at=NOW,method='Local source-grounded authored research; no external provider pass',result='codex.result.json',independent_external_review=False))
write('provider-attempts.json',dict(model_id='WM-CIV-007',sequence=373,provider_mode='single-provider-waiver',policy='research/provider-policy.json',recorded_at=NOW,providers=[dict(provider=p,status='skipped',attempt_count=0,result_admitted=False,reason='Explicit owner override: no Claude or Grok passes; existing single-provider waiver') for p in ['claude','grok']]))
row=load_registry_row('WM-CIV-007'); relations=load_relations('WM-CIV-007')
write('boundary-context.json',dict(registry=row,relations=relations,legacy=legacy_excerpt(row),supplement=dict(path='card-supplements/wm-civ-007-news-item.json',trust='Unreviewed lead only',sha256=hashlib.sha256((ROOT/'card-supplements/wm-civ-007-news-item.json').read_bytes()).hexdigest())))
(HERE/'codex.prompt.md').write_text('# Frozen local research contract\n\nExactly WM-CIV-007, sequence 373. Owner overrides shared writes, provider attempts, Git and deployment.\n\n## Registry context\n\n'+json.dumps(row,indent=2)+'\n\n## Known relations\n\n'+json.dumps(relations,indent=2)+'\n\n## Previous-version material (non-authoritative)\n\n'+legacy_excerpt(row)+'\n\n## Machine-gate preflight\n\nApply research/model-research.schema.json; preserve provider, source, applicability and conformance holds.\n',encoding='utf-8')
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-CIV-007')
(HERE/'check_sources.py').write_text(checker,encoding='utf-8')
write('source-http-checks.json',dict(model_id='WM-CIV-007',status='not-attempted',reason='Owner reports direct HTTP blocked in sandbox; coordinator must run check_sources.py outside it',attempt_count=0,source_count=len(sources),http_200_count=0,measured_response_count=0,sources=[dict(source_id=s['id'],url=s['url'],http_status=None,status='not-attempted') for s in sources]))
print('Serialized WM-CIV-007 only: 7 bundles, 14 layers/findings, 56 questions, 14 artifacts, 7 functions, 8 sources.')
