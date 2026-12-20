# Self-Contained Derivations of `D_SITES`, `E_FIX`, `D_YGEN`, `D_BATCH`, Lemma R (`D_LAB_SYM/2`), `NWIN`, 4-Strip `KB_C132`, Monotone `S2_OVF_MAX`, `PAIRM_L2` (L2 + Schmidt), `MUL_F128` 18-Slot Error Bounds, Fused `bwd`, and `OVF_CHAIN_VISITS`

This companion proof makes every quantitative premise in `certificate.py` self-contained without relying on external accepted claims. Assembly references are to the restored sources in `runtime.json` and `runtime2.json`, and every constant matches `certificate.py`.

Throughout, `p = 2^256 - C0` with `C0 = 2^32 + 977`, `r = |G|` (secp256k1 prime order, `r < p`), `BETA_P` satisfies `BETA_P^2 + BETA_P + 1 == 0 (mod p)`, `TWB = 2 / (r - 1)`, `L_CHAIN = YROUNDS * YPC = 15887 * 33 = 524,271`, `MX = 60`, `Q2 = MX * L_CHAIN = 31,456,260`, `QP = Q2 / 2 = 30 * L_CHAIN = 15,728,130`, `CH = 2^21 = 2,097,152`, `B_CAP = 2^25 - 1`, `CHK = 2`, and `FIX_BATCH = 210 * CH = 440,401,920`.

---

## 1. Batch-Kernel Exceptional Events (`D_SITES`, `D_YGEN`, `D_BATCH`) and Metered Fixup Expectation (`E_FIX`, `FIXUPS`, `EF_Q`, `d_f`)

### 1.1 Exhaustive Macro Inventory of `fwd` and `bwd`

For a fixed pool 60-tuple `(X_0, ..., X_59)` (`10` hexads of 3 pairs `(X_(2q), X_(2q+1))`, `q in {0..29}`) and chunk of `n <= CH` points `Y_0, ..., Y_{n-1}`, `kernels/ytransport.s:ychunk` executes:
1. **`ycoin` (`ytransport.s`):** draws fresh `rho` uniform in `[1, r)` (outside `COIN_FAIL_PH13`) after `ybank_seal`, independent of `X`, all `Y_u`, and slice `s(Y)`.
2. **`fwd` (`leaf.s`, `FWD60_ONE`):** per `(Y_u, h in {0..9})`, sums `A(Y_u)^6`, `G_SUB_CONST`, and 12 `K6_32`/`K6_8` rows via **10 `LKFOLD4` (`BLK`)/`Y`**, then accumulates `acc_s * Q_s` via `P1X` (**30 `SHX`, 10 `FDX`/`Y`**).
3. **`fe_inv` (`secp_fe.s`):** inverts `acc_{10n} = rho * prod Q_j mod p` via strictly branchless single-path conjugated `SQ_RAW` unrolled `fe_inv` (`11,286` insns; `0` data-dependent branches across all `56,002` insns).
4. **`bwd` (`leaf.s`, `2x E60`):** sweeps `Y`s in reverse. Per `Y`: `PAIR7C`/`PAIR7C_I` unpacks `inv(Q_0..Q_9)` via own-call `FDX_UB` (`WLT[9]`) and `inv_acc` via checked `FDX_B` (**30 `SHX`, 10 checked `FDX_B` + 10 `FDX_UB`**); `15*R_PAIR` (`WLT[2]`) evaluates `R_0..R_29`; `10*SPLIT3_BODY` yields `inv(P_0..P_29)` (**30 `SHX`**, `30` `FDX_U` `WLT[3]`, `FIX_EXTRA["SHX"] = 18`); `30*C1BSPLIT_BDAY` forms borrow-free `D_(2q+1) = A(Y_u) - A_(2q+1)` (`0` `FS` sites outside `D_WRAP_CHAIN`) and `z_(2q), z_(2q+1)` (**90 `SHX`**, `WLT[0..1]`); and `60` `EO_INC`/`NETK_Z` incidences run `SQ_TBL`, 5-bank `Z_TRIG`, `5` unchecked `madd` folds (`WLT[4..8]`), all-positive `F_fast`/`MUL_F128`, and `H_ACT_0/1/2` `ST64B`/`CAS`/`STP`.

Counting metered `SD` sites per `Y` gives `SHX = 180`, `FDX = 20` (exact checked), `FS = 0`, `BLK = 10` (`sum = 210`, `FIX_BATCH = 210*CH = 440,401,920`).

### 1.2 Exact Macro Analysis: Overflow Defects (`SITES`) vs. Metered Fixups (`FIXUPS`)

**First-defect union principle.** Order all arithmetic steps chronologically. When bounding the probability that step `k` is the **first** step to suffer an exceptional event (zero denominator, `yround` defect, non-canonical inverse, or `SHX`/`FDX` carry drop), every earlier step `j < k` executed cleanly, so every 256-bit input to step `k` lies in `[0, 2^256)` and equals its exact field residue mod `p`:

1. **`LKFOLD4` (`leaf.s`, `BLK`, `0` defects, `FIX_LK7 = 21*C0*2^192`):**
   `FWD60_ONE` sums 14 terms (`A(Y)^6, G_SUB_CONST < p`, 12 `K6_32`/`K6_8` rows `< 2^256`; sum `< 14*2^256`) into `(low, c)` with `0 <= low < 2^256`, `0 <= c <= 13`. Let `U = low + c*2^256 == clean (mod p)`, `clean in [0, p)`.
   - *Zero overflow:* `a = (s + c*C0) mod 2^64` (`c*C0 <= 13*C0 < 2^64`, so `a < s` iff `s + c*C0 >= 2^64`). On wrap, `subs/adcs/adcs` propagates `+1`, and if limb 3 wraps (`hs`), adds `C0` to `a`; since wrap implies `a < 13*C0`, `a + C0 < 14*C0 << 2^64` never overflows (`0` entries in `SITES`).
   - *Fixup cardinality:* `U = clean + k*p` gives `low + c*C0 = clean + (k - c)*p < 2*p`, so `k - c in {0, 1}`. Either `k = c` (`clean mod 2^64 < c*C0`) or `k = c + 1` (`clean < (c + 1)*C0`), covering `<= 14*C0*2^192 < 21*C0*2^192 = FIX_LK7` residues. (`R_PAIR` uses unchecked `madd`, `WLT[2]`.)

2. **Borrow-free `A(Y) - A_(2q+1)` (`0` defects outside `D_WRAP_CHAIN`, `0` `FS` sites):**
   Phase-0 mining enforces `A_(2q+1) < 2^246` (`K_MINE_FILT = 10`), and `ytransport.s:yconsume` skips every slice with `s_hi = (x_Y^3 mod p) >> 212 < 2^34`. On every active slice `s_hi >= 2^34`, `x_Y^3 mod p >= 2^246`; outside the exact `6` curve points with `x_Y^3 mod p in [p - 7, p)` (`A = 1`, `x^3 = p - 6`, `y = +-1`, charged in `D_WRAP_CHAIN = 6*L_CHAIN/(r - 1) <= 2^-234.4` inside `D_BATCH`), `A(Y) = (x_Y^3 mod p) + 7 >= 2^246 > A_(2q+1)`, so `subs/sbcs/sbcs/sbc` never borrows (`P_FS_BORROW = 0`, `FIX_SITES_Y["FS"] = 0`).

3. **Unchecked `EO`/`PAIR7C`:** `EO_INC` uses 5 unchecked 1-insn `madd` folds (`WLT[4..8]`, `0` metered `SD` sites); `PAIR7C`/`PAIR7C_I` uses own-call `FDX_UB` on `inv(Q_h)` (2-branch envelope `M_env`, `WLT[9]`) and checked `FDX_B` on `inv_acc` (`D_WLT <= 2^-22.4263`, `D_M = 86,400`, `D_M_MAX = 103,680`, `success.md` §7.4).

4. **`SHX` (`leaf.s`, defect `SHX_BAD = 2^64 * 2^33 = 2^97`, fixup `FIX_ROW = C0*2^192`):**
   Given a 256-bit input `U = (a, p_1, q_2, d) in [0, 2^256)`, `SHX` computes `2^64*U mod p` as `l = (d*C0) mod 2^64`, `h = floor(d*C0/2^64) < C0`, and `(a + h, p_1, q_2)` with carry propagation via `adds/adcs/adcs`.
   - *Overflow defect (`SHX_BAD = 2^97`):* the carry out of `adcs \q, \q, xzr` is dropped iff **all three** hold simultaneously: (i) `p_1 = 2^64 - 1` (1 choice), (ii) `q_2 = 2^64 - 1` (1 choice), and (iii) `a >= 2^64 - h` (`h = floor(d*C0/2^64)` choices for each `d in [0, 2^64)`). Summing over all `d in [0, 2^64)` gives the exact integer count of overflowing `U in [0, 2^256)`:
     $$N_{\text{SHX}} = \sum_{d=0}^{2^{64}-1} \left\lfloor \frac{d \cdot C_0}{2^{64}} \right\rfloor = \frac{(2^{64} - 1)(C_0 - 1) + \gcd(2^{64}, C_0) - 1}{2} < 2^{63} C_0 < 2^{96} < 2^{97} = 2^{64} \cdot 2^{33} = \text{SHX\_BAD}$$
     (verified exactly in `math_checks.py`; `SHX_BAD / N_SHX > 3.9999`). Because every `U in [0, 2^256)` determines a unique residue `U mod p`, and at the `s`-th `SHX` (`s in {0, 1, 2}`) of `P1X`, `PAIR7C`/`PAIR7C_I`, `SPLIT3_BODY`, or `C1BSPLIT_BDAY` we have `U == 2^(64*s) * V (mod p)` with `2^(64*s)` invertible mod `p`, at most `N_SHX < SHX_BAD` residues of `V mod p` trigger overflow per branch; `SPLIT3_BODY` uses `V in {r, r_drop}` (`r_drop == r - 2^128 mod p`), union `< 2*SHX_BAD` residues/site. Charged `mult = 72` (`2 * 36` preimages) on every `SHX` site globally excludes it from Lemma V/`U_2up`; `FIXUPS` `SHX` `mult = 72` covers 2-branch fixups.
   - *Fixup cardinality (`FIX_ROW = C0*2^192`):* the fixup branch (`b.lo 9f` not taken) executes iff `a + h >= 2^64`, requiring `a >= 2^64 - C0`. Counting both canonical `U = U_clean < p` (`(2^192 - 1)*C0` residues) and non-canonical `U = U_clean + p < 2^256` (`<= C0` residues with `U_clean < C0`) gives at most `C0*2^192 = FIX_ROW` residues of `V mod p` (`2x` for the two `SPLIT3` branches, inside `mult = 72`).

5. **`FDX` (`leaf.s`, defect `FOLD_BAD = 2^66 * C0`, fixup `FIX_FOLD = (2^66 + 1)*2^128*C0`):**
   In `P1X` and `PAIR7C`/`PAIR7C_I` `inv_acc` (checked `FDX_B`; `PAIR7C`/`PAIR7C_I` `inv(Q_h)` uses unchecked `FDX_UB`, `WLT[9] = (36, 2^66 + 1, 2)`, two-branch envelope `E_bad_Q(Y) = {r mod 2^128 < (2^66 + 1)*C0}`: false => outputs `r` deterministically, true => output in `{r, r_drop}` with `r_drop == r - 2^128 mod p`; `SPLIT3_BODY` uses unchecked `FDX_U`, `WLT[3]`), `RF` + three `RA`/`RA4` rows form the exact integer sum `S = sum_{k=0}^3 a_k * U_k` of four `64 x 256`-bit products (`a_k < 2^64`, `U_k < 2^256`). Thus `S <= 4*(2^64 - 1)*(2^256 - 1) < (2^66 - 4)*2^256`. Writing `S = L + T*2^256` with `L = (e, f, y, z) in [0, 2^256)` and `T = i + j*2^64`, we have `0 <= T < 2^66 - 4`, hence `j <= 3`. Therefore:
   - In `RA`/`RA4`, `adc \j, \y, xzr` never overflows (`j <= 3`).
   - In `FDX`, `madd \h, \j, x4, \h` computes `floor(i*C0/2^64) + j*C0 <= 4*C0 - 1 < 2^35 << 2^64`, so `(l, h)` equals the exact 128-bit product `T * C0 < 2^66 * C0 < 2^99`.
   Let `S == clean (mod p)` with `clean in [0, p)` and `S = clean + q*p = clean + q*2^256 - q*C0`. Then `L + T*C0 = clean + (q - T)*p`. Because `0 <= L + T*C0 < 2^256 + 2^99 < 2*p`, we have `q - T in {0, 1}`.
   - *Overflow defect (`FOLD_BAD = 2^66 * C0`):* `FDX` drops a carry out of `adc \z, \z, xzr` iff `L + T*C0 >= 2^256`. If `q = T`, `L + T*C0 = clean < p < 2^256` (no overflow). If `q = T + 1`, `L + T*C0 = clean + p = clean + 2^256 - C0`, so `L + T*C0 >= 2^256` implies `clean >= C0`, while `L < 2^256` implies `clean = L - 2^256 + (T + 1)*C0 < (T + 1)*C0 <= 2^66 * C0`. Hence `clean in [C0, 2^66 * C0)`, which has strictly fewer than `2^66 * C0 = FOLD_BAD` residues in `[0, p)`.
   - *Fixup cardinality (`FIX_FOLD = (2^66 + 1)*2^128*C0`):* the fixup branch (`b.lo 9f` not taken) runs iff `(L mod 2^128) + T*C0 >= 2^128`. If `q = T`, `L = clean - T*C0`, so `(L mod 2^128) + T*C0 >= 2^128` iff `clean mod 2^128 < T*C0 < 2^66*C0`. If `q = T + 1`, `clean < (T + 1)*C0 <= 2^66*C0` (already inside `clean mod 2^128 < 2^66*C0`). Across the `2^128` blocks of size `2^128` covering `[0, p)`, there are at most `2^128 * 2^66 * C0 < (2^66 + 1)*2^128*C0 = FIX_FOLD` residues `clean in [0, p)`.

### 1.3 Exact Correspondence Table (`SITES`, `FIXUPS`) and Fiber Multiplicities

For any fixed residue `c in F_p` (outside zero denominators `D_j = 0`), the hit probability per site is `<= mult/(r - 1)`: `rho`-blinded sites (`rho -> rho*u, rho^-1*u mod p` injective on `[1, r)`) have fiber `<= 1`; sextic `Q_h`/`1/Q_h` (deg 6 in `y_Y^2`) have fiber `<= 36`; single-difference `D_(2q+1)` has fiber `<= 6`; unchecked `R_PAIR` (deg 4, `<= 24`), `SPLIT3_BODY` `FDX_U` (deg 2, `<= 12`), and 5 `EO_INC` `madd`s sit in Lemma V (`WLT[2..8]`, `0` `SD` sites). Exact 1-to-1 correspondence between `leaf.s`, `SITES`, and `FIXUPS`:

| # | Kernel macro (`leaf.s`) | Clean operand | Per-chain count | True fiber | Charged `mult` | `SITES` defect bound | `FIXUPS` trigger bound |
|---|---|---|---|---:|---:|---|---|
| 1 | `FWD60_ONE` (`10 LKFOLD4`) | `Q_0..Q_9` (deg 6 in `A`) | `10*L_CHAIN` | `<= 36` | `36` | `0` (exact, `c <= 15`) | `FIX_LK7 = 21*C0*2^192` |
| 2 | `P1X` (`30 SHX`, `10 FDX`) | `2^(64k) acc_s`, `acc_{s+1}` | `30, 10 * L_CHAIN` | `<= 1` | `72/36` | `SHX_BAD`, `FOLD_BAD` | `FIX_ROW`, `FIX_FOLD` |
| 3 | `PAIR7C`/`PAIR7C_I` (`30 SHX`, `10 FDX_B` + `10 FDX_UB`) | `inv_acc` (`<= 1`), `inv(Q_h)` (`<= 36`) | `30, 10*L_CHAIN` checked | `<= 1 / 36` | `72/36` | `SHX_BAD`, `FOLD_BAD` | `FIX_ROW`, `FIX_FOLD` |
| 4 | `SPLIT3_BODY` (`30 SHX`, zero-spill) | `2^(64k) inv(Q_h)` | `30 * L_CHAIN` | `<= 36` | `72` | `SHX_BAD` | `FIX_ROW` |
| 5 | `C1BSPLIT_BDAY` (`0 FS`, `90 SHX`) | `2^(64k) D_(2q+1)` | `90 * L_CHAIN` | `<= 6` | `72` | `SHX_BAD` | `FIX_ROW` |

Hence `D_SITES_tight = L_CHAIN*(3840*SHX_BAD + 380*FOLD_BAD)/(r - 1)` (+1080 `SPLIT3` 2-branch), while `certificate.py` charges `D_SITES = L_CHAIN*(12960*SHX_BAD + 720*FOLD_BAD)/(r - 1) <= 2^-126.1862` (`> 3x` fiber slack).

### 1.4 `D_YGEN`, Strictly Branchless Single-Path `secp_fe.s` Ledger, 256-Chain Slack, `D_BATCH`, `E_FIX`, and `d_f`

1. **`D_YGEN = YROUNDS*(YPC + 34)/(r - 1)` & strictly branchless conjugated `SQ_RAW` `secp_fe.s`:**
   Every field macro/routine in `kernels/secp_fe.s` (`56,002` insns) is **exact mod `p`** and **strictly branchless** on all operand values: only **6** fixed-count loop/mode/tail branches exist in the entire file (`pointx_wordsm_m` tail `b`, `ybwd_chain_m` `b.ne`, `yround` mode `cbz` + fixed-count loops `b.ne`, verified statically in `bank_checks.py`). Conjugated `SQ_RAW` (`SQ_RAW_BODY_H = 38`, `SQ_RAW_CAN_BODY_H = 46`, `fe_sqr1_nc_h = 48`, callable wrappers `fe_sqr_r = 56`, `fe_sqr_f = 60`, fully unrolled `fe_inv = 11,286`), `2^58*y` affine-chain invariant (`CHAIN_SET = 2*GEN_MUL + 17*CHAIN_ADD + 18*95`), and all-positive `FFAST_STORE`/`S7` (`YR_WORDS_NEW = 1,165` incl. `emreg_odd` at `[Y_frame,#624]`) give exact input-independent single-path counts (`c_cold_deterministic`):
   - `fe_inv`: `11,286 = INV = INV_FAST = INV_MAX`.
   - `yround` fixed: `10 + 11,286 = 11,296 = YR_FIX = YR_FIX_FAST = YR_FIX_MAX`.
   - Ordinary block: `52,463 = YR_BLK = YR_BLK_FAST = YR_BLK_MAX`.
   - Mining block: `16,461 = YR_BLK_MINE = YR_BLK_MINE_FAST = YR_BLK_MINE_MAX`.
   Unioning chord-zero/`O` events over `YROUNDS` gives `D_YGEN <= 2^-235.9783`.

2. **`D_BATCH`, 256-chain `yround` slack, and `g_def`:**
   `D_BATCH = (CH/L_CHAIN)*(D_SITES + Q2*6*(C0+1)/(r-1) + D_PAIR_INVERSE_CHAIN + D_WRAP_CHAIN) + CH*D_YGEN <= 2^-124.1862`.
   - *Global `g_def = NODES*q1p*CHK*D_BATCH`:* any defect anywhere has a first origin, whose union over all `NODES*q1p*L_CHAIN` `(m, Y)` evaluations is `<= NODES*q1p*(D_SITES_tight + Q2*6*(C0+1)/(r-1) + D_PAIR_INVERSE_CHAIN + D_YGEN) <= g_def` (`CHK*CH/L_CHAIN = 8.0003 > 1`).
   - *Local expected-work & 256-chain `yround` coupling:* a `yround` defect poisons `<= 256` chains (`<= 256*L_CHAIN` chunks), yielding effective per-leaf chunk-defect rate `D_eff := (CH/L_CHAIN)*(D_SITES_tight + Q2*6*(C0+1)/(r-1) + D_PAIR_INVERSE_CHAIN) + 256*CH*D_YGEN`. Since `255*CH*D_YGEN < 2^-206.9` is `> 2^82`-fold smaller than the fiber slack `(CH/L_CHAIN)*D_SITES_slack > 2^-124.7`, `D_eff < D_BATCH` (`math_checks.py`), and `(L_CHAIN/CH)*D_eff*FIX_BATCH < CHK*D_BATCH*FIX_BATCH`.

3. **Expected fixups `E_FIX`, `EF_Q`, and slice-averaged meter tail `d_f`:**
   Each `SD` adds `C0 = 2^32 + 977` and `ychunk` increments `(meter_lo, meter_hi)` by `x >> 32` (`DELTA_F = 2^100`, stop threshold `DELTA_F - 2*FIX_BATCH`, `FIX_BATCH*C0 < 2*FIX_BATCH*2^32`, `c_meter_guard`). Given `(X in G_X, I_alpha = 1)`, decompose slice `s`'s `SD` triggers on `G_def^c` as `Z_s = Z_s^{(in)} + Z_s^{(out)}`:
   - `Z_s^{(in)}`: `alpha`'s two chains have `<= 2*L_CHAIN < CH` points (`< FIX_BATCH` sites, `< 2*FIX_BATCH` meter; `+ 2*FIX_BATCH` stop guard `< 4*FIX_BATCH << 34*FIX_BATCH`); greedy chunking gives `#chunks <= 1 + 2*floor(T/(CH+1)) <= 31` (`E[#chunks] < 2 = CHK`).
   - `Z_s^{(out)}` (zero assumed independence of `P1X` from `alpha`!): for every **`rho`-blinded site** of a non-`alpha` point `Y'`, condition on `(I_alpha = 1, X, all Y, sealed B_DATA order)` — fresh post-seal `rho in [1, r)` gives `P(SD | ...) <= bad/(r-1) <= 36*bad/(r-1)` pointwise under every schedule; for every **unblinded site**, `Y'` lies outside `B_in` and is independent of `(I_alpha, s(Y_1))`, giving `<= bad*mult/(r-1)`. Summing over all `2^44` slices gives `sum_s M_s < 2^44 * q1p * E_FIX`. With `P(s(Y_1) = s | I_alpha = 1, X) <= SLF / 2^44` and `256*4*31*FIX_BATCH` reserve for `K_aff` (`c_phi_ovf_small`), slice-averaged Markov yields `P(meter_{s(Y_1)} > DELTA_F - 2*FIX_BATCH, G_def^c | I_alpha = 1, X) <= SLF*q1p*EF_Q`, and adding `SLF*q1p*CHK*D_BATCH` gives `d_f <= 2^-50.0080`.

---

## 2. Lattice Lemma (`KB`) and Quantitative Minimal-Representative Lemma R (`lemma_r`, `D_LAB_SYM`)

### 2.1 Self-Contained Proof of the Lattice Lemma

Define the 2D lattice `Lam := {(v, u) in Z^2 : u == BETA_P * v (mod p)}`, which has determinant `p`. Let `FA = 0x114ca50f7a8e2f3f657c1108d9d44cfd9` and `FB = 0xe4437ed6010e88286f547fa90abfe4c3`. Direct integer arithmetic (`math_checks.py` and `certificate.py`) verifies:
$$0 < \text{FB} < \text{FA}, \quad \text{FA}^2 - \text{FA}\cdot\text{FB} + \text{FB}^2 = p, \quad \text{FB}\cdot\beta \equiv \text{FA} - \text{FB} \pmod{p}, \quad (\text{FA} - \text{FB})\cdot\beta \equiv -\text{FA} \pmod{p}.$$
Hence `w_1 = (FB, FA - FB)` and `w_2 = (FA - FB, -FA)` lie in `Lam`, with `|det(w_1, w_2)| = |FB*(-FA) - (FA - FB)^2| = FA^2 - FA*FB + FB^2 = p`, so `{w_1, w_2}` is a `Z`-basis of `Lam`. The fundamental parallelogram `P_0 = [0, 1)*w_1 + [0, 1)*w_2` has area `p` and axis-aligned bounding box:
- `v`-span: `[0, FB + (FA - FB)) = [0, FA)` (width **`FA`**),
- `u`-span: `[-FA, FA - FB)` (height **`2*FA - FB`**).

For any half-open axis-aligned rectangle `R = [v_0, v_0 + a) x [u_0, u_0 + b)` (`a, b >= 0`), the translates `{z + P_0 : z in Lam cap R}` are pairwise disjoint of area `p` and all lie inside `[v_0, v_0 + a + FA) x [u_0 - FA, u_0 + b + FA - FB)` of area `(a + FA)*(b + 2*FA - FB)`. Comparing areas yields the **Lattice Lemma**:
$$|\Lambda \cap ([v_0, v_0 + a) \times [u_0, u_0 + b))| \le \frac{(a + \text{FA})(b + 2\,\text{FA} - \text{FB})}{p}.$$

### 2.2 Minimal-Representative Region `R_M` and Cross-Section Functions `g(v)` and `h(u)`

For `v in [1, p)`, set `u = BETA_P * v mod p in [1, p)` and `w = BETA_P^2 * v mod p = (-v - u) mod p`. Since `v, u, w` are distinct (`p` prime, `BETA_P != 1`), `v + u != p`; thus `w = p - v - u` if `v + u < p`, and `w = 2p - v - u` if `v + u > p`. Therefore `v = min(v, u, w)` iff `(v, u) in R_M := T_1 U T_2`, the disjoint union of two open triangles in `[0, p)^2`:
$$T_1 := \{(v, u) \in [0, p)^2 : v < u < p - 2v\}, \qquad T_2 := \{(v, u) \in [0, p)^2 : \max(v, p - v) < u < \min(p, 2p - 2v)\}.$$

Define the vertical cross-section length `g(v) := |{u in [0, p) : (v, u) in R_M}|` and horizontal cross-section length `h(u) := |{v in [0, p) : (v, u) in R_M}|` explicitly on `[0, p]`:

1. **Vertical cross-section `g(v)` (`v in [0, p]`):**
   - `len_1(v) = max(0, p - 3v)` (nonempty for `0 <= v < p/3`),
   - `len_2(v) = max(0, min(p, 2p - 2v) - max(v, p - v))`, equal to `v` on `[0, p/2]`, `2p - 3v` on `[p/2, 2p/3]`, and `0` on `[2p/3, p]`.
   Summing `g(v) = len_1(v) + len_2(v)` gives the continuous piecewise-linear function:
   $$g(v) = \begin{cases} p - 2v, & 0 \le v \le p/3 \quad (\text{slope } -2), \\ v, & p/3 \le v \le p/2 \quad (\text{slope } +1), \\ 2p - 3v, & p/2 \le v \le 2p/3 \quad (\text{slope } -3), \\ 0, & 2p/3 \le v \le p \quad (\text{slope } 0). \end{cases}$$
   Therefore `g` is **`3`-Lipschitz** (`|g(v_1) - g(v_2)| <= 3*|v_1 - v_2|`), `max g = g(0) = p`, `g(v) = 0` for `v >= 2p/3`, and:
   $$\int_0^p g(v)\,dv = \frac{2}{9}p^2 + \frac{5}{72}p^2 + \frac{1}{24}p^2 = \frac{p^2}{3}.$$

2. **Horizontal cross-section `h(u)` (`u in [0, p]`):**
   - `len_1'(u) = min(u, (p - u)/2)` (`u` on `[0, p/3]`, `(p - u)/2` on `[p/3, p]`),
   - `len_2'(u) = max(0, min(u, p - u/2) - (p - u))` (`0` on `[0, p/2]`, `2u - p` on `[p/2, 2p/3]`, `u/2` on `[2p/3, p]`).
   Summing `h(u) = len_1'(u) + len_2'(u)` gives the continuous piecewise-linear function:
   $$h(u) = \begin{cases} u, & 0 \le u \le p/3 \quad (\text{slope } +1), \\ (p - u)/2, & p/3 \le u \le p/2 \quad (\text{slope } -1/2), \\ (3u - p)/2, & p/2 \le u \le 2p/3 \quad (\text{slope } +3/2), \\ p/2, & 2p/3 \le u \le p \quad (\text{slope } 0). \end{cases}$$
   Therefore `h` is **`3/2`-Lipschitz** (`|h(u_1) - h(u_2)| <= (3/2)*|u_1 - u_2|`), `h(0) = 0`, `max h = p/2`, and:
   $$\int_0^p h(u)\,du = \frac{1}{18}p^2 + \frac{7}{144}p^2 + \frac{9}{144}p^2 + \frac{1}{6}p^2 = \frac{p^2}{3}.$$

### 2.3 Derivation of `certificate.py:lemma_r(k, c_, w, vertical)` and `D_LAB_SYM`

In `kernels/leaf.s:EM_J` and `LJ0C_J`/`SLH_J`/`SLV_J`, after selecting the minimal orbit representative `v_min` (unique outside `3*D_WJ`, Section 3.1 below) with partner `u_min = BETA_P * v_min mod p`, the emitted 173-bit ordinary label (`p44 = ~p[61:18]`, dropping only the top 2 bits `p[63:62] in {0..3}`, which is a 4-strip coarsening of the full `(23, 18, 20, 20)` grid since `2^18 | 2^62`; exact `KB_173 = KB(173)` certified by `c9_kb` and Factor-96 `c9_kb_173`) depends on four truncated coordinates (using the exact Section 4.1 `F_fast` + 128-bit `MUL_F128` + 5-bank 192-bit `F_E1` error widths: `WH = 105`, `WL = 118`):
1. `H_hat(v_min) >> MH_A` (`k = 64`, `c_ = MH_A = 23`, 41 bits `q[63:23]`, vertical, error width `<= WH - 1 = 104`),
2. `~H_hat(u_min)[61:18]` (`k = 64`, `c_ = MH_B = 18`, 44 bits `p44`, horizontal — bounded by the 46-bit `2^18`-grid boundaries since `2^18 | 2^62`, error width `<= WH - 1 = 104`),
3. `L_hat(v_min) >> ML_V` (`k = 128`, `c_ = ML_V = 20`, 44 bits `d1`, vertical, error width `<= WL - 1 = 117`),
4. `L_hat(u_min) >> ML_U` (`k = 128`, `c_ = ML_U = 20`, 44 bits `d2`, horizontal, error width `<= WL - 1 = 117`).

Under the exact Lemma K sign convention (`q(x) - q_hat(x) in [e_lo, e_hi]` modulo `2^64`, i.e., `q_hat(x) = q(x) - e` with `e in [e_lo, e_hi]` of width `e_hi - e_lo <= w`), since `2^c_` divides `2^64` (so any mod-`2^64` wrap of `L_hat` coincides with a multiple of `2^c_`), two distinct evaluations of `x` can fall on opposite sides of a bin boundary `B_j = j * 2^c_` (`0 <= j <= M := 2^(k - c_)`, i.e., `N_ := M + 1` boundaries) only if `q(x) - e_hi < B_j <= q(x) - e_lo`, i.e., `B_j + e_lo <= q(x) < B_j + e_hi`. For integer `x`, this is equivalent to `ceil((B_j + e_lo)*p / 2^k) <= x < ceil((B_j + e_hi)*p / 2^k)`. By `ceil(a + b) - ceil(a) <= ceil(b)`, the interval length satisfies `l_j <= ceil((e_hi - e_lo)*p / 2^k) <= ceil(w*p / 2^k) <= w * ceil(p / 2^k) =: l`, so every bad `x` at boundary `j` lies in `[t_j, t_j + l)`, where:
- `t_0 = 0` (clamped at `0` since `e_lo < 0 < e_hi`),
- `t_j = ceil((j * 2^c_ + e_lo) * p / 2^k)` for `1 <= j <= M`.

Set **`P_ := p >> (k - c_) = floor(p / M)`**. In all four calls (`c_ >= 18`, `|e_lo| <= 59 < 2^c_`, `M >= 2^41`), we have `0 < t_1 < ... < t_M <= p`, `t_M > 2p/3`, and for every `1 <= j <= M - 1`:
$$t_{j+1} - t_j = \left\lceil \frac{((j+1)2^{c\_} + e_{\rm lo})p}{2^k} \right\rceil - \left\lceil \frac{(j 2^{c\_} + e_{\rm lo})p}{2^k} \right\rceil \ge \left\lfloor \frac{p}{M} \right\rfloor = P\_,$$
using `ceil(x + y) - ceil(x) >= floor(y)`. Thus the `M - 1` intervals `[t_j, t_j + P_)` (`1 <= j <= M - 1`) are **pairwise disjoint subsets of `[0, p]`**, so `(M - 1) * P_ <= p`.

**Step A (Lipschitz Riemann-sum bound on `sum_{j=0}^M f(t_j)`):**
For any `L`-Lipschitz function `f` on `[0, p]` (`f = g` with `L = 3`, or `f = h` with `L = 3/2`) and each `1 <= j <= M - 1`, `f(t_j) - f(x) <= L*(x - t_j)` on `[t_j, t_j + P_]`. Integrating over `[t_j, t_j + P_]` gives:
$$P\_ f(t_j) - \int_{t_j}^{t_j + P\_} f(x)\,dx \le \int_0^{P\_} L u\,du = \frac{L}{2} P\_^2 \implies f(t_j) \le \frac{1}{P\_} \int_{t_j}^{t_j + P\_} f(x)\,dx + \frac{L}{2} P\_.$$
Summing over `j = 1, ..., M - 1` (disjoint subintervals of `[0, p]` with `(M - 1)*P_ <= p`) and adding the two endpoints `j = 0` and `j = M` (`t_M > 2p/3`):
- For `g` (`L = 3`, `g(0) = p`, `g(t_M) = 0`):
  $$\sum_{j=0}^{M} g(t_j) \le p + \frac{1}{P_-}\int_0^p g(v)\,dv + \frac{3}{2} p + 0 = \frac{p^2}{3 P_-} + \frac{5}{2} p < \frac{p^2}{3 P_-} + 3(p + P_-).$$
- For `h` (`L = 3/2`, `h(0) = 0`, `h(t_M) = p/2`):
  $$\sum_{j=0}^{M} h(t_j) \le 0 + \frac{1}{P_-}\int_0^p h(u)\,du + \frac{3}{4} p + \frac{1}{2} p = \frac{p^2}{3 P_-} + \frac{5}{4} p < \frac{p^2}{3 P_-} + \frac{3}{2}(p + P_-).$$

**Step B (Two-rectangle covering of each strip in `R_M` + Lattice Lemma):**
- *Vertical strip `v in [t_j, t_j + l)` (`vertical == 1`):*
  - `(v, u) in T_1` (`v < u < p - 2v`) implies `t_j < u < p - 2*t_j`, of length `b_{j,1} = max(0, p - 3*t_j) = len_1(t_j)`.
  - `(v, u) in T_2` (`max(v, p - v) < u < min(p, 2p - 2v)`) implies `max(t_j, p - t_j - l) < u < min(p, 2p - 2*t_j)`, of length `b_{j,2} <= len_2(t_j) + l`.
  Hence `b_{j,1} + b_{j,2} <= g(t_j) + l < g(t_j) + 8*l`. Applying the Lattice Lemma to each of the two rectangles and summing over `j = 0, ..., M` (`N_ = M + 1` strips) yields:
  $$|\Lambda \cap R_M \cap \text{strips}| \le \sum_{j=0}^{M} \frac{(l + \text{FA})(b_{j,1} + b_{j,2} + 2(2\,\text{FA} - \text{FB}))}{p} \le \frac{l + \text{FA}}{p}\left(\frac{p^2}{3 P_-} + 3(p + P_-) + N_-(8l + 2(2\,\text{FA} - \text{FB}))\right) =: b_{\text{vert}}.$$
- *Horizontal strip `u in [t_j, t_j + l)` (`vertical == 0`):*
  - `(v, u) in T_1` (`0 < v < min(u, (p - u)/2)`) implies `0 < v < min(t_j + l, (p - t_j)/2)`, of length `a_{j,1} <= len_1'(t_j) + l`.
  - `(v, u) in T_2` (`p - u < v < min(u, p - u/2)`) implies `p - t_j - l < v < min(t_j + l, p - t_j/2)`, of length `a_{j,2} <= len_2'(t_j) + 2*l`.
  Hence `a_{j,1} + a_{j,2} <= h(t_j) + 3*l < h(t_j) + 4*l`. Applying the Lattice Lemma to both rectangles per strip and summing over `j = 0, ..., M` yields:
  $$|\Lambda \cap R_M \cap \text{strips}| \le \sum_{j=0}^{M} \frac{(a_{j,1} + a_{j,2} + 2\,\text{FA})(l + 2\,\text{FA} - \text{FB})}{p} \le \left(\frac{p^2}{3 P_-} + \frac{3}{2}(p + P_-) + N_-(4l + 2\,\text{FA})\right)\frac{l + 2\,\text{FA} - \text{FB}}{p} =: b_{\text{horiz}}.$$

These two expressions are verbatim `certificate.py:lemma_r(k, c_, w, vertical)`. Finally, a uniform point `P in G \ {O}` has `(r - 1)/6` equally likely `mu_6`-orbits, each with a unique minimal `x`-coordinate `v_min in R_M`, and each `v in R_M` accounts for `3 * m(v)` points in `G \ {O}` (one in each of the 3 `phi`-orbit positions `i in {0, 1, 2}` and 6 `(sgn, t)` leaf slots `r_ in {0..5}` corresponding to `ERRH18[r_][i], ERRL18[r_][i]`), where `m(v) = 1 + chi(v^3 + 7) in {0, 2}` identically on `F_p`. Summing colliding pairs `{L_1, L_2}` across all `6 x 6 = 36` leaf pairs `(r_1, r_2)` of an unordered incidence pair averages uniformly over all `18 x 18 = 324` quadruples `(r_1, i_1, r_2, i_2)` (`WH324` mean `64.01`, `WL324` mean `74.01`), giving aggregate collision boundary rate:
$$D_{\text{LAB\_SYM}} = \frac{1}{108(r - 1)}\sum_{r_1,r_2 \in \{0..5\}}\sum_{i_1,i_2 \in \{0,1,2\}}\sum_{k=1}^4 b_k(r_1,i_1,r_2,i_2) + D_{\text{LAB\_HW\_ERR}} \le 2^{-11.3051}.$$
Furthermore, `certificate.py:c_dlab324_ge_single` verifies that every single leaf slot `r_ in {0..5}` has `D_LAB_SINGLE(r_) <= 2^-11.6070 <= D_LAB_SYM`, so `D_LAB_SYM` also validly upper-bounds single-leaf boundary probabilities in `W_ELL` and `PAIRM_L2` (`_L2_BND`).

---

## 3. Exact Derivation of `NWIN` (`D_WJ`) and 4-Strip Canonical 132-Bit Bucket Density (`KB_C132`, `S2_OVF_MAX`)

### 3.1 Term-by-Term Derivation of `NWIN` (`certificate.py`)

For `v in [1, p)`, `u = BETA_P * v mod p`, `w = BETA_P^2 * v mod p`, let `H(x) := floor(2^64 * x / p)` and `m = 2^64`. In `kernels/leaf.s:LJ0C`/`SLH`/`SLV`, the Section 4.1 approximations `h_0 = H_hat(v)` and `h_1 = H_hat(u)` satisfy (exact minus approx convention):
$$H(v) - h_0 \equiv e_0 \pmod{m}, \quad H(u) - h_1 \equiv e_1 \pmod{m}, \quad e_0, e_1 \in [\text{ELO}, \text{EHI}] = [-69, 37],$$
i.e., `h_0 == H(v) - e_0`, `h_1 == H(u) - e_1 (mod m)`, and exact `h_2 = (-h_0 - h_1) mod m` via the 3-insn 2-torus `argmax` identity `t := (2*h_0 + h_1) mod m == (h_0 - h_2) mod m => (t > h_0 <=> h_0 < h_2)` (exact on all `2^128` `(h_0, h_1)`, `h_2 = (h_0 - t) mod m` on taken branches; point reflection `iota(v, u) = (p - v, p - u)` maps `R_M^{max} = iota(R_M)` with `g_{max}(v) = g(p - v)`, `h_{max}(u) = h(p - u)`, identical Lemma R / `||1_{R_M}^hat||_1 <= 6*B_1^2` / `H_4^{max}(t) = H_4(1/4 - t)` bounds). Because `m*x/p - 1 < H(x) <= m*x/p` and `v + u + w in {p, 2p}`, `H(v) + H(u) + H(w) in {m - delta_0, 2m - delta_0}` (`delta_0 in {1, 2}`). The 3-way `argmax` selector in `LJ0C_J`/`SLH_J`/`SLV_J` can wrap or disagree with the true ordering of `{v, u, w}` only on five boundary events:

1. **Wrap of `h_0` or `h_1` across `0 / m` (`2*(EHI - ELO) = 212`):** `h_0 = (H(v) - e_0) mod m` wraps only if `H(v) < EHI` (when `e_0 > 0`) or `H(v) >= m + ELO` (when `e_0 < 0`), giving `EHI - ELO = 106` values of `H(v)`; identically `106` values of `H(u)`.
2. **Wrap of `h_0 + h_1` across `m` (`(1 - 2*ELO) + (3 + 2*EHI) = 139 + 77 = 216`):**
   - If `v + u < p`, `H(v) + H(u) = m - delta_0 - H(w) <= m - 1 - H(w)`. Then `h_0 + h_1 = H(v) + H(u) - (e_0 + e_1) >= m` requires `H(w) <= -e_0 - e_1 - 1 <= -2*ELO - 1`, covered by `[0, 1 - 2*ELO)` (`1 - 2*ELO = 139` values of `H(w)`).
   - If `v + u > p`, `H(v) + H(u) = 2m - delta_0 - H(w) >= 2m - 2 - H(w)`. Then `h_0 + h_1 < m` requires `H(w) > m - 2 - (e_0 + e_1) >= m - 2 - 2*EHI`, covered by `[m - (3 + 2*EHI), m)` (`3 + 2*EHI = 77` values of `H(w)`).
3. **Order flip between `h_0` and `h_1` (`2*(EHI + 1 - ELO) = 214`):** outside wraps, `h_0` and `h_1` can flip order only if `|H(u) - H(v)| <= EHI - ELO`. Since `floor(a) - floor(b) = floor(a - b) + delta_1` with `delta_1 in {0, 1}`, `H(u) - H(v) == H((BETA_P - 1)*v mod p) + delta_1 (mod m)`, so `H((BETA_P - 1)*v mod p)` must lie in `[0, EHI - ELO + 1)` or `[m - (EHI - ELO + 1), m)`, giving `2*(EHI + 1 - ELO) = 214` values.
4. **Order flips between `h_0` and `h_2`, or `h_1` and `h_2` (`2*(3*EHI + 3 - 3*ELO) = 642`):** outside wraps, comparing `h_0` to exact `h_2 = (-h_0 - h_1) mod m` compares `2*h_0 + h_1 = 2*H(v) + H(u) - (2*e_0 + e_1)` against `m` (if `v + u < p`) or `2m` (if `v + u > p`), while `v < w` iff `2v + u < p` (or `< 2p`). Writing `2*m*v/p + m*u/p = 2*H(v) + H(u) + (2*f_v + f_u)` with `f_v, f_u in (0, 1)` gives `2H(v) + H(u) == H((2 + beta)v mod p) - delta (mod m)` (`delta in {0, 1, 2}`). Since `2*e_0 + e_1 in [3*ELO, 3*EHI] = [-207, 111]`:
   - if `v < w` yet `h_0 >= h_2`, then `2*H(v) + H(u) >= (m or 2m) + 3*ELO`, so `H((2 + BETA_P)*v mod p)` lies in `[m + 3*ELO, m)` (width `-3*ELO = 207`);
   - if `v > w` yet `h_0 <= h_2`, then `2*H(v) + H(u) <= (m or 2m) + 3*EHI`, so `H((2 + BETA_P)*v mod p)` lies in `[0, 3*EHI + 3)` (width `3*EHI + 3 = 114`, using `delta <= 2`).
   Together these bands have cardinality `(-3*ELO) + (3*EHI + 3) = 3*EHI + 3 - 3*ELO = 321`. Symmetrically, `h_1` vs `h_2` restricts `H((1 + 2*BETA_P)*v mod p)` to the same width `321`, totaling `2*(3*EHI + 3 - 3*ELO) = 642`.

All six multipliers `1, BETA_P, BETA_P^2, BETA_P - 1, 2 + BETA_P, 1 + 2*BETA_P` are nonzero mod `p`, hence bijections on `F_p`, and each single value of `H(c*v mod p)` has at most `ceil(p / 2^64) <= 2^192` preimages `v in [1, p)`. Summing the five terms gives verbatim `certificate.py`:
$$\text{NWIN} = 2(\text{EHI} - \text{ELO}) + (1 - 2\,\text{ELO}) + (3 + 2\,\text{EHI}) + 2(\text{EHI} + 1 - \text{ELO}) + 2(3\,\text{EHI} + 3 - 3\,\text{ELO}) = 212 + 139 + 77 + 214 + 642 = 1,284,$$
and `D_WJ = TWB * NWIN * 2^192 <= 2^-52.6735` (with `3*D_WJ` in `P1_GOOD` unioning over all three orbit rotations).

### 3.2 Four-Strip Canonical 132-Bit Bucket Density (`KB_C132 <= 0.376 * KB_BUCKET`, `S2_OVF_MAX`, and Coarse Same-`u` Bound `c9_kb_131`)

Fixing a 132-bit quarter-zeroed `HH_INLINE` bucket (`D1 = 44` bits, `D2 = 44` bits, and `HB = 44` bits `~p[61:18]` via `H_ACT_0/1/2` passive wire concatenation `s_0 = 0x7100... | (h_bkt[43:8] << 13) | (h_bkt[7:0] << 3)` and `s_1 = 0x7100... | (h_bkt[43:8] << 13) | 0x1000 | (h_bkt[7:0] << 4)`) leaves only `p[63:62] in {0..3}` unfixed: **4 contiguous top strips** of width `B_HB = 2^18 + WH - 1 = 262,248` (`2^18 | 2^62`, so `lemma_r(64, 18, w, 0)` covers all boundaries):
$$S_k = [j_0 + k m/4, j_0 + k m/4 + B_{\text{HB}}), \qquad k \in \{0, 1, 2, 3\}, \quad j_0 \in [0, m/4).$$

Outside the wrap strips of width `WRAPT_C = 139`, `(i, j) = (H(v_min), H(u_min))` satisfies `|A'(j) U B'(j)| <= h_int(j) + 3d + 2` (`d = PAD_C = 208`, `h_int(j) = m * h_norm(j/m)`). Setting `H_4(t) := sum_{k=0}^3 h_norm(t + k/4)` on `[0, 1/4]`, `H_4` is piecewise linear with breakpoints `{0, 1/12, 1/6, 1/4}`:
$$H_4(0) = 1, \qquad H_4\!\left(\tfrac{1}{12}\right) = \tfrac{31}{24}, \qquad H_4\!\left(\tfrac{1}{6}\right) = \tfrac{35}{24}, \qquad H_4\!\left(\tfrac{1}{4}\right) = \tfrac{3}{2}.$$
Hence `H_4` is **monotonically increasing** on `[0, 1/4]` with `max H_4 = 3/2`, and `sum_{k=0}^3 h_int(j + k m/4) <= (3/2)*m`. Across the 4 contiguous strips (`4*(6*WRAPT_C + 8)` per-`j` wrap strips, up to `4*WRAPT_C*m` boundary-wrap pairs, and `6*B_HB` Lipschitz slack covering any strip shift or `EHI` boundary overshoot), for any strip supremum `h4_ub`:
$$P_{\text{int}}(h_{4,\text{ub}}) = B_{\text{HB}}\big(h_{4,\text{ub}} m + (12d + 8) + 4(6\,\text{WRAPT\_C} + 8)\big), \quad P_{\text{bnd}}(h_{4,\text{ub}}) = 4\,\text{WRAPT\_C}\cdot m + B_{\text{HB}}\big(h_{4,\text{ub}} m + 6 B_{\text{HB}} + (12d + 8) + 4(6\,\text{WRAPT\_C} + 8)\big).$$
Applying the Lattice Lemma in `_kb_strip(h4_ub)` yields **`KB_C132 = _kb_strip(3/2) <= 0.375229 * KB_BUCKET <= 0.376 * KB_BUCKET`** (`_Q_SLABS_FOUR = ceil(3757*2^41/10000)`). Moreover, top-bit `and`-masking (`x16 = 0x7000_07ff_ffff_eff0`, addressing `[0, 4096)` of every 8-KiB block of `HH_OVF` directly at `0x7000...` in one `and` instruction) groups `G = 64` evenly spaced buckets `j = p[61:56] in {0..63}` across `[0, 1/4)` into each `HH_OVF` slot `h`. Because `H_4(t)` is strictly increasing on `[0, 1/4]` (slopes `+7/2, +2, +1/2` on `[0, 1/12], [1/12, 1/6], [1/6, 1/4]`), every `HH_OVF` slot satisfies `sum_{B in h} p(B) <= S1_OVF_MAX := sum_{j=0}^{63} _kb_strip(H_4((j+1)/256)) < 0.891633 * 64 * KB_C132` and `sum_{B in h} p(B)^2 <= S2_OVF_MAX := sum_{j=0}^{63} _kb_strip(H_4((j+1)/256))^2 < 0.804722 * 64 * KB_C132^2` (`c19c_c131`, `math_checks.py`).

**Coarse 132-bit same-`u` difference-set bound (`c9_kb_131`):**
For two same-`u` leaves to share a 132-bit `HH_INLINE` bucket (`HB = 44`), `H(u_1) - H(u_2) mod m` lies in `4` top shifts (`{0,1,2,3} - {0,1,2,3} mod 4 = {0,1,2,3}`) of width `2*B_HB + 1`, giving `(36/(r-1)) * 2^64 * 4 * (2*B_HB + 1) * _PER_STRIP_132 <= 48 * KB_BUCKET < 96 * KB_BUCKET` (`c9_kb_131`, `c_sib7_coarse`). Similarly, for the full 173-bit label `(d1, d2, ~p[61:18], q[63:23])`, `certificate.py:c9_kb_173` directly verifies `(2*B_HA + 1) * 4*(2*B_HB + 1) * (2*B_LA*2^128 + 2*FA) * (2*B_L*2^128 + 4*FA - 2*FB) < 16 * p * 2^83 * (1 + 1/KBF)`, certifying exact Factor-96 at `KB_173 = KB(173)`.

---

## 4. Exact Derivations of `F_fast` + `MUL_F128` + `F_E1` (`_table18`), Fused `bwd`, and `OVF_CHAIN_VISITS`

### 4.1 Exact First-Principles Error Bounds (`F_fast`, `BETA_TBL`, `MUL_F128`, `F_E1`, `_table18`)

In the Even/Odd 6D pipeline (`leaf.s:EO_INC` and `secp_fe.s:FFAST_STORE`/`FFAST_STORE_S7`/`BETA_TBL_STORE`), all 6 torus coordinates come directly from asymmetric 5-bank `Z(103, 103, 50) + Z2(102, 102, 52)` (`Z_0/1`/`Z2_0/1`/`ZZ2_W2`) tables, 3-window `(86, 85, 85)` 448-bit `BETA_TBL`, and 22-insn `MUL_F128`:

1. **All-positive `F_fast`, `FFAST_STORE_S7`, & `BETA_TBL` (`secp_fe.s`, `_EPS_FFAST = 1 + 7/2^19`):** Every affine `Y in E(F_p)` has `x_Y, y_Y != 0`, so all 10 `Y`-only inputs lie in `[1, 2^256) \ {p}` where `0 < 2^448*(v mod p)/p - F_448(v) < 3`. Slots `0, 2, 4, 8` (`FFAST_STORE`) and `7` (`FFAST_STORE_S7` on `+U0 = +2^58*y_Y`) have `0 <= err < 1 + 3/2^64`; slots `1, 3, 5, 9` (`BETA_TBL_STORE`, `-3*2^45` on `BETA_0`) have `0 <= err <= 1 + 6/2^19`; slot `6` (`F_448(+U0) + B_448(+U0) -> -beta^2*U0`) has `0 <= err < 1 + 6/2^19 + 4/2^64 < _EPS_FFAST` (`math_checks.py`).
2. **Exact 128-bit error of 22-insn `MUL_F128` (`leaf.s`, `c_L <= 7`, `_MUL_RH128`):** For `v in [0, 2^256)` and 384-bit `F_fast(c)`, `MUL_F128` forms `oL = S_L mod 2^64`, where `S_L = sum_{i=0}^3 (u'_i + r_i) <= 8*2^64 - 12`, so dropped carry `c_L = floor(S_L / 2^64) in {0..7}`. Thus `T_128(vc) - W_hat === c_L*2^64 + delta_L (mod 2^128)` with `0 <= delta_L < MUL_RL_MAX < 8 + 2^-16` and `_MUL_RH128 = 7 + MUL_RL_MAX/2^64` (`c_mul_f128_lt8`). Combining Even/Odd pairs via 128-bit `adds/adc` or `subs/sbc` (all-positive signs: `sgn=0` uses `(_EH_SG,_EH_AG,_EH_SM*4)`, `sgn=1` uses `(_EH_AG,_EH_SG,_EH_AM*4)`) yields exact input intervals `_EH_AG`, `_EH_SG`, `_EH_AM`, `_EH_SM`.
3. **2-limb Dirichlet torus `F_E1` and `O_2 + F_E1` (`tbld_fe1`/`tbld_o2_fe1_dir`):** For `Z_0/Z_1` (`R=39`) and `ZZ2_W2` (`R=38`, `o2_d=0`), unified `4096x` `tbld_fe1` (`K_FE1=6,694, B=128, TBLDFE1_FIX=74`) has drift `<= 127/6694 + 1/2^64` ULP; for `Z2_0/Z2_1` (`R=38`), `2048x` `tbld_o2_fe1_dir` (`K_O2=1,366, K_O2AB=285, B_ab=64, TBLDO2FE1_FIX=180`) has drift `<= 63/285 + 63/2^64` ULP. Summing 5 banks: `3*(127/6694) + 2*(63/285) = 317343/635930 < 511/1024`, so `_FE1_DRIFT = 511/1024 + 5/2^26 < 1/2`, `_FE1_L_ERR = 3071/1024 + 5/2^26`, `_FE1_H_ERR = _FE1_L_ERR / 2^64` (`c_fe1_drift`).
4. **Linear combination through `NETS` and `LJ0C`/`SLH`/`SLV` (`_table18`):** Propagating intervals through `NETS_COEFFS[t][i]` yields 72 non-integer endpoints `(I_0, I_1)`: `ERRH = [[-69, 35], [-23, 37], [-32, 39]]` (`WH = 105, ELO = -69, EHI = 37, NWIN = 1,284`) and `WL = 118` (`10,800` checks in `math_checks.py`).

### 4.2 Exact Pure-1D CFG Instruction Count of Zero-`b` `cbz`-Exit Fused `bwd` (`79791/120`)

Tracing `kernels/leaf.s:bwd` (`2x E60` zero-`b` `cbz`-exit with `NETK_Z_FS`/`NETK_Z_E0A`, `BWD_FIX = 33`, `FB_FIX = 61`, `21`/`22`-insn prologue + `9`-insn epilogue, `6`-insn `HH_H_R` via live `x19`/`x21 = H_OVF_CUR`): `bank_checks.py`'s 3-color DFS certifies acyclicity and pure 1D factorization across all `720/720` (`2Y`) and `360/360` (`1Y`) leaves + all `2,160` cold hit handlers (`2Y(loop)`: `78,831`, `720` `(0,2,2)`, `PJ_BASE = 4/3`; `2Y(exit)`: `78,831`, `719` `(0,2,2)` + `1` `(0,2,1)`; `1Y`: `39,417`; `H_HIT_DELTA_CROSS = 11137/2160`, `max = 6`). Even `n = 2m >= 2`: `30 + (78831/2)*n`; odd `n = 2m+1 >= 1`: `32.5 + (78831/2)*n`, both `<= 33 + (78831/120)*q2` (`c3_fb`). Row 14 charges Bombieri slice-survival `_ps(SG)*PJ_MEAN_SURV` (`PJ_MEAN_SURV <= 1.332031250001`, `success.md` §6.2):
$$\text{BWD\_INC\_BASE} + 6\cdot\text{PJ\_BASE} = \frac{79791}{120},$$
and 128x-unrolled `fwd` gives `FWD60_ONE = 1,635`, `FWD_INC = 104641/3840`, `FWD_FIX = 28`, `fwd(0) = 19`.

### 4.3 Quarter-Zeroed `HH_INLINE` + Top-Bit `HH_OVF` Chain Bound (`6*C(m,2)`), Explicit Derivation of `PHIN_OVF2/3/4` Conditional Losses, and `DEFWLT`

In `kernels/route.s:ovf_scan`, each `HH_INLINE` `CAS` winner writes `stp x17, \q, [x15, #16]` into `[s_1, s_1 + 8]` (unzeroed `[4096, 8192)` half of the 8-KiB block, strictly write-before-read), while overflowing losers write `[w2, w3, q, s_1]` to `R2_OVERFLOW` (`[0xfff8..., 2^64)`). `1792x` (`32 x 56`) + `56`-rec tail compacted 7-insn `SWP` `OVF_REC` (`OVF_SCAN_REC = 12577/1792`, `OVF_SCAN_GRP = 178` covering `ovf_scan0 + ovf_scan`) reads `(q, s_1)`, tests 41-bit `q[63:23]` against `[x8, #8]` (`OVF_INL_HIT = 9`), computes `and x10, x8, x16` (`x16 = 0x7000_07ff_ffff_eff0`, `HB_OVF = 38`, `G = 64` sibling buckets per `HH_OVF` slot), and chains in `[0, 4096)` of every 8-KiB block of `HH_OVF` at `0x7000...` (4 TiB zeroed) via `swp x24, x11, [x10]` (eliminating the separate `add` and `str` in the hot chain-insert path). On `q`-matches inside chains, `ovf_emit11_shared`/`ovf_emit19_shared` verify `ldr x22, [x11/x19, #-24]; cmp x22, x8` (`OVF_VER_FALSE = 8` on sibling reject, `OVF_LS1 = 13` on match; zero `s_1`-check on `q`-mismatches). For `m` overflow arrivals in an `HH_OVF` slot `h`, arrival `m` costs `0` (`m=1`), `6` (`m=2`), `5*(m-1) + 2` (`m >= 3`), giving cumulative chain work `W_tot(m) = 5*C(m, 2) + 2*m - 3` (`m >= 2`). Because `6*C(m, 2) - W_tot(m)` is non-decreasing (`6 <= 6`, `5*(m-1)+2 <= 6*(m-1)` for all `m >= 3`), **every** transition `n -> n + d` satisfies `W_tot(n + d) - W_tot(n) <= 6*(d*n + C(d, 2))` (`OVF_CHAIN_VISIT = 6`, `c1_ovf_chain_step`, `c1_ovf_chain_cum`, `math_checks.py`):
$$\sum_h \Delta W_{\text{chain}}(h, g) \le 6\big(\Delta T_3(g) + \Delta T_4(g)\big),$$
where each pair `{o_1, o_2}` of overflows in `h` is either same-bucket (`T_3`, accompanied by the inline winner) or distinct-bucket (`T_4`, accompanied by both buckets' inline winners).

**Derivation of uniform conditional stopping bounds `PHIN_OVF2`, `PHIN_OVF`, `PHIN_OVF4` (`k_sl in {2, 3, 4}`):**
Fix `g >= 1`, any `k_sl` conditioning leaves from distinct chains `S_old` (`<= k_sl` producer clusters `C_old`, `<= k_sl` 256-round `yround` blocks `K_aff`, `|K_aff| <= 256*k_sl`), and any schedule `S` on `X in G_X`. On `G_0 := (E_exc U PAIR_INVERSE_ALL)^c`, own-call `FDX_UB` on `inv(Q_h)` is enclosed by schedule-independent `M_env(U) := M^{(0)}(U) uplus M^{(1)}(U)` (`M_actual subseteq M_env` pointwise, `E[|M_def(U)| | X] <= |U|*D_WLT`). Partition chains into three pairwise chain-disjoint, strictly conditionally independent sets given `X` (Lemma A): `Y_dep` (`<= k_sl` 256-chain batches of `S_old`, `<= cor := 2*256*k_sl*CLUST_BATCH` records), `U_slice` (remaining clusters in rounds `K_aff`, `<= sl_n := (256*k_sl/Q1GD)*_OVF_SP` leaves), and `Y_clean` (rounds outside `K_aff`). Restricting to clean pairs `alpha in Gamma_clean(m_g)` (`Y_clean`, producer clusters outside `C_old`, `q_eff = max(0, m_g - 256*k_sl)`, `gnp_ovf = GOOD_NODE_PAIRS - k_sl*M_G*(NODES - M_G)`) isolates `alpha` to disjoint `B_DATA`/`B_META`/`B_CAP`, fresh post-seal `rho`, and `DELTA_F - (34 + 256*4*31)*FIX_BATCH`. Conditional on `(X, Y_dep, I_alpha = 1)` (`LA = (6/r)/P1_GOOD`), Markov + union bound give the 8 terms of `_ovf_slice_extra(k_sl)`:
1. `N_corr(H_alpha) >= _K_CORR = 6`: `P <= LA*cf*cor/_K_CORR`; on `N_corr < 6`, `CAP_H` gap shifts by `6`, adding **`_OVF_DP2_D`**.
2. `N_def_sl(H_alpha) >= _K_DEF = 2^33`: `P <= LA*cf*sl_n*D_WLT/_K_DEF`.
3. `N_cln(H_alpha) >= _K_CLN = 2,048` (max multiplicity of a 173-bit label in clean `U_slice` at `H_alpha`): implies `>= C(_K_CLN, 2)` same-173-bit pairs in `U_slice` at `H_alpha`, so `P <= LA*cf*sl_cl / C(_K_CLN, 2)`; on complement, `< _K_CORR` records of `Y_dep` match `<= _K_CORR*(_K_CLN - 1)` clean `U_slice` leaves.
4. `TFULL["g_def"]`: excludes batch-kernel defects globally.
5. `Y_dep x Y_clean` candidates at `H_alpha` exceeding `CAND_CAP // 32`: `P <= LA*cf*cor*_OVF_SP*(1 + D_M_MAX)*KB_173 / (CAND_CAP // 32)`; on complement of (1)-(5), `Y_dep` adds `<= _OVF_CRES` candidates, shifting clean `d_cl` by **`_OVF_DCL_D`**.
6. `Y_dep` vs `B_in` 173-bit intruder: `P <= LA*FIXED_LEAVES*cor*(1 + D_M_MAX)*KB_173`.
7. Extra Phase-4 requests to `g_1, g_2`: `P <= 2*cor*(_OVF_N0*SLICE_FAC + LA*LEAVES*Q2)*(1 + D_M_MAX)*KB_173 / (REQ_CAP - 2*L_CHAIN - 200000)`.
Summing over `I = GOOD_NODE_PAIRS*_OVF_N0^2*P1*cr` gives `_OVF2_R_EXTRA <= _OVF_R_EXTRA <= _OVF4_R_EXTRA <= 2^-16.8272 < 2^-16` (`c_phi_ovf_small`), proving uniformly over `(S_old, S)`:
$$\mathbb{P}(B_g \mid X, S_{\text{old}}) \le \min\Big(1,\, \frac{\text{phig\_ovf}_k\text{\_num}(m_g) + \text{\_OVF}_k\text{\_EXTRA\_256}}{2^{256}}\Big) = \frac{\text{PHIN\_OVF}_k[g]}{2^{256}} =: \phi_{\text{ovf},k}(g) \quad (k \in \{2,3,4\}).$$

Pulling uniform `phi_ovf,k(g)` outside the expectation gives:
- **Row 16 (`PHIN_OVF2`), `T_3` (`PHIN_OVF`), `T_4` (`PHIN_OVF4`):** distinct-batch pairs `<= _WMAIN * PAIRM_L2` (`H_HIT_DELTA_CROSS = 11137/2160` + `H_HIT_CROSS_BND <= 2^111.0458` cross, `H_HIT_DELTA = 6` same); 3-tuples `<= _WTRIPLES * PAIRM_L3`; distinct-bucket (`B_1 != B_2`) 4-tuples `<= 3 * _WQUADS * PAIRM_L4_OVF`. Same-batch tuples sit in `_T3_SAME + _T4_SAME`; Row 18 bounds sibling checks via `64*ELIST*8 + 4*ELIST*9` (`KB_173`).
- **Two-branch `M_env` + `P^1(F_p)` Bombieri 2-drop + 14-tail-pair 4Q `DEFWLT`:** On `P^1(F_p)` (`A = y_Y^2`), exact `e_R = 0` pole cancellation gives `(9, 21, 60, 72, 69, 69, 120, 120)` and `128` modes (`D_M = 86,400`, `D_M_MAX = 103,680`), `_WLT_P_2UP = _WLT_P_2UP_0 + _WLT_P_2UP_1 + _WLT_P_2UP_T <= 2^-50.9835` (`c_eo_lin_indep`), `WLT_SYM_4Q <= 2^-16.0113`, `WLT_PAIR_COEF <= 2^-15.9779`, `DEFWLT <= 2^115.0949` (`~0.0002%` of `E_run`, `success.md` §6.4/§7.4).

---

## 5. Exact Hasse-Weil / Schmidt Tightening of `D_LAB_SYM` and Exact L2 Collision Bound `PAIRM_L2`

### 5.1 Elementary 2D Fourier Norm of `R_M`, Zero Shared Roots of `x^3 + 7`, and `D_LAB_SYM / 2`

**Step 1 (1D and 2D Fourier L1-norm bounds):** For any cyclic interval `I subset [0, p-1]` (`p >= 7`), `|sum_{x in I} e_p(k x)| <= 1 / sin(pi k / p)` for `1 <= k <= (p-1)/2` (`e_p(z) := exp(2 pi i z / p)`). Using `sin(pi x) >= 2x` on `[0, 1/2]` and `H_m <= ln m + 1`:
$$\|\widehat{1_I}\|_1 := \frac{1}{p}\sum_{k=0}^{p-1}\left|\sum_{x \in I} e_p(k x)\right| \le 1 + \frac{2}{p}\sum_{k=1}^{(p-1)/2}\frac{p}{2k} = 1 + H_{(p-1)/2} \le \ln p + 2 < 180 =: B_1$$
(checked as `B1_FOURIER > 256 * LN2[1] + 2` in `certificate.py:c_no_root_x3p7`). Now partition `R_M = T_1 U T_2` (Section 2.2) into **three** disjoint integer-slope triangles in `[0, p)^2`: `T_1 = {v < u < p - 2v}`, `T_{2a} = {0 < v <= p/2, p - v < u < p}`, and `T_{2b} = {p/2 < v < 2p/3, v < u < 2p - 2v}`. Each has the form `T = {(v, u) : v_0 <= v <= v_1, a_1 v + b_1 <= u <= a_2 v + b_2}` with integer slopes `|a_2 - a_1| <= 3`:
- For `t != 0`, summing `e_p(t u)` over `u` gives `(e_p(t(a_1 v + b_1)) - e_p(t(a_2 v + b_2 + 1))) / (1 - e_p(t))`, so `|\widehat{1_T}(s, t)| <= (|\widehat{1_{[v_0,v_1]}}(s + a_1 t)| + |\widehat{1_{[v_0,v_1]}}(s + a_2 t)|) / (p |1 - e_p(t)|)`. Summing over `s` gives `<= 2 B_1 / (p |1 - e_p(t)|)`, and summing over `t != 0` gives `<= B_1^2`.
- For `t = 0`, `N(v) = (a_2 - a_1)v + (b_2 - b_1 + 1) in [0, p]` is linear with `|Delta| <= 3`. Abel summation gives `|\sum N(v) e_p(s v)| <= (2 + |Delta|)p / |1 - e_p(s)|`, so `sum_s |\widehat{1_T}(s, 0)| <= 1 + (5/2) B_1 < B_1^2`.
Hence `\|\widehat{1_T}\|_1 <= 2 B_1^2` for each of `T_1, T_{2a}, T_{2b}`, and **`\|\widehat{1_{R_M}}\|_1 <= 6 B_1^2`**.

**Step 2 (Zero roots of `x^3 + 7` and mixed character sums):** On secp256k1, `p == 1 (mod 3)` and `(-7)^((p-1)/3) != 1 (mod p)` (`certificate.py:c_no_root_x3p7`), so `x^3 + 7 = 0` has **zero roots in `F_p`**. Therefore:
1. The curve-point multiplicity `m(v) = |{y in F_p : y^2 = v^3 + 7}|` equals **`1 + chi(v^3 + 7)`** for **every** `v in F_p` without exception (`chi` = quadratic character).
2. Let `alpha in F_p_bar \ F_p` be a root of `x^3 + 7 = 0`; its three roots are `{alpha, BETA_P*alpha, BETA_P^2*alpha}`. If `v^3 + 7` and `(v + delta)^3 + 7` shared a root `v_0 in F_p_bar` for some `delta in F_p^*`, then `v_0 + delta = BETA_P^k * v_0` (`k in {1, 2}`), forcing `v_0 = delta / (BETA_P^k - 1) in F_p`, contradicting `alpha notin F_p`! Thus **`F_delta(v) := (v^3 + 7)((v + delta)^3 + 7)` is squarefree of degree `6` in `F_p_bar[v]` for EVERY `delta in F_p^*`**!
3. By **Schmidt (1976), *Equations over Finite Fields: An Elementary Approach* (Springer LNM 536), Chapter II, Theorems 2C and 2G** (Stepanov-Schmidt method, elementary proof), for every `k in F_p` and every `delta in F_p^*`:
   $$\left|\sum_{v \in \mathbb{F}_p} \chi(v^3 + 7)\,e_p(k v)\right| \le 3\sqrt{p} < 4\sqrt{p}, \qquad \left|\sum_{v \in \mathbb{F}_p} \chi(F_\delta(v))\,e_p(k v)\right| \le 6\sqrt{p} < 7\sqrt{p}$$
   (for `k = 0`: `|sum chi(v^3+7)| <= 2*sqrt(p)` and `|sum chi(F_delta(v))| <= 4*sqrt(p) + 1 < 7*sqrt(p)` since `g = 2`, two points at infinity; verified explicitly on `p_0 = 1009` in `math_checks.py`).

**Step 3 (Exact factor-of-2 tightening of `D_LAB_SYM`):** For any of the four Lemma R coordinates (`k in {64, 128}`, `c_ in {18, 20, 23}`, `M = 2^(k - c_)`), since `2^c_` divides `2^k`:
$$\left\lfloor \frac{2^k x}{p} \right\rfloor \bmod 2^{c\_} = \left\lfloor \frac{2^{c\_}(M x \bmod p)}{p} \right\rfloor.$$
Hence the boundary-strip condition `q(x) mod 2^c_ in [0, e_hi) U [2^c_ + e_lo, 2^c_)` is **identically equivalent** to `M x mod p` lying in **one single cyclic interval** `I_strip subset F_p`. Expanding `1_{R_M}(v, BETA_P v) * 1_{I_strip}(c v mod p)` in Fourier (`c = M` or `M * BETA_P`) gives:
$$\sum_{v \in R_M \cap S} 3(1 + \chi(v^3 + 7)) \le 3 b_i + 3\cdot (6 B_1^2)\cdot B_1 \cdot 4\sqrt{p}.$$
Summing over all 4 strips, averaging over all 324 exact `(r_1, i_1, r_2, i_2)` colliding-pair union widths (`WH324`, `WL324`, `success.md` Section 7.7), and dividing by `r - 1` yields `D_LAB_SYM = (1/(108*(r-1))) * sum_{r_1,i_1,r_2,i_2} sum_i b_i + D_LAB_HW_ERR <= 2^-11.3051` (`D_LAB_HW_ERR < 2^-97.35`, dominating every single-leaf `D_LAB_SINGLE(r_) <= 2^-11.6070`).

### 5.2 Complete Derivation of `PAIRM_L2`, `PAIRM_L3`, and `PAIRM_L4_OVF` for Actual Approximate, `X`-Dependent 132-Bit Labels

Every tuple charged with `PAIRM_L2` (`MAIN_G`), `PAIRM_L3` (`TRIPLES_G`), or `PAIRM_L4_OVF` (`3*_WQUADS`, accounting for the 3 pairings of an unordered 4-tuple into two pairs) consists of `k in {2, 3, 4}` leaves from **pairwise-distinct chains** `(Y_1, ..., Y_k)` (same-batch pairs/triples/4-tuples are separated unweighted into `SXV`, `_T3_SAME`, `_T4_SAME`), with arbitrary fixed selected points and leaf slots `(X_1, r_1), ..., (X_k, r_k)`.

**Step 1 (Exact uniformity, `R_M^{max} = iota(R_M)`, and pointwise decomposition of actual approximate `X_i`-dependent bucket laws `p_i(B)`):**
For any fixed `(X_i, omega_i, s_i)`, `Y_i -> P_i := omega_i X_i + s_i Y_i` is a bijection `G -> G`. Hence conditional on `X`, `(P_1, ..., P_k)` are **mutually independent and exact uniform on `G`**, regardless of `X_1, ..., X_k`. Conditional on `P_i != O`, `P_i` is uniform on `G \ {O}` (`|G \ {O}| = r - 1`), and its `mu_6`-orbit has a unique maximal `x`-coordinate `v_max in [1, p)` with partner `u_max = BETA_P*v_max mod p`, satisfying `(v_max, u_max) in R_M^{max} := iota(R_M) = {(p - v, p - u) : (v, u) in R_M}`. Because `(BETA_P^j * v_max)^3 + 7 = v_max^3 + 7`, all `3` `phi`-orbit positions of `v_max` have the exact curve multiplicity `m(v_max) = 1 + chi(v_max^3 + 7) in {0, 2}` (`m^2 = 2m`, total `3*m(v_max)` points in `G \ {O}` per `v_max in R_M^{max}`). Define the **`X`-independent exact ideal 132-bit bucket** `B^*(P) := (d1(v_max), d2(u_max), ~H(u_max)[61:18])`, where `d1(v) = (floor(2^128 v/p) mod 2^64) >> 20 = floor(2^108 v/p) mod 2^44`, `d2(u) = floor(2^108 u/p) mod 2^44`, and (since `p` is odd, `2^64 u_max/p` is non-integer) `~H(u_max) = 2^64 - 1 - H(u_max) = H(p - u_max)`, so `b := ~H(u_max)[61:18] = (2^44 - 1) - (floor(2^46 u_max/p) mod 2^44)` and its low 38 bits (`HH_OVF` slot) equal `b_lo := (2^38 - 1) - (floor(2^46 u_max/p) mod 2^38)`. Its exact mass is
$$p^*(B) := \mathbb{P}(B^*(P) = B \mid P \ne O) = \frac{3}{r - 1}\sum_{v \in R_M^{\max} \cap B} m(v) = \underbrace{\frac{3}{r - 1} N(B)}_{=:\,\bar{p}(B)} + \underbrace{\frac{3}{r - 1}\sum_{v \in R_M^{\max} \cap B} \chi(v^3 + 7)}_{=:\,\mathcal{X}(B)},$$
where `N(B) := |Lam cap R_M^{max} cap B|`. Now let `p_i(B) := P(B_{X_i}(P) = B | P != O)` be the **actual approximate, `X_i`-dependent** 132-bit bucket distribution of clean leaf `(X_i, r_i)`. Partition `G \ {O}` into three sets (independent of `X_i`):
- `E_wj`: the `3*NWIN` selector-tie strips (`P(E_wj | P != O) <= 3*D_WJ`, §3.1); outside `E_wj`, `LJ0C`/`SLH`/`SLV` selects the exact maximal orbit representative `v_max` for **every** `X_i`.
- `E_{lab132}(r_i)`: the union over the `3` `phi`-orbit positions `j in {0, 1, 2}` of the `3` boundary-strip sets (`MH_B = 18`, `ML_V = 20`, `ML_U = 20`, omitting `MH_A = 23`) under `ERRH18[r_i][j], ERRL18[r_i][j]`. Since each `v_max in R_M^{max}` contributes `m(v_max) = 1 + chi(v_max^3 + 7)` points at rotation `j`, summing §2.3 & §5.1 over `j = 0, 1, 2` gives `P(E_{lab132}(r_i) | P != O) <= D_LAB_132[r_i] <= D_LAB_132_MAX <= 2^-11.6350` uniformly over all `X_i`.
- `G_int(r_i) := (G \ {O}) \ (E_wj U E_{lab132}(r_i))`: on `G_int(r_i)`, **every** 132-bit approximate coordinate agrees identically with the exact coordinate, so **`B_{X_i}(P) = B^*(P)` pointwise for every `X_i`!**

Therefore `p_i(B) = p_{i,int}(B) + p_{i,lab}(B) + p_{i,wj}(B)` with all three terms nonnegative and uniformly bounded over **all `X_i` and all `B`**:
1. `0 <= p_{i,int}(B) = P(P in G_int(r_i), B^*(P) = B | P != O) <= p^*(B)`;
2. `sum_B p_{i,lab}(B) <= D_LAB_132_MAX` and `sum_B p_{i,wj}(B) <= 3*D_WJ`;
3. For any bucket `B` at sibling index `j in {0..63}` of `HH_OVF` slot `h`, `p_i(B) <= _kb_strip(H_4((j + 1)/256)) <= KB_C132` (and `p^*(B) <= _kb_strip(H_4((j + 1)/256)) <= KB_C132`, since exact `B` lies inside the widened `(B_HB, B_LA, B_L)` 4-strip box), hence `sum_{B in S(h)} p_i(B) <= S1_OVF_MAX` and `sum_{B in S(h)} p_i(B) p_j(B) <= S2_OVF_MAX` (§3.2);
4. If `P in E_{lab132}(r_i) \ E_wj` maps to `B`, `(v_max, u_max)` lies in the widened `(B_HB, B_LA, B_L)` 4-strip box AND at least one of its 3 coordinates lies in a low/high edge strip of width `<= WH - 1` or `WL - 1`, giving `p_{i,lab}(B) <= KB_BND_132 := 2*(_kb_strip_w(3/2, WH - 1, B_LA, B_L) + _kb_strip_w(3/2, B_HB, WL - 1, B_L) + _kb_strip_w(3/2, B_HB, B_LA, WL - 1)) < 0.01*KB_C132` (`c_l2_cs`).

**Step 2 (Shared-phase bin-agreement lemma, lattice difference sets `Delta_132`/`Delta_126`, and `k`-translate `R_M^{max}` Fourier norm):**
- *Shared-phase bin-agreement lemma:* For any `A = 2^a`, `B = 2^b | A` (`B >= 2`, `M = A/B`), write `A x = q(x)p + r(x)` with `r(x) = (A x) mod p in [0, p)` and `M d = k p + t_d` with `t_d = (M d) mod^+- p in (-(p-1)/2, (p-1)/2]`. Then `A(x + d) = (q(x) + B k)p + (r(x) + B t_d)`. Because `|t_d| <= (p - 1)/2`, `floor((r(x) + B t_d)/p) in (-B, B)`, so `q(x + d) == q(x) (mod B)` holds **iff** `floor((r(x) + B t_d)/p) = 0`, i.e., **iff** `r(x) in I(B, d)` where `I(B, d) = [0, p - B t_d)` (`0 <= t_d < p/B`), `[B(-t_d), p)` (`-p/B < t_d < 0`), or empty (`|t_d| >= p/B`). Crucially, `I(B, d)` is a single non-wrapping subinterval of `[0, p)` in the **shared phase `r(x) = (A x) mod p` independent of `B`**! Moreover, bitwise complement `~` is a bijection, so `b(u_1) = b(u_2)` iff `floor(2^46 u/p) mod 2^44` agrees, and `b_lo(u_1) = b_lo(u_2)` iff `floor(2^46 u/p) mod 2^38` agrees. Hence any intersection of agreement intervals on the same `A` (`A = 2^108` for `d1`, `d2`; `A = 2^46` for `b` and `b_lo`) remains **one single interval** of Fourier L1-norm `<= B_1` (verified exhaustively on `p_0 = 1009` in `math_checks.py`).
- *Difference sets `Delta_132`, `Delta_126`:* For `(delta, u') in Lam` (`u' = BETA_P*delta mod p`), `|2^64 delta mod^+- p| < p/2^44` gives `2^64*delta = k*p + rho` (`k in 0..2^64`, `|rho| < p/2^44`), i.e., `<= 2^64 + 1` intervals of width `W_108 = 2*ceil(p/2^108)`. For `b` (`|4 u' mod^+- p| < p/2^44`), `4 u' = j*p + eps` (`j in 0..4`) and `2^64 u' = (j*2^62 + m)*p + rho` (`|m*p| = |2^62 eps - rho| < (2^18 + 1)p => |m| <= 2^18`) give `<= 5*(2^19 + 1)` intervals of width `W_108`; for `b_lo` (`|256 u' mod^+- p| < p/2^38`), `j in 0..256` and `|m| <= 2^18` give `<= 257*(2^19 + 1)` intervals. By the Lattice Lemma (`_PTS_BOX_108` pts/box), `|Delta_132| <= _DELTA_132_UB < 2^127.33` and `|Delta_126| <= _DELTA_126_UB < 2^133.01`.
- *`k`-translate `R_M^{max}` Fourier bound (`<= 2*12^k*B_1^2`):* `R_M` is `3` triangles with lower slopes `{-1, 0, +1}` and upper slopes `{-2, 0}`. Each mod-`p` translate splits into `<= 4` Euclidean shifts in `[0, p)^2`, so `k` translates form `<= 3^k*4^{k-1}` Euclidean intersections, each with lower envelope `max(-v + c_{-1}, c_0, v + c_1)` (`<= 2` breaks) and upper envelope `min(d_0, -2v + d_{-2})` (`<= 1` break), i.e., `<= 4` disjoint trapezoids (`|a_2 - a_1| <= 3`, `<= 2*B_1^2` each by §5.1), totaling `<= 3^k*4^{k-1}*4*(2*B_1^2) = 2*12^k*B_1^2` (`3,456*B_1^2` at `k = 3`; `41,472*B_1^2` at `k = 4`; verified on `p_1 = 61`). Since `1_{R_M^{max}}(v, u) = 1_{R_M}(-v, -u)`, reflection preserves Fourier magnitudes identically, so every `k`-translate intersection of `R_M^{max}` obeys the exact same `<= 2*12^k*B_1^2` bound. Restricting a 2D indicator to `u = BETA_P*v` does not increase Fourier L1-norm, and Parseval gives `|sum_v f(v)*chi(F_S(v))| <= ||f^hat||_1 * max_k |sum_v chi(F_S(v)) e_p(k v)|`.

**Step 3 (Ideal-bucket cell count `N(B)` and monotone Riemann-integral bounds `_L2_TERM1`, `_L3_TERM1`, `_L4_TERM1`):**
For `B = (d1, d2, b)` (`b = ~H(u_max)[61:18]`, `t_b := b/2^46 in [0, 1/4)`), `u_min = p - u_max` satisfies `H(u_min) = k*2^62 + b*2^18 + m` (`k in 0..3`, `m in 0..2^18-1`), and each `(k, m, H(v_max))` cell has widths `<= _CELL_W = ceil(p/2^108)`, holding `<= _M_CELL` points of `Lam`. By `iota`-symmetry (`h_{max}(u_max) = h(p - u_max)`) and §2.3 Step B, for each `(k, m)` the horizontal slice of `R_M^{max}` across `p - u_max in [u_k, u_k + p/2^64)` is `<= 2` intervals of length `<= h(u_k) + 3p/2^64`, intersecting `<= 2^64*h(u_k)/p + 7 <= 2^64*h(u_k)/p + 10` cells in `H(v_max)`. Summing over `k = 0..3` and using `H_4(t_b + m/2^64) <= H_4(t_b) + (7/2)*2^-46 < H_4(t_b) + 6/2^39` gives `<= 2^64*(H_4(t_b) + _EPS_H)` cells per `m` (`_EPS_H = 6/2^39 + 40/2^64`), hence `N(B) <= 2^82*(H_4(t_b) + _EPS_H)*_M_CELL` and **`bar{p}(B) <= (3/(r - 1))*2^82*(3/2 + _EPS_H)*_M_CELL = P_INT_MAX`**. Because `H_4(t)` is monotonically increasing on `[0, 1/4]` with `int_0^{1/4} H_4(t) dt = 1/3`, left-endpoint Riemann sums are `<=` exact integrals (`math_checks.py`):
- `sum_B bar{p}(B)^2 <= (9/(r-1)^2)*2^(88+164+44)*_M_CELL^2 * 4*int_0^{1/4} (H_4 + _EPS_H)^2 dt <= (9/(r-1)^2)*2^296*_M_CELL^2*((16/9)*F4_L2 + 3*_EPS_H + _EPS_H^2) = _L2_TERM1` (`F4_L2 = (9/4)*int H_4^2 = 1037/1024`).
- `sum_B bar{p}(B)^3 <= (27/(r-1)^3)*2^(88+246+44)*_M_CELL^3 * 4*int_0^{1/4} (H_4 + _EPS_H)^3 dt <= (27/(r-1)^3)*2^378*_M_CELL^3*_H4_L3_INT = _L3_TERM1` (`F4_L3 = (27/16)*int H_4^3 = 67967/65536`, `4*3*_EPS_H^2*(1/3) = 4*_EPS_H^2`, plus conservative `(3/2 + _EPS_H)^3/2^37`).
- For `HH_OVF` slots `h = (d1, d2, b_lo)` (`b_lo in 0..2^38-1`, `t_0 = b_lo/2^46 in [0, 1/256)`), sibling `j in 0..63` has `t = t_0 + j/256` and `(H_4(t) + _EPS_H)^2 <= H_4(t)^2 + _EPS_H2` (`_EPS_H2 = 3*_EPS_H + _EPS_H^2`); multiplying for `j != j'` (`H_4^2 <= 9/4`) and bounding the left-endpoint sum by `256*int_0^{1/256}` gives `sum_h sum_{B != B' in S(h)} bar{p}(B)^2 bar{p}(B')^2 <= (81/(r-1)^4)*2^(88+328+38)*_M_CELL^4*_H4_L4_INT = _L4_TERM1`, where `_H4_L4_INT = (256/81)*G^2*F4_L4_OVF_DIFF + G*(G - 1)*((9/2)*_EPS_H2 + _EPS_H2^2)` (`F4_L4_OVF_DIFF = (64*F4_L4_OVF_ALL - F4_L4)/64`).

**Step 4 (`PAIRM_L2 <= 1.013411*2^-132` and positive-part bound `sum_B (p_1 p_2 - p^{*2})_+ <= _L2_BND`):**
Peeling `{P_1 = O or P_2 = O}` (`<= 2/r`), on `P_1, P_2 != O` we expand `p^*(B)^2 = (9/(r-1)^2)*(sum_{v in R_M^{max} cap B} (1 + chi(v)))^2`: the `1` term is `sum bar{p}(B)^2 <= _L2_TERM1`; diagonal `v_1 = v_2` contributes `<= (9/(r-1)^2)*sum_{R_M^{max}} (2*chi + 1) <= (9/(r-1)^2)*(2p)` (and `< (9/(r-1)^2)*p` for `sum X(B)^2`); off-diagonal `delta = v_2 - v_1 in Delta_132 \ {0}` has `<= _DELTA_132_UB` shifts, Fourier norm `<= (6*B_1^2)^2*B_1^3 < 36*B_1^8`, and Schmidt sums `<= (4 + 4 + 7)*SQRT_P_UP = 15*SQRT_P_UP` (`7*SQRT_P_UP` for `X(B)^2`), giving `sum_B p^*(B)^2 <= _L2_TERM1 + _L2_TERM23` and `sum_B X(B)^2 <= _L2_CHI_L2`. For ANY `(X_1, r_1), (X_2, r_2)`, let `S_+ := {B : p_1(B)p_2(B) > p^*(B)^2}`. Using `p_{i,int} <= p^*`, pointwise on `S_+`:
$$p_1(B)p_2(B) - p^*(B)^2 \le \big(\bar{p}(B) + \mathcal{X}(B)\big)\big(p_{1,\text{lab}}(B) + p_{2,\text{lab}}(B)\big) + p_{1,\text{lab}}(B)p_{2,\text{lab}}(B) + p_{1,\text{wj}}(B)p_2(B) + p_1(B)p_{2,\text{wj}}(B).$$
Summing over `B in S_+` (bounding nonnegative sums by all `B`, and `sum_{S_+} X*p_{i,lab} <= sum_{all B} |X|*p_{i,lab} <= sqrt((sum p_{i,lab}^2)(sum X^2)) <= sqrt(KB_BND_132*D_LAB_132_MAX*_L2_CHI_L2) <= _L2_CS_UB` by Cauchy-Schwarz and `c_l2_cs`) proves **both**
$$\sum_{\text{all } B} \big(p_1(B)p_2(B) - p^*(B)^2\big)_+ \le 2\,\text{P\_INT\_MAX}\,D_{\text{LAB\_132\_MAX}} + 2\,\text{\_L2\_CS\_UB} + \text{KB\_BND\_132}\,D_{\text{LAB\_132\_MAX}} + 6\,D_{\text{WJ}}\,\text{KB\_C132} = \text{\_L2\_BND}$$
and `P(B_{X_1}(P_1) = B_{X_2}(P_2)) <= _L2_TERM1 + _L2_TERM23 + _L2_BND + 2/r = PAIRM_L2` (`c19c_l2`).

**Step 5 (`PAIRM_L3 <= 1.041896*2^-264` for arbitrary `(X_1, r_1), (X_2, r_2), (X_3, r_3)`):**
1. *Zero-point peel-off:* if `P_1 = O` (prob `1/r`, independent of `P_2, P_3`), `B_{X_2}(P_2) = B_{X_3}(P_3)` has prob `<= PAIRM_L2`; union over `i in {1, 2, 3}` gives `<= (3/r)*PAIRM_L2`.
2. *Approximate-label 3-factor telescoping on `P_1, P_2, P_3 != O`:* set `e_i(B) := p_{i,lab}(B) + p_{i,wj}(B) >= 0`. Since `0 <= p_i(B), p^*(B) <= KB_C132` and `p_i(B) - p^*(B) <= e_i(B)` pointwise:
   $$p_1 p_2 p_3 - (p^*)^3 = (p_1 - p^*)p_2 p_3 + p^*(p_2 - p^*)p_3 + (p^*)^2(p_3 - p^*) \le \text{KB\_C132}^2\big(e_1(B) + e_2(B) + e_3(B)\big).$$
   Summing over all `B` gives `sum_B p_1 p_2 p_3 <= sum_B p^*(B)^3 + 3*KB_C132^2*(D_LAB_132_MAX + 3*D_WJ)`.
3. *Expansion of `X`-independent `sum_B p^*(B)^3 = (27/(r - 1)^3)*sum_B sum_{v_1,v_2,v_3 in R_M^{max} cap B} m(v_1)m(v_2)m(v_3)`:*
   - *Diagonal (`v_1 = v_2`, `v_1 = v_3`, or `v_2 = v_3`):* using `m^2 = 2m` and nonnegativity, each of the 3 diagonal equations contributes `2*(sum_{R_M^{max} cap B} m)^2`, so `<= (27/(r-1)^3)*6*sum_B (sum m)^2 = (18/(r-1))*sum_B p^*(B)^2 <= (18/(r-1))*PAIRM_L2`.
   - *Off-diagonal (`v_1, v_2, v_3` pairwise distinct; `v_2 = v_1 + delta_1`, `v_3 = v_1 + delta_2` with `delta_1, delta_2 in Delta_132 \ {0}`, `delta_1 != delta_2`):* expanding `(1 + chi(v_1))(1 + chi(v_2))(1 + chi(v_3))`, the `1` term gives `<= sum bar{p}(B)^3 <= _L3_TERM1`. For each of the `7` non-empty subsets `S subseteq {0, delta_1, delta_2}`, distinctness of shifts mod `p` implies `F_S(v) = prod_{d in S}((v + d)^3 + 7)` is squarefree of degree `3|S|` (§5.1 Step 2), so Schmidt Thms 2C/2G give `<= (3|S| + 1)*SQRT_P_UP`, summing over all 7 subsets to `3*4 + 3*7 + 1*10 = 43*SQRT_P_UP`. By Step 2, the 3-translate `R_M^{max}` Fourier norm is `<= 2*12^3*B_1^2 = 3,456*B_1^2` and the 3 shared-phase bin-agreement intervals have norm `<= B_1^3 < B_1^4`. Summing over `<= _DELTA_132_UB^2` pairs gives `<= _L3_SCHMIDT < 2^-318`.
   Adding all 5 terms gives verbatim `PAIRM_L3` (`c19c_l3_l4`).

**Step 6 (Strictly-`B_1 != B_2` `PAIRM_L4_OVF <= 1.014624*64*2^-396` for arbitrary `(X_1, r_1), ..., (X_4, r_4)`):**
Let `E_4 := {exists h, B != B' in S(h) : B_{X_1}(P_1) = B_{X_2}(P_2) = B, B_{X_3}(P_3) = B_{X_4}(P_4) = B'}`.
1. *Zero-point peel-off:* if `P_1 = O` (prob `1/r`, even if `P_1 = O` emitted any worst-case bucket `B_1 in S(h_1)`), `P_2` hits `B_1` with prob `<= KB_C132 + 1/r = PAIRM_MAX` and independently `(P_3, P_4)` match in `S(h_1)` with prob `<= 2/r + sum_{B' in S(h_1)} p_3(B')p_4(B') <= S2_OVF_MAX + 2/r`; unioning `i in {1..4}` gives `<= (4/r)*PAIRM_MAX*(S2_OVF_MAX + 2/r)`.
2. *Approximate-label 2-pair telescoping on `P_1..P_4 != O`:* let `r_{12}(B) := (p_1(B)p_2(B) - p^*(B)^2)_+` and `r_{34}(B') := (p_3(B')p_4(B') - p^*(B')^2)_+`. Pointwise on every `h` and `B != B' in S(h)`:
   $$p_1(B)p_2(B)p_3(B')p_4(B') - p^*(B)^2 p^*(B')^2 \le r_{12}(B)\,p_3(B')p_4(B') + p^*(B)^2\,r_{34}(B').$$
   Summing `B' in S(h) \ {B}` gives `<= S2_OVF_MAX` (uniformly over `X_3, X_4`), and summing `B in S(h) \ {B'}` gives `<= S2_OVF_MAX`; then summing over all `h` (partitioning all buckets `B`) and applying Step 4 (`sum_B r_{12}(B), sum_{B'} r_{34}(B') <= _L2_BND`) yields `<= sum_h sum_{B != B' in S(h)} p^*(B)^2 p^*(B')^2 + 2*S2_OVF_MAX*_L2_BND`.
3. *Expansion of `X`-independent `sum_h sum_{B != B' in S(h)} p^*(B)^2 p^*(B')^2 = (81/(r-1)^4)*sum_h sum_{B != B'} sum_{v_1,v_2 in R_M^{max} cap B, w_1,w_2 in R_M^{max} cap B'} m(v_1)m(v_2)m(w_1)m(w_2)`:*
   Because `B != B'` are disjoint buckets, `{v_1, v_2} cap {w_1, w_2} = empty` automatically!
   - *Diagonal (`v_1 = v_2` or `w_1 = w_2`):* `m^2 = 2m` on `v_1 = v_2` gives `(6/(r-1))*sum_h (sum_{B in S(h)} p^*(B))*(sum_{B' in S(h)} p^*(B')^2) <= (6/(r-1))*S1_OVF_MAX*sum_{all B'} p^*(B')^2 <= (6/(r-1))*S1_OVF_MAX*PAIRM_L2`; symmetrically for `w_1 = w_2`, totaling `<= (12/(r-1))*S1_OVF_MAX*PAIRM_L2`.
   - *Off-diagonal (`v_1, v_2, w_1, w_2` all 4 pairwise distinct; `v_2 = v_1 + delta_1`, `w_1 = v_1 + delta_3`, `w_2 = w_1 + delta_2` with `(delta_1, delta_2, delta_3) in Delta_132^2 x Delta_126`):* the `1` term gives `<= sum_h sum_{B != B'} bar{p}(B)^2 bar{p}(B')^2 <= _L4_TERM1`. For each of the `15` non-empty subsets `S subseteq {0, delta_1, delta_3, delta_3 + delta_2}`, distinctness of all 4 shifts implies `F_S` is squarefree of degree `3|S|`, giving Schmidt bounds summing to `4*4 + 6*7 + 4*10 + 1*13 = 111*SQRT_P_UP`. The 4-translate `R_M^{max}` Fourier norm is `<= 2*12^4*B_1^2 = 41,472*B_1^2`. For the bin indicator, write `1[B != B'] = 1[all in S(h)] - 1[B = B']`: on `1[all in S(h)]`, Step 2 collapses all `d1` equalities to `1` interval (`B_1`), all `d2` equalities to `1` interval (`B_1`), `(b(u_1) = b(u_2), b_lo(u_1) = b_lo(w'_1))` on the shared phase `2^46 u_1 mod p` to `1` interval (`B_1`), and `b(w'_1) = b(w'_2)` to `1` interval (`B_1`), giving `B_1^4 < B_1^5`; on `1[B = B']`, all 4 agree in `d1, d2, b`, giving `B_1^3 < B_1^4`; by the triangle inequality, `<= B_1^5 + B_1^4`. Summing over `<= _DELTA_132_UB^2*_DELTA_126_UB` triples yields `<= _L4_SCHMIDT < 2^-427`.
   Adding all 5 terms gives verbatim `PAIRM_L4_OVF` (`c19c_l3_l4`). For `A(X) < 2^246` (`K_MINE_FILT = 10`), `s_hi >= 2^34` slice filter, and upgraded Dirichlet builders (`E_Z_CARRY = 0`), see `success.md` §7.6.
