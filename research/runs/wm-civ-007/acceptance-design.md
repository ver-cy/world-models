# Acceptance design, not executed instance tests

Repository schema and semantic validation test the research artifact. The
following operational fixtures remain required before deploying an instance
profile or claiming exchange conformance:

- A new partial representation omits body and rights fields without deleting
  either; a stale usable copy cannot override a newer withdrawal signal.
- Two outlets independently edit the same upstream report; event and source
  overlap do not merge their editorial identities.
- Dateline, event location, date-only occurrence and ingestion timestamp differ.
- Anonymous-source evidence is available to its custodian while the public
  projection exposes only approved attribution.
- A corrected claim propagates to one destination but remains unacknowledged at
  another; dispatch does not establish publication or correction receipt.
- A canceled exchange item collides with a retention duty; payload is blocked
  from ordinary reuse and the conflict is escalated without a false conformance
  claim or a promise of permanent archival access.
- A conversion to article markup loses multimedia structure or labels; its
  loss report prevents silent promotion to equivalent content.
