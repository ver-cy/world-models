# Source review for WM-MEM-007

Reviewed 2026-10-21 by Codex through the web reading service. Eight admitted
primary-source URLs returned readable document text. Review was restricted to
the sections below, not a complete conformance, errata, licensing or version
audit. Direct origin HTTP requests were not attempted because the owner reports
they are blocked in this sandbox. Origin status codes, redirect behavior and
body hashes are unmeasured. Zero measured HTTP 200 responses means no
measurement, not eight failed requests. `check_sources.py` is prepared for the
coordinator and differs from the WM-POL-017 checker only in model id.

The hierarchy, questions, candidate fields, vocabularies and local operations
are proposed design inferences. Citations identify supporting concepts; no
source defines this whole model or mandates its structure. These eight sources
come from five organizations: W3C, CNCF, Apache Software Foundation, IETF and
OWASP. Separate Apache pages are complementary technical evidence, not separate
independent institutional opinions.

| Source | Selected evidence and locator | Local inference and limit |
| --- | --- | --- |
| SRC-001 | [PROV-DM](https://www.w3.org/TR/prov-dm/), Recommendation 2013-04-30, sections 5.1.1, 5.1.2, 5.1.4 and 5.2.1. Entities, activities, usage and derivation have distinct roles. | Model a recall attempt as an occurrence and its descriptive trace as an artifact. Require evidence for downstream use. PROV does not prove truth, entailment or private causal reliance. |
| SRC-002 | [CloudEvents 1.0.2](https://raw.githubusercontent.com/cloudevents/spec/v1.0.2/cloudevents/spec.md), terminology and required id/source attributes. A single occurrence can have multiple event representations; duplicate delivery can reuse source/id. | Keep occurrence, transport delivery, retry and revision identities distinct. Optional transport alignment only, with no implemented binding. |
| SRC-003 | [Apache Lucene TopDocs 10.3.1](https://lucene.apache.org/core/10_3_1/core/org/apache/lucene/search/TopDocs.html), fields, merge methods and rrf. Top hits, ordering, tie handling and rank fusion are explicit. | Preserve stage-specific candidate order and score meaning. Do not compare incompatible score scales. Several APIs are experimental; this is an illustrative implementation profile. |
| SRC-004 | [Apache Lucene TotalHits 10.3.1](https://lucene.apache.org/core/10_3_1/core/org/apache/lucene/search/TotalHits.html), record components and description. Count interpretation depends on exact or lower-bound relation. | Separate delivered list length from match count and count qualifier. Neither measure proves full corpus recall or answer quality. |
| SRC-005 | [Apache Solr Common Query Parameters](https://solr.apache.org/guide/solr/latest/query-guide/common-query-parameters.html), defType, sort, rows, fq, debug, partialResults and timeAllowed. | Keep requested controls separate from observed completion and partial coverage. The reviewed page labels itself 10.0; its latest URL is moving and no immutable pin was checked. Behavior must not be generalized to every engine. |
| SRC-006 | [Web Annotation Data Model](https://www.w3.org/TR/annotation-model/), Recommendation 2017-02-23, sections 4.2 and 4.3. Selectors locate segments and state identifies a representation. | Carry version-bound passage locators without copying payload by default. Annotation locators are not evidence of use. Annotation TimeState has its own UTC/xsd:dateTime rules; a future mapping must reconcile these with the local RFC 3339 profile. |
| SRC-007 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339), July 2002, section 5.6. Timestamp grammar includes seconds and numeric offset or Z. | Apply the repository timestamp rule, separately model occurrence and observation time, and require units/method for durations. The web service redirected to the RFC information page with full text; direct redirect chain, errata and subsequent updates remain unverified. |
| SRC-008 | [OWASP LLM08:2025](https://genai.owasp.org/llmrisk/llm082025-vector-and-embedding-weaknesses/), prevention and mitigation sections 1-4. Permission-aware retrieval, source validation and activity logging address leakage and poisoning risks. | Record externally governed authority and review evidence; keep hazardous details at policy level. Local minimization and retention rules qualify logging, which is not a reason to keep sensitive payload forever. The page is living guidance, not a compliance certification. |

PROV-O, the CloudEvents overview and the NIST Privacy Framework landing page
were also inspected as discovery context. They are not admitted evidence and no
claims depend on them. No commercial product is selected or assigned ownership.

## Verification hold

All eight sources have selected claim support reviewed by the sole active
provider. None has independent claim verification. Source body hashes and direct
HTTP status remain pending; source availability, version applicability and
future changes require coordinator review. An HTTP success alone cannot close
claim-support, current-version, mapping or adoption-profile holds.
