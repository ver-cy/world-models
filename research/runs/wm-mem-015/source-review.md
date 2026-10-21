# Source review for WM-MEM-015

Reviewed 2026-10-21 by Codex. Eight admitted primary pages returned readable
content through the web service. The review covers selected sections, not an
exhaustive conformance or current-version audit. accessed_at records this research
session, not a measured origin-server HTTP response. No direct HTTP request was
attempted because the owner reports that those checks are blocked in the sandbox.
There are zero measured HTTP 200 responses, not eight failed origin responses.
The coordinator can run check_sources.py outside the sandbox. HTTP success alone
cannot close claim-support, version, errata or applicability gates.

| ID | Primary page and reviewed support | Limits and local interpretation |
| --- | --- | --- |
| SRC-001 | [Web Annotation Data Model](https://www.w3.org/TR/annotation-model/), sections 4.1-4.3, especially 4.2.4-4.2.6: specific source resources, quotes, positions, normalization and states. | The passage profile chooses to reject ambiguous matches for serving. The source permits multiple quote matches; it does not require this local rejection policy. Source selectors are alignments, not a retrieval passage standard. |
| SRC-002 | [PROV-O](https://www.w3.org/TR/prov-o/), sections 3.1-3.3 and terms for derivation, revision and invalidation: digital entities, activities and lineage. | Local revision identity and availability rules are design inferences. Provenance does not establish correctness or rights. |
| SRC-003 | [OASIS searchRetrieve SRU 2.0](https://docs.oasis-open.org/search-ws/searchRetrieve/v1.0/os/part3-sru2.0/searchRetrieve-v1.0-os-part3-sru2.0.html), response Table 3: record identifier and result-set position are distinct. | No SRU implementation or full protocol mapping is supplied. Optional response fields are not silently made universal requirements. |
| SRC-004 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339), section 5.6 timestamp syntax. The service redirected to the RFC information page containing the text. | RFC 9557 update is visible but not profiled. Event-versus-observation separation is a local provenance rule. |
| SRC-005 | [ODRL Information Model 2.2](https://www.w3.org/TR/odrl-model/), policy classes, permissions, prohibitions, constraints and duties. | A policy expression is not enforcement or a legal grant. Retention, rights and privacy rules require an adoption profile. |
| SRC-006 | [OWASP LLM01:2025](https://genai.owasp.org/llmrisk/llm01-prompt-injection/), indirect input risk and mitigation principles. | Only policy-level trust separation is admitted. No attack instructions, screening guarantee or complete security claim. The general project landing page was discovery only. |
| SRC-007 | [Apache Lucene 10.3.1 vector field API](https://lucene.apache.org/core/10_3_1/core/org/apache/lucene/document/KnnFloatVectorField.html), vector dimension and similarity field descriptions. | The API explicitly warns of experimental compatibility. This is an optional implementation example, not a universal engine, required embedding or model-wide dimension limit. |
| SRC-008 | [W3C Data Quality Vocabulary](https://www.w3.org/TR/vocab-dqv/), sections 4.1-4.2: measurement resource, metric, value and datatype. | A Working Group Note, not a Recommendation. Applying it to passage assessment is a local alignment, not an objective truth score. |

A discovery fetch of RFC 9110 failed with a web-service content-length limit.
It is not an admitted source and supports no finding. No full-text capture or
direct response-body hash is claimed for any admitted source.

The Bundle/Layer/Finding hierarchy, question design, optional bindings and local
operations are research proposals informed by these sources. None of the sources
defines this complete hierarchy. All eight service sections are local governance
requirements, with concept support from source identity, provenance, timestamps,
rights and trust guidance. Operational conformance remains a hold.
