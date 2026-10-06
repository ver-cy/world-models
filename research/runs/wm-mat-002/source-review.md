# Source review for WM-MAT-002

Reviewed by Codex on 2026-10-07 through web search and document retrieval.
Source access timestamps identify this research session, not a full-text or
current-edition certification. Eight primary sources represent four distinct
organizations. Seven admitted URLs returned readable browser content; one was
available only as an official indexed excerpt. Direct local HTTP requests were
not attempted because the owner reports the sandbox block. No response status
or body hash was measured locally. The coordinator checker is copied from
WM-POL-017 with only the model ID changed.

The Bundle/Layer/Finding structure, local operations, access defaults and
retention rules are proposed modeling decisions. Source references identify
the technical concepts informing them, not an assertion that a source
prescribes this model or its governance. No numerical material property or
acceptance threshold has been copied or invented.

| ID | Evidence inspected | Admitted support and limitation |
| --- | --- | --- |
| SRC-001 | [NISTIR 6939](https://nvlpubs.nist.gov/nistpubs/Legacy/IR/nistir6939.pdf), browser PDF text, January 2003, Appendix A elements and examples | Material names, composition, phases, processing, dimensional context, property data and metadata support separating these concerns. Historical MatML 3.0; no claim of current schema status, mandatory fields or implemented mapping. |
| SRC-002 | [ISO 6892-1:2019 catalogue](https://www.iso.org/standard/78322.html), abstract and edition metadata | Metal tensile testing at room temperature is a scoped method example. Catalogue reports edition 3 and 2025 confirmation. Full normative text, detailed test procedure and acceptance criteria were not read or adopted. |
| SRC-003 | [ISO 527-1:2019 catalogue](https://www.iso.org/standard/75824.html), redirected to /standard/527-1, public scope and metadata | Selected plastics and composites have method applicability and specimen distinctions; the scope excludes some material forms. Edition 3 is marked to be revised. No latest-future-edition or universal-method claim. |
| SRC-004 | [NIST TN 1297 section 7](https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-7-reporting-uncertainty), online reporting section; parent identifies the 1994 edition | Uncertainty reporting retains its type and evaluation context, including coverage-factor meaning. Does not establish a material's allowable, acceptance or population representativeness. |
| SRC-005 | [PROV-O Recommendation](https://www.w3.org/TR/2013/REC-prov-o-20130430/), selected attribution, derivation, revision and time definitions | Supports provenance links and revision distinctions. Does not prescribe our permissions, retention period or ownership policy, and cannot certify evidence truth. |
| SRC-006 | [ECHA safety data sheets guidance](https://echa.europa.eu/en-GB/safety-data-sheets), official indexed excerpt only | Supports a limited hazard/safety-document reference concept. Page fetch failed; a linked factsheet returned a browser 403. Full guidance, current legal duties, physical-form applicability and jurisdictional completeness are unverified. No legal rule or hazard classification was admitted. |
| SRC-007 | [ISO 14040:2006 catalogue](https://www.iso.org/standard/37456.html), public abstract and metadata | Assessment claims require scope and limitations. Catalogue lists amendment 1:2020. Full text and amendment were not read; no assessment calculation, comparative assertion approval or conformance claim. |
| SRC-008 | [NIST MaterialProperty](https://pages.nist.gov/material-schema/MaterialProperty/), readable version 0.1 page | Variable, unit, technique, controlled context and derivation are exploratory mapping leads. Page expressly says pre-alpha and under construction. Kept as optional alignment, not an authoritative production dependency. |

Additional discovery: the BIPM JCGM 100 PDF and publication page failed retrieval
or timed out. They are not admitted sources; uncertainty support instead uses
the readable NIST reporting guidance. An ISO draft search result and an ASTM
news result were discovery only, not admitted normative evidence. Browser
failures are separate from local direct-HTTP status, which remains unmeasured.

## Input reconciliation

The registry purpose and sequence 317 establish a grade-definition subject.
There are no incoming or outgoing rows for WM-MAT-002 in the relation ledger.
All proposed model links are optional candidate references, awaiting pinned
implementation bindings. They do not amend the ledger.

Legacy M1 joins substances, grades, lots, hazard classification and stock.
The split-resolution ledger assigns the primary legacy card to WM-MAT-001.
This successor admits grade identity, composition and conditioned properties;
lot events, locations, substance registration and hazard execution are excluded.
Legacy universal conformance and wildcard import claims are rejected.

The unreviewed supplement's grade/lot separation and condition-qualified
properties survived review. Its formula-versus-grade distinction is qualified:
a formulation and a grade may describe different aspects of the same material.
Its property examples do not become universal mandatory properties. No new
CAS assignment, equivalence table, EN 10204 conformance or REACH duty is claimed.
ISO test-method citations support only the inspected public scope. The original
supplement remains read only and is not counted as an evidence source.

## Remaining gates

Coordinator: run check_sources.py, inspect redirects/challenges, then verify
the claimed source edition and claim support. A 200 response alone closes
neither substantive verification nor licensing/applicability review.
Independent review, full standards/profile review and executable conformance
remain open regardless of source reachability.
