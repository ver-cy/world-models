# Separate local no-tools adversarial audit

- Model: WM-VRT-011, sequence 363
- Auditor: Codex local self-audit, not an independent provider
- Frozen input: audit-evidence-pack.json and audit-freeze.json
- Codex SHA-256: a48c93391cc31f908ff8123aa6923973b363f8151379d2a9fc43e1ecd18aa876
- Evidence pack SHA-256: f76daced2f4b3e1127d03107b2883c3ae94449432679714e0b89882c32ea50c0
- Mode: separate semantic assessment after freeze, with no browsing, commands,
  file reads or other tools during assessment; no new facts added
- Outcome: accepted as reviewable draft, zero critical conflicts

The audit considered all 12 findings, 48 questions, six functions, composition
links, eight service sections, source limits and declared omissions. The 13
dispositions are recorded in synthesis-plan.json.

The strongest boundary challenge is whether a smart contract denotes source
code, a program definition, a deployment, a legal agreement or a multi-contract
application. The explicit qualified-deployment scope supports entity. A named
permissioned deployment needs its own profile and must not inherit an address
format. Reused addresses or equal code cannot silently merge identities.
The empty relation ledger and missing legacy alias do not ratify the registry
package parent as inheritance.

Execution is not universally commitment. A proposal or simulation can fail to
become a valid state update. The execution and state findings preserve that
distinction and retain ledger position, observer and finality uncertainty.
The proxy and implementation remain separate, with mapping completeness held
for later conformance work, including the effective callable surface.

Technical control is not legal ownership; the deployer need not be the current
controller. Retirement is not universal erasure, including the cited conditional
protocol exception. Record custodianship remains meaningful even when there is
no privileged controller. Public ledger data does not authorize disclosure of
restricted local payloads. Immutable revisions do not override lawful disposal
of those payloads under the service rules.

The original EU text elicits an applicability assessment without claiming current
law. Build matching, tests, audits and assurance claims are distinct. Physical
dimensions are inapplicable but nonphysical properties are represented. The six
functions are explicitly proposed local operations with refusal conditions;
none controls the deployment or certifies correctness or legal conformity.

Candidate object groups are not executable nested schemas. Alternative runtimes,
runtime pins, mappings and instance acceptance tests remain gaps. These limits
support a reviewable research draft and cannot support operational certification.
Zero direct HTTP attempts means no measured HTTP statuses. Browser access does
not close source/version or independent-review holds.

No waived-provider nodes are added. Four substantive hold categories remain;
the synthesis tool also preserves its mandatory provider-waiver hold.
