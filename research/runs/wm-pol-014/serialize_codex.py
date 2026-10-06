"""Serialize the locally researched proposal. Writes only this model run."""
import csv
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def write(name, data):
    (HERE/name).write_text(json.dumps(data, ensure_ascii=True, indent=2)+"\n", encoding="utf-8")

def refs(*numbers):
    return [f"SRC-{n:03d}" for n in numbers]

sources = []
def source(n, title, org, url, version, kind, relevance):
    sources.append(dict(id=f"SRC-{n:03d}", title=title, organization=org, url=url,
        version_or_date=version, source_type=kind, primary_source=True,
        authority_tier=1, accessed_at=NOW, relevance=relevance))

source(1, "ODRL Information Model 2.2", "World Wide Web Consortium",
    "https://www.w3.org/TR/2018/REC-odrl-model-20180215/", "Recommendation, 2018-02-15", "standard",
    "Sections 2.1-2.6 and 3 support parties, assets, actions, constraints and profile-qualified expression. Conceptual alignment only; no assertion of legal validity or ODRL conformance.")
source(2, "Voluntary Guidelines on the Responsible Governance of Tenure of Land, Fisheries and Forests in the Context of National Food Security", "Food and Agriculture Organization of the United Nations",
    "https://www.fao.org/4/i2801e/i2801e.pdf", "2012, endorsed 2012-05-11", "public-authority",
    "Sections 3.1, 9, 11, 17 and 21: unrecorded and collective tenure, transactions, records and disputes. Voluntary sector guidance, not universal property law.")
source(3, "Convention on the Rights of Persons with Disabilities, Article 12", "United Nations",
    "https://www.un.org/development/desa/disabilities/convention-on-the-rights-of-persons-with-disabilities/article-12-equal-recognition-before-the-law.html", "Convention adopted 2006-12-13; selected official indexed excerpts accessed 2026-10-06", "legislation",
    "Legal capacity, support and safeguards, including will and preferences. Full browser fetch failed; selected official excerpts only, with treaty applicability and domestic implementation unverified.")
source(4, "General comment No. 1 (Article 12: Equal recognition before the law)", "Office of the United Nations High Commissioner for Human Rights",
    "https://ukraine.ohchr.org/en/general-comment-no-1-article-12-equal-recognition-law-EN", "Official overview dated 2021-06-24; describes General Comment No. 1 (2014)", "public-authority",
    "Official overview supports the shift from substitute to supported decision-making. Only the overview was reviewed; no full commentary or country-specific compliance claim.")
source(5, "Guide to Attribute Based Access Control (ABAC) Definition and Considerations", "National Institute of Standards and Technology",
    "https://csrc.nist.gov/pubs/sp/800/162/upd2/final", "SP 800-162, January 2014; update 2019-08-02", "standard",
    "Official abstract distinguishes attributes and policy evaluation for logical access. Supports an enforcement boundary, not a legal entitlement decision or a full ABAC implementation.")
source(6, "PROV-O: The PROV Ontology", "World Wide Web Consortium",
    "https://www.w3.org/TR/2013/REC-prov-o-20130430/", "Recommendation, 2013-04-30", "ontology",
    "Entity attribution, derivation, revision, invalidation and qualified delegation support evidence links. Provenance relations do not certify truth, legal authority or ownership.")
source(7, "Regulation (EU) 2016/679 (General Data Protection Regulation)", "European Parliament and Council of the European Union",
    "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32016R0679", "2016-04-27 act; selected official indexed text only, current consolidation unverified", "legislation",
    "Article 5 storage limitation supports qualified retention questions. Full browser retrieval returned a challenge; no complete current-text review or automatic erasure entitlement is claimed.")
source(8, "Universal Declaration of Human Rights", "United Nations",
    "https://www.un.org/en/about-us/universal-declaration-of-human-rights", "1948-12-10, resolution 217 A (III); selected official indexed excerpts", "public-authority",
    "Articles 2, 17 and 22 motivate non-discrimination, property and social-security context. Declaration-level reference, not a directly executable grant; full browser fetch was forbidden.")
source(9, "Social Protection Floors Recommendation, 2012 (No. 202)", "International Labour Organization",
    "https://normlex.ilo.org/dyn/nrmlx_en/f?p=NORMLEXPUB%3A12100%3A0%3A%3ANO%3A%3AP12100_ILO_CODE%3AR202", "Adopted 2012-06-14", "public-authority",
    "Official indexed paragraphs 2, 3 and 7 support nationally defined guarantees, conditions, levels and complaint routes. Direct browser open had a redirect loop. Recommendation, not an award or a universal benefit calculator.")

model = dict(registry_id="vr.wm-pol-014", model_id="WM-POL-014", name="Rights / Entitlements", entry_kind="relationship",
    purpose="Describe a qualified assertion that a party holds or may exercise a right or entitlement concerning a referenced subject.",
    scope_statement="One identifiable rights relationship assertion, with holder, right kind, subject, basis, scope and evidence. The subject can be an object, service, benefit or legally defined interest. Instances can record contested, customary, collective or unregistered claims. Recording a relationship does not create, prove, grant or extinguish the underlying right. Host models may attach references to these relationships; this is not a universal ownership registry or a runtime permission engine.",
    in_scope=["Assertion identity and normative basis; holder and subject references; rights-specific scope and conditions", "Co-holding, stewardship, delegation and supported exercise with evidence-qualified authority", "Effective periods, transfer and succession references, disputes, provenance, disclosure and record continuity"],
    out_of_scope=["Party, organization, object and benefit-program master lifecycles; legislation and policy authoring", "Access evaluation, consent processing, enforcement, audit-trail execution and payment or service delivery", "Adjudicating legal capacity, title, eligibility or competing claims; executing conveyances or succession", "Universal taxonomy of all rights, legal advice, jurisdiction-independent ownership or constitutional authority"],
    boundary_notes=[])

links = [
    ("WM-PER-001", "REFERENCE", "Holder, representative and supporter identities remain in Person; no disability-based incapacity inference.", [3,4]),
    ("WM-ORG-001", "REFERENCE", "Organization and collective-agent master records stay external; informal groups require a profile-qualified reference rather than forced incorporation.", [1,2]),
    ("WM-XCT-002", "REFERENCE", "Access Contract / Consent owns access and consent records. A title assertion is only possible evidence of authority, not a required or sufficient basis for every access grant.", [1,5]),
    ("WM-XCT-003", "REFERENCE", "Projection / Disclosure Policy owns view definitions; only rights-record sensitivity and recipient requirements are carried here.", [5,7]),
    ("WM-XCT-038", "REFERENCE", "Policy Evaluation owns runtime evaluation; local completeness checks cannot return an authoritative access or eligibility decision.", [1,5,9]),
    ("WM-XCT-004", "REFERENCE", "Access Audit owns audit evidence and event execution; this model stores correlation references only.", [5,6]),
    ("WM-POL-009", "REFERENCE", "Court / Arbitration Case owns dispute proceedings. A case reference or appeal filing is not a final title determination.", [2,9]),
    ("WM-KNW-012", "REFERENCE", "Policy / Rule owns versioned normative rule definitions; this relationship binds applicable rules without rewriting them.", [1,9]),
    ("WM-POL-013", "REFERENCE", "Registry Mandate owns registrar competence; administrative custody cannot bootstrap legal power from the existence of this record.", [2]),
    ("WM-REC-001", "REFERENCE", "Document / Record owns instruments and evidence masters; local artifacts are identified views or references.", [6]),
    ("WM-XCT-035", "REFERENCE", "Retention / Disposition provides policy and process bindings for lawful record disposal; deleting local data cannot extinguish an underlying right.", [7]),
    (sources[0]["url"], "ALIGN", "Conceptual mapping to ODRL parties, targets and rule references only; implementation, profiles and legal-effect mappings remain untested.", [1]),
    (sources[5]["url"], "ALIGN", "Conceptual provenance and qualified delegation mapping only; provenance delegation does not prove a legally valid mandate.", [6]),
]
composition = []
for target, relation, purpose, ns in links:
    composition.append(dict(target=target, relation=relation, purpose=purpose, required=False, source_refs=refs(*ns)))
    if target.startswith("WM-"):
        model["boundary_notes"].append(dict(neighbor=target, distinction=purpose, source_refs=refs(*ns)))

bundles=[]
def bundle(key, name, description, ns):
    item=dict(id="bundle-"+key, name=name, description=description,
        rationale="Proposed grouping of rights-specific questions; cited sources motivate the concern but do not prescribe this hierarchy.", source_refs=refs(*ns), layers=[])
    bundles.append(item)
    return item

def finding(b, key, name, description, ns, questions, fields, artifact):
    r=refs(*ns)
    f=dict(id="finding-"+key, name=name, description=description, source_refs=r,
        questions=[dict(id=key+f"-q{i}", text=q, kind=k, answer_data=a.split(";")) for i,(q,k,a) in enumerate(questions,1)],
        data_elements=[dict(id=key+"-"+fid, name=label, description=desc, value_kind=kind, cardinality=card,
            required=(card in ("1","1..n")), source_refs=r) for fid,label,desc,kind,card in fields],
        artifacts=[dict(id=key+"-artifact", name=artifact, description="Proposed versioned evidence view for "+name.lower()+"; not an executed legal instrument or certificate.",
            media_or_form=["structured record", "human-readable view"], serial=True,
            identity_strategy="Authoritative master-system identifier first; governed IRI next; otherwise local UUID or ULID. Bind relationship ID, artifact revision and evidence references; a timestamp is not identity.", source_refs=r)], inline_only_rationale=None)
    b["layers"].append(dict(id="layer-"+key, name=name+" context", description=description, source_refs=r, findings=[f]))

b=bundle("basis", "Identity and basis", "Identify what is asserted and distinguish its basis from the fact of recording it.", [1,2,8,9])
finding(b,"assertion","Qualified rights assertion","Proposed assertion identity separates a claimed relationship from its evidence and from the subject's existence.",[1,2,6],[
    ("Which master identifies this rights assertion and which evidence distinguishes it from a duplicate or rival claim?","identity","assertion ID;master reference;duplicate or rival references"),
    ("What right kind is asserted, and is its recognition confirmed, contested, provisional or unknown under the named profile?","classification","right kind code;recognition state;profile and vocabulary version"),
    ("What effect, if any, does registration have under the cited basis rather than under a local software convention?","authority","registration basis reference;asserted legal effect;reviewer and uncertainty")],
    [("identity","Assertion identity","Identifier in the administering master, independent of object ID.","identifier","1"),("classification","Right classification","Typed predicate, vocabulary version and recognition state; explicit unknowns allowed.","object","1")],"Rights assertion summary")
finding(b,"basis","Normative and jurisdictional basis","Link the actual authority or instrument. Declaration, recommendation, customary claim, contract and binding determination are not interchangeable.",[2,8,9],[
    ("Which provision, instrument or customary basis supports this assertion and what authority does that source actually have?","provenance","basis references;source type;authority qualification"),
    ("Which jurisdiction, community, sector and time-specific profile govern recognition of this entitlement?","spatial","jurisdiction references;community scope;profile revision"),
    ("Who reviewed applicability and which conflicting or missing basis prevents a definitive recognition claim?","validation","applicability review;conflicting basis;unresolved limitations")],
    [("basis-ref","Basis references","Cited clauses or instruments and their assessed applicability; no automatic legal effect.","collection","1..n"),("profile","Applicable profile","Jurisdiction and sector profile with version and unresolved applicability.","object","1")],"Basis and applicability note")

b=bundle("parties", "Holders and subjects", "Keep parties, the subject and co-holding semantics explicit without owning their masters.", [1,2,8])
finding(b,"parties","Holder and role bindings","Separate the beneficiary or right holder from issuer, custodian, duty bearer and representative. A right need not have a discretionary grantor.",[1,2,9],[
    ("Which person, organization or collective is asserted to hold the right, and how is that party reference resolved?","relationship","holder references;master bindings;collective representation basis"),
    ("Which other parties are grantor, duty bearer, registrar or custodian, and which roles are unknown or inapplicable?","ownership","role bindings;unknown roles;custody distinction"),
    ("Which object, service, benefit or protected interest is the subject, and how are partial or multiple subjects delimited?","composition","subject references;subject kind;scope selectors")],
    [("holders","Holder bindings","One or more holder references with asserted roles, including unresolved external identifiers.","collection","1..n"),("subjects","Subject bindings","References or profile-defined descriptions of the interest, asset or benefit, not copies of its lifecycle.","collection","1..n"),("other-roles","Other roles","Separate role bindings; absent grantor does not invalidate a non-granted right.","collection","0..n")],"Party and subject map")
finding(b,"shares","Collective and fractional holding","Proposed co-holding qualifiers preserve indivisible and customary holdings without forcing all rights into numeric ownership shares.",[2,8],[
    ("Is the holding individual, joint, fractional, collective or another profile-defined form?","classification","holding form;classification basis"),
    ("If shares are meaningful, what quantity, denominator and completeness rule apply without treating unknown shares as zero?","measurement","share values;denominator;unknown portions;completeness rule"),
    ("Which consent or representation rule governs exercise by a co-holder and which affected holders have unresolved objections?","constraint","exercise rule reference;affected holders;objection references")],
    [("form","Holding form","Profile-defined joint or collective semantics; fractional arithmetic is conditional.","code","1"),("shares","Share assertions","Optional exact fractions or quantities with units, evidence and unknown markers.","collection","0..n")],"Co-holding schedule")

b=bundle("exercise", "Scope and conditions", "Express what the relationship concerns and what evidence of qualification is needed.", [1,5,9])
finding(b,"scope","Exercise scope and limitations","Rights-specific selectors and referenced constraints describe an assertion. Evaluation and enforcement remain external.",[1,5],[
    ("Which acts, uses or benefits are within the asserted scope and which are explicitly excluded?","definition","scope terms;excluded acts;vocabulary reference"),
    ("What temporal, territorial, purpose or quantity constraints limit the assertion and which values remain unknown?","constraint","constraint references;parameter values;unknown inputs"),
    ("Which external evaluation or access contract must be consulted before a requested operation can proceed?","access","evaluator binding;access contract reference;required context")],
    [("scope","Scope declaration","Referenced actions or benefits with specific selectors; no runtime permit result.","object","1"),("constraints","Constraint bindings","Profile-owned conditions and rights-specific parameters.","collection","0..n")],"Exercise scope statement")
finding(b,"conditions","Qualification and obligation evidence","Retain program conditions and obligation evidence without equating eligibility, award, payment and receipt.",[1,9],[
    ("Which qualifying conditions and benefit level are prescribed by the applicable program and version?","requirement","program reference;qualifying rule references;level expression"),
    ("What evidence supports each qualification or duty and is its status fulfilled, unmet, disputed or unknown?","evidence","condition-evidence links;assessment references;uncertainty"),
    ("Does the record describe potential eligibility, an award, an exercise or fulfilled delivery, and which external record supports that distinction?","state","entitlement stage;award reference;delivery reference")],
    [("conditions","Qualification bindings","Versioned program and condition references, not a locally invented eligibility rule.","collection","0..n"),("assessments","Assessment links","External assessment, obligation or award evidence and distinct observed stage.","collection","0..n")],"Qualification evidence matrix")

b=bundle("representation", "Delegation and supported exercise", "Distinguish another party's activity from ownership and preserve the holder's own rights.", [3,4,6])
finding(b,"delegation","Delegation and stewardship","Proposed mandate qualifiers reference evidence of permitted representation; provenance alone is insufficient to establish legal authority.",[1,6],[
    ("What instrument authorizes the delegate or steward, for which holder and for which specific activities?","authority","mandate reference;principal and delegate;authorized scope"),
    ("What limits, expiry and subdelegation rules apply, and can every link in the asserted chain be evidenced?","constraint","chain references;scope limits;expiry;subdelegation basis"),
    ("What review or withdrawal evidence changes the mandate assertion without transferring the holder's underlying right?","lifecycle","review reference;withdrawal evidence;affected mandate scope")],
    [("mandates","Mandate bindings","Evidence-qualified principal, representative and power scope; stewardship is not beneficial ownership.","collection","0..n"),("chain","Delegation chain","Parent mandate and scope comparisons; missing links block authority claims.","collection","0..n")],"Mandate scope ledger")
finding(b,"support","Supported exercise and safeguards","Record support and representation as distinct relationships. Never infer lack of legal capacity from disability or make a supporter the beneficial holder.",[3,4],[
    ("What support or representation is requested or recorded, and what evidence preserves the person's own will and preferences?","authority","support arrangement reference;will and preference evidence;representation distinction"),
    ("Which safeguards address conflict of interest, undue influence, proportionality and review of the arrangement?","requirement","safeguard references;review authority;review time"),
    ("How can the person contest or change the arrangement and access the relevant information in an accessible form?","exception","challenge route;communication requirements;unresolved objections")],
    [("support","Support arrangement","Qualified reference distinguishing support, representation and a contested substitute arrangement.","object","0..1"),("safeguards","Safeguard evidence","Minimal necessary evidence of preferences, independent review and challenge route.","collection","0..n")],"Supported exercise note")

b=bundle("continuity", "Time and changes", "Separate effective relationships, observed assertions and references to legally relevant changes.", [2,6])
finding(b,"time","Effective and recorded state","Proposed bitemporal assertions preserve corrections and uncertainty; local revision time does not establish the effective date of a right.",[1,6],[
    ("What effective interval and precision are supported for this assertion, including unknown or open bounds?","temporal","effective interval;time precision;basis evidence"),
    ("When was the assertion observed and recorded, and what earlier version did this observation correct?","provenance","observation time;record time;revision reference"),
    ("What evidence supports expiry, suspension or revival, and does it affect the right, its exercise or only the local record?","state","state-change evidence;affected level;effective-time qualification")],
    [("time","Temporal qualification","Separate effective, observed and recorded time with uncertainty and date precision.","object","1"),("state","State evidence","Evidence-qualified state; no universal automatic transition rules.","object","1")],"Temporal assertion history")
finding(b,"transfer","Transfer and succession references","Proposed change links preserve the predecessor assertion and distinguish a reported transaction from recognized effect. Inalienable rights are not transferable by default.",[2,3,6],[
    ("Does the applicable right permit transfer or succession, and what rule or instrument establishes that possibility?","requirement","transferability basis;succession rule reference;prohibition or uncertainty"),
    ("Which predecessor and successor assertions are linked, and what scope, share or conditions are affected?","relationship","predecessor and successor IDs;affected scope;condition references"),
    ("What external execution, registration or determination evidence establishes the claimed change rather than merely its proposal?","event","instrument reference;completion evidence;effective change assessment")],
    [("changes","Change links","Transfer or succession instruments and linked assertions; no rewrite of historical holders.","collection","0..n"),("effect","Change qualification","Proposed, reported or recognized effect and its authority; death alone does not prove a successor.","object","0..1")],"Continuity and succession map")

b=bundle("assurance", "Evidence and contest", "Keep the origin of each claim and unresolved contradictions available for qualified review.", [2,6,9])
finding(b,"evidence","Evidence and recognition quality","Evidence attribution, integrity and freshness are different from legal truth. Both supporting and contrary material can qualify an assertion.",[2,6],[
    ("Which instrument, testimony or record supports each material assertion and who supplied it?","evidence","claim-evidence links;source actor;source form"),
    ("What authenticity, integrity, completeness and freshness checks were performed and what did they not establish?","quality","check results;digest if available;limitations;observation time"),
    ("Which contradictions or missing records prevent a verified recognition status and who is assigned to review them?","validation","contrary evidence;missing evidence;review assignment")],
    [("evidence","Evidence index","Master record references, source attribution and claim coverage including contrary evidence.","collection","1..n"),("quality","Quality assessments","Qualified checks with limits; document hash is not proof of title.","collection","0..n")],"Rights evidence index")
finding(b,"contest","Disputes and remedy references","Preserve disputed assertions and external remedy links without choosing a winner or treating every appeal as suspensive.",[2,9],[
    ("Which aspect of the assertion is disputed, by whom and on what recorded basis?","decision","disputed scope;party reference;challenge basis"),
    ("Which complaint, review or court route is applicable and what external case or deadline reference is available?","process","remedy route;case reference;deadline source"),
    ("What authority-qualified outcome or interim measure affects this assertion and is its finality or suspensive effect still unresolved?","exception","outcome reference;affected scope;finality;interim-effect qualification")],
    [("contests","Contest links","Disputed parts and complaint or case masters; no local adjudication.","collection","0..n"),("outcomes","Outcome qualification","External decision effects linked to revisions, with finality and uncertainty retained.","collection","0..n")],"Contest and remedy register")

b=bundle("exchange", "Disclosure and interoperability", "Protect evidence and preserve meaning when exchanging or retiring records.", [1,5,6,7])
finding(b,"disclosure","Disclosure and record continuity","Adopting profiles must reconcile evidence needs with purpose-limited access and retention. Rights records are not public merely because a registry stores them.",[5,7],[
    ("Which recipient and purpose justify each view of holder, support, financial or dispute information?","privacy","recipient scope;purpose;disclosure-policy binding"),
    ("Which retention rule or hold applies to each payload, and who decides lawful disposal when evidence and privacy interests conflict?","retention","retention schedule;hold basis;disposition authority"),
    ("What minimal correction or disposal marker may remain without implying that erasure revoked the underlying right?","lifecycle","correction reference;lawful tombstone fields;effect disclaimer")],
    [("disclosure","Disclosure binding","Sensitivity and recipient constraints bound to external disclosure policy.","object","1"),("retention","Retention binding","Payload-specific purpose, retention and hold references; no perpetual-history default.","object","1")],"Disclosure and continuity plan")
finding(b,"mapping","Profile mappings and uncertainty","Profiles must expose unsupported meanings, version drift and mapping loss. Exporting a rights assertion does not authorize its exercise.",[1,6],[
    ("Which pinned vocabulary and schema mappings preserve holder, scope, basis and evidence in the receiving profile?","interoperability","source and target profiles;mapping version;field correspondences"),
    ("Which meanings such as collective holding or supported exercise cannot be faithfully projected and how are they marked?","quality","unmapped semantics;loss markers;rejection conditions"),
    ("What test evidence distinguishes structural interchange from proven conformance, legal recognition and runtime enforceability?","validation","fixture references;conformance scope;unproven claims")],
    [("mappings","Mapping declarations","Conceptual profile correspondence; require explicit review before deployment.","collection","0..n"),("losses","Mapping limitations","Unsupported terms, unknown values and prohibited silent defaults.","collection","0..n")],"Interoperability assessment")

functions=[]
def operation(key,name,description,inputs,outputs,preconditions,effects,ns):
    functions.append(dict(id="function-"+key,name=name,description="Proposed local operation, not implemented. "+description,
        inputs=inputs,outputs=outputs+["Refusal or unresolved report with reasons"],
        preconditions=["Authenticated role and documented local write authority", "Pinned profile and expected record revision"]+preconditions,
        effects=effects+["No legal grant, transfer, eligibility decision, enforcement or external-system mutation"],source_refs=refs(*ns)))
operation("record","Record a qualified assertion","Prepare a provenance-linked rights relationship without claiming that recording creates the right.",["Holder and subject bindings","Right kind, basis and evidence"],["Draft assertion and evidence index"],["Master identity resolved or explicitly provisional","Required unknowns marked, not silently defaulted"],["Create a local draft with observed and recorded times"],[1,2,6])
operation("check","Check assertion completeness","Check structure and reference availability, not legal truth or authorization.",["Assertion revision","Profile field rules"],["Completeness and unresolved-reference report"],["No fallback from missing basis to permit"],["Attach a scoped local validation report"],[1,5,9])
operation("representation","Link representation evidence","Record distinct support, stewardship or delegation references.",["Holder and representative references","Mandate or support evidence"],["Qualified representation links"],["Sensitive evidence minimized","Chain gaps and conflicting preferences flagged for review"],["Append evidence-qualified links without replacing the holder"],[3,4,6])
operation("change","Record an evidenced change","Link an external transfer, correction or succession determination to a successor assertion.",["Predecessor and proposed successor","Change instrument and effective-time evidence"],["Change link and versioned assertion"],["Transferability and effect qualification supplied","Concurrency checked; previous version retained subject to retention rules"],["Append local continuity evidence; no conveyance executed"],[2,6])
operation("contest","Register a contest reference","Attach disputed scope and a remedy route while leaving the substantive claim unresolved.",["Assertion and disputed scope","Challenge evidence and case reference"],["Contest annotation"],["Separate allegation from determination","No inference of automatic suspension or finality"],["Record a qualified contest state and review assignment"],[2,9])
operation("project","Prepare a scoped rights view","Produce an evidence-qualified projection with mapping and redaction warnings.",["Assertion revision","Recipient purpose and approved disclosure profile","Target mapping"],["Scoped local view and loss report"],["External access decision reference available and current for purpose","Unsupported semantics cause explicit refusal or loss markers"],["Generate a local view with revision and provenance; send nothing externally"],[1,5,6,7])

service = {
 "dimension": {
  "owner_package_requirements":["An accountable record steward and a separately evidenced authority profile; neither is presumed to own the subject's rights", "Named master systems for assertions, parties, subjects, instruments and dispute records", "Jurisdiction and sector profile, versioned vocabulary, retention rules and escalation roles", "All owners and roles use functional archetypes; no product or company is assigned ownership"],
  "namespace_guidance":"Use wm-pol-014 for specification identifiers. Instance IRIs belong to the adopting Dimension; preserve external master IDs and distinguish assertion, subject and artifact revision.",
  "registry_links":["vr.wm-pol-014", "WM-PER-001", "WM-ORG-001", "WM-XCT-002", "WM-XCT-038"]},
 "canon_and_patch": {
  "canonicalization_rules":["Keep this specification reviewable-draft and noncanonical while research holds remain", "Never canonicalize a contested assertion into established ownership through deduplication or last-write-wins", "Distinguish absence, unknown, not-applicable and negative evidence"],
  "patch_rules":["Require revision preconditions, authorized role, rationale and evidence for each patch", "Material changes to holder, subject, right kind or basis require explicit identity-continuity review; use a new linked assertion where the relation changes", "Separate effective corrections from ingestion corrections and retain contrary evidence only under lawful retention"],
  "compatibility_rules":["Pin vocabulary and neighboring model versions; no silent broadening of scope or authority", "Preserve unknowns and loss annotations; a representation change does not change legal effect"]},
 "artifact_rules": {
  "identity_priority":["Authoritative master-system identifier", "Governed global identifier or IRI", "UUID or ULID assigned by the adopting Dimension"],
  "timestamp_rule":"Use RFC 3339 with seconds and explicit offset or Z for actual timestamps. Distinguish event/effective time from observation and ingestion time. Preserve date-only or uncertain legal dates with explicit precision; do not invent midnight.",
  "serial_naming_rule":"Name serial evidence views by stable assertion ID, artifact kind and revision; dates are metadata, not identity.",
  "integrity_rule":"Keep origin, content digest where available and source revision. Hash equality proves byte equality only; changes, redactions and mappings require lineage. Integrity rules do not mandate unlawful indefinite storage."},
 "policies":["Rights and entitlements are evidence-qualified relationships, not a universal property claim over persons or data", "No autonomous legal-capacity, entitlement, conveyance or enforcement decision", "Unknown, disputed or expired authority blocks local claims of verified authority, not recognition that a person may still have a right", "Non-discrimination, supported exercise, collective claims and unregistered claims require explicit profile handling", "Dangerous or controlled subjects remain at policy, restriction and authority-reference level", "Independent external review, live source/version checks, legal profiles and executable conformance remain open"],
 "crud": {
  "read":["Resolve recipient purpose and approved disclosure policy before reading payloads; hide restricted evidence and cross-holder portfolios", "Return evidence, revision and unresolved-state qualifications with any current-holder view"],
  "create":["Require asserted holder, subject, predicate, basis and origin; provisional identifiers must remain visibly provisional", "Record claims as claims; do not demand formal registration for their existence"],
  "update":["Use optimistic concurrency and evidence-linked revisions; no silent winner selection between rivals", "Record external recognition or withdrawal evidence separately from local review workflow"],
  "delete":["Apply adopting-Dimension retention and lawful holds to local payloads; the bound retention/disposition process owns disposal execution", "Erase or redact permitted personal payloads and retain only a lawfully justified minimal tombstone; record deletion cannot revoke rights or erase external instruments"]},
 "roles":[
  {"name":"Record steward","responsibilities":["Maintain local identity, quality and evidence links without assuming substantive ownership"]},
  {"name":"Authority reviewer","responsibilities":["Review basis and jurisdiction qualification; refer legal determinations to competent external authority"]},
  {"name":"Holder or authorized representative","responsibilities":["Supply or contest scoped assertions through a profile-approved process"]},
  {"name":"Privacy and records custodian","responsibilities":["Approve purpose-limited views, retention and disposition bindings"]},
  {"name":"Independent reviewer","responsibilities":["Review conflicts and assurance limits without modifying original evidence"]}],
 "access": {
  "default_rule":"Deny local record access unless a purpose-appropriate external policy decision permits it; this software rule does not deny an underlying legal right.",
  "scopes":["bundle","layer","finding","artifact"],
  "exceptions":["Statutory disclosure, holder access or emergency exceptions require specific authority, scope and review; title alone is insufficient"],
  "audit_requirements":["Reference external audit evidence for actor, purpose, scope, revision and policy decision without copying secret payloads", "Record failed or refused access through the bound audit system"]},
 "agents_bootstrap": {
  "filename":"AGENTS.md", "required_fields":["Name","Type","Specification URL","Storage type URL","Interface URL","Processes URL"],
  "read_order":["AGENTS.md", "spec.yaml and visible research holds", "Adopting Dimension authority, privacy and retention policies", "Pinned party, subject, policy, record and evaluator references"]}
}

coverage=dict(
 claim="Source-grounded proposed relationship structure covering ownership-derived and other entitlements, with explicit evidence and authority limits. Selected international, technical and EU examples motivate the questions; they do not form a universal legal regime.", confidence="medium",
 checklist=[dict(dimension=d,status=s,notes=n) for d,s,n in [
 ("identity","covered","Assertion identity is distinct from holder, subject and evidence identity."),
 ("lifecycle","covered","Local corrections and externally evidenced legal changes remain distinct."),
 ("relationships","covered","Holder, subject, representative, basis and neighboring masters are referenced."),
 ("temporal","covered","Effective and observation time, precision and uncertain bounds are explicit."),
 ("provenance","covered","Supporting and contrary evidence, origin and revision are linked."),
 ("ownership","covered","Holding, custody, stewardship, collective shares and delegation are distinct."),
 ("validation","gap","Research structure validates; nested instance schemas and legal applicability remain untested."),
 ("access","covered","Record access delegates evaluation and disclosure; a rights claim is not an access token."),
 ("retention and deletion","covered","Local records follow qualified retention and holds; deletion does not extinguish rights."),
 ("interoperability","gap","ODRL and PROV conceptual mappings need executable fixtures and loss tests."),
 ("direct properties","covered","Right kind, subject scope, effective interval, state and conditional shares are nonphysical properties."),
 ("physical measurements","not-applicable","An abstract relationship has no mass or dimensions; subject measurements belong to referenced masters."),
 ("recognition and observation","covered","Recognized, contested and unknown assertions preserve authority and evidence limits."),
 ("capabilities and behavior","covered","Six proposed local functions specify inputs, preconditions, refusal and bounded effects."),
 ("supported and collective exercise","covered","Representation does not replace the holder; communal and indivisible holdings need profile semantics."),
 ("source verification","gap","Selected browser or indexed official evidence only; direct HTTP not run and current applicability unresolved."),
 ("independent review","gap","Claude and Grok skipped by owner; local self-audit cannot substitute for external review.")]],
 known_omissions=["Nested machine-executable field schemas, cardinality refinements, status vocabularies and cross-reference constraints", "Detailed country-specific property, family, succession, benefit and customary-law profiles", "Treaty ratification, reservations, domestic effect, current consolidations and licensing review", "Complete taxonomy of rights including non-property rights; domain-specific remedies and calculation", "External provider review and coordinator-run direct source HTTP checks", "Executable ODRL/PROV mappings, retention process bindings and adversarial instance fixtures"],
 conflicts=[], regional_assumptions=["FAO guidance concerns tenure in land, fisheries and forests; extension to other subjects is a proposed modeling analogy only", "ILO R202 is guidance on nationally defined social-protection floors, not an individual award", "GDPR evidence is an EU retention example with incomplete retrieval; no universal retention period is asserted", "CRPD material and its official interpretive overview challenge legacy substitute-control assumptions; domestic implementation still requires review"],
 adversarial_checks=["Reject registration as a universal prerequisite for rights and reject default control by a root registrar", "Do not treat a supporter or delegate as owner or derive legal incapacity from disability", "Do not equate valid syntax, possession of evidence, legal title and runtime permission", "Do not divide collective or inalienable rights into transferable numeric shares by default", "A missing evidence link produces unresolved review, not denial or cancellation of a substantive right", "An appeal, signature, death event or local deletion has no universally inferred legal effect"])

result=dict(schema_version="1.0.0",model=model,sources=sources,structure={"bundles":bundles},functions=functions,composition=composition,service_layers=service,coverage=coverage)
write("codex.result.json",result)
write("codex.manifest.json",dict(contract_version="1.0.0",model_id="WM-POL-014",provider="codex",status="complete",completed_at=NOW,output="codex.result.json",output_sha256=hashlib.sha256((HERE/"codex.result.json").read_bytes()).hexdigest(),mode="source-grounded-local-authoring",independent_external_review=False))
write("provider-policy.json",json.loads((ROOT/"research/provider-policy.json").read_text(encoding="utf-8")))
write("provider-attempts.json",dict(model_id="WM-POL-014",sequence=272,date="2026-10-06",policy="single-provider-waiver",owner_override="Skip Claude and Grok; complete Codex research and a separate local no-tools self-audit",providers=[dict(provider=p,status="skipped",attempt_count=0,result_admitted=False,reason="Explicit owner override under research/provider-policy.json") for p in ("claude","grok")]))
for p in ("claude","grok"):
    write(p+".manifest.json",dict(model_id="WM-POL-014",provider=p,status="skipped",attempt_count=0,result_admitted=False,reason="Owner-authorized skip under existing single-provider waiver"))
write("source-http-checks.json",dict(model_id="WM-POL-014",status="not-run",reason="Owner reports direct HTTP blocked in sandbox; checker prepared for coordinator execution",attempt_count=0,source_count=len(sources),http_200_count=0,sources=[dict(source_id=s["id"],url=s["url"],status="not-run",http_status=None) for s in sources]))
checker=(ROOT/"research/runs/wm-pol-017/check_sources.py").read_text(encoding="utf-8").replace("WM-POL-017","WM-POL-014")
(HERE/"check_sources.py").write_text(checker,encoding="utf-8")
with (ROOT/"planning/VERCY-UNIFIED-MEGA-REGISTRY.csv").open(encoding="utf-8-sig",newline="") as h:
    registry=next(row for row in csv.DictReader(h) if row["model_id"]=="WM-POL-014")
with (ROOT/"planning/VERCY-MODEL-RELATIONS.csv").open(encoding="utf-8-sig",newline="") as h:
    relations=[row for row in csv.DictReader(h) if row["source_model_id"]=="WM-POL-014" or row["target_model_id"]=="WM-POL-014"]
legacy=ROOT/registry["existing_spec_ref"]
registry["validation_flags"]="English translation of registry note: prefer mixin plus reference"
write("input-context.json",dict(registry=registry,registry_normalization="Only the non-English validation_flags field is translated; other fields preserved",relations=relations,legacy_path=registry["existing_spec_ref"],legacy_sha256=hashlib.sha256(legacy.read_bytes()).hexdigest(),supplement_found=False,sequence=272))
# The original registry is frozen as JSON above. English boundary reconciliation
# avoids copying non-English registry notes or unsupported legacy claims.
(HERE/"codex.prompt.md").write_text("# Local research contract\n\nExactly WM-POL-014, sequence 272. Source-grounded local research; external providers skipped. All authored content is a proposed relationship model.\n\n## Registry context\n\nSee input-context.json for the frozen registry row with its validation note translated to English. Registered successor of S1 Meta-Object Ownership and Stewardship; the standalone-mm record-plane tag does not decide the subject-kind enum.\n\n## Known relations\n\n"+json.dumps(relations,ensure_ascii=True,indent=2)+"\n\n## Previous-version material (non-authoritative)\n\nSee legacy-reconciliation.md and input-context.json for the exact path and digest. Previous ownership, delegation and succession concerns are retained as qualified relationship context; registration-created control and universal substitute ownership are rejected.\n\n## Machine-gate preflight\n\nFollow research/model-research.schema.json; keep provider and source holds visible. Do not run external adjudication CLI, git, deployment or shared-file updates.\n",encoding="utf-8")
print(json.dumps({"model_id":"WM-POL-014","sources":len(sources),"bundles":len(bundles),"findings":sum(len(b["layers"]) for b in bundles)}))
