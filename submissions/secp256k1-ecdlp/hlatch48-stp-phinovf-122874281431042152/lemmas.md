# Self-Contained Derivations of `D_SITES`, `E_FIX`, `D_YGEN`, `D_BATCH`, Lemma R (`D_LAB_SYM/2`), `NWIN`, 4-Strip `KB_C131`, `PAIRM_L2` (L2 + Schmidt), Lemma K (`BT1` Word 4), `keys`, and `OVF_CHAIN_VISITS`

This companion proof document makes every quantitative premise in `certificate.py` self-contained without relying on external accepted claims. Every assembly line reference is to the restored sources inside `runtime.json` and `runtime2.json` (`kernels/leaf.s`, `kernels/secp_fe.s`, `kernels/route.s`, `kernels/ytransport.s`), and every constant matches `certificate.py` verbatim.

Throughout, `p = 2^256 - C0` with `C0 = 2^32 + 977`, `r = |G|` (secp256k1 prime order, `r < p`), `BETA_P` satisfies `BETA_P^2 + BETA_P + 1 == 0 (mod p)`, `TWB = 2 / (r - 1)`, `L_CHAIN = YROUNDS * YPC = 63520 * 33 = 2,096,160`, `MX = 6`, `Q2 = MX * L_CHAIN = 12,576,960`, `QP = Q2 / 2 = 3 * L_CHAIN = 6,288,480`, `CH = 2^22 = 4,194,304`, `B_CAP = 2^26 - 1`, `CHK = 2`, and `FIX_BATCH = 54 * CH = 226,492,416`.

---

## 1. Batch-Kernel Exceptional Events (`D_SITES`, `D_YGEN`, `D_BATCH`) and Metered Fixup Expectation (`E_FIX`, `FIXUPS`, `EF_Q`, `d_f`)

### 1.1 Exhaustive Macro Inventory of `fwd` and `bwd`

For a fixed pool sextuple `(X_0, ..., X_5)` (grouped into three pairs `(X_(2q), X_(2q+1))`, `q in {0, 1, 2}`) and a chunk of `n <= CH` input points `Y_0, ..., Y_{n-1}` (`6n <= 6*CH` incidences, `36n <= 36*CH` emitted leaves), `kernels/ytransport.s:ychunk` (lines 127-195) executes:

1. **`ycoin` (`ytransport.s:96-122`):** draws a fresh blinding scalar `rho` uniformly from `[1, r)` (outside the separately charged `COIN_FAIL_PH13` event), leaving `rho` in registers `(x24, x25, x26, x27)`. Because `1 <= rho < r < p`, `rho` is nonzero modulo `p`, and is independent of `X`, of all `Y_u`, and of the slice partition `s(Y) = (x(Y)^3 mod p) >> 223`.
2. **`fwd` (`leaf.s:1054-1081`, `FWD6_ONE` lines 995-1009):** for each `Y_u` and each pair `q in {0, 1, 2}` (`3n` pair steps `t = 0, ..., 3n - 1`):
   - Computes the pair product `P_t = D_(2q)(Y_u) * D_(2q+1)(Y_u) mod p = (A(Y_u) - A_(2q)) * (A(Y_u) - A_(2q+1)) mod p` (`A(P) = y(P)^2 mod p`) via `LKP6_PAIR` (`leaf.s:223-248`, two `LKFOLD4` calls for `q = 0, 1`) and `LK1` (`leaf.s:976-994`, one `LKFOLD4` call for `q = 2`). That is **1 `LKFOLD4` (`BLK`) per pair** (`QP` per chain).
   - Multiplies the running accumulator `acc_t = rho * prod_{j < t} P_j mod p` (`acc_0 = rho`) by `P_t` using `P1X` (`leaf.s:249-258`), which runs `RF` (exact 64x256 product) + **3 `SHX`** (shifting `acc_t` by `2^64`, `2^128`, `2^192` mod `p`) + 3 `RA` (exact 6-limb schoolbook accumulate) + **1 `FDX`** (folding `acc_{t+1} = acc_t * P_t` back to 256 bits). That is **3 `SHX` and 1 `FDX` per pair** (`3*QP` and `QP` per chain).
3. **`fe_inv` (`secp_fe.s:208-290`):** inverts `acc_{3n} = rho * prod_{j < 3n} P_j mod p` using exact mod-`p` `fe_mul_f`/`fe_sqr_f` (`REDC` lines 26-58; exact for every 256-bit input in `[0, 2^256)`). Outside the zero-denominator event (`D_j = 0`), `acc_{3n} != 0 (mod p)` so `inv_acc_{3n} = acc_{3n}^{-1} mod p` is exact.
4. **`bwd` (`leaf.s:1082-1124`, `E4` = `BWDPK01`/`BWDPK00`/`BWDPK10` lines 595-619):** sweeps pairs in reverse order `t = 3n - 1` down to `0`. At each pair (`BWDPH`, lines 580-584):
   - **`PAIR7C` (`leaf.s:259-274`):** multiplies `inv_acc_{t+1} = rho^{-1} * prod_{j <= t} P_j^{-1} mod p` simultaneously by `acc_t` (yielding `inv_pair_t = 1 / P_t mod p`) and by `P_t` (yielding `inv_acc_t = rho^{-1} * prod_{j < t} P_j^{-1} mod p`). It executes 2 `RF` + **3 shared `SHX`** on `inv_acc_{t+1}` + 6 `RA4` + **2 checked `FDX`** (for `inv_pair_t` and `inv_acc_t`). That is **3 `SHX` and 2 `FDX` per pair** (`3*QP`, `QP`, `QP` per chain).
   - **`C1BSPLIT_BDAY` (`leaf.s:269-309`):** loads the odd-frame words `A_(2q+1)` and positive `delta_A = A_(2q+1) - A_(2q)` (`0 < delta_A < 2^63`), computes `D_(2q+1) = A(Y_u) - A_(2q+1) mod p` via **1 checked `FS`**, then multiplies `D_(2q+1)` by `inv_pair_t` (giving `z_(2q) = 1/D_(2q)`) using 1 `RF` + **3 `SHX`** on `D_(2q+1)` + 3 `RA4` + unchecked fold 1 (`WLT[5]`), and adds `delta_A * inv_pair_t` (giving `z_(2q+1) = 1/D_(2q+1)`) via unchecked fold 2 (`WLT[6]`; both unchecked folds proved in `success.md` Section 7.4). That is **1 `FS` and 3 `SHX` per pair** (`QP` and `3*QP` per chain).
   - **Incidence leaf stage (`BG` / `BHR` / `BHE` / `BH2`, twice per pair = `Q2` per chain):** `P1_3WIN` (all 9 unchecked carry/borrow sites proved in `success.md` Section 7.4 as `WLT[0..4]` plus `SQ_TBL`'s `SQ_MADD_BAD` and `SQ_ADC_BAD`), `BLK3F` (exact mod `2^256`, Lemma F), **2 checked `ROWSG`** calls per incidence (`leaf.s:390-403`, metered `SD` fixup `RW = 8` per quad, `FIX_RW = C0 * 2^192`, `0` defects), and `KTFPF`/`KTFPP` (exact mod `2^128`, Lemma K, Section 4.1 below).

Counting metered `SD` sites per quad (2 pairs = 4 incidences) gives `SHX = 18`, `FDX = 6`, `FS = 2`, `BLK = 2`, `RW = 8` (`sum = 36`, matching `FIX_SITES_QUAD` in `certificate.py:152`), i.e., **54 `SD` sites per `Y`-point** and `FIX_BATCH = 54 * CH = 226,492,416` per chunk.

### 1.2 Exact Macro Analysis: Overflow Defects (`SITES`) vs. Metered Fixups (`FIXUPS`)

**First-defect union principle.** Order all arithmetic macro steps of a chunk chronologically. Under the first-defect union bound, when bounding the probability that step `k` is the **first** step to suffer an exceptional event (zero denominator, `yround` defect, non-canonical pair inverse, or `SHX`/`FDX` carry drop), every earlier step `j < k` executed without overflow or zero denominator, so every 256-bit register operand entering step `k` lies in `[0, 2^256)` and equals its exact mathematical field residue modulo `p`. Every macro in `fwd`/`bwd` has the following exact behavior on inputs in `[0, 2^256)`:

1. **`LKFOLD4` (`leaf.s:205-215`, `BLK`, `0` defects, `FIX_LK7 = 21*C0*2^192`):**
   `LKP6_PAIR` and `LK1` sum four 256-bit words (`A(Y)^2 < p` at `[x1]` and three `fwd` table rows `< p`) into `(low, c)` with `0 <= low < 2^256` and `0 <= c <= 3`. Let `U = low + c*2^256 == clean (mod p)` with `clean in [0, p)`.
   - *Zero overflow:* `LKFOLD4` computes `a = (s + c*C0) mod 2^64` (since `c*C0 <= 3*C0 < 2^64`, `a < s` iff `s + c*C0 >= 2^64`). On wrap, `subs/adcs/adcs` propagates `+1` through limbs `1..3`, and if limb 3 wraps (`hs`), adds `C0` to `a`. Because wrap implies `a = s + c*C0 - 2^64 < c*C0 <= 3*C0`, `a + C0 < 4*C0 << 2^64` cannot overflow limb 0. Thus `LKFOLD4` is **always exact modulo `p`** (`0` entries in `SITES`).
   - *Fixup cardinality (`FIX_LK7`):* Writing `U = clean + k*p = clean + k*2^256 - k*C0` gives `low + c*C0 = clean + (k - c)*p`. Since `0 <= low + c*C0 < 2^256 + 3*C0 < 2*p`, we have `k - c in {0, 1}`. If `k = c`, `low = clean - c*C0`, so `s + c*C0 >= 2^64` iff `clean mod 2^64 < c*C0`. If `k = c + 1`, `low = clean + 2^256 - (c + 1)*C0 < 2^256`, which forces `clean < (c + 1)*C0` (hence `clean mod 2^64 < (c + 1)*C0`). In both cases, `LKFOLD4` triggers `SD` only if `clean mod 2^64 < (c + 1)*C0 <= 4*C0`, which covers at most `4*C0*ceil(p / 2^64) <= 4*C0*2^192 < 21*C0*2^192 = FIX_LK7` residues `clean in [0, p)` (conservatively retaining the 7-window constant `21*C0*2^192`).

2. **`FS` (`leaf.s:135-148`, `0` defects, `FIX_SUB = C0*2^192`):**
   In `C1BSPLIT_BDAY` (line 285), `FS` subtracts canonical `A_(2q+1) < p` from canonical `A(Y) < p` (produced by `RED` in `secp_fe.s:535`).
   - *Zero underflow:* if `A(Y) >= A_(2q+1)`, the borrow flag is clear (`t = 0`) and no fixup executes. If `A(Y) < A_(2q+1)`, then `2^256 + A(Y) - A_(2q+1) >= 2^256 - (p - 1) = C0 + 1`, so subtracting `C0` yields `>= 1 > 0`: `sbc` on word 3 **can never underflow** (`0` entries in `SITES`).
   - *Fixup cardinality (`FIX_SUB`):* the fixup branch (`b.hs 9f` not taken) runs iff `A(Y) < A_(2q+1)` and `((2^256 + A(Y) - A_(2q+1)) mod 2^64) < C0`. Since `clean = p + A(Y) - A_(2q+1) = (2^256 + A(Y) - A_(2q+1)) - C0`, this holds iff `clean mod 2^64 >= 2^64 - C0`. Because `p = 2^256 - C0`, the top `2^64`-block `[2^256 - 2^64, p)` contains zero such residues and each of the `2^192 - 1` lower blocks contains `C0`, totaling `(2^192 - 1)*C0 < C0*2^192 = FIX_SUB`.

3. **Checked `ROWSG` (`leaf.s:390-402`, `0` defects, `FIX_RW = C0*2^192`):**
   `ROWSG` consumes `x16 = floor(d_hi * C0 / 2^64)` (`d_hi = d[63:13] << 13`) preloaded from `BT1` word 4 (`FAM = 31`) in `BLK3F`, executing `adds \a, \a, x16; b.lo 9f; adcs \q,\q,xzr; adcs \c,\c,xzr; adc \d,\d,xzr; SD x10; 9:` before adding `x24..x27` (`y1`).
   - *Zero dropped carries:* Since `x16 = floor(d_hi * C0 / 2^64) < C0` and full carry propagation runs through limbs `1..3` (`adds/adcs/adcs/adc`), every input `w in [0, 2^256)` produces the exact mod-`2^256` fraction `y0` required by Lemma F (`E0R = [0, 1 + 2^-18]`, wrapping cleanly mod `2^256` on noncanonical `w` near `2^256 - 1`; `0` entries in `SITES` and `0` entries in `WLT`; Lemma V stays at `D_M = 3,732` and `D_WLT <= 2^-24.4754`).
   - *Fixup cardinality (`FIX_RW`):* The `SD` branch executes iff `a + x16 >= 2^64`, requiring `a >= 2^64 - C0`, which holds for at most `C0 * 2^192 = FIX_RW` residues `w_+- in [0, p)` (with fiber `<= 6`, `2*Q2` calls per chain -> entry 9 of `FIXUPS`).

4. **`SHX` (`leaf.s:113-122`, defect `SHX_BAD = 2^64 * 2^33 = 2^97`, fixup `FIX_ROW = C0*2^192`):**
   Given a 256-bit input `U = (a, p_1, q_2, d) in [0, 2^256)`, `SHX` computes `2^64*U mod p` as `l = (d*C0) mod 2^64`, `h = floor(d*C0/2^64) < C0`, and `(a + h, p_1, q_2)` with carry propagation via `adds/adcs/adcs`.
   - *Overflow defect (`SHX_BAD = 2^97`):* the carry out of `adcs \q, \q, xzr` (line 119) is dropped iff **all three** hold simultaneously: (i) `p_1 = 2^64 - 1` (1 choice), (ii) `q_2 = 2^64 - 1` (1 choice), and (iii) `a >= 2^64 - h` (`h = floor(d*C0/2^64)` choices for each `d in [0, 2^64)`). Summing over all `d in [0, 2^64)` gives the exact integer count of overflowing `U in [0, 2^256)`:
     $$N_{\text{SHX}} = \sum_{d=0}^{2^{64}-1} \left\lfloor \frac{d \cdot C_0}{2^{64}} \right\rfloor = \frac{(2^{64} - 1)(C_0 - 1) + \gcd(2^{64}, C_0) - 1}{2} < 2^{63} C_0 < 2^{96} < 2^{97} = 2^{64} \cdot 2^{33} = \text{SHX\_BAD}$$
     (verified exactly in `math_checks.py`; `SHX_BAD / N_SHX > 3.9999`). Because every `U in [0, 2^256)` determines a unique residue `U mod p`, and at the `s`-th `SHX` (`s in {0, 1, 2}`) of `P1X`, `PAIR7C`, or `C1BSPLIT_BDAY` we have `U == 2^(64*s) * V (mod p)` with `2^(64*s)` invertible mod `p`, at most `N_SHX < SHX_BAD` clean residues of `V mod p` can trigger an overflow at that `SHX` site.
   - *Fixup cardinality (`FIX_ROW = C0*2^192`):* the fixup branch (`b.lo 9f` not taken) executes iff `a + h >= 2^64`, requiring `a >= 2^64 - C0`. Counting both canonical `U = U_clean < p` (`(2^192 - 1)*C0` residues) and non-canonical `U = U_clean + p < 2^256` (`<= C0` residues with `U_clean < C0`) gives at most `C0*2^192 = FIX_ROW` residues of `V mod p`.

5. **`FDX` (`leaf.s:123-134`, defect `FOLD_BAD = 2^66 * C0`, fixup `FIX_FOLD = (2^66 + 1)*2^128*C0`):**
   In `P1X` (`leaf.s:255-262`) and `PAIR7C` (`leaf.s:266-278`), `RF` + three `RA`/`RA4` rows form the exact integer sum `S = sum_{k=0}^3 a_k * U_k` of four `64 x 256`-bit products (`a_k < 2^64`, `U_k < 2^256`). Thus `S <= 4*(2^64 - 1)*(2^256 - 1) < (2^66 - 4)*2^256`. Writing `S = L + T*2^256` with `L = (e, f, y, z) in [0, 2^256)` and `T = i + j*2^64`, we have `0 <= T < 2^66 - 4`, hence `j <= 3`. Therefore:
   - In `RA`/`RA4`, `adc \j, \y, xzr` never overflows (`j <= 3`).
   - In `FDX`, `madd \h, \j, x4, \h` (line 126) computes `floor(i*C0/2^64) + j*C0 <= 4*C0 - 1 < 2^35 << 2^64`, so `(l, h)` equals the exact 128-bit product `T * C0 < 2^66 * C0 < 2^99`.
   Let `S == clean (mod p)` with `clean in [0, p)` and `S = clean + q*p = clean + q*2^256 - q*C0`. Then `L + T*C0 = clean + (q - T)*p`. Because `0 <= L + T*C0 < 2^256 + 2^99 < 2*p`, we have `q - T in {0, 1}`.
   - *Overflow defect (`FOLD_BAD = 2^66 * C0`):* `FDX` drops a carry out of `adc \z, \z, xzr` (line 131) iff `L + T*C0 >= 2^256`. If `q = T`, `L + T*C0 = clean < p < 2^256` (no overflow). If `q = T + 1`, `L + T*C0 = clean + p = clean + 2^256 - C0`, so `L + T*C0 >= 2^256` implies `clean >= C0`, while `L < 2^256` implies `clean = L - 2^256 + (T + 1)*C0 < (T + 1)*C0 <= 2^66 * C0`. Hence `clean in [C0, 2^66 * C0)`, which has strictly fewer than `2^66 * C0 = FOLD_BAD` residues in `[0, p)`.
   - *Fixup cardinality (`FIX_FOLD = (2^66 + 1)*2^128*C0`):* the fixup branch (`b.lo 9f` not taken) runs iff `(L mod 2^128) + T*C0 >= 2^128`. If `q = T`, `L = clean - T*C0`, so `(L mod 2^128) + T*C0 >= 2^128` iff `clean mod 2^128 < T*C0 < 2^66*C0`. If `q = T + 1`, `clean < (T + 1)*C0 <= 2^66*C0` (already inside `clean mod 2^128 < 2^66*C0`). Across the `2^128` blocks of size `2^128` covering `[0, p)`, there are at most `2^128 * 2^66 * C0 < (2^66 + 1)*2^128*C0 = FIX_FOLD` residues `clean in [0, p)`.

### 1.3 Exact Correspondence Table (`SITES`, `FIXUPS`) and Fiber Multiplicities (`<= 36`, `<= 6`)

For any fixed residue `c in F_p`, the probability (per evaluation of a site, outside zero denominators `D_j = 0`) that the site's clean operand hits `c` is bounded by `mult / (r - 1)`:

- **`rho`-blinded sites (`P1X`, `PAIR7C` `SHX` and 2nd `FDX`):** the clean operand is `acc_t = rho * prod_{j < t} P_j`, `acc_{t+1}`, `inv_acc_{t+1} = rho^{-1} * prod_{j <= t} P_j^{-1}`, or `inv_acc_t` (times invertible `2^(64*s)` for `SHX`). Conditioned on arbitrary `X`, arbitrary slice `s`, and arbitrary nonzero `Y_0, ..., Y_{n-1}`, the maps `rho -> rho * u mod p` and `rho -> rho^{-1} * u mod p` (`u != 0`) are **injective** on `[1, r)` (since `r < p`), so at most **`1`** value of `rho in [1, r)` hits `c`, giving exact fiber multiplicity **`1 <= 36`**.
- **Pair-product sites (`BLK`, `PAIR7C` 1st `FDX`):** the clean operand is `P_q = (y_Y^2 - A_(2q))*(y_Y^2 - A_(2q+1)) mod p` or `inv_pair = 1 / P_q mod p`. For fixed `X` and `c in F_p`, fixing `P_q = c` (or `1/P_q = c != 0`) is quadratic in `y_Y^2` (at most `2` roots for `y_Y^2`, `2` signs `+-y_Y`, and `3` roots `x_Y` of `x^3 = y^2 - 7`), giving at most **`12 <= 36`** points `Y in G \ {O}`.
- **Single-difference sites (`C1BSPLIT_BDAY` `FS` and `SHX`):** the clean operand is `D_(2q+1) = y_Y^2 - A_(2q+1) mod p` (times `2^(64*s)`), which fixes `y_Y^2` uniquely -> at most **`6 <= 36`** points `Y in G \ {O}`.
- **Checked `ROWSG` (`leaf.s:400-413`):** clean `w_+- = 1/(y_Y +- y_X)^2` has fiber `<= 6` (2 calls per incidence = `2*Q2` per chain, `FIX_RW = C0*2^192`, `FIX_EXTRA["RW"] = 6`).

The table below gives the exact 1-to-1 correspondence between the shipped metered macros in `kernels/leaf.s`, the 6 entries of `SITES` (`certificate.py:422`), and the 9 entries of `FIXUPS` (`certificate.py:431-432`):

| # | Kernel macro & lines (`leaf.s`) | Clean operand | Per-chain count | True fiber | Charged `mult` | `SITES` defect bound | `FIXUPS` trigger bound |
|---|---|---|---|---:|---:|---|---|
| 1 | `LKP6_PAIR`/`LK1` (`LKFOLD4`, 200-210, 246-247, 1021) | `P_q = D_(2q) D_(2q+1)` | `QP` | `<= 12` | `36` | `0` (exact) | `FIX_LK7 = 21*C0*2^192` (`>= 4*C0*2^192`) |
| 2 | `P1X` `3 SHX` (251, 253, 255) | `2^(64s) acc_t` | `3*QP` | `<= 1` | `36` | `SITES[0]: SHX_BAD = 2^97` | `FIX_ROW = C0*2^192` |
| 3 | `P1X` `1 FDX` (257) | `acc_{t+1}` | `QP` | `<= 1` | `36` | `SITES[1]: FOLD_BAD = 2^66*C0` | `FIX_FOLD = (2^66+1)*2^128*C0` |
| 4 | `PAIR7C` `3 SHX` (263, 266, 269) | `2^(64s) inv_acc_{t+1}` | `3*QP` | `<= 1` | `36` | `SITES[2]: SHX_BAD = 2^97` | `FIX_ROW = C0*2^192` |
| 5 | `PAIR7C` 1st `FDX` (272) | `inv_pair_t = 1/P_q` | `QP` | `<= 12` | `36` | `SITES[3]: FOLD_BAD = 2^66*C0` | `FIX_FOLD = (2^66+1)*2^128*C0` |
| 6 | `PAIR7C` 2nd `FDX` (273) | `inv_acc_t` | `QP` | `<= 1` | `36` | `SITES[4]: FOLD_BAD = 2^66*C0` | `FIX_FOLD = (2^66+1)*2^128*C0` |
| 7 | `C1BSPLIT_BDAY` `1 FS` (280) | `D_(2q+1) = A(Y) - A_(2q+1)` | `QP` | `<= 6` | `36` | `0` (exact) | `FIX_SUB = C0*2^192` |
| 8 | `C1BSPLIT_BDAY` `3 SHX` (282, 284, 286) | `2^(64s) D_(2q+1)` | `3*QP` | `<= 6` | `36` | `SITES[5]: SHX_BAD = 2^97` | `FIX_ROW = C0*2^192` |
| 9 | `ROWSG` (400-413) | `w_+- = 1/(y_Y +- y_X)^2` | `2*Q2` | `<= 6` | `6` | `0` (exact) | `FIX_RW = C0*2^192` |

Hence `D_SITES_tight = QP*(24*SHX_BAD + 14*FOLD_BAD)/(r - 1)` (using the true fibers `1, 12, 6` above), while `certificate.py` charges `D_SITES = QP*(324*SHX_BAD + 108*FOLD_BAD)/(r - 1) <= 2^-127.3389`, leaving a fiber slack of `D_SITES_slack = QP*(300*SHX_BAD + 94*FOLD_BAD)/(r - 1) > 2^-127.6`.

### 1.4 `D_YGEN`, 256-Chain Propagation Slack, `D_BATCH`, `g_def`, `E_FIX`, `EF_Q`, and `d_f`

1. **`D_YGEN = YROUNDS * (YPC + 34) / (r - 1)` (`certificate.py:422`):**
   In `kernels/secp_fe.s:yfwd_chain` (lines 658-672) and `ybwd_chain` (lines 673-723), every field operation uses exact `fe_mul_f`, `fe_sqr_f`, `fe_inv`, `FADD`, `FSUB`, `RED` (zero carry drops). In each of the `YROUNDS = 63,520` rounds of a chain `(C, S)` (`C` uniform on `G`, `S != O`), the only exceptional events are:
   - any of the `17` chord denominators `x([33]S) - x(C)` (line 660) or `x([i]S) - x(C)` (`1 <= i <= 16`, lines 664-670) vanishing (`C = +- [i]S`, `2*17 = 34` values of `C` per fixed `S`), or
   - any of the `YPC = 33` emitted points `C + delta*S` (`delta in [-16, +16]`) equalling `O` (`YPC = 33` values of `C`).
   Unioning over `YROUNDS` rounds gives `<= YROUNDS * (YPC + 34) / r <= YROUNDS * (YPC + 34) / (r - 1) = D_YGEN <= 2^-233.9790`.

2. **Chunk defect probability `D_BATCH` (`certificate.py:423-426`), 256-chain `yround` propagation, and global union `g_def` (`certificate.py:636`):**
   Adding the zero-denominator (and legacy single-inverse canonicality) event `Q2 * 6*(C0 + 1)/(r - 1)` and `D_PAIR_INVERSE_CHAIN = 12*(C0 + 1)*QP/(r - 1)` (`success.md` Section 7.5), and scaling per-chain rates (`L_CHAIN` points) to a chunk of `CH` points via `CH / L_CHAIN` plus `CH * D_YGEN`, yields:
   $$D_{\text{BATCH}} = \frac{\text{CH}}{L_{\text{CHAIN}}}\left(D_{\text{SITES}} + Q_2 \frac{6(C_0 + 1)}{r - 1} + D_{\text{PAIR\_INVERSE\_CHAIN}}\right) + \text{CH}\cdot D_{\text{YGEN}}.$$
   *Exact accounting for shared 256-chain `yround` inversion and slice partitioning:*
   - In `secp_fe.s:yround` (lines 773-800), one `fe_inv` is shared across `YB = 256` chains of a generation batch, so a single `yround` zero denominator on one chain can corrupt up to `256` chains (`256 * L_CHAIN` points `Y`, hence up to `256 * L_CHAIN` distinct slice chunks, and `256 * L_CHAIN * 36*CH` emitted leaves in the worst case where every corrupted `Y` lands in a distinct full chunk of `36*CH` leaves / `FIX_BATCH` fixup sites).
   - For **`g_def = NODES * q1p * CHK * D_BATCH`** (global union bound over the entire run): the event "any defect occurs anywhere in the run" is determined solely by the **origin** of the first defect. Across all `NODES * q1p * L_CHAIN` `(m, Y)` evaluations across all slices, the union of all origin events has probability at most `NODES * q1p * (D_SITES_tight + Q2*6*(C0+1)/(r-1) + D_PAIR_INVERSE_CHAIN + D_YGEN) <= NODES * q1p * CHK * D_BATCH = g_def` (since `CHK * CH / L_CHAIN = 4.0019 > 1`).
   - For **local expected-work (`DEFV`/`DEFK2`/`DEFL`/`DEFJ`) and defect-induced fixups in `E_FIX`**: in a `(c' mod 2^15, m)` class in round `k` (`2^33` chains, `2^33 * L_CHAIN` points `Y`, `36 * 2^33 * L_CHAIN` leaves), each batch-kernel defect at a single `Y'` poisons at most `1` chunk (`<= 36*CH` leaves, `<= FIX_BATCH` fixups), contributing `(36*CH) * (2^33 * L_CHAIN) * (tight batch-kernel defect rate per Y')` expected corrupted leaves, while a `yround` origin defect on one of the `2^33` chains (probability `<= D_YGEN`) poisons at most `256` chains = `256 * L_CHAIN` chunks (`<= 256 * L_CHAIN * 36*CH` leaves and `<= 256 * L_CHAIN * FIX_BATCH` fixups). Dividing by the class leaf count `36 * 2^33 * L_CHAIN`, the exact effective per-leaf chunk-defect rate is at most:
     $$D_{\text{eff}} := \frac{\text{CH}}{L_{\text{CHAIN}}}\left(D_{\text{SITES,tight}} + Q_2 \frac{6(C_0 + 1)}{r - 1} + D_{\text{PAIR\_INVERSE\_CHAIN}}\right) + 256\cdot \text{CH}\cdot D_{\text{YGEN}}.$$
     Compare `D_eff` to `D_BATCH`: the extra `255 * CH * D_YGEN < 2^-203.9` is smaller than the unused fiber slack `(CH / L_CHAIN) * D_SITES_slack > 2^-126.6` by more than **`2^77`-fold** (`math_checks.py` verifies `D_eff < D_BATCH` in exact rationals)! Likewise, for defect-induced fixups per virtual node, `(L_CHAIN / CH) * D_eff * FIX_BATCH < CHK * D_BATCH * FIX_BATCH` directly from `D_eff < D_BATCH` and `L_CHAIN / CH = 0.4998 < 2 = CHK`.

3. **Expected fixups `E_FIX`, `EF_Q`, and slice-averaged meter tail `d_f` (`certificate.py:433-436, 610`):**
   Each `SD` (`leaf.s:1-5`) executes `stadd x4, [\t]` with `x4 = C0 = 2^32 + 977`, and `ychunk` (`ytransport.s:154, 178`) adds `x0 >> 32` and `x5 >> 32` into the 128-bit cumulative meter `(meter_lo, meter_hi)` (`DELTA_F = 2^100`, stop threshold **`DELTA_F - 2*FIX_BATCH`**). Because `FIX_BATCH * C0 < 2 * FIX_BATCH * 2^32` (checked in `certificate.py:c_meter_guard`), even a chunk triggering every one of its `FIX_BATCH` `SD` sites increments the meter by `< 2 * FIX_BATCH`, so the stop threshold `DELTA_F - 2*FIX_BATCH` guarantees the meter never exceeds `DELTA_F`.
   Given `(X in G_X, I_alpha = 1)` for a target pair `alpha = {L_1, L_2}` (`B_in = {(c_1, k_1), (c_2, k_2)}`), let `Z_s` denote the total number of `SD` triggers across all `q1p` rounds at slice `s` of class `(c_1 mod 2^15, m_1)` on the event `G_def^c` (no batch defect anywhere in the run; the complement event is bounded by `CHK * D_BATCH` in `d_f` and by `g_def` in `glob`). Decompose `Z_s = Z_s^{(in)} + Z_s^{(out)}`, where `Z_s^{(in)}` counts `SD` sites on points `Y` belonging to `alpha`'s two chains `(c_1, k_1), (c_2, k_2)` and `Z_s^{(out)}` counts `SD` sites on points `Y'` from all remaining chains:
   - **`Z_s^{(in)}`:** `alpha`'s two chains contain at most `2 * L_CHAIN = 4,192,320 < CH` points `Y` total across all rounds, hence at most `54 * 2 * L_CHAIN < FIX_BATCH` `SD` sites of their own (contributing `< FIX_BATCH * C0 / 2^32 < 2 * FIX_BATCH` to the meter; together with `ychunk`'s `2 * FIX_BATCH` stop guard, `< 4 * FIX_BATCH << 34 * FIX_BATCH`).
   - **`Z_s^{(out)}` (no independence of `P1X` triggers from `alpha` assumed!):** Do **not** assert that `Z_s^{(out)}` is independent of `(I_alpha, s_1)`; instead bound `E[Z_s^{(out)} | I_alpha = 1]` directly by linearity of expectation over every site of every non-`alpha` point `Y'` in the `2^33` chains of class `c_1 mod 2^15` (summed over all `s in [0, 2^33)`):
     - At any **`rho`-blinded site** (`P1X` `SHX`/`FDX`, `PAIR7C` `SHX`/2nd `FDX`) of a non-`alpha` point `Y'`: even if `Y'` shares a chunk with points of `alpha`'s chains (so `prod_{j < t} P_j` depends on `alpha`), **condition on ALL `Y` values in the entire chunk (and on `I_alpha = 1`, `X`, and `s`)**. Because the chunk's `rho` is drawn freshly from `[1, r)` independently of `(I_alpha, X, all Y)`, injectivity of `rho -> rho * u mod p` and `rho -> rho^{-1} * u mod p` (`u != 0` on `G_def^c`) gives `P(SD triggers at site | I_alpha = 1, X, all Y) <= bad * 1 / (r - 1) <= bad * 36 / (r - 1)` **pointwise**!
     - At any **unblinded site** (`BLK`, `PAIR7C` 1st `FDX`, `C1BSPLIT_BDAY` `FS`/`SHX`, `ROWSG` `RW`) of a non-`alpha` point `Y'`: the trigger indicator depends **only** on `Y'` itself (and `X`). Because `Y'` belongs to a chain outside `B_in`, `Y'` is independent of `I_alpha` and unconditionally uniform on `G`, so its own-`Y'` bad-residue majorant gives `P(SD triggers at site | I_alpha = 1, X) <= bad * mult / (r - 1)`.
   - Substituting those pointwise site majorants per slice `s` (for blinded sites: conditional on `(I_alpha = 1, X, all Y)` — which already fixes `s(Y_1) = s` — using fresh chunk `rho`; for unblinded sites: using own-`Y'` independence from `B_in` and hence from `(I_alpha, s(Y_1))`), for every fixed `s in [0, 2^33)` we obtain `E[Z_s^{(out)} * 1_{G_def^c} | I_alpha = 1, X, s(Y_1) = s] <= M_s`, where the slice majorants `M_s` satisfy `sum_{s=0}^{2^33 - 1} M_s <= 2^33 * q1p * (sum_{FIXUPS} n*bad*mult/(r - 1) + 2*Q2*D_WLT) < 2^33 * q1p * E_FIX` (because each non-`alpha` point `Y'` lands in at most one slice `s`).
   - Since `P(s(Y_1) = s | I_alpha = 1, X) <= 6 * 2^223 * RHO / r = SLF / 2^33` (`SLF = 6 * RHO * 2^256 / r`), averaging Markov's inequality over `s in [0, 2^33)` yields:
     $$P(\text{meter}_{s(Y_1)} > \Delta_F - 2\,\text{FIX\_BATCH} \text{ and } G_{\text{def}}^c \mid I_\alpha = 1, X) \le \sum_{s=0}^{2^{33}-1} P(s(Y_1) = s \mid I_\alpha = 1, X) \frac{M_s \cdot (C_0 / 2^{32})}{\Delta_F - 34\,\text{FIX\_BATCH}} \le \text{SLF}\cdot q_{1p}\cdot \text{EF\_Q},$$
     where `EF_Q = E_FIX * C0 / (2^32 * (DELTA_F - 34 * FIX_BATCH))`, and adding `SLF * q1p * CHK * D_BATCH` gives `d_f = SLF * q1p * (EF_Q + CHK * D_BATCH) <= 2^-50.8487`.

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

In `kernels/leaf.s:EM`/`EM_NL` and `LJ0C`/`SLH`/`SLV` (lines 814-861), after selecting the minimal orbit representative `v_min` (unique outside `3*D_WJ`, Section 3.1 below) with partner `u_min = BETA_P * v_min mod p`, the emitted 171-bit label depends on four truncated coordinates (using the exact Lemma K error widths of Section 4.1 below: `WH = 315`, `WL = 353`):
1. `H_hat(v_min) >> MH_A` (`k = 64`, `c_ = MH_A = 26`, 38 bits `q[63:26]`, vertical, error width `<= WH - 1 = 314`),
2. `H_hat(u_min) >> MH_B` (`k = 64`, `c_ = MH_B = 19`, 45 bits `p[63:19]`, horizontal, error width `<= WH - 1 = 314`),
3. `L_hat(v_min) >> ML_V` (`k = 128`, `c_ = ML_V = 20`, 44 bits `d1`, vertical, error width `<= WL - 1 = 352`),
4. `L_hat(u_min) >> ML_U` (`k = 128`, `c_ = ML_U = 20`, 44 bits `d2`, horizontal, error width `<= WL - 1 = 352`).

Under the exact Lemma K sign convention (`q(x) - q_hat(x) in [e_lo, e_hi]` modulo `2^64`, i.e., `q_hat(x) = q(x) - e` with `e in [e_lo, e_hi]` of width `e_hi - e_lo <= w`), since `2^c_` divides `2^64` (so any mod-`2^64` wrap of `L_hat` coincides with a multiple of `2^c_`), two distinct evaluations of `x` can fall on opposite sides of a bin boundary `B_j = j * 2^c_` (`0 <= j <= M := 2^(k - c_)`, i.e., `N_ := M + 1` boundaries) only if `q(x) - e_hi < B_j <= q(x) - e_lo`, i.e., `B_j + e_lo <= q(x) < B_j + e_hi`. For integer `x`, this is equivalent to `ceil((B_j + e_lo)*p / 2^k) <= x < ceil((B_j + e_hi)*p / 2^k)`. By `ceil(a + b) - ceil(a) <= ceil(b)`, the interval length satisfies `l_j <= ceil((e_hi - e_lo)*p / 2^k) <= ceil(w*p / 2^k) <= w * ceil(p / 2^k) =: l`, so every bad `x` at boundary `j` lies in `[t_j, t_j + l)`, where:
- `t_0 = 0` (clamped at `0` since `e_lo < 0 < e_hi`),
- `t_j = ceil((j * 2^c_ + e_lo) * p / 2^k)` for `1 <= j <= M`.

Set **`P_ := p >> (k - c_) = floor(p / M)`**. In all four calls (`c_ >= 19`, `|e_lo| <= 178 < 2^c_`, `M >= 2^38`), we have `0 < t_1 < ... < t_M <= p`, `t_M > 2p/3`, and for every `1 <= j <= M - 1`:
$$t_{j+1} - t_j = \left\lceil \frac{((j+1)2^{c_-} + e_{\rm lo})p}{2^k} \right\rceil - \left\lceil \frac{(j 2^{c_-} + e_{\rm lo})p}{2^k} \right\rceil \ge \left\lfloor \frac{p}{M} \right\rfloor = P_-,$$
using `ceil(x + y) - ceil(x) >= floor(y)`. Thus the `M - 1` intervals `[t_j, t_j + P_)` (`1 <= j <= M - 1`) are **pairwise disjoint subsets of `[0, p]`**, so `(M - 1) * P_ <= p`.

**Step A (Lipschitz Riemann-sum bound on `sum_{j=0}^M f(t_j)`):**
For any `L`-Lipschitz function `f` on `[0, p]` (`f = g` with `L = 3`, or `f = h` with `L = 3/2`) and each `1 <= j <= M - 1`, `f(t_j) - f(x) <= L*(x - t_j)` on `[t_j, t_j + P_]`. Integrating over `[t_j, t_j + P_]` gives:
$$P_- f(t_j) - \int_{t_j}^{t_j + P_-} f(x)\,dx \le \int_0^{P_-} L u\,du = \frac{L}{2} P_-^2 \implies f(t_j) \le \frac{1}{P_-} \int_{t_j}^{t_j + P_-} f(x)\,dx + \frac{L}{2} P_-.$$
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

These two expressions are verbatim `certificate.py:lemma_r(k, c_, w, vertical)`. Finally, a uniform point `P in G \ {O}` has `(r - 1)/6` equally likely `mu_6`-orbits, each with a unique minimal `x`-coordinate `v_min in R_M`, and each `v in R_M` accounts for `3 * m(v)` points in `G \ {O}`, where `m(v) = 1 + chi(v^3 + 7) in {0, 2}` identically on `F_p` (since `(-7)^((p-1)/3) != 1 mod p`, `x^3 + 7` has zero roots in `F_p`). Section 5.1 proves that each of the four Lemma R boundary strips is a single cyclic interval in `M*v mod p` or `M*BETA_P*v mod p`, so expanding `1_{R_M} * 1_{I}` in Fourier and applying Schmidt's mixed character-sum bound cuts the naive `m(v) <= 2` factor of `6/(r - 1)` in half to `3/(r - 1)` plus `D_LAB_HW_ERR < 2^-97`:
$$D_{\text{LAB\_SYM}} = \frac{3}{r - 1}\sum_{i=1}^4 b_i + D_{\text{LAB\_HW\_ERR}} \le 2^{-9.6127}.$$

---

## 3. Exact Derivation of `NWIN` (`D_WJ`) and 4-Strip Canonical 131-Bit Bucket Density (`KB_C131`)

### 3.1 Term-by-Term Derivation of `NWIN` (`certificate.py:371-376`)

For `v in [1, p)`, `u = BETA_P * v mod p`, `w = BETA_P^2 * v mod p`, let `H(x) := floor(2^64 * x / p)` and `m = 2^64`. In `kernels/leaf.s:LJ0C`/`SLH`/`SLV` (lines 886-914), the Lemma K approximations `h_0 = H_hat(v)` and `h_1 = H_hat(u)` satisfy (Section 4.1, exact minus approx convention):
$$H(v) - h_0 \equiv e_0 \pmod{m}, \quad H(u) - h_1 \equiv e_1 \pmod{m}, \quad e_0, e_1 \in [\text{ELO}, \text{EHI}] = [-110, 106],$$
i.e., `h_0 == H(v) - e_0 (mod m)` and `h_1 == H(u) - e_1 (mod m)`, and `h_2 = ~(h_0 + h_1) = m - 1 - ((h_0 + h_1) mod m)`. Because `m*x/p - 1 < H(x) <= m*x/p` and `v + u + w in {p, 2p}`, `H(v) + H(u) + H(w)` equals `m - delta_0` (when `v + u < p`) or `2m - delta_0` (when `v + u > p`) with `delta_0 in {1, 2}` (since `p` is prime, `m*x/p` is never an integer, so the sum of three fractional parts lies strictly in `(0, 3)` -> `delta_0 in {1, 2}`). The 3-way minimum selector in `LJ0C`/`SLH`/`SLV` can wrap or disagree with the true ordering of `{v, u, w}` only on the union of five boundary events:

1. **Wrap of `h_0` or `h_1` across `0 / m` (`2*(EHI - ELO) = 432`):** `h_0 = (H(v) - e_0) mod m` wraps only if `H(v) < EHI` (when `e_0 > 0`) or `H(v) >= m + ELO` (when `e_0 < 0`), giving `EHI - ELO = 216` values of `H(v)`; identically `216` values of `H(u)`.
2. **Wrap of `h_0 + h_1` across `m` (`(1 - 2*ELO) + (3 + 2*EHI) = 221 + 215 = 436`):**
   - If `v + u < p`, `H(v) + H(u) = m - delta_0 - H(w) <= m - 1 - H(w)`. Then `h_0 + h_1 = H(v) + H(u) - (e_0 + e_1) >= m` requires `H(w) <= -e_0 - e_1 - 1 <= -2*ELO - 1`, covered by `[0, 1 - 2*ELO)` (`1 - 2*ELO = 221` values of `H(w)`).
   - If `v + u > p`, `H(v) + H(u) = 2m - delta_0 - H(w) >= 2m - 2 - H(w)`. Then `h_0 + h_1 < m` requires `H(w) > m - 2 - (e_0 + e_1) >= m - 2 - 2*EHI`, covered by `[m - (3 + 2*EHI), m)` (`3 + 2*EHI = 215` values of `H(w)`).
3. **Order flip between `h_0` and `h_1` (`2*(EHI + 1 - ELO) = 434`):** outside wraps, `h_0` and `h_1` can flip order only if `|H(u) - H(v)| <= EHI - ELO`. Since `floor(a) - floor(b) = floor(a - b) + delta_1` with `delta_1 in {0, 1}`, `H(u) - H(v) == H((BETA_P - 1)*v mod p) + delta_1 (mod m)`, so `H((BETA_P - 1)*v mod p)` must lie in `[0, EHI - ELO + 1)` or `[m - (EHI - ELO + 1), m)`, giving `2*(EHI + 1 - ELO) = 434` values.
4. **Order flips between `h_0` and `h_2`, or `h_1` and `h_2` (`2*(3*EHI + 3 - 3*ELO) = 1,302`):** outside wraps, comparing `h_0` to `h_2 = m - 1 - ((h_0 + h_1) mod m)` compares `2*h_0 + h_1 = 2*H(v) + H(u) - (2*e_0 + e_1)` against `m - 1` (if `v + u < p`) or `2m - 1` (if `v + u > p`), while `v < w` iff `2v + u < p` (or `< 2p`). Writing `2*m*v/p + m*u/p = 2*H(v) + H(u) + (2*f_v + f_u)` with `f_v, f_u in (0, 1)` gives the exact floor-carry relation modulo `m`:
   $$2H(v) + H(u) \equiv H((2 + \beta)v \bmod p) - \delta \pmod{m}, \qquad \delta \in \{0, 1, 2\}$$
   (negative sign: e.g., `v = p - 1` gives `delta = 2`). Since `2*e_0 + e_1 in [3*ELO, 3*EHI] = [-330, 318]`:
   - if `v < w` (`2v + u < p` or `< 2p`) yet `h_0 >= h_2`, then `2*H(v) + H(u) >= (m or 2m) - 1 + 3*ELO`, so `H((2 + BETA_P)*v mod p) = (2*H(v) + H(u) + delta) mod m` lies in `[m + 3*ELO - 1, m)` (width `1 - 3*ELO = 331`);
   - if `v > w` (`2v + u > p` or `> 2p`) yet `h_0 <= h_2`, then `2*H(v) + H(u) <= (m or 2m) - 1 + 3*EHI`, so `H((2 + BETA_P)*v mod p)` lies in `[0, 3*EHI + 2)` (width `3*EHI + 2 = 320`, using `delta <= 2`).
   Together these bands have cardinality `(1 - 3*ELO) + (3*EHI + 2) = 3*EHI + 3 - 3*ELO = 651`. Symmetrically, `h_1` vs `h_2` restricts `H((1 + 2*BETA_P)*v mod p)` to the same width `651` (bands `[0, 320)` and `[m - 331, m)`), totaling `2*(3*EHI + 3 - 3*ELO) = 1,302`.

All six multipliers `1, BETA_P, BETA_P^2, BETA_P - 1, 2 + BETA_P, 1 + 2*BETA_P` are nonzero mod `p`, hence bijections on `F_p`, and each single value of `H(c*v mod p)` has at most `ceil(p / 2^64) <= 2^192` preimages `v in [1, p)`. Summing the five terms gives verbatim `certificate.py:372`:
$$\text{NWIN} = 2(\text{EHI} - \text{ELO}) + (1 - 2\,\text{ELO}) + (3 + 2\,\text{EHI}) + 2(\text{EHI} + 1 - \text{ELO}) + 2(3\,\text{EHI} + 3 - 3\,\text{ELO}) = 432 + 221 + 215 + 434 + 1302 = 2,604,$$
and `D_WJ = TWB * NWIN * 2^192 <= 2^-51.6534` (with `3*D_WJ` in `P1_GOOD` unioning over all three orbit rotations).

### 3.2 Four-Strip Canonical 131-Bit Bucket Density (`KB_C131 <= 0.376 * KB_BUCKET` and Coarse Same-`u` Bound `c9_kb_131`)

Fixing a 131-bit `HH_INLINE` bucket (`D1 = 44` bits `L_hat(v_min)[63:20]`, `D2 = 44` bits `L_hat(u_min)[63:20]`, and `HB = 43` bits `~p[61:19] = ~H_hat(u_min)[61:19]` via `bic \s, x4, \p, lsr #14` with `x4 = 0x3000_ffff_ffff_ffe0`) leaves the top two bits `p[63:62] in {0, 1, 2, 3}` unfixed. Thus `j = H(u_min)` lies in the union of **four horizontal strips separated by `m/4 = 2^62`**, each of `B_HB = 2^19 + WH - 1 = 524,602` consecutive integers:
$$S_k = [j_0 + k m/4, j_0 + k m/4 + B_{\text{HB}}), \qquad k \in \{0, 1, 2, 3\}, \quad j_0 \in [0, m/4).$$

Outside the wrap strips of width `WRAPT_C = 221`, `(i, j) = (H(v_min), H(u_min))` satisfies `|A'(j) U B'(j)| <= h_int(j) + 3d + 2` (`d = PAD_C = 331`, `h_int(j) = m * h_norm(j/m)`). Setting `H_4(t) := sum_{k=0}^3 h_norm(t + k/4)` on `[0, 1/4]`, `H_4` is piecewise linear with breakpoints `{0, 1/12, 1/6, 1/4}`:
$$H_4(0) = 1, \qquad H_4\!\left(\tfrac{1}{12}\right) = \tfrac{31}{24}, \qquad H_4\!\left(\tfrac{1}{6}\right) = \tfrac{35}{24}, \qquad H_4\!\left(\tfrac{1}{4}\right) = \tfrac{3}{2}.$$
Hence `H_4` is **monotonically increasing** on `[0, 1/4]` with `max H_4 = 3/2`, and `sum_{k=0}^3 h_int(j + k m/4) <= (3/2)*m`. Including per-`j` wrap strips (`4*(6*WRAPT_C + 8)` across 4 strips) and up to `4*WRAPT_C*m` boundary-wrap pairs gives:
$$P_{\text{int}} = B_{\text{HB}}\left(\tfrac{3}{2}m + 12d + 8 + 4(6\,\text{WRAPT\_C} + 8)\right), \quad P_{\text{bnd}} = 4\,\text{WRAPT\_C}\cdot m + B_{\text{HB}}\left(\tfrac{3}{2}m + 6 B_{\text{HB}} + 12d + 8 + 4(6\,\text{WRAPT\_C} + 8)\right).$$
Applying the Lattice Lemma to each `(i, j)` pair gives `p_131^{direct} = (6/(r-1)) * max(P_int, P_bnd) * _PER_IJ_LAT`. Setting `_Q_SLABS_FOUR = ceil(3756 * 2^38 / 10000)` and `KB_C131 = (_Q_SLABS_FOUR / 2^38) * KB_BUCKET`, `certificate.py:c19c_c131` verifies in exact rationals that **`p_131^{direct} <= KB_C131 <= 0.376 * KB_BUCKET`** (`KB_BUCKET = KB(131)` spans all 4 strips, so `(3/2)/4 = 3/8 = 0.375` plus `0.0006` wrap padding).

**Coarse 131-bit same-`u` difference-set bound (`c9_kb_131`) and 7-shift sibling bound (`c_sib7_coarse`):**
For two leaves `L_1, L_2` from the same `Y`-index `u` to land in the same 131-bit `HH_INLINE` bucket — or in any fixed signed sibling offset `Delta_sib in {-3, ..., +3}` inside the same 129-bit `HH_OVF` bucket `~p[61:21]` — `H(u_1) - H(u_2) mod m` lies in **four** horizontal strips of width `2*B_HB + 1` (shifted by `Delta_sib * 2^19` mod `m/4`). Summing over `9` rotation pairs and `<= 4` curve preimages gives `(36/(r-1)) * 2^64 * 4 * (2*B_HB + 1) * _PER_STRIP_131 <= 48 * KB_BUCKET < 96 * KB_BUCKET` (`certificate.py:c9_kb_131`), validating `PAIR_SAMEX` (`Delta_sib = 0`) and the union over all `2*_OVF_GROUPS - 1 = 7` signed shifts: `7 * 48 = 336 <= 4 * 96 = 384 = _OVF_GROUPS * 96` (`c_sib7_coarse`).

---

## 4. Exact Derivations of Lemma K (`_half`, `_kt`, `_table3`), `keys`, and `OVF_CHAIN_VISITS`

### 4.1 Lemma K (`_half`, `_kt`, `_table3`) and `BT1` Word-4 `E0R = [0, 1 + 2^-18]`

Let `y = y_0 + y_1 2^64 + y_2 2^128 + y_3 2^192 in [0, 2^256)` approximate `2^256 * frac(z)` with `2^256 * frac(z) - y == e (mod 2^256)`, `e in [e_lo, e_hi]`. In `BLK3F` (`leaf.s:373-389`), `BT1` (`FAM = 31`, built by `tbldf_bt1` at `10 + 42*n` insns) stores `word 4 = floor(((d[63:13] << 13) * C0) / 2^64)` alongside words `0..3` = `frac_e`, loaded into `x16` by the final `ld64b x12, [x10]` and consumed directly by `ROWSG` (`adds \a, \a, x16`, deleting `umulh x10, \d, x4` for `-12` insns/Y). Writing `d = d_hi + d_lo` (`d_hi = d[63:13] << 13`, `0 <= d_lo < 2^13`), since `2^256/p = 1 + C0/p`, the single-floor approximation error modulo `2^256` for **every** `z in [0, 2^256)` (canonical or noncanonical) is identically:
$$2^{256}\frac{z}{p} - \left(z + \left\lfloor\frac{d_{\text{hi}} C_0}{2^{64}}\right\rfloor\right) \equiv \left\{\frac{d_{\text{hi}} C_0}{2^{64}}\right\} + \frac{d_{\text{lo}} C_0}{2^{64}} + \frac{d C_0^2}{2^{64} p} + \frac{(a + q 2^{64} + c 2^{128}) C_0}{p} \in \left[0,\; 1 + \frac{1}{2^{18}}\right) =: \text{E0R}\pmod{2^{256}},$$
since `d_lo * C0 / 2^64 < 2^13 * (2^32 + 977) / 2^64 < 2^-18.999` and the remaining terms are `< 2^-31.9` (`FIX_RW = C0 * 2^192` remains exact on `adds \a, \a, x16`). Together with `E1R = [-3/2, 3/2 + 2^-180]` for 3-window `BT` `y1`, `E0R = [0, 1 + 2^-18]` yields **bit-identical** `ERRH`, `ERRL`, `WH = 315`, `WL = 353`, and `NWIN = 2,604`! For an integer multiplier `M = m_0 + m_1 2^64 + t 2^128 in [lo, hi]` (`m_0, m_1 in [0, 2^64)`, signed `t in [t_0, t_1]` when `ti = 1`, `t = 0` when `ti = 0`), `QG` computes:
- `H_QG = floor(m_0 y_2 / 2^64) + m_0 y_3 + floor(m_1 y_1 / 2^64) + m_1 y_2 + t y_1 (mod 2^64)`,
- `L_QG = floor(m_0 y_1 / 2^64) + m_0 y_2 + floor(m_1 y_0 / 2^64) + m_1 y_1 + t y_0 (mod 2^64)`.

Subtracting from the exact real values `R_H = M*(y + e)/2^192` and `R_L = M*(y + e)/2^128` modulo `2^64`:
- **`L` error of one half-product:** `R_L - L_QG == m_0 y_0 / 2^128 + frac(m_0 y_1 / 2^64) + frac(m_1 y_0 / 2^64) + M*e/2^128 (mod 2^64)`. The three truncation terms each lie in `[0, 1)`, so their sum lies in `[0, 3)`, and `M*e/2^128 in [min(s), max(s)]`. Hence `floor(R_L) - L_QG in [floor(min(s)), 2 + ceil(max(s))]` (since `floor(3 - eps + x) <= 2 + ceil(x)` for every real `x`).
- **`H` error of one half-product:** `R_H - H_QG == m_0(y_0/2^192 + y_1/2^128) + frac(m_0 y_2/2^64) + m_1 y_0/2^128 + frac(m_1 y_1/2^64) + t y_0/2^64 + M*e/2^192 (mod 2^64)`. The first four nonnegative terms sum strictly below `4`, `t y_0/2^64 in [min(t_0, 0), max(t_1, 0))` (0 if `ti = 0`), and `|M*e|/2^192 < 2^-58 < 1`. Thus `floor(R_H) - H_QG in [min(t_0, 0) - 1, max(t_1 - 1, 0) + 5 + ti]`. This gives `_half(lo, hi, ti, e)` verbatim (`certificate.py:328-331`).
- **Combining two half-products (`_kt`, `certificate.py:333-339`):** For `A = P1 + P2`, `floor(R_1 + R_2) = floor(R_1) + floor(R_2) + carry` with `carry in {0, 1}`, so `floor(R_A) - (QG_1 + QG_2)` adds **`(0, 1)`** to `isum(p1, p2)` for both `H` and `L` (verified on the `diff_L = 14` boundary vector in `math_checks.py`). Symmetrically, for `B = P3 - P1`, `floor(R_3 - R_1) = floor(R_3) - floor(R_1) - borrow` with `borrow in {0, 1}`, adding **`(-1, 0)`** to `(p3_lo - p1_hi, p3_hi - p1_lo)` for both `H` and `L`.
- **Combining `E`, `-F`, `G` and rotations (`_table3`, `certificate.py:341-350`):**
  - `KEC` (`secp_fe.s:336-350`, `NEGT`) satisfies `R_KEC - approx_KEC in (-1, 0]`, so adding `KEC` to `E` shifts `floor(R) - approx` by `(-1, 0)`.
  - `KFC` (`t128(x_X) = floor(2^128 * x_X / p)`) satisfies `R_KFC - approx_KFC in (0, 1)` strictly (because `x_X != 0` and `p` is prime, `2^128 * x_X / p` is never an integer). Thus negating `F + KFC` yields `R_{-(F+KFC)} - (-(approx_F + approx_KFC)) in (-f_hi - 2, -f_lo)` strictly, whose floor lies in `[-f_hi - 2, -f_lo - 1]`.
  - Third rotation `rot(a, b)`: since `R_0 + R_1 + R_2 == 0 (mod 2^64)`, `floor(R_2) = -floor(R_0) - floor(R_1) - carry` with `carry in {0, 1, 2}`, shifting `-(err_0 + err_1)` by `(-2, 0)`.
  - Sum of three rotations `W = alpha + beta' + gamma`: adding three floors introduces `carry in {0, 1, 2}` (`(0, 2)`).
  - Final `nr` (`-(w_0 + w_1) - 1` via `mvn` in `LJ0C`): `-(err_0 + err_1)` plus `-1` to `+1` (`(-1, 1)`).

### 4.2 Exact CFG Instruction Count of `keys` (`KEY_INC = 761/6`, `PJ_MEAN = 83/108`, total `1183/9`)

Tracing every instruction of `kernels/leaf.s:keys` (lines 806-1190) on one 6-incidence (`1 Y`, `36`-leaf) loop iteration, outside the exceptional wrap event `2*D_WJ + 1/(r - 1)` and cold `CASP` hits (charged separately as `H_HIT_DELTA = 7` using hoisted `x1 = H_OVF_CUR`, `x21 = H_OVF_BUF_END`):
- **Loop header and `KEL` (once per 6 incidences):** `keys` borrows `sp = Y_VIEW` (saving `(sp, x30)` at `[0x2200_0700_0008]`, identically to `bwd`, which also deletes `str x29` in `fwd`, eliminates `2 ldp`s in `bwd:BHE`/`BWDPK10`, and deletes `KPH1`/`MHB1` in `keys`!): `ldr x3, [sp, #360]` (1) + `KEL` (`ldp x14,x15,[sp,#256]; ldp x16,x17,[sp,#448]; add sp,sp,#512`, 3) = **`4`** instructions per 6 incidences.
- **Fixed per-incidence `KPH` load & add body (`leaf.s:1023-1039`):** for all 6 `KPH` incidences (`k = 0..5`), the `576`-byte `EB` entry places `G_-` at `+512..543` and a static copy of `KFC` at `+544..575`, so every `KPH` loads `G_-` + `KFC` in one `ld64b`: `ld64b` (1) + `add; ld64b` (2) + `KAD` (4) + `KEC` (4) + `add; ld64b` (2) + `add; ld64b` (2) + `KAD` (4) + `KEC` (4) = `23` instructions, totaling `6 * 23 = 138` instructions per 6 incidences (down `2` from `140` after deleting `KPH1`/`MHB1`).
- **Two `NETS` blocks per incidence (`leaf.s:864-889`, hoisting `T3`'s two `add`s into `NETS` so `NETS = 24`, `T3` adds = `0`):** `6 * 2 * 24 = 288` instructions per 6 incidences (`48`/inc; hoisting shrinks `NETK` static code size so every `cbhs`/`cbhi` stays `<= 234 <= 255` insns!).
- **Six minimum selectors (`LJ0C`/`SLH`/`SLV`, `leaf.s:829-852`) and six hot `STP + EM_NL` bodies (`leaf.s:806-828`):**
  - Each hot emission (`STP` into 48-B `H_LATCH` + `EM_NL`) takes **`5`** instructions/leaf (`1` `stp` to `[x20 + 0/16/32]` + `bic` bucket `~p[61:19]` + `casp` + `cbnz[nt]` + `stp [s,#16]`) = **`30`** instructions/incidence (`180` per 6 incidences).
  - Excluding those 5 emission instructions, `LJ0C` (coord 0 minimal) executes **`4`** selector instructions (`add, mvn, cbhs[nt], cbhi[nt]`), `SLH` (coord 1 minimal, using `H_D2_INV` at `[x20,#24]`) executes **`5`** (`add, mvn, cbhs[t], add, cbhi[nt]`), and `SLV` (coord 2 minimal, using `H_D1_INV` at `[x20,#32]`) executes **`5`** on both `v < u` (`add, mvn, cbhs[nt], cbhi[t], add`) and `v >= u` (`add, mvn, cbhs[t], add, cbhi[t]`). By `mu_3`-orbit symmetry of a uniform nonzero leaf, each coordinate is minimal with probability `1/3`, giving exact expectation `(4 + 5 + 5)/3 = 14/3` selector instructions/leaf = **`28`** instructions/incidence (`168` per 6 incidences; combined `leaves = 348` per 6 incidences).
- **Loop advance and exit branches per 6 incidences:** six `add x30, x30, #576` + one `tbz x30, #37, 1b` = `7` instructions; positive-half exit `b re_p` runs only on `T3` fallthrough (probability `1/3` per incidence, `6 * 1/3 = 2`, since `SLH e_p0..5` inline `MHP0..5`); negative-half exit `b re_m` runs only on `T3` fallthrough for `k = 0..4` (probability `1/3` each, `5 * 1/3 = 5/3`, since `SLH e_m0..4` inline `PHP1..5` with zero extra `b`s on every path!) and `0` on `k = 5` (`KZ` inlines `add; tbz`).

Summing all parts per 6 incidences gives `4 + 138 + 288 + 348 + 7 + 2 + 5/3 = 2366/3`, i.e., exact expectation:
$$\frac{2366}{18} = \frac{1183}{9}\text{ insns/incidence}.$$
In `certificate.py`, `KEY_INC = 761/6` (`EMIT_INC = 30` sits in Row 16 `WGR`, while `KEY_INC - EMIT_INC = 581/6` sits in Row 13 `WGL`) and `PJ_MEAN = 83/108 + JPATH*(2*D_WJ + 1/(r - 1))` adds `6*(83/108) = 83/18` per incidence in Row 15 `WGJ`, so the total charged across `WGL + WGR + WGJ` is:
$$\text{KEY\_INC} + 6\cdot\text{PJ\_MEAN} = \frac{761}{6} + \frac{83}{18} + 6\cdot\text{JPATH}\cdot\left(2 D_{\text{WJ}} + \frac{1}{r - 1}\right) = \frac{1183}{9} + 6\cdot\text{JPATH}\cdot\left(2 D_{\text{WJ}} + \frac{1}{r - 1}\right),$$
matching the exact CFG expectation with zero deficit (`math_checks.py` verifies `KEY_INC + 6*(83/108) == 1183/9`). `KEY_FIX = 25` covers the 15-instruction prologue (`leaf.s`, saving `(sp, x30)` and setting `sp = x0`, bit-0 tag `orr x2, x2, #1`, hoisting `x1 = H_OVF_CUR`, `x21 = H_OVF_BUF_END`), 9-instruction epilogue (clearing bit 0 and restoring `(sp, x30)` after `dsb sy`), and `+1` `b 2f` inside `KZ` on the final `Y` of a chunk. Additionally, `fwd` and `bwd` are 8x-unrolled (`FWD_INC = 2585/48`, `BWD_INC = 31955/48`), verified in `experiment.py`/`bank_checks.py` on `n = 0..9`.

### 4.3 Exact `HH_OVF` Chain-Visit Bound (`OVF_CHAIN_VISITS`), Slice-Isolated `PHIN_OVF`, and Row-17 Conditional Stopping

In `kernels/route.s:ovf_scan`, overflowing leaves from `R2_OVERFLOW` chain into `HH_OVF[~p[61:21]]` (`HB_OVF = 41`, `16 TiB/H`), grouping `_OVF_GROUPS = 2^(HB - HB_OVF) = 4` sibling 131-bit `HH_INLINE` buckets (`_SIBS = 3` distinct siblings). If bucket `B` receives `N_k` clean leaves in sibling `k in {0..3}`, `O_k = max(0, N_k - 1)` leaves overflow into `HH_OVF[B]`, so `ovf_chain` performs at most `C(O_B, 2) = sum_k C(O_k, 2) + sum_{k<l} O_k O_l` visits (`O_B = sum O_k`). Using `C(max(0, n-1), 2) <= C(n, 3)` and `max(0, n-1) <= C(n, 2)` and summing over all `2^129` `HH_OVF` buckets gives:
$$\sum_B \binom{O_B}{2} \le \underbrace{\sum_{\{a,b,c\}} \mathbf{1}[\text{bkt}(a)=\text{bkt}(b)=\text{bkt}(c)]}_{T_3} + \underbrace{\sum_{\{\{a,b\},\{c,d\}\}} \mathbf{1}[\text{bkt}(a)=\text{bkt}(b)\ne\text{bkt}(c)=\text{bkt}(d),\,\text{ovf}(a)=\text{ovf}(c)]}_{T_4}.$$

**Slice-isolated uniform conditional stopping bound `PHIN_OVF[g]`:**
For any `S_old` of `<= 3` earlier chains `(c_i, k_i)` in groups `< g` (`g >= 1`; `PHIN_OVF[0] = 2^256`), we bound `P(B_g | X, S_old)` uniformly over every realization of `S_old` on `X in G_X`:
1. **Producer & slice isolation:** Each `(c_i, k_i) in S_old` shares its 256-chain `yround` inversion only with 255 other rounds of the same producer cluster `c_i`; let `Y_aff` be these `<= 768` chains. Cluster `c` routes `Y`s exclusively to consumer slices `sigma = (s << 15) | (c mod 2^15)`. Set `S_slices := {c' : (c' mod 2^15) in {c_i mod 2^15}}` (`<= 3` slice classes) and restrict `Gamma(m_g)` (the `m_g` rounds processed before group `g`) to `Gamma^{(-S_slices)}(m_g)`:
   - At most `3 * (NODES // 32768) * NODES` pairs in `GOOD_NODE_PAIRS` touch `S_slices`, giving `_OVF_DC := Fr(3 * (NODES // 32768) * NODES, GOOD_NODE_PAIRS)`. Since `_OVF_DC * TFULL["mu"] < 1/2` (`c_phi_ovf_small`), `exp(-mu_g(1 - _OVF_DC)) <= (1 + 2 * _OVF_DC * TFULL["mu"]) * exp(-mu_g) = _OVF_MU_SCALE * exp(-mu_g)`, while `cs^{(-S_slices)} <= cs`.
   - Every `alpha = {L_1, L_2} in Gamma^{(-S_slices)}` has both producer clusters and consumer slices outside `S_slices`, so its coins, `yround` batches, buffers, chunks, and 128-bit meters are physically disjoint and independent of `S_old`, `Y_aff`, and all coins in `S_slices`.
2. **Adversarial absorption of `Y_aff`-touched consumer-node-rounds (`R_corrupt`):** `Y_aff` visits `<= 768 * L_CHAIN * M_G` consumer-node-rounds in `S_slices`, each capped at `B_CAP` `Y`s, yielding a pre-home attempted-record superset `R_corrupt` of size `<= _OVF_CORRUPT := 3 * 256 * L_CHAIN * M_G * B_CAP * LEAVES * MX < 2^71.75` determined exclusively by `(X, coins in S_slices)`.
3. **Two-level conditioning for untouched vs corrupt records:** First, conditional on `(X, S_old)` alone, earlier touched rounds affect untouched `(sigma, m, k)` only via its persistent fixup meter (which can only skip chunks), so all non-`R_corrupt` records are a subset of the unconditioned records of chains outside `Y_aff`, preserving the baseline `S_old`-unconditioned failure bounds. Second, further conditioning on `(X, S_old, coins in S_slices)` fixes `R_corrupt, H_corrupt` independently of chains outside `S_slices`, adding `<= LA * KB(D1 + D2) * _OVF_CORRUPT` to home exclusion and `<= 2 * _OVF_CORRUPT * (n0p + LA * LEAVES * Q2) * (1 + D_M) * KB_M / (REQ_CAP - 2*L_CHAIN - 600)` to the **combined two-endpoint request loss** (both target endpoints lie outside `S_slices`), then integrating over slice coins and adding gives `_OVF_R_EXTRA < 2^-9` (`c_phi_ovf_small`). Thus uniformly over every realization of `S_old` (`|S_old| <= 3`):
   $$\mathbb{P}(B_g \mid X, S_{\text{old}}) \le \min(1,\, \text{\_OVF\_MU\_SCALE}\cdot\text{PHI}[g] + \text{\_OVF\_R\_EXTRA}) \le \text{PHIN\_OVF}[g]/2^{256} =: \phi_{\text{ovf}}(g).$$

Because `phi_ovf(g)` is **uniform over every realization of `S_old`** (independent of which buckets `S_old` lands in!), it pulls cleanly outside the expectation over `S_old`. Because approximate labels can depend on fixed `X` and leaf type, let `p_{i,B} = P(bkt(L_i) = B | X)` denote each leaf's marginal bucket distribution (`max_B p_{i,B} <= K := KB_C131`, `sum_B p_{i,B}^2 <= PAIRM_L2` by Section 5.2). By Cauchy-Schwarz:
- **Row 17 distinct-batch pairs (`_WMAIN = _ps_ovf(MAIN_G)`):** For any distinct-batch pair `{a, b}` with max arrival group `g`:
  $$\mathbb{E}\big[\mathbf{1}[B_g]\,\mathbf{1}[\text{bkt}(a)=\text{bkt}(b)] \mid X\big] \le \phi_{\text{ovf}}(g)\sum_B p_{1,B} p_{2,B} \le \phi_{\text{ovf}}(g)\sqrt{\sum_B p_{1,B}^2 \sum_B p_{2,B}^2} \le \phi_{\text{ovf}}(g)\cdot\text{PAIRM\_L2}.$$
- **3-tuples `T_3`:**
  - **(3a) 3 distinct batches (`_WTRIPLES * KB_C131 * PAIRM_L2`):** In all three occupancy patterns (`2 old + 1 new`, `1 old + 2 new`, `0 old + 3 new`), pulling `phi_ovf(g)` out leaves `phi_ovf(g) * sum_B p_{1,B} p_{2,B} p_{3,B} <= phi_ovf(g) * K * sqrt((sum_B p_{1,B}^2)(sum_B p_{2,B}^2)) <= phi_ovf(g) * KB_C131 * PAIRM_L2`.
  - **(3b) `2+1` batches:** `<= sum(SAMEX) * SG_FULL * PAIR_SAMEX * PAIRM_MAX`; **(3c) all 3 in one batch:** `<= _N_BATCHES * C(CLUST_BATCH, 3) * PAIR_SAMEX`.
- **4-tuples `T_4` (`3` pairings `{{u_1,v_1},{u_2,v_2}}`):**
  - **(4a) 4 distinct batches (`3 * _SIBS * _WQUADS * KB_C131^2 * PAIRM_L2`):** In all five occupancy patterns (`3+1`, `2+2 same`, `2+2 split`, `1+3`, `0+4`), pulling `phi_ovf(g)` out leaves `phi_ovf(g) * sum_O sum_{B_1 != B_2 in O} p_{1,B_1} p_{2,B_1} p_{3,B_2} p_{4,B_2} <= phi_ovf(g) * _SIBS * K^2 * sum_{B_1} p_{1,B_1} p_{2,B_1} <= phi_ovf(g) * _SIBS * KB_C131^2 * PAIRM_L2`.
  - **(4b-i..iv) Repeated-batch 4-tuples (`_T4_SAME`):** Conservatively bounded using `PAIRM_MAX = KB_C131 + 1/r` and `c_sib7_coarse` (`_OVF_GROUPS * PAIR_SAMEX`).
- **Mixed WLT-defective + clean sibling visits and defective 169-bit inline partial hits (`DEFWLT`):** `DEFWLT` applies the same uniform `phi_ovf(g)` bound (`2 * _WMAIN = 2 * _ps_ovf(MAIN_G)`, since `phi_ovf(g)` is uniform over every realization of `S_old`, including whether an old leaf is WLT-defective and which bucket it hits) to distinct-batch defective pairs, keeps `SG_FULL * DWS * KB(131)` unweighted, applies the `F_(g-1)` tower bound `_ps(SG) * JPATH * D_WLT` to per-leaf defective canonicalization paths, multiplies `(OVF_CHAIN_VISIT + OVF_VER)` by `_OVF_GROUPS = 4`, and adds `+ 4 * OVF_INL_HIT` (`OVF_INL_HIT = 10`) inside both `KB_M` and `DWS * KB(131)`, while Row 19 charges `OVF_CHAIN_VISITS * OVF_VER + 4 * ELIST * OVF_INL_HIT`.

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
$$\left\lfloor \frac{2^k x}{p} \right\rfloor \bmod 2^{c_-} = \left\lfloor \frac{2^{c_-}(M x \bmod p)}{p} \right\rfloor.$$
Hence the boundary-strip condition `q(x) mod 2^c_ in [0, e_hi) U [2^c_ + e_lo, 2^c_)` is **identically equivalent** to `M x mod p` lying in **one single cyclic interval** `I_strip subset F_p`. Expanding `1_{R_M}(v, BETA_P v) * 1_{I_strip}(c v mod p)` in Fourier (`c = M` or `M * BETA_P`) gives:
$$\sum_{v \in R_M \cap S} 3(1 + \chi(v^3 + 7)) \le 3 b_i + 3\cdot (6 B_1^2)\cdot B_1 \cdot 4\sqrt{p}.$$
Summing over all 4 strips and dividing by `r - 1` yields `D_LAB_SYM = (3/(r-1)) * sum b_i + D_LAB_HW_ERR` (`D_LAB_HW_ERR < 2^-97.3`).

### 5.2 Exact L2 + Stepanov-Schmidt Bound `PAIRM_L2` (`<= 1.0185 * 2^-131`)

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
Adding `+ 2/r` (for `P_1 = O` or `P_2 = O`) gives **`PAIRM_L2 = _L2_TERM1 + _L2_TERM23 + _L2_BND + 2/r < 1.01847 * 2^-131`** (`certificate.py:c19c_l2`).
