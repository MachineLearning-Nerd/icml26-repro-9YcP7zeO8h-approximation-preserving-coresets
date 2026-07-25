# Limitations and interpretation

- This is a universal symbolic proof certificate, not a larger random graph
  experiment.
- Confidence is MEDIUM because the iterated-log summability and per-round
  concentration statements are reconstructed from Lemma 4.2 but are not
  formalized in a proof assistant down to every analytic constant.
- The certificate implements the exact Algorithms 4 and 5 proof path; it does
  not substitute a different sampling or lifting method.
- The final soft-O hides the single `log(k/epsilon)` factor displayed by the
  construction.
