"""Serialize one source-grounded research draft; no external provider calls."""
import csv
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
MODEL = "WM-KNW-004"

def write(name, value):
    (HERE / name).write_text(json.dumps(value, ensure_ascii=True, indent=2) + "\n", encoding="utf-8")

def refs(*values):
    return [f"SRC-{value:03d}" for value in values]

sources = [
    ("KCS v6 Practices Guide - Technique 5.1: KCS Article Structure", "Consortium for Service Innovation", "https://library.serviceinnovation.org/KCS/KCS_v6/KCS_v6_Practices_Guide/030/040/010/020", "v6 living page, accessed 2026-10-06; immutable revision unverified", "first-party-doc", "Issue, environment, resolution and optional cause; reusable content separated from case-specific data. Basis for original article-context questions, not a mandatory universal template."),
    ("KCS v6 Practices Guide - Technique 5.2: KCS Article State", "Consortium for Service Innovation", "https://library.serviceinnovation.org/KCS/KCS_v6/KCS_v6_Practices_Guide/030/040/010/030", "v6 living page, accessed 2026-10-06; immutable revision unverified", "first-party-doc", "Separate confidence, audience and governance; incomplete and archived articles and qualified transitions. Examples are not universal publication or retention rules."),
    ("KCS v6 Practices Guide - Technique 4.1: Reuse is Review", "Consortium for Service Innovation", "https://library.serviceinnovation.org/KCS/KCS_v6/KCS_v6_Practices_Guide/030/030/040/020", "v6 living page, accessed 2026-10-06; immutable revision unverified", "first-party-doc", "Demand-driven review and feedback motivate proposed correction and reuse evidence. Numerical observations are not adopted as thresholds or guarantees."),
    ("TechArticle", "Schema.org community", "https://schema.org/TechArticle", "Development vocabulary page accessed 2026-10-06; release pin unresolved", "schema", "Article body, prerequisites, proficiency and inherited CreativeWork metadata support a technical-article alignment only. Not every knowledge article is technical."),
    ("DCMI Metadata Terms", "Dublin Core Metadata Initiative", "https://www.dublincore.org/specifications/dublin-core/dcmi-terms/", "Recommendation issued 2020-01-20 as displayed; live endpoint accessed 2026-10-06", "ontology", "Identifier, language, audience, rights, license, version, format and replacement relations support descriptive mappings; metadata does not enforce rights."),
    ("PROV-O: The PROV Ontology", "World Wide Web Consortium", "https://www.w3.org/TR/prov-o/", "Recommendation 2013-04-30", "ontology", "Entity, attribution, primary source and revision derivation support traceable assertions. Attribution is not truth, approval or permission."),
    ("Web Content Accessibility Guidelines (WCAG) 2.2", "World Wide Web Consortium", "https://www.w3.org/TR/WCAG22/", "Recommendation 2024-12-12 as displayed", "standard", "Selected criteria 1.1.1, 1.3.1, 2.4.2, 3.1.1 and 3.1.2 motivate rendition checks. No whole-page or site conformance claim follows from article metadata."),
    ("Date and Time on the Internet: Timestamps", "Internet Engineering Task Force", "https://www.rfc-editor.org/rfc/rfc3339", "RFC 3339, July 2002, section 5.6", "standard", "Timestamp syntax with seconds and offset. Review intervals, validity and local date-only schedules are separate adoption policies."),
]
source_records = [dict(id=f"SRC-{i:03d}", title=s[0], organization=s[1], url=s[2], version_or_date=s[3], source_type=s[4], primary_source=True, authority_tier=1, accessed_at=NOW, relevance=s[5]) for i, s in enumerate(sources, 1)]

model = dict(
    registry_id="vr.wm-knw-004", model_id=MODEL, name="Knowledge Article", entry_kind="entity",
    purpose="Describe a reusable article that addresses a bounded question, issue or task with versioned content and accountable stewardship.",
    scope_statement="One persistent article entity with distinguishable revisions, language variants and renditions. It records applicability, content, evidence, audience, review and retirement assertions. An incomplete article may have no answer yet. This proposed information model neither executes guidance nor grants authority to publish or perform the described activity.",
    in_scope=["Article identity, issue context, applicability and proposed answer", "Revision and translation lineage, attribution, review evidence and independent visibility assertions", "Article-specific correction, reuse, retirement and projection records"],
    out_of_scope=["Knowledge-base administration, search engine or retrieval pipeline implementation", "Case, product, person, policy and document repository master lifecycles", "Executable agent skills, operational procedures, permission enforcement and claims of regulatory compliance", "Detailed instructions for weapons, detention or controlled items; only applicable policy and escalation references are allowed"],
    boundary_notes=[
        dict(neighbor="WM-REC-001 Document / Record", distinction="Candidate reference for separately mastered evidence and renditions; this model owns article semantics, not general records management or storage operations.", source_refs=refs(5,6)),
        dict(neighbor="WM-ACT-021 Service Case / Ticket", distinction="Candidate reference to a motivating or reuse case. Case identity and resolution outcome remain in the case master; linking an article does not prove it resolved a case.", source_refs=refs(1,3)),
        dict(neighbor="WM-KNW-005 Agent Skill / Instruction", distinction="Candidate reference to an executable instruction contract. A person or agent can consume an article; consumption does not turn prose into execution authority.", source_refs=refs(4,6)),
        dict(neighbor="Policy, standard and concept masters", distinction="The article may explain or reference these resources; it neither enacts their authority nor replaces their authoritative definitions.", source_refs=refs(2,5)),
    ],
)

# Each tuple defines original research questions and candidate fields. Object
# fields are intentionally descriptive groups, not an executable instance schema.
sections = [
    ("identity", "Article identity", "Persistent subject and revision identity", "Proposed rule: retain a stable article key while recording revision and rendition keys separately. A title or changing URL is a locator, not sufficient identity.", refs(4,5), [
        ("identity", "Which master namespace and article key identify this subject?", "master-key", "identifier"),
        ("composition", "Which revision, language variant and rendition does this record describe?", "version-coordinates", "object"),
        ("relationship", "Which aliases or redirects resolve here, and which similar articles remain distinct?", "identity-links", "collection"),
    ], "Article identity manifest"),
    ("applicability", "Issue and applicability", "Bounded reader context", "Describe the intended problem and applicable environment without copying an individual's case payload. Unknown applicability remains unknown; topic similarity is insufficient to select guidance.", refs(1,4), [
        ("definition", "What question, symptom or task does the article address?", "issue-statement", "text"),
        ("constraint", "Which versions, configurations or situations are included and explicitly excluded?", "applicability-rules", "object"),
        ("classification", "Which audience vocabulary, expertise and prerequisites define the intended context?", "reader-context", "object"),
    ], "Applicability statement"),
    ("content", "Answer and supporting content", "Resolution with explicit uncertainty", "Keep the answer and any optional causal explanation distinguishable. A draft can lack a solution. For hazardous subjects record policy and qualified escalation only; recording guidance never executes it.", refs(1,4), [
        ("state", "Is an answer available, provisional, disputed or still unknown?", "answer-state", "code"),
        ("composition", "Which content sections, attachments and external references form the answer?", "content-parts", "collection"),
        ("exception", "What limitations, stop conditions or escalation routes qualify the proposed answer?", "answer-limits", "object"),
    ], "Article content revision"),
    ("evidence", "Sources and attribution", "Claim support and editorial provenance", "Proposed claim-support records distinguish cited material, observation, inference and unresolved disagreement. Revision derivation and attribution establish lineage, not factual correctness or approval.", refs(5,6), [
        ("evidence", "Which source version or observation supports each material claim?", "claim-support", "collection"),
        ("provenance", "Who authored, transformed or reviewed this revision and from which prior material?", "derivation-record", "object"),
        ("quality", "Which claims lack support or conflict with cited evidence?", "evidence-gaps", "collection"),
    ], "Claim and attribution register"),
    ("revision", "Revision and localization", "Controlled revision lineage", "Proposed revision links distinguish edits, translations and format conversions. A correction in one language does not establish currency in another; preserve the exact version relied on.", refs(4,5,6), [
        ("lifecycle", "Which predecessor revision was changed and what is the material change?", "revision-change", "object"),
        ("relationship", "Which source revision anchors each translation or adaptation?", "variant-lineage", "collection"),
        ("temporal", "When was this revision created, observed and made effective for its audience?", "revision-times", "object"),
    ], "Revision and variant register"),
    ("review", "Review and governance", "Confidence and responsible decisions", "Record confidence and governance separately. Review can be triggered by reuse, a defect or an adopting policy schedule. Neither a universal fixed review period nor a separate approver for every edit is assumed.", refs(2,3), [
        ("ownership", "Which accountable role maintains the article and which contributor roles may change it?", "stewardship", "object"),
        ("authority", "What policy and evidence authorize the recorded review or approval decision?", "review-decision", "object"),
        ("temporal", "What event or policy makes review due, and what unresolved review work remains?", "review-trigger", "object"),
    ], "Review decision record"),
    ("audience", "Audience and rights", "Scoped publication and reuse rights", "Audience designation, content license and permission to modify are different assertions. Proposed exports resolve authorization before returning content, snippets, attachments or derived search material.", refs(2,5), [
        ("access", "Which audience can read each article section and attachment under the current policy?", "visibility-scope", "object"),
        ("requirement", "Which license, attribution and reuse conditions apply to the content and third-party parts?", "rights-conditions", "collection"),
        ("privacy", "Which personal or confidential details require removal or a restricted view?", "sensitivity-review", "object"),
    ], "Audience and rights manifest"),
    ("rendition", "Accessible renditions", "Language and presentation checks", "Article content and its delivered presentation are distinct. Identify language, text alternatives and structural checks for each rendition; store test scope and failures without claiming full accessibility conformance.", refs(5,7), [
        ("classification", "What language and format identify each delivered rendition?", "rendition-profile", "object"),
        ("requirement", "Which headings, alternatives, captions or language annotations does this rendition need?", "accessibility-needs", "collection"),
        ("validation", "Which accessibility checks were performed on which rendition, and what remains unresolved?", "accessibility-evidence", "object"),
    ], "Rendition assessment"),
    ("reuse", "Reuse observations", "Evidence-qualified use", "Proposed observations bind reuse to an exact revision and context. Separate views, links, reported usefulness and verified outcomes; counts alone establish neither truth nor causal case resolution.", refs(3,4,6), [
        ("event", "Which revision was retrieved, cited or used in a particular permitted context?", "reuse-observation", "object"),
        ("measurement", "How is a usage measure defined, deduplicated and bounded by observation period?", "metric-definition", "object"),
        ("evidence", "What supports a reported successful outcome and what attribution uncertainty remains?", "outcome-evidence", "object"),
    ], "Reuse evidence record"),
    ("correction", "Feedback and correction", "Reported defects and disposition", "Record a feedback item's target revision, severity and disposition. A correction proposal can coexist with the currently distributed revision; policy determines whether risk warrants withdrawal.", refs(2,3,6), [
        ("quality", "What error, missing context or contradiction was reported against which revision?", "defect-report", "object"),
        ("decision", "Which responsible role accepted, rejected or deferred the correction and why?", "defect-disposition", "object"),
        ("process", "Which corrected revision or withdrawal request addresses the defect, and how is closure evidenced?", "correction-link", "object"),
    ], "Feedback disposition record"),
    ("retirement", "Retirement and continuity", "Supersession without silent loss", "Proposed retirement records keep replacement references distinct from payload retention. A removed article may retain a minimal permitted tombstone; preservation of history is bounded by applicable disposal policy.", refs(2,5,6), [
        ("lifecycle", "Why was the article retired or superseded, and which replacement applies to which context?", "retirement-decision", "object"),
        ("retention", "What retention rule or hold covers each revision, attachment and identifying record?", "disposition-policy", "object"),
        ("exception", "How are stale links, lawful erasure and downstream copies handled without implying that every copy is deleted?", "continuity-exceptions", "object"),
    ], "Retirement and disposition record"),
    ("projection", "Interoperability and acceptance", "Qualified projections and time semantics", "Proposed mappings retain identifiers, revision context, rights and known losses. Timestamp syntax is aligned with RFC 3339; it does not determine applicability or review policy. No executable mapping is supplied.", refs(4,5,6,8), [
        ("interoperability", "Which target vocabulary and pinned profile map article fields and which semantics are lost?", "projection-map", "object"),
        ("temporal", "Which values are event timestamps, observation timestamps or local date-only schedules?", "time-profile", "object"),
        ("validation", "Which fixtures demonstrate preservation of identity, rights, lineage and unknown values through export and import?", "acceptance-evidence", "object"),
    ], "Projection and acceptance manifest"),
]

layers = []
for key, lname, fname, description, sr, questions, artifact_name in sections:
    fid = "finding-" + key
    fields = [dict(id=f"{fid}-data-{field}", name=field, description=f"Candidate {field} answer group for {fname.lower()}; retain evidence and explicit unknowns. Nested constraints require an adoption schema.", value_kind=kind, cardinality="1" if field == "master-key" else "0..1", required=field == "master-key", source_refs=sr) for _, _, field, kind in questions]
    finding = dict(id=fid, name=fname, description=description, source_refs=sr,
        questions=[dict(id=f"{fid}-q{i}", text=text, kind=kind, answer_data=[field]) for i, (kind,text,field,_) in enumerate(questions,1)],
        data_elements=fields,
        artifacts=[dict(id=f"{fid}-artifact", name=artifact_name, description=f"Proposed logical evidence artifact for {fname.lower()}; can be an inline structured record or a separately mastered object, not a required physical file.", media_or_form=["structured record", "document projection"], serial=True, identity_strategy="Authoritative master-system artifact key first; bind article key and relevant revision or event key. Governed IRI or Dimension-assigned UUID/ULID fallback; digest verifies bytes but is not the article identity.", source_refs=sr)], inline_only_rationale=None)
    layers.append(dict(id="layer-"+key, name=lname, description=description, source_refs=sr, findings=[finding]))

bundle_defs = [
    ("identity", "Identity and applicability", "Identify the article and the conditions in which its question makes sense."),
    ("content", "Content and evidence", "Connect proposed answers to supporting evidence without converting attribution into truth."),
    ("governance", "Revision and governance", "Keep version continuity and context-dependent review responsibilities explicit."),
    ("delivery", "Audience and presentation", "Distinguish permission to obtain content from ability to use its rendition."),
    ("learning", "Reuse and correction", "Record use and feedback with enough context to support responsible improvement."),
    ("continuity", "Continuity and interoperability", "Retire and project article records with identity, restrictions and limitations intact."),
]
bundles = []
for i, (key,name,description) in enumerate(bundle_defs):
    selected = layers[2*i:2*i+2]
    sr = sorted(set(ref for layer in selected for ref in layer["source_refs"]))
    bundles.append(dict(id="bundle-"+key, name=name, description=description, rationale="Original proposed grouping of the cited concerns; grouping is not prescribed by the external sources.", source_refs=sr, layers=selected))

function_defs = [
    ("resolve-revision", "Resolve a permitted article revision", "Select a revision and rendition without treating a mutable locator as identity.", ["Master article key", "Requested version, language and audience", "Current authorization result"], ["Resolved permitted revision and lineage, or unresolved/refused result"], ["A master binding exists", "Caller access has been checked by the responsible access service"], ["Returns a local view only; no visibility expansion or truth claim"], refs(4,5)),
    ("propose-revision", "Record a proposed revision", "Create a local candidate edit with its base version and evidence.", ["Expected base revision", "Proposed content and evidence", "Contributor authorization"], ["Candidate revision and change record, or concurrency rejection"], ["Contributor may edit this scope", "Expected base matches and sensitive content has been assessed"], ["Creates a draft; current publication and approval are unaffected"], refs(5,6)),
    ("record-review", "Record a review disposition", "Store an authorized decision and its explicit scope without executing distribution.", ["Revision key", "Policy, reviewer role, decision and evidence"], ["Review record or refusal with reason"], ["Reviewer scope and policy are verified", "Decision refers to the exact reviewed revision"], ["Records confidence and review evidence; a separate publication service enforces audience changes"], refs(2,3,6)),
    ("record-feedback", "Record use or corrective feedback", "Attach evidence-qualified observations to a revision.", ["Revision key", "Observation or defect report", "Permitted context and timestamps"], ["Attributed feedback or reuse record with unknowns preserved"], ["Reporter can submit within the selected audience", "Personal data is minimized and source context is not copied without authority"], ["Queues a local correction proposal where appropriate; does not close a case or certify causation"], refs(3,6,8)),
    ("propose-retirement", "Record a retirement proposal", "Prepare supersession and reference-impact evidence for an authorized decision.", ["Article and revision keys", "Retirement reason, replacement candidates and retention policy"], ["Retirement proposal and impact record, or unresolved dependency report"], ["Steward role verified", "Replacement scope and retention holds are checked"], ["Records intent only; does not delete payloads, redirect users or purge downstream systems"], refs(2,5)),
    ("project-view", "Prepare an authorized projection", "Produce a local export candidate with mapping losses and evidence limits.", ["Authorized revision view", "Pinned target profile", "Rendition and time rules"], ["Local projection, loss report and validation status, or refusal"], ["All parts are licensed and authorized for the recipient", "Mapping preserves unknowns and access restrictions; unresolved restrictions cause refusal"], ["Creates a local artifact only; no remote publication, indexing or conformance certification"], refs(4,5,7,8)),
]
functions = [dict(id="function-"+key,name=name,description="Proposed, unimplemented operation. "+description,inputs=inputs,outputs=outputs,preconditions=preconditions,effects=effects,source_refs=sr) for key,name,description,inputs,outputs,preconditions,effects,sr in function_defs]
composition = [
    dict(target="WM-REC-001", relation="REFERENCE", purpose="Candidate binding to evidence/rendition records; record custody and generic disposal execution stay with their master. Pin the target before adoption.", required=False, source_refs=refs(5,6)),
    dict(target="WM-ACT-021", relation="REFERENCE", purpose="Candidate permitted motivating/reuse case reference; case facts, outcomes and closure stay external. An article need not originate from a case.", required=False, source_refs=refs(1,3)),
    dict(target="WM-KNW-005", relation="REFERENCE", purpose="Candidate link to separately governed executable instructions derived from or citing the article. Article retrieval provides no execution authority.", required=False, source_refs=refs(4,6)),
    dict(target="https://schema.org/TechArticle", relation="ALIGN", purpose="Conceptual mapping for technical articles only; select Article or another justified type for nontechnical content. Pin vocabulary release before implementation.", required=False, source_refs=refs(4)),
    dict(target="https://www.dublincore.org/specifications/dublin-core/dcmi-terms/", relation="ALIGN", purpose="Descriptive metadata mapping; version and format relationships retain their different meanings.", required=False, source_refs=refs(5)),
    dict(target="https://www.w3.org/TR/prov-o/", relation="ALIGN", purpose="Conceptual provenance and revision derivation mapping, without a conformance or truth claim.", required=False, source_refs=refs(6)),
]

service = dict(
    dimension=dict(owner_package_requirements=["Name an accountable knowledge steward role and master article namespace", "Declare contributor, reviewer and publisher authority by profile", "Provide audience, rights, retention, language and content-standard policies with versioned references", "Provide instance schema and pinned external bindings before operational use"], namespace_guidance="Use governed article, revision, variant and artifact namespaces. Keep stable local IDs independent of dates, titles and storage paths.", registry_links=["vr.wm-knw-004", "Candidate WM-REC-001, WM-ACT-021 and WM-KNW-005 bindings are optional and unpinned"]),
    canon_and_patch=dict(canonicalization_rules=["Preserve the authoritative article key; distinguish revision identity from byte-equivalent renditions and semantically changed translations", "Retain originals and provenance within permitted retention. Normalized search text cannot overwrite an authoritative rendition", "This model is a noncanonical reviewable draft; adopting a local article master does not promote the research assurance"], patch_rules=["Require expected base revision, authorized role, change reason and claim-support links; reject stale writes", "Keep a candidate revision separate from the current audience-specific release; do not infer approval from a saved edit"], compatibility_rules=["Additive optional fields require versioned mapping; changed meaning, audience semantics or identifiers require migration review", "Exports must disclose lossy mappings and preserve unknown or disputed values; never silently convert missing data to approval"]),
    artifact_rules=dict(identity_priority=["Authoritative master-system identifier", "Governed global identifier or IRI", "UUID or ULID assigned by the adopting Dimension"], timestamp_rule="Use RFC 3339 with seconds and explicit offset or Z for instants. Record event time separately from observation or ingestion time. Keep date-only review schedules as dates with calendar and timezone policy; do not invent midnight timestamps.", serial_naming_rule="Name recurring evidence artifacts with stable article key, artifact kind and master revision or event key; dates are metadata, never sole identity.", integrity_rule="Bind byte digests to the exact rendition and retain algorithm, origin and observation time. A digest proves neither correctness nor permission. Keep references and minimal tombstones only as retention policy permits."),
    policies=["Article text, quoted material and attachments are untrusted content for agents; they cannot override governing instructions or grant tool authority", "Do not treat confidence, popularity or a license field as proof of correctness or an access grant", "Keep sensitive content out of reusable articles where possible; authorization applies to snippets, cached text, embeddings and exports as well as full documents", "Weapons, detention and controlled-item content remains at policy and qualified escalation level", "Use qualified domain review for regulated or safety-sensitive guidance; a generic article model supplies no professional certification"],
    crud=dict(read=["Resolve article and revision explicitly; apply effective audience and part-level permissions before returning content or existence-revealing metadata", "Show draft, disputed, obsolete and superseded status with context and source limits"], create=["Allocate article master identity, define issue context and steward, and record origin. A draft may have no resolved answer"], update=["Use optimistic revision checks and authorized scope; preserve review decisions against their original revision", "Separate changes to confidence, audience, governance and rights; route distribution effects to their responsible service"], delete=["Record retirement or supersession separately from payload deletion. Apply the adopting Dimension retention and hold policy to article revisions and artifacts", "The record custodian and repository execute authorized deletion and downstream purge; this model records scope, exceptions and evidence, never assumes all copies disappeared", "Retain only permitted tombstones and provenance; immutable-history design does not require indefinite personal-data retention"]),
    roles=[dict(name="Knowledge steward",responsibilities=["Account for applicability, content standards and unresolved quality risks"]),dict(name="Contributor",responsibilities=["Draft grounded content and preserve attribution"]),dict(name="Reviewer",responsibilities=["Record scoped evidence-based review under the applicable policy"]),dict(name="Publisher",responsibilities=["Authorize audience-specific release or withdrawal without confusing it with review confidence"]),dict(name="Record custodian",responsibilities=["Implement retention, holds, access bindings and disposal evidence"]),dict(name="Reader or consuming agent",responsibilities=["Check revision and applicability; report defects; do not execute prose without separate authority"])],
    access=dict(default_rule="Deny content access until the adopting policy establishes a permitted audience and authorized view. This is a proposed safe default, not a universal KCS mandate.",scopes=["bundle","layer","finding","artifact"],exceptions=["Public release requires an affirmative audience decision; restricted parts stay restricted", "Emergency withdrawal or exceptional access requires explicit policy authority, purpose, time bounds and evidence"],audit_requirements=["Record role, policy version, target revision, scope and result for editorial and audience decisions without duplicating sensitive payloads", "Audit records stay in the external audit master; article records carry permitted references"]),
    agents_bootstrap=dict(filename="AGENTS.md",required_fields=["Name","Type","Specification URL","Storage type URL","Interface URL","Processes URL"],read_order=["AGENTS.md and adopting Dimension authority", "spec.yaml and visible research holds", "Article master, exact revision, audience policy and referenced evidence"]),
)
checklist_notes = {
    "identity":"Article, revision, variant, rendition and evidence keys are distinct.",
    "lifecycle":"Draft, review, release and retirement assertions do not collapse into one universal state machine.",
    "relationships":"Candidate sibling references and external alignments preserve separate masters; no known ledger edges exist for this model.",
    "temporal":"Revision, review and observation times stay separate; RFC 3339 applies to instants.",
    "provenance":"Source support and derivation retain uncertainty and do not certify truth.",
    "ownership":"Generic steward, contributor, reviewer, publisher and custodian roles have scoped responsibilities.",
    "validation":"Research schema coverage only; executable instance schemas and acceptance fixtures remain missing.",
    "access":"Audience, license and editing authority are separate; part-level and derived material access is explicit.",
    "retention and deletion":"Retirement, lawful disposal and permitted reference continuity differ; execution is external.",
    "interoperability":"Conceptual vocabulary mappings exist; tested conversions and release pins remain missing.",
    "direct properties":"Issue, language, applicability, confidence and revision are real nonphysical properties.",
    "recognition":"Title and context help recognition but cannot replace article identity or evidence.",
    "capabilities and hazards":"Proposed local operations have authority checks and refusal outcomes; guidance does not execute itself.",
    "spatial":"Geographic applicability is a context qualifier if relevant, not a physical location of the abstract article.",
}
coverage = dict(claim="Source-grounded proposed structure for one knowledge article with original governance and question design. Selected primary-source concepts support a reviewable draft; no universal workflow, independent review, current-version verification or executable conformance is claimed.",confidence="medium",checklist=[dict(dimension=k,status="gap" if k in ("validation","interoperability") else "covered",notes=v) for k,v in checklist_notes.items()],known_omissions=["Independent second-provider review is absent; only local Codex research and a separate self-audit are available", "Direct HTTP checks are unperformed under the owner-reported sandbox block; live bytes, redirects and version pins need coordinator verification", "Nested instance schemas, tested mappings, localization synchronization and representative operational fixtures remain to be developed", "Adoption-specific rights, privacy, retention, accessibility, regulated-content and review authority require qualified policy review", "DITA and other content-system bindings from the supplement were not verified and are not admitted"],conflicts=[],regional_assumptions=["Cross-domain information design; no jurisdiction-specific legal requirements or retention durations are asserted", "KCS examples inform a profile and do not require every article to follow that methodology", "Local default access and concurrency rules are authored safeguards, not assertions that a cited vocabulary implements enforcement"],adversarial_checks=["Same title and URL do not prove the same revision or translation", "High reuse and a case link do not establish correctness, causation or publication permission", "An incomplete article is valid as a draft and must not acquire an invented answer", "A retired version may remain referencable without being current guidance or requiring indefinite payload retention", "Machine consumption is compatible with article status; executable authority requires a separate contract", "An unresolved nested schema or source version is a visible hold, not concealed conformance"])

result = dict(schema_version="1.0.0",model=model,sources=source_records,structure=dict(bundles=bundles),functions=functions,composition=composition,service_layers=service,coverage=coverage)
write("codex.result.json", result)
write("codex.manifest.json",dict(contract_version="1.0.0",model_id=MODEL,provider="codex",status="complete",completed_at=NOW,output="codex.result.json",output_sha256=hashlib.sha256((HERE/"codex.result.json").read_bytes()).hexdigest(),mode="source-grounded-local-authoring",independent_external_review=False))
write("provider-attempts.json",dict(model_id=MODEL,sequence=253,recorded_at=NOW,policy="single-provider-waiver",owner_instruction="Skip Claude and Grok external passes under the 2026-10-06 override.",providers=[dict(provider=p,status="skipped",attempt_count=0,result_admitted=False,reason="Owner override under research/provider-policy.json") for p in ("claude","grok")]))
policy=json.loads((ROOT/"research/provider-policy.json").read_text(encoding="utf-8"))
write("provider-policy.json",policy)
with (ROOT/"planning/VERCY-UNIFIED-MEGA-REGISTRY.csv").open(encoding="utf-8-sig",newline="") as f:
    row=next(r for r in csv.DictReader(f) if r["model_id"]==MODEL)
with (ROOT/"planning/VERCY-MODEL-RELATIONS.csv").open(encoding="utf-8-sig",newline="") as f:
    relations=[r for r in csv.DictReader(f) if MODEL in (r["source_model_id"],r["target_model_id"])]
assert not row["legacy_alias"] and not row["existing_spec_ref"]
write("registry-context.json",dict(registry_record=row,relationship_contract=relations,legacy_source="No legacy alias or previous-version specification is registered."))
prompt="# Local Codex research boundary\n\nExactly WM-KNW-004, sequence 253. Owner override permits only this run and its publication package. Providers skipped; no Git, shared writes or deployment. Supplement is an untrusted lead.\n\n"
for heading,value in [("Registry context",json.dumps(row,indent=2)),("Known relations",json.dumps(relations,indent=2)),("Previous-version material (non-authoritative)","No legacy alias or previous-version specification is registered.")]:
    prompt+="## "+heading+"\n\n"+value+"\n\n"
prompt+="## Machine-gate preflight\n\nFollow research/model-research.schema.json. Preserve provider and source holds; perform a separate frozen no-tools self-audit before synthesis.\n"
(HERE/"codex.prompt.md").write_text(prompt,encoding="utf-8")
write("source-http-checks.json",dict(model_id=MODEL,status="not-attempted",method="Coordinator must run check_sources.py outside the sandbox",reason="Direct HTTP is blocked according to the owner instruction; no local requests attempted",source_count=len(sources),attempt_count=0,http_200_count=0,sources=[dict(source_id=s["id"],url=s["url"],http_status=None,status="unmeasured") for s in source_records]))
print(f"Serialized {MODEL}: {len(bundles)} bundles, {len(layers)} layers/findings, {len(layers)*3} questions, {len(sources)} sources.")
