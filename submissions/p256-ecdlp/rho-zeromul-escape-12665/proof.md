# Proof Summary: p256-ecdlp — Zero-MUL 64-Bit REDC + Real +-y Negation-Quotient Escape + M=4096 Batch Inv (<= 2^126.65)

## 1. Problem & Explicit Fix to Rejection `6015bc1c`
Given a NIST P-256 public key `Q = [x] G` (`p = 2^256 - 2^224 + 2^192 + 2^96 - 1`, prime order `N = 0xffffffff...fc632551`, `C = 1,000` scalar AArch64 insns/unit per `tracks/classical-group-work-v2.json`), this submission directly resolves the principal rejection objection in `6015bc1c`:
- **Concrete `+-y` Canonicalization (`12` insns/step)**: After each incomplete affine addition `X + T_j`, canonicalize `y`: if `y > p // 2`, replace `(x, y) -> (x, p - y)` and negate `(a, b) -> (-a, -b) mod N` (charged as `4 SUBS/SBCS + 4 CMP/SBC + 4 CSEL = 12` insns/step).
- **Deterministic Fruitless-2-Cycle Escape (`4` insns/step)**: Track `prev_j` and `prev_flipped`. Whenever the previous step flipped sign and `j_next = x & (TABLE_SIZE - 1)` equals `prev_j`, deterministically divert to `j_next = (j_next + 1) & (TABLE_SIZE - 1)` (charged as `CMP + ADD + AND + CSEL = 4` insns/step). This prevents immediate reversal `X -> -(X + T_j) -> X`.
- **Real Elliptic-Curve `+-y` Negation-Quotient Toy Verification**: Instead of a multiplicative-group toy, `run_ec_neg_quotient_toy` runs directly on the prime-order `a = -3` short Weierstrass curve `y^2 = x^3 - 3x + 7 mod 1021` (`r = 991` prime, `G = (1, 106)`), verifying **`190/200` recoveries** within `t_cap = 78` (mean `25.5` transitions), **`89` two-cycles escaped**, and **`0` stuck two-cycles**.

## 2. Native 64-Bit Zero-MUL Montgomery REDC & Symmetric 4x4 Squaring
Because NIST P-256 has `-p^-1 mod 2^64 == 1` and 64-bit limbs `p = [0xffffffffffffffff, 0x00000000ffffffff, 0x0, 0xffffffff00000001]`:
- `m = t[i]` requires **no `MUL` instruction**, and every round `t += (m * p) << (64*i)` uses pure 64-bit shifts/adds/subs (`p[2] == 0` skipped).
- `redc_p256_zeromul_counted`: `4` setup + `4 * 10` shift/add/sub + full `12`-insn canonical 4-limb conditional sub = **`56` insns** (`-60.8%` vs. `143`-insn generic `REDC`).
- `fp_mul_zeromul_counted`: `104` schoolbook (`16*6 + 8`) + `56` `REDC` = **`160` insns**.
- `fp_sqr_zeromul_counted`: `76` symmetric (`10` limb muls vs. `16`) + `56` `REDC` = **`132` insns**.
- Verified live across `304/304` adversarial + random inputs (`0 <= res < P`).

## 3. Honest M=4096 Montgomery Batch Inversion
Across `BATCH_M = 4096` parallel incomplete affine walks (verified live on `batch_inv_verified`):
- Single 256-bit P-256 inversion: `256 * 132 + 16 * 160 = 36,352` insns.
- Full Montgomery trick cost per leaf: `(3 * 4095 * 160 + 36,352) // 4096 = 488` insns/leaf (explicitly charging every single one of the `3*(M-1)` prefix/suffix multiplications).

## 4. Exploratory Random-Mapping Heuristic, Assumptions & Limitations (`lo_run = 0.9973`)
Under `exploratory-v1`, we model the distinguished-point Pollard-rho walk on the `+-y` quotient class with deterministic 2-cycle escape using the standard random-mapping heuristic:
- **Assumptions**: (a) The escaped `TABLE_SIZE = 2^20` partition acts approximately uniformly across multipliers; (b) the low `DP_BITS = 88` bits act as an approximately independent `2^-88`-density DP predicate; (c) walk step counts follow the Rayleigh collision law with merger factor `sqrt(TABLE_SIZE / (TABLE_SIZE - 1))` and class scale `sigma_eff = sqrt(N / 2) * merger_factor`.
- **Limitations & Extrapolation**: No unconditional mixing proof for the escaped `+-y` quotient map at `N ~ 2^256` is claimed. The toy EC experiment (`r = 991`, `190/200` recoveries, `89` two-cycles escaped, `0` stuck) validates the negation canonicalization and 2-cycle escape mechanism, not production mixing or DP density at `2^256`.
- **Derived `lo_run` & Gate**: With `TAU_CAP = 6.0`, `DP_CAP_ENTRIES = 2^54`, `DP_RECORD_BYTES = 128` (`peak_mem_log2 = 61.000 <= 66.0`), `lo_run = 0.9973 >= 0.99`. Exact `FIX-U` gate `k_gate = 7213707198181816034` (`p_gate = 0.3910558507971523 < 0.45`) satisfies `p_gate * lo_run >= 0.39` and `(k_gate - 1)/2^64 * lo_run < 0.39`.

## 5. All-Inclusive Per-Leaf Instruction Ledger (Fully Itemized)
- `curve_2mul_1sqr_4add`: `2 * 160 + 132 + 4 * 24` = **`548` insns/leaf**.
- `batch_inv_M4096_amort`: `(3 * 4095 * 160 + 36,352) // 4096` = **`488` insns/leaf**.
- `canon_neg_y_12_and_2cycle_escape_4`: `12 + 4` = **`16` insns/leaf**.
- `route_h6_dp_only_amort`: **`144 * 2^-88` insns/leaf** (`+ 2 * 144 = 288` insns in `w_pre_post` for final collision reporting; verified live on `H(6, 2)`: `128` valid routed, `16` invalid filtered, `403` hops).
- `dp_check_and_table_load`: **`24` insns/leaf**.
- **Total**: **`1,076` scalar AArch64 insns/leaf (`1.076` ref units/leaf at `C = 1,000`)**.

## 6. Exact Total Expected Work & Comparison
- Computed **`e_total_log2 = 126.576106`** (including walk, cap overflows, setup/table work, DP record bytes).
- Claimed upper bound: **`126.65`** (**`0.0739` bits / `~5.3%` headroom**; beats accepted `126.8500` `b67af1f3` by **`-0.2000` bits**).

| Version | Negation Canonicalization & Escape | Insns / leaf | `e_total_log2` |
| --- | --- | --- | --- |
| `b67af1f3` (review) | Prior `+-y` DP rho | — | 126.8500 |
| **This (`rho-zeromul-escape-12665`)** | **Zero-`MUL` `REDC` + `12+4` insn escape + `M=4096`** | **1,076** | **126.5761** |

## 7. Reproducibility & Verification Commands
Run `python3 -B experiment.py` with `{"seed": 20261218}` on stdin to reproduce the `304/304` zero-`MUL` `REDC` & symmetric squaring checks, `M = 4,096` batch inversion verification, `H(6, 2)` `pack_rec32` routing check, real `a = -3` EC `+-y` negation-quotient toy run (`190/200` recoveries, `89` two-cycles escaped, `0` stuck), rational `FIX-U` gate, and itemized ledger (`1,076` insns/leaf -> `e_total_log2 = 126.576106 <= 126.65`).
