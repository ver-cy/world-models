# WM-MEM-010 source review

Review date: 2026-10-21. Reviewer: Codex. Selected primary-source text was
read through the web service. This is neither independent review nor a direct
HTTP probe. No source bodies were saved or hashed locally. Direct HTTP requests
were not attempted under the owner-reported sandbox restriction; statuses are
unmeasured, and zero measured HTTP 200 responses does not mean source failure.
The coordinator can run check_sources.py outside the sandbox.

The Bundle/Layer/Finding structure, candidate fields, questions, functions,
authority checks and agent-memory-specific rules are proposed local design.
Sources ground the concepts; they do not mandate this hierarchy or certify its
implementation. No commercial implementation is admitted as normative evidence.

| Source | Selected evidence and limit | URL |
| --- | --- | --- |
| SRC-001 | ODRL 2.2 policy identity, constraints, conflict strategy and profile sections were available as text. Unknown profile semantics cannot be silently interpreted. Retention authority and local precedence remain adoption decisions. | https://www.w3.org/TR/odrl-model/ |
| SRC-002 | ODRL vocabulary delete and derive entries distinguish the all-copy intent of delete from derived assets. Suppression is a separate local outcome. No execution assurance follows from a term. | https://www.w3.org/TR/odrl-vocab/ |
| SRC-003 | PROV-O revision, derivation and invalidation entries support attribution and lineage. Invalidation marks unavailability in the provenance model; it is not a media-erasure certificate. | https://www.w3.org/TR/prov-o/ |
| SRC-004 | RFC 9111 sections 4.2 and 5.2 describe freshness and no-store limitations. Used only as an analogy separating eligibility from storage. HTTP cache semantics do not define agent-memory decay. | https://www.rfc-editor.org/rfc/rfc9111.html |
| SRC-005 | RFC 3339 section 5.6 timestamp grammar includes seconds and offset. It does not define retention durations, business calendars, trusted clocks or conflict precedence. | https://www.rfc-editor.org/rfc/rfc3339.html |
| SRC-006 | DPV 2.0 section 8.1 describes StorageDuration, StorageDeletion, StorageLocation and StorageRestoration. Header identifies the 2024-08-01 community report as outdated. It is explicitly not a W3C Standard. Version migration remains open. | https://w3c-cg.github.io/dpv/2.0/dpv/ |
| SRC-007 | NIST SP 800-88r2 September 2025 PDF sections 4.5.1 and 4.5.2 distinguish outcome inspection from acceptance of effectiveness. Documentation is addressed in section 4.6. Only policy-level assurance concepts are used; media procedures are excluded. | https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf |
| SRC-008 | NIST SP 800-53r5 PDF identifies December 2020 updates. SI-12 covers lifecycle retention under applicable requirements; AU-11 uses organization-defined audit retention. The landing page announces release 5.2.0, whose differences were not assessed. No current-version completeness is claimed. | https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf |

Discovery and version context:

- The older DPV host redirected to the community-group host used above.
- https://csrc.nist.gov/pubs/sp/800/88/r2/final identified the 2025 revision and linked the PDF.
- https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final identified a later 5.2.0 release. An attempted spreadsheet fetch was unsupported by the web service; it was not admitted as reviewed evidence.

All eight admitted documents supplied selected readable text, not a line-by-line
review of their complete contents. URL status, response-body hashes, release and
errata currency, licensing and adoption applicability remain coordinator gates.
Source accessed_at means time this run recorded the reviewed web-service evidence,
not a measured origin response or a claim that the document was fully verified.

No model-specific supplement or legacy alias/specification is registered.
The registry parent WM-XCT-035 is treated as candidate alignment, not validated
inheritance. The registry's provider provenance is historical metadata and is
not counted as review of this draft. The relations file returned no rows for
this model. Neighbor references derive from registry identities plus the stated
policy boundary and remain proposed optional bindings.
