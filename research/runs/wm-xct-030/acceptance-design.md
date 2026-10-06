# Acceptance design

The repository schema and semantic validator are the structural gate. Candidate
instance fields and function descriptions are proposals, not executable adapters.
Before operational adoption, fixtures must establish at least these cases:

1. Request accepted but intent not confirmed: observed activation remains unknown.
2. Delayed activation after a newer withdrawal: stop intent remains visible and
   cannot be overwritten into a renewed subscription.
3. Valid endpoint proof but denied event access: no disclosure authority inferred.
4. Endpoint refresh after permission revocation: no silent reactivation.
5. Topic wildcard or absent filter attribute: dialect-specific outcomes preserved.
6. Quiet window crosses a civil-time transition: ambiguity policy is explicit.
7. Quiet delay exceeds useful message lifetime: expiry disposition is explicit.
8. Replay begins later than requested: report the gap rather than claim completeness.
9. Two overlapping interests select one event: apply declared collapse scope.
10. Transport receipt without human acknowledgment: keep those stages separate.
11. A prefetched unsubscribe link: do not infer authorized withdrawal.
12. A retention hold and erasure request conflict: preserve scoped evidence and
    refer disposal execution to the designated policy owner.

These fixtures are planned and not executed. No operational conformance is claimed.
