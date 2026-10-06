# Separate local no-tools adversarial audit

- Model: WM-DAT-003, sequence 242
- Auditor: Codex local self-audit, not an independent provider
- Input: frozen complete result, comparison, boundary and evidence already in context, packaged in `audit-evidence-pack.json`
- Frozen result SHA-256: e18d2b1a287197083e8f95b59fdd27b8409e2521e2f7ddfe75f34dadd76e724b
- Frozen pack SHA-256: b283808ffde42bba6f65eda5a42d5433ec469ce0a8ec5667a48c85c049dae41a
- Method: separate semantic assessment after the recorded freeze, with no tools, browsing, commands, file reads or new facts during assessment. Subsequent tools only serialize and validate this disposition.
- Outcome: accepted as a noncanonical reviewable draft; zero critical conflicts; confidence medium

All 12 findings, 48 questions, candidate elements, 12 artifacts, six functions, five composition proposals and eight service sections were assessed against the frozen boundary and evidence limits.

The strongest root challenge is whether a product across editions is a series or an aggregate. It remains one governed product identity: edition and rendition records do not automatically turn it into a map series, service or source dataset. The identity finding permits optional series and sheet aliases. The intent finding records classification and qualified use authority instead of treating a familiar appearance as evidence of approval. The empty frozen relation ledger imposes no inherited runtime ownership; proposed bindings remain candidates.

The frame finding distinguishes explicit spatial-reference non-applicability from an unknown CRS. It cannot authorize overlay or measurement where the context is missing. The scale finding correctly separates print scale, tile matrix identifiers, resolution, display conditions and positional accuracy. Inset, wraparound and coverage-gap questions expose edge cases but do not implement the required geometric checks.

The selection finding preserves ordered portrayal and missing-layer states without editing source data. The style finding treats a changed portrayal as potentially different even when source revisions are unchanged. EO/map overlap is qualified rather than categorically rejected. Declared use and portrayal determine the boundary; file format alone does not.

The lineage finding keeps content time, generation, issue and observation distinct. A newly rendered output can therefore retain stale source content. The quality finding attaches claims to exact output revisions and methods, and refuses to infer fitness from scale, precision, digest or protocol success. Recorded quality assessments remain supplied evidence, not executed measurements or certification.

The delivery finding makes locators and observed availability separate from product identity and currency. Mutable responses have explicit snapshot or unrepeatable-state declarations. The rights finding distinguishes source rights, product rights and scoped access. It does not grant public access from catalogue visibility or reveal sensitive coordinates in policy records.

Release and retirement findings preserve corrections, conflicting assertions and retained identity without performing external publication or deletion. Immutable issued content means preserving revision identity and controlled references, not keeping protected payloads forever. Dimension policy determines lawful retention and minimal tombstones; external copy deletion cannot be inferred from a local record.

The six proposed functions are local record operations with authority, evidence and concurrency preconditions and explicit unresolved/refusal outcomes. They do not render, publish, route, certify or enforce external rights. The spatial mixin proposal is conditional and needs an adopted version; optional references do not imply tested integration.

The main implementation gap is substantive: candidate object and collection fields are not closed nested instance schemas. State codes, metadata details, spatial algorithms, interoperability mappings and acceptance fixtures remain unimplemented. This is a disclosed hold, not a contradiction in a research draft.

The evidence base contains official overviews and selected document sections. OGC listing pages do not substitute for unavailable full normative clauses. The spatial best-practices note is explicitly a draft. National map examples do not establish universal scale or update policy. Browser content access cannot become a measured HTTP status or proof that a version is latest. The coordinator checker has not been run; zero attempts and zero measured successes are not source failures.

Neither waived provider supplied an admitted result. This local self-audit cannot be described as provider agreement or independent external review. No new facts, findings or functions are added by the plan. Fourteen dispositions, five explicit holds and four deferred research items preserve the remaining uncertainty.
