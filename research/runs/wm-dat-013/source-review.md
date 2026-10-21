# Source review for WM-DAT-013

Reviewed on 2026-10-21 by Codex. This is a local source-grounded assessment,
not independent external review. Nine primary sources from four organizations
are admitted. Source IDs resolve to exact URLs in codex.result.json.

Web retrieval returned document text for all nine sources. Review covered the
sections below, not every assertion in every document. Direct HTTP requests
were not attempted: the owner reports sandbox blocking. No response status,
response-body hash, redirect chain or independent current-version check is
claimed. source-http-checks.json records not-run, not a measured network error.
check_sources.py is copied from the completed example with only model ID changed.
The coordinator can run it outside the sandbox. HTTP success alone will not
close claim-support, version, licensing or applicability review.

## Admitted evidence and limitations

- SRC-001: [RDF Data Cube](https://www.w3.org/TR/2014/REC-vocab-data-cube-20140116/),
  Recommendation dated 2014-01-16. Sections 5-8 and 11 support separating
  dimensions, measures and observations. Section 8.4 explicitly excludes
  aggregation operators from this version. Used for grain and boundary design;
  no formula-language conformance follows. Both the generic and dated document
  URLs returned text through web retrieval.
- SRC-002: [DQV](https://www.w3.org/TR/2016/NOTE-vocab-dqv-20161215/),
  Working Group Note dated 2016-12-15. Sections 4.1-4.2 separate metrics and
  measurements and describe expected datatypes. It concerns data quality.
  Applying that distinction to business metrics is an explicit local inference.
  DQV is a Note, not a Recommendation or a universal business-metric standard.
- SRC-003: [PROV-O](https://www.w3.org/TR/prov-o/), Recommendation dated
  2013-04-30. Sections 3.1-3.3 support entity/activity/agent distinctions,
  derivation, attribution and revision references. Local approval, concurrency
  and retention rules are design choices, not requirements imposed by PROV-O.
- SRC-004: [Apache Calcite SQL language reference](https://calcite.apache.org/docs/reference.html).
  Grammar and aggregate/window-function sections were inspected. FILTER,
  DISTINCT, COUNT variants and ordered-set aggregates illustrate why semantic
  stages and exceptional behavior must be explicit. The page describes a
  particular dialect and lists some unimplemented operators. No evaluator was
  run. This is living documentation; its release pin remains unresolved.
- SRC-005: [SKOS Reference](https://www.w3.org/TR/skos-reference/),
  Recommendation dated 2009-08-18. Label/documentation properties and section 10
  mapping relations support qualified concept alignment. A concept mapping
  does not establish equivalent formulas, populations or computed results.
- SRC-006: [SHACL](https://www.w3.org/TR/2017/REC-shacl-20170720/),
  Recommendation dated 2017-07-20. Sections 2-4 distinguish constraint
  declarations, graphs and validation reports. The candidate model is not an
  executable shapes graph. Repository research validation does not demonstrate
  conformance of metric instances or correctness of their calculations.
- SRC-007: [SI Brochure landing page](https://www.bipm.org/en/publications/si-brochure)
  led to the exact English PDF URL retained in the source record. The page
  identifies the ninth edition updated in 2026; the retrieved PDF title reports
  version 4.01, while its download query uses version=7.0. These are recorded
  without treating the query value as the edition number. Sections 2.3.3 and
  5.4, particularly 5.4.7 on unit one, support distinguishing quantity meaning,
  unit and display scale. No currency or accounting rule is inferred.
- SRC-008: [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339.html), July 2002.
  Sections 1 and 5.6 support timestamp representation. The scope excludes
  intervals; therefore time windows, calendars and daylight-saving behavior
  are explicit adopting-profile requirements, not RFC-derived defaults.
- SRC-009: [ODRL Information Model 2.2](https://www.w3.org/TR/odrl-model/),
  Recommendation dated 2018-02-15. Policy, asset, party and rule distinctions
  motivate local policy references. No access-control evaluator, policy
  validity certificate or legal entitlement is supplied by this model.

## Evidence-to-design rule

All bundles, layers, findings, functions and composition links cite sources.
The proposed hierarchy, state names, candidate fields and local operations
are original design inferences. Citations identify the supporting concepts;
they do not imply that an external specification mandates the local hierarchy.
The source set does not settle sector-specific business metric semantics.
Domain profiles, binding versions, license checks and independent verification
remain holds even where document text was accessible.

## Registry and preparation reconciliation

The registry defines the purpose as formula, grain, filters and owner of a
business metric. It has no legacy_alias or existing_spec_ref. No matching card
supplement was found. The relation ledger contains no incoming or outgoing row
for WM-DAT-013. The registry parent WM-DAT-001 is retained as a classification
lead and reconciled to a candidate Dataset reference. A metric definition is
not a dataset subtype. No shared registry correction is made.

All eight neighbor bindings are proposed references, not established contract
edges or runtime requirements. A definition can be authored before a concrete
dataset or evaluator binding exists. Approval for an adopting use still needs
the required semantic fields and applicable dependency pins to be resolved.
The raw registry provenance does not establish provider participation in this
run: Claude and Grok were skipped and no result from either was admitted.
