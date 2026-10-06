# Source review for WM-OBJ-021

Research date: 2026-10-07. Codex selected and assessed the evidence below.
This is not an independent source audit. The hierarchy, candidate fields,
functions and governance policies are proposed design decisions informed by
these sources; they are not structures prescribed by the cited documents.

Direct HTTP checks were not attempted because the owner reports that the
sandbox blocks them. HTTP status, response digest and current accessibility
remain unmeasured. Browser retrieval and indexed excerpts are separate forms
of evidence and do not close the direct HTTP or version-verification gate.
The coordinator can run check_sources.py outside this sandbox. A successful
HTTP response alone would not verify claim support, adoption or conformance.

| Source | Evidence available and selected scope | Admission and limitations |
| --- | --- | --- |
| SRC-001 | [GS1 logistics-unit explanation](https://support.gs1.org/support/solutions/articles/43000734289-what-is-a-logistics-unit-and-how-is-it-identified-) was opened as full HTML text. Modified 2024-08-22. Definition and SSCC recognition reviewed. | Admitted for unit identity and recognition. This short explanation does not establish allocation, retirement or reuse rules. |
| SRC-002 | [GS1 returnable-asset explanation](https://support.gs1.org/support/solutions/articles/43000734292-what-is-the-main-use-of-global-returnable-asset-identifier-grai-in-gs1-transport-logistics-) was opened as full HTML text. Modified 2024-08-24. | Admitted for separation of reusable equipment from the load. No rental or maintenance lifecycle is imported. |
| SRC-003 | [BIC identification number](https://www.bic-code.org/identification-number/) was opened as full HTML text. No publication date was established. | Admitted for container number components and check-digit purpose. The full ISO standard was not read; a number does not establish current ownership, possession or cargo contents. |
| SRC-004 | [EPCIS document](https://ref.gs1.org/standards/epcis/2.0.1/) was returned as a 229-page PDF. Selected sections 7.3, 7.4.1, 7.4.3 and 8 were inspected through extracted text, especially aggregation actions, partial observations and event/record time. | Admitted as conceptual event alignment. The URL says 2.0.1 while the retrieved document identifies itself as Release 2.0, ratified June 2022. Pinning and correction status need verification. No complete standard conformance review was performed. |
| SRC-005 | [UNECE CTU overview](https://unece.org/transport/intermodal-transport/imoilounece-code-practice-packing-cargo-transport-units-ctu-code) appeared as an official indexed excerpt describing the 2014 endorsement, non-mandatory scope and packing concerns. Full browser open failed. | Admitted only for those limited scope and policy statements. Detailed securing or dangerous-cargo procedures are not imported. |
| SRC-006 | [CTU Chapter 2 definitions](https://wiki.unece.org/spaces/TransportSustainableCTUCode/pages/23101840/Chapter%2B2.%2BDefinitions) appeared as an official indexed excerpt with 2014-05-19 metadata. CTU, package, packaging, packer and operator definitions were visible. Full open failed. | Admitted only for boundary distinctions. Broader CTU vehicle coverage is not used to absorb equipment masters into this load model. |
| SRC-007 | [MSC.1/Circ.1475](https://wwwcdn.imo.org/localresources/en/OurWork/Safety/Documents/MSC.1%20Circ.1475.pdf) was opened as a nine-page PDF. Dated 2014-06-09. Selected annex sections 2-5 reviewed. | Admitted for mass distinctions, qualified applicability and evidence responsibility. This historical guidance is not a current-law certification, a rule for every pallet, or a release authorization. |
| SRC-008 | [PROV-O](https://www.w3.org/TR/prov-o/) was opened as full HTML text. Selected sections 3.1-3.3 reviewed. Recommendation dated 2013-04-30. | Admitted for attribution, activities, entities and derivation. Local correction, permission and retention rules are design proposals; provenance alone proves neither truth nor authority. |

Six admitted sources returned full document text to the browser tool, although
review was limited to the stated sections. Two were available only as official
indexed excerpts. No source is represented as independently verified.

An official [CTU 2025 revision working-document listing published under a
2026 path](https://unece.org/transport/documents/2026/07/working-documents/imoilounece-code-practice-packing-cargo-transport)
was found in search. Full retrieval failed. This is a deferred version lead,
not evidence that a revision is adopted or in force. Its text is not admitted
as a ninth source. Verify revision status before operational adoption.

The GS1 Logistic Label Guideline 1.3 was also a search lead; its full browser
open returned 403. It is not admitted as a source and no detailed label or
identifier-reuse requirements are drawn from it.

# Registry and supplement reconciliation

The registry row has no legacy_alias and no existing_spec_ref. No legacy
successor specification is applicable. The registry standalone-mm value
classifies the record plane; the selected subject kind is entity.

The unreviewed 2026-10-06 card supplement was read as a lead and left unchanged.
Its load/equipment distinction is supported by SRC-001, SRC-002 and SRC-003.
Its nesting lead is supported by SRC-004, with partial observations and
quantity-only content handled explicitly. The blanket claim that every unit
has a shorter life than its goods is rejected: no such duration constraint is
required by the admitted evidence. Proposed handover rules retain unilateral
reports as unconfirmed evidence instead of prohibiting their recording.
SI units in the supplement are not made mandatory for every interface;
quantities require explicit units and qualified mappings. Current identifier
reuse rules need a verified scheme profile and are not guessed from the lead.
The supplement's implicit conflation of container number and current load
identity is resolved by separate asset and load-episode bindings.

The incoming shipment CONTAINS relation remains commercial grouping. The
outgoing item CONTAINS relation becomes a typed physical membership edge,
without copying item lifecycle ownership. The packaging parent is qualified
as alignment, with the relationship decision visible in adjudication.

# Review status

Independent provider review, live source/version verification, adoption-profile
review and executable conformance remain open. A valid research schema is not
an executable unit-instance schema, operational authorization or safety proof.
