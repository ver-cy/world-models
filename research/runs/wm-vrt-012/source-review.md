# Source review - WM-VRT-012

Reviewed 2026-10-07 through the web retrieval service. Seven admitted primary
sources represent six organizations. Accessed-at means web-service access,
not a measured direct HTTP response or proof of a current normative release.
No direct HTTP request was attempted under the owner-reported sandbox block.
The coordinator checker is the WM-POL-017 script with only the model ID changed.

| Source | Evidence inspected | Admitted use and limits |
| --- | --- | --- |
| SRC-001 | [ASAM overview](https://www.asam.net/standards/detail/openscenario-xml/), dynamic content and XML/DSL comparison | Parameters, actors, external road context and portability limits. Landing page lists XML 1.4.0 released 2026-05-19. No full 1.4.0 schema review or DSL conversion claim. |
| SRC-002 | [Pinned XML 1.3.0 section 8.4](https://publications.pages.asam.net/standards/ASAM_OpenSCENARIO/ASAM_OpenSCENARIO_XML/v1.3.0/08_runtime_scenario/08_04_storyboard_element_execution.html), readable section | Trigger, priority, repeat and stop semantics differ by element. A historical domain example; these states are not imposed on all scenarios and are not described as 1.4.0 rules. |
| SRC-003 | [SED-ML overview](https://sed-ml.org/), introduction and main object descriptions | Separates model references, changes, settings, tasks and output plans. Page advertises L1V5 while diagram labels include L1V3. Only conceptual claims admitted; no specific-version executable conformance. |
| SRC-004 | [NASA standard landing page](https://standards.nasa.gov/standard/nasa/nasa-std-7009), scope and document metadata | Intended-use credibility and project-defined acceptance. Full normative standard not reviewed. Page metadata mixes a 2024 document date with older change/review dates; no latest consolidated-version assurance. |
| SRC-005 | [FMI 3.0.2](https://fmi-standard.org/docs/3.0.2/), sections 1.2 and 4 | Model interface and external importer responsibilities inform dependency questions. A capability flag or exchange format does not establish behavioral equivalence. No implementation certification. |
| SRC-006 | [PROV-O](https://www.w3.org/TR/prov-o/), sections 3.1 and 3.3 and derivation/revision definitions | Traceable entities, activities, agents and revisions. Proposed governance rules go beyond this vocabulary; attribution is not permission or truth. |
| SRC-007 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339.html), section 5.6 | Wall-clock timestamp syntax only. Relative simulation time is a separate authored profile requirement. |

All seven admitted pages returned readable text through the web service, but
review was limited to the named sections and claims. Full release packages,
implementation fixtures, licensing and domain applicability remain unverified.
An older ASAM 1.2 user guide retrieval failed with a content-size limit; it is
not an admitted source. Search leads concerning other exercise profiles were
not admitted. No claims of HTTP 200 or full-document review are made.

## Design provenance

The hierarchy, questions, candidate fields, functions and service policies are
authored design proposals grounded conceptually in these sources. Citations do
not imply that a source prescribes the field set, hierarchy or governance rules.
Candidate object groups are not executable nested schemas. Privacy, retention,
participant safety and dangerous-subject restrictions are proposed local policy
requirements pending qualified profile review, not legal conclusions.

## Supplement reconciliation

Read `card-supplements/wm-vrt-012-simulation-scenario.json`, dated 2026-10-06,
unreviewed and explicitly based on no new source reading. Left it unchanged.

- Definition/run/result separation retained with SRC-003, SRC-005 and SRC-006.
- Actors, setup and events retained as domain-qualified concepts with SRC-001
  and SRC-002. Actorless mathematical experiments remain allowed.
- Portability qualified with SRC-001 and SRC-005; neutral syntax is insufficient.
- Expected outcomes retained as optional hypotheses or criterion references;
  exploratory scenarios do not require an invented pass/fail oracle.
- Seed capture retained as a proposed reproducibility control; dependency pins,
  runtime behavior and tolerances still need evidence.
- The no-properties claim is rejected: form, horizon, parameters and constraints
  are direct informational properties. Physical quantities belong to setup.
- Automatic run permission is rejected. All proposed functions are local record
  operations; execution authority belongs to an external custodian.
- No HLA conformance or mandatory OpenDRIVE dependency is admitted without a
  qualified profile and additional source verification.
- No universal open-ended-game versus bounded-scenario distinction is asserted.

## Boundary and relationship reconciliation

The registry has no legacy alias and no existing specification reference.
No relationship-ledger row mentions this model. The registry parent WM-VRT-003
is preserved as a candidate reference, not automatically promoted to inheritance.
The entity classification denotes one persistent informational definition;
it does not mean a run event, a whole library or a solver implementation.

## Remaining gate

Independent review, full source/version verification, qualified domain and
rights profiles, executable schemas and tested interoperability remain holds.
HTTP success alone cannot close any substantive claim or applicability gate.
