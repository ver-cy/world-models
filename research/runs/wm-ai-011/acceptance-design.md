# Acceptance and operational qualification gaps

This run can pass research schema and semantic checks without claiming an
implemented scorer. Before operational adoption, an implementation must supply
executable fixtures for at least these proposed cases:

- Missing reference label or wrong item join yields a recorded refusal.
- A timeout or malformed judge output yields a failure state, never a zero or pass by default.
- Empty or all-excluded populations preserve counts and yield an undefined summary.
- Duplicate and correlated samples follow declared observation-unit rules.
- Rubric, parser or judge changes create new revisions and trigger comparability review.
- Changed candidate order or verbosity is assessed in judge sensitivity qualification.
- A fixed seed without stable dependency and environment pins is insufficient replay evidence.
- Untrusted scored content cannot authorize a runtime action or overwrite the rubric.
- Retired private material follows custodian disposition policy without deleting external runs.

These are fixture requirements, not test execution results. Numeric tolerances,
reference-label agreement criteria, sample sizes and uncertainty estimators must
be justified for each task profile. No universal default threshold is supplied.
