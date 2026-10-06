# WM-VRT-006 source review

Codex reviewed selected first-party sections through the web browsing tool on
2026-10-06. All eight admitted URLs returned readable document content through
that tool. This is neither a direct HTTP status measurement nor a complete
source, version, errata, licensing or implementation-conformance verification.
The hierarchy, questions, field groups, operations and stewardship controls are
authored proposals informed by the cited concepts, not quotations or mandates
from the sources. No external provider result was admitted.

| Source | Selected reading and admitted use | Limit |
| --- | --- | --- |
| SRC-001 | [SIOC](https://www.w3.org/submissions/sioc-spec/), heading/status and section 5 Community, Container, Forum, Thread, User and Usergroup. Separate collective context, communication container and account. | Historical Member Submission, revision 1.26, 2007-06-12. Not a W3C Recommendation; present ontology changes are not verified. |
| SRC-002 | [Activity Vocabulary](https://www.w3.org/TR/activitystreams-vocabulary/), Group, Collection, Follow, Join, Leave, audience and group-management use case. | Selected conceptual mapping, not a membership or permission implementation. The dated 2017-05-23 Recommendation endpoint was also accessible. |
| SRC-003 | [ActivityPub](https://www.w3.org/TR/activitypub/), actor and endpoint overview, object retrieval, outbox permissions, sections 6.4 and 7.4, appendix B verification. | Remote deletion cannot be guaranteed by this protocol. No assertion of interoperable community/group behavior. The dated 2018-01-23 endpoint was also accessible. |
| SRC-004 | [RFC 2919](https://www.rfc-editor.org/rfc/rfc2919.html), introduction and sections 4-5. List identity differs from submission address. | A List-Id assertion still needs provenance; it is not a trust certificate or universal community ID. Current errata not checked. |
| SRC-005 | [RFC 2369](https://www.rfc-editor.org/rfc/rfc2369.html), command-header descriptions, especially List-Post, List-Owner and List-Archive. Posting may be disabled. | A contact endpoint does not establish legal ownership, authorization or archive completeness. No commands were invoked. |
| SRC-006 | [Santa Clara Principles](https://santaclaraprinciples.org/), stated purpose, authors, foundational principles and operational Numbers, Notice and Appeal. | Voluntary recommendations, not a regulation template. Official second-iteration page is undated in the inspected text. Local fields for review and evidence are proposals; no universal legal duties asserted. |
| SRC-007 | [PROV-O](https://www.w3.org/TR/prov-o/), section 3 starting-point and qualified terms. Entity, activity, agent and derivation inform assertion provenance. | Attribution alone establishes neither truth nor authority. No RDF mapping implemented. |
| SRC-008 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339.html), section 5.6 grammar and examples. | Syntax for instants only; it does not define role validity or retention. Current errata not checked. |

The primary base includes standards publishers, an ontology research institution
and the first-party moderation-principles author coalition. The latter is used
only for its own recommendations, not as empirical proof that a control works.

Direct HTTP was not attempted because the owner reports it blocked in this
sandbox. Zero responses were measured, not eight failures and not eight HTTP
200 responses. source-http-checks.json records attempted_count 0 with null
statuses. check_sources.py reproduces the WM-POL-017 checker exactly except for
the model ID, ready for the coordinator outside the sandbox. A later successful
GET will not by itself close substantive or version verification.

The supplementary interface claims for IRC and Matrix were not researched or
admitted as implemented interfaces. Jurisdiction-specific legislation was not
admitted; legal applicability remains an adoption hold.
