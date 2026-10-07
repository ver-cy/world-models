# Acceptance design, not executed instance tests

The research schema and semantic validator are the executable gates for this
package. The following domain fixtures remain required of an adopting profile:

1. Two thread IDs for the same serial item remain separate; a population has
   versioned membership and never becomes a single physical item by inference.
2. Two accepted claims with identical endpoints but different predicates or
   evidence retain separate identities. A disputed claim remains visible to
   authorized reviewers.
3. A concept URI under two configurations selects different revisions; missing
   context produces unknown rather than a guessed latest revision.
4. Changed bytes behind a version URI invalidate the reproducibility claim
   unless the selected evidence and declared mutability policy explain them.
5. A partial baseline with conflicting contributions is never labelled a
   complete approved physical configuration.
6. Late or duplicate updates preserve source event identity and do not silently
   reorder effective history.
7. A cycle terminates the bounded impact traversal. Hidden and unreachable
   nodes do not produce a false no-impact conclusion or disclose secret counts.
8. A conformant graph with an unsupported link fails evidence review; shape
   validation alone cannot close the lifecycle coverage obligation.
9. Revoked rights invalidate cached views under policy. Retirement and erasure
   retain only permitted tombstones and do not purport to delete a source.

No instance engine, connector, SHACL shape set or fixture runner is delivered.
These are executable-conformance holds, not passed tests.
