# Proposed adoption acceptance cases

These are review cases, not claims that an executable energy engine exists.

| Case | Required behavior |
| --- | --- |
| MW input combined with MWh | Refuse direct addition; require integration basis and elapsed duration. |
| Fuel mass or volume without calorific factor | Preserve source quantity; refuse invented energy value. |
| Gross and net heat basis mixed | Block comparability until an evidenced conversion is defined. |
| Repeated hour or missing interval | Preserve offset/clock issue; do not silently duplicate or insert zero. |
| Cumulative meter reset | Require reset evidence and an explicit differencing method. |
| Charging already included in imported net generation | Reject a second charge contribution to the same balance. |
| Stock build with opposite display sign | Preserve raw sign; apply a pinned definition-to-equation mapping. |
| Heat-pump output includes ambient heat | Require the stated boundary and ratio type; no universal efficiency cap. |
| Scheduled exchange differs from measured flow | Record both claims and discrepancy; do not assign liability automatically. |
| Zero balance residual from correlated estimates | Preserve uncertainty and quality limits; do not certify truth or safety. |
| Corrected closed account | New revision and impact report; no upstream settlement mutation. |
| Public aggregate contains revealing small groups | Require disclosure review before release; deny by default. |
| Retention expires while a valid hold remains | Defer payload disposal to authorized Dimension policy. |
| Physical control request through account function | Reject as outside model authority. |
