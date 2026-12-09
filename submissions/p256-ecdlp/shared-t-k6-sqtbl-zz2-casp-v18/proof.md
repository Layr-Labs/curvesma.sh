# `shared-t-k6-sqtbl-zz2-casp-v18`: Zero-Heuristic Classical ECDLP Upper Bound for NIST P-256 (`124.2481`)

## 1. Executive Summary & Main Theorem

**Target (`tracks/p256-ecdlp/target-profile.json`)**: NIST P-256 (`secp256r1`, SEC 2 v2.0 Sec. 2.4.2) over $\mathbb{F}_p$,
$$p = 2^{256} - 2^{224} + 2^{192} + 2^{96} - 1, \qquad E/\mathbb{F}_p:\; y^2 = x^3 - 3x + b,$$
prime group order $r = |E(\mathbb{F}_p)| = \texttt{0xffffffff00000000ffffffffffffffffbce6faada7179e84f3b9cac2fc632551}$, cofactor $1$, generator $P = (G_x, G_y)$. Given $Q = [x]P$ for uniform $x \in \{0, \dots, r-1\}$ (including $Q = \mathcal{O} \mapsto x = 0$) and fresh independent algorithm coins, recover $x$.

**Accounting (`tracks/classical-group-work-v2.json` & `tracks/docs/COST_MODEL.md`)**: Every retired scalar AArch64 instruction across all $N = 2^{72}$ nodes (preprocessing, Phase-0 mining & Sidon filter, **100% full-domain shared-`T` table builds**, `DC ZVA`, `K=6` polynomial/cofactor evaluation, `SQ_TBL`, `5`-bank `Z/Z2/ZZ2_W2` LDEC, `Direct-Home CASP`, post-barrier `home_ovf_drain_p256` probing, distributed barriers, candidate resolution, and $[x]P = Q$ verification) is charged once in full and divided by $C = 1{,}000$, with zero nonuniform advice.

**Main Theorem (Exact Pure-`Fraction` Certified Bound — `ledger.py`)**: On the $N = 2^{72}$-node scalar ARMv8.7-A `+ls64+lse+rng` cluster (`machine.md`), `shared-t-k6-sqtbl-zz2-casp-v18` satisfies:

1. **Provable Success (Zero Heuristics)**: Over uniform $Q = [x]P$ and fresh coins,
   $$\Pr[\text{output} = x] \;\ge\; p_{\text{gate}} \cdot \mathrm{lo}_{\text{run}} \;\ge\; \frac{39}{100} = 0.39,$$
   with $K_{\text{gate}} = 132713742729202677573620209318301829587$, $p_{\text{gate}} = K_{\text{gate}}/2^{128} \le 0.390010637136651$, and $\mathrm{lo}_{\text{run}} \ge 0.999972726034529$.
2. **Total Expected Work**:
   $$W_{\text{total}} = \frac{\mathbb{E}[\text{total scalar AArch64 insts}]}{1{,}000}, \qquad \log_2(W_{\text{total}}) \in [124.248138260426463042,\; 124.248138260426463043],$$
   certifying exact reduced rational **`3882754320638327 / 31250000000000 = 124.248138260426464`** (**`-0.326596621165920` bits = `-326.60 mbit`** below live `#1` SOTA `flat64-cohort-v16` at `124.574734881592384`).
3. **Strict Finite Every-Path Worst Case**: Every execution path terminates in $\le 2^{132.507042}$ units.
4. **Memory, Preprocessing, Advice, & Transparent Sensitivities**:
   - Peak cluster physical RAM: `87,000,719,189,864,111,629,213,455,321,211,189,854,208` B ($\le 2^{135.998152}\text{ B}$, including $\le 2^{130.908393}\text{ B}$ passive shared-`T` banks; per-node VA span $\le 2^{63.973430}\text{ B} < 2^{64}\text{ B}$).
   - Preprocessing (Phase-0 + `15.5 EiB` `2,048B` `DC ZVA` + 100% full-domain shared-`T` builds): $\le 2^{118.493100}$ units (charged inside $W_{\text{total}}$). Advice: `0` B ($2^0\text{ B}$).
   - Exact sensitivities (`ledger.py`):
     - `no-LS64` (`+3` insts per `ld64b`/`st64b` everywhere): **`124.394547419633707`** ($+45.01$ insts/inc);
     - `256B DC ZVA` (`DCZID_EL0.BS = 6`): **`124.260981735211659`** ($+3.84$ insts/inc);
     - Strict local-RAM-only `pure_grid72` (zero shared-`T`, zero `H_LATCH`, on retained assembled 2-hop kernels): **`124.546679613734097`**.

---

## 2. Five Architectural & Algebraic Innovations Over `flat64-cohort-v16` (`537.90` $\to$ `428.52` Eff. Insts/Inc)

### 2.1 Shared-`T` Cohort Amortization & 100% Full-Domain Table Builds (`2.4898` Insts/Inc = `0.581%`)

Partition $N = 2^{72}$ nodes into $N_{\text{coh}} = 2^{69}$ row cohorts of $K_{\text{coh}} = 8$ lanes across $N_{\text{pools}} = 256$ disjoint $X$-pools ($2^{61}$ cohorts per `(pool, lane)` set, `N_PL = 2,048`). Each node evaluates $N_{\text{hex}} = 80$ hexads ($P_X = 240$ mined conjugate pairs, $M_X = 480$ permanent $X$-points), so the entire cluster requires only **`P_GLOBAL = 491,520` mined pairs (`X_GLOBAL = 983,040` global $X$-points)** — `149x` fewer than `v16`/`v17`. Because $E_{\text{run}} \approx 2^{135.57}$ instructions, building **100% of every row of every shared-`T` bank** with zero strip pruning and zero unbuilt rows costs only `2.4898` insts/inc (`0.581%` of $E_{\text{run}}$):
1. **Global `SQ_0..2` (`2^{115}` rows total)**: Built via 8x-unrolled 2nd-order finite-difference `tbld_sq_p256` (`tsq_loop8_wc` charged at 100% worst case on every row).
2. **`X_GLOBAL = 983,040` `5`-Bank `(103, 102, 51)` `Z/Z2/ZZ2_W2` Tables**: `Z_0` ($2^{103}$ rows) and `Z_1` ($2^{102}$ rows) store `3`-word `F` only and are built via 32x `tbld_c1_p256`; `Z2_0` ($2^{103}$), `Z2_1` ($2^{102}$), and `ZZ2_W2` ($2^{102}$) store `(u, F)` and are built via deterministic Dirichlet-stride (`K_dir = 1,024`, telescoping `+p` fixups $\le N_r/1{,}024 + 1{,}024$ per bank) 32x `tbld_comb_p256`.
3. **`N_PL = 2,048` `K = 6` Sextic & 3-Quartic Cofactor Tables**: `K6_96_0..7` ($8 \times 2^{96}$ rows, `40` fwd sextic pairs + `160` bwd cofactor pairs) and `K6_103_0..4` ($2 \times 2^{103} + 3 \times 2^{102}$ rows, `40` fwd sextic pairs) built via 16x `tbld_k6_2col_p256` (charged at 100% worst case `tk2_loop16_wc` on every row), followed by `dsb sy` + 2D `bar_quiesce_axis_p256`.

### 2.2 `K = 6` Sextic Forward & 3-Quartic Cofactor Backward Evaluation with Batch-Invariant Sign Randomization

1. **Degree-6 Optimum**: Evaluating monic sextics $Q_h(t) = t^6 + \sum_{d=0}^5 c_{h,d} t^d \pmod p$ **2 hexads (12 points) per `LD64B`** in `fwd_k6_p256` across `8` limb-aligned `96`-bit windows on $(t_{\text{mont}}^1, t_{\text{mont}}^2, t_{\text{mont}}^3)$ (`64`b bank + `32`b row, zero shift across limb pairs) and `5` `(103,103,102,102,102)` windows on $(t_{\text{mont}}^4, t_{\text{mont}}^5)$ requires **`402` hot instructions per `12` points (`33.50` hot insts/inc, vs `77.4` in `v16`/`v17`)**. In `bwd_k6[_neg]_p256`, the same `8` `96`-bit latches evaluate all `3` monic quartic cofactors $R_{h,m}(t) = Q_h(t)/((t-x_{m,1})(t-x_{m,2}))$ ($m \in \{0,1,2\}$), cutting total prefix + cofactor + split `MontMul`s across `fwd + bwd` from `2.00` to **`1.50` `MontMul`s/point**.
2. **Standard-Coordinate Phase-0 Mining & Zero-Conversion Canonical ($R^0$) Inverse Split**:
   Phase 0 mines chain-disjoint Sidon-filtered conjugate pairs on $z = \mathrm{MontMul}(x_{\text{mont}}, 2^{-192}\bmod p) = (x_{\text{std}} \cdot 2^{-192}) \bmod p \in [0, p)$ (`512 * 2,048` chains/node $\times 2^{20}$, $\mu_{0,\text{lb}} > 9.4 \times 10^6 \gg P_{\text{take}} + 2^{18} + 2$, $\delta_{\text{phase0}} \le 3.8675 \times 10^{-7}$), so
   $$x_{m,2,\text{std}} - x_{m,1,\text{std}} \;\equiv\; d_m^* \cdot 2^{192} \pmod p, \qquad 1 \le d_m^* < 2^{56}.$$
   Since $i_{m,12} = \mathrm{MontMul}(\mathrm{inv\_Q}, R_m) \equiv \frac{2^{256}}{(t_{\text{std}} - x_{m,1,\text{std}})(t_{\text{std}} - x_{m,2,\text{std}})} \pmod p$ carries Montgomery factor $R^1 = 2^{256}$:
   - Multiplying $i_{m,12}$ ($R^1$) by **standard** $(t_{\text{std}} - x_{m,2,\text{std}}) \bmod p$ ($R^0$) in `MontMul` ($R^{-1}$) outputs **canonical standard ($R^0$)** $i_{m,1} = (t_{\text{std}} - x_{m,1,\text{std}})^{-1} \bmod p \in [0, p)$ directly!
   - Applying 1-word P-256 Montgomery reduction (`2^{-64}`) to $i_{m,12} \cdot d_m^*$ cancels $2^{256} \cdot 2^{-64} = 2^{192}$ against $d_m^* \cdot 2^{192} \equiv x_{m,2,\text{std}} - x_{m,1,\text{std}}$, yielding $\Delta_m \equiv (t_{\text{std}} - x_{m,2,\text{std}})^{-1} - (t_{\text{std}} - x_{m,1,\text{std}})^{-1} \pmod p$ with $0 \le \Delta_m < (1 + 2^{-8})p$, so $i_{m,2} = i_{m,1} + \Delta_m$ (normalized into $[0, 2^{256})$ in $\le 2$ conditional $\pm p$ steps) is also standard ($R^0$)!
3. **Batch-Invariant Theorem-1 Sign Randomization $(\sigma_1, \sigma_2) \in \{+1, -1\}^2$**:
   Per `B_Y = 32,768` batch, each node draws independent $(\sigma_1, \sigma_2) \in \{\pm 1\}^2$:
   - Setting initial batch accumulator $\mathrm{acc}_0 = \sigma_1 \cdot 2^{256} \bmod p$ multiplies every running product `acc` in `fwd_k6_p256` and every suffix inverse `inv_acc` in `bwd_k6[_neg]_p256` by $\sigma_1$, while $\sigma_1^2 = +1$ cancels automatically in $\mathrm{inv\_Q}_0 = \mathrm{MontMul}(\mathrm{inv\_acc}, \mathrm{pref}_h)$!
   - When $\sigma_2 = -1$ (`bwd_k6_neg_p256`, `yprep_k6_p256` `sig_flags = 2`), negating $\mathrm{inv\_Q}$ multiplies $i_{m,12}$ by $-1$ across all 3 cofactor `MontMul`s, and multiplying by $-(t_{\text{std}} - x_{m,2,\text{std}}) \bmod p$ (and subtracting $M(\sigma_2 i_{m,12}, d_m^*)$) cancels $(-1)(-1) = +1$, producing **unsigned standard $+(t_{\text{std}} - x_{\text{std}})^{-1} \bmod p$** across **all 4 sign pairs** while Theorem 1 bounds every `MontMul` cold subtract probability by $p_{\text{lazy}} \le \frac{1}{2} + \frac{16\epsilon}{r}$ with **100% batch-invariant shared-`T` tables**!
   - For the 14-term sextic sum ($0 \le c_A \le 13$, folded value $V = \mathrm{acc}_{\text{lo}} + c_A \epsilon = Q_{\text{can}} + (k - c_A)p < 2^{256} + 13\epsilon < 2p$), $V \ge p$ requires $Q_{\text{can}} < 14\epsilon$; by Lagrange's root bound over $\mathbb{F}_p$, each residue $r_0 \in [0, 14\epsilon)$ has $\le 6$ roots $t \in \mathbb{F}_p$ ($\le 12$ affine points on $E(\mathbb{F}_p)$), giving $\Pr[V \ge p] \le \frac{12 \cdot 14 \epsilon}{r - 1} < 4 \times 10^{-8}$ (and $\le \frac{8 \cdot 9 \epsilon}{r - 1} < 2 \times 10^{-8}$ for each degree-4 cofactor $R_m$).

### 2.3 Exact Mod-$p$ Squaring Table `SQ_TBL` (`W_SQ = (30, 113, 113)`, `58` Hot + `7` Deterministic WC Insts)

Decomposing $i_{\text{std}} \in [0, 2^{256})$ as $i_{\text{std}} = c + 2^{30} a + 2^{143} b$ ($0 \le c < 2^{30}$, $0 \le a, b < 2^{113}$, $0 \le a + b < 2^{114}$) satisfies the exact identity
$$i_{\text{std}}^2 \;=\; 2 c i_{\text{std}} - c^2 + (2^{60} - 2^{173}) a^2 + (2^{286} - 2^{173}) b^2 + 2^{173} (a + b)^2.$$
`L_k6_ldec_emit_one` multi-latches `(SQ_0=a_lo, SQ_1=b_lo, SQ_2=(a+b)_lo)` in 1 `st64b`, loads canonical $T_0[a], T_1[b], T_2[a+b] \in [0, p)$ (`SQ_0` word 4 pre-supplies `SQ1_AP_BASE`), forms exact 5-limb $S = 2 c i_{\text{std}} + T_0 + T_1 + T_2 = S_{\text{lo}} + 2^{256} q$ ($0 \le q \le 2^{31} + 2$, keeping accumulator in `(x14..x17, x12)` disjoint from `ld64b x0`), and folds $q \cdot 2^{256} \equiv q(2^{224} - 2^{192} - 2^{96} + 1) \pmod p$ and $-c^2$:
$$V := S_{\text{lo}} - c^2 - q \cdot 2^{96} + q + q(2^{224} - 2^{192}) \;\in\; (-2^{60},\; 2^{256} + 2^{255} + 2 \cdot 2^{224}) \;\subset\; (-p,\; 2^{256} + p).$$
Thus a single $\pm p$ fixup (`L_k6_sq_fix`, `7` instructions, charged at **100% deterministic worst case** in `ledger.py`) returns $w_{\text{std}} \in [0, 2^{256})$ satisfying $w_{\text{std}} \equiv i_{\text{std}}^2 \pmod p$ with zero carry drops.

### 2.4 `u`-Only-on-$w$ `5`-Bank `(103, 102, 51)` `Z/Z2/ZZ2_W2` Lookup & Deterministic `[-7, +7]` Centered Error Proof

In the affine-hashed LDEC identity $f(x(X \pm Y)) \equiv H_0 + H_1 i_{\text{std}} + H_2 w_{\text{std}} \mp (2 y_Y)((U_{\text{coef}} w_{\text{std}}) \bmod p) \pmod p$ ($H_0 = (M_{\text{hash}} x_X + A_{\text{hash}})\bmod p$, $H_1 = M_{\text{hash}}(3 x_X^2 - 3)\bmod p$, $H_2 = 2 M_{\text{hash}} y_X^2 \bmod p$, $U_{\text{coef}} = M_{\text{hash}} y_X \bmod p$):
1. **Pruning `u` from $i_{\text{std}}$ & `1`-Insn `bic` Inverted-Row Addressing (`41` Insts vs `92` in `v16`/`v17`)**:
   Partition both $i_{\text{std}}$ and $w_{\text{std}}$ into `[102:0]` (`103`b = `64`b bank + `39`b row), `[153:103]` (`51`b middle window), and `[255:154]` (`102`b = top `64`b limb bank + `38`b row):
   - Because $u \equiv U_{\text{coef}} w_{\text{std}} \pmod p$ is independent of $i_{\text{std}}$, `Z_0` (`i[102:0]`) and `Z_1` (`i[255:154]`) store only `3`-word centered `F` (`ldp + ldr`, zero `u` additions!), while `ZZ2_W2` jointly indexes $(i[153:103], w[153:103])$ (`extr x12, x10, x9, #26` + `bfxil x12, x5, #39, #13` for `64`b bank, `extr x0, x6, x5, #52` for `38`b row) alongside `Z2_0` (`w[102:0]`) and `Z2_1` (`w[255:154]`).
   - Pre-initializing `Z_1` and `Z2_1` base pointers with `0x0FFF_FFFF_FFC0` (`bits [43:6] = 1`, `bits [5:0] = 0`) indexes inverted row `0x3FFFFFFFFF ^ row38` in **1 instruction** (`bic x23, x23, x10, lsr #20`), preserving 64B alignment (`0 & ~anything = 0`) while summing only **3** canonical $[0, p)$ `u` words so **`u_carry` $c \in \{0, 1, 2\}$**!
   - Furthermore, any non-canonical $i_{\text{std}} = i_{\text{can}} + p < 2^{256}$ or $w_{\text{std}} = w_{\text{can}} + p < 2^{256}$ adds an exact multiple of $p$ to $H_1 i + H_2 w$ and $U_{\text{coef}} w$, changing the real torus quotient by an integer multiple of $2^{192} \equiv 0 \pmod{2^{192}}$ and leaving `u mod p` invariant.
2. **Exact `[-7, +7]` Centered 192-Bit Torus Error Proof (`BAD_RESIDUES = 14`, vs `21` in `v17` and `36` in `v16`)**:
   - Each of the **5** `F` banks adds $+2^{63}$ ($+0.5$ ULP of $2^{-192}$) before `>> 64` with `row < 2^{39}`, bounding step-truncation drift by $2^{39} \cdot 2^{-64} = 2^{-25}$ ULP and each bank error by $(-0.5 - 2^{-24}, +0.5]$ ULP; summing 5 banks yields $e_F \in (-2.5 - 5\cdot 2^{-24}, +2.5]$ ULP.
   - In the `48`-insn 448-bit truncated product `TP(u_lo, fw[0..6])` with `u_carry[c]` bias `+4` ($c \in \{0, 1, 2\}$), dropping `f_{lo,k}` and `mul(u_k, f_{3-k})` for $k \in \{0,1,2\}$ drops $< 2$ ULP each ($< 6$ ULP), $k = 3$ drops $< 1$ ULP, and $2^{448}(2 y_Y)/p - f_{448} \in [0, 1)$ drops $< 1$ ULP ($\Delta_{\text{TP}} \in [0, 8)$), while `u_carry[c]` rounding adds $e_c \in (-0.5, +0.5]$ (`0` for $c=0$). Hence $e_{\text{TP}} = 4 + e_c - \Delta_{\text{TP}} \in (-4.5, +4.5]$.
   - Combining with $\{R_{\text{real}}^{\pm}\} \in [0, 1)$ gives for both $+Y$ and $-Y$:
     $$\widehat{L}(X \pm Y) - L_{\text{exact}}(X \pm Y) \;=\; \{R_{\text{real}}^{\pm}\} + e_F \mp e_{\text{TP}} \;\in\; (-7 - 5\cdot 2^{-24},\; +8) \cap \mathbb{Z} \;=\; \mathbf{[-7, +7]}.$$
   - Thus boundary crossings modulo $2^{20}$ (`GUARD_BITS = 20`, `KEY_BITS = 172`) occur on **at most `7 + 7 = 14` residues (`BAD_RESIDUES = 14`)**, tightening $\eta_{\text{guard}} = |E_{\text{bad}}|/r \le 0.000026703$.

### 2.5 Contiguous-72b `H_LATCH`, Direct-Home `CASP`, `R2_OVERFLOW`, & Zero-Lag `home_ovf_drain_p256`

1. **Contiguous-72b Home ID & `15`/`14`-Insn Direct-Home `CASP`**:
   From 192-bit torus label $(w_2, L_1, w_0)$, the top `72` bits $(w_2[63:0], w_0[63:56])$ form a **contiguous 72-bit torus interval** (`w_node_exp = 2^{64} w_{136,\text{exp}}`) written directly to `(H_LATCH_LO, H_LATCH_HI)` via `stp x12, x13, [x20, #0]`. Packing `jtag20` into `w_0[19:0]` and `hdr8` (`bit 63 = 1`) into `w_0[63:56]`, computing `bkt = umulh(L_1, 31 << 53)` (`movz #0x03E0, lsl #48` $\implies \text{byte offset} < \text{0xF800\_0000\_0000\_0000}$), and keeping `(x0, x1) = (0, 0)` live across fast-path hits emits $+Y$ in `15` hot insns and $-Y$ in `14` hot insns (`0` staging transport!).
2. **All-Path Collision Completeness & Zero Stopping Lag (`delta_flush_1leaf = 0`)**:
   - If the first leaf of a colliding pair lands in Slot 0, the second leaf misses Slot 0 `CASP` with `x0 == x2` (`L_1` match) and branches `b.eq L_k6_ovf` to `R2_OVERFLOW`; post-barrier `home_ovf_drain_p256` checks Slot 0 and emits the 64B candidate pair to `CAND_BUF`.
   - If the first leaf lands in Slot 1 (Slot 0 holds unrelated $A$ with $A.L_1 \neq B.L_1$), the second leaf misses both Slot 0 and Slot 1 `CASP` and lands in `R2_OVERFLOW`; `home_ovf_drain_p256` checks Slot 1 and emits the candidate pair.
   - If both land in `R2_OVERFLOW`, `home_ovf_drain_p256` inserts the first along its 128-step linear-probe chain and matches the second along the identical probe chain (verified across all 3 cases + 4 sign pairs in `experiment.py`).
   - Because `home_ovf_drain_p256` drains 100% of `R2_OVERFLOW` and resets `H_OVF_CUR_LOC = R2_OVF_BASE` at the end of **every** group $g \in \{0, \dots, G_{\text{grp}}-1\}$ prior to that group's 2D global-stop tree pass, **zero records lag across group boundaries** ($\delta_{\text{flush,1leaf}} = 0$, $\mathrm{ps\_eff}[g] = p_s[g]$).
3. **`OVF_CAP_NODE = 2^{47}` Per-Group `R2_OVERFLOW` Bound (`delta_ovf_fixed <= 2.6869e-11`)**:
   In any single group $g$, expected **total** leaves (even before primary-bucket filtering!) routed to home node $h^*$ is $\mu_{\text{home,grp}} \approx 4.32 \times 10^{13} < 0.31 \times 2^{47}$. Applying Lemma 4 (`eps_hash = 2^{-20}`) + Chebyshev across all $C_{\text{seg,grp}}$ segments (excluding the 2 colliding segments) bounds $\Pr[N_{\text{grp}}(h^*) \ge 2^{47} - 2 L_{\text{seg,leaves}} - 2]$ by $\le 5.43 \times 10^{-15}$ per group, so $\delta_{\text{ovf,fixed}} \le 4{,}950 \times 5.43 \times 10^{-15} \le 2.6869 \times 10^{-11}$ across all `4,950` groups.

---

## 3. Cross-Pool Chen–Stein Survival, Theorem 0 Capacity Bounds, & Efron–Stein Probing Cost

1. **Cross-Pool Chen–Stein Survival (`Lemma 2` & `Lemma 3`)**:
   With `BAD_RESIDUES = 14`, $E_{\text{good,lb}} - 8 = r - (2 \cdot 14 \cdot 2^{172} \lceil p/2^{192}\rceil + 1) - 8$, $N_{\text{pools}} = 256$, $K_{\text{coh}} = 8$, $M_X = 480$, $G_{\text{grp}} = 4{,}950$, $\text{SEGS\_PER\_GRP} = 47{,}025$, and $L_{\text{seg}} = 2^{20}$:
   - On $E_{\text{sidon}}$, same-step 2-segment pairs satisfy the exact $2 \times 2$ Rank-1 (`0` solutions) / Rank-2 (`2` solutions $\implies \le 2/r^2$) determinant dichotomy (Lemma 3, verified on $\mathbb{Z}_{67}$ in `experiment.py`), yielding $\mu_{G,\text{lb}} \ge 10.532692439$ ($\mu_{\text{ub}} \le 10.532974$) and $p_{\text{no-coll}} = p_s[4950] \le 2.6651 \times 10^{-5}$.
2. **Selection-Bias-Free Theorem 0 Capacity & Resolution Tails (`ledger.py`)**:
   Weighting fixed-pair unconditional failure probabilities over all $\Gamma_{\text{tot}}$ cross-pool pairs by $\mu_{\text{ub}}$ (never conditioning the law of $f$ on $I_e = 1$):
   $$\delta_{\text{ovf,fixed}} \le 2.6869 \times 10^{-11}, \quad \delta_{\text{probe,fixed}} \le 2.7246 \times 10^{-9}, \quad \delta_{\text{cand,fixed}} \le 9.8485 \times 10^{-9}, \quad \delta_{\text{req,fixed}} \le 9.8482 \times 10^{-9},$$
   $$\delta_{\text{res,blk}} \le 2.7369 \times 10^{-48}, \quad \delta_{\text{cap,tot}} \le 2.3645 \times 10^{-7}, \quad \delta_{\text{phase0}} \le 3.8675 \times 10^{-7}, \quad \delta_{\text{fail,det}} \le 6.2319 \times 10^{-7},$$
   giving $\mathrm{lo}_{\text{run}} = 1 - p_{\text{no-coll}} - \delta_{\text{fail,det}} \ge \mathbf{0.999972726034529}$.
3. **Efron–Stein Direct-Home Cold & `home_ovf_drain_p256` Probing Cost**:
   Every Slot-0 occupied leaf pays `casp_s1_enter = 8` net cold insns; every primary-bucket-full leaf pays `casp_ovf_extra + hod_rec_base = 7 + 41 = 48` additional insns plus `hod_step_miss = 18` insns per extra full bucket stepped in `home_ovf_drain_p256` (`C_PROBE_MAX = 2,360`; `L1` matches charged separately at `l1_match_wc = 74` insns on `E_l1_matches_tot`). Leave-one-segment-out + Efron–Stein across $C_g$ independent segments + exact $L = 1..15$ Bernoulli Chernoff + $L \ge 16$ geometric tail ($\lceil 2048 L / 31\rceil / L \le 529/8$) bounds total cold home + overflow-drain work by **`5.9126` insts/inc** (ES/LOO slack `0.006103` insts/inc).

---

## 4. Complete Exact Cost Ledger (`ledger.py`, `13,095` Static Instructions Across 6 `.s` Units)

### 4.1 Parsed & Simulator-Verified Kernel Instruction Counts

| Kernel / Component | Hot / Path | WC / Cold | Verification (`a64_sim.py` / `experiment.py`) |
| --- | --- | --- | --- |
| `gfp_mul` / `gfp_sqr` / `gfp_inv` | `109` / `87` / `25,346` | `109` / `87` / `26,062` | Exact `[0, p)` canonicalization incl. lazy inputs |
| `ychain_batch_p256(B)` | — | `25,751 + 807 B` | Live batch + binary-doubling segment expansion |
| `yprep_k6_p256` / `ylatch_k6_p256` | `2,082` / `10` | `2,592` / `10` | Exact `512B` `Y_K6_CTX`, `13` `K6` latches, `u_carry[0..2]` |
| `fwd_k6_p256` (`2` hexads = `12` inc) | `402` (`33.50`/inc) | `432` (+`25` pro/epi) | `8` `96`b + `5` `103/102`b windows, 2-column `LD64B` |
| `L_k6_ldec_emit_one` (`1` inc = `2` leaves) | `182` | `+7` `sq_fix` WC; `+8`/`+15` `CASP` | `SQ_TBL` + `5`-bank `Z/Z2/ZZ2_W2` + `48`-insn `TP` + `2x CASP` |
| `bwd_k6[_neg]_p256` (`1` hexad = `6` inc) | `1,130`/`1,140` + `6*182` | `2,391` (+`39` pro/epi) | All 4 $(\sigma_1,\sigma_2) \in \{\pm 1\}^2$ bit-identical on 384 leaves |
| `home_ovf_drain_p256` | `41` base/rec | `+18`/step, `+13` cand, `25` pro/epi | Slot-0, Slot-1, overflow hits + 128-drop + bit-54 clamp |
| `tbld_sq` (8x) / `tbld_k6_2col` (16x) | — | `208`/8 rows, `322`/16 rows | Non-aligned tails (`19`, `35` rows) + strict provenance |
| `tbld_c1` (32x) / `tbld_comb` (32x) | `194` / `354` | `+4` fix, `17` tail | Dirichlet `K_dir=1,024` fwd/bwd strides + provenance |
| `zero_zva_2048` / `gate_p256` | `514` / `6` | `514` / `6` | Exact `516` (`512 KiB`) / constant `6` steps |

### 4.2 Full Opened-Run & Total Expected Work Breakdown (`E_factor <= 0.273170581`)

| Ledger Row | Insts/Inc (Ceil) | Share | Scope Included |
| --- | ---: | ---: | --- |
| `leaf_hot` | `419.4812` | `97.891%` | `fwd_k6` (`33.8855`) + `bwd_k6[_neg]` & `L_k6_ldec_emit_one` (`384.4771`, incl. `7`-inst deterministic WC `sq_fix`, `4`-inst WC `t_diff`, `SQ_TBL`, `5`-bank `Z/Z2/ZZ2_W2`, `48`-inst `TP`, `2x Direct-Home CASP`) + `batch_y_k6_driver`/`ylatch`/`gfp_inv`/`PORT_YPIPE`/leader (`1.1187`) |
| `home_cold` | `5.9126` | `1.380%` | Inline cold Slot-1 `CASP` (`+8`), `R2_OVERFLOW` `LDADD` (`+7`), post-barrier `home_ovf_drain_p256` (`41 + 18k`), Efron–Stein slack (`0.0061`), and `L1`-match verifies (`74` WC) |
| `tbl_build` | `2.4898` | `0.581%` | **100% full-domain shared-`T` builds**: global `SQ_0..2` ($2^{115}$ rows) + `983,040` global $X$-points' `Z_0, Z_1, Z2_0, Z2_1, ZZ2_W2` + `2,048` `(pool, lane)` `K6_96_0..7` & `K6_103_0..4` + 2D barrier |
| `zero_init` | `0.5474` | `0.128%` | Startup `2,048B` `DC ZVA` (`BS = 9`, 256x unrolled) across `15.5 EiB` `HH_TABLE` + pointer init |
| `phase0` | `0.0574` | `0.013%` | Phase-0 standard-coordinate conjugate-pair mining (`512 * 2,048` chains/node $\times 2^{20}$), 2-hop route/drain/barriers, radix sort + exact-size-2 linear scan, 2D collect, `2^70` 2-pass Sidon filter |
| `cap_tail` | `0.0319` | `0.007%` | Continuation tail $\delta_{\text{fail,det}} \cdot W_{\text{opened,wc}}$ (`OVF_CAP_NODE=2^{47}`, `CAND_CAP=2^{43}`, `REQ_CAP_NODE=2^{44}`, `cand_res_wc = 28,952,340`) |
| `xport_hot` | `0.0000` | `0.000%` | Eliminated by `H_LATCH` Direct-Home 128-bit `CASP` (charged inside `leaf_hot` & `home_cold`) |
| `grp_drain` | `<= 0.0001` | `0.000%` | Per-group `home_ovf_drain_p256` prologue/epilogue (`25` insts/node/opened group) |
| `sync_res` | `<= 0.0001` | `0.000%` | Per-group 2D quiescence & global-stop barriers (`2,526` mid / `3,172` final) + `28,952,340`-inst/cand 4,096-step block resolution + $[x]P = Q$ |
| **Total $E_{\text{run}}$** | **`428.5203`** | **`100.000%`** | $\log_2(E_{\text{run}}) \le 135.572338$ insts ($\le 125.606553$ units) |

Multiplying by $p_{\text{gate}} \le 0.390010637136651$, adding the strict gate + decode worst case `256` insts, and dividing by $C = 1{,}000$:
$$W_{\text{total}} = \frac{256 + p_{\text{gate}} \cdot E_{\text{run}}}{1{,}000}, \qquad \log_2(W_{\text{total}}) \;\le\; \frac{3882754320638327}{31250000000000} \;=\; \mathbf{124.248138260426464}.$$
