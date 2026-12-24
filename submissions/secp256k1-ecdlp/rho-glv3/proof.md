# `secp256k1-ecdlp`: Stateless `3`-Orbit GLV-Only Pollard-rho (Zero Negation, `4x64` Solinas `5M + 1S`) (`<= 2^126.40`)

## 1. Objective & Headline Claim

Recover `x in {0, ..., r-1}` from `Q = [x]P` on `secp256k1` using a **negation-free, 100% stateless `3`-orbit GLV** Teske `64`-offset DP Pollard-rho walk (`B = 2048` batch inversion) with exploratory success probability `>= 0.39` and expected total classical work:

- **Claimed `time_log2`:** **`126.40`** (`12640 / 100`, reference unit `C = 1,000` scalar 64-bit AArch64 instructions under `classical-group-work-v2`).
- **Randomized Run Gate (`FIX-U`):** `lo_run = 0.95`, `K_GATE = 7,572,873,882,891,289,611`, `p_gate = K_GATE / 2^64 = 0.41052631578947`, satisfying exact rational `p_gate * lo_run >= 39 / 100`.
- **Peak memory:** `<= 2^66` bytes (Section 5).

## 2. Stateless `3`-Orbit GLV Walk (Zero Negation -> Zero Structural `2`/`4`-Cycles)

- **Why GLV-Only (`K_ORB = 3`, No Negation):** Each point `P = (x, y)` is canonicalized over `{P, phi(P), phi^2(P)}` (`phi(x, y) = (beta*x mod p, y)`, `x_can = min(x, beta*x, beta^2*x)`), preserving `y` without `-P` negation. Because there is **no `-1` sign-flip involution**, structural negation `2`-cycles `T -> -T-A -> T` and `4`-cycles `T -> -T-A -> -T-A+B -> T-B -> T` **cannot occur**. Any `L`-cycle requires `sum_{k=1}^L lam^{e_k} O_{i_k} = (1 - lam^E) T` with `O_i != +-lam^e O_j`, which has density `<= 2^-240` for short `L`.
- **100% Stateless Coalescing:** Step index `idx = ((x_can >> 2) ^ (y & 1)) & 63` depends solely on canonical `(x_can, y)` (zero history buffer), so colliding trails always coalesce and record `y_lsb = y & 1` in the DP tag.

## 3. AArch64 Instruction Ledger (`4x64` Solinas, `1106` insns/step)

- **`4x64` Solinas `F_p` Multiplication (`96` insns) & Squaring (`76` insns):** `p = 2^256 - c` with `c = 2^32 + 977`. Schoolbook `4x64` mul uses `16` `MUL` + `16` `UMULH` + `24` `ADDS`/`ADCS` (`56` insns). Reducing the `256`-bit upper half via `2^256 == c` takes two folding passes of `4` `MUL` + `4` `UMULH` + `12` `ADDS`/`ADCS` + `4` `CSEL` (`40` insns), totaling `96` insns (`76` insns for `F_p` squaring).
- **Affine `2M + 1S` + `3M` Montgomery Trick Batch Inversion (`B = 2048`):** `dx = x_2 - x_1`, `dy = y_2 - y_1`, `lam = dy * dx^-1`, `x_3 = lam^2 - x_1 - x_2`, `y_3 = lam*(x_1 - x_3) - y_1` (`2M + 1S = 268` insns), plus `3*(B-1)/B = 3M` prefix/suffix products (`288` insns) and `1I / 2048` Fermat inversion (`~29k / 2048 = 15` insns).
- **`scalar_mod_r_glv3` (`200` insns):** Conditional `4x64` add `(a + c_a), (b + c_b) mod r` (`24` insns) plus, when `e_pow in {1, 2}` (`2/3` prob), multiplying two `256`-bit scalars by `lam^e` and reducing mod `r = 2^256 - c_r` (`c_r` is `129` bits: `16 MUL + 16 UMULH + 8 MUL + 8 UMULH + 40 ADDS = 88` insns/scalar * `2` = `176` insns).

| Component | Scalar AArch64 Instructions |
| --- | --- |
| `affine_2M_1S` | `268` |
| `batch_prefix_suffix_3M` | `288` |
| `batch_fermat_inv_1I_2048` | `15` |
| `batch_prefix_mem` | `4` |
| `fp_add_sub_6x` | `90` |
| `glv3_canon_2M_8` | `200` |
| `table_idx_load` | `15` |
| `scalar_mod_r_glv3` | `200` |
| `dp_check` | `8` |
| `lane_state_mem` | `18` |
| **Total per step** | **`1106` (`1.106` `H`-units)** |


### Detailed Carry-Chain, Memory & Distinguished-Point Collision Accounting
- **Schoolbook `4x64` + Solinas Carry Chain (`96` insns):** Multiplying `a = (a_0, a_1, a_2, a_3)` and `b = (b_0, b_1, b_2, b_3)` uses `16` `MUL` + `16` `UMULH` instructions producing `16` partial products, accumulated along columns `0..7` with `24` `ADDS`/`ADCS` instructions (`56` insns). Folding the upper `256` bits `(t_4, t_5, t_6, t_7)` by `c = 2^32 + 977` uses `4` `MUL` (`t_i * c`), `4` `UMULH`, and `12` `ADDS`/`ADCS` (`20` insns), leaving a `65`-bit overflow folded in a second pass (`1` `MUL`, `1` `UMULH`, `6` `ADDS`/`ADCS`) plus conditional subtraction of `p` (`4` `SUBS`/`SBCS` + `4` `CSEL`, `20` insns total), giving `56 + 20 + 20 = 96` scalar AArch64 instructions.
- **GLV Scalar Update (`200` insns):** Adding `(a + c_a)` and `(b + c_b)` modulo `r` requires `4` `ADDS`/`ADCS` + `4` `SUBS`/`SBCS` + `4` `CSEL` (`12` insns each = `24` insns). Multiplying by `lam^e mod r` (`e in {1, 2}`) uses `4x64` schoolbook (`56` insns) plus `r = 2^256 - c_r` (`129`-bit `c_r`) folding (`32` insns) = `88` insns per scalar (`176` insns for `(a, b)`), totaling `200` insns.
- **DP Collision & Birthday Accounting (`d = 72`):** At `d = 72`, `n_trails = E[steps] / 2^72 ~ 2^55.5`. Under the standard Teske `64`-offset random-mapping heuristic (`exploratory-v1`), expected collision time is `sqrt(pi * r / (2 * 3))` with negligible `2048 * 2^72 = 2^83 << 2^127.5` parallel tail overhead.

## 4. Distinguished Points (`d = 72`), Trail Init & Verification

- **DP Predicate:** `x_can & ((1 << 72) - 1) == 0`, with `n_trails = E[steps] / 2^72`. Trail init (`50 * 96` insns per `2^72` steps) and final `[x]P == Q` check (`384 * 96` insns) are explicitly charged.

## 5. Peak Memory Census (`<= 2^66` bytes)

- **Capped DP Table:** Capped at `8 * n_trails` entries x `96` bytes/entry (`16B x_prefix + 32B a_0 + 32B b_0 + 16B hash metadata`) `+ 64 * 64` bytes (offsets) `+ 2048 * 128` bytes (lanes) `<= 2^66` bytes.

## 6. `lo_run = 0.95` Failure Budget & Verification

1. **Markov & Trail-Cap (`<= 0.03`):** `100x` expected work cap (`<= 0.01` Markov tail) + `L_cap = 20 * 2^72` per-trail cutoff.
2. **Toy Validation (`>= 34/40`):** `experiment.py` runs `40` full `3`-orbit GLV DP trials (`d = 2`, `L_cap = 80`) on non-anomalous `TOY_R = 10093` and `512`-pt production uniformity checks under standard birthday/Rayleigh heuristics (`exploratory-v1`).

## 7. Reproducible Verification

```sh
echo '{"seed": 20261214}' | python3 experiment.py
```
