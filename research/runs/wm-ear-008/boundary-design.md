# WM-EAR-008 frozen boundary design

Exactly queue sequence 381, Biodiversity Occurrence, registry vr.wm-ear-008.
The branch pointer was read directly from .git/HEAD and names the requested
branch. No Git command was run. A clean-tree check is superseded by the owner's
parallel-work override; shared state is neither asserted clean nor changed.

The registry has no legacy_alias, existing_spec_ref or declared relation edges.
No former-stream dossier was found for this model. There is no legacy
specification to reconcile. Proposed optional neighbor bindings use names and
IDs checked against the current registry; they do not ratify new shared edges.

The subject kind is event: evidence describes a time-bounded occurrence,
including a profile-qualified reported non-detection. An occurrence identifier
is distinct from a publisher row, an aggregate search key or a record revision.
Record lifecycle does not imply that revising an assertion changes a past event.
This distinction reconciles current term-guide semantics with the marine
profile's record-oriented wording. Neither source is silently declared equivalent.

Taxon, persistent organism, sample, survey, dataset, population and conservation
assessment masters remain outside this model. Occurrence-specific local evidence,
determinations and context are retained through references. A sampling event can
have no occurrence and a single event can yield multiple occurrence assertions.
No master specimen or living organism is required for every occurrence.

## Supplement reconciliation

The 2026-10-06 supplement at
card-supplements/wm-ear-008-biodiversity-occurrence.json was read as an untrusted
lead and was not edited. Its identity, determination, evidence, sampling and
sensitivity topics were checked against the primary documents in source-review.md.

- Accept qualified taxon, population and conservation-assessment boundaries.
- Accept source-preserving determination history and the prohibition on inferring
  absence from missing records without survey context.
- Qualify identification: an imported assertion may remain unresolved rather
  than manufacture a accepted species-level match.
- Reject mandatory exact coordinates, time zone, abundance and elevation/depth
  for every occurrence. Preserve unknown, partial and withheld states; profile
  requirements control export admission.
- Qualify compound collection identifiers: retain issuer and mapping evidence;
  do not assume every catalogue number uniquely identifies an occurrence event.
- Qualify sequence-derived evidence: keep basis categories and molecular
  derivation separate; no invented universal DNA basis code.
- Retain disclosure and collection-authority concerns at policy level. Do not
  claim that a cited protocol universally governs every digital occurrence.
- Defer ABCD mapping and jurisdiction-specific legal/benefit-sharing review;
  no supporting conformance evidence was researched for them.

All field groups and functions are candidates. There is no executable instance
schema, accepted numerical detection threshold, sampling controller, population
estimator or runtime conformance implementation in this research package.
