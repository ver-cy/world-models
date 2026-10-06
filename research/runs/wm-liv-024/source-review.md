# WM-LIV-024 source review

Reviewed 2026-10-07 by Codex. Evidence is selected primary-source text retrieved
through the web tool, not independently verified current-law or conformance
evidence. No direct HTTP request was attempted under the owner's stated sandbox
restriction. All HTTP statuses and response-body hashes are unmeasured. Zero
measured HTTP 200 responses does not mean zero reachable sources.

| ID | Exact source | Reviewed evidence and limits |
| --- | --- | --- |
| SRC-001 | [ISO 20387:2018](https://www.iso.org/standard/67888.html) | Public abstract and edition metadata retrieved. Research biobanking scope includes multiple organism classes and excludes therapeutic and food/feed production uses. Page indicated revision pending. Full paid normative text was not read; no clause-level conformance claim. |
| SRC-002 | [MIABIS Biobank Core 3.0](https://miabis.bbmri-eric.eu/Core/V3/Data-describing-Biobank.html) | Definition and BIOBANK-01, 05, 09-12 read. Repository is an entity or organizational part hosting collections, with organizational attributes. The initial URL without .html failed; this exact admitted URL returned content. Mutable table, not a pinned schema release. |
| SRC-003 | [MIABIS Collection Core 3.0](https://miabis.bbmri-eric.eu/Core/V3/Data-describing-Collection.html) | Definition and COLLECTION-01, 07, 13-17 read. Collections have separate identity and shared context/stewardship. The sample and data hierarchy is an alignment, not an implemented mapping. |
| SRC-004 | [MIABIS Sample 1.1](https://miabis.bbmri-eric.eu/Sample%2BDonor%2BEvent/V1.1/Data-describing-Sample) | SAMPLE-01, 03-05, 11-12 read. Scoped sample IDs, condition categories, qualified date precision and use restrictions inform reference questions. Current release date not stated; do not replace missing date precision with invented instants. |
| SRC-005 | [NCI Best Practices, fourth edition](https://dctd.cancer.gov/data-tools-biospecimens/biospecimens-biobanks/resources/best-practices/biospecimen-resources/appendices/2026-4th-edition-best-practices.pdf) | Correct PDF reached from the current introduction page, 118 pages. Selected sections B.2, B.8.1.4, B.12, C.2.8, C.3 and C.6 read for custodianship, inventory, quality evidence and continuity. Initial search-index PDF URL returned a web-tool fetch 404 and was not admitted. No biological handling instructions copied. Guidance is voluntary and oriented to US cancer research. |
| SRC-006 | [Declaration of Taipei](https://www.wma.net/policies-post/wma-declaration-of-taipei-on-ethical-considerations-regarding-health-databases-and-biobanks/) | 2016 version, paragraphs 3-7 and 11-21 read. Human-material rights, future-use withdrawal and governance motivate questions. Ethical declaration is not treated as law for all repositories. |
| SRC-007 | [Nagoya Protocol Article 6](https://www.cbd.int/abs/text/articles?sec=abs-06) | Article 6 read in full. Conditional permission, competent authority and agreed-terms evidence support applicable non-human profiles. Domestic implementation, temporal scope and individual accession applicability remain unverified. |
| SRC-008 | [GDPR original Official Journal text](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng) | Articles 5, 6, 9, 17-19 and 89 examined. Data basis, minimization, qualified erasure and research safeguards inform conditional EU profiles. Consolidated current law and national tissue/research law not verified. |

The hierarchy, local IDs, answer objects, role assignments and proposed functions
are Codex modeling decisions motivated by these sources. They are not quotations
or assertions that a source mandates this hierarchy. No direct quotes retained.
Review covered selected passages, not exhaustive line-by-line review of all texts.
All eight admitted URLs supplied web-tool content; that observation is distinct
from direct HTTP status, full-document validation, release pinning or licensing.

Discovery-only leads excluded from the admitted evidence set: the older NCI
landing page, the failed NCI PDF URL, an OECD archive viewer that returned no
document text, the MIABIS overview used to locate entity tables, and search
results from secondary sources. ISBER was named by the supplement but was not
independently read and is not an admitted source.

## Supplement and registry reconciliation

The unreviewed 2026-10-06 supplement was read without editing. Its general
repository/sample separation is supported by the MIABIS tables. Universal
continuous-temperature requirements are not admitted: actual monitoring needs
and preservation profiles require evidence. Sample volumes and processing
history belong to specimen masters; observations and storage-unit measurements
are linked. Its suggested exclusion of seed or natural-history collections is
not generalized: research non-human profiles remain possible within the ISO
scope. Withdrawal does not imply automatic erasure of every record or reversal
of completed research. Access decisions and external acts require their own
authority. Owners are role descriptions, not named source organizations.

The registry's standalone-mm is a catalogue class, not a subject-kind enum. Its
parent_ids=WM-LIV-023 does not establish specimen inheritance. The CONTAINS
candidate is represented as collection-mediated specimen composition, preserving
separate specimen identity and lifecycle. No legacy_alias exists. Planned or
retired repositories may have no current specimen holdings.

## Open source gate

The coordinator can run check_sources.py outside the sandbox. It is the
wm-pol-017 checker with only the model ID changed. Its successful HTTP response
and body hash still would not close substantive source/version, legal-profile,
licensing or independent-review holds. The current source-http-checks.json
explicitly records zero attempts, null statuses and zero measured successes.
