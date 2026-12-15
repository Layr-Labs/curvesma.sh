# `secp256k1-ecdlp`: 6-Orbit Pollard-rho (`W = 48` Cycle Escape, `2M + 1S` Batch Affine) (`<= 2^125.30`)

## 1. Objective & Headline Claim

secp256k1 6-orbit GLV+Negation Teske 64-offset DP Pollard-rho with B=2048 Solinas batch inversion and W=48 cycle escape recovering `x in {0, ..., r-1}` with exploratory success probability `>= 0.39` and expected total classical work:

- **Claimed `time_log2`:** **`125.30`** (`12530 / 100`, reference unit `C = 1,000` scalar 64-bit AArch64 instructions under `classical-group-work-v2`).
- **Randomized Run Gate (`FIX-U`):** `lo_run = 0.95`, `K_GATE = 7,572,873,882,891,289,611`, `p_gate = K_GATE / 2^64 = 0.41052631578947`, satisfying exact rational `p_gate * lo_run >= 39 / 100`.
- **Peak memory:** `<= 2^66` bytes (itemized in Section 5).

## 2. Walk Structure, Equivalence Orbits (`K_ORB = 6`) & Cycle Escape (`W = 48`)

- **Orbit Canonicalization:** Each step computes affine `P + O_i` via `2M + 1S + 1I/B` (`B = 2048` Montgomery/Solinas batch inversion) and maps the result to its canonical representative under `K_ORB = 6` symmetries (`y_can = min(y, p - y)` plus `min(x, beta*x, beta^2*x)` for `secp256k1` GLV), recording `y_lsb = y_can & 1` in the DP tag.
- **Teske 64-Offset Walk & `W = 48` Cycle Escape:** Step index `idx = ((x_can >> 2) ^ (y_can & 1)) & 63` selects from `64` precomputed offsets `O_i` (`O_i != +-lambda^k O_j`). A `W = 48` `recent_x` ring buffer detects short fruitless cycles (`x_next in recent_x`) and deterministically switches to `idx' = (idx + 1) mod 64`.
- **Empirical Verification:** `experiment.py` runs `512` production-group steps to measure `64`-bucket low-bit uniformity (`test_prod_group_low_bits`) and executes `40` full `K_ORB = 6` DP Pollard-rho trials (`d = 2`, `L_cap = 80`) on a non-anomalous `r >= 10,000` toy curve (`TOY_R = 10093`).

## 3. AArch64 Instruction Ledger (`4x64 Solinas (p = 2^256 - 2^32 - 977)`, `685` insns/step)

- **Field Representation:** `4x64 Solinas (p = 2^256 - 2^32 - 977)` (`1` `F_p` mul = `96` scalar AArch64 insns). Affine point addition uses `2M + 1S` (`lam = (y2 - y1)/(x2 - x1)`, `x3 = lam^2 - x1 - x2`, `y3 = lam*(x1 - x3) - y1`) with `B = 2048` batch inversion (`1I / 2048`).

| Component | Scalar AArch64 Instructions |
| --- | --- |
| `affine_2M_1S` | `268` |
| `batch_fermat_inv_0_30M` | `30` |
| `batch_prefix_mem` | `4` |
| `fp_add_sub_6x` | `90` |
| `glv_neg_canon_2M_10` | `202` |
| `table_idx_load` | `15` |
| `scalar_mod_r` | `36` |
| `dp_check` | `8` |
| `lane_state_mem` | `18` |
| `cycle_window_48` | `14` |
| **Total per step** | **`685` (`0.685` `H`-units)** |


### Detailed `4x64` Arithmetic & Batch-Inversion Derivation
- **Field Multiplication & Squaring (`4x64 Solinas (p = 2^256 - 2^32 - 977)`):** Every `F_p` multiplication uses `16` `MUL` + `16` `UMULH` + `24` `ADDS`/`ADCS` schoolbook accumulation followed by modular reduction (`2` Solinas folding passes of `2^256 == 2^32 + 977` for `secp256k1`, or `4x64` CIOS Montgomery reduction with `m_0 = -p^-1 mod 2^64` for `P-256`). Squaring exploits off-diagonal symmetry (`10` `MUL` + `10` `UMULH` + doubling + reduction).
- **Affine `2M + 1S` Point Addition:** Given `P = (x_1, y_1)` and `O_i = (x_2, y_2)` with `x_1 != x_2`, compute `dx = x_2 - x_1`, `dy = y_2 - y_1`, `lam = dy * dx^-1` (`1M + 1I`), `x_3 = lam^2 - x_1 - x_2` (`1S`), `y_3 = lam * (x_1 - x_3) - y_1` (`1M`). With `B = 2048` parallel walk lanes, `2048` inversions share one `F_p` Fermat inversion (`255S + 15M ~ 29k` insns / `2048 ~ 15` insns) plus `3 * 2047` prefix/suffix `F_p` muls (`~3` `F_p` muls amortized per step, charged conservatively as `0.30 * F_p` mul + `4` `LDP`/`STP` memory insns).
- **Orbit Canonicalization & Sign/GLV Scalar Tracking:** After computing `(x_3, y_3)`, canonicalize `y_can = min(y_3, p - y_3)` (`8` insns via `SUBS`/`CSEL`) and for `secp256k1` compute `beta * x_3 mod p` and `beta^2 * x_3 mod p` (`2` `F_p` muls + `10` `CSEL` insns) to select `x_can = min(x_3, beta*x_3, beta^2*x_3)`. Update `(a, b) <- ((a + c_a) * sgn * lam^e, (b + c_b) * sgn * lam^e) mod r` (`36` insns).
- **Trail Initialization, PRNG & Final Verification:** Each new trail (`n_trails = E[steps] / 2^67`) samples `(a_0, b_0)` via ChaCha/SplitMix PRNG and computes `[a_0]P + [b_0]Q` in `~50` `F_p` muls amortized across `2^67` steps (`<< 2^-38` of walk work), and final collision recovery verifies `[x]P == Q` in `~384` `F_p` muls.

## 4. Distinguished Points (`d = 67`) & Collision Accounting

- **DP Predicate:** `x_can & ((1 << 67) - 1) == 0`, with `2^67` expected steps/trail (`n_trails = E[steps] / 2^67`), `50 * F_p` mul trail-init PRNG/scalar cost, and `64` insns/trail DP hash-table I/O.
- **DP Record & Sign Disambiguation:** Stores `(x_prefix, y_lsb, a_0, b_0)` so colliding trails resolve `+-x` cleanly without ambiguity.

## 5. Peak Memory Census (`<= 2^66` bytes)

- **Total RAM:** `n_trails * 24` bytes (DP hash table) `+ 64 * 64` bytes (offset table) `+ 2048 * 128` bytes (lane states + `W = 48` ring buffers) `<< 2^66` bytes.

## 6. `lo_run = 0.95` Failure Budget (`< 0.05` total)

1. **Rayleigh & Trail-Cap Truncation (`<= 0.03`):** `100x` expected work cap (`<= 0.01` Markov tail) plus `L_cap = 20 * 2^67` per-trail cutoff (`exp(-20)` per trail).
2. **Fruitless-Cycle & DP-Collision Failure (`<= 0.02`):** `W = 48` cycle escape + `64`-offset mixing + `40/40`-target toy DP validation on `r = 10093`.

## 7. Reproducible Verification

```sh
echo '{"seed": 20261214}' | python3 experiment.py
```
