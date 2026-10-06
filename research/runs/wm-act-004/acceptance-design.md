# Proposed acceptance cases

These are semantic review scenarios, not executed runtime fixtures. Executable
instance conformance remains a hold.

1. Two providers use the same label: retain distinct master IDs unless an
   evidenced equivalence mapping is approved.
2. A service definition has no offer or request: allow a draft with explicit
   unknowns; do not fabricate a transaction.
3. One service uses two workflows and several providers: qualify bindings and
   accountability; do not invent one-to-one delivery cardinality.
4. The provider changes: require a continuity decision, effective interval and
   revision; never replace historical party references silently.
5. An old contract cites a retired revision: preserve the reference and external
   obligations. Retirement is not cancellation or case closure.
6. An endpoint responds but no outcome evidence exists: do not infer success.
7. An SLO result is missing or stale: expose uncertainty; do not compute a pass,
   breach or credit in this model.
8. Public-service export lacks competent authority evidence: flag profile
   nonconformance; do not impose that field on every generic service.
9. A public description contains restricted dependency metadata: omit or redact
   it under the adopted access policy, including reference-existence leakage.
10. A retention decision disposes of personal payloads: keep only lawful minimal
    continuity metadata; no blanket immutable personal-data archive.
