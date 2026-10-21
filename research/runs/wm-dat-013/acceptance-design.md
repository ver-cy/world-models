# Proposed acceptance cases

These are original design examples for future evaluator fixtures. They have
not been executed against an evaluator and are not proof of implementation.

1. Weighted ratio: two groups have components 2/10 and 8/90. A metric defined
   as total successes divided by total opportunities yields 10/100 = 0.1.
   Averaging the two displayed ratios instead is incompatible with that formula.
2. Distinct counts: populations {a,b} and {b,c} have union cardinality 3. A
   contract must refuse a rollup of their counts to 4 unless disjointness is
   part of the accepted profile and supported by evidence.
3. Fan-out: one contribution of 10 joins to two dimension records. The binding
   must either prove a unique match or reject multiplicity; silently producing
   20 violates the declared one-contribution grain.
4. Empty and null: no rows, rows with unknown operands and a genuine measured
   zero are distinct cases. The contract specifies status/value behavior for
   each. The research intentionally sets no universal numeric default.
5. Zero denominator: a declared ratio with denominator zero yields the
   profile's explicit undefined/error status, never an invented ordinary zero.
6. Boundary: for a declared [start,end) interval, an event at start is included
   and an event exactly at end belongs to the next interval. This is an example
   profile, not a universal boundary convention. Zone and calendar are required.
7. Snapshot: balances measured at successive instants cannot be summed across
   time unless the metric explicitly defines and justifies that operation.
8. Restatement: late input creates a separately identified restated result
   referencing its input snapshot and definition revision; it does not rewrite
   the original-as-reported result or change the old formula in place.
9. Visibility: results computed with different access-restricted populations
   carry different scope markers and cannot be assumed comparable.
10. Projection: dropping filter stage, unit scale or interval closure must
    produce a loss declaration and fail an equivalence claim.
11. Semantic change: changing a counting unit from orders to order lines needs
    an explicit continuity decision even if the display name is unchanged.
12. Retirement: retiring a definition must leave external observations intact;
    authorized payload disposal follows the adopting retention policy.
