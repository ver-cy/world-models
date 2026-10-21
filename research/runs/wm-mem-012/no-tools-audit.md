# Separate local no-tools adversarial audit

- Model: WM-MEM-012, sequence 209
- Auditor: Codex, local self-audit; not an independent provider
- Input: audit-evidence-pack.json and audit-freeze.json
- Frozen result SHA-256: 74eddcea56ba03cc09ba6a362125623e5916360c9a55e861f4c895088909bc8a
- Frozen pack SHA-256: ac492fbf8e8a1745b13c119ba9f979a405132eddfe611455e42c9b40114a5510
- Method: separate semantic assessment after the freeze, using the authored evidence already in context; no browsing, commands, file reads, delegation or other tools during assessment. Serialization and deterministic checks occur afterward.
- Outcome: accepted as a noncanonical reviewable draft; zero critical conflicts

The assessment covered all 12 findings, 48 questions, six functions, eight
candidate composition links and eight service sections. It added no facts.

The strongest boundary challenge is the registry parent Memory Store. A package
can contain member representations without being a live store. The draft owns
the aggregate, declared membership and local evidence; it explicitly leaves
original items, stores and import execution external. Aggregate is defensible
within the subject-kind enum. The registry standalone-mm value is a record-plane
classification. There is no relation-ledger row, legacy alias or supplement to
ratify. Candidate links must not silently become runtime dependencies.

Identity and selection distinguish package, revision, serialized copy and import
attempt. Empty selections and deltas remain representable without declaring an
incomplete export complete. Snapshot consistency is evidence to obtain rather
than a property inferred from the export timestamp. Inventory completeness is
separate from descriptive RO-Crate metadata. No claim of exporting all memory
follows from exporting the declared selection.

Semantic binding asks about source assertions, uncertainty, contexts, derived
representations and mapping loss. It does not promise that vectors remain useful
across destinations. Unknown required semantics block a proposed import; opaque
preservation does not imply operational acceptance. Explicit schemas and tested
loss accounting remain deferred.

Digest evidence covers declared bytes, while signatures require key-origin and
authority evidence. A signature is neither encryption nor proof of truthful
memory, a sharing grant or successful commit. MAC-only, unsigned, failed and
unknown-key states are distinct. JCS is qualified as a serialization binding,
not arbitrary graph equivalence. The draft does not choose a current secure
cryptographic suite; that is an explicit profile hold.

Lineage preserves uncertainty and transformations without laundering source
claims. Provenance minimization is consistent with redaction. Sealed content
cannot be patched in place: later evidence and receipts are separately identified
records referring to its revision. Retention rules qualify history preservation
and permit erasure of payload and unnecessary sensitive history. Local disposal
does not prove deletion from backups or remote stores.

Transfer authority is checked for recipient, tenant and purpose independently
of package possession. Incoming instructions remain untrusted data. Quarantine,
resource restrictions and confidentiality are policy requirements rather than
implemented controls. External policy and legal applicability must be reviewed
before operational adoption.

Compatibility and receipt questions preserve replay, baseline and withdrawal
checks, external conflict decisions, per-member outcomes, partial commits and
rollback references. None of the six proposed functions signs, imports, resolves
conflicts, issues grants or deletes remote records. A delivery receipt cannot
substitute for an authenticated destination outcome for the exact attempt.

Selected web-service document readings support the component concepts; they
cannot establish direct HTTP response codes, immutable source bytes, current
errata, complete source review or operational conformance. Zero direct requests
were attempted under the owner-reported sandbox restriction. The coordinator
checker is pending, not evidence of a failed source.

The result remains a research design, not an executable instance schema or a
universal portability protocol. Four substantive hold categories and three
deferred research tasks preserve these limits. No waived-provider content is
admitted, and this separate self-audit does not supply independent review.
