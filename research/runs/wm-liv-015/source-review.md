# WM-LIV-015 source review

Reviewed by Codex on 2026-10-07 through the web browsing tool. This is a
claim-scoped primary-document review, not independent verification. Direct HTTP
checks were not executed because the owner reports sandbox blocking. No HTTP
status or body digest is claimed. Run check_sources.py outside the sandbox.
That checker is the WM-POL-017 checker with only its model identifier changed.

All structural content is a proposed local design based on the distinctions
below. The sources do not prescribe this bundle hierarchy, its candidate field
groups, its local lifecycle states or its six local operations.

| Source | Primary evidence read and admitted | Limits |
|---|---|---|
| SRC-001 | [PhenotypicFeature](https://phenopacket-schema.readthedocs.io/en/latest/phenotype.html), Data model and Explanations. Feature type, exclusion, severity, modifiers, onset, resolution and evidence support qualified assertions. | Documentation labels itself 2.0; latest is mutable. The local uncertain/not-assessed/unavailable states are a proposed extension, not native boolean values. |
| SRC-002 | [Measurement](https://phenopacket-schema.readthedocs.io/en/latest/measurement.html), Data model and Explanations. Typed quantitative, ordinal and categorical values; assay, observed time and procedure; measurement differs from a derived feature conclusion. | No clinical ranges from examples are adopted as universal. No adapter or schema binding was executed. |
| SRC-003 | [HPO clinician guide](https://obophenotype.github.io/human-phenotype-ontology/clinicians/what-is-phenotype/), phenotype definition and deep phenotyping discussion. Clinical abnormalities have a narrower scope than all observable biological traits. | The guide is not a pinned HPO ontology release. It supports keeping trait evidence separate from diagnostic conclusions, not particular genetic associations. |
| SRC-004 | [MIAPPE checklist](https://raw.githubusercontent.com/MIAPPE/MIAPPE/master/MIAPPE_Checklist_Data_Model.tsv), ENVIRONMENT, EXPERIMENTAL FACTOR, EVENT, OBSERVATION UNIT, SAMPLE and OBSERVED VARIABLE sections. Subject level, sample context and trait-method-scale definitions support biological assertion context. | Mutable master retrieved as text, not pinned to a release or commit. MIAPPE includes environmental-only units; this draft deliberately excludes those. A plant or plot is not always an individual organism. |
| SRC-005 | [Crop Ontology Pages](https://wiki.planteome.org/index.php/Crop_Ontology_Pages), Trait Dictionary V5 and mapping tables. Distinct IDs, computation methods, scale classes and projection loss support versioned variable references. | Historical page links oldid 1791 and contains drafting notes and apparent swapped entity/attribute examples. Those examples and current API behavior are not adopted. |
| SRC-006 | [UCUM specification](https://ucum.org/ucum), Introduction, unit semantics and conformance distinction. Displayed version 2.2 dated 2024-06-17. | No unit parser was run. Dimensional equivalence cannot establish same biological trait, method, anatomical site or comparability. |
| SRC-007 | [SOSA/SSN Recommendation](https://www.w3.org/TR/2017/REC-vocab-ssn-20171019/), observation, feature of interest, sampling, results and phenomenonTime. These support the separation of bearer, property, procedure, result and time. | Historical edition deliberately selected. RDF restrictions are not silently imported as this draft's instance schema. |
| SRC-008 | [PROV-O Recommendation](https://www.w3.org/TR/2013/REC-prov-o-20130430/), starting and expanded terms, derivation, revision, attribution and invalidation. Supports evidence and revision links. | No truth, authority or permanent-retention guarantee follows from a provenance graph. Disposal policy is a local design dependency. |
| SRC-009 | [GA4GH responsible-sharing overview](https://www.ga4gh.org/product/framework-for-responsible-sharing-of-genomic-and-health-related-data/), overview, Benefits and Community resources. Privacy, fairness, human rights and non-discrimination ground the proposed governance surface. | Full linked framework and jurisdictional law were not reviewed. The page is guidance, not binding legal authority or consent to share instance data. |

Browser retrieval succeeded for the nine admitted URLs. This does not establish
direct HTTP 200 responses, immutable contents, latest release status, licensing,
legal applicability or independent support for every profile. Initial guessed
Phenopacket feature and MIAPPE Markdown URLs failed; they were not admitted.
The canonical feature link was followed from Measurement; the MIAPPE TSV link
was followed from the project's official website. No inaccessible source is
silently counted as a successfully reviewed document.

## Untrusted supplement reconciliation

The 2026-10-06 supplement was read only as a lead. It declared that no new
sources were read. Its trait/method/scale and observation-context ideas are
independently supported by SRC-001 through SRC-005. Its categorical claim that
traits are only observed is too narrow: the result now distinguishes raw
measurement, computed trait, reported assertion and prediction. SRC-002 and
SRC-005 support calculations and derived conclusions; predictions are kept
explicitly separate as a local safeguard.

The supplement's individual-only boundary was rejected in favor of explicit
subject level, supported by SRC-004 and SRC-007. Date is not used as assertion
identity. Human data classification and consent duties require profile-specific
review; this draft does not claim that every human trait datum has one universal
legal classification or that consent is the sole authority for processing.
No supplement text, authorship claim or source list was admitted as provider
research. The supplement was not edited.

## Registry and completeness

Queue sequence 311 and the exact registry record were read. legacy_alias and
existing_spec_ref are empty. No legacy reconciliation is applicable. The
relation ledger returns no rows. The parent WM-LIV-002 is qualified as a
conditional subject reference, not organism inheritance. Proposed neighbor
links require version pinning before adoption. Human clinical and plant
research coverage does not establish animal, microbial or ecological profile
completeness. Every local function is proposed and unimplemented.
