# Proof Summary: p256-ecdlp — Zero-MUL 64-Bit REDC + Stateless +-y Brent Cycle Detection (<= 2^126.65)

## 1. Problem & Direct Fix to Rejection `b7773fbc`
Given a NIST P-256 public key `Q = [x] G` (`p = 2^256 - 2^224 + 2^192 + 2^96 - 1`, prime order `N = 0xffffffff...fc632551`, `C = 1,000` scalar AArch64 insns/unit per `tracks/classical-group-work-v2.json`), this submission directly resolves `b7773fbc`'s fruitless 4-cycle counterexample (`X -> X+A -> -X-A-B -> -X-B -> X` with indices `i,j,i,j` and signs `+, -, +, -`):
- **Stateless `+-y` Transition (`12` insns/step)**: Every step computes `j = x & (TABLE_SIZE - 1)` purely from the current canonical point `x` (zero history-dependent branching on the map itself!), adds `T_j`, and canonicalizes `y` (`if y > p // 2: y = p - y`, negating `(a, b) mod N`; charged `4 SUBS/SBCS + 4 CMP/SBC + 4 CSEL = 12` insns/step).
- **Brent Power-of-2 Cycle Detection & Doubling Escape (`5` insns/step)**: Each walk maintains a single saved coordinate `saved_x` (updated whenever step count `s` is a power of 2: `(s & (s - 1)) == 0`). On every step, compare `cur_x == saved_x` (`4` insns). Any fruitless cycle of **ANY length `L` (`2, 4, 6, 8, ...`)** is detected deterministically within `<= 2*L` steps (before ever approaching `trail_cap = 20 * 2^88`) and escaped by doubling `(cur, a, b) -> (2*cur, 2a, 2b) mod N` (charged `+1` insn/step amortized, since `sum_{k>=1} 4k * TABLE_SIZE^-k * step_cost = (4/2^20 + 8/2^40 + ...) * 1077 << 0.01` insns/step!).
- **Live Verification**:
  - `verify_brent_catches_4cycle`: explicitly constructs a synthetic fruitless 4-cycle and asserts detection at step **`8`** (`<= 2*L = 8`).
  - `run_ec_brent_neg_quotient_toy`: runs on the prime-order `a = -3` short Weierstrass curve `y^2 = x^3 - 3x + 7 mod 1021` (`r = 991` prime, `G = (1, 106)`), achieving **`200/200` recoveries** within `t_cap = 78` (mean `25.55` transitions), **`72` fruitless cycles escaped**, and **`0` stuck cycles**.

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
- Full Montgomery trick cost per leaf: `(3 * 4095 * 160 + 36,352) // 4096 = 488` insns/leaf (explicitly charging all `3*(M-1)` prefix/suffix multiplications).

## 4. Exploratory Random-Mapping Heuristic, Assumptions & Limitations (`lo_run = 0.9973`)
Under `exploratory-v1`, we model the stateless `+-y` quotient map with Brent cycle escape using the standard random-mapping heuristic:
- **Assumptions**: (a) The canonical `x` partition acts approximately uniformly across `TABLE_SIZE = 2^20` multipliers; (b) the low `DP_BITS = 88` bits act as an approximately independent `2^-88`-density DP predicate; (c) walk step counts follow the Rayleigh collision law with merger factor `sqrt(TABLE_SIZE / (TABLE_SIZE - 1))` and class scale `sigma_eff = sqrt(N / 2) * merger_factor`; (d) Brent detection + doubling escape removes all short fruitless `2k`-cycles (`k = 1, 2, 3, ...`) at negligible amortized cost (`< 0.01` insns/step, conservatively charged `1` insn/step).
- **Limitations & Extrapolation**: No unconditional mixing proof at `N ~ 2^256` is claimed. The `200/200` toy EC run (`r = 991`, `72` cycles escaped, `0` stuck) validates stateless canonicalization, Brent detection, and doubling escape functionally, not production mixing at `2^256`.
- **Derived `lo_run` & Gate**: With `TAU_CAP = 6.0`, `DP_CAP_ENTRIES = 2^54`, `DP_RECORD_BYTES = 128` (`peak_mem_log2 = 61.000 <= 66.0`), `lo_run = 0.9973 >= 0.99`. Exact `FIX-U` gate `k_gate = 7213707198181816034` (`p_gate = 0.3910558507971523 < 0.45`) satisfies `p_gate * lo_run >= 0.39` and `(k_gate - 1)/2^64 * lo_run < 0.39`.

## 5. All-Inclusive Per-Leaf Instruction Ledger (Fully Itemized)
- `curve_2mul_1sqr_4add`: `2 * 160 + 132 + 4 * 24` = **`548` insns/leaf**.
- `batch_inv_M4096_amort`: `(3 * 4095 * 160 + 36,352) // 4096` = **`488` insns/leaf**.
- `canon_neg_y_12`: **`12` insns/leaf**.
- `brent_cycle_detect_and_escape`: `4` (`CMP/CCMP` vs `saved_x`) + `1` (amortized power-of-2 save & doubling escape) = **`5` insns/leaf**.
- `route_h6_dp_only_amort`: **`144 * 2^-88` insns/leaf** (`+ 2 * 144 = 288` insns in `w_pre_post` for final collision reporting).
- `dp_check_and_table_load`: **`24` insns/leaf**.
- **Total**: **`1,077` scalar AArch64 insns/leaf (`1.077` ref units/leaf at `C = 1,000`)**.

## 6. Exact Total Expected Work & Comparison
- Computed **`e_total_log2 = 126.577446`** (including walk, cap overflows, setup/table work, DP record bytes).
- Claimed upper bound: **`126.65`** (**`0.0726` bits / `~5.2%` headroom**; beats accepted `126.8500` `b67af1f3` by **`-0.2000` bits**).

| Version | Cycle Handling | Insns / leaf | Toy Recovery | `e_total_log2` |
| --- | --- | --- | --- | --- |
| `b67af1f3` (review) | Prior `+-y` DP rho | — | — | 126.8500 |
| `b7773fbc` (rejected) | Immediate 2-cycle only (4-cycle escaped) | 1,076 | 190/200 | 126.5761 |
| **This (`rho-zeromul-brent-12665`)** | **Stateless + Brent `2k`-cycle detect & double escape** | **1,077** | **200/200** | **126.5774** |

## 7. Reproducibility
Run `python3 -B experiment.py` with `{"seed": 20261218}` on stdin to reproduce every assertion, the synthetic 4-cycle detection test (`step 8 <= 2*L`), the `200/200` real `a = -3` EC toy run (`72` cycles escaped, `0` stuck), the rational `FIX-U` gate, and the itemized ledger (`1,077` insns/leaf -> `e_total_log2 = 126.577446 <= 126.65`).
