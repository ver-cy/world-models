# Source review for WM-MEM-012

Review date: 2026-10-21T17:25:34Z. All eight admitted URLs supplied readable document text through the web service. Selected sections were assessed; no full-document, latest-version, errata or implementation certification is claimed. Direct HTTP was not attempted in the sandbox, so there are no measured HTTP responses. check_sources.py uses the completed example unchanged except for model ID.

The complete hierarchy, questions and proposed operations are authored design inferences. Sources establish component concepts, not this exact model or interoperability of arbitrary agent memories. No candidate PAM or OAMP specification is admitted without a verified version and normative mapping.

## SRC-001 - The BagIt File Packaging Format (V1.0)
[The BagIt File Packaging Format (V1.0)](https://www.rfc-editor.org/rfc/rfc8493.html)
RFC 8493, October 2018; Independent Submission, Informational
Sections 2, 3 and 5 support manifests, complete versus valid bags, safe resource boundaries and the limited assurance of checksums.
Selected web-service text reviewed; direct status and bytes unmeasured; applicability and errata verification remain open.

## SRC-002 - JSON Web Signature (JWS)
[JSON Web Signature (JWS)](https://www.rfc-editor.org/rfc/rfc7515.html)
RFC 7515, May 2015; selected sections 4, 5 and 10
Protected content, verification, key origin and replay considerations inform a proposed signature evidence profile. JWS also permits MACs; this model does not equate a MAC with an asymmetric signature.
Selected web-service text reviewed; direct status and bytes unmeasured; applicability and errata verification remain open.

## SRC-003 - JSON Canonicalization Scheme (JCS)
[JSON Canonicalization Scheme (JCS)](https://www.rfc-editor.org/rfc/rfc8785.html)
RFC 8785, June 2020; Independent Submission, Informational
Section 3 supports deterministic JSON serialization with restricted inputs. It is not graph canonicalization and does not establish semantic equivalence.
Selected web-service text reviewed; direct status and bytes unmeasured; applicability and errata verification remain open.

## SRC-004 - PROV-O: The PROV Ontology
[PROV-O: The PROV Ontology](https://www.w3.org/TR/prov-o/)
Recommendation 2013-04-30; sections 3 and 4
Entity, activity, attribution, derivation, revision and invalidation distinguish original memories from exported representations and later receipts.
Selected web-service text reviewed; direct status and bytes unmeasured; applicability and errata verification remain open.

## SRC-005 - ODRL Information Model 2.2
[ODRL Information Model 2.2](https://www.w3.org/TR/odrl-model/)
Recommendation 2018-02-15; permissions, prohibitions, duties and constraints
Policy expression supports scoped transfer conditions. Policy syntax supplies neither proof of authority nor enforcement or universal legal permission.
Selected web-service text reviewed; direct status and bytes unmeasured; applicability and errata verification remain open.

## SRC-006 - RO-Crate Metadata Specification 1.1 - Structure
[RO-Crate Metadata Specification 1.1 - Structure](https://www.researchobject.org/ro-crate/specification/1.1/structure.html)
Version 1.1; deliberately selected historical alignment, not a latest-release claim
Metadata, data entities and external resources form a described aggregate. RO-Crate metadata is explicitly not an exhaustive inventory; a separate completeness manifest is required by this authored profile.
Selected web-service text reviewed; direct status and bytes unmeasured; applicability and errata verification remain open.

## SRC-007 - JSON-LD 1.1
[JSON-LD 1.1](https://www.w3.org/TR/json-ld11/)
Recommendation 2020-07-16; contexts and node identifiers
Contexts and identifiers support a versioned semantic binding; a readable JSON document does not by itself preserve the interpretation of memory fields.
Selected web-service text reviewed; direct status and bytes unmeasured; applicability and errata verification remain open.

## SRC-008 - Date and Time on the Internet: Timestamps
[Date and Time on the Internet: Timestamps](https://www.rfc-editor.org/rfc/rfc3339.html)
RFC 3339, July 2002, section 5.6
Timestamp syntax supports seconds and explicit offsets. Export, observation, verification and receipt time have separate authored meanings; syntax is not a trusted clock.
Selected web-service text reviewed; direct status and bytes unmeasured; applicability and errata verification remain open.

RO-Crate follow-up evidence: [version page](https://www.researchobject.org/ro-crate/specification/1.1/index.html), [root entity](https://www.researchobject.org/ro-crate/specification/1.1/root-data-entity.html), and [data entities](https://www.researchobject.org/ro-crate/specification/1.1/data-entities.html). These support the same admitted specification and are not counted as independent source organizations. Version 1.1 is deliberately selected; the site advertises later versions.

RFC 8493 and RFC 8785 are Informational Independent Submissions, not Internet Standards Track documents. RFC 7515 and RFC 3339 are IETF specifications. W3C and the RO-Crate community provide the other independent primary evidence bodies.

No source document or organization is assigned ownership of an adopting memory package. Provider names in process manifests identify the required research waiver only.
