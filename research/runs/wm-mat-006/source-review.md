# WM-MAT-006 source review - 2026-10-07

This is a proposed information model, not a reproduction of a standard. Its
hierarchy, questions, answer groups, roles and local operations are authored
design choices informed by the sources below. Source citations support their
subject matter, not a claim that these exact fields are legally mandated.

| Source | Evidence actually inspected and admitted | Verification limitation |
| --- | --- | --- |
| SRC-001 | [UNECE GHS Rev.11 overview](https://unece.org/transport/documents/2025/09/standards/globally-harmonized-system-classification-and-labelling). Official indexed overview identifies the September 2025 edition, hazard classification and label/SDS communication framework. | Browser opening returned 403. Full GHS text and national adoption were not verified. No chapter-level criteria or classifier is admitted. |
| SRC-002 | [OSHA Hazard Communication](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.1200), selected paragraphs (a), (c), (d), (f), (g), (i). Distinct identity, classification, communication and qualified disclosure informed the proposed records. | Browser text available. Current legal consolidation, transition dates and exceptions not certified. The page states primary alignment with GHS Revision 7, so Rev.11 must not be assumed adopted. |
| SRC-003 | [OSHA Appendix D](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.1200AppD), Table D.1. Identification, evidence/property categories, communication and revision fields inspected. | Browser text available with January 8, 2026 amendment citation. Content for sections 12-15 is described as non-mandatory; main rule (g)(2) separately requires headings and says information requirements there are not enforced. Do not flatten this into a universal missing-section rule. No operational SDS procedures reproduced. |
| SRC-004 | [ECHA classification overview](https://echa.europa.eu/regulations/clp/classification). Official indexed text distinguishes hazard from exposure risk, endpoint-scoped harmonised classification and self-classification, mixture evidence and re-evaluation. | Browser opening failed. Indexed overview only; authentic consolidated CLP and endpoint exceptions remain unverified. |
| SRC-005 | [ECHA C&L Inventory](https://echa.europa.eu/en-GB/web/guest/regulations/clp/cl-inventory). Official indexed text distinguishes harmonised entries from notifications/registrations and states submitted data are not accuracy-verified. | Browser opening failed. No substance lookup, downloaded inventory, current entry or completeness claim. |
| SRC-006 | [EPA TSCA Inventory overview](https://www.epa.gov/tsca-inventory/about-tsca-chemical-substance-inventory). Official text covers membership meaning, regulatory flags, confidential identities and public/master inventory distinctions. | Browser page available. No inventory snapshot or substance-level determination. Public search absence cannot support an unrestricted-use conclusion. |
| SRC-007 | [ECHA Authorisation List](https://echa.europa.eu/authorisation-list). Official indexed text identifies Annex XIV, application/decision distinction and authentic Official Journal text as legally authoritative. | Browser opening failed. No current Annex XIV entry or authorization decision verified. This overview is not a legal permission engine. |
| SRC-008 | [PROV-O](https://www.w3.org/TR/prov-o/), Recommendation 2013-04-30, selected starting and expanded terms in sections 2 and 3. Attribution, derivation and revision inform provenance references. | Browser document available; no executable RDF mapping, signature or truth certification. |

Direct HTTP checks were not attempted: the owner explicitly states they are
blocked in this sandbox and requested a coordinator-run script. Therefore zero
HTTP 200 responses were measured, zero requests were attempted and every direct
status remains unmeasured. These are not failed-source determinations. The
script check_sources.py is copied from WM-POL-017 with only its model ID changed.
Browser retrieval and indexed content are separate evidence channels, neither a
substitute for direct response hashing nor proof of current legal applicability.

## Supplement and boundary reconciliation

The 2026-10-06 card supplement is unreviewed, says no new sources were read and
was not edited. Its identity, classification, communication and currency leads
are supported only to the extent described above. Its suggestion that label
elements are simply consequences of classification is qualified by an explicit
scheme/exception/rendering review. Its physical-property suggestions become
references to observations rather than properties of this abstract profile.
Labels and SDSs aid recognition but cannot independently prove material identity.
Its broad compliance framing is narrowed to attributed assertions and qualified
external decision references. No automatic derivation of legal obligations is
admitted. Its containment and logistics relationships are not ratified.

The registry has no legacy alias and no existing specification reference, so
there is no legacy specification to reconcile. No matching relationship rows
were found. Candidate WM-MAT-001, WM-MAT-003, WM-MAT-007 and WM-MAT-008 references
use names verified in the registry but remain unpinned proposals. Substance and
mixture bindings are alternatives. A runtime subject reference is required even
though no one particular neighboring model is universally mandatory.

The profile is a persistent entity record across revisions, not a classifier
vocabulary or material entity. The registry value standalone-mm is a record-plane
label and is not copied into the research schema's subject-kind enumeration.

## Pending assurance

Independent provider review, direct source/version checks, authentic legal-text
and regional applicability review, licensing/translation checks, nested instance
schemas, pinned mappings and adversarial conformance fixtures remain open.
No dangerous-material procedures, substance-specific values or current legal
permissions are generated.
