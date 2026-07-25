# Limitations and interpretation

- The verdict is for the support-only uniform-lifting model explicitly stated
  in Section 4.2.
- The earlier weight-encoding route is preserved but rejected because it
  violates this model.
- Confidence is MEDIUM because Lemma 4.5's probabilistic packing existence is
  used as a proved source lemma rather than formalized from its
  hypergeometric tail bound in a proof assistant.
- The calibrated constant `c` repairs an imprecise `s<=r` sentence without
  changing the claimed asymptotic lower bound.
