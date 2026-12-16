# BLS12-381 G1 Plain ECDLP: 6-Class Y-Key + Quotient-Compatible Twisted Table (`2^126.222`, Gate-Free)

## 1. Claim & Parameters
- **Target:** Recover $x \in [1, r-1]$ from $Q = [x]G$ in BLS12-381 $G_1$ (`bls12-381-g1-ecdlp-plain`, no auxiliary powers).
- **Claimed Score:** `time_log2 = 126.222` (`63111 / 500`), gate-free (`p_gate = 1.0`, global work meter halts at $W_{\max} = 2^{126.222}$ units at `C = 2,000` scalar AArch64 instructions/unit).
- **Success Probability:** $\ge 0.3904 > 0.39$ under the standard random-mapping heuristic H1 ($\kappa = 1.01$, $p_0 = 0.3915$, minus $0.0005$ Markov headroom, $0.0005$ bad-start/DP-failure budget, $2^{-45}$ long-cycle bound, and $2^{-40}$ DP-table Chernoff overflow; exact floor `0.3915 - 0.0005 - 0.0005 - 2^-45 - 2^-40 > 0.3904`).
- **Peak Memory & Preprocessing:** Peak memory $\le 2^{69}$ bytes ($2^{68.0}$ bytes for $2^{63}$ 32-byte DP hash slots + $6 \cdot 2^{20} \cdot 256$ bytes for the twisted table); preprocessing $\le 2^{57.2}$ units ($2^{33.59}$ units for $R$ base scalar multiplications, $5R$ twists, and $2^{20}$ initial trail starts, included in $W_{\max}$); nonuniform advice `0` bytes.
- **Equivalence Quotient:** $\Gamma = \{\pm 1, \pm \lambda, \pm \lambda^2\}$, $|\Gamma| = 6$, $N = (r - 1)/6 = 2^{252.272127}$.

## 2. Quotient-Compatible Twisted Table & Y-Key Canonicalization
- **Twisted Table Relation:** Sample $R = 2^{20}$ independent base steps $T_0[h] = [a_h]G + [b_h]Q$ for $h \in [0, R)$. For each $(h, s, j) \in [0, R) \times \{0, 1\} \times \{0, 1, 2\}$, precompute $T_{h, s, j} = [(-1)^s \lambda^{-j}] T_0[h]$ (negating $y$ if $s=1$ and multiplying $x$ by $\beta^{(3-j)\bmod 3} \bmod p$).
- **Exact Quotient Compatibility:** For any point $W = (x, y)$, let $s = y \bmod 2$, $K(W) = y$ if $s = 0$ else $p - y$, and $j = \arg\min_{k \in \{0, 1, 2\}} (\beta^k x \bmod p)$, so $\operatorname{canon}(W) = [(-1)^s \lambda^j] W$. The production walk steps directly on the un-canonicalized point:
  $$W \mapsto W + T_{h, s, j} = [(-1)^s \lambda^{-j}]\bigl(\operatorname{canon}(W) + T_0[h]\bigr), \qquad h = K(W) \bmod R.$$
  Every $u \cdot W$ ($u \in \Gamma$) has the same $\operatorname{canon}(W)$ and $h$, so $W$ and $u \cdot W$ map to the **exact same $\Gamma$-orbit**. No per-step $(a, b)$ maintenance is needed; on a DP collision, only the two colliding trails are replayed from their saved starts $(a_0, b_0)$ to recover $(a, b)$ and solve for $x$.
- **Distinguished Points ($\theta = 2^{-65}$):** Fingerprint = low 192 bits of $K$ (limbs 0..2). Distinguished points satisfy $\text{limb}_1(K) = 0$ and $(\text{limb}_2(K) \bmod 2) = 0$ ($\theta = 2^{-65}$). Expected DPs = $S_{\text{ops}} \cdot 2^{-65} = 2^{61.1457}$, stored in a $2^{63}$-slot open-addressed hash table (load factor $0.276 < 0.28$, Chernoff overflow $< 2^{-40}$). Any non-DP has $\text{limb}_1(K) \ne 0$, so $\text{limb}_1(\text{cp}) = 0$ is an exact invalid-stateless escape sentinel.
- **Fixed-Point Twist Index $j \in \{0, 1, 2\}$:** 128-bit dot product $L_k = \lfloor (\sum_{i=0}^5 x_i c_{k,i} \bmod 2^{128}) / 2^{64} \rfloor$ for $k \in \{0, 1\}$ with $L_2 = (-L_0 - L_1) \bmod 2^{64}$, and separately metered exact 6-limb fallback when any $L_k < 16$, $L_k > 2^{64}-16$, or $|L_a - L_b| < 16$ (rate $\le 2^{-55.8}$).

## 3. Explicit AArch64 Per-Step Instruction Listing (`C = 2,000` insns/unit)
- **Affine point addition (`H_PER_STEP = 1.0`):** `2,000` instructions (`6x64` CIOS Montgomery batched affine addition, $B = 2^{19}$).
- **Non-affine per-step listing (`101` instructions):**
  1. `load_x` (`3` insns): `3` `ldp` pre-indexed loads of $x_0 \dots x_5$.
  2. `dot_L1` (`29` insns): 128-bit dot product $\sum_{i=0}^5 x_i c_{1,i}$ (`6` `mul`, `6` `umulh`, `6` `mul` high, `11` `adds`/`adcs`).
  3. `dot_L0` (`5` insns): top-64 approximation of $x/p$ from $x_5, x_4$.
  4. `L2_sub` (`2` insns): `add` + `neg` for $L_2 = (-L_0 - L_1) \bmod 2^{64}$.
  5. `near_tie_branch` (`8` insns): `cmp`, `ccmn`, `ccmp`, `b.ls fallback`.
  6. `argmin_j` (`6` insns): `cmp` + `csel` + `cmp` + `csel` + constant setup.
  7. `ykey_192` (`10` insns): `2` `ldp` of $y_0 \dots y_2$, `ands xzr, y0, #1`, `subs`/`sbcs`, `3` `csel`.
  8. `dp_and_cp` (`9` insns): `cbz k1` + `tbnz k2, #0` (65-bit DP), `ldp` stateless escape, `eor`/`eor`/`cbz`, `tst #63`, `b.eq cp_refresh`.
  9. `table_and_state` (`7` insns): `ubfx` + `3` shifted `add` for `256*(8h + 4s + j)`, `3` `stp` state stores.
  10. `control_margin` (`22` insns): explicit loop/register/meter bookkeeping allowance.
- **Amortized shares (`1.25` insns/step):** `1` insn/step batched inversion ($B = 2^{19}$) + `16/64 = 0.25` insn/step stateless escape refresh = `2,102.25` insns/step (`1.051125` units/step).

## 4. Complete Work Ledger & Toy Verification (`W_total <= 2^126.222`)
- **Phase 1:** $S_{\text{ops}} = \lceil 1.01 \sqrt{2 N_{\text{eff}} \ln(1/(1 - 0.3915))} \rceil = 2^{126.145728}$; $W_{\text{phase1}} = 1.051125 \cdot (S_{\text{ops}} + 2^{65}) = 2^{126.217662}$ units.
- **Preprocessing (`W_pre = 2^33.590821` units, included):** $R = 2^{20}$ base scalar multiplications + $5R$ twists + $2^{20}$ initial trail starts.
- **Replay, Endpoint Lookup & Verification (`W_replay = 2^71.656897` units, included):** Replaying 2 trails of length $\le 48 \cdot 2^{65}$ + DP hash lookup + scalar mod-$r$ linear solve + `[x]G == Q` verification.
- **Extras & Markov Allowance:** Cycle rate $\le 1/(6R) + 64 \cdot 2^{-38} \le 2^{-22.58}$, fallback rate $\le 2^{-55.8}$; $E_{\text{extras}} \le (S_{\text{ops}} + 2^{65}) \cdot 2^{-22}$, $A = 2000 E_{\text{extras}}$ (headroom $0.0005$). Total: $W_{\text{total}} = 2^{126.218316} \le 2^{126.222}$ units.
- **Experimental Verification (`experiment.py`):** `10,000` dot-product trials (`0` mismatches), `5,000` Y-key/table trials (`0` mismatches), `1,200` quotient-compatibility checks (`0` failures), `60` toy $j=0$ rho trials (`40/60` recoveries, `28` escapes).
