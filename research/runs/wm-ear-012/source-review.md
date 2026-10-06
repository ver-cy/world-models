# Source review for WM-EAR-012

Reviewed 2026-10-06 by Codex. Selected primary-source sections were inspected
through the web research tool. This is claim support review by the sole active
provider, not independent verification. Direct HTTP requests were not attempted
because the owner reports that they are blocked in this sandbox. No response
status, body hash or successful HTTP count was measured. The zero count in the
HTTP manifest means zero measured successes, not six failed requests.

## Admitted sources

- SRC-001: [INSPIRE EF technical guidance](https://inspire-mif.github.io/technical-guidelines/data/ef/dataspecification_ef.html).
  Header identifies version 3.2.0 and 2024-01-31, while introductory wording
  retains 3.0. Sections 2.2, 2.4 and 5.3.2 were reviewed. They distinguish
  monitoring facilities, programmes, networks and activities and permit mobile
  facilities. This supports a profile-qualified facility boundary. The mapping
  of a registry station to that broader concept is our design decision. Access
  control is explicitly outside this guidance's scope; proposed local access
  rules are not attributed to it. Exact conformance and edition reconciliation
  remain open.
- SRC-002: [SensorThings Sensing 1.1](https://docs.ogc.org/is/18-088/18-088.html).
  Header gives 18-088 and publication date 2021-08-04. Selected sections 8.1 and
  8.2 distinguish service-local identifiers, Thing, Location, HistoricalLocation,
  Datastream, Sensor, ObservedProperty, Observation and FeatureOfInterest. Quality,
  phenomenon time and result time belong to observations. Proposed station
  bindings preserve those distinctions. A station-to-Thing mapping requires an
  adoption decision, especially when one platform hosts several facilities. API
  implementation, security behavior and conformance tests were not verified.
- SRC-003: [SSN ontology](https://www.w3.org/TR/vocab-ssn/).
  The accessible recommendation includes a December 2017 editorial status note.
  Sections 4.9 and 5.1 distinguish platform, system, deployment and capabilities
  under conditions. This supports station deployment and capability evidence
  without absorbing instrument masters. The rolling URL, later versions and
  ontology compatibility require a pin before implementation.
- SRC-004: [WIGOS station identifier FAQ](https://community.wmo.int/site/knowledge-hub/programmes-and-initiatives/wmo-integrated-global-observing-system-wigos/implementation-of-wmo-integrated-global-observing-system-wigos/frequently-asked-questions-faqs-wigos-station-identifier-wsi).
  FAQ version 1.0. Questions 4-11 and 15 support issuer authority and qualified
  identity continuity. A closed facility reopening at the same site and a
  relocation of a fixed facility have different guidance; no automatic universal
  reuse or replacement rule was adopted. Multiple identifiers require a primary
  designation. This FAQ is guidance, not a substitute for the current normative
  WIGOS manual or a national allocation scheme.
- SRC-005: [USGS continuous water-quality monitoring report page](https://www.usgs.gov/publications/guidelines-and-standard-procedures-continuous-water-quality-monitors-station-operation).
  Official abstract and metadata, dated 2006-04-28, were accessible. They support
  separate site selection, service/calibration, data correction and record review
  concerns. The report landing-page retrieval through pubs.usgs.gov failed in the
  research tool. Full manual, operational details and current applicability were
  not reviewed. No numeric threshold, calibration procedure or universal interval
  was admitted.
- SRC-006: [PROV-O](https://www.w3.org/TR/prov-o/).
  Recommendation dated 2013-04-30; selected entity, activity, attribution and
  qualified revision/derivation material was reviewed. It supports evidence
  links and change provenance. A revision link does not establish truth or
  approval. Retention, disposal and authority rules are proposed local governance
  requirements rather than claims about this ontology.

## Input reconciliation

The registry and queue identify sequence 297, WM-EAR-012, Environmental Monitoring
Station. The registry has no legacy_alias or existing_spec_ref, so no legacy
successor reconciliation is applicable. No matching relationship-ledger row was
found. The registry parent WM-OBJ-023 names Meter / Measuring Instrument. A station
hosting a measuring device does not establish subtype inheritance; the draft
qualifies that parent as alignment and references the instrument master.

The 2026-10-06 card supplement was read as an untrusted lead. Its fixed-only and
non-temporary definition was not admitted as universal. Persistent identity can
coexist with a mobile or temporary facility profile. Its identity by coordinates
is qualified: a position is evidence, not an identifier. Its observation collection,
calibration and metadata-history leads are supported by the admitted sources.
Indefinite preservation of all historical payloads is replaced by policy-qualified
retention. Site appearance, continuous operation and a particular enclosure are
not required recognition criteria. The supplement was not edited or admitted as
an independent evidence source.

## Interpretation limits

The Bundle/Layer/Finding structure, question set, candidate fields, local functions
and governance rules are original research design inferred from the cited
distinctions and the repository contract. They are not a transcription of any
standard and do not assert normative field requirements. Candidate data groups
are optional at research level; an adopter must define required fields and nested
schemas. Domain profiles, current source editions, licensing, scientific fitness,
access rules and executable interoperability remain held. The six admitted
sources represent five organizations; no external provider review exists.
