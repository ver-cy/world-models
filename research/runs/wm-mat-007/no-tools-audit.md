# Separate local no-tools adversarial audit

- Model: WM-MAT-007, sequence 322
- Auditor: Codex local self-audit, not an independent provider
- Input: frozen result, context and source review in audit-evidence-pack.json
- Result SHA-256: d1efdcff3b28440e7d4189e1eaf3a33a519c8b82e1ca3ee925e9a1e2d7a3715c
- Evidence pack SHA-256: 9cf671d63991aabd92c2f2b99a866073cfe8fb1e5e484058a65fd13b45284408
- Mode: separate semantic assessment after freeze, using evidence already in context; no browsing, commands, file reads or other tools during the assessment; no new facts added
- Outcome: accepted as a reviewable draft, zero critical conflicts

The assessment considered all 12 findings and 48 questions, all six proposed
operations, composition links, eight service sections and declared omissions.
Serialization of this memo and plan occurs after the no-tools assessment.

The strongest boundary challenge is the registry sample parent. A test is not
a specimen subtype. The proposal explicitly qualifies the parent as contextual
placement and carries specimen references rather than specimen lifecycle. The
incoming clinical specimen REFERENCE remains incoming; a reciprocal binding is
identified as a proposal. No shared registry changes are implied. Entity is
defensible for a test that persists across acquisition, reprocessing and report
correction. An event would describe a particular execution, not this root.

Identity and intent findings distinguish accession, test code, panel, test and
run. An accession/code pair is not asserted unique. Planned or cancelled tests
can lack specimen, method, run and result bindings. Executed instances require
profile-specific completeness; the candidate fields do not implement that gate.
Specimen binding and suitability preserve input lineage and uncertainty about
identity without owning collection, custody, pool creation or disposal.

Method selection and performance retain external method studies and controlled
revisions. The quantitative guide cannot support a complete qualitative
validation profile, and that omission remains visible. Field testing is not
excluded solely by location. Method fitness does not establish accreditation.
Attempt and quality findings keep shared batches and instruments external and
separate acquisition from reprocessing. Neither a provenance graph nor custody
history is admitted as sufficient metrological traceability evidence.

Value and interpretation questions distinguish quantitative, coded, absent,
invalid and below-limit outcomes. A numerical uncertainty is conditional, and
reference ranges and decision thresholds are distinct. Result assertions do not
make clinical or product decisions. Report status does not substitute for
authorization. The six local functions record or assess evidence and do not
operate equipment, issue reports or send messages. Readiness checks cannot
silently turn failed or unknown quality evidence into a pass.

Release and correction preserve exact revision pins, affected releases and
notification status. A correction is not a retest. Historical continuity is
qualified by lawful retention and minimum tombstones, not perpetual sensitive
payload retention. External audit, consent and specimen custodians retain their
own enforcement and disposal responsibilities. Artifact identity begins with
the master ID; a digest does not prove scientific validity. Time precision is
preserved instead of inventing exact instants from incomplete source dates.

Eight admitted source URLs supplied readable web-tool content, but the review
was selective. ISO full text, WHO linked files and qualitative validation were
not reviewed. Direct HTTP was not attempted under the reported sandbox block;
no measured status or byte hash exists. Structural validity does not close
those source limits or establish executable conformance. No waived-provider
claims or nodes may be added. The plan retains source, profile, implementation
and independent-review holds with medium confidence.
