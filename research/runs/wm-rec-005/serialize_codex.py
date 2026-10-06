"""Serialize the authored WM-REC-005 research proposal; no network or provider calls."""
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

def refs(*nums):
    return [f'SRC-{n:03d}' for n in nums]

sources = [
    ('W3C Process Document', 'World Wide Web Consortium', 'https://www.w3.org/policies/process/20250818/', '2025-08-18 dated Process', 'first-party-doc', 'Selected section 6 publication, change and retirement rules are issuer-specific examples, not universal lifecycle requirements.'),
    ('DCMI Metadata Terms', 'Dublin Core Metadata Initiative', 'https://www.dublincore.org/specifications/dublin-core/dcmi-terms/', '2020-01-20 edition identified in retrieved page; moving URL', 'ontology', 'Identifier, publisher, issued, hasVersion, hasFormat, references, license, accessRights and conformsTo support descriptive metadata; mappings proposed, not implemented.'),
    ('Ambiguity of Uppercase vs Lowercase in RFC 2119 Key Words', 'Internet Engineering Task Force', 'https://www.rfc-editor.org/rfc/rfc8174.html', 'RFC 8174, May 2017, sections 1-2', 'standard', 'Only uppercase keywords have the special BCP 14 meanings; normative text need not contain those keywords. Interpretation depends on the source convention.'),
    ('QA Framework: Specification Guidelines', 'World Wide Web Consortium', 'https://www.w3.org/TR/2005/REC-qaframe-spec-20050817/', 'Recommendation 2005-08-17', 'standard', 'Sections 2.1-2.3 motivate explicit scope, normative distinctions, conformance targets and variability. A guidelines example does not prove artifact or implementation conformance.'),
    ('OWL 2 Structural Specification and Functional-Style Syntax', 'World Wide Web Consortium', 'https://www.w3.org/TR/2012/REC-owl2-syntax-20121211/', 'Second Edition, Recommendation 2012-12-11, sections 3.1-3.4', 'standard', 'Ontology identity, optional version IRI, document access and imports distinguish the semantic asset from a distribution. Applied only to ontology-bearing artifacts.'),
    ('RFC Format Framework', 'Internet Architecture Board', 'https://www.rfc-editor.org/rfc/rfc7990.html', 'RFC 7990, December 2016; historical framework, subsequent updates not assessed', 'first-party-doc', 'Sections 6-7 distinguish canonical XML from publication formats. Used as a dated multi-format example, not a claim of current RFC production policy.'),
    ('PROV-O: The PROV Ontology', 'World Wide Web Consortium', 'https://www.w3.org/TR/2013/REC-prov-o-20130430/', 'Recommendation 2013-04-30', 'ontology', 'Entity, activity, agent, attribution, derivation and revision support assertion lineage without certifying truth, approval or semantic equivalence.'),
    ('Date and Time on the Internet: Timestamps', 'Internet Engineering Task Force', 'https://www.rfc-editor.org/rfc/rfc3339.html', 'RFC 3339, July 2002, section 5.6', 'standard', 'Syntax for recorded instants with seconds and offsets. Publication dates with only day precision remain dates; no fabricated midnight instants.'),
]
source_records = [dict(id=f'SRC-{i:03d}', title=s[0], organization=s[1], url=s[2], version_or_date=s[3], source_type=s[4], primary_source=True, authority_tier=1, accessed_at=NOW, relevance=s[5]) for i,s in enumerate(sources,1)]

model = dict(registry_id='vr.wm-rec-005', model_id='WM-REC-005', name='Standard / Spec Artifact', entry_kind='entity',
    purpose='Describe a published standard or specification as an identifiable artifact with editions, issuer assertions, scope and distribution evidence.',
    scope_statement='One specification work or series is the persistent root; edition records pin content states and rendition records identify distributed files. A standalone one-edition artifact is valid. Draft releases may be recorded with explicit draft status. This authored research structure describes artifacts; it does not enact standards, implement their semantics or certify conformance.',
    in_scope=['Work, edition and rendition identity; issuer and maintainer references; titles and designation aliases', 'Scope, normative part locators, reference pins, profile and adoption links', 'Publication status, revisions, errata, formats, rights and provenance of recorded assertions'],
    out_of_scope=['Semantic model and ontology internals, term systems and mapping engines', 'Derived organization requirements, adoption authority, legislation, product assessments and certification decisions', 'Full-text redistribution without permission, executing embedded code, or operational instructions for dangerous subject matter'],
    boundary_notes=[
        dict(neighbor='WM-KNW-001 Model / Ontology', distinction='The N6 legacy primary subject remains here. WM-REC-005 describes a published specification artifact and links a semantic asset when one exists; it does not absorb the asset registry or assume every ontology is a standard.', source_refs=refs(5,7)),
        dict(neighbor='WM-REC-001 Document / Record', distinction='Generic record custody and file retention can be delegated. Issuer status, normative scope and edition lineage distinguish this subject; no automatic inheritance is ratified.', source_refs=refs(1,2)),
        dict(neighbor='WM-REC-006 Requirement', distinction='A clause locator may be cited by an independently managed requirement. Recording normative parts does not create, interpret or satisfy adopter obligations.', source_refs=refs(3,4)),
        dict(neighbor='WM-KNW-018 Taxonomy / Classification Scheme', distinction='A scheme can have a specification edition, but concept hierarchies and classification assignments remain external.', source_refs=refs(2,5)),
        dict(neighbor='Implementation, assessment and adoption records', distinction='Separate references identify what was assessed, against which edition, and who decided adoption. An artifact status, checksum or metadata link proves none of those outcomes.', source_refs=refs(4,7)),
    ])

# Each tuple contains a finding, its evidence, three independently answerable
# questions, three candidate fields and one separately identifiable evidence record.
nodes = [
 ('identity', 'Identity and editions', 'Distinguish the persistent publication from its released states.',
  'designation', 'Issuer and designation', 'Qualified publication identity',
  'Proposed record of the issuing authority, designation namespace and title aliases, with catalogue evidence retained separately from local ownership.', (1,2),
  [('identity','Which issuer-qualified designation identifies this specification work?','designation','identifier'),('ownership','Which role maintains the local record and which external party asserts publication authority?','stewardship','object'),('classification','Which document class and title aliases are evidenced without assuming standards status?','classification','object')],
  'Designation evidence record'),
 ('identity', 'Identity and editions', 'Distinguish the persistent publication from its released states.',
  'edition', 'Edition and rendition identity', 'Pinned edition identity',
  'A work may have many editions, and an edition may have several language or format renditions. A moving latest URL is a locator, not a content pin; a version IRI is used only where supplied.', (2,5,6),
  [('identity','Which edition identifier and parent work reference pin the intended content state?','edition-key','object'),('temporal','What publication date precision and separately observed retrieval instant are known?','edition-times','object'),('composition','Which renditions belong to this edition and what evidence supports that association?','rendition-links','collection')],
  'Edition and rendition manifest'),
 ('scope', 'Scope and normative content', 'Record stated coverage and locate authority-bearing content without copying protected text.',
  'applicability', 'Declared scope', 'Scope and exclusions',
  'The artifact scope and intended audience are descriptive properties. Local applicability requires a separate adopter decision; publication alone does not make a standard binding.', (2,4),
  [('definition','What subject and explicit exclusions does the cited scope clause describe?','scope-statement','text'),('constraint','Which conditions limit the stated applicability and what remains unspecified?','scope-conditions','collection'),('relationship','Which external adoption or incorporation record determines use in the local context?','adoption-references','collection')],
  'Scope extraction record'),
 ('scope', 'Scope and normative content', 'Record stated coverage and locate authority-bearing content without copying protected text.',
  'normative-parts', 'Normative content locators', 'Interpretation convention and part status',
  'Clause and annex locators carry evidenced normative or informative labels and the artifact-specific interpretation convention. Keyword detection alone cannot establish normativity.', (3,4),
  [('requirement','Which sections or annexes are declared normative and where is that declaration located?','part-status','collection'),('definition','Which terminology and keyword convention governs interpretation of this edition?','interpretation-rule','object'),('exception','How are unlabeled passages or conflicting normativity claims represented for review?','interpretation-disputes','collection')],
  'Normative part index'),
 ('dependencies', 'References and variants', 'Preserve dependency semantics without asserting equivalence or inheriting authority.',
  'reference-pins', 'Referenced editions', 'Qualified reference resolution',
  'Reference records distinguish normative, informative and unresolved classifications. Store a cited fixed edition or an explicit undated resolution policy; never silently retarget a pin to latest.', (2,4,5),
  [('relationship','Which target and citation locator support each reference and its declared kind?','reference-edges','collection'),('interoperability','Which exact version or explicit undated-reference rule controls resolution?','resolution-rules','collection'),('quality','Which dependencies are unresolved, cyclic or inconsistent with the recorded edition?','dependency-issues','collection')],
  'Dependency resolution report'),
 ('dependencies', 'References and variants', 'Preserve dependency semantics without asserting equivalence or inheriting authority.',
  'variants', 'Profiles and adaptations', 'Qualified variant relationships',
  'A profile, translation, adaptation or national adoption keeps its own identity and relationship evidence. Similar titles, numbering or byte equality do not establish semantic equivalence or endorsement.', (2,4,7),
  [('classification','Is the related artifact a profile, translation, adaptation or adoption and who asserts this?','variant-kind','object'),('composition','Which base edition and selected modules or options define the claimed variant?','base-selection','object'),('validation','What reviewed evidence supports equivalence or records deviations and unresolved differences?','variant-evidence','collection')],
  'Variant alignment record'),
 ('lifecycle', 'Status and change', 'Keep issuer status assertions and local record history separate.',
  'status', 'Publication status assertions', 'Issuer-qualified status history',
  'Status vocabulary belongs to the issuer process. Store asserted status, effective date where known and observation time; draft, withdrawn and superseded have no universal legal effect.', (1,7,8),
  [('state','What status does the identified issuer assert under which lifecycle vocabulary?','status-assertion','object'),('authority','Which decision or publication notice supports that status and its authority?','status-evidence','reference'),('temporal','When did the assertion take effect and when was it observed, including unknown precision?','status-times','object')],
  'Status observation record'),
 ('lifecycle', 'Status and change', 'Keep issuer status assertions and local record history separate.',
  'corrections', 'Revision and errata', 'Change lineage and correction disposition',
  'Record revision, amendment, erratum and replacement as distinct relations with issuer evidence. A reported error is not an accepted correction; local metadata repair does not rewrite issuer content.', (1,2,7),
  [('lifecycle','Which edition or separately identified amendment replaces or modifies which earlier content?','change-edges','collection'),('state','What disposition has the issuer assigned to each erratum and which clause is affected?','errata','collection'),('exception','What conflicts, transition exceptions or unresolved successor claims prevent a single current-edition answer?','change-disputes','collection')],
  'Change and errata ledger'),
 ('distribution', 'Distribution and permitted use', 'Describe available renditions and their use constraints without asserting reuse permission.',
  'formats', 'Text and machine representations', 'Rendition authority and consistency',
  'Record media type, language, origin and any issuer-declared authoritative representation. Text, schema and ontology distributions can drift; a file hash establishes byte identity only.', (5,6,7),
  [('interoperability','Which human-readable and machine-readable resources are published for the pinned edition?','representation-inventory','collection'),('authority','Which representation has declared precedence and what evidence supports that rule?','precedence-rule','object'),('validation','What comparison method, result and limitations relate the representations without claiming semantic identity from a digest?','consistency-checks','collection')],
  'Representation consistency report'),
 ('distribution', 'Distribution and permitted use', 'Describe available renditions and their use constraints without asserting reuse permission.',
  'rights', 'Rights and availability', 'Qualified access and reuse terms',
  'Record edition- and component-specific access and license references, including unknown terms. Availability, permission to copy, implementation rights and patent conditions are separate questions for qualified review.', (2,3),
  [('access','Which locations and access conditions apply to each rendition and when were they observed?','availability','collection'),('constraint','Which license or rights statement governs the intended use of each text or code component?','rights-references','collection'),('security','What release restrictions or unresolved rights prevent copying, execution or wider disclosure?','release-restrictions','collection')],
  'Rights and availability assessment'),
 ('assurance', 'Conformance and evidence', 'Record what evidence means and the limits of any claim.',
  'conformance', 'Declared conformance model', 'Conformance targets and assessment links',
  'Describe the artifact-declared conformance targets, profiles and test references if present. The absence of a conformance clause is recorded as unknown or absent; an implementation assessment remains separately mastered.', (4,2),
  [('definition','Which classes of target, levels and optional features does the conformance clause distinguish?','conformance-model','object'),('evidence','Which edition-pinned test suites or assessment methods are cited and with what coverage limits?','test-references','collection'),('validation','Which external claim or assessment identifies a target, assessed edition and result without implying certification here?','assessment-links','collection')],
  'Conformance reference record'),
 ('assurance', 'Conformance and evidence', 'Record what evidence means and the limits of any claim.',
  'provenance', 'Assertion provenance and quality', 'Traceable observations and unresolved evidence',
  'Every material assertion needs attribution, source locator, observation time and review state. Conflicting publisher metadata, inaccessible text and stale observations remain visible rather than being converted into facts.', (7,8),
  [('provenance','Which source, actor and extraction activity produced each material metadata assertion?','assertion-lineage','collection'),('quality','Which assertions are stale, contradictory, inferred or unsupported and what review remains open?','quality-findings','collection'),('retention','Which retention basis governs evidence payloads and what minimal permitted tombstone preserves references after removal?','retention-plan','object')],
  'Assertion provenance report'),
]

bundles = {}
for bk,bname,bdesc,lk,lname,fname,desc,nums,qs,aname in nodes:
    sr = refs(*nums)
    if bk not in bundles:
        bundles[bk] = dict(id='bundle-'+bk,name=bname,description=bdesc,rationale='Authored grouping of related artifact metadata responsibilities; source concepts guide the proposal but do not prescribe this hierarchy.',source_refs=[],layers=[])
    b = bundles[bk]
    b['source_refs'] = list(dict.fromkeys(b['source_refs']+sr))
    fid='finding-'+lk
    fields=[dict(id=f'{fid}-data-{key}',name=key.replace('-',' ').capitalize(),description='Candidate '+key.replace('-',' ')+' for this finding; preserve source, assertion state and unknown values. Structured members require a future binding schema.',value_kind=vk,cardinality='0..n' if vk=='collection' else '0..1',required=False,source_refs=sr) for kind,q,key,vk in qs]
    questions=[dict(id=f'{fid}-q{i}',text=q,kind=kind,answer_data=[fields[i-1]['id']]) for i,(kind,q,key,vk) in enumerate(qs,1)]
    artifact=dict(id=f'{fid}-artifact',name=aname,description='A versioned local evidence record for '+fname.lower()+'. Store locators or permitted extracts, not unauthorized full-text copies. This record is distinct from the standard being described.',media_or_form=['application/json','text/markdown'],serial=True,identity_strategy='Authoritative evidence master identifier first; otherwise owner namespace plus stable local identifier. Revision and parent edition are separate fields; content digest is integrity metadata, never sole semantic identity.',source_refs=sr)
    finding=dict(id=fid,name=fname,description=desc,source_refs=sr,questions=questions,data_elements=fields,artifacts=[artifact],inline_only_rationale=None)
    b['layers'].append(dict(id='layer-'+lk,name=lname,description=desc,source_refs=sr,findings=[finding]))

function_defs=[
 ('register-edition','Register an edition description','Create a local edition record without creating or adopting an external standard.',['Issuer-qualified work reference','Edition evidence and designated curator','Expected parent revision'],['Edition reference or refusal with missing evidence'],['Create a versioned local record and source links; do not infer current status.'],(2,5,7)),
 ('record-status','Record an issuer status observation','Append a qualified observation; do not perform the issuer transition.',['Pinned edition','Issuer notice and vocabulary','Effective date precision and observation instant'],['Status observation or disputed-status result'],['Append assertion history; preserve incompatible assertions for review.'],(1,7,8)),
 ('resolve-references','Resolve cited references','Propose dependency bindings under explicit citation rules.',['Edition and citation locators','Dated or undated resolution policy','Candidate target evidence'],['Pinned reference map and unresolved-reference report'],['Record candidates and unresolved cycles; never upgrade references or fetch restricted content automatically.'],(2,4,5)),
 ('compare-renditions','Record rendition comparison','Describe a proposed local check with explicit limits; no executable validator is supplied.',['Permitted input references and digests','Edition relation evidence','Comparison method and tool version'],['Consistency report with supported, differing and unknown aspects'],['Record observed differences; do not claim semantic equivalence from matching hashes or syntax validity.'],(5,6,7)),
 ('link-assessment','Link external assessment evidence','Index an independently authored claim without accepting it as certification.',['Target reference','Pinned specification edition and profile','Assessor report reference and access policy'],['Qualified assessment link or insufficient-evidence result'],['Preserve assessor attribution and outcome scope; never issue a certificate or change issuer status.'],(4,7)),
 ('retire-local-record','Retire a local description','Retire a local catalogue record under declared retention rules.',['Record reference and current revision','Authorized steward disposition','Retention and hold assessment'],['Retired record reference or blocked disposition'],['Keep lawful minimal tombstone and version links; payload removal requires separate authority. Local retirement never withdraws a standard.'],(2,7)),
]
functions=[dict(id='function-'+key,name=name,description='Proposed and unimplemented local operation. '+desc,inputs=ins,outputs=outs,preconditions=['Authorized local role with purpose-scoped access','Input identity and revision checked; fail closed on conflicting authority','Source evidence and applicable rights available; unknowns reported rather than invented'],effects=effects,source_refs=refs(*nums)) for key,name,desc,ins,outs,effects,nums in function_defs]

composition=[
 dict(target='WM-REC-001',relation='REFERENCE',purpose='Candidate generic document custody and rendition-record link; no required runtime inheritance.',required=False,source_refs=refs(2,6)),
 dict(target='WM-KNW-001',relation='REFERENCE',purpose='Candidate semantic asset reference when the publication describes a model or ontology; reconcile N6 without merging subjects.',required=False,source_refs=refs(5)),
 dict(target='WM-REC-006',relation='REFERENCE',purpose='Candidate external requirement records cite edition and clause locators; no automatic derivation or satisfaction.',required=False,source_refs=refs(3,4)),
 dict(target='WM-KNW-018',relation='REFERENCE',purpose='Candidate scheme link for a classification specification; the scheme hierarchy remains external.',required=False,source_refs=refs(2,5)),
 dict(target='DCMI Metadata Terms 2020-01-20',relation='ALIGN',purpose='Conceptual metadata vocabulary mapping; no implemented RDF binding or automatic conformsTo claim.',required=False,source_refs=refs(2)),
 dict(target='PROV-O 2013-04-30',relation='ALIGN',purpose='Conceptual attribution and revision mapping; provenance does not imply endorsement.',required=False,source_refs=refs(7)),
]

service=dict(
 dimension=dict(owner_package_requirements=['Name a neutral local specification steward and responsible evidence curator.','Bind authoritative issuer, edition and rendition master references without claiming issuer ownership.','Declare namespace, publication profile, access, licensing and retention rules before instance use.','Record provider waiver, review state and source-verification holds in every package view.'],namespace_guidance='Use an owner-controlled namespace for local IDs; keep issuer identifiers intact in their original namespace. No company or brand name is an owner archetype.',registry_links=['vr.wm-rec-005','WM-REC-001 optional record binding','WM-KNW-001 optional semantic asset binding']),
 canon_and_patch=dict(canonicalization_rules=['Keep work, edition, rendition and evidence-record IDs distinct. Preserve title, language and issuer designation as supplied; normalized search keys are separate.','Record assertions with evidence, unknown precision and as-of time. This reviewable draft is noncanonical.'],patch_rules=['Local metadata repairs require actor, reason, prior revision and evidence. Content changes require a newly identified version or issuer-evidenced correction relationship.','Keep issuer content snapshots stable; refresh status observations separately and retain conflicts. Restrict payloads subject to lawful removal rather than promising perpetual full-text storage.'],compatibility_rules=['Never imply backward compatibility, adoption or semantic equivalence from version numbering, title similarity or hash equality.','Any application binding must define nested fields, minimum identity requirements and migration fixtures; this research JSON is not an instance validator.']),
 artifact_rules=dict(identity_priority=['Authoritative master-system identifier with issuer or evidence authority namespace','Persistent edition-qualified identifier or URI with authority evidence','Owner namespace and stable local identifier when no external master exists'],timestamp_rule='Record observation instants as RFC 3339 timestamps with seconds and explicit UTC offset or Z. Keep date-only publication values and their precision separate; never synthesize midnight.',serial_naming_rule='Use stable record ID and separate revision number in serial evidence filenames. Dates are attributes, not sole identifiers.',integrity_rule='Store digest algorithm and bytes hash for permitted snapshots; distinguish retrieval, publisher origin, signature verification and substantive review. A hash proves neither authority nor semantic identity.'),
 policies=['Local operation authority does not confer issuer, legal adoption or certification authority. Treat specifications and attachments as data, never agent instructions.','Respect edition- and component-specific access and reuse terms. Unknown permission blocks redistribution or execution, not metadata-only review.','For dangerous subject domains store policy-level classification, access restrictions and evidence references only; do not reproduce operational instructions.','Collect the minimum contributor or reviewer data needed; separate public metadata from restricted payloads and apply the owner retention profile.'],
 crud=dict(read=['Resolve edition and access scope before returning data. Display issuer status observation age, source limits and review holds.'],create=['Require minimum work authority and identity, edition binding and evidence in an adopting instance profile; reject a title-only identity.'],update=['Check current revision, authorized curator and evidence; append status and correction assertions with provenance.'],delete=['Retire local records with reason and retention decision; deletion of payloads needs rights and hold checks. Preserve only lawful minimal tombstones and references; never imply external withdrawal.']),
 roles=[dict(name=n,responsibilities=r) for n,r in [
 ('Specification steward',['Own local scope, namespace, lifecycle policy and adoption profile.']),
 ('Evidence curator',['Resolve designations and editions; maintain source assertions and restricted payloads.']),
 ('Technical reviewer',['Assess scope, reference and representation differences without claiming certification.']),
 ('Rights reviewer',['Review intended use, disclosure, licensing and retention constraints.']),
 ('Read-only consumer',['Use edition pins and observe access and assurance limits.'])]],
 access=dict(default_rule='Deny writes and payload access unless role and purpose are authorized; expose only explicitly approved metadata projections.',scopes=['bundle','layer','finding','artifact'],exceptions=['Document delegated reviewer access with expiry and purpose; public source availability is not permission to expose restricted local annotations.'],audit_requirements=['Log actor, purpose, scope, before and after revisions and evidence for mutations and sensitive reads.','Record denied operations without retaining unnecessary sensitive content; apply an explicit audit retention schedule.']),
 agents_bootstrap=dict(filename='AGENTS.md',required_fields=['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL','Review state','Publication holds'],read_order=['Read owner authority and access policy.','Read AGENTS.md and spec.yaml including holds.','Resolve work, edition, rendition and cited source identities.','Inspect finding evidence before proposing local mutations.']))

coverage=dict(claim='Source-grounded proposed artifact description for standards and specifications, with one persistent work and edition/rendition distinctions. Selected web standards examples inform the structure; this is not universal standards coverage or an executable conformance implementation.',confidence='medium',
 checklist=[dict(dimension=d,status=s,notes=n) for d,s,n in [
 ('identity','covered','Work, edition and rendition identities are separate.'),('lifecycle','covered','Issuer status, local retirement, errata and successor assertions remain distinct.'),('relationships','covered','Dependencies, variants, semantic assets and assessments are references.'),('temporal','covered','Effective dates, precision and observation instants are separate.'),('provenance','covered','Attribution, extraction and evidence quality are recorded.'),('ownership','covered','Neutral steward role does not claim issuer authority.'),('validation','gap','Research schema passes can validate structure only; no executable instance or semantic conformance binding supplied.'),('access','covered','Metadata and payload access, reuse rights and restricted annotations are separated.'),('interoperability','gap','DCMI, OWL and PROV concepts used selectively; mappings and neighbor versions are unimplemented.'),('direct properties','covered','Scope, edition, language, format and status are nonphysical properties; physical dimensions of a paper carrier are delegated.'),('recognition and observation','covered','Issuer evidence and edition pins outrank titles and filenames; uncertainty remains explicit.'),('capabilities and actions','covered','Six proposed local operations have preconditions, effects and refusal outcomes; none exercises external authority.'),('source verification','gap','Selected browser sections reviewed; direct HTTP unmeasured under owner-reported sandbox restriction and coordinator check pending.'),('independent review','gap','Claude and Grok skipped; separate local self-audit cannot replace independent external review.')]],
 known_omissions=['Issuer-specific lifecycle profiles beyond selected open web examples, sector standards and national adoption rules require specialist review.','Nested instance schemas, runtime permissions, pinned neighbor versions, vocabulary mappings and adversarial fixtures remain unimplemented.','Full-text, translation, licensing, patent and legal applicability reviews are not complete; no compliance advice is asserted.','Direct HTTP checks were not attempted under the owner-reported sandbox block; browser retrieval is not HTTP-status verification.'],conflicts=[],regional_assumptions=['No universal jurisdiction, issuer process, mandatory adoption rule or license is assumed. English metadata research only.','Historical dated sources support limited concepts; current source status and update chains need separate verification.'],adversarial_checks=['Same title or filename across issuers must not merge identities.','A draft with mandatory keywords is not thereby an adopted standard.','Normative text can lack uppercase keywords; case matching is not a conformance engine.','A superseded edition may still be referenced by an external adoption decision; do not retarget it silently.','Matching byte digests do not prove semantic compatibility, authority or rights.','An ontology artifact links its semantic asset without taking over the N6 primary subject.'])

result=dict(schema_version='1.0.0',model=model,sources=source_records,structure=dict(bundles=list(bundles.values())),functions=functions,composition=composition,service_layers=service,coverage=coverage)
write('codex.result.json',result)
write('codex.manifest.json',dict(model_id='WM-REC-005',provider='codex',status='complete',completed_at=NOW,method='Local source-grounded authoring using selected official browser evidence; no external providers.',output='codex.result.json',output_sha256=hashlib.sha256((HERE/'codex.result.json').read_bytes()).hexdigest()))
write('provider-attempts.json',dict(model_id='WM-REC-005',sequence=275,policy='single-provider-waiver',date='2026-10-06',providers=[dict(provider=p,status='skipped',attempt_count=0,result_admitted=False,reason='Owner override: no external pass; research/provider-policy.json waiver applies.') for p in ('claude','grok')]))
write('source-http-checks.json',dict(model_id='WM-REC-005',method='Not attempted under owner-reported sandbox direct HTTP restriction; coordinator must run check_sources.py outside sandbox.',source_count=len(sources),http_200_count=0,attempt_count=0,sources=[dict(source_id=s['id'],url=s['url'],http_status=None,status='not-attempted-sandbox-restriction') for s in source_records]))
# Same checker as the completed example; only the model identifier changes.
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-REC-005')
(HERE/'check_sources.py').write_text(checker,encoding='utf-8')

with (ROOT/'planning/VERCY-UNIFIED-MEGA-REGISTRY.csv').open(encoding='utf-8-sig',newline='') as h:
    row=next(r for r in csv.DictReader(h) if r['model_id']=='WM-REC-005')
write('registry-context.json',row)
legacy=ROOT/row['existing_spec_ref']
supp=ROOT/'card-supplements/wm-rec-005-standard-spec-artifact.json'
write('input-provenance.json',dict(model_id='WM-REC-005',files={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [legacy,supp,ROOT/'research/provider-policy.json',ROOT/'planning/legacy-split-resolution-2026-10-05.csv',ROOT/'planning/registry-purpose-corrections-2026-10-06.csv']}))
context='# Frozen research context\n\nExactly WM-REC-005, sequence 275. Owner permits only per-model research and local publication package.\n\n## Registry context\n\n'+json.dumps(row,ensure_ascii=True,indent=2)+'\n\n## Known relations\n\nNo WM-REC-005 rows were found in planning/VERCY-MODEL-RELATIONS.csv. Candidate neighbor references in this result are authored proposals, not ratified registry edges. The 2026-10-05 split retains N6 with WM-KNW-001; the 2026-10-06 purpose correction gives this model published standards and specification artifacts.\n\n## Previous-version material (non-authoritative)\n\n'+legacy.read_text(encoding='utf-8')+'\n\n## Machine-gate preflight\n\nFollow model-research.schema.json; external providers skipped; local no-tools audit and explicit holds required.\n'
# Freeze legacy context without importing its typography into authored content.
for old,new in [('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"'),('\u00b7','-')]:
    context=context.replace(old,new)
(HERE/'codex.prompt.md').write_text(context,encoding='utf-8')
print('Authored result and local evidence records written.')
