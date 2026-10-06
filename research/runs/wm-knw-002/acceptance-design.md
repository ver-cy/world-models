# Proposed adversarial adoption fixtures

These are review scenarios, not executed runtime tests. The repository validator
checks the research result schema and semantic completeness only.

| Trigger | Required modeled outcome |
|---|---|
| Same lexical form denotes two senses | Preserve separate concept references and scoped designation memberships. |
| Compatibility normalization collapses distinct forms | Preserve originals, report collision and refuse automatic identity merge. |
| Unregistered or private-use tag | Separate syntax result, agreement scope and registry status; do not invent registration. |
| Uncertain or mixed content language | Retain uncertainty or scoped segments; do not guess a definitive tag. |
| Contested variety name | Record claimant, scope and counterassertions without political adjudication. |
| Conflicting preferred labels | Surface conflict for the target SKOS profile and do not export an invalid silent merge. |
| Imported final translation | Preserve imported state; require separate attributable local acceptance evidence. |
| Source or target version changes | Flag affected assessment for impact review; keep historical decisions with their original pins. |
| No requested language is supported | Follow explicit default/refusal policy and disclose fallback. |
| Locale adds likely subtags | Mark inferred values; do not assert user residence, citizenship or language observation. |
| Bilingual export omits notes or licensed content | Apply recipient scope and report permitted exclusions and mapping loss. |
| Contributor requests payload erasure | Apply retention/hold policy; preserve only permissible tombstone and audit metadata. |

Before operational adoption, implement nested schemas, profile mappings and
fixtures against exact standard and data versions. Pin component-conditional
neighbor bindings and review qualifications, licensing and sensitive terminology.
