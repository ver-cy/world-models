# Source review for WM-OBJ-012

Reviewed 2026-10-07 by Codex. Primary-source browser content and selected indexed excerpts were used. No direct HTTP requests were attempted because the owner reports that the sandbox blocks them. HTTP statuses and response hashes are unmeasured, not verified failures or successes. Run check_sources.py outside the sandbox to measure them; HTTP success alone does not discharge substantive verification.

The proposed hierarchy, questions, fields, local operations and governance rules are original model design informed by these sources. They are not asserted to be clauses of the cited standards. This is not an implementation of any exchange specification. Source organizations are evidence publishers, not owners of this model.

| ID | Primary source and reviewed locator | Admitted support and limitation |
| --- | --- | --- |
| SRC-001 | [GS1 EPCIS 2.0](https://ref.gs1.org/standards/epcis/2.0.0/), June 2022, sections 7.4.5 and 7.4.6, printed pages 95-99 | Browser PDF text available. Persistent association differs from temporary logistics aggregation; action and partial-observation semantics inform local membership assertions. Inputs consumed in transformation are not automatically installed children. No complete event mapping validated. |
| SRC-002 | [Configuration Management](https://www.nasa.gov/reference/6-5-configuration-management/), sections 6.5.1.2.2-6.5.1.2.4 | Browser HTML available. Identification, baseline/change control, authority and configuration status accounting support the distinction between recorded configuration, intended design and disposition. Agency-specific baselines are not imposed on all products. Online page revision remains unpinned. |
| SRC-003 | [PROV-O](https://www.w3.org/TR/prov-o/), Recommendation 30 April 2013, entity/activity/agent and wasRevisionOf | Browser HTML available. Attribution and revision lineage are useful evidence alignments; they do not certify factual truth or authorization. No ontology conformance tested. |
| SRC-004 | [Semantic Sensor Network Ontology](https://www.w3.org/TR/vocab-ssn/), Recommendation 19 October 2017, SOSA Observation, observedProperty, phenomenonTime, resultTime | Browser HTML available. Observations distinguish feature, property, procedure, result and time of applicability. Local measurement profile adds explicit units, uncertainty and configuration context; no mandatory universal measurement set inferred. |
| SRC-005 | [Hardware Components use case](https://www.cyclonedx.org/use-cases/hardware-components/), unversioned page with 1.7 examples | Browser HTML available. Illustrates quantity, position, serial, lot and engineering/manufacturing BOM links. These are illustrative properties and do not establish a complete as-built model or unit installation proof. |
| SRC-006 | [GS1 EPC Tag Data Standard 2.2](https://ref.gs1.org/standards/tds/2.2.0/), February 2025, section 4, printed pages 29-31 | Browser PDF text available. Category and instance identifiers differ; tag control information is not object identity. Local namespace and continuity controls are proposed design. No requirement that every component have a serial is inferred. |
| SRC-007 | [CycloneDX 1.7 JSON Reference](https://cyclonedx.org/docs/1.7/json/), device, firmware, components definitions | Selected official indexed excerpts reviewed. Device and firmware are distinguishable components; nested component assembly differs from dependency structure. Full browser retrieval failed with content-size limit over 4 MB. No claim of complete schema reading or latest-version verification. |

The initial 1.6 JSON-reference retrieval and GTIN landing-page retrieval also failed; neither is admitted as a source. The 1.7 indexed excerpt is admitted only for its narrow visible claims. All seven admitted sources require coordinator HTTP checks and substantive version/applicability review. Six admitted documents were accessible in browser text; that is not seven measured HTTP successes.

## Supplement reconciliation

The unreviewed card-supplements/wm-obj-012-assembly-instance-as-built-bom.json was read as a lead and was not edited. Its unit/design split, component serial-or-lot idea, software binding, deviation references and subsequent replacement concerns are independently supported at a conceptual level by the sources above. The following claims were qualified or not admitted:

- A unit's serial plus part and design revision is not the universal identity key. Namespace and assigning authority matter; changing design revision does not necessarily create a different unit.
- An installation structure is checked for cycles and occurrence conflicts. A tree display does not justify merging repeated part types or ignoring temporal parent conflicts.
- Components need not all be individually serialized; lot quantities, consumed materials and unknown granularity need explicit treatment.
- Preserve an original as-built snapshot while appending as-maintained assertions. Do not overwrite the baseline after a replacement.
- The supplement's EXTEND link to WM-OBJ-001 does not replace the actual registry COMPOSE candidate. Physical item masters remain external, and local occurrence edges express composition.
- Universal required mass, dimensions, counters, nameplates and sector obligations are not adopted. Observation and capability applicability are profile decisions.
- ISO 10303, IEC 81346 and ISO 9001 mentions were not admitted as evidence or conformance claims because their specific relevant normative content was not verified in this run.

## Boundary and assurance

The registry has no legacy alias or legacy specification reference for WM-OBJ-012. The root is an entity with persistent unit identity. Its configuration snapshot is a record about that entity, and the registry standalone-mm value describes the registry plane, not the schema entry kind. The sole registered relation is candidate COMPOSE to WM-OBJ-001. The additional engineering-BOM and asset-lifecycle links are proposed references, not registry amendments or runtime dependencies.

Open gates: independent external review, current source/version and licensing review, adopting sector/profile authority and retention review, executable instance schemas and pinned neighbor/exchange bindings. The model is a reviewable draft only.
