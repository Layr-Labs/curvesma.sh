# Self-Contained Derivations of `D_SITES`, `E_FIX`, `D_YGEN`, `D_BATCH`, Lemma R (`D_LAB_SYM/2`), `NWIN`, 8-Sub-Interval `KB_C132`, Monotone `S2_OVF_MAX`, `PAIRM_L2` (L2 + Schmidt), `MUL_F128` 18-Slot Error Bounds, Fused `bwd`, and `OVF_CHAIN_VISITS`

This companion proof makes every quantitative premise in `certificate.py` self-contained without relying on external accepted claims. Assembly references are to the restored sources in `runtime.json` and `runtime2.json`, and every constant matches `certificate.py`.

Throughout, `p = 2^256 - C0` with `C0 = 2^32 + 977`, `r = |G|` (secp256k1 prime order, `r < p`), `BETA_P` satisfies `BETA_P^2 + BETA_P + 1 == 0 (mod p)`, `TWB = 2 / (r - 1)`, `L_CHAIN = YROUNDS * YPC = 15887 * 33 = 524,271`, `MX = 60`, `Q2 = MX * L_CHAIN = 31,456,260`, `QP = Q2 / 2 = 30 * L_CHAIN = 15,728,130`, `CH = 2^21 = 2,097,152`, `B_CAP = 2^25 - 1`, `CHK = 2`, and `FIX_BATCH = 240 * CH = 503,316,480`.

---

## 1. Batch-Kernel Exceptional Events (`D_SITES`, `D_YGEN`, `D_BATCH`) and Metered Fixup Expectation (`E_FIX`, `FIXUPS`, `EF_Q`, `d_f`)

### 1.1 Exhaustive Macro Inventory of `fwd` and `bwd`

For a fixed pool 60-tuple `(X_0, ..., X_59)` (partitioned into `H = 10` hexads `{0..5}, ..., {54..59}` of three pairs `(X_(2q), X_(2q+1))`, `q in {0..29}`) and a chunk of `n <= CH` input points `Y_0, ..., Y_{n-1}` (`60n <= 60*CH` incidences, `360n <= 360*CH` emitted leaves), `kernels/ytransport.s:ychunk` executes:

1. **`ycoin` (`ytransport.s`):** draws a fresh blinding scalar `rho` uniformly from `[1, r)` (outside the separately charged `COIN_FAIL_PH13` event), leaving `rho` in registers `(x24, x25, x26, x27)`. Because `1 <= rho < r < p`, `rho` is nonzero modulo `p`, and is independent of `X`, of all `Y_u`, and of the slice partition `s(Y) = (x(Y)^3 mod p) >> 212`.
2. **`fwd` (`leaf.s`, `K = 6` `FWD60_ONE`):** for each `Y_u` and hexad `h in {0..9}` (`10n` sextic steps `s = 0..10n-1`): sums `A(Y_u)^6` (`< p`) + per-`G` constant `G_SUB_CONST` (`< p`) + `12` shared rows (`7` non-canonical `tbld_p1_dir` `K6_32` `< 2^256` and `5` non-canonical `tbld_p1_dir` `K6_8` `< 2^256`) via **10 `LKFOLD4` (`BLK`) per `Y`**, then multiplies `acc_s` by `Q_s` via `P1X` (`RF` + 3 `SHX` + 3 `RA` + 1 `FDX` -> **30 `SHX` and 10 `FDX` per `Y`**).
3. **`fe_inv` (`secp_fe.s`):** inverts `acc_{10n} = rho * prod_{j < 10n} Q_j mod p` via wrap-free non-canonical `fe_mul_r_nc` (`REDC_NC_OUT`) and hoisted `SQR_TBL_NC_BODY_H` (`fe_sqr1_nc_h` + looped `fe_sqr_k_nc_h`), finishing with final canonical `RED` into `[0, p)`.
4. **`bwd` (`leaf.s`, `2x E60` = `K6_PREP_HI_LATCH_60` + `60` inc + `37`-insn `BWD_R2_PREFIX` + `60` inc):** sweeps `Y`s in reverse. Per `Y`:
   - **`K6_PREP_HI_LATCH_60` + `9x K6` blocks:** `add x4, x29, #192; ld64b x8, [x4]` + `sub x1, x12, #64` loads `(inv_acc[0..3], fwd_acc_ptr, T_LATCH+2496)` before 5x (`PAIR7C_I` + `PAIR7C`) unpacks `inv(Q_0..Q_9)` (`10` unchecked `FDX_U`, `WLT[9]`, `-2^128`) and `inv_acc` (**30 `SHX`**, **10 checked `FDX`**); `15 * R_PAIR` (`30` unchecked `madd` folds, `WLT[2]`, `c <= 8`, `-2^64`) evaluates `R_0..R_29`; `10 * SPLIT3_BODY` yields `inv(P_0..P_29)` (**30 `SHX`**, `30` unchecked `FDX_U`, `WLT[3]`, `-2^128`).
   - **`30 * C1BSPLIT_BDAY`:** for `q in {0..29}`, computes `D_(2q+1) = A(Y_u) - A_(2q+1)` via **1 checked `FS`** (`30/Y`), forms `z_(2q)` (**3 `SHX`**, `90/Y`, + unchecked fold 1 `WLT[0]`), and forms `z_(2q+1)` (unchecked fold 2 `WLT[1]`), using `ld64b x18, [x4]` / `ld64b x18, [x12]` so `x29 = G34_SCRATCH_K6` is preserved.
   - **Incidence stage (`EO_INC_BODY`/`EO_INC_FS_HOT`/`EO_INC_B0_NEW` + `NETK_Z`/`NETK_FS_Z`/`NETK_B0_Z`, 60/Y, `523.5` mean base insns/inc):** once per `Y`, `K6_PREP_TAIL` loads all 7 `sp`-pointers via 1 `ld64b x6, [x4]` from `[sp-128]`, stores `(sp+64, sp+128)` at `[x29,#384..#399]`, `sp+192` at `[x29,#440]`, `sp-64` at `[x29,#504]`, `(sp+256, sp+320)` into Slice-1 (`[x29,#3752..#3767]`), and `sp+384` into Slice-2 (`[x29,#3824]`); each incidence loads its aperture line via `C1BSPLIT` 3-word packing (`ld64b x20,[x19]` odd / persistent `x22=x29+320` `ld64b x8,[x22]; ld64b x20,[x14]` even), runs quarter-scaled `SQ_TBL` (`37` insns w/ global `SQ_M0` `LDP` & `SQ_D` `LDR`, `SQ_2` words 6..7 loading `x18=x29+384`, `x19=x29+3712`), fixed-wire 5-bank `st64b x8, [x22]` at `Z_TRIG(j)`, 3-block even-aligned `x20/x10/x22` ping-pong (`1` `ld64b x20,[x18]` + Slice-1 `ld64b x10,[x19]` + Slice-2 `ld64b x22,[x17]` with `w7 -> x29` self-reload), `5` unchecked `madd` folds (`WLT[4..8]`, `k_madd = 5`, `0` `SD`), packed `F_fast` + `MUL_F128`/`MUL_F128_O2_IP` + `st64b x10/x16,[x29]`, `(x13,x14)` `-Y` retention, live `(x1,x30)` `(bE0+bO0)` across Slice 2, `ld64b x16,[x11]` (`x11=x29+448` from `Y_VIEW` `[632]`), inline zero-`b` `NETK_Z`/`FS_Z`/`B0_Z` (`EM_D_TO` + cold-inlined `FS_TAIL_EXIT` loading `A(Y)`+`x29+256` via persistent `x23=sp-64` / `BWD_LOOP_TAIL_EXIT`).

Counting metered `SD` sites per `Y` (`MX = 60`) gives `SHX = 180`, `FDX = 20`, `FS = 30`, `BLK = 10` (`sum = 240`, matching `FIX_SITES_Y`) and **`FIX_BATCH = 240 * CH = 503,316,480`** per chunk.

### 1.2 Exact Macro Analysis: Overflow Defects (`SITES`) vs. Metered Fixups (`FIXUPS`)

**First-defect union principle.** Order all arithmetic steps chronologically. When bounding the probability that step `k` is the **first** step to suffer an exceptional event (zero denominator, `yround` defect, non-canonical inverse, or `SHX`/`FDX` carry drop), every earlier step `j < k` executed cleanly, so every 256-bit input to step `k` lies in `[0, 2^256)` and equals its exact field residue mod `p`:

1. **`LKFOLD4` (`leaf.s`, `BLK`, `0` defects, `FIX_LK7 = 21*C0*2^192`):**
   `FWD60_ONE` sums 14 terms (`A(Y)^6, G_SUB_CONST < p`, 12 `K6_32`/`K6_8` rows `< 2^256`; sum `< 14*2^256`) into `(low, c)` with `0 <= low < 2^256`, `0 <= c <= 13`. Let `U = low + c*2^256 == clean (mod p)`, `clean in [0, p)`.
   - *Zero overflow:* `a = (s + c*C0) mod 2^64` (`c*C0 <= 13*C0 < 2^64`, so `a < s` iff `s + c*C0 >= 2^64`). On wrap, `subs/adcs/adcs` propagates `+1`, and if limb 3 wraps (`hs`), adds `C0` to `a`; since wrap implies `a < 13*C0`, `a + C0 < 14*C0 << 2^64` never overflows (`0` entries in `SITES`).
   - *Fixup cardinality:* `U = clean + k*p` gives `low + c*C0 = clean + (k - c)*p < 2*p`, so `k - c in {0, 1}`. Either `k = c` (`clean mod 2^64 < c*C0`) or `k = c + 1` (`clean < (c + 1)*C0`), covering `<= 14*C0*2^192 < 21*C0*2^192 = FIX_LK7` residues. (`R_PAIR` uses unchecked `madd`, `WLT[2]`.)

2. **`FS` (`leaf.s`, `0` defects, `FIX_SUB = C0*2^192`):**
   In `C1BSPLIT_BDAY`, `FS` subtracts canonical `A_(2q+1) < p` from canonical `A(Y) < p`.
   - *Zero underflow:* if `A(Y) >= A_(2q+1)`, no fixup runs. If `A(Y) < A_(2q+1)`, `2^256 + A(Y) - A_(2q+1) >= C0 + 1`, so subtracting `C0` yields `>= 1` (`0` entries in `SITES`).
   - *Fixup cardinality:* fixup runs iff `A(Y) < A_(2q+1)` and `((2^256 + A(Y) - A_(2q+1)) mod 2^64) < C0`, i.e., `clean mod 2^64 >= 2^64 - C0`: `(2^192 - 1)*C0 < C0*2^192 = FIX_SUB` residues.

3. **Unchecked `EO` (`madd` on all 5 coordinates `E_0, E_2, O_0, O_1, O_2` inside `EO_INC`):**
   `EO_INC` folds all five 4-limb 5-bank `Z_0/1`/`Z2_0/1`/`ZZ2_W2` window sums (`E_0, E_2, O_0, O_1` with `c <= 4` and `O_2` with `c <= 2`) via 1-insn unchecked `madd` (`0` metered `SD` sites; accounted in Lemma V alongside `PAIR7C` `inv(Q_h)` `FDX_U` `WLT[9]`, `R_PAIR` `w = 9`, `SPLIT3_BODY` `FDX_U` as `WLT[4..8]` with `k_madd = 5`, `8` `(e_Q, e_R, e_P)` regimes, `D_M = 259,200`, `D_M_MAX = 311,040`, `D_WLT <= 2^-22.4902`).

4. **`SHX` (`leaf.s`, defect `SHX_BAD = 2^64 * 2^33 = 2^97`, fixup `FIX_ROW = C0*2^192`):**
   Given a 256-bit input `U = (a, p_1, q_2, d) in [0, 2^256)`, `SHX` computes `2^64*U mod p` as `l = (d*C0) mod 2^64`, `h = floor(d*C0/2^64) < C0`, and `(a + h, p_1, q_2)` with carry propagation via `adds/adcs/adcs`.
   - *Overflow defect (`SHX_BAD = 2^97`):* the carry out of `adcs \q, \q, xzr` is dropped iff **all three** hold simultaneously: (i) `p_1 = 2^64 - 1` (1 choice), (ii) `q_2 = 2^64 - 1` (1 choice), and (iii) `a >= 2^64 - h` (`h = floor(d*C0/2^64)` choices for each `d in [0, 2^64)`). Summing over all `d in [0, 2^64)` gives the exact integer count of overflowing `U in [0, 2^256)`:
     $$N_{\text{SHX}} = \sum_{d=0}^{2^{64}-1} \left\lfloor \frac{d \cdot C_0}{2^{64}} \right\rfloor = \frac{(2^{64} - 1)(C_0 - 1) + \gcd(2^{64}, C_0) - 1}{2} < 2^{63} C_0 < 2^{96} < 2^{97} = 2^{64} \cdot 2^{33} = \text{SHX\_BAD}$$
     (verified exactly in `math_checks.py`; `SHX_BAD / N_SHX > 3.9999`). Because every `U in [0, 2^256)` determines a unique residue `U mod p`, and at the `s`-th `SHX` (`s in {0, 1, 2}`) of `P1X`, `PAIR7C`/`PAIR7C_I`, `SPLIT3_BODY`, or `C1BSPLIT_BDAY` we have `U == 2^(64*s) * V (mod p)` with `2^(64*s)` invertible mod `p`, at most `N_SHX < SHX_BAD` clean residues of `V mod p` can trigger an overflow at that `SHX` site.
   - *Fixup cardinality (`FIX_ROW = C0*2^192`):* the fixup branch (`b.lo 9f` not taken) executes iff `a + h >= 2^64`, requiring `a >= 2^64 - C0`. Counting both canonical `U = U_clean < p` (`(2^192 - 1)*C0` residues) and non-canonical `U = U_clean + p < 2^256` (`<= C0` residues with `U_clean < C0`) gives at most `C0*2^192 = FIX_ROW` residues of `V mod p`.

5. **`FDX` (`leaf.s`, defect `FOLD_BAD = 2^66 * C0`, fixup `FIX_FOLD = (2^66 + 1)*2^128*C0`):**
   In `P1X` and `PAIR7C`/`PAIR7C_I` `inv_acc` (while `PAIR7C`/`PAIR7C_I` `inv(Q_h)` and `SPLIT3_BODY` use unchecked `FDX_U`, handled in Lemma V as `WLT[9]` and `WLT[3]`), `RF` + three `RA`/`RA4` rows form the exact integer sum `S = sum_{k=0}^3 a_k * U_k` of four `64 x 256`-bit products (`a_k < 2^64`, `U_k < 2^256`). Thus `S <= 4*(2^64 - 1)*(2^256 - 1) < (2^66 - 4)*2^256`. Writing `S = L + T*2^256` with `L = (e, f, y, z) in [0, 2^256)` and `T = i + j*2^64`, we have `0 <= T < 2^66 - 4`, hence `j <= 3`. Therefore:
   - In `RA`/`RA4`, `adc \j, \y, xzr` never overflows (`j <= 3`).
   - In `FDX`, `madd \h, \j, x4, \h` computes `floor(i*C0/2^64) + j*C0 <= 4*C0 - 1 < 2^35 << 2^64`, so `(l, h)` equals the exact 128-bit product `T * C0 < 2^66 * C0 < 2^99`.
   Let `S == clean (mod p)` with `clean in [0, p)` and `S = clean + q*p = clean + q*2^256 - q*C0`. Then `L + T*C0 = clean + (q - T)*p`. Because `0 <= L + T*C0 < 2^256 + 2^99 < 2*p`, we have `q - T in {0, 1}`.
   - *Overflow defect (`FOLD_BAD = 2^66 * C0`):* `FDX` drops a carry out of `adc \z, \z, xzr` iff `L + T*C0 >= 2^256`. If `q = T`, `L + T*C0 = clean < p < 2^256` (no overflow). If `q = T + 1`, `L + T*C0 = clean + p = clean + 2^256 - C0`, so `L + T*C0 >= 2^256` implies `clean >= C0`, while `L < 2^256` implies `clean = L - 2^256 + (T + 1)*C0 < (T + 1)*C0 <= 2^66 * C0`. Hence `clean in [C0, 2^66 * C0)`, which has strictly fewer than `2^66 * C0 = FOLD_BAD` residues in `[0, p)`.
   - *Fixup cardinality (`FIX_FOLD = (2^66 + 1)*2^128*C0`):* the fixup branch (`b.lo 9f` not taken) runs iff `(L mod 2^128) + T*C0 >= 2^128`. If `q = T`, `L = clean - T*C0`, so `(L mod 2^128) + T*C0 >= 2^128` iff `clean mod 2^128 < T*C0 < 2^66*C0`. If `q = T + 1`, `clean < (T + 1)*C0 <= 2^66*C0` (already inside `clean mod 2^128 < 2^66*C0`). Across the `2^128` blocks of size `2^128` covering `[0, p)`, there are at most `2^128 * 2^66 * C0 < (2^66 + 1)*2^128*C0 = FIX_FOLD` residues `clean in [0, p)`.

### 1.3 Exact Correspondence Table (`SITES`, `FIXUPS`) and Fiber Multiplicities (`<= 36`, `<= 24`, `<= 12`, `<= 6`)

For any fixed residue `c in F_p`, the probability (per evaluation of a site, outside zero denominators `D_j = 0`) that the site's clean operand hits `c` is bounded by `mult / (r - 1)`:

- **`rho`-blinded sites (`P1X`, `PAIR7C`/`PAIR7C_I` `SHX` and `inv_acc` `FDX`):** the clean operand is `acc_s`, `acc_{s+1}`, `inv_acc_{s+1}`, or `inv_acc_s` (times invertible `2^(64*k)` for `SHX`). Conditioned on arbitrary `X`, arbitrary slice `s`, and arbitrary nonzero `Y_0, ..., Y_{n-1}`, the maps `rho -> rho * u mod p` and `rho -> rho^{-1} * u mod p` (`u != 0`) are **injective** on `[1, r)` (since `r < p`), giving exact fiber multiplicity **`1 <= 36`**.
- **Sextic sites (`FWD60_ONE` `BLK`, `SPLIT3_BODY` `SHX` on `inv(Q_h)`):** the clean operand is `Q_h = prod_{i=6h}^{6h+5}(y_Y^2 - A_i)` or `1 / Q_h mod p`. Fixing `Q_h = c` (or `1/Q_h = c != 0`) is degree `6` in `y_Y^2` (at most `6` roots for `y_Y^2`, `2` signs `+-y_Y`, and `3` cube roots `x_Y`), giving at most **`36`** points `Y in G \ {O}`. (`PAIR7C`/`PAIR7C_I` `inv(Q_h)` uses unchecked `FDX_U`, accounted in Lemma V as `WLT[9]`, `f = 36`.)
- **Quartic & quadratic pair-inverse unchecked sites (`R_PAIR` `madd` and `SPLIT3_BODY` `FDX_U`):** clean operands `R_q` (deg `4` in `y_Y^2`, fiber `<= 24`) and `1 / P_q` (deg `2` in `y_Y^2`, fiber `<= 12`) are accounted in Lemma V (`WLT[2..3]`, `success.md` Section 7.4) with `0` metered `SD` sites.
- **Single-difference sites (`C1BSPLIT_BDAY` `FS` and `SHX`):** the clean operand is `D_(2q+1) = y_Y^2 - A_(2q+1) mod p` (times `2^(64*k)`), fixing `y_Y^2` uniquely -> at most **`6 <= 36`** points `Y in G \ {O}`.
- **Unchecked `EO` (`madd` on all 5 coordinates in `EO_INC`):** all five `EO_INC` folds (`E_0, E_2, O_0, O_1, O_2`) are unchecked 1-insn `madd`s (`0` metered `SD` sites; accounted in Lemma V as `WLT[4..8]`, `k_madd = 5`).

The table below gives the exact 1-to-1 correspondence between all shipped metered macros in `kernels/leaf.s`, `SITES` (`certificate.py`), and `FIXUPS` (`certificate.py`):

| # | Kernel macro (`leaf.s`) | Clean operand | Per-chain count | True fiber | Charged `mult` | `SITES` defect bound | `FIXUPS` trigger bound |
|---|---|---|---|---:|---:|---|---|
| 1 | `FWD60_ONE` (`10 LKFOLD4`) | `Q_0..Q_9` (deg 6 in `A`) | `10*L_CHAIN` | `<= 36` | `36` | `0` (exact, `c <= 15`) | `FIX_LK7 = 21*C0*2^192` |
| 2 | `P1X` (`30 SHX`, `10 FDX`) | `2^(64k) acc_s`, `acc_{s+1}` | `30, 10 * L_CHAIN` | `<= 1` | `36` | `SHX_BAD`, `FOLD_BAD` | `FIX_ROW`, `FIX_FOLD` |
| 3 | `PAIR7C`/`PAIR7C_I` (`30 SHX`, `10 FDX`) | `inv_acc` (`inv(Q_h)` uses `FDX_U`, `WLT[9]`) | `30, 10 * L_CHAIN` | `<= 1` | `36` | `SHX_BAD`, `FOLD_BAD` | `FIX_ROW`, `FIX_FOLD` |
| 4 | `SPLIT3_BODY` (`30 SHX`) | `2^(64k) inv(Q_h)` | `30 * L_CHAIN` | `<= 36` | `36` | `SHX_BAD` | `FIX_ROW` |
| 5 | `C1BSPLIT_BDAY` (`30 FS`, `90 SHX`) | `D_(2q+1)`, `2^(64k) D_(2q+1)` | `30, 90 * L_CHAIN` | `<= 6` | `36` | `0`, `SHX_BAD` | `FIX_SUB`, `FIX_ROW` |

Hence `D_SITES_tight = L_CHAIN*(1680*SHX_BAD + 20*FOLD_BAD)/(r - 1)` (true fibers `2*(840, 10)`), while `certificate.py` charges `D_SITES = L_CHAIN*(6480*SHX_BAD + 720*FOLD_BAD)/(r - 1) <= 2^-127.0487`, leaving fiber slack `> 2^-125.41`.

### 1.4 `D_YGEN`, 256-Chain Propagation Slack, `D_BATCH`, `g_def`, `E_FIX`, `EF_Q`, and `d_f`

1. **`D_YGEN = YROUNDS * (YPC + 34) / (r - 1)` (`certificate.py`):**
   In `kernels/secp_fe.s:yfwd_chain` and `ybwd_chain`, every field operation is exact mod `p` (zero carry drops) using wrap-free non-canonical `FE_MUL_R_NC_BODY` (`REDC_NC_OUT`) / hoisted `SQR_TBL_NC_BODY_H` and exact `fe_mul_f`, `fe_mul_r`, `fe_inv`, `FADD`, `FSUB`, `RED` (finishing in canonical `[0, p)`). In each of the `YROUNDS = 15,887` rounds of a chain `(C, S)` (`C` uniform on `G`, `S != O`), the only exceptional events are:
   - any of the `17` chord denominators `x([33]S) - x(C)` or `x([i]S) - x(C)` (`1 <= i <= 16`) vanishing (`C = +- [i]S`, `2*17 = 34` values of `C` per fixed `S`), or
   - any of the `YPC = 33` emitted points `C + delta*S` (`delta in [-16, +16]`) equalling `O` (`YPC = 33` values of `C`).
   Unioning over `YROUNDS` rounds gives `<= YROUNDS * (YPC + 34) / r <= YROUNDS * (YPC + 34) / (r - 1) = D_YGEN <= 2^-235.9783`.

2. **Chunk defect probability `D_BATCH` (`certificate.py`), 256-chain `yround` propagation, and global union `g_def` (`certificate.py`):**
   Adding the zero-denominator (and legacy single-inverse canonicality) event `Q2 * 6*(C0 + 1)/(r - 1)` and `D_PAIR_INVERSE_CHAIN = 730*(C0 + 1)*L_CHAIN/(r - 1)` (`10*36` on `inv(Q_0..Q_9)` + `30*12` on `inv(P_0..P_29)` + `10*1` on `inv_acc`, `success.md` Section 7.5), and scaling per-chain rates (`L_CHAIN` points) to a chunk of `CH` points via `CH / L_CHAIN` plus `CH * D_YGEN`, yields:
   $$D_{\text{BATCH}} = \frac{\text{CH}}{L_{\text{CHAIN}}}\left(D_{\text{SITES}} + Q_2 \frac{6(C_0 + 1)}{r - 1} + D_{\text{PAIR\_INVERSE\_CHAIN}}\right) + \text{CH}\cdot D_{\text{YGEN}}.$$
   *Exact accounting for shared 256-chain `yround` inversion and slice partitioning:*
   - In `secp_fe.s:yround`, one `fe_inv` is shared across `YB = 256` chains of a generation batch, so a single `yround` zero denominator on one chain can corrupt up to `256` chains (`256 * L_CHAIN` points `Y`, hence up to `256 * L_CHAIN` distinct slice chunks, and `256 * L_CHAIN * 360*CH` emitted leaves in the worst case where every corrupted `Y` lands in a distinct full chunk of `360*CH` leaves / `FIX_BATCH` fixup sites).
   - For **`g_def = NODES * q1p * CHK * D_BATCH`** (global union bound over the entire run): the event "any defect occurs anywhere in the run" is determined solely by the **origin** of the first defect. Across all `NODES * q1p * L_CHAIN` `(m, Y)` evaluations across all slices, the union of all origin events has probability at most `NODES * q1p * (D_SITES_tight + Q2*6*(C0+1)/(r-1) + D_PAIR_INVERSE_CHAIN + D_YGEN) <= NODES * q1p * CHK * D_BATCH = g_def` (since `CHK * CH / L_CHAIN = 8.0003 > 1`).
   - For **local expected-work (`DEFV`/`DEFK2`/`DEFL`/`DEFJ`) and defect-induced fixups in `E_FIX`**: in a `(c' mod 2^9, m)` class in round `k` (`2^44` chains, `2^44 * L_CHAIN` points `Y`, `360 * 2^44 * L_CHAIN` leaves), each batch-kernel defect at a single `Y'` poisons at most `1` chunk (`<= 360*CH` leaves, `<= FIX_BATCH` fixups), contributing `(360*CH) * (2^44 * L_CHAIN) * (tight batch-kernel defect rate per Y')` expected corrupted leaves, while a `yround` origin defect on one of the `2^44` chains (probability `<= D_YGEN`) poisons at most `256` chains = `256 * L_CHAIN` chunks (`<= 256 * L_CHAIN * 360*CH` leaves and `<= 256 * L_CHAIN * FIX_BATCH` fixups). Dividing by the class leaf count `360 * 2^44 * L_CHAIN`, the exact effective per-leaf chunk-defect rate is at most:
     $$D_{\text{eff}} := \frac{\text{CH}}{L_{\text{CHAIN}}}\left(D_{\text{SITES,tight}} + Q_2 \frac{6(C_0 + 1)}{r - 1} + D_{\text{PAIR\_INVERSE\_CHAIN}}\right) + 256\cdot \text{CH}\cdot D_{\text{YGEN}}.$$
     Compare `D_eff` to `D_BATCH`: the extra `255 * CH * D_YGEN < 2^-206.9` is smaller than the unused fiber slack `(CH / L_CHAIN) * D_SITES_slack > 2^-125.5` by more than **`2^81`-fold** (`math_checks.py` verifies `D_eff < D_BATCH` in exact rationals)! Likewise, for defect-induced fixups per virtual node, `(L_CHAIN / CH) * D_eff * FIX_BATCH < CHK * D_BATCH * FIX_BATCH` directly from `D_eff < D_BATCH` and `L_CHAIN / CH = 0.2500 < 2 = CHK`.

3. **Expected fixups `E_FIX`, `EF_Q`, and slice-averaged meter tail `d_f` (`certificate.py`):**
   Each `SD`/`SD_B` (`leaf.s`) executes `stadd x4, [\t]` (`fwd`, `x4 = C0`) or `stadd x0, [\t]` (`bwd`, `x0 = C0 = 2^32 + 977`), and `ychunk` (`ytransport.s`) adds `x0 >> 32` and `x5 >> 32` into the 128-bit cumulative meter `(meter_lo, meter_hi)` (`DELTA_F = 2^100`, stop threshold **`DELTA_F - 2*FIX_BATCH`**). Because `FIX_BATCH * C0 < 2 * FIX_BATCH * 2^32` (checked in `certificate.py:c_meter_guard`), even a chunk triggering every one of its `FIX_BATCH` `SD` sites increments the meter by `< 2 * FIX_BATCH`, so the stop threshold `DELTA_F - 2*FIX_BATCH` guarantees the meter never exceeds `DELTA_F`.
   Given `(X in G_X, I_alpha = 1)` for a target pair `alpha = {L_1, L_2}` (`B_in = {(c_1, k_1), (c_2, k_2)}`), let `Z_s` denote the total number of `SD` triggers across all `q1p` rounds at slice `s` of class `(c_1 mod 2^9, m_1)` on the event `G_def^c` (no batch defect anywhere in the run; the complement event is bounded by `CHK * D_BATCH` in `d_f` and by `g_def` in `glob`). Decompose `Z_s = Z_s^{(in)} + Z_s^{(out)}`, where `Z_s^{(in)}` counts `SD` sites on points `Y` belonging to `alpha`'s two chains `(c_1, k_1), (c_2, k_2)` and `Z_s^{(out)}` counts `SD` sites on points `Y'` from all remaining chains:
   - **`Z_s^{(in)}`:** `alpha`'s two chains contain at most `2 * L_CHAIN = 1,048,542 < CH` points `Y` total across all rounds, hence at most `240 * 2 * L_CHAIN < 240 * CH = FIX_BATCH` `SD` sites of their own (contributing `< FIX_BATCH * C0 / 2^32 < 2 * FIX_BATCH` to the meter; together with `ychunk`'s `2 * FIX_BATCH` stop guard, `< 4 * FIX_BATCH << 34 * FIX_BATCH`). Each `(node, round)` executes `yconsume`/`ychunk` across `N_SUB = 1,024` sub-slices (`SUB_BITS = 10`, `K_S = 54`), closing a chunk before overflowing `CH` so consecutive pairs `(c_{2j-1}, c_{2j})` satisfy `c_{2j-1} + c_{2j} >= CH + 1`; deterministically `#chunks(T) <= 1 + 2*floor(T/(CH+1)) <= 31` for all `T <= B_CAP`, so `E[#chunks] <= 1 + 2*L_CHAIN/(CH + 1) <= 1.499984 < 2 = CHK`.
   - **`Z_s^{(out)}` (no independence of `P1X` triggers from `alpha` assumed!):** Do **not** assert that `Z_s^{(out)}` is independent of `(I_alpha, s_1)`; instead bound `E[Z_s^{(out)} | I_alpha = 1]` directly by linearity of expectation over every site of every non-`alpha` point `Y'` in the `2^44` chains of class `c_1 mod 2^9` (summed over all `s in [0, 2^44)`):
     - At any **`rho`-blinded site** (`P1X` `SHX`/`FDX`, `PAIR7C`/`PAIR7C_I` `SHX` and `inv_acc` `FDX`) of a non-`alpha` point `Y'`: even if `Y'` shares a chunk with points of `alpha`'s chains under **any** fabric schedule and `B_DATA` `LDADD` archive ordering (so `prod_{j < s} Q_j` depends on `alpha` and schedule), **condition on the entire sealed `B_DATA` ordering and ALL `Y` values in the chunk (and on `I_alpha = 1`, `X`, and `s`)**. Because `ychunk` draws the chunk's `rho` freshly via `RNDR` from `[1, r)` **after `ybank_seal`**, independently of `(I_alpha, X, all Y, archive order, fabric schedule)`, injectivity of `rho -> rho * u mod p` and `rho -> rho^{-1} * u mod p` (`u != 0` on `G_def^c`) gives `P(SD triggers at site | I_alpha = 1, X, all Y, order) <= bad * 1 / (r - 1) <= bad * 36 / (r - 1)` **pointwise for every schedule**!
     - At any **unblinded site** (`FWD60_ONE` `BLK`, `PAIR7C`/`PAIR7C_I` `inv(Q_h)` `FDX_U`, `SPLIT3_BODY` `SHX`, `C1BSPLIT_BDAY` `FS`/`SHX`) of a non-`alpha` point `Y'`: the trigger indicator depends **only** on `Y'` itself (and `X`). Because `Y'` belongs to a chain outside `B_in`, `Y'` is independent of `I_alpha` and unconditionally uniform on `G`, so its own-`Y'` bad-residue majorant gives `P(SD triggers at site | I_alpha = 1, X) <= bad * mult / (r - 1)`.
   - Substituting those pointwise site majorants per slice `s` (for blinded sites: conditional on `(I_alpha = 1, X, all Y)` — which already fixes `s(Y_1) = s` — using fresh chunk `rho`; for unblinded sites: using own-`Y'` independence from `B_in` and hence from `(I_alpha, s(Y_1))`), for every fixed `s in [0, 2^44)` we obtain `E[Z_s^{(out)} * 1_{G_def^c} | I_alpha = 1, X, s(Y_1) = s] <= M_s`, where the slice majorants `M_s` satisfy `sum_{s=0}^{2^44 - 1} M_s <= 2^44 * q1p * (sum_{FIXUPS} n*bad*mult/(r - 1) + 2*Q2*D_WLT) < 2^44 * q1p * E_FIX` (because each non-`alpha` point `Y'` lands in at most one slice `s`).
   - Since `P(s(Y_1) = s | I_alpha = 1, X) <= 6 * 2^212 * RHO / r = SLF / 2^44` (`SLF = 6 * RHO * 2^256 / r`), and reserving `256 * 4 * 31 * FIX_BATCH` meter slack for `K_aff` in `PHIN_OVF4`/`PHIN_OVF`/`PHIN_OVF2` (satisfying `4 + 256*4*31*(C0/2^32) < 34 + 256*4*31`, checked in `c_phi_ovf_small`), averaging Markov's inequality over `s in [0, 2^44)` yields:
     $$P(\text{meter}_{s(Y_1)} > \Delta_F - 2\,\text{FIX\_BATCH} \text{ and } G_{\text{def}}^c \mid I_\alpha = 1, X) \le \sum_{s=0}^{2^{44}-1} P(s(Y_1) = s \mid I_\alpha = 1, X) \frac{M_s \cdot (C_0 / 2^{32})}{\Delta_F - (34 + 256\cdot 4\cdot 31)\,\text{FIX\_BATCH}} \le \text{SLF}\cdot q_{1p}\cdot \text{EF\_Q},$$
     where `EF_Q = E_FIX * C0 / (2^32 * (DELTA_F - (34 + 256*4*31) * FIX_BATCH))`, and adding `SLF * q1p * CHK * D_BATCH` gives `d_f = SLF * q1p * (EF_Q + CHK * D_BATCH) <= 2^-50.1772`.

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

In `kernels/leaf.s:EM_J` and `LJ0C_J`/`SLH_J`/`SLV_J`, after selecting the minimal orbit representative `v_min` (unique outside `3*D_WJ`, Section 3.1 below) with partner `u_min = BETA_P * v_min mod p`, the emitted 173-bit ordinary label (`p44 = (~p[61:25], ~p[23:17])`, dropping `p[63:62]` and `p[24]`, which is a coarsening of the full `(23, 17, 20, 20)` grid since `2^17 | 2^24 | 2^25 | 2^62`; conservatively priced via `KB_172 = 2*KB(173)` on candidate/overflow collisions) depends on four truncated coordinates (using the exact Section 4.1 `F_fast` + 128-bit `MUL_F128` + 5-bank 192-bit `F_E1` error widths: `WH = 87`, `WL = 97`):
1. `H_hat(v_min) >> MH_A` (`k = 64`, `c_ = MH_A = 23`, 41 bits `q[63:23]`, vertical, error width `<= WH - 1 = 86`),
2. `H_hat(u_min)[61:25], H_hat(u_min)[23:17]` (`k = 64`, `c_ = MH_B = 17`, 44 bits `p44`, horizontal — conservatively bounded by all 47-bit `2^17`-grid boundaries since `2^17 | 2^24 | 2^25 | 2^62`, error width `<= WH - 1 = 86`),
3. `L_hat(v_min) >> ML_V` (`k = 128`, `c_ = ML_V = 20`, 44 bits `d1`, vertical, error width `<= WL - 1 = 96`),
4. `L_hat(u_min) >> ML_U` (`k = 128`, `c_ = ML_U = 20`, 44 bits `d2`, horizontal, error width `<= WL - 1 = 96`).

Under the exact Lemma K sign convention (`q(x) - q_hat(x) in [e_lo, e_hi]` modulo `2^64`, i.e., `q_hat(x) = q(x) - e` with `e in [e_lo, e_hi]` of width `e_hi - e_lo <= w`), since `2^c_` divides `2^64` (so any mod-`2^64` wrap of `L_hat` coincides with a multiple of `2^c_`), two distinct evaluations of `x` can fall on opposite sides of a bin boundary `B_j = j * 2^c_` (`0 <= j <= M := 2^(k - c_)`, i.e., `N_ := M + 1` boundaries) only if `q(x) - e_hi < B_j <= q(x) - e_lo`, i.e., `B_j + e_lo <= q(x) < B_j + e_hi`. For integer `x`, this is equivalent to `ceil((B_j + e_lo)*p / 2^k) <= x < ceil((B_j + e_hi)*p / 2^k)`. By `ceil(a + b) - ceil(a) <= ceil(b)`, the interval length satisfies `l_j <= ceil((e_hi - e_lo)*p / 2^k) <= ceil(w*p / 2^k) <= w * ceil(p / 2^k) =: l`, so every bad `x` at boundary `j` lies in `[t_j, t_j + l)`, where:
- `t_0 = 0` (clamped at `0` since `e_lo < 0 < e_hi`),
- `t_j = ceil((j * 2^c_ + e_lo) * p / 2^k)` for `1 <= j <= M`.

Set **`P_ := p >> (k - c_) = floor(p / M)`**. In all four calls (`c_ >= 19`, `|e_lo| <= 178 < 2^c_`, `M >= 2^38`), we have `0 < t_1 < ... < t_M <= p`, `t_M > 2p/3`, and for every `1 <= j <= M - 1`:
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

These two expressions are verbatim `certificate.py:lemma_r(k, c_, w, vertical)`. Finally, a uniform point `P in G \ {O}` has `(r - 1)/6` equally likely `mu_6`-orbits, each with a unique minimal `x`-coordinate `v_min in R_M`, and each `v in R_M` accounts for `3 * m(v)` points in `G \ {O}` (one in each of the 3 `phi`-orbit positions `i in {0, 1, 2}` and 6 `(sgn, t)` leaf slots `r_ in {0..5}` corresponding to `ERRH18[r_][i], ERRL18[r_][i]`), where `m(v) = 1 + chi(v^3 + 7) in {0, 2}` identically on `F_p`. Summing colliding pairs `{L_1, L_2}` across all `6 x 6 = 36` leaf pairs `(r_1, r_2)` of an unordered incidence pair averages uniformly over all `18 x 18 = 324` quadruples `(r_1, i_1, r_2, i_2)` (`WH324` mean `62.92`, `WL324` mean `72.58`), giving aggregate collision boundary rate:
$$D_{\text{LAB\_SYM}} = \frac{1}{108(r - 1)}\sum_{r_1,r_2 \in \{0..5\}}\sum_{i_1,i_2 \in \{0,1,2\}}\sum_{k=1}^4 b_k(r_1,i_1,r_2,i_2) + D_{\text{LAB\_HW\_ERR}} \le 2^{-10.6364}.$$
Furthermore, `certificate.py:c_dlab324_ge_single` verifies that every single leaf slot `r_ in {0..5}` has `D_LAB_SINGLE(r_) <= 2^-10.9156 <= D_LAB_SYM`, so `D_LAB_SYM` also validly upper-bounds single-leaf boundary probabilities in `W_ELL` and `PAIRM_L2` (`_L2_BND`).

---

## 3. Exact Derivation of `NWIN` (`D_WJ`) and 8-Sub-Interval Canonical 132-Bit Bucket Density (`KB_C132`, `S2_OVF_MAX`)

### 3.1 Term-by-Term Derivation of `NWIN` (`certificate.py`)

For `v in [1, p)`, `u = BETA_P * v mod p`, `w = BETA_P^2 * v mod p`, let `H(x) := floor(2^64 * x / p)` and `m = 2^64`. In `kernels/leaf.s:LJ0C`/`SLH`/`SLV`, the Section 4.1 approximations `h_0 = H_hat(v)` and `h_1 = H_hat(u)` satisfy (exact minus approx convention):
$$H(v) - h_0 \equiv e_0 \pmod{m}, \quad H(u) - h_1 \equiv e_1 \pmod{m}, \quad e_0, e_1 \in [\text{ELO}, \text{EHI}] = [-55, 37],$$
i.e., `h_0 == H(v) - e_0`, `h_1 == H(u) - e_1 (mod m)`, and exact `h_2 = (-h_0 - h_1) mod m` via the 3-insn 2-torus `argmax` identity `t := (2*h_0 + h_1) mod m == (h_0 - h_2) mod m => (t > h_0 <=> h_0 < h_2)` (exact on all `2^128` `(h_0, h_1)`, `h_2 = (h_0 - t) mod m` on taken branches; point reflection `iota(v, u) = (p - v, p - u)` maps `R_M^{max} = iota(R_M)` with `g_{max}(v) = g(p - v)`, `h_{max}(u) = h(p - u)`, identical Lemma R / `||1_{R_M}^hat||_1 <= 6*B_1^2` / `H_4^{max}(t) = H_4(1/4 - t)` bounds). Because `m*x/p - 1 < H(x) <= m*x/p` and `v + u + w in {p, 2p}`, `H(v) + H(u) + H(w) in {m - delta_0, 2m - delta_0}` (`delta_0 in {1, 2}`). The 3-way `argmax` selector in `LJ0C_J`/`SLH_J`/`SLV_J` can wrap or disagree with the true ordering of `{v, u, w}` only on five boundary events:

1. **Wrap of `h_0` or `h_1` across `0 / m` (`2*(EHI - ELO) = 184`):** `h_0 = (H(v) - e_0) mod m` wraps only if `H(v) < EHI` (when `e_0 > 0`) or `H(v) >= m + ELO` (when `e_0 < 0`), giving `EHI - ELO = 92` values of `H(v)`; identically `92` values of `H(u)`.
2. **Wrap of `h_0 + h_1` across `m` (`(1 - 2*ELO) + (3 + 2*EHI) = 111 + 77 = 188`):**
   - If `v + u < p`, `H(v) + H(u) = m - delta_0 - H(w) <= m - 1 - H(w)`. Then `h_0 + h_1 = H(v) + H(u) - (e_0 + e_1) >= m` requires `H(w) <= -e_0 - e_1 - 1 <= -2*ELO - 1`, covered by `[0, 1 - 2*ELO)` (`1 - 2*ELO = 111` values of `H(w)`).
   - If `v + u > p`, `H(v) + H(u) = 2m - delta_0 - H(w) >= 2m - 2 - H(w)`. Then `h_0 + h_1 < m` requires `H(w) > m - 2 - (e_0 + e_1) >= m - 2 - 2*EHI`, covered by `[m - (3 + 2*EHI), m)` (`3 + 2*EHI = 77` values of `H(w)`).
3. **Order flip between `h_0` and `h_1` (`2*(EHI + 1 - ELO) = 186`):** outside wraps, `h_0` and `h_1` can flip order only if `|H(u) - H(v)| <= EHI - ELO`. Since `floor(a) - floor(b) = floor(a - b) + delta_1` with `delta_1 in {0, 1}`, `H(u) - H(v) == H((BETA_P - 1)*v mod p) + delta_1 (mod m)`, so `H((BETA_P - 1)*v mod p)` must lie in `[0, EHI - ELO + 1)` or `[m - (EHI - ELO + 1), m)`, giving `2*(EHI + 1 - ELO) = 186` values.
4. **Order flips between `h_0` and `h_2`, or `h_1` and `h_2` (`2*(3*EHI + 3 - 3*ELO) = 558`):** outside wraps, comparing `h_0` to exact `h_2 = (-h_0 - h_1) mod m` compares `2*h_0 + h_1 = 2*H(v) + H(u) - (2*e_0 + e_1)` against `m` (if `v + u < p`) or `2m` (if `v + u > p`), while `v < w` iff `2v + u < p` (or `< 2p`). Writing `2*m*v/p + m*u/p = 2*H(v) + H(u) + (2*f_v + f_u)` with `f_v, f_u in (0, 1)` gives `2H(v) + H(u) == H((2 + beta)v mod p) - delta (mod m)` (`delta in {0, 1, 2}`). Since `2*e_0 + e_1 in [3*ELO, 3*EHI] = [-165, 111]`:
   - if `v < w` yet `h_0 >= h_2`, then `2*H(v) + H(u) >= (m or 2m) + 3*ELO`, so `H((2 + BETA_P)*v mod p)` lies in `[m + 3*ELO, m)` (width `-3*ELO = 165`);
   - if `v > w` yet `h_0 <= h_2`, then `2*H(v) + H(u) <= (m or 2m) + 3*EHI`, so `H((2 + BETA_P)*v mod p)` lies in `[0, 3*EHI + 3)` (width `3*EHI + 3 = 114`, using `delta <= 2`).
   Together these bands have cardinality `(-3*ELO) + (3*EHI + 3) = 3*EHI + 3 - 3*ELO = 279`. Symmetrically, `h_1` vs `h_2` restricts `H((1 + 2*BETA_P)*v mod p)` to the same width `279`, totaling `2*(3*EHI + 3 - 3*ELO) = 558`.

All six multipliers `1, BETA_P, BETA_P^2, BETA_P - 1, 2 + BETA_P, 1 + 2*BETA_P` are nonzero mod `p`, hence bijections on `F_p`, and each single value of `H(c*v mod p)` has at most `ceil(p / 2^64) <= 2^192` preimages `v in [1, p)`. Summing the five terms gives verbatim `certificate.py`:
$$\text{NWIN} = 2(\text{EHI} - \text{ELO}) + (1 - 2\,\text{ELO}) + (3 + 2\,\text{EHI}) + 2(\text{EHI} + 1 - \text{ELO}) + 2(3\,\text{EHI} + 3 - 3\,\text{ELO}) = 184 + 111 + 77 + 186 + 558 = 1,116,$$
and `D_WJ = TWB * NWIN * 2^192 <= 2^-52.8758` (with `3*D_WJ` in `P1_GOOD` unioning over all three orbit rotations).

### 3.2 Eight-Sub-Interval Canonical 132-Bit Bucket Density (`KB_C132 <= 0.376 * KB_BUCKET`, `S2_OVF_MAX`, and Coarse Same-`u` Bound `c9_kb_131`)

Fixing a 132-bit half-zeroed `HH_INLINE` bucket (`D1 = 44` bits, `D2 = 44` bits, and `HB = 44` bits `(~p[61:25], ~p[23:17])` via `bic \s, x21, \p, lsr #13` with `x21 = 0x7001_ffff_ffff_f7f0`, bit 11 = `0`) leaves `p[63:62] in {0..3}` and `p[24] in {0, 1}` unfixed: **4 top strips x 2 `2^24`-separated sub-intervals = 8 sub-intervals** of width `B_HB = 2^17 + WH - 1 = 131,158` (`2^17 | 2^24 | 2^25 | 2^62`, so `lemma_r(64, 17, w, 0)` covers all boundaries):
$$S_k = [j_0 + k m/4, j_0 + k m/4 + B_{\text{HB}}), \qquad k \in \{0, 1, 2, 3\}, \quad j_0 \in [0, m/4).$$

Outside the wrap strips of width `WRAPT_C = 111`, `(i, j) = (H(v_min), H(u_min))` satisfies `|A'(j) U B'(j)| <= h_int(j) + 3d + 2` (`d = PAD_C = 166`, `h_int(j) = m * h_norm(j/m)`). Setting `H_4(t) := sum_{k=0}^3 h_norm(t + k/4)` on `[0, 1/4]`, `H_4` is piecewise linear with breakpoints `{0, 1/12, 1/6, 1/4}`:
$$H_4(0) = 1, \qquad H_4\!\left(\tfrac{1}{12}\right) = \tfrac{31}{24}, \qquad H_4\!\left(\tfrac{1}{6}\right) = \tfrac{35}{24}, \qquad H_4\!\left(\tfrac{1}{4}\right) = \tfrac{3}{2}.$$
Hence `H_4` is **monotonically increasing** on `[0, 1/4]` with `max H_4 = 3/2`, and `sum_{k=0}^3 h_int(j + k m/4) <= (3/2)*m`. Across the 8 sub-intervals (`4` top strips x `2` `2^24`-separated `p[24]` sub-intervals, using `3/2`-Lipschitz variation `<= (3/2)*2^24` per top strip = `6*2^24` total across the 4 upper `p[24]=1` sub-intervals, `8*(6*WRAPT_C + 8)` per-`j` wrap strips, and up to `8*WRAPT_C*m` boundary-wrap pairs), for any strip supremum `h4_ub`:
$$P_{\text{int}}(h_{4,\text{ub}}) = B_{\text{HB}}\big(2 h_{4,\text{ub}} m + 6\cdot 2^{24} + 2(12d + 8) + 8(6\,\text{WRAPT\_C} + 8)\big), \quad P_{\text{bnd}}(h_{4,\text{ub}}) = 8\,\text{WRAPT\_C}\cdot m + B_{\text{HB}}\big(2 h_{4,\text{ub}} m + 6\cdot 2^{24} + 12 B_{\text{HB}} + 2(12d + 8) + 8(6\,\text{WRAPT\_C} + 8)\big).$$
Applying the Lattice Lemma in `_kb_strip(h4_ub)` yields **`KB_C132 = _kb_strip(3/2) <= 0.375627 * KB_BUCKET <= 0.376 * KB_BUCKET`** (`_Q_SLABS_FOUR = ceil(3757*2^41/10000)`). Moreover, top-bit `and`-masking (`x16 = 0x0000_0fff_ffff_f7f0`) groups `G = 32` evenly spaced buckets `j = p[61:57] in {0..31}` across `[0, 1/4)` into each `HH_OVF` slot `h`. Because `H_4(t)` is strictly increasing on `[0, 1/4]` (slopes `+7/2, +2, +1/2` on `[0, 1/12], [1/12, 1/6], [1/6, 1/4]`), every `HH_OVF` slot satisfies `sum_{B in h} p(B)^2 <= S2_OVF_MAX := sum_{j=0}^{31} _kb_strip(H_4((j+1)/128))^2 < 0.809145 * 32 * KB_C132^2` (`c19c_c131`, `math_checks.py`).

**Coarse 132-bit same-`u` difference-set bound (`c9_kb_131`):**
For two same-`u` leaves to share a 132-bit `HH_INLINE` bucket (`HB = 44`), `H(u_1) - H(u_2) mod m` lies in `4` top shifts x `3` `p[24]` diffs `{-1,0,+1}` = `12` strips of width `2*B_HB + 1`, giving `(36/(r-1)) * 2^64 * 12 * (2*B_HB + 1) * _PER_STRIP_132 <= 72 * KB_BUCKET < 96 * KB_BUCKET` (`c9_kb_131`, `c_sib7_coarse`).

---

## 4. Exact Derivations of `F_fast` + `MUL_F128` + `F_E1` (`_table18`), Fused `bwd`, and `OVF_CHAIN_VISITS`

### 4.1 Exact First-Principles Error Bounds (`F_fast`, `BETA_TBL`, `MUL_F128`, `F_E1`, `_table18`)

In the Even/Odd 6D pipeline (`leaf.s:EO_INC` and `secp_fe.s:FFAST_STORE`/`FFAST_STORE_NEG`/`BETA_TBL_STORE`), all 6 torus coordinates come directly from asymmetric 5-bank `Z(103, 103, 50) + Z2(102, 102, 52)` (`Z_0/1`/`Z2_0/1`/`ZZ2_W2`) tables, 3-window `(86, 85, 85)` 448-bit `BETA_TBL`, and 22-insn `MUL_F128`:

1. **`F_fast`, `FFAST_STORE_NEG`/`S7`, & `BETA_TBL` (`secp_fe.s`, `_EPS_FFAST = 1 + 7/2^19`):** Since `pow(7,(p-1)//2,p) != 1` and `pow((-7)%p,(p-1)//3,p) != 1` (`c_no_root_x3p7`), every affine `Y in E(F_p)` has `x_Y, y_Y != 0`, so all 10 `Y`-only inputs lie in `[1, 2^256) \ {p}` where `0 < 2^448*(v mod p)/p - F_448(v) < 3`. Hence slots `0, 2` (`FFAST_STORE`) have `0 <= err < 1 + 3/2^64`; slots `4, 8` (`FFAST_STORE_NEG`, `27` insns) have `0 <= err < 1 + 4/2^64`; slots `1, 3, 5, 9` (`BETA_TBL_STORE`, `(86,85,85)`, `-3*2^45` on `BETA_0`) have `0 <= err <= 1 + 6/2^19`; slot `7` (`FFAST_STORE_NEG_S7`, `29` insns, `+6*2^45 + 4`) has `6/2^19 <= err < _EPS_FFAST`; and slot `6` (`F_448_s7(-y_Y) - B_448(y_Y)`) has `0 < err < _EPS_FFAST` (`math_checks.py`).
2. **Exact 128-bit error of 22-insn `MUL_F128` (`leaf.s`, `c_L <= 7`, `_MUL_RH128`):** For `v in [0, 2^256)` and 384-bit `F_fast(c)`, `MUL_F128` forms `oL = S_L mod 2^64`, where `S_L = sum_{i=0}^3 (u'_i + r_i) <= 8*2^64 - 12`, so dropped carry `c_L = floor(S_L / 2^64) in {0..7}`. Thus `T_128(vc) - W_hat === c_L*2^64 + delta_L (mod 2^128)` with `0 <= delta_L < MUL_RL_MAX = _EPS_FFAST + 4*M64/2^64 + 3*M64^2/2^128 + 2*M64^2/2^192 + M64^2/2^256 < 8 + 2^-16` and `Delta_128 := (T_128 - W_hat)/2^64 in [0, _MUL_RH128)` (`_MUL_RH128 = 7 + MUL_RL_MAX/2^64`, `c_mul_f128_lt8`). Combining Even/Odd pairs via 128-bit `adds/adc` or `subs/sbc` before splitting `hi*2^64 + lo` yields exact input intervals `_EH_AG = (-_FE1_H_ERR, _MUL_RH128 + 1 + _FE1_H_ERR)`, `_EH_SG = (-_MUL_RH128 - _FE1_H_ERR, 1 + _FE1_H_ERR)`, `_EH_AM = (0, 2*_MUL_RH128 + 1)`, `_EH_SM = (-_MUL_RH128, _MUL_RH128 + 1)`.
3. **2-limb Dirichlet torus `F_E1` and `O_2 + F_E1` (`tbld_fe1`/`tbld_o2_fe1_dir`):** For `Z_0/Z_1` (`R=39`) and `ZZ2_W2` (`R=38`, `o2_d=0`), unified `4096x` `tbld_fe1` (`K_FE1=2,710, B=128, TBLDFE1_FIX=74`) has drift `<= 127/2710 + 1/2^64` ULP; for `Z2_0/Z2_1` (`R=38`), `2048x` `tbld_o2_fe1_dir` (`K_O2=2,185, K_O2AB=173, B_ab=32, TBLDO2FE1_FIX=180`) has drift `<= 31/173 + 31/2^64` ULP. Summing 5 banks: `3*(127/2710) + 2*(31/173) = 233933/468830 < 511/1024`, so `_FE1_DRIFT = 511/1024 + 5/2^26 < 1/2`, `|e_L| <= 5/2 + _FE1_DRIFT = 3071/1024 + 5/2^26 = _FE1_L_ERR`, `|e_H| <= _FE1_L_ERR / 2^64`, keeping `WL = 97` (`c_fe1_drift`).
4. **Linear combination through `NETS` and `LJ0C`/`SLH`/`SLV` (`_table18`):** Propagating intervals through `NETS_COEFFS[t][i]` yields 72 non-integer endpoints `(I_0, I_1)`: exact `h_2 = (-h_0 - h_1) mod 2^64` gives `d_h in [floor(I_0), ceil(I_1) - 1]` (`ERRL18` keeps `+1` on `i = 2` from `H_LATCH`'s `~v`), giving `ERRH = [[-55, 31], [-23, 37], [-32, 39]]` (`WH = 87, ELO = -55, EHI = 37, NWIN = 1,116`) and `WL = 97` (`10,800` checks in `math_checks.py`).

### 4.2 Exact Pure-1D CFG Instruction Count of Zero-`b` `cbz`-Exit Fused `bwd` (`BWD_INC_BASE = 80429/120`, `PJ_BASE = 4/3`, total `81389/120`)

Tracing `kernels/leaf.s:bwd` (`2x E60` zero-`b` `cbz`-exit w/ `x0 = C0`, `K6_PREP_HI_LATCH_60`, `K6_PREP_TAIL` `[sp-128]` `ld64b`, word-7 `R_PAIR`, `x1`-reusing `SPLIT3_BODY`, even-aligned `C1BSPLIT`, 37-insn quarter-scaled `SQ_TBL` w/ `SQ_M0` `LDP`, `SQ_D` `LDR` & `SQ_2` w6/w7, 3-block even-aligned `x20/x10/x22` ping-pong, live `(x1,x30)` `(bE0+bO0)` + `MUL_F128_O2_IP`, persistent `x22`/`x23`, `37`-insn `BWD_R2_PREFIX`, 20x `PAIR7C/I` `FDX_U`, `18` cold `shx_fix_*`, `EM_D_TO` + deferred `str` inside `NETK_Z`/`FS_Z`/`B0_Z`):
- **Prologue & epilogue (`BWD_FIX = 32`, `FB_FIX = 60`):** `20` even / `21` odd prologue + `9`-insn epilogue (`BWD_BASE_2Y = 80,429`, `BWD_BASE_1Y = 40,216`, verified `n = 1..4` in `bank_checks.py`; `22` identical `9`-insn `bwd_done`).
- **3-color DFS DAG proof (`2 x 4^720` miss + `2,160` cold hit DAGs):** `bank_checks.py` Sec 4f certifies acyclicity and pure 1D factorization across all `720/720` (`2Y`) and `360/360` (`1Y`) leaves (`c2 = c5 = {}`): `2Y(loop)` (`80,429`, `720` `(0,2,2)`, `PJ_BASE = 4/3`), `2Y(exit)` (`80,429`, `719` `(0,2,2)` + `1` `(0,2,1)`), `1Y_b(loop)` (`40,216`, `360` `(0,2,2)`), `1Y_b(exit)` (`40,216`, `359` `(0,2,2)` + `1` `(0,2,1)`). Even `n = 2m >= 2`: `29 + (80429/2)*n`; odd `n = 2m+1 >= 1`: `31.5 + (80429/2)*n`, both `<= 32 + (80429/120)*q2` (`c3_fb`).
- **Pure 1D expectation:** Non-boundary leaves take `{0,1,2}` uniformly up to `2*D_WJ + 1/(r-1)` TV, giving `PJ_MEAN = 4/3 + JPATH*(2*D_WJ + 1/(r-1))`.

In `certificate.py`, `BWD_INC_BASE = 80429/120` (incl. `EMIT_INC = 30`, `BWD_INC = BWD_INC_BASE + (4/3)*P_A_SMALL_HI <= 670.2469`) and Row 14 adds `6 * PJ_MEAN`:
$$\text{BWD\_INC\_BASE} + 6\cdot\text{PJ\_MEAN} = \frac{81389}{120} + 6\cdot\text{JPATH}\!\left(2 D_{\text{WJ}} + \frac{1}{r - 1}\right),$$
verified in `math_checks.py` and `bank_checks.py`. `fwd` is 128x-unrolled (`FWD60_ONE = 1,635`, `FWD_INC = 104641/3840`, `FWD_FIX = 28`, `fwd(0) = 19`, `x28 = G_SUB_CONST(sub)`).

### 4.3 Half-Zeroed `HH_INLINE` + Top-Bit `HH_OVF` Chain Bound (`6*C(m,2)`), Explicit Derivation of `PHIN_OVF2/3/4` Conditional Losses, and `DEFWLT`

In `kernels/route.s:ovf_scan`, each `HH_INLINE` CASP winner writes `str \q, [\s, #2048]` (odd 2-KiB granule, strictly write-before-read), while overflowing losers write `[w2, w3, q, s]` to `R2_OVERFLOW` (`[0xfff8..., 2^64)`). `1792x` (`32 x 56`) + `56`-rec tail compacted 8-insn `OVF_REC` (`OVF_SCAN_REC = 14369/1792`, `OVF_SCAN_GRP = 178` covering `ovf_scan0 + ovf_scan`) reads `(q, s)`, tests 41-bit `q[63:23]` against `[x8, #2048]` (`OVF_INL_HIT = 9`), computes `and x10, x8, x16` (`x16 = 0x0000_0fff_ffff_f7f0`, `HB_OVF = 39`, `G = 32` sibling buckets per `HH_OVF` slot), and chains in half-zeroed `HH_OVF` (`x17 = 0x7100_0000_0000_0000`, 8 TiB zeroed). On `q`-matches inside chains, `ovf_emit11_shared`/`ovf_emit19_shared` verify `ldr x22, [x11/x19, #-24]; cmp x22, x8` (`OVF_VER_FALSE = 8` on sibling reject, `OVF_LS1 = 13` on match; zero `s`-check on `q`-mismatches). For `m` overflow arrivals in an `HH_OVF` slot `h`, arrival `m` costs `0` (`m=1`), `5` (`m=2`), `5*(m-1) + 1` (`m >= 3`), giving cumulative chain work `W_tot(m) = 5*C(m, 2) + max(0, m - 2)`. Because `6*C(m, 2) - W_tot(m)` is non-decreasing (`5 <= 6`, `5*(m-1)+1 <= 6*(m-1)` for all `m >= 2`), **every** transition `n -> n + d` satisfies `W_tot(n + d) - W_tot(n) <= 6*(d*n + C(d, 2))` (`OVF_CHAIN_VISIT = 6`, `c1_ovf_chain_step`, `c1_ovf_chain_cum`, `math_checks.py`):
$$\sum_h \Delta W_{\text{chain}}(h, g) \le 6\big(\Delta T_3(g) + \Delta T_4(g)\big),$$
where each pair `{o_1, o_2}` of overflows in `h` is either same-bucket (`T_3`, accompanied by the inline winner) or distinct-bucket (`T_4`, accompanied by both buckets' inline winners).

**Self-contained derivation of uniform conditional stopping bounds `PHIN_OVF2`, `PHIN_OVF`, `PHIN_OVF4` (`k_sl in {2, 3, 4}`):**
Fix `g >= 1`, any `k_sl` conditioning leaves from distinct chains `S_old` (`<= k_sl` originating producer clusters `C_old`, `<= k_sl` 256-round `yround` blocks `K_aff`, `|K_aff| <= 256*k_sl`), and any schedule `S` on `X in G_X`. Partition the chain population into three **pairwise chain-disjoint** sets:
- `Y_dep`: the `<= k_sl` `yround` 256-chain batches containing `S_old` (`<= 256*k_sl` cluster-rounds, so `|M_env(Y_dep)| <= cor := 2*256*k_sl*CLUST_BATCH` envelope records);
- `U_slice`: all remaining clusters in rounds `K_aff` outside `Y_dep` (`<= sl_n := (256*k_sl/Q1GD)*_OVF_SP` leaves; since `U_slice cap Y_dep = empty`, `M_env(U_slice)` is **strictly conditionally independent of `(Y_dep, S_old)` given `X`** by **Lemma A (Chain-Level Independence, `success.md`)**);
- `Y_clean`: all chains in rounds outside `K_aff` (also **strictly conditionally independent of `(Y_dep, U_slice, S_old)` given `X`** by Lemma A, with zero same-chain independence assumption).
Restricting the winning search to clean pairs `alpha = {L_1, L_2} in Gamma_clean(m_g)` (both chains in `Y_clean` and neither producer cluster in `C_old`, giving `q_eff = max(0, m_g - 256*k_sl)` and `gnp_ovf = GOOD_NODE_PAIRS - k_sl*M_G*(NODES - M_G)`) guarantees that `alpha` uses disjoint `B_DATA`/`B_META`/`B_CAP`, fresh post-seal `rho`, Phase-4 targets `g_1, g_2 notin C_old`, and meter reserve `EF_Q` denominator `DELTA_F - (34 + 256*4*31)*FIX_BATCH`. Conditional on `(X, Y_dep, I_alpha = 1)` (with `B_in subset Y_clean` independent of `Y_dep` and Bayes factor `LA = (6/r)/P1_GOOD`), we bound every additional loss at `H_alpha` or `g_1, g_2` caused by `Y_dep U U_slice` purely by **Markov's inequality + union bound** (the 8 exact terms of `_ovf_slice_extra(k_sl)`):
1. `N_corr(H_alpha) >= _K_CORR = 6` (records of `M_env(Y_dep)` landing at `H_alpha`): `E[N_corr | X, I_alpha=1] <= LA*cf*cor => P <= LA*cf*cor/_K_CORR`; on `N_corr < 6`, `CAP_H` margin shifts from `_OVF_GAP` to `_OVF_GAP - 6`, adding **`_OVF_DP2_D`** to clean `d_p2`.
2. `N_def_sl(H_alpha) >= _K_DEF = 2^33` (carry-dropped leaves of `U_slice` landing at `H_alpha`): `P <= LA*cf*sl_n*D_WLT/_K_DEF` (Markov).
3. `N_cln(H_alpha) >= _K_CLN = 2,048`, where `N_cln(H_alpha) := max_{L at H_alpha} |{v in U_slice_clean : lab_172(v) = L}|` is the maximum multiplicity of any single 172-bit label `L` among clean `U_slice` leaves at `H_alpha`: the event `N_cln(H_alpha) >= _K_CLN` implies at least `C(_K_CLN, 2)` unordered same-172-bit-label pairs in `U_slice` at `H_alpha` (`E <= LA*cf*sl_cl` using `KB_172` with `SAMEX_FAC` on same-batch pairs + cross-batch `sl_n^2`), so `P <= LA*cf*sl_cl / C(_K_CLN, 2)` (Markov); on the complement `N_cln < _K_CLN`, each of the `< _K_CORR` records of `M_env(Y_dep)` at `H_alpha` matches at most `_K_CLN - 1` clean `U_slice` leaves.
4. `TFULL["g_def"]`: union bound excluding batch-kernel defects across all chains (so `Y_dep U U_slice` emits no malformed cascades).
5. `M_env(Y_dep) x Y_clean` candidates at `H_alpha` exceeding reserve `CAND_CAP // 32`: each pair matches 172 bits (`KB_172`) with carry-drop fanout `<= 1 + D_M_MAX`, giving `P <= LA*cf*cor*_OVF_SP*(1 + D_M_MAX)*KB_172 / (CAND_CAP // 32)` (Markov). On the complement of (1)-(5), `M_env(Y_dep)` forms `<= _OVF_CRES = C(_K_CORR,2) + _K_CORR*(_K_CLN - 1 + _K_DEF) + CAND_CAP//32` candidate pairs at `H_alpha`, shifting clean `d_cl` by **`_OVF_DCL_D`**.
6. Direct 172-bit intruder collision between `M_env(Y_dep)` and `B_in` (`FIXED_LEAVES`): `P <= LA*FIXED_LEAVES*cor*(1 + D_M_MAX)*KB_172` (union bound).
7. Extra Phase-4 requests to `g_1, g_2` from `M_env(Y_dep)`-involving candidates: `P <= 2*cor*(_OVF_N0*SLICE_FAC + LA*LEAVES*Q2)*(1 + D_M_MAX)*KB_172 / (REQ_CAP - 2*L_CHAIN - 200000)` (Markov).
Summing over `I = GOOD_NODE_PAIRS*_OVF_N0^2*P1*cr` by linearity yields `_OVF2_R_EXTRA <= _OVF_R_EXTRA <= _OVF4_R_EXTRA <= 2^-17.8262 < 2^-16` (`c_phi_ovf_small`), proving uniformly over `(S_old, S)`:
$$\mathbb{P}(B_g \mid X, S_{\text{old}}) \le \min\Big(1,\, \frac{\text{phig\_ovf}_k\text{\_num}(m_g) + \text{\_OVF}_k\text{\_EXTRA\_256}}{2^{256}}\Big) = \frac{\text{PHIN\_OVF}_k[g]}{2^{256}} =: \phi_{\text{ovf},k}(g) \quad (k \in \{2,3,4\}).$$

Pulling uniform `phi_ovf,k(g)` outside the expectation gives:
- **Row 16 pairs (`PHIN_OVF2`), `T_3` (`PHIN_OVF`), `T_4` (`PHIN_OVF4`):** distinct-batch pairs `<= _WMAIN * PAIRM_L2` (`H_HIT_DELTA_CROSS = 5359/1080` + `H_HIT_CROSS_BND <= 2^112.0120` on cross-group, `H_HIT_DELTA = 6` on same-group); distinct-batch 3-tuples `<= _WTRIPLES * KB_C132 * PAIRM_L2`; distinct-batch sibling 4-tuples `<= 3 * _WQUADS * PAIRM_L2 * S2_OVF_MAX` (3 pairings of 4 distinct leaves into 2 pairs; conditioning on the first pair's `HH_OVF` slot `h` gives `sum_{B in h} p(B)^2 <= S2_OVF_MAX`). All same-batch 3- and 4-tuples are absorbed into `_T3_SAME + _T4_SAME` (`_T4_SAME = _T4_3I + _T4_3II + _T4_22A + _T4_22B + _T4_31 + _T4_40 <= 2^92.80`, with exact factor `3 = C(4,2)/2` on `_T4_40` and dropping redundant same-batch conditions so zero same-chain independence is ever assumed). Row 18 bounds sibling `q`-match checks by `32*ELIST*OVF_VER_FALSE + 4*ELIST*OVF_INL_HIT` (conservative `2x` via `KB_172 = 2*KB(173)`).
- **Bombieri 2-drop upstream split + 4Q Abel `DEFWLT`:** `_wlt_int_len(w, l)` + Bombieri (1966) Thm 6 across all 15 upstream-downstream pairs `(u, v)` (`|P_uv| <= d_u + d_v`, `2D*sqrt(p)` on genus-1 `E(F_p)`) plus `9*36*2^97/(r-1)` gives `_WLT_P_2UP <= 2^-51.3961`, `WLT_SYM_4Q <= 2^-12.5669`, `WLT_PAIR_COEF <= 2^-12.5640`, and Abel-summed (`OVF_CHAIN_VISIT = 6`, `OVF_VER = 8`, `_OVF_GROUPS = 32` against `PHIN_OVF2`) `DEFWLT <= 2^118.8422`.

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

**Step 3 (Exact factor-of-2 tightening of `D_LAB_SYM`):** For any of the four Lemma R coordinates (`k in {64, 128}`, `c_ in {17, 20, 23}`, `M = 2^(k - c_)`), since `2^c_` divides `2^k`:
$$\left\lfloor \frac{2^k x}{p} \right\rfloor \bmod 2^{c\_} = \left\lfloor \frac{2^{c\_}(M x \bmod p)}{p} \right\rfloor.$$
Hence the boundary-strip condition `q(x) mod 2^c_ in [0, e_hi) U [2^c_ + e_lo, 2^c_)` is **identically equivalent** to `M x mod p` lying in **one single cyclic interval** `I_strip subset F_p`. Expanding `1_{R_M}(v, BETA_P v) * 1_{I_strip}(c v mod p)` in Fourier (`c = M` or `M * BETA_P`) gives:
$$\sum_{v \in R_M \cap S} 3(1 + \chi(v^3 + 7)) \le 3 b_i + 3\cdot (6 B_1^2)\cdot B_1 \cdot 4\sqrt{p}.$$
Summing over all 4 strips, averaging over all 324 exact `(r_1, i_1, r_2, i_2)` colliding-pair union widths (`WH324`, `WL324`, `success.md` Section 7.7), and dividing by `r - 1` yields `D_LAB_SYM = (1/(108*(r-1))) * sum_{r_1,i_1,r_2,i_2} sum_i b_i + D_LAB_HW_ERR <= 2^-10.6364` (`D_LAB_HW_ERR < 2^-97.35`, dominating every single-leaf `D_LAB_SINGLE(r_) <= 2^-10.9156`).

### 5.2 Exact L2 + Stepanov-Schmidt Bound `PAIRM_L2` (`<= 1.016145 * 2^-132`)

Let `P_1, P_2` be independent uniform points in `G \ {O}`, and let `E_good` be the single-point event outside the `3*D_WJ + max(D_LAB_SINGLE)` orbit-ordering and Lemma R single-leaf boundary strips (`max(D_LAB_SINGLE) <= 2^-10.9156`).
1. **Boundary-strip split:** If either `P_1` or `P_2` falls outside `E_good`, the other independent point hits its 132-bit bucket w.p. `<= KB_C132`, contributing `<= 2*(3*D_WJ + max(D_LAB_SINGLE))*KB_C132 =: _L2_BND`. On `E_good`, the emitted 132-bit bucket equals the exact unperturbed map `b*(v_min) = (floor(2^108 v_min/p) mod 2^44, floor(2^108 u_min/p) mod 2^44, floor(2^39 u_min/p) mod 2^37, floor(2^47 u_min/p) mod 2^7)`.
2. **Exact `m(v) = 1 + chi(v^3 + 7)` expansion:** Writing `v_2 == v_1 + delta (mod p)`:
   $$\Pr[b^*(v_{\min}(P_1)) = b^*(v_{\min}(P_2))] = \frac{9}{(r - 1)^2}\left[\underbrace{\sum_{B} N(B)^2}_{\text{Term (I)}} + \underbrace{\sum_{\delta \ne 0}\sum_{v} w_\delta(v)\big(\chi(v^3+7) + \chi((v+\delta)^3+7) + \chi(F_\delta(v))\big)}_{\text{Terms (II)+(III)}} + \underbrace{\sum_{v \in R_M}(m(v)^2 - 1)}_{\delta = 0, \le 2p}\right],$$
   where `N(B) = |{v in R_M : b*(v) = B}|` and `w_delta(v) = 1[v, v+delta in R_M, b*(v) = b*(v+delta)]`.
3. **Term (I) (Exact monotone L2 integral `F_4 = 1037/1024`):** Fix `B = (d1, d2, b_hi, b_lo)`. Its `(i, j)` cells lie in 4 top strips x 2 `p[24]` sub-intervals (`8` intervals of width `2^17`), giving `<= 2^82 * (H_4(b_hi/2^39) + _EPS_H)` cells (`_EPS_H = 6/2^39 + 40/2^64`), each with `<= _M_CELL` points of `Lambda`. Squaring (`2^164`) and summing over `2^88` `(d1, d2)` and `2^37 x 2^7 = 2^44` `(b_hi, b_lo)` using monotone `H_4` on `[0, 1/4]` (`F_4 = (9/4)*int_0^(1/4) H_4(t)^2 dt = 1037/1024`) gives `_L2_TERM1 <= 1.01270 * 2^-132`.
4. **Terms (II) + (III) (1-interval bin-agreement identity + Schmidt):** For any integer powers `2^b | 2^a` (`(a, b) in {(108, 44), (108, 44), (39, 37), (47, 7)}`), writing `z = (2^(a-b) v mod p)/p`, `floor(2^a v/p) mod 2^b = floor(2^b z)` agrees at `v` and `v + delta` **iff** the signed residue `td = 2^(a-b) delta mod^+- p` satisfies `|td| < p/2^b` AND `(2^a v mod p)` lies in **one single interval** `[0, p - 2^b td)` (if `td >= 0`) or `[2^b(-td), p)` (if `td < 0`) — with zero wrap edge cases (verified exhaustively on `p_0 = 1009` in `math_checks.py`). Thus:
   - `w_delta` is the product of two `R_M` indicators and four 1D interval indicators, so `\|\widehat{w}_\delta\|_1 <= (6 B_1^2)^2 * B_1^4 = 36 B_1^8`.
   - Every nonzero `delta` with `w_delta != 0` has `(2^64 delta, 2^64 BETA_P delta) mod^+- p in [-p/2^44, p/2^44]^2`, so the 2D Lattice Lemma (Section 2.1) immediately bounds `|Delta| <= _DELTA_UB = ceil((_DBOX + FA)(_DBOX + 2*FA - FB)/p) < 2^170.01`.
   - By Step 2 (`(4 + 4 + 7)*sqrt(p) = 15*sqrt(p)`), **`_L2_TERM23 = (9/(r-1)^2) * (_DELTA_UB * 36 * B_1^8 * 15 * SQRT_P_UP + 2*p) < 2^-141.8`** (`< 0.0012` of `2^-132`).
Adding `+ 2/r` (for `P_1 = O` or `P_2 = O`) gives **`PAIRM_L2 = _L2_TERM1 + _L2_TERM23 + _L2_BND + 2/r < 1.016145 * 2^-132`** (`certificate.py:c19c_l2`). For the Weil/Jacobi bound on `A(X) < 2^248` (`N(I)`) and deterministic `UDIV` exact-run-length Dirichlet-stride `tbld_p1_dir_pp/pm` / `tbld_fe1` / `tbld_o2_fe1_dir` (`E_Z_CARRY = 0`) proofs, see `success.md` Section 7.6.
