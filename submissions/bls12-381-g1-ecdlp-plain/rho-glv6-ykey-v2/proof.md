# BLS12-381 G1 Plain ECDLP: 6-Class Y-Key + Twisted Table (`2^126.222`, Gate-Free)

## 1. Claim & Parameters
- **Target:** Recover $x \in [1, r-1]$ from $Q = [x]G$ in BLS12-381 $G_1$ (`bls12-381-g1-ecdlp-plain`, no auxiliary powers).
- **Claimed Score:** `time_log2 = 126.222` (`63111 / 500`), gate-free (`p_gate = 1.0`, global work meter halts at $W_{\max} = 2^{126.222}$ units at `C = 2,000` scalar AArch64 instructions/unit).
- **Success Probability:** $\ge 0.3905 > 0.39$ under the standard random-mapping heuristic H1 ($\kappa = 1.01$, $p_0 = 0.3915$, minus $0.0005$ Markov headroom, $0.0005$ DP-table/start budget, and $2^{-45}$ long-cycle bound).
- **Peak Memory & Preprocessing:** Peak memory $\le 2^{68}$ bytes ($2^{65.0}$ bytes for $2^{60}$ 32-byte DP slots + $6 \cdot 2^{20} \cdot 256$ bytes for the twisted table); preprocessing $\le 2^{57.2}$ units ($2^{22.81}$ units for table/walk initialization, included in $W_{\max}$); nonuniform advice `0` bytes.
- **Equivalence Quotient:** $\Gamma = \{\pm 1, \pm \lambda, \pm \lambda^2\}$, $|\Gamma| = 6$, $N = (r - 1)/6 = 2^{252.272127}$.

## 2. Y-Key Canonicalization & Fixed-Point Twist Index
- **Y-Key ($K$):** For $Q = (x, y)$, set $s = y \bmod 2$ and $K(Q) = y$ if $s = 0$ else $p - y$. Since $[\lambda](x, y) = (\beta x \bmod p, y)$ preserves $y$ and $[-1](x, y) = (x, p - y)$ flips parity, $K$ is invariant on all 6 elements of the $\Gamma$-orbit without computing $\beta x \bmod p$ or $\beta^2 x \bmod p$.
- **Fingerprint & Distinguished Points:** The fingerprint is the low 192 bits of $K$ (limbs 0..2). Distinguished points satisfy $\text{limb}_1(K) = 0$ ($\theta = 2^{-64}$). Any non-DP has $\text{limb}_1(K) \ne 0$, so $\text{limb}_1(\text{cp}) = 0$ serves as an exact invalid-checkpoint sentinel without a separate valid flag.
- **Fixed-Point Twist Index $j \in \{0, 1, 2\}$:** For $x = \sum_{i=0}^5 x_i 2^{64i} \in [0, p)$, we precompute 128-bit constants $c_{k,i} = \lfloor 2^{128} \operatorname{frac}(2^{64i}\beta^k / p) \rfloor$ for $k \in \{0, 1\}$. Then $L_k = \lfloor (\sum_{i=0}^5 x_i c_{k,i} \bmod 2^{128}) / 2^{64} \rfloor$ approximates $2^{64} (\beta^k x \bmod p) / p$ within $\pm 6$ ULPs, and $L_2 = (-L_0 - L_1) \bmod 2^{64}$ (since $x_0 + x_1 + x_2 \equiv 0 \pmod p$). If any $L_k < 16$, $L_k > 2^{64} - 16$, or $|L_a - L_b| < 16$ (probability $\le 9 \cdot 32 / 2^{64} = 2^{-55.8}$), a separately metered exact 6-limb fallback decides $j$.

## 3. Explicit AArch64 Per-Step Instruction Listing (`C = 2,000` insns/unit)
- **Affine point addition (`H_PER_STEP = 1.0`):** `2,000` instructions (`6x64` CIOS Montgomery batched affine addition, $B = 2^{19}$).
- **Non-affine per-step listing (`100` instructions):**
  1. `load_x` (`3` insns): `3` `ldp` pre-indexed loads of $x_0 \dots x_5$.
  2. `dot_L1` (`29` insns): 128-bit dot product $\sum_{i=0}^5 x_i c_{1,i}$ (`6` `mul`, `6` `umulh`, `6` `mul` high, `11` `adds`/`adcs`).
  3. `dot_L0` (`5` insns): top-64 approximation of $x/p$ from $x_5, x_4$ (`3` `mul`/`umulh`, `2` `adds`/`adc`).
  4. `L2_sub` (`2` insns): `add` + `neg` for $L_2 = (-L_0 - L_1) \bmod 2^{64}$.
  5. `near_tie_branch` (`8` insns): range/wrap/gap checks via `cmp`, `ccmn`, `ccmp`, `b.ls fallback`.
  6. `argmin_j` (`6` insns): `cmp` + `csel` + `cmp` + `csel` + constant setup for $j \in \{0, 1, 2\}$.
  7. `ykey_192` (`10` insns): `2` `ldp` of $y_0 \dots y_2$, `ands xzr, y0, #1`, `subs`/`sbcs` for $p - y$, `3` `csel`.
  8. `dp_and_cp` (`8` insns): `cbz k1, dp_hit`, `ldp` checkpoint, `eor`/`eor`/`cbz` match, `tst step_ctr, #63`, `b.eq cp_refresh`.
  9. `table_and_state` (`7` insns): `ubfx` + `3` shifted `add` for `256*(8h + 4s + j)` ($R = 2^{20}$), `3` `stp` state stores.
  10. `control_margin` (`22` insns): explicit per-step loop/register/meter bookkeeping allowance.
- **Amortized batch & refresh shares (`1.25` insns/step):**
  - Batched Montgomery inversion ($B = 2^{19}$): `234,898 / 2^{19} = 0.448 <= 1` insn/step.
  - Period-64 checkpoint refresh (`16` insns out-of-line every `64` steps): `16 / 64 = 0.25` insns/step.
- **Total per-step price:** `2,000 + 100 + 1 + 0.25 = 2,101.25` insns = `1.050625` units/step.

## 4. Cycle Escape, Work Ledger & Toy Verification
- **Period-64 Checkpoint:** Refreshes every 64 steps; any cycle of length $L \le 64$ is detected within $\le 64$ steps and escaped by doubling the canonical minimum class (`a, b <- 2a, 2b mod r`). Longer cycles ($L > \text{trail\_max} = 48 \cdot 2^{64}$) occur with probability $\le 2^{-45}$ across all trails.
- **Global Meter & Exact Ledger (`W_total <= 2^126.222`):**
  - $S_0 = \sqrt{2 N_{\text{eff}} \ln(1/(1 - 0.3915))}$, $S_{\text{ops}} = \lceil 1.01 S_0 \rceil = 2^{126.145728}$.
  - Phase 1: $1.050625 \cdot (S_{\text{ops}} + 2^{64}) = 2^{126.216975}$ units.
  - Expected extras (cycle rate $\le 2^{-22.58}$, fallback rate $\le 2^{-55.8}$): $E_{\text{extras}} \le (S_{\text{ops}} + 2^{64}) \cdot 2^{-22} < 2^{104.2}$ units; Markov allowance $A = 2000 E_{\text{extras}} < 2^{115.2}$ units (headroom $0.0005$).
  - Total: $W_{\text{total}} = W_{\text{phase1}} + W_{\text{pre}} + A = 2^{126.217630} \le 2^{126.222}$ units.
- **Experimental Verification (`experiment.py`):**
  - `verify_glv6_dot_product`: `10,000` trials (including `1,000` adversarial boundary inputs), `0` mismatches.
  - `verify_ykey_and_table`: `5,000` trials, `0` mismatches.
  - `run_toy_rho`: `60` trials on a toy $j=0$ curve ($6 \mid r - 1$), verifying 6-class Y-key recovery and doubling escapes.
