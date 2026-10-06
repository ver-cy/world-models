# Acceptance and counterexamples

The repository validator checks research schema, IDs, source resolution,
question diversity and mandatory service sections. It does not validate an
actual food instance or certify safety or regulatory compliance.

The no-tools audit must challenge each of these proposed acceptance cases:

- Loose harvested food with no GTIN remains representable by a master identity.
- Same product name with two market formulations is ambiguous without scope.
- A missing ingredient statement can be unknown or an evidenced exemption.
- Missing allergen statements never become allergen absence.
- Per-volume nutrition cannot become per-mass nutrition without adequate basis.
- Declared nominal quantity is not an observed fill measurement for every pack.
- A partial best-before marking never becomes an invented exact timestamp.
- Unopened instructions do not determine suitability after unknown storage.
- A new formulation does not retrospectively rebind old lots.
- An incomplete lot code makes recall applicability unresolved, not negative.
- Issuer closure of a notice does not certify every item as safe.
- A consumer projection that drops required safety qualifiers must be refused.

These are research acceptance scenarios, not executable runtime tests. Nested
schemas, calibrated measurements, fixtures and profile rule engines remain holds.
