# WM-OBJ-015 source review

Review date: 2026-10-07. Codex performed source-grounded research using the web
service. This is not independent review. Accessed-at values record this research
session, not direct HTTP verification or the date a standard became effective.

The hierarchy, question wording, local fields and operations are proposed design
choices. Sources motivate their concepts; none endorses this hierarchy or proves
its completeness. No source bodies were copied into the package.

| Source | Access and selected support | Limit and gate |
| --- | --- | --- |
| SRC-001 | [EPCIS](https://ref.gs1.org/standards/epcis/2.0.1/) was available as a 229-page parsed PDF. Selected section 7.4.2 distinguishes instance and class identifiers, quantity, time, location and asserted condition. Section 7.4.1.2 describes error declarations. | URL uses 2.0.1 while retrieved text labels Release 2.0, June 2022. No full-document or implementation-conformance review. Reconcile the version and pinned bytes before binding. |
| SRC-002 | [Global Traceability Standard](https://www.gs1.org/standards/gs1-global-traceability-standard/current-standard) official indexed excerpts distinguish product, lot and serial granularity. | Full page retrieval returned 403 in the web service. Exact release, full text and current applicability remain unverified. This is supplementary identity evidence, not sole support for a structural node. |
| SRC-003 | [UNECE recommendations](https://unece.org/code-list-recommendations) official indexed text describes Recommendation 20 measurement codes. | Full page and attempted historical PDF retrieval failed in the web service. No code table, current revision or conversion factor was admitted. Numeric conversion remains an implementation hold. |
| SRC-004 | [WHO LQSI activity](https://extranet.who.int/lqsi/node/136), tool 1.0, was read in its What and How sections. It links supply specifications and receipt criteria to critical stock thresholds and use. | Laboratory example only. The page contains application warnings, but the relevant text is readable. No universal ordering formula, stock level or FIFO/FEFO mandate is inferred. |
| SRC-005 | [OSHA SDS brief](https://www.osha.gov/sites/default/files/publications/OSHA3514.pdf) was available as a seven-page parsed PDF. Selected headings and text support identification, hazard, storage, physical-property and revision references. It distinguishes disposal information from the agency's enforcement scope. | The brief discusses the 2012 HCS. Current law and local applicability were not verified. No hazardous handling procedure or product-specific safety conclusion is admitted. |
| SRC-006 | [EPA waste overview](https://www.epa.gov/hw/learn-basics-hazardous-waste) was readable, including identification and generator responsibility. It reports an August 27, 2026 update. | US overview only, not an adjudication of waste classification, transport permission or disposal eligibility for any actual item. |
| SRC-007 | [PROV-O](https://www.w3.org/TR/prov-o/) sections 3.1 and 3.2 were reviewed for attribution, activity, derivation and revision concepts. | Recommendation dated April 30, 2013. A provenance relationship does not prove the represented claim, authority or physical outcome. No RDF mapping was implemented. |

Five sources provided readable document text; two were limited to official
indexed excerpts. Browser parsing or an indexed excerpt does not establish a
direct HTTP status, authoritative current revision or qualified legal review.
The direct source check was not attempted because the owner reports sandbox
HTTP restrictions. `check_sources.py` is the WM-POL-017 checker with only the
model identifier changed, prepared for the coordinator. `source-http-checks.json`
records zero attempts and zero measured responses. Do not interpret its zero
HTTP-200 count as seven failures or as successful verification.

## Boundary and supplement reconciliation

The frozen registry has no legacy alias, existing specification reference,
parent, containment or alignment entries. The relationship ledger has no
incoming or outgoing WM-OBJ-015 rows. Candidate links to product type, spare
part and inventory position were checked against their registry names; they
are proposals requiring pinned bindings, not ratified ledger relationships.
No legacy specification applies to this record.

The unreviewed supplement dated 2026-10-06 was read as a lead and not edited.
Its quantity-only identity claim is rejected: traceability can include serial
identity. Its rigid split from spare parts and raw materials is replaced with
an explicit use-role boundary, a local design decision rather than an external
taxonomy claim. Catalogue, lot and position identities remain separately owned.
Stock, consumption and reorder topics are retained with qualified evidence and
external master references. Hazard and disposal topics stay at policy level.
Its references to classification systems were not admitted as verified
alignments because their actual versions and terms were not reviewed. Food and
medicine domain rules remain out of scope; shared traceability does not create
clinical authority. No emergency exception authorizes use of expired supplies.

## Source-to-design mapping

- Identity and recognition: SRC-001, SRC-002 and SRC-007 motivate separate
  identifiers and attributed observations.
- Properties and suitability: SRC-001, SRC-003, SRC-004, SRC-005 and SRC-007
  motivate quantity bases, specification links and evidenced applicability.
- Condition and usability: SRC-001, SRC-002, SRC-004 and SRC-005 motivate
  receipt/condition and temporal questions, without asserting safe use.
- Custody and availability: SRC-001, SRC-004 and SRC-007 motivate external
  position, observation and responsibility references.
- Use and continuity: SRC-001, SRC-003, SRC-004 and SRC-007 motivate distinct
  use evidence, unit bases and locally proposed replenishment needs.
- Safety and end of use: SRC-002, SRC-005, SRC-006 and SRC-007 motivate scoped
  restriction and disposition evidence. Recall matching questions are proposed
  from traceability concepts; no recall execution protocol is claimed.

All original local service rules and proposed operations require adopting
Dimension policy. Source grounding is not authority to mutate external systems.
