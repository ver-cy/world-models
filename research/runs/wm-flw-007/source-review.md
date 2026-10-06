# WM-FLW-007 source review

Reviewed 2026-10-06 by Codex. Selected official web content was retrieved using
the web research tool. This is claim-level reading, not an independent review,
full normative-standard inspection, immutable version verification, or direct
HTTP status measurement. No source body has been represented as downloaded by
the local checker.

| Source | Reading and admitted support | Limits |
|---|---|---|
| SRC-001 | [GTFS Schedule Reference](https://gtfs.org/documentation/schedule/reference/): definitions, source identity, agency/stops/routes/trips, stop times, calendars, frequencies and release information. Page states revised April 27, 2026. | Rolling document; feature profile and immutable revision remain unpinned. Candidate model questions and operations are authored design, not quoted GTFS requirements. |
| SRC-002 | [GTFS Realtime Reference](https://gtfs.org/documentation/realtime/reference/): FeedHeader/FeedEntity, TripUpdate, schedule relationships and no-data semantics. | Empty feed or missing prediction is not measured on-time operation. Experimental extensions are not promoted to required features. |
| SRC-003 | [Transmodel FAQ](https://transmodel-cen.eu/index.php/faq-transmodel/): conceptual domains, distinct lines/routes/patterns and derived exchange standards. | Official explanatory page only. Normative EN 12896 parts, NeTEx and SIRI editions and implementation conformance were not verified. |
| SRC-004 | [Demand responsive services](https://gtfs.org/documentation/schedule/examples/flex/): zones, location groups, booking notice and pickup windows. | Illustrative service data is not a complete contract, reservation or current service guarantee. |
| SRC-005 | [Fares introduction](https://gtfs.org/resources/gtfs-schedule-feature-guides/fares/intro/): products/media/categories, networks, areas, timeframes and transfers. | No example prices or concession rules admitted as current. No fare calculation or payment implementation claimed. |
| SRC-006 | [Accessibility features](https://gtfs.org/getting-started/features/accessibility/): stop boarding, vehicle accommodation and spoken names. | Local end-to-end accessibility depends on dated pathway, vehicle and disruption evidence; this is not certification. |
| SRC-007 | [NTD Glossary](https://www.transit.dot.gov/ntd/national-transit-database-ntd-glossary): unlinked passenger trips, passenger distance and service metrics. | Selected US definitions only; reporting year, sampling rules and local statistical obligations remain to be pinned. |
| SRC-008 | [Effective anonymisation](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/data-sharing/anonymisation/how-do-we-ensure-anonymisation-is-effective/): singling out, linkability, inference and contextual assessment. | Selected UK guidance; no universal legal conclusion or numerical disclosure threshold. |
| SRC-009 | [PROV-O](https://www.w3.org/TR/prov-o/): entity/activity/agent and derivation/attribution/revision terms. | Conceptual alignment; provenance is not a correctness, ownership or authorization test. |
| SRC-010 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339.html): section 5.6 syntax. | Applies to instants; calendar dates and service-day offsets need separate semantics. |

All ten admitted URLs yielded text through the web research tool, with selected
sections inspected. No direct HTTP request was attempted because the owner
reported those requests blocked in this sandbox. Accordingly, all direct HTTP
statuses are unmeasured; zero measured HTTP 200 responses does not mean ten
failed sources. The source-http-checks.json file explicitly records this state.
The check_sources.py implementation matches the WM-POL-017 checker with only
the model identifier changed, so the coordinator can execute it outside the
sandbox. Even HTTP 200 would not close claim, version, licensing or applicability
review by itself.

The initial combined web request was slow; targeted official retrievals supplied
the admitted evidence. An unavailable in-app browser was not used as evidence.
No external research provider was called. Source organizations are attribution,
not assigned owners of this model; stewardship uses generic accountable roles.
