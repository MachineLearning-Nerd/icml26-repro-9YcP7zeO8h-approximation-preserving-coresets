# Historical rejected baseline

This node reconstructs the evaluator-visible command from the immutable judged
Space revision `60efd8454fd2ae4d6bbe5c919da5e147a5bfb4c4`:

```bash
uv run --frozen python repro/src/verify_coresets.py
```

The judged page displayed `verify_coresets.py` but did not include its imported
`coresets.py`, dependency lock, raw outputs, independent checker, or functional
negative controls. This reconstruction supplies the missing implementation only
to freeze the previous 6/12 toy baseline. It does not upgrade any verdict.

All six checks remain explicitly labeled **TOY**. Later child experiments must
rerun this suite and add exact claim contracts, proof-oriented evidence,
independent checking, and evaluator-visible artifacts.
