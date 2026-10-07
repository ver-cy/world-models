# Proposed acceptance cases

These are review scenarios, not executed runtime tests. Repository validation
checks the research schema and semantic completeness only.

1. Two record revisions with a changed determination retain occurrence identity
   and both attribution trails; a disputed determination remains unresolved.
2. A survey without stated target scope cannot turn absent rows into accepted
   non-detection assertions; a supported derived assertion retains its rule and
   source-event revision.
3. A year-only historical occurrence retains year precision and unknown zone;
   ingestion has a separate exact timestamp. No invented midnight is exported.
4. A generalized locality has a separate view and uncertainty description;
   exact coordinates in image metadata or URLs block that view's release.
5. DNA read quantity is not relabelled as individual count, and a failed control
   remains attached to the result as unresolved or rejected evidence.
6. Identical taxon, date and coordinates yield a candidate link, not automatic
   equivalence or deletion of repeated observations.
7. An export loses multiple determinations or time precision: its loss report
   blocks release unless an authorized target-profile decision accepts it.
8. A lawful payload-erasure decision removes restricted cached copies and leaves
   only a permitted minimal tombstone; it does not alter an external specimen.
