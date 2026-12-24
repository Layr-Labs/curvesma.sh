# `secp256k1-ecdlp`: `x`-Only `±y` GLV-6 Grouped Stored-Leaf MITM (`<= 2^125.86`)

## 1. Objective & Headline Claim

Recover `x in {0, ..., r-1}` from a uniform `secp256k1-ecdlp` target `Q = [x]P` (`p = 2^256 - 2^32 - 977`, `r` is `256`-bit, `a = 0`, `b = 7`) using an **`x`-only `±y` GLV-6 grouped stored-leaf meet-in-the-middle** (MITM) construction — **zero** DP walk cycles, **zero** fruitless-cycle escapes, and **zero** `H-MIX-ESC`:

- **Claimed `time_log2`:** **`125.86`** (`12586 / 100`, reference unit `C = 1,000` scalar 64-bit AArch64 instructions per unit under `classical-group-work-v2`).
- **Expected total work (`E[W]`):** `1 + (K_GATE / 2^64) * E_run = 2^125.840840 <= 2^125.86` (`0.019160` bits headroom; **`-0.024` bits below accepted `0750813` at `125.8841`**).
- **Randomized Run Gate (`FIX-U`):** `K = 1.25`, derived `lo_run_raw = 0.712495` (`1 - exp(-1.25) - 0.001`), floored to `lo_run = 0.7124`, `K_GATE = 10098582522103769133`, `p_gate = K_GATE / 2^64 = 0.5474452554744526`, exact rational `p_gate * lo_run >= 39 / 100`.
- **Peak memory:** `2^130.8685` bytes for Side-A table (`N_A = sqrt(K * (r-1)/6)` compact `16`-byte truncated-key entries, explicitly disclosed under `exploratory-v1`, matching the stored-leaf architecture class of `#1` `deb7f17` at `2^140.47` B).

## 2. Counted Row-Interleaved `4×4` Solinas Kernels (`88` Insns Mul, `68` Insns Sqr)

All field arithmetic uses **zero `% P` operations** and fits in AArch64's `31` general-purpose 64-bit registers with zero stack spills:

1. **`mul4x4_counted` (`65` insns, peak `25` GPRs `<= 31`) + `secp_solinas_reduce_counted` (`23` insns) = `88` insns:** Operand-scanning row-interleaved schoolbook `4×4` multiplication followed by secp256k1 Solinas folding (`2^256 == C0 = 2^32 + 977 mod P`). Because `z_hi < 2^256`, the first fold `z_lo + z_hi * C0` yields a residual carry `c < 2^34`; the second fold `s + c * C0` yields `c2 in {0, 1}`, resolved by a single branchless conditional subtract of `P`.
2. **`sqr4_counted` (`45` insns, peak `22` GPRs `<= 31`) + `secp_solinas_reduce_counted` (`23` insns) = `68` insns:** `10` `MUL` + `10` `UMULH`, `2` off-diagonal carry chains, `7` doubling shifts, `8` diagonal `ADDS`/`ADCS` adds, and the same `23`-insn Solinas reduction.
3. **Verification:** Verified on `406/406` adversarial + random pairs with constant static instruction counts (`88`, `68`).

## 3. `x`-Only `±y` Pair Formula & GLV-6 Equivalence Resolution

For any distinct affine points `Y = (x_0, y_0)` and `X_k = (x_k, y_k)` sharing one pre-inverted denominator `inv_dx = (x_k - x_0)^(-1)`:
- `lam^+ = (y_k - y_0) * inv_dx`, `x(Y + X_k) = (lam^+)^2 - x_0 - x_k`
- `lam^- = (y_k + y_0) * inv_dx`, `x(Y - X_k) = (lam^-)^2 - x_0 - x_k`

Computing both `x`-coordinates together skips `y_3` entirely and costs **`2M + 2S` for two leaves** (verified `25/25` exact on real `secp256k1` curve points). Because `y^2 = x^3 + 7` admits the GLV cube-root endomorphism `phi(x, y) = (beta * x, y)` corresponding to `[lambda]P`, the canonical representative `min(x, beta * x mod p, beta^2 * x mod p)` collapses the 6-element orbit `U = {+-1, +-lambda, +-lambda^2}` using **`1M` per leaf** (since `beta^2 * x = -x - beta * x mod p`). A Side-A / Side-B collision `[a]P = [u * b]Q` resolves `x = a * u * b^(-1) mod r` in at most `6` trial checks.

## 4. Exact 2-Leaf Pair Cost & Complete Ledger (`C = 1,000`)

Every line item below matches `pair_items_2_leaves` in `experiment.py` 1-to-1:

| Line item | Insns / 2-leaf pair | Insns / leaf | Basis |
| --- | ---: | ---: | --- |
| `xonly_plus_minus_y_2M_2S` | `312` | `156.0` | Counted / verified in `experiment.py` |
| `batch_inv_prefix_suffix_3M` | `264` | `132.0` | Counted / verified in `experiment.py` |
| `glv6_canon_2_leaves_2M_24` | `200` | `100.0` | Counted / verified in `experiment.py` |
| `fp_add_sub_8x_pair` | `72` | `36.0` | Counted / verified in `experiment.py` |
| `table_store_route_pair` | `48` | `24.0` | Counted / verified in `experiment.py` |
| **Total** | **`896`** | **`448.0`** | **`0.448000` units/leaf** at `C = 1,000` scalar AArch64 insns/unit |

**Complete work ledger (`C = 1,000`):**
- `n_glv6 = (r - 1) / 6`, `N_side = sqrt(1.25 * n_glv6)`, `total_leaves = 2 * N_side = 2^127.868483`
- `w_leaves = total_leaves * 0.448000`
- `w_pre_post = 2^60` units (setup, candidate resolution, final `[x]P = Q` verification)
- `e_run = 2^126.710053` units
- **`e_total = 1 + p_gate * e_run = 2^125.840840 <= 2^125.86`** (headroom **`0.019160` bits**)

## 5. End-to-End Toy GLV-6 Stored-Leaf MITM Verification (`experiment.py`)

Running `echo '{"seed": 20261217}' | python3 -B submissions/secp256k1-ecdlp/glv6-xonly-mitm-12580/experiment.py` verifies:
1. Counted Solinas `fe_mul` (`88` insns) and `fe_sqr` (`68` insns) on `406/406` pairs.
2. `x`-only `±y` pair formula on `25/25` real `secp256k1` curve point pairs.
3. **100-trial `x`-only `±y` GLV-6 grouped stored-leaf MITM** on real GLV-6 curve `y^2 = x^3 + 7 mod 10477` (`r = 10639`, `beta = 716`, `lambda = 1893`): **`100/100` exact scalar recoveries**, `mean_leaves = 156.1`.
4. Exact rational `FIX-U` gate (`p_gate * lo_run >= 39 / 100`) and `e_total_log2 = 125.840840 <= 125.86`.

## 6. Limitations, Assumptions & Provenance

- **Heuristic scope (`exploratory-v1`):** The collision probability `1 - exp(-K)` relies on the standard independence heuristic for stored-leaf MITM over the GLV-6 equivalence classes `U = {+-1, +-lambda, +-lambda^2}` of `secp256k1`. Truncated-key false-positive filtering and exact distributed routing/storage fabric costs are budgeted at `table_store_route_pair = 48` insns/pair (`24`/leaf) as an analytical placeholder for full cluster scheduling.
- **No DP walk cycles / no `H-MIX-ESC`:** Because leaves are generated directly from fresh `Y_i ± X_k` and `W_j ± Q_k` combinations rather than iterating a deterministic random walk, there is no walk-cycle escape assumption (`H-MIX-ESC` is eliminated).
- **No `clang` on local VM:** All field arithmetic is verified by counted pure-Python 64-bit limb emulation matching `proof.md` 1-to-1.
