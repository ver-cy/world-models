"""Serialize the locally researched WM-LIV-011 draft; writes only this run."""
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
def refs(*numbers):
    return [f'SRC-{n:03d}' for n in numbers]

source_rows = [
 ('Genome assembly versioning and status','National Center for Biotechnology Information','https://www.ncbi.nlm.nih.gov/datasets/docs/v2/data-processing/policies-annotation/genome-processing/version-status/','Living documentation accessed 2026-10-06; revision not pinned','first-party-doc','Assembly accession namespace, independent paired versions and archive status.'),
 ('AGP Specification v2.1','National Center for Biotechnology Information','https://www.ncbi.nlm.nih.gov/genbank/genome_agp_specification/','v2.1; page updated 2024-03-14','standard','Component placements, gap evidence, orientation and explicit coordinate convention.'),
 ('Submitting Genome Assemblies of Individuals or Cultured Isolates','European Molecular Biology Laboratory - European Bioinformatics Institute','https://ena-docs.readthedocs.io/en/latest/submit/assembly/genome.html','Living documentation accessed 2026-10-06; archive acceptance details require recheck','first-party-doc','Source sample and study links, assembly metadata, representation and deposition context.'),
 ('refget Sequences','Global Alliance for Genomics and Health','https://www.ga4gh.org/product/refget/','Product overview; sequences v2.0 dated 2023-07-17','first-party-doc','Content identifiers distinguish sequence identity from ambiguous names; no collection or service conformance claimed.'),
 ('User guide BUSCO v6.1.0','BUSCO project','https://busco.ezlab.org/busco_userguide.html','v6.1.0 as displayed on 2026-10-06; lineage datasets separately versioned','first-party-doc','Method-qualified marker completeness and limitations; not a proof of base accuracy.'),
 ('Assembly Terminology','Genome Reference Consortium','https://www.ncbi.nlm.nih.gov/grc/help/definitions/','Undated terminology page accessed 2026-10-06; historical wording retained as scoped terminology','first-party-doc','Assembly units, alternate loci, unplaced and unlocalized sequence, and patch roles.'),
 ('Data Use Ontology (DUO)','Global Alliance for Genomics and Health','https://www.ga4gh.org/product/data-use-ontology-duo/','Product overview; v1.0 approved 2021-02-23','ontology','Permitted-use annotations aid discovery and access decisions; tags do not grant authority.'),
 ('PROV-O: The PROV Ontology','World Wide Web Consortium','https://www.w3.org/TR/prov-o/','Recommendation 2013-04-30','ontology','Entity, activity, derivation, attribution and revision references for assembly evidence.')
]
sources = [dict(id=f'SRC-{i:03d}',title=t,organization=o,url=u,version_or_date=v,source_type=k,primary_source=True,authority_tier=1 if k in ('standard','ontology') else 2,accessed_at=NOW,relevance=r) for i,(t,o,u,v,k,r) in enumerate(source_rows,1)]

model = dict(registry_id='vr.wm-liv-011',model_id='WM-LIV-011',name='Genome / Genomic Assembly',entry_kind='entity',
 purpose='Describe a versioned genome assembly reference with explicit sequence membership, coordinate context, provenance and fitness evidence.',
 scope_statement='One persistent assembly record and its versioned releases, representing a genome through an identified collection of sequences. The root is a digital reference entity, not a biological organism, the physical genome, an assembly computation or a claim to complete genomic truth. A release pins its collection and evidence; mutable catalogue observations are recorded separately.',
 in_scope=['Assembly identity, release lineage, archive status and biological source references','Sequence membership, units, placement, gaps, coordinate systems and declared representation','Method and quality evidence, downstream reference bindings, permitted-use references and local stewardship'],
 out_of_scope=['Organism, donor, specimen, sample, raw-read run and study master lifecycles','Sequence and variant interpretation, gene annotation semantics, clinical diagnosis and biological manipulation','Executing assemblers, coordinate conversion, access enforcement or archive deposition','Full pangenome graph topology and cohort-level genome collections; these need a separate reviewed profile'],
 boundary_notes=[
  dict(neighbor='WM-LIV-002 Organism Individual',distinction='Registry parent is reconciled as an optional source reference, not inheritance: a digital assembly is not an organism, and a reference can derive from multiple sources.',source_refs=refs(3,6)),
  dict(neighbor='WM-LIV-012 Genomic Sequence / Variant',distinction='Assembly owns membership and placement assertions, referencing versioned sequences. Variant interpretation and sequence master lifecycle remain external.',source_refs=refs(2,4)),
  dict(neighbor='WM-LIV-013 Gene / Genomic Feature',distinction='Feature sets bind to a release and coordinate convention. Assembly does not own feature or annotation semantics.',source_refs=refs(2,3)),
  dict(neighbor='Sample, study and sequencing-run masters',distinction='Retain scoped identifiers and evidence links without copying donor identity or lab workflow into the assembly.',source_refs=refs(3,8)),
  dict(neighbor='Pangenome graph and assembly collection',distinction='A graph may be referenced but cannot be silently flattened into a lossless linear assembly. Graph paths and cross-sample collection governance are deferred.',source_refs=refs(2,4,6))])

# Each tuple is a distinct context finding with three answer shapes. These are
# proposed research fields, not an executable nested instance schema.
rows = [
 ('identity','Identity and biological context','accession','Accession and aliases',refs(1,4),
  'Separate a persistent assembly record, an exact archive release and local catalogue revisions. Names alone do not identify sequence content.',[
  ('identity','Which namespace, accession and version identify the selected assembly release?','release-key','identifier','Namespace, accession, version and authoritative record reference.'),
  ('interoperability','Which aliases or paired archive records refer to this release, and what evidence supports each mapping?','alias-mappings','collection','Alias scope, paired accession.version, mapping evidence and unresolved differences.'),
  ('state','What archive status was observed for the release, and when was that observation made?','status-observation','object','Archive status, archive event date if known, observation timestamp and source.')]),
 ('identity','Identity and biological context','origin','Biological source scope',refs(3,6,8),
  'Record the claimed biological target and external source records without assuming one donor, a pure isolate or a complete haplotype.',[
  ('classification','What taxon, molecular type and assembly representation does the submitter claim?','target-description','object','Taxon identifier and taxonomy release, molecular type, representation class and uncertainty.'),
  ('relationship','Which sample, study and organism references support the assembly origin, including pooled or composite origins?','source-links','collection','Versioned source references, source roles, multiplicity and unresolved attribution.'),
  ('privacy','Which origin attributes require restricted handling or redaction from an assembly view?','origin-disclosure','object','Sensitivity classification, policy reference, permitted audience and redaction rationale.')]),
 ('membership','Sequence collection and placement','units','Units and sequence inventory',refs(2,3,6),
  'Describe the release membership with distinct sequence roles. Missing or duplicated content is an assertion to investigate, not an automatic biological conclusion.',[
  ('composition','Which exact sequences belong to each primary, alternate, organellar or other declared assembly unit?','member-manifest','collection','Sequence accession.version or governed reference, unit identifier, role and membership evidence.'),
  ('measurement','What length, topology and placement class are reported for each member, and how were they established?','member-properties','collection','Base count, linear/circular/unknown topology, placement class, method and evidence.'),
  ('exception','Which members are unplaced, unlocalized, excluded or of unresolved role?','membership-exceptions','collection','Member reference, reason, uncertainty, inclusion policy and reviewer disposition.')]),
 ('membership','Sequence collection and placement','layout','Placements and gap assertions',refs(2),
  'A placement connects an object interval to a component interval; gaps and unknown orientation remain explicit. AGP is one optional projection.',[
  ('spatial','How are component intervals ordered and oriented within each assembled object?','placement-map','collection','Object and component references, intervals, orientation, order and coordinate convention.'),
  ('evidence','What evidence supports each gap length and linkage assertion?','gap-evidence','collection','Gap interval, known or estimated length, gap class, linkage and evidence reference.'),
  ('validation','Which overlaps, span mismatches or unresolved orientations remain in the placement map?','layout-checks','collection','Validation profile, offending placement, expected invariant and disposition; unknown is not plus orientation.')]),
 ('coordinates','Coordinates and reuse bindings','reference-frame','Coordinate frame and content identity',refs(2,4),
  'An interval requires a pinned release, sequence identity and coordinate convention. A content digest identifies sequence content, not ownership or the entire assembly record.',[
  ('identity','Which versioned sequence and content identity define this coordinate frame?','frame-key','object','Release reference, sequence reference, digest algorithm and normalization profile.'),
  ('constraint','What origin, endpoint, strand and circular-boundary conventions apply to intervals in this binding?','interval-convention','object','Zero/one origin, open/closed endpoints, strand interpretation, wrap handling and profile version.'),
  ('interoperability','Which checks establish that an imported interval names the intended release and valid sequence span?','frame-check','object','Resolved identity, sequence length, bounds check, convention conversion record and mismatch status.')]),
 ('coordinates','Coordinates and reuse bindings','consumers','Annotations and mapping evidence',refs(2,4,8),
  'Keep downstream annotations and cross-release mappings as external, versioned results. No mapping is assumed total, unique or reversible.',[
  ('relationship','Which annotation or variant datasets explicitly bind to this assembly release?','consumer-links','collection','Dataset and release references, binding evidence, coordinate convention and stale-binding status.'),
  ('provenance','Which mapping artifact connects the source and target releases, and which method produced it?','mapping-reference','object','Source and target release keys, artifact reference, method/version and derivation evidence.'),
  ('quality','Which regions are unmapped, ambiguously mapped or changed, and how is downstream reuse constrained?','mapping-limitations','collection','Affected intervals, coverage and ambiguity report, reviewer decision and allowed use.')]),
 ('provenance','Construction and release continuity','derivation','Construction evidence',refs(3,8),
  'Describe the evidence for a computational derivation without owning or running that workflow. Unavailable inputs remain unavailable.',[
  ('process','Which external assembly activity, method version and configuration produced this release?','build-reference','object','Activity identifier, assembler and version, configuration reference, execution evidence and operator role.'),
  ('provenance','Which read datasets, prior references and other inputs were used or excluded?','input-manifest','collection','Versioned input references and digests where available, role, access condition and exclusion reason.'),
  ('temporal','When was the assembly generated, released and imported, and which times are only approximate?','build-times','object','Event times, observation times, precision, timezone and originating record.')]),
 ('provenance','Construction and release continuity','revisions','Revisions and patches',refs(1,6,8),
  'Version lineage records changes and their scope. A patch attachment, an annotation update and replacement of core sequence are distinct events.',[
  ('lifecycle','Which prior release does this release supersede, and what change record supports the relationship?','release-lineage','collection','Prior and successor identifiers, change category, evidence and observed archive status.'),
  ('constraint','Which coordinates or members are affected by a patch, correction or renaming?','change-impact','collection','Affected members/intervals, patch role, coordinate stability claim and supporting comparison.'),
  ('decision','What review is required before consumers adopt the successor or stop using a suppressed release?','adoption-record','object','Use-specific reviewer role, decision reference, unresolved risks and consumer notification evidence.')]),
 ('quality','Quality and fitness evidence','metrics','Quantitative assessment context',refs(3,5),
  'Retain reported statistics with their input set and method. Contiguity, marker completeness and base accuracy answer different questions.',[
  ('measurement','What assembly lengths, contiguity statistics and gap counts were measured for which sequence subset?','metric-observations','collection','Metric definition, value, units, subset, gap threshold, software/version and observation time.'),
  ('quality','Which marker completeness results were obtained with which lineage dataset and assessment mode?','marker-assessment','object','Complete/single/duplicated/fragmented/missing counts, denominator, lineage version, mode and tool version.'),
  ('exception','Which metrics are missing, incomparable or outside the validity assumptions of their method?','metric-caveats','collection','Affected metric, missing reason, method assumptions and comparability decision.')]),
 ('quality','Quality and fitness evidence','fitness','Defects and use-specific acceptance',refs(2,5,8),
  'A local acceptance assertion is conditional on intended use and cited evidence. No single metric establishes biological correctness or clinical fitness.',[
  ('evidence','Which contamination, misassembly, phasing or base-accuracy concerns are reported, with what supporting assessment?','defect-register','collection','Region or release scope, assessment reference, method, severity, uncertainty and resolution status.'),
  ('requirement','What intended use and explicit quality criteria govern acceptance of this release?','fitness-profile','object','Use scope, criteria and thresholds, approving role, evidence requirements and profile version.'),
  ('decision','Which criteria passed, failed or remain unknown, and what limitations accompany the acceptance decision?','fitness-decision','object','Criterion outcomes, evidence links, reviewer, review time, expiration trigger and unresolved limitations.')]),
 ('stewardship','Stewardship and controlled distribution','permissions','Authority and permitted use',refs(7,8),
  'Attach use restrictions and responsible roles. Permission annotations assist review but neither confer consent nor establish a right to disclose genomic information.',[
  ('ownership','Which role stewards this assembly record and which authority controls release of its restricted artifacts?','stewardship-record','object','Steward role, authority reference, scope and delegation; no inferred ownership of donors or genomes.'),
  ('access','Which use restrictions and access decisions apply to the release and its derived views?','use-policy','collection','Policy and decision references, vocabulary version, use purpose, recipient scope and expiration.'),
  ('security','What review prevents disclosure, re-identification or disallowed reuse through sequence files and metadata?','disclosure-review','object','Risk assessment reference, allowed fields, access boundary, reviewer disposition and unknowns.')]),
 ('stewardship','Stewardship and controlled distribution','distribution','Distribution and withdrawal records',refs(1,3,7,8),
  'Local distribution records describe artifact bindings and observed archive states. Local retirement does not delete an archive accession or revoke every downstream copy.',[
  ('interoperability','Which authorized artifact representations are available, and what integrity and format profile describe each?','distribution-manifest','collection','Artifact reference, format/version, byte digest, content digest where applicable, access scope and retrieval observation.'),
  ('retention','What retention, withdrawal or deletion policy applies to local sequence payloads and their provenance?','retention-rule','object','Policy reference, retention trigger, exceptions, executing authority and minimal lawful tombstone.'),
  ('lifecycle','How are withdrawn or superseded artifacts marked and dependent consumers informed without rewriting historical evidence?','withdrawal-record','object','Observed status, replacement reference, notice evidence, restricted history and outstanding copies.')])
]

bundles=[]
for group,gname,key,title,srefs,description,qs in rows:
    if not bundles or bundles[-1]['id'] != 'bundle-'+group:
        bundles.append(dict(id='bundle-'+group,name=gname,description='Assembly-specific context for '+gname.lower()+'.',rationale='Keep this concern explicit while referring to external subject masters and method evidence.',source_refs=[],layers=[]))
    b=bundles[-1]
    b['source_refs']=sorted(set(b['source_refs']+srefs))
    fid='finding-'+key
    f=dict(id=fid,name=title,description=description,source_refs=srefs,questions=[],data_elements=[],artifacts=[],inline_only_rationale=None)
    for n,(kind,q,field,vkind,answer) in enumerate(qs,1):
        f['questions'].append(dict(id=fid+f'-q{n:02d}',text=q,kind=kind,answer_data=[field+': '+answer,'Answer state: known, unknown, withheld or not applicable with reason and evidence reference.']))
        f['data_elements'].append(dict(id=fid+'-'+field,name=field,description=answer+' Candidate shape; nested validation and controlled vocabularies require an adoption profile.',value_kind=vkind,cardinality='0..n' if vkind=='collection' else '0..1',required=False,source_refs=srefs))
    f['artifacts']=[dict(id=fid+'-artifact',name=title+' evidence record',description='Versioned assembly-specific evidence for '+title.lower()+', with source links and reviewer limitations; payload may remain in an external authorized store.',media_or_form=['Structured record','Evidence manifest'],serial=True,identity_strategy='Authoritative master-system artifact identifier and version first; governed global identifier next; local UUID or ULID fallback. Bind assembly release, revision and digest; dates are metadata, not identity.',source_refs=srefs)]
    b['layers'].append(dict(id='layer-'+key,name=title,description=description,source_refs=srefs,findings=[f]))

function_rows=[
 ('resolve-release','Resolve a release binding','Requested identifier and namespace; authorized catalogue snapshot','Resolved release and aliases, or ambiguous/unresolved status','Record a local resolution observation; do not replace a pinned version with latest.',refs(1,4)),
 ('inspect-manifest','Inspect release membership','Pinned release, member manifest and coordinate profile','Membership inconsistencies, missing references and interval diagnostics','Produce a local inspection report; do not repair source sequences or infer unknown orientations.',refs(2,4)),
 ('link-build-evidence','Link derivation evidence','Assembly release and authorized build/input evidence references','Versioned provenance links or missing-evidence response','Append local links; do not execute a build or change external input records.',refs(3,8)),
 ('record-quality','Record assessment evidence','Release, metric reports and method/profile versions','Method-qualified observations with unknown/incomparable outcomes','Store reports and caveats; do not infer fitness from contiguity or marker completeness alone.',refs(5,8)),
 ('assess-reuse-binding','Inspect a reuse binding','Source/target release pins, mapping report and intended consumer','Binding compatibility report or unresolved/ambiguous result','Record advisory evidence only; do not execute coordinate conversion or migrate annotations.',refs(2,4,8)),
 ('record-disposition','Record release disposition','Authorized stewardship decision, current revision and policy references','Local status revision, restricted notice manifest or refusal','Record adoption, restriction or retirement locally; no archive submission, access grant or remote deletion.',refs(1,7,8))]
functions=[]
for key,name,inp,out,effect,srefs in function_rows:
    functions.append(dict(id='function-'+key,name=name,description='Proposed local operation, not an implemented runtime. '+effect,inputs=[inp],outputs=[out,'Refusal with reason if authority, reference, evidence or concurrency checks fail.'],preconditions=['Actor has the scoped local role and permitted purpose.','Input release and evidence identifiers resolve or remain explicitly unknown.','Pinned current local revision and applicable policy are checked before a write.'],effects=[effect,'Append a provenance-linked local revision for any authorized change; corrections supersede it under retention policy.'],source_refs=srefs))

composition=[
 ('WM-LIV-002','REFERENCE','Optional candidate binding to source organism individuals. Registry parent is not accepted as inheritance; references may instead resolve through sample masters.',refs(3,6)),
 ('WM-LIV-012','REFERENCE','Candidate version-pinned sequence member and variant dataset references; membership and placement remain local, sequence and variant lifecycles external.',refs(2,4)),
 ('WM-LIV-013','REFERENCE','Candidate version-pinned annotation/feature bindings; no local feature interpretation.',refs(2,3)),
 ('External sample, study and sequencing-run masters','REFERENCE','Bind source evidence through adopter-resolved identifiers without copying restricted donor records. No registry ID is invented.',refs(3,8)),
 ('AGP v2.1','ALIGN','Optional placement projection; archive acceptance and executable conformance require separate verification.',refs(2)),
 ('refget Sequences v2.0','ALIGN','Sequence content identity alignment only; no claim of implementing sequence or collection services.',refs(4)),
 ('Data Use Ontology','ALIGN','Versioned use tags supplement authoritative policy and access decision references.',refs(7)),
 ('PROV-O','ALIGN','Conceptual derivation and revision mapping; external workflow and audit masters retain their lifecycles.',refs(8))]
composition=[dict(target=t,relation=r,purpose=p,required=False,source_refs=s) for t,r,p,s in composition]

service=dict(
 dimension=dict(owner_package_requirements=['A scientific steward role, namespace authority and escalation route.','A versioned assembly representation and coordinate profile with resolved source-master bindings.','A permitted-use, retention and disclosure policy plus a declared quality acceptance profile.'],namespace_guidance='Keep assembly accession namespaces, sequence accession namespaces and local catalogue revisions distinct. Never infer organism identity or legal ownership from an accession.',registry_links=['vr.wm-liv-011','WM-LIV-002 candidate source reference','WM-LIV-012 and WM-LIV-013 candidate references; version pins pending']),
 canon_and_patch=dict(canonicalization_rules=['Preserve authoritative accession.version exactly and retain separately scoped aliases.','Pin sequence membership, representation and coordinate conventions per release. Missing and withheld answers must not become empty or zero facts.'],patch_rules=['Sequence, membership or coordinate changes create a new locally immutable release record with predecessor links; archive version decisions remain with the archive.','Patch additions carry their role and coordinate-impact evidence; metadata observations get their own revisions.'],compatibility_rules=['No silent latest-version substitution, sequence renaming, coordinate convention change or graph flattening.','Compatibility is use-specific and evidenced; historical source status can change without changing a locally captured sequence payload.']),
 artifact_rules=dict(identity_priority=['Authoritative master-system identifier and version','Governed global identifier or IRI','Adopting Dimension UUID or ULID'],timestamp_rule='Use RFC 3339 with seconds and explicit offset or Z. Keep generation/release event time separate from observation and ingestion time; preserve original date-only precision without inventing seconds.',serial_naming_rule='Use stable artifact ID and revision; timestamps and assembly display names are not identifiers.',integrity_rule='Record byte digest and algorithm for files; keep normalized sequence content digests distinct. Hash equality alone proves neither full assembly equivalence nor access permission.'),
 policies=['Proposed local governance rules require adoption approval; cited scientific standards are not universal legal duties.','Access decisions and consent interpretation remain with the designated authority. Use tags do not authorize access; public discovery does not authorize every reuse.','No donor re-identification, clinical fitness claim, or operational biological manipulation. Sensitive or controlled biological contexts remain at policy level.','Maintain quality unknowns and contrary evidence; archive acceptance and a complete marker score do not certify biological truth.'],
 crud=dict(read=['Read only authorized release views; include version, evidence age, restrictions and unresolved bindings.'],create=['Create a local draft with stable identity, pinned source references and explicit unknowns. Release requires a scoped stewardship decision.'],update=['Require role, purpose and expected revision; append changes and predecessor evidence rather than rewriting released content.'],delete=['Retire local records with a minimal lawful tombstone and replacement reference when permitted. Execute payload deletion only through the adopting Dimension retention policy and designated storage authority.','Historical evidence preservation is subject to lawful erasure and confidentiality obligations; local withdrawal cannot promise removal of external archive copies.']),
 roles=[dict(name=n,responsibilities=[r]) for n,r in [('Assembly steward','Maintains release identity and reference bindings within delegated authority.'),('Evidence curator','Records source and quality observations without overstating completeness.'),('Scientific reviewer','Reviews use-specific fitness and coordinate compatibility evidence.'),('Access authority','Determines permitted disclosure and use under applicable policies.'),('Consumer','Uses pinned releases and reports unresolved or stale bindings.')]],
 access=dict(default_rule='Deny payload access until scope and purpose are authorized; public metadata may be exposed only by explicit classification.',scopes=['bundle','layer','finding','artifact'],exceptions=['A public release decision can permit specified artifacts; restricted source links and donor metadata remain independently controlled.','Emergency or exceptional use must reference a valid authority decision and expiry; an agent cannot invent one.'],audit_requirements=['Record actor role, purpose, policy and decision reference, accessed scope, event time and local revision.','Keep detailed access audit records in the designated audit master; limit local links to necessary evidence.']),
 agents_bootstrap=dict(filename='AGENTS.md',required_fields=['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL','Assembly release','Coordinate profile','Provider waiver and publication holds'],read_order=['AGENTS.md','spec.yaml','Dimension owner and use policies','Pinned source references and evidence manifests']))

checknotes={
 'identity':'Release and sequence identities remain distinct from aliases and content digests.',
 'lifecycle':'Release lineage, patches, suppression and local retirement retain distinct semantics.',
 'relationships':'Organism, sample, sequence, feature and workflow masters remain external.',
 'temporal':'Generation, release, observation and ingestion times preserve precision.',
 'provenance':'Build activity, inputs and method evidence are referenced.',
 'ownership':'Stewardship and access authority are roles, not inferred ownership of genomes.',
 'validation':'Research schema valid only after repository checks; instance and format conformance deferred.',
 'access':'Purpose and scoped authority gate sensitive content and derived views.',
 'retention and deletion':'Local retirement, payload disposition and external copies are distinguished.',
 'interoperability':'Coordinate conventions, sequence digests and format profiles are explicit.',
 'direct properties':'Lengths, topology, representation and qualified quality metrics are applicable; physical sample dimensions are external.',
 'recognition':'Pinned accession, manifest and content evidence identify the assembly.',
 'capabilities and actions':'Supports references and proposed local inspection; no autonomous biological or archive operation.',
 'graph and unusual assembly profiles':'Full graph topology, metagenomic bins, polyploid phasing and special archive profiles need deeper review.'}
coverage=dict(claim='Source-grounded proposed assembly reference model. Local research under a single-provider waiver; source/version checks, independent review and executable instance conformance remain open. No universal biological, clinical or archive conformance is claimed.',confidence='medium',checklist=[dict(dimension=k,status='gap' if k in ('validation','graph and unusual assembly profiles') else 'covered',notes=v) for k,v in checknotes.items()],known_omissions=['Nested instance schemas, mandatory per-profile fields and executable validation fixtures are not supplied.','Pangenome graph topology, metagenomic bin profiles, polyploid phasing and taxon-specific fitness thresholds need separate research.','Archive format acceptance, current document revisions and source integrity await coordinator HTTP checks and version review.','Consent, regional access and benefit-sharing duties require qualified adoption-profile review; no legal completeness claim.','Independent external review is absent; the local no-tools audit is a self-audit.'],conflicts=[],regional_assumptions=['Archive examples illustrate specific ecosystems and do not impose universal submission rules.','Adopting authorities must identify applicable privacy, consent, licensing and genetic-resource obligations.'],adversarial_checks=['A composite reference need not identify one organism individual.','An alias or paired archive accession does not prove identical sequence collections.','A coordinate mapping can be partial, ambiguous or non-reversible.','A high completeness or contiguity score does not prove base accuracy or suitability.','An access tag and a public accession do not authorize re-identification or disclosure.','A GRC patch profile is not the semantics of every archive update.'])
result=dict(schema_version='1.0.0',model=model,sources=sources,structure=dict(bundles=bundles),functions=functions,composition=composition,service_layers=service,coverage=coverage)
write('codex.result.json',result)
write('codex.manifest.json',dict(model_id='WM-LIV-011',provider='codex',status='complete',completed_at=NOW,method='Local source-grounded research using browser evidence; no external provider calls.',result='codex.result.json',independent_external_review=False))
write('provider-attempts.json',dict(model_id='WM-LIV-011',sequence=308,date='2026-10-06',policy='single-provider-waiver',providers=[dict(provider=p,status='skipped',attempt_count=0,result_admitted=False,reason='Explicit owner override under research/provider-policy.json; do not attempt external passes.') for p in ('claude','grok')]))
write('source-http-checks.json',dict(model_id='WM-LIV-011',status='not-attempted',reason='Direct HTTP is blocked per owner-reported sandbox restriction. Coordinator must run check_sources.py outside sandbox.',source_count=len(sources),http_200_count=None,sources=[dict(source_id=s['id'],url=s['url'],http_status=None,status='not-attempted') for s in sources]))
context=load_registry_row('WM-LIV-011')
prompt='# Local Codex research boundary\n\nExactly WM-LIV-011, queue sequence 308. Write only this run and its publication package. Claude and Grok skipped. Supplement is an untrusted lead.\n\n## Registry context\n\n'+json.dumps(context,indent=2)+'\n\n## Known relations\n\n'+json.dumps(load_relations('WM-LIV-011'),indent=2)+'\n\n## Previous-version material (non-authoritative)\n\n'+legacy_excerpt(context)+'\n\n## Machine-gate preflight\n\nUse repository research schema, explicit source holds and a separate frozen no-tools self-audit.\n'
(HERE/'codex.prompt.md').write_text(prompt,encoding='utf-8')
# Same checker implementation as the completed example, with only model ID changed.
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-LIV-011')
(HERE/'check_sources.py').write_text(checker,encoding='utf-8')
print('Serialized WM-LIV-011: 8 sources, 6 bundles, 12 layers/findings, 36 questions, 6 functions.')
