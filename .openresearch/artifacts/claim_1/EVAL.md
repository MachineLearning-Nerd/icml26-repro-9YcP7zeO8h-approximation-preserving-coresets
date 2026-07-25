# Claim 1 evaluation

Final scientific status: **VERIFIED** for Definition 1.1.

Run `a3216eb1-bfc2-4b9d-94be-02a01ae623bc` executed commit
`2028da341487725335bd36a8b700d487ed0be21f` with the fixed command.

- Main verifier: exit 0; all 6/6 quantified candidate solutions passed.
- Independent checker: exit 0; all 6 rows recomputed exactly.
- Negative control (`beta=99/100`): exit 1 as required.
- Historical cumulative regression: pass.
- Estimated cores: 1; selected backend: local; host allocation: 8 logical
  cores with numerical libraries limited to one thread.
- Cumulative verifier runtime: 6.483559 seconds; job duration: 10 seconds.

This verdict is deliberately scoped to the definition's semantics. It does not
use the finite instance to assert either asymptotic construction theorem.
