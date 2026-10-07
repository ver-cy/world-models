# WM-SPC-003 source review

Reviewed 2026-10-07 by Codex using the web browsing tool. The source URLs below
identify primary publisher documents. Browser text access is not a measured
direct HTTP success, exhaustive standards review or proof of current applicability.
Direct HTTP was not attempted: the owner reports that it is blocked in this
sandbox. The supplied check_sources.py is for the coordinator outside the sandbox.
The initial source-http-checks.json records nine unattempted URLs and zero
measured HTTP 200 responses, not nine observed connection failures.

| ID | Primary document and reviewed scope | Support admitted and limits |
| --- | --- | --- |
| SRC-001 | [ObsCore 1.1](https://www.ivoa.net/documents/ObsCore/), recommendation landing page and abstract | Discovery metadata, ObsTAP and separation from more complete models. Full PDF retrieval failed in the browser; errata contents were not reviewed. No mandatory field list, calibration enum or full conformance claim is admitted from this landing page. |
| SRC-002 | [FITS 4.0](https://fits.gsfc.nasa.gov/standard40/fits_standard40aa-le.pdf), contents and selected text in sections 3-4 and 8-9, especially time representations | File/representation structure, units and coordinate qualifiers. Section 9 distinguishes scientific time scales, reference values and positions. Native FITS date strings cannot simply be relabeled as RFC 3339 UTC timestamps. The 75-page PDF was accessible as text; no implementation or exhaustive review was performed. |
| SRC-003 | [IVOA Provenance 1.0 model description](https://www.ivoa.net/documents/ProvenanceDM/20200411/Provenance.html), Activity, ActivityDescription, Agent, Collection, DatasetEntity and configuration definitions | Inputs, outputs, method versions and participant roles support a local lineage graph. A dataset entity represents a file rather than being the file itself. No runtime provenance service is implemented. Recommendation version was checked on its official landing page. |
| SRC-004 | [IVOA Identifiers 2.0](https://www.ivoa.net/documents/IVOAIdentifiers/20160523/REC-Identifiers-2.0.html), resource identity and section 4.1 | Dataset identifiers can distinguish creator and publisher identities. Identifier roles and namespaces require explicit handling; a location is not sufficient identity. No universal DOI requirement is inferred. |
| SRC-005 | [DataLink 1.1](https://www.ivoa.net/documents/DataLink/20231215/REC-DataLink-1.1.html), sections 3-4 | Typed links, per-identifier errors, media types, authorization indicators and service descriptions support discovery projections. An advertised operation neither authorizes execution nor proves availability. Exact protocol fixtures are deferred. |
| SRC-006 | [PROV-O](https://www.w3.org/TR/prov-o/), overview of starting-point and expanded terms and sections 3-4 | Entity/activity separation, attribution, derivation and revision support traceability. This is conceptual alignment, not proof of scientific truth or executable ontology conformance. |
| SRC-007 | [Archive data access policy](https://www.eso.org/cms/eso-data-access-policy.html), policy effective 2022-11-07 and access/redistribution paragraphs | One archive distinguishes payload protection, metadata access, exceptions, derivative protection and credit. The draft requires a local policy instead of importing its duration, licence or release trigger universally. The source organization is an evidence publisher, not the owner of this model or every instance. |
| SRC-008 | [Characterisation 1.13](https://www.ivoa.net/documents/REC/DM/CharacterisationDM-20080325.pdf), sections 2-4 | Coverage, support, sampling, resolution, axis accuracy and calibration qualifiers inform product descriptions. The source can characterize simulated data but does not make simulation an actual acquisition; it also separates characterization from provenance and catalogue models. The 45-page PDF was text-accessible; only selected sections were reviewed. |
| SRC-009 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339), timestamp profile | Used only for administrative recording instants with seconds and offset. Scientific time is kept separately. The browser redirected to the RFC information route with document text; direct redirect and response hashing remain unchecked. |

The hierarchy, candidate fields, local operations, retention controls and boundary
decisions are authored design proposals informed by these concepts. They are not
quotations or claims that the sources prescribe this exact model. Every structural
node has source references; node-level references identify conceptual support,
not independent approval of the design.

## Supplement reconciliation

The 2026-10-06 card supplement was read as an untrusted lead and was not edited.
Instrument context, time, products, provenance and quality were checked against
the primary sources above. The proposal does not adopt a universal proprietary
period, investigator-only permission rule, frequent DOI claim or guaranteed
FITS-header content. Scheduling and execution are outside the local record
functions. Catalogue matching remains a qualified assertion, not body creation or
discovery confirmation. Site/community governance belongs to the facility context
and is not expanded here without further sources.

## Registry and legacy reconciliation

The registry purpose separates products and provenance from bodies. Its
standalone-mm value is a record-plane classification. The selected subject kind
is entity: a persistent archive observation record, with separately identified
acquisition events and datasets. Parent WM-SPC-002 is an optional body reference,
not subtype inheritance. No model-specific rows occur in the relation CSV.
No legacy_alias or existing_spec_ref is present, so no legacy successor
reconciliation applies. The registry and supplement remain unchanged.

## Open verification work

Run check_sources.py outside the sandbox, then review its final URLs, digests,
challenge flags and statuses. HTTP 200 alone does not verify claims. Retrieve
ObsCore full text and errata, check source supersession and licence applicability,
and validate the selected archive/instrument profile. All nine source-version
gates remain open; the CSV must not label this self-review as independent review.
