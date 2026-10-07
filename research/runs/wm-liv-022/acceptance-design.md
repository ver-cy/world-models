# Proposed instance acceptance cases

These are future profile test requirements, not executed conformance fixtures.

| Case | Expected disposition |
| --- | --- |
| Same taxon name, different circumscription | Preserve distinct concept references; require mapping evidence. |
| Global and regional assessments disagree | Retain both scoped results; do not assume an error. |
| Habitat supplied to species-only profile | Refuse binding with an eligibility explanation. |
| Missing estimate versus measured zero | Preserve separate missingness and value states. |
| Data deficient exported as low risk | Reject semantic mapping. |
| Range rank rounded for a public view | Retain original qualifier and document projection loss. |
| Category changed after taxonomic split | Require concept comparability and reason evidence before a trend claim. |
| Local approval without external release evidence | Keep external publication unverified. |
| Coordinates hidden but locality present in notes | Refuse unsafe projection until inference risk is resolved. |
| Review date passed | Flag freshness; do not erase or automatically invalidate historical result. |
| New reassessment or correction | Distinguish a new assessment identifier from a revision relationship. |
| Restricted payload reaches retention limit | Apply adopting disposition authority while preserving only lawful minimal history. |
