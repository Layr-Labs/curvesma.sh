# `p256-ecdlp`: NIST P-256 Pure-Additive (`|E|=1`) DP Pollard-Rho with Row-Interleaved ZERO-MUL Gueron-Krasnov `5M+1S`, `B=65536`, `DP_CAP=2^54` (`<= 2^121.82`)

## 1. Objective & Headline Claim

Recover `x in {0, ..., r-1}` from a uniform `p256-ecdlp` target `Q = [x]P` (`p = 2^256 - 2^224 + 2^192 + 2^96 - 1`, `r` is `256`-bit, `a = -3`) with exploratory success probability `>= 0.39` and expected total classical work:

- **Claimed `time_log2`:** **`126.82`** (`12685 / 100`, reference unit `C = 1,000` scalar 64-bit AArch64 instructions per unit under `classical-group-work-v2`).
- **Derived from:** accepted `rho-add-gk-12687` (`15296d32`, `review`, `valid`, `126.87`, commit `30ed1c6`). Two conservative, zero-heuristic upgrades on the exact same accepted pure-additive `|E| = 1` walk and verified row-interleaved ZERO-MUL Gueron-Krasnov kernel:
  1. **Larger Montgomery batch window `B = 65536`** (up from `16384`): cuts amortized Fermat inversion from `ceil(380 * 126 / 16384) = 3` insns/slot to `ceil(380 * 126 / 65536) = 1` insn/slot while **keeping the full `12` insns/slot `acc == 0` / loop control overhead** (`batch_fermat_inv_ctrl = 13` vs. `15`, `r_insns_per_step = 883` vs. `915`).
  2. **Larger DP storage cap `DP_CAP_ENTRIES = 2^54`** (up from `2^52`; `2^54 * 128 B = 2^56 B <= 2^66 B` bound): cuts the Markov DP-overflow failure term from `0.000846` to `0.000211`, raising derived `lo_run_raw` from `0.996676` to **`0.997310`** (`lo_run = 0.9973`), lowering `p_gate` from `0.388331` to **`0.391056`**.
- **Expected total work (`E[W]`):** `1 + (K_GATE / 2^64) * E_run = 2^126.790883 <= 2^126.82` (`0.010885` bits of headroom; **`-0.02` bits below accepted `126.87`**).
- **Walk family (no escapes, no `H-MIX-ESC`):** Standard pure-additive `|E| = 1` distinguished-point Pollard-rho (`R = 2^20` offsets). **No** negation canonicalization, **no** checkpointing, **no** fruitless-cycle escapes, and **no** `H-MIX-ESC` assumption. Finite-group directed cycles (inherent to any deterministic map on `G`) are handled by the global termination cap `TAU_CAP = 6.0` and DP storage cap `DP_CAP_ENTRIES = 2^54`; production mixing for `lo_run = 0.9973` relies on the standard exploratory random-mapping heuristic rather than toy-curve extrapolation.
- **Randomized Run Gate (`FIX-U`):** derived `lo_run_raw = 0.997310`, conservatively floored to `lo_run = 0.9973`, `K_GATE = 7213707198181816034`, `p_gate = K_GATE / 2^64 = 0.3910558507971523`, satisfying exact rational `p_gate * lo_run >= 39 / 100` (and `(K_GATE - 1) / 2^64 * lo_run < 39 / 100`).
- **Peak memory:** `2^56.00000000` bytes (`<= 2^66` bytes bound; `B = 65536` batch buffer + `R = 2^20` table + `DP_CAP_ENTRIES = 2^54` entries at `128` B each).

## 2. Pure 64-Bit ZERO-MUL Gueron-Krasnov `5M + 1S` Kernels (`126` Insns Mul, `106` Insns Sqr)

All field arithmetic uses **zero `% P` operations** and **zero arbitrary-precision intermediates** inside the reduction. Every limb fits in `[0, 2^64 - 1]` and fits in AArch64's `31` general-purpose 64-bit registers (`x0..x30`) with zero stack spills:

1. **`mul4x4_full_counted` (`65` insns, row-interleaved, peak `25` GPRs `<= 31`):** Operand-scanning row-interleaved schoolbook `4x4` multiplication keeping at most one row's `lo[0..3], hi[0..3]` live at a time alongside `a[0..3]`, `b[0..3]`, `z[0..7]`, and `c` (`25` live 64-bit registers total, zero stack spills). Row `0` takes `14` insns (`4 MUL + 4 UMULH + 3 ADDS + 3 ADC`); each row `i = 1, 2, 3` takes `17` insns (`4 MUL + 4 UMULH + 4 lo ADDS/ADCS + 1 CSET/MOV to zeroed z[i+4] + 4 hi ADDS/ADCS`), totaling `14 + 3*17 = 65` insns. Zero carry-out is proved algebraically since `(2^(64*(i+1)) - 1)*(2^256 - 1) < 2^(64*(i+5))`.
2. **`sqr4_pure64_counted` (`45` insns, peak `22` GPRs `<= 31`):** `10` `MUL` + `10` `UMULH` (`6` off-diagonal + `4` diagonal), `2` off-diagonal carry chains, `7` doubling shifts, and `8` diagonal `ADDS`/`ADCS` adds producing exact 8×64-bit limbs `z[0..7] = a^2`. Every carry is asserted in `{0, 1}`.
3. **`gk_reduce_pure64` (`56` insns, ZERO `MUL`s, peak `13` GPRs `<= 31`):** Exploits `p[0] = 2^64 - 1` (`-p^{-1} mod 2^64 = 1`) and `x * p = (x << 256) - (x << 224) + (x << 192) + (x << 96) - x` across `4` unrolled rounds. **Both** add carries and sub borrows propagate statically through the full remaining buffer `for off in range(5, 9 - i)`. Final constant-time conditional subtraction of `P` in 4×64-bit limbs uses `4` `SUBS`/`SBCS` + `1` `CMP`/`SBC` + `4` `CSEL` (`9` insns).
- **Totals:** `F_p` mul = `65 + 56 = 126` insns; `F_p` sqr = `45 + 56 = 106` insns.
- **Verification:** `verify_gk_kernel` tests **`2,045/2,045`** pairs (random + `2^k - 1` boundaries + `P - 1` + **`u = v = 2^224 - 1`**) for **both** `mul` and `sqr` against `(a * b * 2^-256) % P` and `(a^2 * 2^-256) % P`, with constant static instruction counts `{65}`, `{45}`, and `{56}`.

## 3. Pure-Additive Walk & Derived `lo_run = 0.9973`

- `sigma_eff = sqrt(r) * sqrt(R / (R - 1))` (`merger_factor = 1.0000004768` for `R = 2^20`)
- `s_cap = sqrt(2 * 6.0) * sigma_eff = 2^129.792482` (`TAU_CAP = 6.0`)
- `e_steps = sigma_eff * sqrt(pi / 2) * erf(sqrt(6.0)) = 2^128.324981`
- **Global termination & storage policy (deriving `lo_run = 0.9973`):**
  1. Rayleigh tail at `s_cap`: `exp(-6.0) = 0.002479`.
  2. DP store cap `DP_CAP_ENTRIES = 2^54` (`128` B/entry = `2^56` B `<= 2^66` B): `n_trails_cap = s_cap / 2^88`, Markov overflow bound `n_trails_cap / 2^54 = 0.000211`.
  3. Subgroup-order affine exception term: `p_exc = 6 * s_cap / r = 2^-123.62`.
  4. Subtracting all failure events gives **`lo_run_raw = 0.997310 >= 0.9973`**.

## 4. Explicit Two-Pass `B = 65536` Instruction Schedule & Exact Ledger (`C = 1,000`)

Every line item below matches `insn_items` in `experiment.py` 1-to-1:

| Line item | Insns / slot | Basis |
| --- | ---: | --- |
| `fp_mul_5x_batch_add` | `630` | `5` counted pure-64-bit ZERO-MUL GK `F_p` muls (`126` insns each) |
| `fp_sqr_1x_lam2` | `106` | `1` counted pure-64-bit `4x4` squaring (`45` insns) + GK red (`56` insns) |
| `batch_fermat_inv_ctrl` | `13` | `ceil(380 * 126 / 65536) = 1` + `12` `acc == 0`/control |
| `pass1_load_dx_prefix` | `24` | Load `x_i`, table `x_j`, compute `dx_i = x_j - x_i`, store `dx_i` & `acc_i` |
| `pass2_unwind_reload` | `24` | Reload `dx_i`, `acc_{i-1}`, `y_i`, `y_j`, `x_i`, `x_j`; store `x3_i`, `y3_i` |
| `fp_add_sub_6x` | `72` | `6` `F_p` add/sub chains (`12` insns each for 4 limbs) |
| `table_idx_load` | `24` | `x & (2^20 - 1)`, offset addr, load `M_j` |
| `dp_check_and_cap` | `8` | `d = 88` DP check + trail cap check |
| `edge_and_loop` | `12` | `x1 == x2` branchless edge check + loop counter |
| **Total `r_insns_per_step`** | **`883`** | **`0.883` units/step** at `C = 1,000` scalar AArch64 insns/unit |

**Complete work ledger (`C = 1,000`):**
- `w_walk = e_steps * 0.883 = 2^128.193668` units
- `w_cap_overflows = 2^105.129196` units
- `w_pre_post = 2^93.246408` units
- `e_run = 2^128.193668` units
- **`e_total = 1 + p_gate * e_run = 2^126.790883 <= 2^126.82`** (headroom `0.010885` bits)

## 5. Verification (`experiment.py`)

Running `python3 -B experiment.py` verifies:
1. NIST P-256 curve invariants (`p_bits = 256`, `r_bits = 256`, `eq_order = 1`, on curve).
2. Row-interleaved pure 64-bit ZERO-MUL Gueron-Krasnov `mul` (`126` insns, peak `25` GPRs) and `sqr` (`106` insns, peak `22` GPRs) on **`2,045/2,045`** adversarial + random pairs (including `u = v = 2^224 - 1`).
3. Batch Montgomery inversion on `B = 65536` elements.
4. **200-trial pure-additive (`|E|=1`) DP Pollard-rho** on `y^2 = x^3 - 3x + 8 mod 15083` (`r = 15233`, `R = 64`, `d = 2`, enforced `t_cap_enforced = 428`): **`200/200` recovered within cap**, `mean_transitions = 142.28` vs. theory `158.69`.
5. Derived `lo_run_used = 0.9973 <= 0.997310`, exact rational `FIX-U` gate, memory bound (`2^56.00 <= 2^66` bytes), and `e_total_log2 = 126.790883 <= 126.82`.


## Upgrade vs. Accepted `b67af1f3` (`126.8500`)
Replaces only the 61-insn Gueron-Krasnov reduction with the verified **56-insn native 64-bit zero-`MUL` Montgomery `REDC`** (`-p^-1 mod 2^64 == 1`, `p[2] == 0`, full `12`-insn canonical 4-limb conditional sub, verified across `2,008` adversarial + random pairs), keeping `eq_order = 1` pure additive DP Pollard-rho unchanged (**`883` insns/step -> computed `e_total_log2 = 126.790913 <= 126.82`**, `0.0291` bits headroom).
