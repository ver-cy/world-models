# Source review - WM-VRT-010

Codex reviewed selected primary-source text using the web retrieval tool on
2026-10-07. Eight sources are admitted across six publishing communities or
organizations. Source publisher names identify evidence, not model owners.
Access timestamps in the result record this research session, not measured
HTTP response times. No external provider research was attempted or admitted.

## Evidence and limits

| Source | Reviewed location | Admitted support and limit |
| --- | --- | --- |
| SRC-001 | [NISTIR 8202](https://nvlpubs.nist.gov/nistpubs/ir/2018/NIST.IR.8202.pdf), sections 2-7, especially 4.7, 5, 7.1-7.5 | Permission models, competing histories, governance, qualified immutability and shutdown limits. Historical conceptual guidance, not a current software recommendation. |
| SRC-002 | [CAIP-2](https://standards.chainagnostic.org/CAIPs/caip-2), syntax and semantics | Case-sensitive namespace plus reference; namespace-specific resolution. Displayed Final, updated 2021-08-25. Does not establish universal genesis identity or authenticity. |
| SRC-003 | [Ledger](https://hyperledger-fabric.readthedocs.io/en/release-2.5/ledger/ledger.html), ledger, world state, transactions, channels | History and current state are distinct; transaction validity and domain context matter. Requested release-2.5 path but page heading labels main; no immutable revision verified. |
| SRC-004 | [Ordering service](https://hyperledger-fabric.readthedocs.io/en/release-2.5/orderer/ordering_service.html), identity, phases 1-3 and Raft | Ordering and validation are separate; invalid transactions may remain recorded; the reviewed Raft example is crash fault tolerant. No universal fault model or current-release advice. |
| SRC-005 | [Private data](https://hyperledger-fabric.readthedocs.io/en/release-2.5/private-data/private-data.html), collections and purging | Recipient-specific payload access differs from hash visibility. State deletion and purge differ. No assertion of erasure from independent copies or legal compliance. |
| SRC-006 | [Proof-of-stake](https://ethereum.org/en/developers/docs/consensus-mechanisms/pos/), transaction flow, finality and crypto-economic security | Fork choice, checkpoint finality and participation incentives are profile-specific. Living documentation redirected to the path without /en; version unpinned. Numeric parameters not generalized. |
| SRC-007 | [PROV-O](https://www.w3.org/TR/prov-o/), sections 3.1-3.3 | Entities, activities, agents, attribution and derivation inform the proposed evidence records. Recommendation dated 2013-04-30. No executable mapping claimed. |
| SRC-008 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339), section 5.6 | Seconds and offset syntax. Retrieval redirected to /info/rfc3339/ with RFC body text. It does not prove ordering, timestamp accuracy or synchronization. |

The hierarchy, questions, local functions and service rules are design proposals
informed by these sources. Source references do not mean an external standard
prescribes this hierarchy or these local operations. Applicable protocol
revisions, nested instance schemas and conformance evidence remain holds.

## Supplement reconciliation

The 2026-10-06 supplement explicitly says it is unreviewed and used no new
sources. It is not an admitted source. Its network-versus-contract boundary is
supported by the reviewed ledger and network descriptions. Its universal
chain-ID-plus-genesis identity and automatic fork-to-new-network rule are
rejected: namespace resolution, temporary ledger conflicts and lasting splits
need separate treatment. Universal replay by any full node is not admitted;
history availability and private data depend on node role and profile. The
claim that properties are inapplicable is rejected for protocol parameters and
scoped measurements. Legal applicability claims are deferred, not copied.

## Registry and relationship reconciliation

The registry identifies vr.wm-vrt-010, sequence 362, parent WM-SFT-002, with an
empty legacy_alias and existing_spec_ref. There is no registered legacy source
to reconcile. No incoming or outgoing rows for WM-VRT-010 occur in the relation
ledger. The parent is retained as a candidate ALIGN because distributed
governance need not equal one application operator. New optional references to
contract, token and accounting models are proposals, not shared registry edits.
The root is an entity persisting across observations and membership changes.
The registry standalone-mm value describes its record plane, not subject kind.

## Source-verification hold

Direct HTTP checks are blocked according to the owner instruction. This run
made zero direct requests; it does not claim observed per-URL failures or HTTP
200 responses. Browser text retrieval supports selected claims but does not
close direct status, response-body hashing, immutable revision, freshness,
licensing or applicability verification. check_sources.py matches the example
script with only the model ID changed. The coordinator can run it outside the
sandbox. HTTP success alone will not close substantive verification.
