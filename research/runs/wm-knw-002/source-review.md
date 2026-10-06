# Source review - WM-KNW-002

Research date: 2026-10-06. Codex reviewed selected primary-source content through
the web browsing tool. Availability of a parsed document is not a complete
reading, measured HTTP response, authenticated byte snapshot or independent
claim verification. No direct HTTP request was attempted under the owner-reported
sandbox restriction. Zero HTTP 200 responses were measured; all nine statuses
remain unknown. The coordinator can run check_sources.py outside the sandbox.

The research hierarchy, questions, candidate fields, owner roles and service
rules are proposed local design. Citations explain their evidence basis and
boundaries, not a claim that an external standard mandates this hierarchy.

| ID | Primary evidence reviewed | Admission and limitation |
|---|---|---|
| SRC-001 | [RFC 5646](https://www.rfc-editor.org/rfc/rfc5646), selected tag, private-use and canonicalization material | Tag structure and registry checks are distinct from identifying actual content. Private-use meaning depends on agreement. The web tool redirected to the RFC information endpoint while exposing the RFC text. No implementation or exhaustive errata review. |
| SRC-002 | [Language Subtag Registry](https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry), header and selected typed records | Browser showed File-Date 2026-09-17. Used as a registry reference, not an exhaustive language inventory. A local snapshot and digest are pending; do not infer that this is the newest registry outside this observation. |
| SRC-003 | [RFC 4647](https://www.rfc-editor.org/rfc/rfc4647), section 3 and lookup/default discussion | Filtering and lookup have different result shapes; fallback policy must be explicit. The model proposes traces and refusal paths. RFC selection is not CLDR locale inheritance. No matching engine was built. |
| SRC-004 | [SKOS Reference](https://www.w3.org/TR/skos-reference/), overview, S13/S14 and mapping discussion | Concepts, schemes and labels remain distinct. Preferred-label integrity applies per language tag. Mapping predicates must not be silently replaced with identity. Only candidate projections are admitted; a full RDF binding is pending. |
| SRC-005 | [UAX 15 revision 58](https://www.unicode.org/reports/tr15/tr15-58.html), version header and normalization distinctions | Browser identifies Unicode 18.0.0, 2026-08-12. Canonical and compatibility normalization motivate preserved originals and collision reporting. Security, bidirectional rendering and conformance fixtures were not audited. |
| SRC-006 | [UTS 35 revision 78](https://www.unicode.org/reports/tr35/tr35-78/tr35.html), header, locale identifiers and section 4 distinctions | Browser identifies version 48.2, 2026-03-03. Locale identifiers, inheritance, likely subtags and matching are distinct mechanisms. Concrete locale data, currency/calendar behavior and implementation fixtures remain unverified. |
| SRC-007 | [About TBX](https://www.tbxinfo.net/tbx-about/), overview and exchange purpose | First-party overview supports dialect-based terminology exchange only. The page includes historical material; it does not establish the current ISO 30042 edition or detailed normative categories. Those texts and dialect schemas require later review. |
| SRC-008 | [PROV-O](https://www.w3.org/TR/prov-o/), starting-point terms and derivation/revision discussion | Supports entity, activity, agent and version lineage. Access, retention, authority and approval rules are local proposals, not entailed by provenance predicates. A provenance graph does not establish truth or permission. |
| SRC-009 | [XLIFF 2.1](https://docs.oasis-open.org/xliff/xliff-core/v2.1/os/xliff-core-v2.1-os.html), dated header and segment state attribute | OASIS Standard dated 2018-02-13. Workflow state is not a domain acceptance certificate. Source/target references and review distinction are admitted; schema validation, modules and round-trip exchange are deferred. |

Nine primary sources span six named source organizations. They are not nine
independent reviews: related specifications share publishers and conceptual
lineage. No Claude or Grok result is admitted.

The observed version metadata above are browser evidence only. Direct response
status, redirects, payload hashes, challenge pages, current revisions, licenses
and precise adoption applicability remain a source-verification hold. Successful
coordinator HTTP checks alone will not close substantive or independent review.

Legacy reconciliation is recorded in frozen-context.json and boundary-design.md.
The unreviewed supplement is not a source. No exhaustive ISO 639/15924 inventory
or normative ISO 30042 review was performed.
