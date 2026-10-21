# Reviewable-draft acceptance cases

These are semantic audit cases, not executed runtime tests.

| Case | Required interpretation |
| --- | --- |
| Repeated delivery | Same source/id mapping must not manufacture a new attempt. |
| Same query executed again | New attempt identity with optional retry link. |
| Denied request | Zero visible candidates is not proof of zero matches. |
| Timed-out search | Preserve timeout plus partial/unknown completeness. |
| Lower-bound count | Do not call the count exact or infer benchmark recall. |
| Fusion or reranking | Keep ranks by stage and incompatible score meanings distinct. |
| Selected candidate | Selection alone proves neither context inclusion nor use. |
| Citation emitted | Citation alone proves neither support nor causal reliance. |
| No downstream telemetry | Use remains unknown, not false. |
| Cached result with revoked grant | Historical permission is insufficient for handoff. |
| Source version changes | Retain version-aware locator or declare reconstruction limits. |
| Erasure requested | Apply external retention/hold authority and retain only permitted continuity. |

Repository schema and semantic validation must be valid. Adjudication must have
zero critical conflicts. Publication remains a noncanonical reviewable draft
with provider, source/version, adoption-profile and executable-conformance holds.
