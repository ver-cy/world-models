# Source review - WM-REC-005

Reviewed 2026-10-06 by Codex. These are selected primary-source readings,
not independent verification or a complete standards survey. Browser tools
returned parsed official pages for all eight admitted URLs. Selected passages
were inspected; availability of a full parsed page is not a claim that every
line was reviewed. Direct HTTP was not attempted under the owner-reported
sandbox restriction. No HTTP status, redirect chain or body hash was measured.
Run check_sources.py outside the sandbox to obtain those measurements.
An HTTP success alone will not close version, applicability or claim review.

The hierarchy, candidate data fields, questions and operations are authored
design proposals. Sources motivate concepts; they do not prescribe this
Bundle/Layer hierarchy. Rights and adoption provisions are policy dependencies,
not a conclusion about any particular artifact's legal use.

| ID | Primary evidence and inspected anchors | Admitted support and limits |
|---|---|---|
| SRC-001 | [W3C Process, 2025-08-18](https://www.w3.org/policies/process/20250818/), section 6 publication and lifecycle headings, 6.3.12.3 retirement distinctions | Issuer-specific status and change relations. The dated process is a bounded example; no universal status enum or current-policy claim. |
| SRC-002 | [DCMI Metadata Terms](https://www.dublincore.org/specifications/dublin-core/dcmi-terms/), dated header and identifier, hasVersion, hasFormat, license, conformsTo entries | Descriptive version, format, rights and reference concepts. The retrieved header identifies 2020-01-20, but the URL is moving. Metadata vocabulary assertions do not validate conformance. |
| SRC-003 | [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174.html), sections 1-2 and rights notice | Case-sensitive BCP 14 interpretation and explicit recognition that normative text need not contain those keywords. This convention cannot be imposed on unrelated specifications. Component rights may differ; no license clearance was performed. |
| SRC-004 | [QA Framework: Specification Guidelines](https://www.w3.org/TR/2005/REC-qaframe-spec-20050817/), sections 2.1-2.3, especially 2.1.1 conformance model | Targets, conformance designations, options and extensions motivate questions. This research neither implements the guidelines nor certifies a described artifact or its implementations. |
| SRC-005 | [OWL 2 Structural Specification, second edition](https://www.w3.org/TR/2012/REC-owl2-syntax-20121211/), sections 3.1-3.4 | Ontology IRI, optional version IRI and document locations motivate separate asset and distribution references. Applies only where that formalism is used. It is not a generic mandatory identifier scheme. |
| SRC-006 | [RFC 7990](https://www.rfc-editor.org/rfc/rfc7990.html), sections 6-7 | Dated example of a canonical representation and rendered publication formats. Subsequent changes and present production policy were not assessed; the research uses no current RFC pipeline claim. |
| SRC-007 | [PROV-O](https://www.w3.org/TR/2013/REC-prov-o-20130430/), starting-point terms and wasDerivedFrom/wasRevisionOf | Attribution and revision relationships motivate evidence links. Provenance does not prove truth, approval or equivalence. Executable RDF mappings remain deferred. |
| SRC-008 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339.html), timestamp grammar and examples | Proposed instant representation keeps seconds and UTC offset. Date-only publication metadata retains its own precision. Calendar, legal effect and issuer transition rules are not supplied by this syntax. |

Other search results and opened background pages were not admitted as sources.
No protected full text is reproduced. Source organizations are attribution,
never model owner names. Owners are neutral steward and reviewer roles.

## Legacy and supplement reconciliation

The registry legacy_alias N6 is a migration lead. The split-resolution row
retains the primary N6 Model / Ontology subject with WM-KNW-001. The corrected
WM-REC-005 purpose concerns published standards and specifications. N6 identity,
version and evidence ideas informed boundary questions only. Its conformance
level, mandatory semantic fingerprint, universal asset registry and unpinned
imports are not inherited. Byte fingerprints cannot fix semantics.

The unreviewed 2026-10-06 supplement supplied leads for edition, scope, reference,
format and rights coverage. Those leads were checked against the sources above.
Its subject-wide inclusion of models and ontologies is narrowed to their
publication artifact aspect. Its blanket no-properties claim is rejected:
scope, status, format and language are direct nonphysical properties. Physical
carrier measurements are delegated. Its extends relation to Document / Record
is left as an optional candidate reference, not unverified schema inheritance.
Its current-edition resolution action is narrowed to qualified observations;
ambiguous successor or adoption evidence remains unresolved.

## Holds

Independent external review is absent. Live HTTP and update-chain verification
are pending. Issuer, adoption, rights, translation and domain profiles require
review before operational use. Nested instance schemas, runtime permissions,
pinned neighbor bindings and conformance fixtures are not implemented.
