# Source review and boundary reconciliation

Reviewed by Codex on 2026-10-06 using the web tool. All eight admitted URLs
returned readable official content through that tool. This does not measure
direct HTTP status, prove that a URL is the latest revision, or independently
verify conformance. No direct HTTP request was attempted under the owner-reported
sandbox restriction. source-http-checks.json records not-run and zero attempts.
check_sources.py is the wm-pol-017 checker with only the model ID changed.

The hierarchy, questions, proposed fields, operations and service rules are local
design inferences grounded in the following concepts, not verbatim standard
requirements. Candidate fields are not complete executable instance schemas.

| Source | Official content inspected | Admitted support and limits |
| --- | --- | --- |
| SRC-001 | [XACML 3.0](https://docs.oasis-open.org/xacml/3.0/xacml-3.0-core-spec-os-en.html), 22 January 2013; definitions, request/result structure, 7.2, 7.18-7.19, security outline | Native four-valued outcomes, profile-specific combining and error behavior, obligations versus advice, and distinct PDP/PEP roles. Deny bias is an adopting default, not a universal XACML requirement. Latest errata and an implemented conformance profile remain open. |
| SRC-002 | [NIST SP 800-162](https://csrc.nist.gov/pubs/sp/800/162/upd2/final), January 2014 with 2 August 2019 updates; official abstract and metadata | Attribute-based evaluation of subject, object, operation and environment against policy. The PDF was not reviewed; detailed attribute quality controls are proposed local design, not attributed requirements from the abstract. |
| SRC-003 | [Authorization API 1.0](https://openid.net/specs/authorization-api-1_0.html), Final dated 11 January 2026; sections 5-7 and 11 | Boolean results with optional context, batch ordering, early termination and transport versus per-item errors. Communication integrity and caller authentication support protected bindings. Context examples are not a universal obligation schema. Latest corrections and executable mapping remain unverified. |
| SRC-004 | [ODRL Information Model 2.2](https://www.w3.org/TR/odrl-model/), Recommendation dated 15 February 2018; constraints, duties and obligations | Usage-policy duty fulfillment is distinct from merely returning a duty. Alignment is conceptual: this is not an XACML or AuthZEN result protocol, and no universal one-to-one mapping is asserted. |
| SRC-005 | [PROV-O](https://www.w3.org/TR/prov-o/), Recommendation dated 30 April 2013; starting-point entities, activities, agents and qualified associations | Evidence usage, generation, derivation and responsibility links. Provenance does not prove truth, lawful authority or faithful execution. Replay isolation and scoped record operations are local design inferences, not PROV guarantees. |
| SRC-006 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339), July 2002; section 5.6 | Timestamp syntax includes seconds and offset. Tool redirected to the RFC information URL while exposing full RFC text. Clock assurance and temporal invalidation rules are outside its syntax guarantee. |
| SRC-007 | [RFC 3198](https://www.rfc-editor.org/rfc/rfc3198), November 2001, Informational; policy decision and enforcement terms | Separates making a decision from executing it. Supports the model's two distinct stages, not a delivered enforcement mechanism. Tool redirected to the information URL and exposed RFC text. |
| SRC-008 | [NIST SP 800-53 Rev. 5](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final), December 2020 update; official abstract and planning note | Tailorable security and privacy controls and caution against treating crosswalks as equivalence. The page notes Release 5.2.0 in August 2025. Only overview support is admitted; detailed controls, current release artifacts and adoption applicability remain open. |

Five independent issuing organizations supply eight primary sources. No third
party commentary or waived-provider output is admitted as evidence.

## Registry and relation contract

Queue sequence 219 selects vr.wm-xct-038, Policy Evaluation, entry kind pattern.
The schema kind pattern is retained: the model describes a repeatable arrangement
of request, policy, evaluator, result and enforcement roles. Individual runs are
events and records within the pattern; the model is not reclassified as one event.
The Policy / Rule parent is referenced, not copied as authoring machinery.

There is no legacy_alias or existing_spec_ref, so no legacy specification input
exists to reconcile. The frozen context includes the incoming ledger edge from
WM-XCT-003: evaluation input, outcome, explanation and enforcement execution stay
in WM-XCT-038. The result therefore retains enforcement gate, attempt, state and
receipt semantics. It delegates resource-specific actuator implementation, not
ownership of the concrete enforcement record, to a bound executor. A backlink to
WM-XCT-003 is contextual and does not reverse the recorded edge. Other mappings
are explicit adoption candidates with exact versions still held.

## Untrusted supplement dispositions

- Admit the input/result/obligation/explanation lead only after the primary-source
  review above. Do not admit supplement provider attribution as research evidence.
- Qualify the four-valued result claim: it applies to the XACML profile; AuthZEN
  returns a boolean. Store native meaning and report semantic loss.
- Reject a blanket exclusion of enforcement semantics because the relation ledger
  assigns them here. Keep enforcement and decision distinct within this pattern.
- Reject guaranteed replay: dependencies, deleted evidence, external lookups and
  implementation behavior can prevent exact reproduction.
- Reject an unconditional ban on deletion; apply lawful retention, holds and
  controlled correction without silent historical rewriting.
- Reject a blanket no-properties label. Physical dimensions do not apply, while
  status, mode, versions, validity and duration do.
- Do not import a universal human-override or legal-right rule. Require a qualified
  profile and separately authorized exception or contest reference.

Independent external review, source/version verification, jurisdiction/sector
adoption, and executable schemas/adapters/fixtures remain publication holds.
