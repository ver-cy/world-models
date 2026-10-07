# WM-LIV-009 source review

Reviewed 2026-10-07 by Codex. Six admitted primary documents were accessible
through the web research tool. This means selected content was readable, not
that direct HTTP status, a complete content hash, current edition, legal
applicability or independent verification was established. Direct HTTP was not
attempted under the owner-reported sandbox restriction. All six statuses are
unmeasured; zero HTTP 200 responses were measured. The coordinator may run
check_sources.py outside the sandbox. It follows the WM-POL-017 checker exactly,
with only its model identifier changed.

The proposed hierarchy, questions, candidate fields and local functions are
design inferences. The sources support the underlying distinctions; they do not
mandate this Vercy hierarchy or certify its implementation.

| Source | Selected evidence and use | Limit |
|---|---|---|
| SRC-001 [Darwin Core](https://dwc.tdwg.org/terms/) | Organism, organismID, organismScope, Identification, Occurrence and MaterialEntity distinguish a continuing subject from classifications, occurrence records and physical derivatives. Supports identity, recognition and end-state boundaries. | Living quick reference combines normative definitions with non-normative guidance. Exact release unpinned. A mixed-taxon management group cannot map to a single taxonomically homogeneous Organism. |
| SRC-002 [WOAH Chapter 4.3](https://www.woah.org/fileadmin/Home/eng/Health_standards/tahc/current/en_chapitre_ident_design.htm) | Identification and registration sections address individual/group identity, keeper/establishment references, replacement identifiers, movements, changes and links toward product tracing. | Current-path edition unestablished. Guidance is not automatically national law; no universal tagging method or notification deadline admitted. |
| SRC-003 [MIAPPE checklist](https://raw.githubusercontent.com/MIAPPE/MIAPPE/master/MIAPPE_Checklist_Data_Model.html) | Biological material, source material, observation units, samples and observed variables distinguish origin, sampling and trait/method/scale context. | Master branch is not a commit pin. HTML metadata says changed 2024-01-26. Research experiments are its native scope; farm context is a qualified design adaptation. Environment-only observation units are excluded as roots here. |
| SRC-004 [SOSA/SSN Recommendation](https://www.w3.org/TR/2017/REC-vocab-ssn-20171019/) | Observation, observable property, procedure, feature of interest, sampling, phenomenonTime and resultTime support qualified measurement evidence. | Dated 2017 recommendation used deliberately. No current-version supremacy or executable RDF conformance claim. Actuation capability is not imported into this model. |
| SRC-005 [PROV-O](https://www.w3.org/TR/prov-o/) | Entity/activity/agent, attribution, derivation and revision support external operation links and evidence history. | Recommendation displayed as 30 April 2013; latest-path retrieval is not a content hash. Provenance does not certify truth, legal title or permission. |
| SRC-006 [WOAH Chapter 7.1](https://www.woah.org/fileadmin/Home/eng/Health_standards/tahc/current/en_chapitre_aw_introduction.htm) | Articles 7.1.1-7.1.4 distinguish welfare state, care and assessment indicators; supports animal-only welfare evidence and qualified review. | Current-path edition unestablished. No species-specific instrument, treatment or legal compliance rule supplied. |

Discovery also inspected Crop Ontology submission guidance and encountered
retrieval errors on its root and About pages. Those pages were not admitted as
independent evidence. FAO passport-descriptor and MIAPPE publication search
results were discovery leads; no unsupported additional source was counted.

## Legacy and supplement reconciliation

The registry has legacy_alias K9 and points to the agriculture-and-husbandry
specification. The 2026-10-05 split record leaves that legacy card with
WM-ACT-011 and gives WM-LIV-009 its own entry. There are no incoming or outgoing
WM-LIV-009 rows in the frozen relationship ledger. All added neighbor links are
candidate references requiring adopted version pins.

Keep the legacy distinction among herd, animal, cultivation cycle and output
lot. Delegate holding, fields, operations, harvest-event masters, business and
care execution. Do not import its conformance claim or wildcard imports.

The 2026-10-06 supplement explicitly says unreviewed and no new sources read.
Its identity, origin, health and output prompts are leads corroborated only in
the narrower source review above. Reject universal ear-tag identification,
field-plus-season identity, tag-as-proof, required known cultivar/breed, keeper
as automatic record owner, and automatic care/treatment advice. Qualify harvest
as possibly partial or recurring. Defer aquaculture, fungi and broader organism
profiles because the admitted evidence does not establish their coverage.
ISO radio-frequency and machinery interface conformance is not claimed.

## Source gate

Holds remain for exact mutable-source editions, release hashes, applicable
species/jurisdiction profiles, legal and licensing review, and independent
claim-level review. HTTP success alone would not close these holds.
