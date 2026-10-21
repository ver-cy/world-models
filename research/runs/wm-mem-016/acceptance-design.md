# Adversarial acceptance design

These are review scenarios, not executed instance tests. Executable schemas,
mappings and evaluator fixtures remain an explicit publication hold.

| Scenario | Required model behavior |
| --- | --- |
| URL works but passage is unrelated | Resolution may succeed; support remains unassessed or unsupported. |
| Identical quote occurs twice | Keep ambiguity and exact representation binding; do not choose arbitrarily. |
| Answer streamed and later edited | Bind provisional revision explicitly; finalization requires rebind and matching assessment. |
| Offset points into a changed document | Preserve stale endpoint; do not silently retarget to the same numeric offset. |
| Several premises are jointly necessary | Separate link per passage and explicit set rule; no individual sufficiency inference. |
| Two citations copy one source | Record dependence; no automatic independent corroboration count. |
| Citation added after generation | Mark post-generation use basis; do not claim causal generation provenance. |
| High score lacks metric or calibration | Retain unknown interpretation; do not present an unsupported probability. |
| Human and automated reviewers disagree | Keep both assessment references and visible selection basis or unresolved dispute. |
| Recipient lacks source access | Redact all protected metadata as required, including selectors and locators. |
| Source includes instructions | Treat as data; external policy governs handling. |
| Source is withdrawn or lawfully erased | Recheck local support; no automatic false verdict, unauthorized retention or source recreation. |
| Mapping drops support limits | Report loss or refuse; never preserve a positive label while dropping its qualifications. |
