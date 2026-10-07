# WM-OBJ-023 source review

Reviewed by Codex through the web tool on 2026-10-07 local date. The eight
admitted URLs returned parsed document content. This records selected-section
reading, not a line-by-line review, raw HTTP-status measurement, independent
verification, licensing approval or confirmation of the latest applicable law.
No source bodies are copied into this package.

| Source | Primary document and selected support | Limits |
| --- | --- | --- |
| SRC-001 | [JCGM 200:2012](https://www.bipm.org/documents/20126/2071204/JCGM_%20200_2012.pdf/f0e1ad45-d337-bbeb-53a6-15fe649d0ff1), sections 2.39, 2.41, 2.44, 3.1-3.6 and chapter 4. Instrument/system boundary, material measures, calibration versus adjustment/verification and separate performance concepts. | Browser PDF available, 108 pages. Individual annotated VIM URLs initially failed, so the admitted source is the retrieved PDF. Local structure and operations are proposals. |
| SRC-002 | [ILAC-G24 / OIML D 10:2022](https://www.oiml.org/en/files/pdf_d/d010-e22.pdf), sections 4-6. Interval selection, historical evidence, intermediate checks and review before further use. | Browser PDF available, 18 pages. Guidance does not establish a universal interval or legal validity period. |
| SRC-003 | [OGC SensorThings Sensing 1.1](https://docs.ogc.org/is/18-088/18-088.html), sections 8.2.1-8.2.8, especially Datastream and Observation tables. Separation of sensor, feature, stream, value and time. | Browser HTML available. Server-default phenomenon time needs an origin flag in the proposed mapping. No adapter or API conformance is claimed. |
| SRC-004 | [SSN Recommendation 2017](https://www.w3.org/TR/2017/REC-vocab-ssn-20171019/), sections 4 and 5. Deployment, platform, observation, capability, operating and survival conditions. | Browser HTML available. Deliberately pinned historical recommendation; newer editions were surfaced but not adopted or assessed. |
| SRC-005 | [NIST traceability policy and FAQ](https://www.nist.gov/metrology/metrological-traceability), sections 3 and 5.1. Traceability belongs to measurement results; equipment calibration alone does not establish it or fitness for purpose. | Browser HTML available. Living-page update version is not independently pinned. No provider or product endorsement is inferred. |
| SRC-006 | [Directive 2014/32/EU](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32014L0032), Articles 1-4 and Annex I, particularly 7-10. Scoped applicability, identification, conditions and protection of relevant parameters/data. | Browser original-act HTML available. Current consolidation, national implementation and in-service controls are unresolved. Neither trade use nor a mark proves universal verification obligations or authenticity. |
| SRC-007 | [SI Brochure English PDF](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9-EN.pdf/2d2b50bf-f2b4-9661-f402-5f9d66e4b507), ninth edition, displayed version 4.01, chapter 5, especially 5.4. | Browser PDF available, 102 pages. A landing-page fetch failed and search results also exposed older versions; the specific admitted PDF displayed 4.01. Direct response hash and independent version confirmation remain pending. |
| SRC-008 | [OIML D 31:2023](https://www.oiml.org/en/files/pdf_d/d031-e23.pdf), section 6, especially software identification and protection of intervention evidence. | Browser PDF available, 91 pages. Conditional guidance for relevant software-controlled instruments; does not authorize changes or establish local law. |

The local CRUD, privacy, namespace, retention and exception rules are explicitly
proposed design safeguards. The standards ground related concepts, not a claim
that every local rule is normative. Cumulative reset/rollover handling is a
proposed exception surface with sector-specific evidence still deferred.

Direct HTTP checks were not run: the owner states that they are sandbox-blocked
and requests the example checker for the coordinator. Thus attempted count is
zero and measured HTTP 200 count is zero. This is not eight observed HTTP
failures. `check_sources.py` matches the WM-POL-017 implementation byte-for-byte
except for the model ID. The coordinator must run it outside the sandbox.
Its HTTP results still require substantive claim, version and applicability
review. The source-verification gate remains open.

The unreviewed card supplement is not admitted as evidence. Its observation
boundary and channel/calibration leads were reconciled against primary sources.
The draft corrects its digital/display bias by including material measures;
separates calibration and verification; qualifies traceability as result-specific;
rejects universal trade-law and fixed-interval assumptions; and replaces its
consent-only statement with a request for the applicable authority and purpose.
Protocol names without researched bindings remain deferred. No supplement was
edited and its provider attribution is not counted as independent review.
