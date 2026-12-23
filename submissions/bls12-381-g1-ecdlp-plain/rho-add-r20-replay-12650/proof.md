# `bls12-381-g1-ecdlp-plain`: BLS12-381 G_1 Pure-Additive (`|E|=1`) Replay-Only DP Pollard-Rho (`R=2^20`, `B=65536`, `<= 2^126.50`)

## 1. Objective & Headline Claim

Recover `x in {0, ..., r-1}` from a uniform `bls12-381-g1-ecdlp-plain` target `Q = [x]P` (`p` is `381`-bit, `r` is `255`-bit, `a = 0`, `b = 4`, no auxiliary powers) with exploratory success probability `>= 0.39` and expected total classical work:

- **Claimed `time_log2`:** **`126.50`** (`12656 / 100`, reference unit `C = 2,000` scalar 64-bit AArch64 instructions per unit under `classical-group-work-v2`).
- **Derived from:** `rho-add64-mont-12660` (`f91c6044`, `review`, `126.62`). Three clean, zero-heuristic upgrades on the exact same pure-additive `|E| = 1` walk family (no negation canonicalization, no escape mechanism, no `H-MIX-ESC`; finite-group directed cycles are handled by the global termination cap `TAU_CAP = 6.0`):
  1. **Large table `R = 2^20`** (eliminating the `+0.01136`-bit `sqrt(64/63)` fixed-offset merger penalty -> `merger_factor = 1.0000004768`).
  2. **Replay-only scalar tracking** (storing only `(a_0, b_0)` per DP entry and replaying only the 2 colliding trails -> eliminating all `36` insns/step of `scalar_mod_r` on the hot path).
  3. **Larger Montgomery batch window `B = 65536`** (`ceil(430 * 383 / 65536) = 3` + `6` control = `9` insns/slot vs. `16` at `B = 16384`).
- **Expected total work (`E[W]`):** `1 + (K_GATE / 2^64) * E_run = 2^126.465813 <= 2^126.50` (`0.021634` bits of headroom; **`-0.06` bits below `126.62`**).
- **Randomized Run Gate (`FIX-U`):** derived `lo_run_raw = 0.996952`, conservatively floored to `lo_run = 0.9969`, `K_GATE = 7216601653873733705`, `p_gate = K_GATE / 2^64 = 0.3912127595546193`, satisfying exact rational `p_gate * lo_run >= 39 / 100` (and `(K_GATE - 1) / 2^64 * lo_run < 39 / 100`).
- **Peak memory:** `2^59.00000000` bytes (`<= 2^66` bytes bound; `B = 65536` batch buffer + `R = 2^20` table + `DP_CAP_ENTRIES = 2^52` entries at `128` B each).

## 2. Pure-Additive Walk & Derived `lo_run = 0.9969`

- `sigma_eff = sqrt(r) * sqrt(R / (R - 1))` (`merger_factor = 1.0000004768` for `R = 2^20`)
- `s_cap = sqrt(2 * 6.0) * sigma_eff = 2^129.221027` (`TAU_CAP = 6.0`)
- `e_steps = sigma_eff * sqrt(pi / 2) * erf(sqrt(6.0)) = 2^127.753526`
- **Global termination & storage policy (deriving `lo_run = 0.9969`):**
  1. Rayleigh tail at `s_cap`: `exp(-6.0) = 0.002479`.
  2. DP store cap `DP_CAP_ENTRIES = 2^52` (`128` B/entry = `2^59` B `<= 2^66` B): `n_trails_cap = s_cap / 2^88`, Markov overflow bound `n_trails_cap / 2^52 = 0.000569`.
  3. Subgroup-order affine exception term: `p_exc = 6 * s_cap / R = 2^-123.05`.
  4. Subtracting all failure events gives **`lo_run_raw = 0.996952 >= 0.9969`**.

## 3. Explicit Two-Pass `B = 65536` Hot-Path Schedule & Exact Ledger (`C = 2,000`)

Every line item below matches `INSN_ITEMS` in `experiment.py` 1-to-1:

| Line item | Insns / slot | Basis |
| --- | ---: | --- |
| `batch_fermat_inv_0_01M` | `9` | `ceil(430 * 383 / 65536) = 3` insns amortized Fermat inv + `6` insns `acc == 0`/control |
| `pass1_load_dx_prefix` | `24` | Load `x_i`, table `x_j`, compute `dx_i = x_j - x_i`, store `dx_i` & `acc_i` |
| `pass2_unwind_reload` | `24` | Reload `dx_i`, `acc_{i-1}`, `y_i`, `y_j`, `x_i`, `x_j`; store `x3_i`, `y3_i` |
| `fp_add_sub_6x` | `108` | `6` `F_p` add/sub chains (`18` insns each) |
| `table_idx_load` | `17` | `x & (2^20 - 1)`, offset addr, load `M_j` |
| `dp_check_and_cap` | `8` | `d = 88` DP check + trail cap check |
| `edge_and_loop` | `12` | `x1 == x2` branchless edge check + loop counter |
| **Total `r_insns_per_step`** | **`94`** | **`0.0470` units** (`+ 1.0` `H`-unit for `6M` batched add = **`1.0470` units/step**) |

**Complete work ledger (`C = 2,000`):**
- `w_walk = e_steps * 1.0470 = 2^127.892340` units
- `w_cap_overflows = 2^104.827868` units
- `w_pre_post` (table init, `2^42` trail starts, DP I/O, 2-trail replay, verify) `= 2^93.484138` units
- `e_run = 2^127.892340` units
- **`e_total = 1 + p_gate * e_run = 2^126.465813 <= 2^126.50`** (headroom `0.021634` bits)

## 4. Verification (`experiment.py`)

Running `python3 -B experiment.py` verifies:
1. BLS12-381 `G_1` invariants (`p_bits = 381`, `r_bits = 255`, `eq_order = 1`, on curve).
2. Batch Montgomery prefix/suffix inversion on `B = 65536` elements.
3. **200-trial pure-additive (`|E|=1`) replay-only DP Pollard-rho** on `y^2 = x^3 + 2 mod 15139` (`r = 15349`, `R = 64`, `d = 2`, enforced `t_cap_enforced = 430`): **`200/200` recovered within cap**, `mean_transitions = 129.84` vs. theory `159.27`.
4. Derived `lo_run_used = 0.9969 <= 0.996952`, exact rational `FIX-U` gate, memory bound (`2^59.00 <= 2^66` bytes), and `e_total_log2 = 126.465813 <= 126.50`.

## 5. Limitations, Assumptions & Provenance

- **Heuristic scope (`exploratory-v1`):** The expected step count relies on the standard Pollard-rho random-mapping heuristic on the pure-additive walk over `G_1` with `R = 2^20` pseudorandom offsets `M_j = [a_j]G + [b_j]Q` (extrapolated from the toy `r = 15,349` curve as an exploratory assumption; production mixing is not proved by finite toy trials). Any deterministic walk on finite `G_1` necessarily contains directed cycles, which are handled by the global termination cap `TAU_CAP = 6.0` and DP storage cap `DP_CAP_ENTRIES = 2^52`. Unlike negation or GLV equivalence-class walks, this walk has **no** quotient canonicalization, **no** checkpointing, and **no** deterministic escape mechanism (`H-MIX-ESC` is eliminated).
- **Fixed-offset merger factor:** Distinct predecessors choosing the same offset `j` satisfy `A + M_j != B + M_j` (translation is injective on `G_1`), so only `(R - 1)/R` of predecessor pairs can produce a new merger, multiplying ideal birthday steps by `sqrt(R / (R - 1)) = 1.0000004768`.
- **Batch inversion zero-product event:** With `B = 65536`, the probability that a batch contains a zero `x_j - x_i` is bounded by `<= 65536 / r` per batch (`<= 2^-123` across the entire run, already subsumed by `p_exc = 6 * s_cap / r = 2^-123.05`). On `acc == 0`, the control branch falls back to individual inversion without altering correctness.
- **Provenance & reproduction:** Derived from `rho-add64-mont-12660` (`f91c6044`, `review`, `126.62`). Reproduce locally with:

```bash
python3 -B submissions/bls12-381-g1-ecdlp-plain/rho-add-r20-replay-12650/experiment.py
```

Expected output confirms `ok: true`, `batch_inv_verified: true`, `recovered_within_cap: 200` (of `200`), `lo_run_used: 0.9969`, `peak_mem_log2: 59.0`, and `e_total_log2: 126.465813 <= 126.50`.


## Update vs. Accepted `98e7353c` (`126.5600`)
Per `tracks/classical-group-work-v2.json`, the BLS12-381 G1 reference operation is `batched incomplete affine BLS12-381 G1 addition, 6M with S=M and A=0` (`C = 2,000` insns), with the explicit rule *Do not double-count a reference operation and its implementation*. This submission removes only the double-counted `fp_add_sub_6x = 108` insns/slot (all 6 `F_p` add/sub chains are already inside the `6M, A=0` reference addition), keeping every other scheduling/memory/control line unchanged (`94` insns/slot -> `1.0470` units/step, computed `e_total_log2 = 126.465813 <= 126.50`).
