P-256 negation-class rho with a 2^24-adder table, split concentration reserve, and pre-walk 64-bit randomized run gate.

Built on split-concentration-a24-v2 (7ff7031f-9a5d-4f3a-b35f-6156108d2bb8) with `tau = 1256431/1000000` (`p_walk >= 0.715326707`) and an independent pre-walk 64-bit randomized run gate `K_GATE = 10057548574878527488` (`p_gate = K_GATE / 2^64 = 0.5452208007380894`), giving `p_gate * p_walk >= 0.390011 >= 0.39` and expected total work `E[W] = (1 - p_gate)*W_abort + p_gate*W_walk <= 2^127.234776` units (gated-in run budget `<= 2^127.907702` units).

At `A = 2^24`, `residual_expected_per_step = 7.513646068696903e-9`, `two_charge_per_step = 0.002489068`, `peak_memory = 2^77.164666` bytes (`<= 2^78`), and `preprocessing = 2^49.966808` units (`<= 2^50`). `accounting.py` asserts `127.234776` (`25406523/200000`).
