# Separate local no-tools adversarial audit

- Model: WM-AI-011, sequence 157
- Auditor: Codex, local self-audit; not an independent provider
- Input: frozen audit-evidence-pack.json and audit-freeze.json
- Frozen result SHA-256: f3b4f10ae4a667048eef4f8a90d23853ab2d5dbff2378ce26a783d25a21ba47b
- Frozen pack SHA-256: ff3ee417950959ab7a0e03d27b0d508539b02dda994e6188025bb414886613a0
- Mode: separate semantic assessment after freeze, using evidence already in context; no browsing, file reads, commands or other tools during the assessment; no new facts added
- Outcome: accept as a reviewable draft, medium confidence, zero critical conflicts

The semantic assessment ended before plan serialization. The subsequent tools
only record its dispositions, verify frozen hashes and perform deterministic
schema, synthesis and package checks. Fifteen concrete decisions and four
publication holds are recorded in synthesis-plan.json. A further standard waiver
hold may be added by the repository synthesizer.

All 18 findings and their 54 questions were considered:

- procedure-identity, ownership-boundary, intended-construct: a persistent
  procedure definition fits entity. Neither a run nor an abstract design pattern
  replaces its root. The registry parent gives context, not inheritance. The
  lack of relation-ledger edges does not authorize absorbing the evaluation
  lifecycle. The optional reference is appropriately labeled a proposal.
- input-contract, test-material-binding, preparation-policy: adapter and
  material references preserve external masters. Missing inputs and unknown
  exposure remain explicit. Preprocessing and truncation can change score
  meaning and therefore belong in the definition's compatibility surface.
- metric-contract, rubric-contract, aggregate-contract: formulas, anchors and
  denominator policies are distinct. A local criterion outcome is not a release
  decision. Indeterminate, failed, untested and inapplicable states must survive
  summary production. No default numeric threshold is fabricated.
- judge-binding, judge-calibration, judge-trust: a model judge is optional and
  fallible. Structured output does not establish correctness. Sensitivity tests
  are proposed qualification questions, not empirical discoveries. Reference
  judgements can be disputed. Content isolation and dangerous-subject coverage
  remain at policy level without operational attack content.
- execution-contract, result-envelope, replay-contract: expected runtime
  behavior is a procedure contract; actual execution and event storage remain
  outside. The result schema cannot become a second master for run results.
  Fixed seeds and hashes do not justify exact replay or cross-version pooling.
- conformance-plan, comparison-policy, retirement-policy: definition checks
  are distinct from implementation qualification. Semantic revisions require
  comparison evidence. Retention rules qualify history preservation and delegate
  physical disposal to the custodian without deleting external datasets or runs.

All six functions remain proposed local operations with authority and revision
preconditions. Validation, request preparation, envelope inspection, evidence
recording, revision comparison and retirement do not execute evaluations or
approve deployment. The four composition links preserve optional alignments
and external ownership. Each of the eight service sections is consistent with
that boundary, including role separation, scoped access and minimal tombstones.

The strongest remaining implementation gap is that candidate optional fields do
not specify nested schemas or conditional requirements. The draft states that
gap and supplies a fixture design rather than claiming executed tests. Empirical
judge reliability, statistical choices and domain coverage remain unproven.

Source readings are selected, not exhaustive. EARL's Note status and RFC 8785's
informational status are visible. Representation canonicalization is not
measurement validity. Direct HTTP requests were not attempted; zero measured
responses must not be described as eight failed requests or eight successes.
The local self-audit cannot close the independent-review hold. No additions from
waived providers are admitted, and no universal completeness claim is made.
