# Self-Contained Derivations of `D_SITES`, `E_FIX`, `D_YGEN`, `D_BATCH`, Lemma R (`D_LAB_SYM/2`), `NWIN`, 4-Strip `KB_C131`, `PAIRM_L2` (L2 + Schmidt), `MUL_F128` 18-Slot Error Bounds, Fused `bwd`, and `OVF_CHAIN_VISITS`

This companion proof document makes every quantitative premise in `certificate.py` self-contained without relying on external accepted claims. Every assembly line reference is to the restored sources inside `runtime.json` and `runtime2.json` (`kernels/leaf.s`, `kernels/secp_fe.s`, `kernels/route.s`, `kernels/ytransport.s`), and every constant matches `certificate.py` verbatim.

Throughout, `p = 2^256 - C0` with `C0 = 2^32 + 977`, `r = |G|` (secp256k1 prime order, `r < p`), `BETA_P` satisfies `BETA_P^2 + BETA_P + 1 == 0 (mod p)`, `TWB = 2 / (r - 1)`, `L_CHAIN = YROUNDS * YPC = 63520 * 33 = 2,096,160`, `MX = 24`, `Q2 = MX * L_CHAIN = 50,307,840`, `QP = Q2 / 2 = 12 * L_CHAIN = 25,153,920`, `CH = 2^22 = 4,194,304`, `B_CAP = 2^26 - 1`, `CHK = 2`, and `FIX_BATCH = 100 * CH = 419,430,400`.

---

## 1. Batch-Kernel Exceptional Events (`D_SITES`, `D_YGEN`, `D_BATCH`) and Metered Fixup Expectation (`E_FIX`, `FIXUPS`, `EF_Q`, `d_f`)

### 1.1 Exhaustive Macro Inventory of `fwd` and `bwd`

For a fixed pool 24-tuple `(X_0, ..., X_23)` (partitioned into `H = 4` hexads `{0..5}, ..., {18..23}` of three pairs `(X_(2q), X_(2q+1))`, `q in {0..11}`) and a chunk of `n <= CH` input points `Y_0, ..., Y_{n-1}` (`24n <= 24*CH` incidences, `144n <= 144*CH` emitted leaves), `kernels/ytransport.s:ychunk` executes:

1. **`ycoin` (`ytransport.s`):** draws a fresh blinding scalar `rho` uniformly from `[1, r)` (outside the separately charged `COIN_FAIL_PH13` event), leaving `rho` in registers `(x24, x25, x26, x27)`. Because `1 <= rho < r < p`, `rho` is nonzero modulo `p`, and is independent of `X`, of all `Y_u`, and of the slice partition `s(Y) = (x(Y)^3 mod p) >> 214`.
2. **`fwd` (`leaf.s`, `K = 6` `FWD24_ONE`):** for each `Y_u` and hexad `h in {0..3}` (`4n` sextic steps `s = 0..4n-1`): sums `A(Y_u)^6` (`< p`) + per-`G` constant `G_FWD_CONST` (`< p`) + `14` shared rows (`12` canonical `A2..A5` `< p` and `2` non-canonical `tbld_p1` `FWD` `< 2^256`) via **4 `LKFOLD4` (`BLK`) per `Y`**, then multiplies `acc_s` by `Q_s` via `P1X` (`RF` + 3 `SHX` + 3 `RA` + 1 `FDX` -> **12 `SHX` and 4 `FDX` per `Y`**).
3. **`fe_inv` (`secp_fe.s`):** inverts `acc_{4n} = rho * prod_{j < 4n} Q_j mod p` via exact `REDC` (`fe_mul_f`/`fe_sqr_f`).
4. **`bwd` (`leaf.s`, `E24` = 2x (`K6_PREP_HI` + `P` + `K6_PREP_LO` + `P`), 12x `C1BSPLIT_BDAY` + 24x `EO_INC`):** sweeps `Y`s in reverse. Per `Y`:
   - **2x (`K6_PREP_HI` & `K6_PREP_LO`):** 2x (`PAIR7C` + `PAIR7C_I`) unpacks `inv(Q_0..Q_3)` and `inv_acc` (**12 `SHX`**, **8 `FDX`**); `6 * R_PAIR` (`12` unchecked `madd` folds, `WLT[2]`, `c <= 9`, `-2^64`) evaluates `R_0..R_11`; `4 * SPLIT3_BODY` yields `inv(P_0..P_11)` (**12 `SHX`**, `12` unchecked `FDX_U`, `WLT[3]`, `-2^128`).
   - **`12 * C1BSPLIT_BDAY`:** for `q in {0..11}`, computes `D_(2q+1) = A(Y_u) - A_(2q+1)` via **1 checked `FS`** (`12/Y`), forms `z_(2q)` (**3 `SHX`**, `36/Y`, + unchecked fold 1 `WLT[0]`), and forms `z_(2q+1)` (unchecked fold 2 `WLT[1]`), using `ld64b x20, [x18]` so `x29 = G34_SCRATCH_K6` is preserved.
   - **Incidence stage (fused `EO_INC`/`EO_INC_FS` + `NETK_P`/`NETK_M`, 24/Y = `Q2`/chain, `566`/`565` hot base insns/inc):** pre-loads `[SQ_T0, SQ_T2, Z_0, Z_1|mask38, ZZ2_W2, Z2_0, Z2_1|mask38, 0]` into `x20..x27` before `SQ_TBL` (`43` insns, preserving `x22..x26` and `x29`), 5-bank `Z_0(j)` tri-latch (`Z_0, Z_1, ZZ2_W2`) and `Z2_0(j)` bi-latch (`Z2_0, Z2_1`) via `st64b`, `5` unchecked `madd` folds on `E_0, E_2, O_0, O_1, O_2` (`WLT[4..8]`, `k_madd = 5`, tighter `c <= 4` on `E_0, E_2, O_0, O_1`, `0` metered `SD` sites), packed 48-B-stride `F_fast` (`3+3+2 = 8` `ld64b`s) + split 22-insn `MUL_F128`, `[x29, #0..63]` scratch-line reuse (`ld64b x18, [x29]`), `(x3, x27)` `-Y` retention across `NETK_P`, and direct inline `NETK_P`/`NETK_M` (`NETK_P_FS`/`NETK_M_FS` with `FS`-tail inlining on the 8 `EO_PAIR_P4/P3`-preceding incidences per `Y`) + `EM_NL` (`0` per-leaf `EB` writes).

Counting metered `SD` sites per `Y` (`MX = 24`) gives `SHX = 72`, `FDX = 12`, `FS = 12`, `BLK = 4` (`sum = 100`, matching `FIX_SITES_Y`) and **`FIX_BATCH = 100 * CH = 419,430,400`** per chunk.

### 1.2 Exact Macro Analysis: Overflow Defects (`SITES`) vs. Metered Fixups (`FIXUPS`)

**First-defect union principle.** Order all arithmetic macro steps of a chunk chronologically. Under the first-defect union bound, when bounding the probability that step `k` is the **first** step to suffer an exceptional event (zero denominator, `yround` defect, non-canonical sextic/pair inverse, or `SHX`/`FDX` carry drop), every earlier step `j < k` executed without overflow or zero denominator, so every 256-bit register operand entering step `k` lies in `[0, 2^256)` and equals its exact mathematical field residue modulo `p`. Every macro in `fwd`/`bwd` has the following exact behavior on inputs in `[0, 2^256)`:

1. **`LKFOLD4` (`leaf.s`, `BLK`, `0` defects, `FIX_LK7 = 21*C0*2^192`):**
   `FWD24_ONE` sums 16 256-bit terms (`A(Y)^6 < p`, per-`G` constant `G_FWD_CONST < p`, 12 canonical `A2..A5` rows `< p`, and 2 non-canonical `tbld_p1` `FWD` rows `< 2^256`; sum `< 16*2^256`) into `(low, c)` with `0 <= low < 2^256` and `0 <= c <= 15`. Let `U = low + c*2^256 == clean (mod p)` with `clean in [0, p)`.
   - *Zero overflow:* `LKFOLD4` computes `a = (s + c*C0) mod 2^64` (since `c*C0 <= 15*C0 < 2^64`, `a < s` iff `s + c*C0 >= 2^64`). On wrap, `subs/adcs/adcs` propagates `+1` through limbs `1..3`, and if limb 3 wraps (`hs`), adds `C0` to `a`. Because wrap implies `a = s + c*C0 - 2^64 < c*C0 <= 15*C0`, `a + C0 < 16*C0 << 2^64` cannot overflow limb 0. Thus `LKFOLD4` is **always exact modulo `p`** (`0` entries in `SITES`).
   - *Fixup cardinality (`FIX_LK7`):* Writing `U = clean + k*p = clean + k*2^256 - k*C0` gives `low + c*C0 = clean + (k - c)*p`. Since `0 <= low + c*C0 < 2^256 + 15*C0 < 2*p`, we have `k - c in {0, 1}`. If `k = c`, `low = clean - c*C0`, so `s + c*C0 >= 2^64` iff `clean mod 2^64 < c*C0`. If `k = c + 1`, `low = clean + 2^256 - (c + 1)*C0 < 2^256`, which forces `clean < (c + 1)*C0` (hence `clean mod 2^64 < (c + 1)*C0`). In both cases, `LKFOLD4` triggers `SD` only if `clean mod 2^64 < (c + 1)*C0 <= 16*C0`, which covers at most `16*C0*ceil(p / 2^64) <= 16*C0*2^192 < 21*C0*2^192 = FIX_LK7` residues `clean in [0, p)`. (`R_PAIR` replaces its 12 `LKFOLD4` calls with unchecked `madd`, handled in Lemma V as `WLT[2]`.)

2. **`FS` (`leaf.s`, `0` defects, `FIX_SUB = C0*2^192`):**
   In `C1BSPLIT_BDAY`, `FS` subtracts canonical `A_(2q+1) < p` from canonical `A(Y) < p` (produced by `RED` in `secp_fe.s`).
   - *Zero underflow:* if `A(Y) >= A_(2q+1)`, the borrow flag is clear (`t = 0`) and no fixup executes. If `A(Y) < A_(2q+1)`, then `2^256 + A(Y) - A_(2q+1) >= 2^256 - (p - 1) = C0 + 1`, so subtracting `C0` yields `>= 1 > 0`: `sbc` on word 3 **can never underflow** (`0` entries in `SITES`).
   - *Fixup cardinality (`FIX_SUB`):* the fixup branch (`b.hs 9f` not taken) runs iff `A(Y) < A_(2q+1)` and `((2^256 + A(Y) - A_(2q+1)) mod 2^64) < C0`. Since `clean = p + A(Y) - A_(2q+1) = (2^256 + A(Y) - A_(2q+1)) - C0`, this holds iff `clean mod 2^64 >= 2^64 - C0`. Because `p = 2^256 - C0`, the top `2^64`-block `[2^256 - 2^64, p)` contains zero such residues and each of the `2^192 - 1` lower blocks contains `C0`, totaling `(2^192 - 1)*C0 < C0*2^192 = FIX_SUB`.

3. **Unchecked `EO` (`madd` on all 5 coordinates `E_0, E_2, O_0, O_1, O_2` inside `EO_INC`):**
   `EO_INC` folds all five 4-limb 5-bank `Z_0/1`/`Z2_0/1`/`ZZ2_W2` window sums (`E_0, E_2, O_0, O_1` with `c <= 4` and `O_2` with `c <= 2`) via 1-insn unchecked `madd` (`0` metered `SD` sites; accounted in Lemma V alongside `R_PAIR` `w = 10` (`G_FWD_CONST` + `A^4` + 8 shared ptrs) as `WLT[4..8]` with `k_madd = 5`, `384` modes, `D_M = 93,312`, `D_WLT <= 2^-22.7497`).

4. **`SHX` (`leaf.s`, defect `SHX_BAD = 2^64 * 2^33 = 2^97`, fixup `FIX_ROW = C0*2^192`):**
   Given a 256-bit input `U = (a, p_1, q_2, d) in [0, 2^256)`, `SHX` computes `2^64*U mod p` as `l = (d*C0) mod 2^64`, `h = floor(d*C0/2^64) < C0`, and `(a + h, p_1, q_2)` with carry propagation via `adds/adcs/adcs`.
   - *Overflow defect (`SHX_BAD = 2^97`):* the carry out of `adcs \q, \q, xzr` is dropped iff **all three** hold simultaneously: (i) `p_1 = 2^64 - 1` (1 choice), (ii) `q_2 = 2^64 - 1` (1 choice), and (iii) `a >= 2^64 - h` (`h = floor(d*C0/2^64)` choices for each `d in [0, 2^64)`). Summing over all `d in [0, 2^64)` gives the exact integer count of overflowing `U in [0, 2^256)`:
     $$N_{\text{SHX}} = \sum_{d=0}^{2^{64}-1} \left\lfloor \frac{d \cdot C_0}{2^{64}} \right\rfloor = \frac{(2^{64} - 1)(C_0 - 1) + \gcd(2^{64}, C_0) - 1}{2} < 2^{63} C_0 < 2^{96} < 2^{97} = 2^{64} \cdot 2^{33} = \text{SHX\_BAD}$$
     (verified exactly in `math_checks.py`; `SHX_BAD / N_SHX > 3.9999`). Because every `U in [0, 2^256)` determines a unique residue `U mod p`, and at the `s`-th `SHX` (`s in {0, 1, 2}`) of `P1X`, `PAIR7C`/`PAIR7C_I`, `SPLIT3_BODY`, or `C1BSPLIT_BDAY` we have `U == 2^(64*s) * V (mod p)` with `2^(64*s)` invertible mod `p`, at most `N_SHX < SHX_BAD` clean residues of `V mod p` can trigger an overflow at that `SHX` site.
   - *Fixup cardinality (`FIX_ROW = C0*2^192`):* the fixup branch (`b.lo 9f` not taken) executes iff `a + h >= 2^64`, requiring `a >= 2^64 - C0`. Counting both canonical `U = U_clean < p` (`(2^192 - 1)*C0` residues) and non-canonical `U = U_clean + p < 2^256` (`<= C0` residues with `U_clean < C0`) gives at most `C0*2^192 = FIX_ROW` residues of `V mod p`.

5. **`FDX` (`leaf.s`, defect `FOLD_BAD = 2^66 * C0`, fixup `FIX_FOLD = (2^66 + 1)*2^128*C0`):**
   In `P1X` and `PAIR7C`/`PAIR7C_I` (while `SPLIT3_BODY` uses unchecked `FDX_U`, handled in Lemma V as `WLT[3]`), `RF` + three `RA`/`RA4` rows form the exact integer sum `S = sum_{k=0}^3 a_k * U_k` of four `64 x 256`-bit products (`a_k < 2^64`, `U_k < 2^256`). Thus `S <= 4*(2^64 - 1)*(2^256 - 1) < (2^66 - 4)*2^256`. Writing `S = L + T*2^256` with `L = (e, f, y, z) in [0, 2^256)` and `T = i + j*2^64`, we have `0 <= T < 2^66 - 4`, hence `j <= 3`. Therefore:
   - In `RA`/`RA4`, `adc \j, \y, xzr` never overflows (`j <= 3`).
   - In `FDX`, `madd \h, \j, x4, \h` computes `floor(i*C0/2^64) + j*C0 <= 4*C0 - 1 < 2^35 << 2^64`, so `(l, h)` equals the exact 128-bit product `T * C0 < 2^66 * C0 < 2^99`.
   Let `S == clean (mod p)` with `clean in [0, p)` and `S = clean + q*p = clean + q*2^256 - q*C0`. Then `L + T*C0 = clean + (q - T)*p`. Because `0 <= L + T*C0 < 2^256 + 2^99 < 2*p`, we have `q - T in {0, 1}`.
   - *Overflow defect (`FOLD_BAD = 2^66 * C0`):* `FDX` drops a carry out of `adc \z, \z, xzr` iff `L + T*C0 >= 2^256`. If `q = T`, `L + T*C0 = clean < p < 2^256` (no overflow). If `q = T + 1`, `L + T*C0 = clean + p = clean + 2^256 - C0`, so `L + T*C0 >= 2^256` implies `clean >= C0`, while `L < 2^256` implies `clean = L - 2^256 + (T + 1)*C0 < (T + 1)*C0 <= 2^66 * C0`. Hence `clean in [C0, 2^66 * C0)`, which has strictly fewer than `2^66 * C0 = FOLD_BAD` residues in `[0, p)`.
   - *Fixup cardinality (`FIX_FOLD = (2^66 + 1)*2^128*C0`):* the fixup branch (`b.lo 9f` not taken) runs iff `(L mod 2^128) + T*C0 >= 2^128`. If `q = T`, `L = clean - T*C0`, so `(L mod 2^128) + T*C0 >= 2^128` iff `clean mod 2^128 < T*C0 < 2^66*C0`. If `q = T + 1`, `clean < (T + 1)*C0 <= 2^66*C0` (already inside `clean mod 2^128 < 2^66*C0`). Across the `2^128` blocks of size `2^128` covering `[0, p)`, there are at most `2^128 * 2^66 * C0 < (2^66 + 1)*2^128*C0 = FIX_FOLD` residues `clean in [0, p)`.

### 1.3 Exact Correspondence Table (`SITES`, `FIXUPS`) and Fiber Multiplicities (`<= 36`, `<= 24`, `<= 12`, `<= 6`)

For any fixed residue `c in F_p`, the probability (per evaluation of a site, outside zero denominators `D_j = 0`) that the site's clean operand hits `c` is bounded by `mult / (r - 1)`:

- **`rho`-blinded sites (`P1X`, `PAIR7C`/`PAIR7C_I` `SHX` and `inv_acc` `FDX`):** the clean operand is `acc_s`, `acc_{s+1}`, `inv_acc_{s+1}`, or `inv_acc_s` (times invertible `2^(64*k)` for `SHX`). Conditioned on arbitrary `X`, arbitrary slice `s`, and arbitrary nonzero `Y_0, ..., Y_{n-1}`, the maps `rho -> rho * u mod p` and `rho -> rho^{-1} * u mod p` (`u != 0`) are **injective** on `[1, r)` (since `r < p`), giving exact fiber multiplicity **`1 <= 36`**.
- **Sextic sites (`FWD24_ONE` `BLK`, `PAIR7C`/`PAIR7C_I` `inv(Q_h)` `FDX`, `SPLIT3_BODY` `SHX` on `inv(Q_h)`):** the clean operand is `Q_h = prod_{i=6h}^{6h+5}(y_Y^2 - A_i)` or `1 / Q_h mod p`. Fixing `Q_h = c` (or `1/Q_h = c != 0`) is degree `6` in `y_Y^2` (at most `6` roots for `y_Y^2`, `2` signs `+-y_Y`, and `3` cube roots `x_Y`), giving at most **`36`** points `Y in G \ {O}`.
- **Quartic & quadratic pair-inverse unchecked sites (`R_PAIR` `madd` and `SPLIT3_BODY` `FDX_U`):** clean operands `R_q` (deg `4` in `y_Y^2`, fiber `<= 24`) and `1 / P_q` (deg `2` in `y_Y^2`, fiber `<= 12`) are accounted in Lemma V (`WLT[2..3]`, `success.md` Section 7.4) with `0` metered `SD` sites.
- **Single-difference sites (`C1BSPLIT_BDAY` `FS` and `SHX`):** the clean operand is `D_(2q+1) = y_Y^2 - A_(2q+1) mod p` (times `2^(64*k)`), fixing `y_Y^2` uniquely -> at most **`6 <= 36`** points `Y in G \ {O}`.
- **Unchecked `EO` (`madd` on all 5 coordinates in `EO_INC`):** all five `EO_INC` folds (`E_0, E_2, O_0, O_1, O_2`) are unchecked 1-insn `madd`s (`0` metered `SD` sites; accounted in Lemma V as `WLT[4..8]`, `k_madd = 5`).

The table below gives the exact 1-to-1 correspondence between all shipped metered macros in `kernels/leaf.s`, `SITES` (`certificate.py`), and `FIXUPS` (`certificate.py`):

| # | Kernel macro (`leaf.s`) | Clean operand | Per-chain count | True fiber | Charged `mult` | `SITES` defect bound | `FIXUPS` trigger bound |
|---|---|---|---|---:|---:|---|---|
| 1 | `FWD24_ONE` (`4 LKFOLD4`) | `Q_0..Q_3` (deg 6 in `A`) | `4*L_CHAIN` | `<= 36` | `36` | `0` (exact, `c <= 15`) | `FIX_LK7 = 21*C0*2^192` |
| 2 | `P1X` (`12 SHX`, `4 FDX`) | `2^(64k) acc_s`, `acc_{s+1}` | `12, 4 * L_CHAIN` | `<= 1` | `36` | `SHX_BAD`, `FOLD_BAD` | `FIX_ROW`, `FIX_FOLD` |
| 3 | `PAIR7C`/`PAIR7C_I` (`12 SHX`, `4+4 FDX`) | `inv_acc`, `inv(Q_0..Q_3)` | `12, 8 * L_CHAIN` | `<= 1, 36` | `36` | `SHX_BAD`, `FOLD_BAD` | `FIX_ROW`, `FIX_FOLD` |
| 4 | `SPLIT3_BODY` (`12 SHX`) | `2^(64k) inv(Q_h)` | `12 * L_CHAIN` | `<= 36` | `36` | `SHX_BAD` | `FIX_ROW` |
| 5 | `C1BSPLIT_BDAY` (`12 FS`, `36 SHX`) | `D_(2q+1)`, `2^(64k) D_(2q+1)` | `12, 36 * L_CHAIN` | `<= 6` | `36` | `0`, `SHX_BAD` | `FIX_SUB`, `FIX_ROW` |

Hence `D_SITES_tight = L_CHAIN*(672*SHX_BAD + 152*FOLD_BAD)/(r - 1)` (true fibers `2*(336, 76)`), while `certificate.py` charges `D_SITES = L_CHAIN*(2592*SHX_BAD + 432*FOLD_BAD)/(r - 1) <= 2^-126.2457`, leaving fiber slack `> 2^-126.7`.

### 1.4 `D_YGEN`, 256-Chain Propagation Slack, `D_BATCH`, `g_def`, `E_FIX`, `EF_Q`, and `d_f`

1. **`D_YGEN = YROUNDS * (YPC + 34) / (r - 1)` (`certificate.py`):**
   In `kernels/secp_fe.s:yfwd_chain` and `ybwd_chain`, every field operation uses exact `fe_mul_f`, `fe_sqr_f`, `fe_inv`, `FADD`, `FSUB`, `RED` (zero carry drops). In each of the `YROUNDS = 63,520` rounds of a chain `(C, S)` (`C` uniform on `G`, `S != O`), the only exceptional events are:
   - any of the `17` chord denominators `x([33]S) - x(C)` or `x([i]S) - x(C)` (`1 <= i <= 16`) vanishing (`C = +- [i]S`, `2*17 = 34` values of `C` per fixed `S`), or
   - any of the `YPC = 33` emitted points `C + delta*S` (`delta in [-16, +16]`) equalling `O` (`YPC = 33` values of `C`).
   Unioning over `YROUNDS` rounds gives `<= YROUNDS * (YPC + 34) / r <= YROUNDS * (YPC + 34) / (r - 1) = D_YGEN <= 2^-233.9789`.

2. **Chunk defect probability `D_BATCH` (`certificate.py`), 256-chain `yround` propagation, and global union `g_def` (`certificate.py`):**
   Adding the zero-denominator (and legacy single-inverse canonicality) event `Q2 * 6*(C0 + 1)/(r - 1)` and `D_PAIR_INVERSE_CHAIN = 292*(C0 + 1)*L_CHAIN/(r - 1)` (`4*36` on `inv(Q_0..Q_3)` + `12*12` on `inv(P_0..P_11)` + `4*1` on `inv_acc`, `success.md` Section 7.5), and scaling per-chain rates (`L_CHAIN` points) to a chunk of `CH` points via `CH / L_CHAIN` plus `CH * D_YGEN`, yields:
   $$D_{\text{BATCH}} = \frac{\text{CH}}{L_{\text{CHAIN}}}\left(D_{\text{SITES}} + Q_2 \frac{6(C_0 + 1)}{r - 1} + D_{\text{PAIR\_INVERSE\_CHAIN}}\right) + \text{CH}\cdot D_{\text{YGEN}}.$$
   *Exact accounting for shared 256-chain `yround` inversion and slice partitioning:*
   - In `secp_fe.s:yround`, one `fe_inv` is shared across `YB = 256` chains of a generation batch, so a single `yround` zero denominator on one chain can corrupt up to `256` chains (`256 * L_CHAIN` points `Y`, hence up to `256 * L_CHAIN` distinct slice chunks, and `256 * L_CHAIN * 144*CH` emitted leaves in the worst case where every corrupted `Y` lands in a distinct full chunk of `144*CH` leaves / `FIX_BATCH` fixup sites).
   - For **`g_def = NODES * q1p * CHK * D_BATCH`** (global union bound over the entire run): the event "any defect occurs anywhere in the run" is determined solely by the **origin** of the first defect. Across all `NODES * q1p * L_CHAIN` `(m, Y)` evaluations across all slices, the union of all origin events has probability at most `NODES * q1p * (D_SITES_tight + Q2*6*(C0+1)/(r-1) + D_PAIR_INVERSE_CHAIN + D_YGEN) <= NODES * q1p * CHK * D_BATCH = g_def` (since `CHK * CH / L_CHAIN = 4.0019 > 1`).
   - For **local expected-work (`DEFV`/`DEFK2`/`DEFL`/`DEFJ`) and defect-induced fixups in `E_FIX`**: in a `(c' mod 2^10, m)` class in round `k` (`2^42` chains, `2^42 * L_CHAIN` points `Y`, `144 * 2^42 * L_CHAIN` leaves), each batch-kernel defect at a single `Y'` poisons at most `1` chunk (`<= 144*CH` leaves, `<= FIX_BATCH` fixups), contributing `(144*CH) * (2^42 * L_CHAIN) * (tight batch-kernel defect rate per Y')` expected corrupted leaves, while a `yround` origin defect on one of the `2^42` chains (probability `<= D_YGEN`) poisons at most `256` chains = `256 * L_CHAIN` chunks (`<= 256 * L_CHAIN * 144*CH` leaves and `<= 256 * L_CHAIN * FIX_BATCH` fixups). Dividing by the class leaf count `144 * 2^42 * L_CHAIN`, the exact effective per-leaf chunk-defect rate is at most:
     $$D_{\text{eff}} := \frac{\text{CH}}{L_{\text{CHAIN}}}\left(D_{\text{SITES,tight}} + Q_2 \frac{6(C_0 + 1)}{r - 1} + D_{\text{PAIR\_INVERSE\_CHAIN}}\right) + 256\cdot \text{CH}\cdot D_{\text{YGEN}}.$$
     Compare `D_eff` to `D_BATCH`: the extra `255 * CH * D_YGEN < 2^-203.9` is smaller than the unused fiber slack `(CH / L_CHAIN) * D_SITES_slack > 2^-128.4` by more than **`2^75`-fold** (`math_checks.py` verifies `D_eff < D_BATCH` in exact rationals)! Likewise, for defect-induced fixups per virtual node, `(L_CHAIN / CH) * D_eff * FIX_BATCH < CHK * D_BATCH * FIX_BATCH` directly from `D_eff < D_BATCH` and `L_CHAIN / CH = 0.4998 < 2 = CHK`.

3. **Expected fixups `E_FIX`, `EF_Q`, and slice-averaged meter tail `d_f` (`certificate.py`):**
   Each `SD` (`leaf.s`) executes `stadd x4, [\t]` with `x4 = C0 = 2^32 + 977`, and `ychunk` (`ytransport.s`) adds `x0 >> 32` and `x5 >> 32` into the 128-bit cumulative meter `(meter_lo, meter_hi)` (`DELTA_F = 2^100`, stop threshold **`DELTA_F - 2*FIX_BATCH`**). Because `FIX_BATCH * C0 < 2 * FIX_BATCH * 2^32` (checked in `certificate.py:c_meter_guard`), even a chunk triggering every one of its `FIX_BATCH` `SD` sites increments the meter by `< 2 * FIX_BATCH`, so the stop threshold `DELTA_F - 2*FIX_BATCH` guarantees the meter never exceeds `DELTA_F`.
   Given `(X in G_X, I_alpha = 1)` for a target pair `alpha = {L_1, L_2}` (`B_in = {(c_1, k_1), (c_2, k_2)}`), let `Z_s` denote the total number of `SD` triggers across all `q1p` rounds at slice `s` of class `(c_1 mod 2^10, m_1)` on the event `G_def^c` (no batch defect anywhere in the run; the complement event is bounded by `CHK * D_BATCH` in `d_f` and by `g_def` in `glob`). Decompose `Z_s = Z_s^{(in)} + Z_s^{(out)}`, where `Z_s^{(in)}` counts `SD` sites on points `Y` belonging to `alpha`'s two chains `(c_1, k_1), (c_2, k_2)` and `Z_s^{(out)}` counts `SD` sites on points `Y'` from all remaining chains:
   - **`Z_s^{(in)}`:** `alpha`'s two chains contain at most `2 * L_CHAIN = 4,192,320 < CH` points `Y` total across all rounds, hence at most `100 * 2 * L_CHAIN < 100 * CH = FIX_BATCH` `SD` sites of their own (contributing `< FIX_BATCH * C0 / 2^32 < 2 * FIX_BATCH` to the meter; together with `ychunk`'s `2 * FIX_BATCH` stop guard, `< 4 * FIX_BATCH << 34 * FIX_BATCH`).
   - **`Z_s^{(out)}` (no independence of `P1X` triggers from `alpha` assumed!):** Do **not** assert that `Z_s^{(out)}` is independent of `(I_alpha, s_1)`; instead bound `E[Z_s^{(out)} | I_alpha = 1]` directly by linearity of expectation over every site of every non-`alpha` point `Y'` in the `2^42` chains of class `c_1 mod 2^10` (summed over all `s in [0, 2^42)`):
     - At any **`rho`-blinded site** (`P1X` `SHX`/`FDX`, `PAIR7C`/`PAIR7C_I` `SHX` and `inv_acc` `FDX`) of a non-`alpha` point `Y'`: even if `Y'` shares a chunk with points of `alpha`'s chains (so `prod_{j < s} Q_j` depends on `alpha`), **condition on ALL `Y` values in the entire chunk (and on `I_alpha = 1`, `X`, and `s`)**. Because the chunk's `rho` is drawn freshly from `[1, r)` independently of `(I_alpha, X, all Y)`, injectivity of `rho -> rho * u mod p` and `rho -> rho^{-1} * u mod p` (`u != 0` on `G_def^c`) gives `P(SD triggers at site | I_alpha = 1, X, all Y) <= bad * 1 / (r - 1) <= bad * 36 / (r - 1)` **pointwise**!
     - At any **unblinded site** (`FWD24_ONE` `BLK`, `PAIR7C`/`PAIR7C_I` `inv(Q_h)` `FDX`, `SPLIT3_BODY` `SHX`, `C1BSPLIT_BDAY` `FS`/`SHX`) of a non-`alpha` point `Y'`: the trigger indicator depends **only** on `Y'` itself (and `X`). Because `Y'` belongs to a chain outside `B_in`, `Y'` is independent of `I_alpha` and unconditionally uniform on `G`, so its own-`Y'` bad-residue majorant gives `P(SD triggers at site | I_alpha = 1, X) <= bad * mult / (r - 1)`.
   - Substituting those pointwise site majorants per slice `s` (for blinded sites: conditional on `(I_alpha = 1, X, all Y)` — which already fixes `s(Y_1) = s` — using fresh chunk `rho`; for unblinded sites: using own-`Y'` independence from `B_in` and hence from `(I_alpha, s(Y_1))`), for every fixed `s in [0, 2^42)` we obtain `E[Z_s^{(out)} * 1_{G_def^c} | I_alpha = 1, X, s(Y_1) = s] <= M_s`, where the slice majorants `M_s` satisfy `sum_{s=0}^{2^42 - 1} M_s <= 2^42 * q1p * (sum_{FIXUPS} n*bad*mult/(r - 1) + 2*Q2*D_WLT) < 2^42 * q1p * E_FIX` (because each non-`alpha` point `Y'` lands in at most one slice `s`).
   - Since `P(s(Y_1) = s | I_alpha = 1, X) <= 6 * 2^214 * RHO / r = SLF / 2^42` (`SLF = 6 * RHO * 2^256 / r`), averaging Markov's inequality over `s in [0, 2^42)` yields:
     $$P(\text{meter}_{s(Y_1)} > \Delta_F - 2\,\text{FIX\_BATCH} \text{ and } G_{\text{def}}^c \mid I_\alpha = 1, X) \le \sum_{s=0}^{2^{42}-1} P(s(Y_1) = s \mid I_\alpha = 1, X) \frac{M_s \cdot (C_0 / 2^{32})}{\Delta_F - 34\,\text{FIX\_BATCH}} \le \text{SLF}\cdot q_{1p}\cdot \text{EF\_Q},$$
     where `EF_Q = E_FIX * C0 / (2^32 * (DELTA_F - 34 * FIX_BATCH))`, and adding `SLF * q1p * CHK * D_BATCH` gives `d_f = SLF * q1p * (EF_Q + CHK * D_BATCH) <= 2^-50.3886`.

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

In `kernels/leaf.s:EM_NL` and `LJ0C`/`SLH`/`SLV`, after selecting the minimal orbit representative `v_min` (unique outside `3*D_WJ`, Section 3.1 below) with partner `u_min = BETA_P * v_min mod p`, the emitted 171-bit label depends on four truncated coordinates (using the exact Section 4.1 `F_fast` + `MUL_F128` + 5-bank `F_E1` error widths: `WH = 96`, `WL = 96`):
1. `H_hat(v_min) >> MH_A` (`k = 64`, `c_ = MH_A = 26`, 38 bits `q[63:26]`, vertical, error width `<= WH - 1 = 95`),
2. `H_hat(u_min) >> MH_B` (`k = 64`, `c_ = MH_B = 19`, 45 bits `p[63:19]`, horizontal, error width `<= WH - 1 = 95`),
3. `L_hat(v_min) >> ML_V` (`k = 128`, `c_ = ML_V = 20`, 44 bits `d1`, vertical, error width `<= WL - 1 = 95`),
4. `L_hat(u_min) >> ML_U` (`k = 128`, `c_ = ML_U = 20`, 44 bits `d2`, horizontal, error width `<= WL - 1 = 95`).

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

These two expressions are verbatim `certificate.py:lemma_r(k, c_, w, vertical)`. Finally, a uniform point `P in G \ {O}` has `(r - 1)/6` equally likely `mu_6`-orbits, each with a unique minimal `x`-coordinate `v_min in R_M`, and each `v in R_M` accounts for `3 * m(v)` points in `G \ {O}` (one in each of the 3 `phi`-orbit positions `i in {0, 1, 2}` and 6 `(sgn, t)` leaf slots `r_ in {0..5}` corresponding to `ERRH18[r_][i], ERRL18[r_][i]`), where `m(v) = 1 + chi(v^3 + 7) in {0, 2}` identically on `F_p`. Summing colliding pairs `{L_1, L_2}` across all `6 x 6 = 36` leaf pairs `(r_1, r_2)` of an unordered incidence pair averages uniformly over all `18 x 18 = 324` quadruples `(r_1, i_1, r_2, i_2)` (`WH324` mean `70.00`, `WL324` mean `71.68`), giving aggregate collision boundary rate:
$$D_{\text{LAB\_SYM}} = \frac{1}{108(r - 1)}\sum_{r_1,r_2 \in \{0..5\}}\sum_{i_1,i_2 \in \{0,1,2\}}\sum_{k=1}^4 b_k(r_1,i_1,r_2,i_2) + D_{\text{LAB\_HW\_ERR}} \le 2^{-11.8361}.$$
Furthermore, `certificate.py:c_dlab324_ge_single` verifies that every single leaf slot `r_ in {0..5}` has `D_LAB_SINGLE(r_) <= 2^-12.0934 <= D_LAB_SYM`, so `D_LAB_SYM` also validly upper-bounds single-leaf boundary probabilities in `W_ELL` and `PAIRM_L2` (`_L2_BND`).

---

## 3. Exact Derivation of `NWIN` (`D_WJ`) and 4-Strip Canonical 131-Bit Bucket Density (`KB_C131`)

### 3.1 Term-by-Term Derivation of `NWIN` (`certificate.py`)

For `v in [1, p)`, `u = BETA_P * v mod p`, `w = BETA_P^2 * v mod p`, let `H(x) := floor(2^64 * x / p)` and `m = 2^64`. In `kernels/leaf.s:LJ0C`/`SLH`/`SLV`, the Section 4.1 approximations `h_0 = H_hat(v)` and `h_1 = H_hat(u)` satisfy (exact minus approx convention):
$$H(v) - h_0 \equiv e_0 \pmod{m}, \quad H(u) - h_1 \equiv e_1 \pmod{m}, \quad e_0, e_1 \in [\text{ELO}, \text{EHI}] = [-60, 39],$$
i.e., `h_0 == H(v) - e_0 (mod m)` and `h_1 == H(u) - e_1 (mod m)`, and `h_2 = ~(h_0 + h_1) = m - 1 - ((h_0 + h_1) mod m)`. Because `m*x/p - 1 < H(x) <= m*x/p` and `v + u + w in {p, 2p}`, `H(v) + H(u) + H(w)` equals `m - delta_0` (when `v + u < p`) or `2m - delta_0` (when `v + u > p`) with `delta_0 in {1, 2}` (since `p` is prime, `m*x/p` is never an integer, so the sum of three fractional parts lies strictly in `(0, 3)` -> `delta_0 in {1, 2}`). The 3-way minimum selector in `LJ0C`/`SLH`/`SLV` can wrap or disagree with the true ordering of `{v, u, w}` only on the union of five boundary events:

1. **Wrap of `h_0` or `h_1` across `0 / m` (`2*(EHI - ELO) = 198`):** `h_0 = (H(v) - e_0) mod m` wraps only if `H(v) < EHI` (when `e_0 > 0`) or `H(v) >= m + ELO` (when `e_0 < 0`), giving `EHI - ELO = 99` values of `H(v)`; identically `99` values of `H(u)`.
2. **Wrap of `h_0 + h_1` across `m` (`(1 - 2*ELO) + (3 + 2*EHI) = 121 + 81 = 202`):**
   - If `v + u < p`, `H(v) + H(u) = m - delta_0 - H(w) <= m - 1 - H(w)`. Then `h_0 + h_1 = H(v) + H(u) - (e_0 + e_1) >= m` requires `H(w) <= -e_0 - e_1 - 1 <= -2*ELO - 1`, covered by `[0, 1 - 2*ELO)` (`1 - 2*ELO = 121` values of `H(w)`).
   - If `v + u > p`, `H(v) + H(u) = 2m - delta_0 - H(w) >= 2m - 2 - H(w)`. Then `h_0 + h_1 < m` requires `H(w) > m - 2 - (e_0 + e_1) >= m - 2 - 2*EHI`, covered by `[m - (3 + 2*EHI), m)` (`3 + 2*EHI = 81` values of `H(w)`).
3. **Order flip between `h_0` and `h_1` (`2*(EHI + 1 - ELO) = 200`):** outside wraps, `h_0` and `h_1` can flip order only if `|H(u) - H(v)| <= EHI - ELO`. Since `floor(a) - floor(b) = floor(a - b) + delta_1` with `delta_1 in {0, 1}`, `H(u) - H(v) == H((BETA_P - 1)*v mod p) + delta_1 (mod m)`, so `H((BETA_P - 1)*v mod p)` must lie in `[0, EHI - ELO + 1)` or `[m - (EHI - ELO + 1), m)`, giving `2*(EHI + 1 - ELO) = 200` values.
4. **Order flips between `h_0` and `h_2`, or `h_1` and `h_2` (`2*(3*EHI + 3 - 3*ELO) = 600`):** outside wraps, comparing `h_0` to `h_2 = m - 1 - ((h_0 + h_1) mod m)` compares `2*h_0 + h_1 = 2*H(v) + H(u) - (2*e_0 + e_1)` against `m - 1` (if `v + u < p`) or `2m - 1` (if `v + u > p`), while `v < w` iff `2v + u < p` (or `< 2p`). Writing `2*m*v/p + m*u/p = 2*H(v) + H(u) + (2*f_v + f_u)` with `f_v, f_u in (0, 1)` gives the exact floor-carry relation modulo `m`:
   $$2H(v) + H(u) \equiv H((2 + \beta)v \bmod p) - \delta \pmod{m}, \qquad \delta \in \{0, 1, 2\}$$
   (negative sign: e.g., `v = p - 1` gives `delta = 2`). Since `2*e_0 + e_1 in [3*ELO, 3*EHI] = [-180, 117]`:
   - if `v < w` (`2v + u < p` or `< 2p`) yet `h_0 >= h_2`, then `2*H(v) + H(u) >= (m or 2m) - 1 + 3*ELO`, so `H((2 + BETA_P)*v mod p) = (2*H(v) + H(u) + delta) mod m` lies in `[m + 3*ELO - 1, m)` (width `1 - 3*ELO = 181`);
   - if `v > w` (`2v + u > p` or `> 2p`) yet `h_0 <= h_2`, then `2*H(v) + H(u) <= (m or 2m) - 1 + 3*EHI`, so `H((2 + BETA_P)*v mod p)` lies in `[0, 3*EHI + 2)` (width `3*EHI + 2 = 119`, using `delta <= 2`).
   Together these bands have cardinality `(1 - 3*ELO) + (3*EHI + 2) = 3*EHI + 3 - 3*ELO = 300`. Symmetrically, `h_1` vs `h_2` restricts `H((1 + 2*BETA_P)*v mod p)` to the same width `300`, totaling `2*(3*EHI + 3 - 3*ELO) = 600`.

All six multipliers `1, BETA_P, BETA_P^2, BETA_P - 1, 2 + BETA_P, 1 + 2*BETA_P` are nonzero mod `p`, hence bijections on `F_p`, and each single value of `H(c*v mod p)` has at most `ceil(p / 2^64) <= 2^192` preimages `v in [1, p)`. Summing the five terms gives verbatim `certificate.py`:
$$\text{NWIN} = 2(\text{EHI} - \text{ELO}) + (1 - 2\,\text{ELO}) + (3 + 2\,\text{EHI}) + 2(\text{EHI} + 1 - \text{ELO}) + 2(3\,\text{EHI} + 3 - 3\,\text{ELO}) = 198 + 121 + 81 + 200 + 600 = 1,200,$$
and `D_WJ = TWB * NWIN * 2^192 <= 2^-52.7711` (with `3*D_WJ` in `P1_GOOD` unioning over all three orbit rotations).

### 3.2 Four-Strip Canonical 131-Bit Bucket Density (`KB_C131 <= 0.376 * KB_BUCKET` and Coarse Same-`u` Bound `c9_kb_131`)

Fixing a 131-bit `HH_INLINE` bucket (`D1 = 44` bits `L_hat(v_min)[63:20]`, `D2 = 44` bits `L_hat(u_min)[63:20]`, and `HB = 43` bits `~p[61:19] = ~H_hat(u_min)[61:19]` via `bic \s, x19, \p, lsr #14` with `x19 = 0x7000_ffff_ffff_ffe0`) leaves the top two bits `p[63:62] in {0, 1, 2, 3}` unfixed. Thus `j = H(u_min)` lies in the union of **four horizontal strips separated by `m/4 = 2^62`**, each of `B_HB = 2^19 + WH - 1 = 524,383` consecutive integers:
$$S_k = [j_0 + k m/4, j_0 + k m/4 + B_{\text{HB}}), \qquad k \in \{0, 1, 2, 3\}, \quad j_0 \in [0, m/4).$$

Outside the wrap strips of width `WRAPT_C = 121`, `(i, j) = (H(v_min), H(u_min))` satisfies `|A'(j) U B'(j)| <= h_int(j) + 3d + 2` (`d = PAD_C = 181`, `h_int(j) = m * h_norm(j/m)`). Setting `H_4(t) := sum_{k=0}^3 h_norm(t + k/4)` on `[0, 1/4]`, `H_4` is piecewise linear with breakpoints `{0, 1/12, 1/6, 1/4}`:
$$H_4(0) = 1, \qquad H_4\!\left(\tfrac{1}{12}\right) = \tfrac{31}{24}, \qquad H_4\!\left(\tfrac{1}{6}\right) = \tfrac{35}{24}, \qquad H_4\!\left(\tfrac{1}{4}\right) = \tfrac{3}{2}.$$
Hence `H_4` is **monotonically increasing** on `[0, 1/4]` with `max H_4 = 3/2`, and `sum_{k=0}^3 h_int(j + k m/4) <= (3/2)*m`. Including per-`j` wrap strips (`4*(6*WRAPT_C + 8)` across 4 strips) and up to `4*WRAPT_C*m` boundary-wrap pairs gives:
$$P_{\text{int}} = B_{\text{HB}}\left(\tfrac{3}{2}m + 12d + 8 + 4(6\,\text{WRAPT\_C} + 8)\right), \quad P_{\text{bnd}} = 4\,\text{WRAPT\_C}\cdot m + B_{\text{HB}}\left(\tfrac{3}{2}m + 6 B_{\text{HB}} + 12d + 8 + 4(6\,\text{WRAPT\_C} + 8)\right).$$
Applying the Lattice Lemma to each `(i, j)` pair gives `p_131^{direct} = (6/(r-1)) * max(P_int, P_bnd) * _PER_IJ_LAT`. Setting `_Q_SLABS_FOUR = ceil(3756 * 2^38 / 10000)` and `KB_C131 = (_Q_SLABS_FOUR / 2^38) * KB_BUCKET`, `certificate.py:c19c_c131` verifies in exact rationals that **`p_131^{direct} <= KB_C131 <= 0.376 * KB_BUCKET`** (`KB_BUCKET = KB(131)` spans all 4 strips, so `(3/2)/4 = 3/8 = 0.375` plus `0.0006` wrap padding).

**Coarse 131-bit same-`u` difference-set bound (`c9_kb_131`) and 3-shift sibling bound (`c_sib7_coarse`):**
For two leaves `L_1, L_2` from the same `Y`-index `u` to land in the same 131-bit `HH_INLINE` bucket — or in any fixed signed sibling offset `Delta_sib in {-1, 0, +1}` inside the same 130-bit `HH_OVF` bucket `~p[61:20]` — `H(u_1) - H(u_2) mod m` lies in **four** horizontal strips of width `2*B_HB + 1` (shifted by `Delta_sib * 2^19` mod `m/4`). Summing over `9` rotation pairs and `<= 4` curve preimages gives `(36/(r-1)) * 2^64 * 4 * (2*B_HB + 1) * _PER_STRIP_131 <= 48 * KB_BUCKET < 96 * KB_BUCKET` (`certificate.py:c9_kb_131`), validating `PAIR_SAMEX` (`Delta_sib = 0`) and the union over all `2*_OVF_GROUPS - 1 = 3` signed shifts: `3 * 48 = 144 <= 2 * 96 = 192 = _OVF_GROUPS * 96` (`c_sib7_coarse`).

---

## 4. Exact Derivations of `F_fast` + `MUL_F128` + `F_E1` (`_table18`), Fused `bwd`, and `OVF_CHAIN_VISITS`

### 4.1 Exact First-Principles Error Bounds (`F_fast`, `MUL_F128 < 8`, `F_E1`, `_table18`)

In the Even/Odd 6D pipeline (`leaf.s:EO_INC` and `secp_fe.s:FFAST_STORE`), all 6 torus coordinates are produced directly from 5-bank `Z_0/1`/`Z2_0/1`/`ZZ2_W2` `(103, 102, 51)` tables and 22-instruction `MUL_F128` (zero `BT`, `P1`, `E`/`G`/`F`, or Eisenstein `K'` tables):

1. **`F_fast(c)` (`secp_fe.s:FFAST_STORE`, 19 insns):** for each of the 10 canonical `Y`-only constants `c in [0, p)` (`b, beta*b, b^2, beta*b^2, -b*y_Y, beta*b*y_Y, beta^2*y_Y, -y_Y, -b^2*y_Y, beta*b^2*y_Y` stored in `Y_VIEW`, matching `secp_fe.s` and `bank_checks.py`), since `2^384 / p = 2^128 + C0 / 2^128 + C0^2 / (2^128 * p)`, `FFAST_STORE` stores the 6-limb (384-bit) scaled-reciprocal approximation `F_fast(c) = c * 2^128 + floor(c * C0 / 2^128)` to `2^384 * c / p`, satisfying exact truncation error `0 <= 2^384 * c / p - F_fast(c) <= _EPS_FFAST = 1 + C0^2 / 2^128` (and `0 <= floor(2^384 * c / p) - F_fast(c) <= 1`, verified in `math_checks.py`).
2. **22-instruction `MUL_F128` (`leaf.s`, bounded-error torus approximation `< 8` ULPs):** given a 4-limb (256-bit) residue `v = (v_0, v_1, v_2, v_3) in [0, 2^256)` and a 6-limb (384-bit) scaled reciprocal `F_fast(c)` in `x6..x11`, `MUL_F128` computes a bounded-error 128-bit torus approximation `(oH, oL)` to `2^128 * frac(c * v / p)` (11 insns for `oH`, 11 insns for `oL`) by accumulating the upper schoolbook partial products of `v * F_fast(c)` and dropping only sub-word tails whose exact rational sums satisfy:
   - `0 <= R_L - oL <= MUL_RL_MAX = _EPS_FFAST + 4*M64/2^64 + 3*M64^2/2^128 + 2*M64^2/2^192 + M64^2/2^256 = 8 - 3.795e-19 < 8` (in `L` ULPs),
   - `0 <= R_H - oH <= MUL_RH_MAX = _EPS_FFAST/2^64 + 4*M64/2^64 + 4*M64^2/2^128 + 3*M64^2/2^192 + 2*M64^2/2^256 + M64^2/2^320 = 8 - 4.337e-19 < 8` (in `H` ULPs),
   where `M64 = 2^64 - 1` (`certificate.py:c_mul_f128_lt8`, verified in `math_checks.py`).
3. **256-bit torus `F_E1` and `O_2 + F_E1` (`route.s:tbld_fe1`/`tbld_o2_fe1`):** for each of the 5 banks (`Z_0, Z_1, Z2_0, Z2_1, ZZ2_W2`, max `r < 2^39`), `T_BANK_START` seeds the initial 256-bit torus accumulator with the one-time half-ULP rounding bias `t_0 = (round(2^256 * v_0 / p) + 2^127) mod 2^256` and exact step `s = round(2^256 * step / p)`. Because `tbld_fe1` and `tbld_o2_fe1` step `t(r) = (t_0 + r*s) mod 2^256` across `r < 2^39` rows with `|e(r)| <= 0.5 + 0.5*r <= 2^38` and store `t(r) >> 128`, every bank row rounds to nearest within `0.5 + 2^38 / 2^128 = 0.5 + 2^-90` ULPs of `L`. Summing all 5 banks yields `|e_L| <= 5*(0.5 + 2^-90) = 5/2 + 5/2^90 = _FE1_L_ERR` (`_FE1_DRIFT = 5 * 2^39 / 2^129 = 5 / 2^90 < 2^-87`) and `|e_H| <= _FE1_H_ERR = _FE1_L_ERR / 2^64` (verified directly on the executed builders in `table_check.py` and across full-bank recurrences in `math_checks.py`).
4. **Linear combination through `NETS` and `LJ0C`/`SLH`/`SLV` (`_table18`):** Combining the signed even/odd input intervals `(_EH_AG, _EH_SG, _EH_AM, _EH_SM)` and `(_EL_AG, _EL_SG, _EL_AM, _EL_SM)` linearly through `NETS_COEFFS[t][i]` for both signs `sgn in {0, 1}`, all `t in {0, 1, 2}`, and all `i in {0, 1, 2}` (where `i = 2` `mvn` adds exact `+1` to both real `H` and real `L` errors) produces 72 strictly non-integer rational endpoints whose integer floors give `ERRH18` and `ERRL18` (`ERRH = [(-60, 35), (-26, 39), (-34, 43)]`, `WH = 96`, `ELO = -60`, `EHI = 39`, `NWIN = 1,200`; `ERRL = [(-59, 36), (-27, 42), (-34, 45)]`, `WL = 96`; verified across 600 random + extreme-corner vectors = 10,800 checks in `math_checks.py` with zero violations).

### 4.2 Exact Correlation-Free CFG Instruction Count of Fused `bwd` (`BWD_INC_BASE = 11491/16`, `PJ_BASE = 14/27`, total `103867/144`)

Tracing `kernels/leaf.s:bwd` (`2x`-unrolled fused `E24A` + `E24B` with 4x merged `PAIR7C`/`PAIR7C_I`, `RA`+`st64b` `SPLIT3_BODY`, 5-bank joint `ZZ2_W2`, `(x3, x27)` `-Y` retention across `NETK_P`, `[x29,#0..63]` scratch-line reuse, and inline `NETK_P`/`NETK_M` + `NETK_P_FS`/`NETK_M_FS` `FS`-tail inlining + `EM_NL`, loading the 64-B `EM_NL_consts` line `[w2|1, w3, 0, 0, H_LATCH, HH_MASK, H_OVF_CUR, #32]` from `[x29, #448]`, `hh\@` reloading `(0, 0)` from `[x29, #464]` preserving `H_HIT_DELTA = 5`, eliminating `keys` and per-leaf `EB` writes):
- **Prologue & epilogue (`BWD_FIX = 32`):** `21` prologue insns for even `n` (`tbnz bwd_r2` taken) or `22` prologue insns for odd `n` (`b bwd_r1`), plus `10`-insn epilogue (`dsb sy` + callee-saved restores + `ret`). Because `BWD_BASE_2Y = 1 + 17235 + 17237 = 34,473` includes the `1`-insn loop-head `sub sp, sp, #2048` that the first even pair skips on entry, the residual fixed constant above `(n // 2) * BWD_BASE_2Y + BWD_REM[n % 2]` is `21 + 10 - 1 = 30` for even `n` (`n >= 2`) and `22 + 10 = 32` for odd `n` (`<= BWD_FIX = 32`, verified exactly on `n = 1..4` in `bank_checks.py`).
- **Exhaustive `2 x 4^144`-path bottom-up DAG proof (zero cross-leaf independence assumption):** `bank_checks.py` Section 4f runs exact bottom-up DAG induction across every PC of BOTH expanded halves `E24A` (`bwd_r2..bwd_r1`, `17,235` all-fast all-0-JPATH insns) and `E24B` (`bwd_r1..dsb`, `17,237` insns), giving `BWD_BASE_2Y = 1 + 17235 + 17237 = 34,473` insns per `2 Y`s (`48` incidences) and proving deterministically over **all `4^144`** branch-outcome tuples of each half that there is **zero cross-leaf interaction**:
  - `104` leaves carry delta tuple `(0, 1, 1, 1)` (marginal `P(argmin != 0) <= 2/3 + 2*D_WJ + 1/(r - 1)`),
  - `16` leaves carry delta tuple `(0, 1, 0, 0)` (marginal `P(argmin == 1) <= 1/3 + 2*D_WJ + 1/(r - 1)`),
  - `24` leaves carry delta tuple `(0, 0, 0, 0)` (constant `0`).
  On the `8` `EO_PAIR_P4/P3`-preceding incidences per `Y` (`NETK_P_FS`/`NETK_M_FS`), inlining the 11-instruction `FS` prologue + `b.hs fs_ok` eliminates `b rem` (`-1` base insn per incidence, shifting Leaf 6 from `(0,1,0,0)` to `(0,1,1,1)` for a net `-2/3` insn/incidence on the `b.hs` fast path) while routing the `<= P_A_SMALL_HI` borrow slow path to a shared 9-instruction cold block `fs_bor_*` (`+3` insns on normal borrow vs `+2` for regular `FS`, giving `P_FS_BORROW = (4*2 + 8*3)/24 * P_A_SMALL_HI = (4/3)*P_A_SMALL_HI`; `+7` insns on `SD` fixup charged in `FIX_EXTRA["FS"] = 7`, all 16 `fs_bor_*` blocks verified statically in `bank_checks.py`). By linearity of expectation alone, the exact nominal `JPATH` average per leaf is `PJ_BASE = (104*(2/3) + 16*(1/3)) / 144 = 224/432 = 14/27` (`6 * 14/27 = 28/9 = 3.1111` insns/inc), and the upper bound is `PJ_MEAN = 14/27 + JPATH*(2*D_WJ + 1/(r - 1))`.

In `certificate.py`, `BWD_INC_BASE = 34473/48 = 11491/16` (which includes `EMIT_INC = 30`, split into Row 15 `EMIT_INC = 30` and Row 12 `BWD_INC - EMIT_INC` with `BWD_INC = BWD_INC_BASE + (4/3)*P_A_SMALL_HI`, `KEY_INC = 0`, `KEY_FIX = 0`) and Row 14 adds `6 * PJ_MEAN`:
$$\text{BWD\_INC\_BASE} + 6\cdot\text{PJ\_MEAN} = \frac{11491}{16} + \frac{28}{9} + 6\cdot\text{JPATH}\cdot\left(2 D_{\text{WJ}} + \frac{1}{r - 1}\right) = \frac{103867}{144} + 6\cdot\text{JPATH}\cdot\left(2 D_{\text{WJ}} + \frac{1}{r - 1}\right),$$
verified in `math_checks.py` and `bank_checks.py`. `fwd` is 4x-unrolled (`FWD24_ONE = 705`, `FWD_INC = 2821/96`, `FWD_FIX = 21`, `fwd(0) = 17`, exact on `n = 0..5`); fused `bwd` is 2x-unrolled (`BWD_BASE_2Y = 34,473`, `BWD_FIX = 32`, `BWD_REM = (0, 17237)`, expected `BWD_INC <= 718.2084`, verified on `n = 1..4`).

### 4.3 Exact `HH_OVF` Chain-Visit Bound (`OVF_CHAIN_VISITS`), Slice-Isolated `PHIN_OVF`, and Row-16 Conditional Stopping

In `kernels/route.s:ovf_scan`, overflowing leaves from `R2_OVERFLOW` chain into `HH_OVF[~p[61:20]]` (`HB_OVF = 42`, `32 TiB/H`), grouping `_OVF_GROUPS = 2^(HB - HB_OVF) = 2` sibling 131-bit `HH_INLINE` buckets (`_SIBS = 1` distinct sibling). If bucket `B` receives `N_k` clean leaves in sibling `k in {0, 1}`, `O_k = max(0, N_k - 1)` leaves overflow into `HH_OVF[B]`, so `ovf_chain` performs at most `C(O_B, 2) = sum_k C(O_k, 2) + O_0 O_1` visits (`O_B = sum O_k`). Using `C(max(0, n-1), 2) <= C(n, 3)` and `max(0, n-1) <= C(n, 2)` and summing over all `2^130` `HH_OVF` buckets gives:
$$\sum_B \binom{O_B}{2} \le \underbrace{\sum_{\{a,b,c\}} \mathbf{1}[\text{bkt}(a)=\text{bkt}(b)=\text{bkt}(c)]}_{T_3} + \underbrace{\sum_{\{\{a,b\},\{c,d\}\}} \mathbf{1}[\text{bkt}(a)=\text{bkt}(b)\ne\text{bkt}(c)=\text{bkt}(d),\,\text{ovf}(a)=\text{ovf}(c)]}_{T_4}.$$

**Slice-isolated uniform conditional stopping bound `PHIN_OVF[g]`:**
For any `S_old` of `<= 3` earlier chains `(c_i, k_i)` in groups `< g` (`g >= 1`; `PHIN_OVF[0] = 2^256`), we bound `P(B_g | X, S_old)` uniformly over every realization of `S_old` on `X in G_X`:
1. **Producer & slice isolation:** Each `(c_i, k_i) in S_old` shares its 256-chain `yround` inversion only with 255 other rounds of the same producer cluster `c_i`; let `Y_aff` be these `<= 768` chains. Cluster `c` routes `Y`s exclusively to consumer slices `sigma = (s << 10) | (c mod 2^10)`. Set `S_slices := {c' : (c' mod 2^10) in {c_i mod 2^10}}` (`<= 3` slice classes) and restrict `Gamma(m_g)` (the `m_g` rounds processed before group `g`) to `Gamma^{(-S_slices)}(m_g)`:
   - At most `3 * (NODES // N_POOLS) * NODES` (`N_POOLS = 1,024`) pairs in `GOOD_NODE_PAIRS` touch `S_slices`, giving `_OVF_DC := Fr(3 * (NODES // N_POOLS) * NODES, GOOD_NODE_PAIRS)`. Since `_OVF_DC * TFULL["mu"] < 1/2` (`c_phi_ovf_small`), `exp(-mu_g(1 - _OVF_DC)) <= (1 + 2 * _OVF_DC * TFULL["mu"]) * exp(-mu_g) = _OVF_MU_SCALE * exp(-mu_g)`, while `cs^{(-S_slices)} <= cs`.
   - Every `alpha = {L_1, L_2} in Gamma^{(-S_slices)}` has both producer clusters and consumer slices outside `S_slices`, so its coins, `yround` batches, buffers, chunks, and 128-bit meters are physically disjoint and independent of `S_old`, `Y_aff`, and all coins in `S_slices`.
2. **Adversarial absorption of `Y_aff`-touched consumer-node-rounds (`R_corrupt`):** `Y_aff` visits `<= 768 * L_CHAIN * M_G` consumer-node-rounds in `S_slices`, each capped at `B_CAP` `Y`s, yielding a pre-home attempted-record superset `R_corrupt` of size `<= _OVF_CORRUPT := 3 * 256 * L_CHAIN * M_G * B_CAP * LEAVES * MX < 2^69.76` determined exclusively by `(X, coins in S_slices)`.
3. **Two-level conditioning with tight `K_CORR = 16`, `K_DEF = 2^31` home reserve and complete same-slice + outside-slice bounds:** First, conditional on `(X, S_old)` alone, earlier touched rounds affect untouched `(sigma, m, k)` only via persistent fixup meters (which can only skip chunks), so all non-`R_corrupt` records (`U_slice_clean U U_slice_def U U_out`) are dominated by subsets of the unconditioned attempted-record populations of chains outside `Y_aff` (which, conditional on fixed `X`, are independent of `S_old`), preserving baseline `S_old`-unconditioned `d_p2`, `d_cl`, and `d_rq` on their reserved budgets. Second, partitioning `R_corrupt`-involving candidate pairs at `H_alpha` across `R_corrupt x R_corrupt`, `R_corrupt x U_slice_clean`, `R_corrupt x U_slice_def`, `R_corrupt x (U_out \ B_in)`, and `R_corrupt x B_in` (`success.md` Section 7.7(2), with `K_CORR = 16`, `K_DEF = 2^31`, `K_CLN = 64`, `CAND_CAP = 2^36`, `g_def` restricted to untouched chunks outside `T_touch`, and `CAND_CAP // 32` reserve, applying independence of `H_alpha` from all `coins in S_slices` and conditional independence of the dominating `S_slices \ Y_aff` and `U_out` populations given fixed `X`), adding `2 * _OVF_HOME_LOSS` plus the combined two-endpoint request loss gives **`_OVF_R_EXTRA <= 2^-13.3191 < 2^-13`** (`c_phi_ovf_small`). Thus uniformly over every realization of `S_old` (`|S_old| <= 3`):
   $$\mathbb{P}(B_g \mid X, S_{\text{old}}) \le \min(1,\, \text{\_OVF\_MU\_SCALE}\cdot\text{PHI}[g] + \text{\_OVF\_R\_EXTRA}) \le \text{PHIN\_OVF}[g]/2^{256} =: \phi_{\text{ovf}}(g).$$

Because `phi_ovf(g)` is **uniform over every realization of `S_old`** (independent of which buckets `S_old` lands in!), it pulls cleanly outside the expectation over `S_old`. Because approximate labels can depend on fixed `X` and leaf type, let `p_{i,B} = P(bkt(L_i) = B | X)` denote each leaf's marginal bucket distribution (`max_B p_{i,B} <= K := KB_C131`, `sum_B p_{i,B}^2 <= PAIRM_L2` by Section 5.2). By Cauchy-Schwarz:
- **Row 16 distinct-batch pairs (`_WMAIN = _ps_ovf(MAIN_G)`):** For any distinct-batch pair `{a, b}` with max arrival group `g`:
  $$\mathbb{E}\big[\mathbf{1}[B_g]\,\mathbf{1}[\text{bkt}(a)=\text{bkt}(b)] \mid X\big] \le \phi_{\text{ovf}}(g)\sum_B p_{1,B} p_{2,B} \le \phi_{\text{ovf}}(g)\sqrt{\sum_B p_{1,B}^2 \sum_B p_{2,B}^2} \le \phi_{\text{ovf}}(g)\cdot\text{PAIRM\_L2}.$$
- **3-tuples `T_3`:**
  - **(3a) 3 distinct batches (`_WTRIPLES * KB_C131 * PAIRM_L2`):** In all three occupancy patterns (`2 old + 1 new`, `1 old + 2 new`, `0 old + 3 new`), pulling `phi_ovf(g)` out leaves `phi_ovf(g) * sum_B p_{1,B} p_{2,B} p_{3,B} <= phi_ovf(g) * K * sqrt((sum_B p_{1,B}^2)(sum_B p_{2,B}^2)) <= phi_ovf(g) * KB_C131 * PAIRM_L2`.
  - **(3b) `2+1` batches:** `<= sum(SAMEX) * SG_FULL * PAIR_SAMEX * PAIRM_MAX`; **(3c) all 3 in one batch:** `<= _N_BATCHES * C(CLUST_BATCH, 3) * PAIR_SAMEX`.
- **4-tuples `T_4` (`3` pairings `{{u_1,v_1},{u_2,v_2}}`):**
  - **(4a) 4 distinct batches (`3 * _SIBS * _WQUADS * KB_C131^2 * PAIRM_L2`):** In all five occupancy patterns (`3+1`, `2+2 same`, `2+2 split`, `1+3`, `0+4`), pulling `phi_ovf(g)` out leaves `phi_ovf(g) * sum_O sum_{B_1 != B_2 in O} p_{1,B_1} p_{2,B_1} p_{3,B_2} p_{4,B_2} <= phi_ovf(g) * _SIBS * K^2 * sum_{B_1} p_{1,B_1} p_{2,B_1} <= phi_ovf(g) * _SIBS * KB_C131^2 * PAIRM_L2`.
  - **(4b-i..iv) Repeated-batch 4-tuples (`_T4_SAME`):** Conservatively bounded using `PAIRM_MAX = KB_C131 + 1/r` and `c_sib7_coarse` (`_OVF_GROUPS * PAIR_SAMEX`).
- **Mixed WLT-defective + clean sibling visits and defective 169-bit inline partial hits (`DEFWLT`):** For every 131-bit bucket `k` with `N_k` clean and `D_k` defective leaves, `max(0, N_k + D_k - 1) - max(0, N_k - 1) <= D_k * N_k + C(D_k, 2)` holds for all integers `N_k, D_k >= 0` (`math_checks.py`), and for every 130-bit `HH_OVF` bucket `B` grouping `_OVF_GROUPS = 2` sibling buckets (`N_B = sum N_k`, `D_B = sum D_k`, `O_B^tot <= O_B^clean + D_B`), `C(O_B^tot, 2) - C(O_B^clean, 2) <= D_B * N_B + C(D_B, 2)` holds identically (`math_checks.py`). Both right-hand sides count **unordered** pairs `{a, b}` with `a` or `b` defective (likewise for 169-bit `ovf_inl_hit` and 171-bit candidates). Every unordered distinct-batch pair `{a, b}` appears in `MAIN_G[g]` for a unique `g = max(group(a), group(b))` with `P(a or b def, cell(a)=cell(b) | X) <= RHO * D_WLT * (2 + D_M) * m` (disjoint union of `(a def, b cln)`, `(a cln, b def)`, `(a def, b def)`), and uniform `phi_ovf(g)` pulls cleanly outside (`_WMAIN = _ps_ovf(MAIN_G)`, exact factor `1 * _WMAIN`, no duplicate factor of 2!). `DEFWLT` keeps `SG_FULL * DWS * KB(131)` unweighted, applies the `F_(g-1)` tower bound `_ps(SG) * JPATH * D_WLT` to per-leaf defective canonicalization paths, multiplies `(OVF_CHAIN_VISIT + OVF_VER)` by `_OVF_GROUPS = 2`, and adds `+ 4 * OVF_INL_HIT` (`OVF_INL_HIT = 10`) inside both `KB_M` and `DWS * KB(131)`, while Row 18 charges `OVF_CHAIN_VISITS * OVF_VER + 4 * ELIST * OVF_INL_HIT`.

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

**Step 3 (Exact factor-of-2 tightening of `D_LAB_SYM`):** For any of the four Lemma R coordinates (`k in {64, 128}`, `c_ in {19, 20, 26}`, `M = 2^(k - c_)`), since `2^c_` divides `2^k`:
$$\left\lfloor \frac{2^k x}{p} \right\rfloor \bmod 2^{c\_} = \left\lfloor \frac{2^{c\_}(M x \bmod p)}{p} \right\rfloor.$$
Hence the boundary-strip condition `q(x) mod 2^c_ in [0, e_hi) U [2^c_ + e_lo, 2^c_)` is **identically equivalent** to `M x mod p` lying in **one single cyclic interval** `I_strip subset F_p`. Expanding `1_{R_M}(v, BETA_P v) * 1_{I_strip}(c v mod p)` in Fourier (`c = M` or `M * BETA_P`) gives:
$$\sum_{v \in R_M \cap S} 3(1 + \chi(v^3 + 7)) \le 3 b_i + 3\cdot (6 B_1^2)\cdot B_1 \cdot 4\sqrt{p}.$$
Summing over all 4 strips, averaging over all 324 exact `(r_1, i_1, r_2, i_2)` colliding-pair union widths (`WH324`, `WL324`, `success.md` Section 7.7), and dividing by `r - 1` yields `D_LAB_SYM = (1/(108*(r-1))) * sum_{r_1,i_1,r_2,i_2} sum_i b_i + D_LAB_HW_ERR <= 2^-11.8361` (`D_LAB_HW_ERR < 2^-97.35`, dominating every single-leaf `D_LAB_SINGLE(r_) <= 2^-12.0934`).

### 5.2 Exact L2 + Stepanov-Schmidt Bound `PAIRM_L2` (`<= 1.0140 * 2^-131`)

Let `P_1, P_2` be independent uniform points in `G \ {O}`, and let `E_good` be the event outside the `3*D_WJ + D_LAB_SYM` orbit-ordering and Lemma R boundary strips.
1. **Boundary-strip split:** If either `P_1` or `P_2` falls outside `E_good`, the other independent point hits its 131-bit bucket w.p. `<= KB_C131`, contributing `<= 2*(3*D_WJ + D_LAB_SYM)*KB_C131 =: _L2_BND`. On `E_good`, the emitted 131-bit bucket equals the exact unperturbed map `b*(v_min) = (floor(2^108 v_min/p) mod 2^44, floor(2^108 u_min/p) mod 2^44, floor(2^45 u_min/p) mod 2^43)`.
2. **Exact `m(v) = 1 + chi(v^3 + 7)` expansion:** Writing `v_2 == v_1 + delta (mod p)`:
   $$\Pr[b^*(v_{\min}(P_1)) = b^*(v_{\min}(P_2))] = \frac{9}{(r - 1)^2}\left[\underbrace{\sum_{B} N(B)^2}_{\text{Term (I)}} + \underbrace{\sum_{\delta \ne 0}\sum_{v} w_\delta(v)\big(\chi(v^3+7) + \chi((v+\delta)^3+7) + \chi(F_\delta(v))\big)}_{\text{Terms (II)+(III)}} + \underbrace{\sum_{v \in R_M}(m(v)^2 - 1)}_{\delta = 0, \le 2p}\right],$$
   where `N(B) = |{v in R_M : b*(v) = B}|` and `w_delta(v) = 1[v, v+delta in R_M, b*(v) = b*(v+delta)]`.
3. **Term (I) (Exact monotone L2 integral `F_4 = 1037/1024`):** Fix any `B = (d1, d2, tp)`. Its `(i, j) = (H(v), H(u))` cells lie in 4 strips `j in [tp*2^19 + k*2^62, tp*2^19 + k*2^62 + 2^19)`. Since `h_norm` is `3/2`-Lipschitz, each `j` has `<= 2^64 * h_norm(j/2^64) + 10` cells touching `R_M`, giving `<= 2^83 * (H_4(tp/2^45) + _EPS_H)` cells (`_EPS_H = 6/2^45 + 40/2^64`). Inside each cell `(i, j)`, `(d1, d2)` fixes one `ceil(p/2^108) x ceil(p/2^108)` micro-rectangle containing `<= _M_CELL = (ceil(p/2^108) + FA)(ceil(p/2^108) + 2*FA - FB)/p` points of `Lambda` (Lattice Lemma). Squaring and summing over all `2^88` pairs `(d1, d2)` and `2^43` values of `tp`, since `H_4` is **monotonically increasing** on `[0, 1/4]`, the left Riemann sum satisfies `(1/2^43) sum H_4(tp/2^45)^2 <= 4 * int_0^(1/4) H_4(t)^2 dt = (16/9) * F_4`, where **`F_4 = (9/4) * int_0^(1/4) H_4(t)^2 dt = 1037/1024`** (verified in exact rationals by `math_checks.py` and `numeric_check.py`). This gives `_L2_TERM1 <= 1.01270 * 2^-131`.
4. **Terms (II) + (III) (1-interval bin-agreement identity + Schmidt):** For any integer powers `2^b | 2^a` (`(a, b) in {(108, 44), (45, 43)}`), writing `z = (2^(a-b) v mod p)/p`, `floor(2^a v/p) mod 2^b = floor(2^b z)` agrees at `v` and `v + delta` **iff** the signed residue `td = 2^(a-b) delta mod^+- p` satisfies `|td| < p/2^b` AND `(2^a v mod p)` lies in **one single interval** `[0, p - 2^b td)` (if `td >= 0`) or `[2^b(-td), p)` (if `td < 0`) — with zero wrap edge cases (verified exhaustively on `p_0 = 1009` in `math_checks.py`). Thus:
   - `w_delta` is the product of two `R_M` indicators and three 1D interval indicators, so `\|\widehat{w}_\delta\|_1 <= (6 B_1^2)^2 * B_1^3 = 36 B_1^7`.
   - Every nonzero `delta` with `w_delta != 0` has `(2^64 delta, 2^64 BETA_P delta) mod^+- p in [-p/2^44, p/2^44]^2`, so the 2D Lattice Lemma (Section 2.1) immediately bounds `|Delta| <= _DELTA_UB = ceil((_DBOX + FA)(_DBOX + 2*FA - FB)/p) < 2^170.01`.
   - By Step 2 (`(4 + 4 + 7)*sqrt(p) = 15*sqrt(p)`), **`_L2_TERM23 = (9/(r-1)^2) * (_DELTA_UB * 36 * B_1^7 * 15 * SQRT_P_UP + 2*p) < 2^-149.3`** (`< 3.1 * 10^-6` of `2^-131`).
Adding `+ 2/r` (for `P_1 = O` or `P_2 = O`) gives **`PAIRM_L2 = _L2_TERM1 + _L2_TERM23 + _L2_BND + 2/r < 1.013938 * 2^-131`** (`certificate.py:c19c_l2`). For the Weil/Jacobi bound on `A(X) < 2^250` (`N(I)`) and non-canonical `tbld_p1` `E_Z_CARRY` proofs, see `success.md` Section 7.6.
