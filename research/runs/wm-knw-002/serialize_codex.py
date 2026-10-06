"""Serialize one source-grounded WM-KNW-002 research draft; no external writes."""
import csv
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
NOW = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def write(name, value):
    (HERE / name).write_text(json.dumps(value, ensure_ascii=True, indent=2) + '\n', encoding='utf-8')

def refs(*nums):
    return [f'SRC-{n:03d}' for n in nums]

source_rows = [
    ('Tags for Identifying Languages', 'Internet Engineering Task Force', 'https://www.rfc-editor.org/rfc/rfc5646', 'RFC 5646, September 2009', 'standard', 'Sections 2-4 distinguish tag syntax, registered components, private agreement and canonicalization. A tag is metadata, not proof of linguistic identity.'),
    ('Language Subtag Registry', 'Internet Assigned Numbers Authority', 'https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry', 'Browser-observed File-Date 2026-09-17; direct snapshot digest pending', 'registry', 'Typed subtag records and registry metadata support versioned references. Selected header and records inspected; no exhaustive registry audit or local snapshot verified.'),
    ('Matching of Language Tags', 'Internet Engineering Task Force', 'https://www.rfc-editor.org/rfc/rfc4647', 'RFC 4647, September 2006', 'standard', 'Section 3 distinguishes filtering from lookup, language priority and application-defined defaults. Selection does not establish translation equivalence.'),
    ('SKOS Simple Knowledge Organization System Reference', 'World Wide Web Consortium', 'https://www.w3.org/TR/skos-reference/', 'Recommendation 2009-08-18', 'ontology', 'Sections 3-5, 8-10 distinguish concepts, schemes, lexical labels and mappings. S14 limits preferred labels per language tag; exactMatch is not owl:sameAs.'),
    ('Unicode Normalization Forms', 'Unicode Consortium', 'https://www.unicode.org/reports/tr15/tr15-58.html', 'Revision 58, Unicode 18.0.0, 2026-08-12 as browser-observed', 'standard', 'Sections 1-4 distinguish canonical and compatibility normalization and conformance. Preserve originals; normalization alone proves neither semantic identity nor visual safety.'),
    ('Unicode Locale Data Markup Language', 'Unicode Consortium', 'https://www.unicode.org/reports/tr35/tr35-78/tr35.html', 'Revision 78, version 48.2, 2026-03-03 as browser-observed', 'standard', 'Core sections 3-4 distinguish locale identifiers, inheritance, likely subtags and matching. Select and pin actual locale data before adopting formatting behavior.'),
    ('About TBX', 'TBX Council', 'https://www.tbxinfo.net/tbx-about/', 'Undated first-party overview accessed 2026-10-06', 'first-party-doc', 'Overview supports terminology exchange and dialect selection only. It does not establish a current ISO edition, detailed data categories or executable TBX conformance.'),
    ('PROV-O: The PROV Ontology', 'World Wide Web Consortium', 'https://www.w3.org/TR/prov-o/', 'Recommendation 2013-04-30', 'ontology', 'Sections 3-4 support entity, activity, agent, attribution, derivation and revision references. Attribution is not approval, rights ownership or evidence of truth.'),
    ('XLIFF Version 2.1', 'OASIS', 'https://docs.oasis-open.org/xliff/xliff-core/v2.1/os/xliff-core-v2.1-os.html', 'OASIS Standard, 2018-02-13', 'standard', 'Core segment state and source/target structures support translation workflow references. An imported state does not certify linguistic adequacy or domain approval.'),
]
sources = [dict(id=f'SRC-{i:03d}', title=t, organization=o, url=u, version_or_date=v, source_type=k, primary_source=True, authority_tier=2 if k=='first-party-doc' else 1, accessed_at=NOW, relevance=r) for i,(t,o,u,v,k,r) in enumerate(source_rows,1)]

model = dict(
    registry_id='vr.wm-knw-002', model_id='WM-KNW-002', name='Language / Terminology', entry_kind='aggregate',
    purpose='Describe a governed linguistic reference package connecting language and script profiles, glossary editions, terminology usage, translation assessments and locale selections.',
    scope_statement='One independently versioned reference package is the aggregate root. It groups typed local profile, membership, assessment and edition records while referencing external language registries and separately mastered concepts and terms. A package need not contain every optional component. It is neither the language itself nor a universal termbase or translation engine.',
    in_scope=['Package identity, language and script references, varieties and uncertain language observations', 'Glossary membership and edition policy with references to concept and term masters', 'Context-specific usage and translation assessments with review evidence', 'Locale selection, normalization policy and interchange projections with explicit loss reports'],
    out_of_scope=['Authoritative global language registration and political recognition of varieties', 'Concept and term master identity or general ontology axioms, delegated to WM-KNW-006 and WM-KNW-001', 'Creative works, full translation memories, unrestricted corpora, translation service execution and general rights or territory masters', 'Operational translation approval, certified linguistic correctness and automatic inference of a person\'s identity from language'],
    boundary_notes=[
        dict(neighbor='WM-KNW-006 Concept / Term', distinction='Registry parent_ids makes WM-KNW-002 a candidate organizational parent. Keep semantic concept and term master identities external; this aggregate owns package membership, usage assertions and edition-specific projections, not a second concept master.', source_refs=refs(4,7)),
        dict(neighbor='WM-KNW-001 Model / Ontology', distinction='Vocabulary arrangements and external mappings are references, not imported formal domain axioms or evidence that the described world has a given structure.', source_refs=refs(4)),
        dict(neighbor='WM-XCT-011 Identifier Scheme', distinction='Language and script code schemes remain external masters. Store scheme, version and typed code references; display names cannot become identifiers.', source_refs=refs(1,2)),
        dict(neighbor='WM-MED-001 Creative Work', distinction='Translation assessment links source and target record versions; the creative work and its renditions remain externally mastered.', source_refs=refs(8,9)),
        dict(neighbor='WM-KNW-003 Intellectual Property Right and territory reference schemes', distinction='Store permission and region references only. A locale region does not establish nationality, residence, territorial sovereignty or reuse rights.', source_refs=refs(1,6,8)),
    ])

# All questions, candidate fields, lifecycle and service rules below are proposed
# local modeling choices informed by the cited evidence, not normative quotations.
defs = [
('reference', 'Linguistic reference', 'Typed language and script evidence without invented authority.', [1,2], [
 ('package', 'Package identity and remit', 'Root identity separates the governed package from every registry, glossary edition and linguistic subject.', [2,8],
  [('identity','Which master identifier, namespace and revision identify this reference package?', ['packageId','namespace','revision','masterSystemRef']),
   ('classification','Which package components and domains are included, optional or expressly excluded?', ['componentKinds','domainRefs','scopeExclusions']),
   ('ownership','Which steward controls this package and which authorities control its external records?', ['stewardRef','delegationEvidence','externalAuthorityRefs']),
   ('lifecycle','What distinguishes a working package from a released, superseded or retired edition?', ['packageState','editionRefs','transitionPolicy'])],
  [('package-key','Package key','Authoritative root key and revision; never derived from a label.','identifier','1',True),('remit','Package remit','Component kinds, scope, stewardship and external master references.','object','1',True)],
  'Package authority statement','Signed or attributable remit, master references and edition policy.'),
 ('tags', 'Language and script references', 'Record submitted tags and typed scheme references; separate syntax, registry validity and content-language evidence.', [1,2],
  [('identity','Which original tag or typed language and script codes were supplied and from which registry snapshot?', ['originalTag','schemeRef','recordType','code','snapshotRef']),
   ('validation','Does the selected profile distinguish well-formed, registered, deprecated and private-use values?', ['validationProfile','checks','deprecatedPreferredValue','privateAgreementRef']),
   ('evidence','What supports the asserted language or script of this content and what remains unknown?', ['contentVersionRef','assertionMethod','evidenceRef','uncertainty']),
   ('exception','How are mixed, undetermined, absent and unregistered variety descriptions represented without guessed tags?', ['unknownReason','segmentRefs','localDescription','reviewState'])],
  [('tag-observation','Tag observation','Original value, typed registry references, result and observation scope.','object','0..n',False),('registry-pin','Registry snapshot','Registry URL, observed file date, retrieval record and digest when verified.','reference','0..n',False)],
  'Tag validation report','Records input, profile, registry pin, distinct checks and unresolved evidence.')]),
('expression', 'Expression and usage', 'Keep community usage evidence separate from globally stable concept identity.', [1,4], [
 ('variety', 'Variety and writing context', 'Treat variety classification, orthography and writing context as sourced assertions within a named remit.', [1,2,6],
  [('classification','Which variety, register or orthography is described and who recognizes that description?', ['varietyDescription','register','authorityRef','recognitionScope']),
   ('relationship','Which languages, scripts and regions are linked by evidence rather than assumed one-to-one?', ['languageRefs','scriptRefs','regionRefs','relationshipEvidence']),
   ('temporal','During which period and in which community context does the usage assertion apply?', ['effectivePeriod','communityContext','evidenceDate']),
   ('exception','How are contested names, multiple scripts and absent registry codes retained for review?', ['alternativeAssertions','disputeRefs','localIdentifier','resolutionState'])],
  [('variety-assertions','Variety assertions','Sourced claims with claimant, context, dates and dispute state; no political recognition implied.','collection','0..n',False),('writing-context','Writing context','Orthography and script references; rendering direction requires a separate text/layout profile.','object','0..n',False)],
  'Variety evidence note','Attributable usage evidence and dissent without automatic registry recognition.'),
 ('designations', 'Concept references and designations', 'A designation belongs to a language and usage context; equal text cannot merge concept identities.', [4,7],
  [('relationship','Which externally mastered concept and term versions does each package designation reference?', ['conceptRef','termRef','masterVersion','membershipId']),
   ('definition','Which definition or scope-note version explains the intended sense for this package?', ['definitionRef','scopeNoteRef','domainRef','editionRef']),
   ('state','Which designation is preferred, admitted, hidden or deprecated under the declared usage profile?', ['designationStatus','languageTag','profileRef','authorityRef']),
   ('constraint','How are homonyms, synonyms and competing preferred labels kept distinct in each export projection?', ['senseRefs','lexicalForms','conflictSet','projectionPolicy'])],
  [('designation-membership','Designation membership','Local membership key, concept/term version references, language and usage status.','object','0..n',False),('sense-context','Sense context','Pointers to definition and scope-note versions, never an independent concept master.','reference','0..n',False)],
  'Designation usage register','Edition-specific use of externally mastered designations; source revisions remain resolvable.')]),
('glossary', 'Glossary stewardship', 'Versioned membership and scoped editorial authority.', [4,7,8], [
 ('edition', 'Glossary editions and membership', 'Release an explicit membership snapshot rather than allowing live upstream edits to silently rewrite an edition.', [4,7,8],
  [('composition','Which concept and term references belong to this glossary edition and which are deliberately absent?', ['editionId','membershipRefs','exclusionNotes','componentPins']),
   ('temporal','Which release date, validity interval and upstream versions describe the edition?', ['releaseTime','validityInterval','upstreamPins']),
   ('quality','How are coverage counts, missing languages and unresolved definitions reported for this exact snapshot?', ['countMethod','denominator','missingLanguages','unresolvedRefs']),
   ('interoperability','Which scheme links and hierarchy projections are exported without treating them as formal domain axioms?', ['schemeRefs','relationProjection','mappingProfile','lossNotes'])],
  [('edition-manifest','Edition manifest','Stable edition identity, membership pins, coverage counts and release evidence.','object','0..n',False),('membership-set','Membership set','Concept and designation version references within the edition.','collection','0..n',False)],
  'Glossary edition manifest','Versioned membership and dependencies with omissions and projection constraints.'),
 ('decisions', 'Editorial authority and revision', 'A local edit proposal cannot acquire authority merely because an agent or importer supplied it.', [8],
  [('authority','Who may approve a designation change or glossary release within this package?', ['roleRef','authorityScope','delegationRef','approvalRule']),
   ('process','Which proposal, review and decision records justify a change from the prior edition?', ['proposalRef','reviewRefs','decisionRef','baseRevision']),
   ('access','Which contributors or consumers may read restricted notes, pending terms or licensed extracts?', ['accessPolicy','recipientScope','licenseEvidence','redactionRule']),
   ('retention','What retires an edition and governs retention or removal of private contribution evidence?', ['retirementBasis','retentionSchedule','holdRef','tombstonePolicy'])],
  [('editorial-decision','Editorial decision','Proposed change, authority, approval or rejection, effective time and evidence.','object','0..n',False),('edition-policy','Edition policy','Read, release, revision, licensing and retention constraints.','reference','0..1',False)],
  'Editorial decision log','Revision-bound decisions with limited-access reviewer evidence and retention rules.')]),
('translation', 'Translation assessment', 'Contextual cross-language assessments with separate work and workflow masters.', [4,8,9], [
 ('equivalence', 'Contextual equivalence', 'Store the purpose and evidence of a proposed cross-language relation; matching text or tags supplies no equivalence proof.', [4,9],
  [('relationship','Which source and target concept or term versions are compared in the stated direction?', ['sourceRef','sourceVersion','targetRef','targetVersion','direction']),
   ('classification','Which profile defines exact, approximate, partial, absent or disputed equivalence for this use?', ['relationProfile','assessmentValue','domain','intendedUse']),
   ('evidence','Which examples and counterexamples support the equivalence assessment?', ['supportRefs','counterexampleRefs','reviewerRef','uncertainty']),
   ('constraint','What prevents the assessment from becoming universal identity or approval outside its scope?', ['scopeLimits','excludedUses','inferencePolicy','expiryCondition'])],
  [('equivalence-assessment','Equivalence assessment','Directed, versioned, purpose-specific assessment; its statuses are local and not automatic SKOS predicates.','object','0..n',False),('mapping-proposal','Mapping proposal','Optional candidate SKOS mapping with explicit relation semantics and review.','object','0..n',False)],
  'Equivalence assessment record','Assessment basis and counterevidence; no automatic reverse or transitive inference.'),
 ('review', 'Translation review and change impact', 'Keep imported workflow state, local approval and continued applicability separate.', [8,9],
  [('state','What translation workflow state was imported and what local review decision actually exists?', ['importedState','localDecision','stateProfile','reviewEvidence']),
   ('provenance','Which source and target content versions, transformation method and reviewers produced this assessment?', ['contentRefs','versionPins','methodRef','reviewerRefs','activityRef']),
   ('requirement','Which domain qualification and acceptance criteria are required before a translation can be used?', ['intendedUse','qualificationRule','criteriaRefs','acceptanceEvidence']),
   ('event','Which upstream change suspends the assessment and triggers another review?', ['changeEventRef','affectedVersion','staleFlag','reviewTrigger'])],
  [('translation-review','Translation review','Review evidence and scoped decision against source and target versions.','object','0..n',False),('staleness-record','Staleness record','Change references and pending reassessment without deleting prior decisions.','object','0..n',False)],
  'Translation review dossier','Version-bound human or automated contributions; imported final state is not local approval.')]),
('processing', 'Text and locale profiles', 'Versioned processing policies preserve originals and distinguish inference from observation.', [3,5,6], [
 ('normalization', 'Lexical preservation and normalization', 'Canonical or compatibility transformations are declared projections, never silent semantic deduplication.', [5],
  [('provenance','Which original lexical form and encoding were retained before normalization?', ['originalFormRef','encoding','captureMethod','integrityDigest']),
   ('process','Which normalization form and Unicode version produced the searchable projection?', ['normalizationForm','unicodeVersion','processorVersion','projectionRef']),
   ('validation','Which collision and round-trip checks expose distinctions lost by the chosen normalization?', ['collisionSet','roundTripResult','testProfile','lossReport']),
   ('security','Which separate rendering and confusable-text checks are required for this use?', ['renderingProfile','confusableReview','bidiReview','unsupportedChecks'])],
  [('normalization-policy','Normalization policy','Declared form and implementation/version pin for derived search or export text.','object','0..1',False),('lexical-projection','Lexical projection','Original reference, derived value, collisions and loss status; no automatic term merge.','object','0..n',False)],
  'Lexical transformation report','Original and derivative linkage; visually confusable or unsafe text remains a separate review.'),
 ('locale', 'Locale selection and fallback', 'Distinguish language matching, locale-data inheritance and formatting configuration.', [3,6],
  [('interoperability','Which language priority list and matching algorithm select a supported language?', ['priorityList','supportedTags','algorithm','algorithmVersion']),
   ('decision','What explicit default or refusal occurs when no supported language matches?', ['defaultPolicy','selectedTag','fallbackTrace','refusalReason']),
   ('composition','Which locale-data version and explicit calendar, numbering or formatting overrides are applied?', ['localeId','dataVersion','calendarRef','numberingSystem','overrideRefs']),
   ('quality','Which requested, inferred and selected values remain visible to prevent locale guesses becoming user facts?', ['requestedValues','inferredValues','selectedValues','inferenceMethod'])],
  [('locale-selection','Locale selection','Requested identifiers, matching or inheritance method, selected resources and fallback trace.','object','0..n',False),('format-profile','Format profile','Versioned locale data and application overrides; never overwrite stored numeric or temporal facts.','object','0..1',False)],
  'Locale resolution trace','Algorithm and data pins, explicit overrides, inferred values and missing-resource outcomes.')]),
('exchange', 'Exchange and assurance', 'Controlled projections and inspectable evidence lineage.', [7,8,9], [
 ('projection', 'Interchange contract and loss', 'A named format alone is insufficient: each export has a profile, mapping and permitted scope.', [4,7,9],
  [('interoperability','Which TBX dialect, SKOS profile or XLIFF version is targeted and which components are mapped?', ['format','version','dialectOrProfile','mappingRef']),
   ('constraint','Which identities, statuses, notes or language distinctions cannot survive this projection?', ['unsupportedFields','identityMap','statusMap','lossReport']),
   ('validation','Which schema and semantic fixtures were run on the exact export bytes?', ['schemaDigest','fixtureSet','validatorVersion','results','payloadDigest']),
   ('access','Which license and recipient policy permit each included term, definition and evidence extract?', ['permissionEvidence','recipient','purpose','includedFields','excludedFields'])],
  [('exchange-profile','Exchange profile','Format/version, dialect, field mappings, loss policy and permissions.','object','0..n',False),('export-validation','Export validation','Exact payload digest, schema and fixture pins, results and rejected fields.','object','0..n',False)],
  'Exchange validation report','Reviewable mapping and loss evidence; no conformance claim without executable checks.'),
 ('lineage', 'Provenance and review assurance', 'Track sources, revisions and responsible roles without equating attribution with correctness.', [8],
  [('provenance','Which evidence entities and activities generated each admitted package assertion?', ['assertionRef','entityRefs','activityRef','agentRef','derivationKind']),
   ('temporal','Which observation, effective and revision times are known and which remain uncertain?', ['observedAt','effectivePeriod','revisedAt','timeUncertainty']),
   ('quality','Which conflicts, source checks and independent reviews remain open for this edition?', ['conflictRefs','sourceCheckState','reviewState','holdRefs']),
   ('privacy','How are sensitive contributor details minimized while preserving permissible audit evidence?', ['dataPurpose','minimumFields','accessScope','retentionRule','erasureEvidence'])],
  [('assertion-lineage','Assertion lineage','Versioned source, activity, agent role, timestamps and uncertainty.','object','0..n',False),('assurance-register','Assurance register','Source checks, conflicts, independent review status and unresolved holds.','collection','0..n',False)],
  'Evidence and assurance ledger','Provenance, limits and review states; retention is policy-bound, not automatically perpetual.')]),
]

bundles=[]
for bid,bname,bdesc,brefs,layers in defs:
    layer_rows=[]
    for lid,lname,desc,srefs,questions,fields,aname,adesc in layers:
        fid='finding-'+lid
        finding=dict(id=fid,name=lname,description=desc,source_refs=refs(*srefs),
            questions=[dict(id=f'{fid}-q{i}',text=q,kind=k,answer_data=a) for i,(k,q,a) in enumerate(questions,1)],
            data_elements=[dict(id='data-'+key,name=name,description=d,value_kind=v,cardinality=c,required=r,source_refs=refs(*srefs)) for key,name,d,v,c,r in fields],
            artifacts=[dict(id='artifact-'+lid,name=aname,description=adesc,media_or_form=['Structured record','Human-readable review view'],serial=True,identity_strategy='Authoritative master-system artifact identifier first; otherwise package-scoped stable local identifier plus revision. Filename, timestamp and digest are locators or integrity evidence, not identity.',source_refs=refs(*srefs))],inline_only_rationale=None)
        layer_rows.append(dict(id='layer-'+lid,name=lname,description=desc,source_refs=refs(*srefs),findings=[finding]))
    bundles.append(dict(id='bundle-'+bid,name=bname,description=bdesc,rationale='Groups related package responsibilities with their own evidence, authority and version boundaries. This is a proposed local structure, not a standard-mandated hierarchy.',source_refs=refs(*brefs),layers=layer_rows))

function_defs=[
 ('check-tags','Check supplied tag references','Evaluate syntax and registry-reference status without identifying content by guess.', ['Original tag','Pinned registry snapshot','Validation profile'], ['Separate syntax, registry and deprecation results','Unknown or refusal result'], ['Read-only inspection; no registry writes or recognition decisions'], [1,2]),
 ('record-membership','Propose glossary membership','Stage a concept/term reference and scoped usage assertion for review.', ['Package and base revision','Externally mastered concept/term versions','Usage evidence'], ['Pending membership proposal','Conflict or unresolved-reference report'], ['Creates a local pending proposal only; no concept merge or release'], [4,7,8]),
 ('assess-translation','Record translation assessment','Record direction, intended use, counterevidence and review state against pinned versions.', ['Source and target version references','Assessment profile','Attributable reviewer evidence'], ['Pending or evidenced scoped assessment','Missing-authority or stale-input refusal'], ['No translation generation or approval by inference; upstream changes flag reassessment'], [8,9]),
 ('resolve-locale','Preview language and locale selection','Produce a local selection trace using an explicit algorithm and data version.', ['Requested language priorities','Supported resources','Matching algorithm','Locale data and overrides'], ['Selected resource and fallback trace','No-match result or configured default'], ['Read-only preview; inferred locale values do not become facts about a person'], [3,6]),
 ('preview-normalization','Preview lexical projection','Derive a reversible reference to original text and report projection loss.', ['Original lexical form','Normalization policy','Versioned processor'], ['Derived value','Collision and loss report','Unsupported-check report'], ['Keep originals under retention policy; never merge concepts or approve rendering safety'], [5]),
 ('prepare-export','Prepare an authorized edition projection','Stage a local export with pinned membership, recipient scope and a loss report.', ['Released or explicitly draft edition','Mapping and format profile','Recipient permission','Validation fixtures'], ['Local export artifact and digest','Conformance results or incomplete-check refusal','Loss and exclusion report'], ['No external upload or publication; incomplete conformance is visibly unverified'], [4,7,9]),
]
functions=[]
for key,name,description,inputs,outputs,effects,srefs in function_defs:
    functions.append(dict(id='function-'+key,name=name,description='Proposed, unimplemented local operation. '+description,inputs=inputs,outputs=outputs,preconditions=['Authenticated role and purpose authorized by the package steward','Pinned dependencies available and scoped evidence readable','Mutations require matching base revision and explicit authority; reject stale or unresolved inputs'],effects=effects,source_refs=refs(*srefs)))

composition=[
 dict(target='WM-KNW-006',relation='REFERENCE',purpose='Concept and term masters; required by the terminology component, optional for a language-only package. Registry parent hint is not automatic inheritance or shared ownership.',required=False,source_refs=refs(4,7)),
 dict(target='WM-XCT-011',relation='REFERENCE',purpose='Identifier scheme authority for language/script codes; adopter must pin a compatible binding before operational use.',required=False,source_refs=refs(1,2)),
 dict(target='WM-KNW-001',relation='REFERENCE',purpose='Optional ontology or modeling context; vocabulary relations do not automatically assert formal axioms.',required=False,source_refs=refs(4)),
 dict(target='WM-MED-001',relation='REFERENCE',purpose='Optional external source/translated work identity; no work or rendition ownership imported.',required=False,source_refs=refs(8,9)),
 dict(target='WM-KNW-003',relation='REFERENCE',purpose='Optional external rights evidence; a reference alone never grants terminology reuse.',required=False,source_refs=refs(8)),
 dict(target='https://www.w3.org/TR/skos-reference/',relation='ALIGN',purpose='Candidate scheme, label and mapping projection, with explicit integrity and loss checks.',required=False,source_refs=refs(4)),
 dict(target='https://www.tbxinfo.net/tbx-about/',relation='ALIGN',purpose='Termbase exchange lead only; select and verify an exact dialect and normative specification.',required=False,source_refs=refs(7)),
 dict(target='https://docs.oasis-open.org/xliff/xliff-core/v2.1/os/xliff-core-v2.1-os.html',relation='ALIGN',purpose='Translation workflow references; imported state remains separate from package approval.',required=False,source_refs=refs(9)),
]

services=dict(
 dimension=dict(owner_package_requirements=['Name a neutral knowledge steward and accountable glossary editor by role; source publishers are not package owners','Declare package namespace, purpose, component scope and authority delegation','Pin the adopted concept/term, registry, locale and exchange dependencies with licensing and review evidence'],namespace_guidance='Allocate stable package-local namespaces for membership and assessment records. Preserve foreign concept and term master URIs; never mint replacements from display strings or region guesses.',registry_links=['vr.wm-knw-002','WM-KNW-006 candidate concept/term dependency','IANA Language Subtag Registry with file date and verified digest when available']),
 canon_and_patch=dict(canonicalization_rules=['Preserve original tags and lexical forms alongside derived representations; choose a versioned normalization and tag profile','An edition is an explicit snapshot, not whatever its upstream URL returns today','Do not collapse concept identity through normalized text, translation, exactMatch or locale inference'],patch_rules=['Require matching base revision, authorized role, rationale and evidence for each membership, usage or assessment change','Record old/new values and scoped approval; changes to definitions or source versions trigger impact review','Conflicting edits remain proposals until resolved by the appropriate authority'],compatibility_rules=['Changing a tag, mapping predicate, fallback policy or term sense can be breaking even if storage fields remain identical','Preserve resolvable retired identifiers and permitted migration mappings; refuse silent lossy upgrades','Model references are candidates until exact versions, permissions and operational interfaces are pinned']),
 artifact_rules=dict(identity_priority=['Authoritative master-system identifier and revision','Scheme-qualified external artifact identifier with issuer context','Package-scoped stable local identifier when no authoritative identifier exists'],timestamp_rule='Use RFC 3339 timestamps with seconds and an explicit UTC offset or Z. Keep observation, effective and revision times separate; preserve uncertainty and partial dates rather than inventing precision.',serial_naming_rule='Serial filenames may include a stable artifact identifier, revision and time for navigation. Do not encode changing status, language guesses or dates in stable identity.',integrity_rule='Hash exact bytes of retained payloads and record algorithm, retrieval context and version. A digest proves neither correctness, authority, licensing nor source currency.'),
 policies=['Every package is governed by its designated steward and scoped editorial roles; no organization is assigned ownership merely because it publishes a cited standard','Term usage, equivalence and translation approval require attributable authority and purpose-specific evidence; generated text is a proposal','Keep contested variety names and uncertain content language as sourced assertions, not definitive identity decisions','Check licenses and recipient scope before glossary extraction; protect confidential terminology and contributor details','Medical, legal and safety-relevant terminology requires qualified domain review before operational use; controlled subjects stay at policy level','Source verification and independent review holds remain visible in all exported assurance views'],
 crud=dict(read=['Enforce recipient and purpose filters across bundle, layer, finding and artifact; public labels do not imply public review notes','Return edition/version pins, missing evidence and loss status with each projection'],create=['Check namespace, typed external identity, component prerequisites, role and license before creating a local record','Create a proposal when authority, source evidence or language is unknown; never manufacture registration or approval'],update=['Use optimistic revision checks and review evidence; record the changed scope and impacted assessments','Retain original linguistic assertions when corrections arrive, subject to lawful retention and access limits'],delete=['Prefer retirement and supersession with resolvable minimal tombstones','Apply adopted retention, erasure and hold policies to contributor payloads and cached source text; keep only permissible audit metadata','Deleting a local membership does not delete external concepts, revoke rights or withdraw a global registry code']),
 roles=[dict(name=n,responsibilities=r) for n,r in [
 ('Knowledge steward',['Approve package remit, dependencies and access/retention policies']),('Terminology editor',['Propose glossary membership and usage changes with evidence']),('Language reviewer',['Assess language and translation evidence within declared competence and scope']),('Release custodian',['Check edition pins, permissions, mappings and hold visibility before authorized release']),('Evidence auditor',['Review lineage, source checks, conflicts and access logs without self-certifying independent review'])]],
 access=dict(default_rule='Deny access unless the package policy grants a recipient and purpose; release only the permitted projection.',scopes=['bundle','layer','finding','artifact'],exceptions=['Time-limited review grants must be explicit, attributable and revocable','A public edition may omit private contributor data, confidential terms and licensed definitions; report exclusions without leaking them'],audit_requirements=['Record who accessed or exported which edition, purpose, policy decision and time','Log authority, base revision and approval evidence for mutations; minimize personal audit data under retention rules']),
 agents_bootstrap=dict(filename='AGENTS.md',required_fields=['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL','Owner role','Dependency pins','Review state and holds'],read_order=['AGENTS.md and adopting owner/Dimension policies','spec.yaml boundary, holds and service layers','Pinned concept/term, registry and locale dependencies','Requested edition, evidence and access/retention policies']))

checklist=[
 ('identity','covered','Package, edition, membership and artifact identities are distinct from external concept and registry masters.'),
 ('direct properties','covered','Nonphysical properties include scope, component kind, languages, status, revision and policy references.'),
 ('recognition and observation','covered','Supplied tags, observed language and variety recognition are distinct evidence-bearing assertions.'),
 ('capabilities and behavior','covered','Six proposed local operations declare prerequisites, outputs, effects and refusal paths; no engine is implemented.'),
 ('context and evidence','covered','Domain, edition, intended use, reviewer and counterevidence qualify assertions.'),
 ('lifecycle','covered','Proposed, released, superseded and retired editions have authority and revision controls.'),
 ('relationships','covered','External concept/term masters, candidate neighbor bindings and scoped mappings remain explicit.'),
 ('temporal','covered','Observation, effective, release and revision times are distinct and may be uncertain.'),
 ('provenance','covered','Source entities, activities and responsible roles are linked without proof-of-truth claims.'),
 ('ownership','covered','Neutral package steward, editorial authority and external master authority are separate.'),
 ('validation','gap','Research schema validation is available; nested instance schemas and executable mapping fixtures remain unimplemented.'),
 ('access','covered','Recipient, purpose, license, redaction and retention rules cover all hierarchy levels.'),
 ('interoperability','gap','SKOS, TBX and XLIFF conceptual mappings need pinned profiles and measured loss tests.'),
 ('physical properties','not-applicable','The root is an abstract linguistic reference package; mass, geometry and physical actuation do not apply.'),
 ('independent review','gap','Claude and Grok skipped under waiver; local self-audit cannot substitute for independent review.'),
]
coverage=dict(claim='Source-grounded proposed aggregate for governed linguistic reference packages. Selected primary standards inform the boundary and questions; this reviewable draft does not assert universal language coverage, normative conformance or operational linguistic correctness.',confidence='medium',checklist=[dict(dimension=d,status=s,notes=n) for d,s,n in checklist],known_omissions=['No exhaustive language/script inventory, dialect recognition adjudication, corpus linguistics or endangered-language coverage','No executable instance schemas, parsers, Unicode rendering/security implementation, matching engine or certified translation workflow','Detailed ISO 639, ISO 15924 and current ISO 30042 normative texts and TBX dialect schemas were not reviewed; their conformance is not claimed','Exact neighbor version bindings, rights clearance and qualified domain acceptance remain adopter tasks','Independent external review and direct HTTP source snapshot checks remain open'],conflicts=[],regional_assumptions=['No national language policy, dominant language or universal glossary authority is assumed','BCP 47 region and locale inference are processing metadata, not statements about citizenship, residence or territorial legitimacy','The package may use any language and script supported by its reviewed profile; no ASCII restriction is imposed on actual instance data'],adversarial_checks=['Same normalized spelling must not merge homonymous concepts or separately mastered terms','A private-use tag requires agreement and does not become registered through local validation','An imported final translation state must not grant local domain approval','A changed source version invalidates continued reliance until impact review, without erasing the old decision','Language lookup defaults and locale likely-subtag inference must not be recorded as observed user facts','A bilingual export must disclose omitted languages, licensed definitions and lost status distinctions'])
result=dict(schema_version='1.0.0',model=model,sources=sources,structure=dict(bundles=bundles),functions=functions,composition=composition,service_layers=services,coverage=coverage)
write('codex.result.json',result)
write('codex.manifest.json',dict(contract_version='1.0.0',model_id='WM-KNW-002',provider='codex',status='complete',completed_at=NOW,output='codex.result.json',output_sha256=hashlib.sha256((HERE/'codex.result.json').read_bytes()).hexdigest(),mode='source-grounded-local-authoring',independent_external_review=False))
write('provider-attempts.json',dict(model_id='WM-KNW-002',sequence=251,policy='single-provider-waiver',owner_override_date='2026-10-06',providers=[dict(provider=p,status='skipped',attempt_count=0,result_admitted=False,reason='Explicit owner override: no external passes; existing research/provider-policy.json waiver applies.') for p in ['claude','grok']],codex=dict(status='complete',mode='source-grounded local research; separate no-tools self-audit pending')))
write('source-http-checks.json',dict(model_id='WM-KNW-002',method='Not attempted: owner reports direct HTTP blocked in sandbox. Coordinator can run check_sources.py outside sandbox.',sources=[dict(source_id=s['id'],url=s['url'],http_status=None,status='not-attempted-sandbox-restriction') for s in sources],source_count=len(sources),http_200_count=0,measured_response_count=0))

with (ROOT/'planning/VERCY-UNIFIED-MEGA-REGISTRY.csv').open(encoding='utf-8-sig',newline='') as f:
    rows=list(csv.DictReader(f))
registry=next(r for r in rows if r['model_id']=='WM-KNW-002')
related=[r for r in rows if 'WM-KNW-002' in r.get('parent_ids','')]
with (ROOT/'planning/VERCY-MODEL-RELATIONS.csv').open(encoding='utf-8-sig',newline='') as f:
    relations=[r for r in csv.DictReader(f) if any('WM-KNW-002' in str(v) for v in r.values())]
legacy=ROOT/registry['existing_spec_ref']
supplement=ROOT/'card-supplements/world-n9-language-and-terminology.json'
context=dict(registry_record=registry,registry_dependents=related,explicit_relation_rows=relations,legacy_path=registry['existing_spec_ref'],legacy_sha256=hashlib.sha256(legacy.read_bytes()).hexdigest(),supplement_path=str(supplement.relative_to(ROOT)),supplement_sha256=hashlib.sha256(supplement.read_bytes()).hexdigest(),legacy_reconciliation='N9 0.2.0 is non-authoritative preparation. Keep language/script, glossary, translation and locale subjects; delegate concept/term masters to WM-KNW-006; reject wildcard dependency pins and unsupported conformance labels. Do not map legacy P1 to a current place master automatically: its successor registry label is Terrain / Landform. Use explicit territory scheme references pending a reviewed binding.',supplement_reconciliation='The unreviewed supplement read no new sources. Admit only independently supported topics; qualify locale simplification, language-code completeness, recognition authority and translation approval. It is not evidence and was not edited.')
write('frozen-context.json',context)
prompt='# Local Codex research boundary\n\nExactly WM-KNW-002, sequence 251. Owner permits only this run folder and its publication folder. No external provider calls, shared writes, git or deployment.\n\n## Registry context\n\n'+json.dumps(registry,ensure_ascii=True,indent=2)+'\n\n## Known relations\n\n'+json.dumps(dict(dependents=related,relations=relations),ensure_ascii=True,indent=2)+'\n\n## Previous-version material (non-authoritative)\n\n'+context['legacy_reconciliation']+'\n\n'+context['supplement_reconciliation']+'\n\n## Machine-gate preflight\n\nUse research/model-research.schema.json. Keep evidence, source-check limitations, component-conditional dependencies and provider waiver visible.\n'
(HERE/'codex.prompt.md').write_text(prompt,encoding='utf-8')
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-KNW-002')
(HERE/'check_sources.py').write_text(checker,encoding='utf-8')
print('Serialized WM-KNW-002: 9 sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts, 6 functions.')
