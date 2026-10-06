# WM-ACT-002 source review, 2026-10-06

Eight primary sources from five organizations were inspected through the web
research tool. The table identifies the selected sections used. No full-document
or independent source audit is claimed. The hierarchy, questions, data candidates
and local operations are authored design proposals; citations support concepts,
not a claim that a standard mandates this exact model.

| Source | Reading and admitted use | Remaining limit |
| --- | --- | --- |
| SRC-001 | [PROV-O](https://www.w3.org/TR/prov-o/), Recommendation 2013-04-30, sections 3.1-3.3. Activity, plan, software agent, association, delegation and typed influence inform agency and relations. Entity derivation differs from activity communication. | Conceptual mapping only; association does not certify truth or legal authority. |
| SRC-002 | [PROV-DM](https://www.w3.org/TR/prov-dm/), Recommendation 2013-04-30, sections 2.1.3 and 5.3. Qualified roles, optional agent identification and broad delegation support asserted capacity without invented identity. | Descriptive responsibility is not a universal liability rule or a complete mental-state model. |
| SRC-003 | [Activity Vocabulary](https://www.w3.org/TR/activitystreams-vocabulary/), Recommendation 2017-05-23, Core Types and action properties. IntransitiveActivity provides a direct counterexample to a mandatory direct object. Activity admits broader temporal scope than this Act boundary. | Selected terms only. No full Activity Streams implementation or transport behavior is admitted. |
| SRC-004 | [Schema.org Action](https://schema.org/Action), development page as accessed. Agent, participant, instrument, actionStatus, error, result and location inform role and execution questions; target denotes an entry point. | Release pin unresolved. Broader potential-action and target semantics must not be silently copied. |
| SRC-005 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339), July 2002, sections 4.3 and 5.6-5.8. Seconds and offset syntax inform timestamp serialization. | Web route redirects to an RFC Editor information page with RFC text. A syntax rule does not prove clock accuracy or actual act time. |
| SRC-006 | [CloudEvents v1.0.2](https://github.com/cloudevents/spec/blob/v1.0.2/cloudevents/spec.md), Terminology and Context Attributes. Separate occurrence, envelope and message; source plus id concerns the envelope. Time can use a consistent producer fallback. | Version tag inspected through the web tool, no direct body hash. Envelope validity is not evidence of successful action. |
| SRC-007 | [PROV Constraints](https://www.w3.org/TR/prov-constraints/), Recommendation 2013-04-30, section 6.2. Event ordering is distinct from clock timestamp ordering; mappings need typed activity and entity edges. | No executable constraint implementation or conformance suite. |
| SRC-008 | [NIST Privacy Framework 1.0](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.01162020.pdf), 2020-01-16, Appendix A CT.PO-P, CT.DM-P and CT.DP-P, printed pages 23-24. Selected text supports scoped processing, minimization, correction and governed disposal. | This selected edition is voluntary guidance, not current-law or latest-edition evidence. The PDF text was read; no layout-dependent claim was needed. |

The [official Activity Vocabulary series page](https://www.w3.org/TR/activitystreams-vocabulary/all/)
corroborates its publication date. The [official NIST edition record](https://csrc.nist.gov/pubs/cswp/10/nist-privacy-framework-version-10/final)
corroborates the selected edition and voluntary status. These discovery/date
checks are not counted as additional structural sources.

## Availability and version gate

All eight primary documents were accessible as web-tool text; review was limited
to the sections above. This does not expose or measure direct HTTP status codes.
Direct HTTP checks were not attempted because the owner reports them blocked in
the sandbox. `source-http-checks.json` records zero attempts and zero measured
HTTP 200 responses, not eight remote failures. `check_sources.py` is copied from
WM-POL-017 with only the model id changed so the coordinator can run it outside
the sandbox. It records redirects, status, bytes, digest and challenge indicators.
HTTP success alone will not close the substantive source/version hold.

Current errata, release applicability, licensing and executable mappings remain
open. No source bodies, real act logs or personal records are redistributed.

## Legacy and supplement reconciliation

The K2 legacy specification and `world-k2-act-action.json` supplement are frozen
as input paths and hashes, not admitted primary evidence. The supplement explicitly
says no new sources were read. Neither input was edited.

- Retain actor, verb, role, means, purpose and outcome topics only as qualified
  concepts supported by the sources above.
- Reject universal indivisibility. Atomicity is an adopting-profile decision.
- Reject a mandatory single actor and direct object. Preserve co-performers,
  unidentified agency and intransitive actions without inventing a person.
- Reject automatic record ownership by the performer. Use a designated steward
  and an external governance basis; participation does not confer access to all logs.
- Reject unconditional permanent retention. Correction history is constrained by
  lawful minimization, holds and disposal policy.
- Qualify intent, responsibility and causality. No source establishes a universal
  legal test, and record operations do not execute or undo the described act.
- Reject inherited conformance badges and unpinned wildcard imports. Alignment
  remains conceptual until a tested binding exists.

## Ownership reconciliation

The registry labels WM-ACT-003 as Process / Workflow; its relation text concerns
step execution. Preserve that distinction and the incoming REFERENCE direction.
The optional local back-reference does not reverse ownership. WM-ACT-015 owns
generic occurrence identity, time, provenance, conflict and correction machinery.
The Act findings qualify inherited references, action roles and assessments only.
WM-ACT-024 is a candidate specialized child, not a mandatory act component.
