# Technical Lemmas — `p256-stb-v6-octad-cas`

## Lemma L1: Carry-Extended 5-Table Toom-3 `Q_TBL_TOOM3 (96+96+64, c_ext in [-1, 3])` with `15`-Insn Prep & `[-9, +9]` Torus Envelope

Split any carry-extended field representative $z = a + b B + c B^2$ with $B = 2^{96}$, $a \in [0, 2^{96})$, $b \in [0, 2^{96})$, and $c = c_{\text{lo}} + c_{\text{hi}} \cdot 2^{64}$ where $c_{\text{lo}} = x_{11} \in [0, 2^{64})$ and signed carry $c_{\text{hi}} = x_{15} \in \{-1, 0, 1, 2, 3\}$ (so $c \in [-2^{64}, 4 \cdot 2^{64})$). Define the 5 Toom-3 evaluation points at $\{0, 1, -1, 2, \infty\}$:
- $v_0 = a \in [0, 2^{96})$, $v_4 = c$ sliced passively via `(x15[2:0] || x11[63:0])` (`5 * 2^{64}` populated rows, conservatively billed as `8 * 2^{64}` in `ledger.py`),
- $v_1 = (a + b + c) \bmod 2^{98} \in [0, 2^{98})$ (exact bijection for $a + b + c \in [-2^{64}, 2^{97} + 4 \cdot 2^{64})$, total width $< 2^{98}$),
- $v_2 = (a - b + c) \bmod 2^{98} \in [0, 2^{98})$ (exact bijection for signed $a - b + c \in (-2^{96} - 2^{64}, 2^{96} + 4 \cdot 2^{64})$ via 2's complement mod $2^{98}$),
- $v_3 = (2(v_1 + c) - a) \bmod 2^{98} = (a + 2b + 4c) \bmod 2^{98} \in [0, 2^{98})$ (exact bijection for $[-4 \cdot 2^{64}, 3 \cdot 2^{96} + 16 \cdot 2^{64})$, total width $< 2^{98}$; computed in **15 total prep instructions** using `adc x1, x12, x15` and `adc x7, x3, x15` — **zero extra prep instructions** and **zero growth in `T_0..T_3`**!).

Since $6$ is invertible mod $p$, exact Toom-3 interpolation recovers both $z^2 \equiv \sum_{k=0}^4 L_k v_k^2 \pmod p$ and $z \equiv \sum_{k=0}^4 \ell_k v_k \pmod p$ with $\ell = (1, B/2, -B/2, 0, B^2)$. Therefore, for every X-point $X_j = (x_j, y_j)$ with Level-2 Lagrange factor $\alpha_m^{-1} = x_{2m} - x_{2m+1}$ baked in at cold-start build time:
- $u_{j,k}[v] = (2 y_j \alpha_m^{-2} L_k v^2) \bmod p$,
- $E_{j,k}[v] = \text{torus}_3\!\big((\delta_{k,0} x_j + (3 x_j^2 - 3) \alpha_m^{-1} \ell_k v + 2 y_j^2 \alpha_m^{-2} L_k v^2) \bmod p\big)$.
Summing the 5 rows yields $u_j + c_u 2^{256} \equiv 2 y_j \alpha_m^{-2} z^2 \pmod p$ with $c_u \in \{0, 1, 2, 3, 4\}$ (handled by `F_carry[0..4]` in `TP_448`) and carry-free 3-limb torus `E_tor` with error $\le 5$ per limb. Combining with `TP_448` ($\le 4$ per limb) preserves the exact deterministic worst-case bound $|e_0|, |e_1|, |e_2| \le 9$ (`BAD_RESIDUES = 18`). Total billed rows/X $= 2^{96} + 3 \cdot 2^{98} + 8 \cdot 2^{64} = 13 \cdot 2^{96} + 8 \cdot 2^{64}$ (eliminating the global `2^{116}`-row `SQ_TBL_v3` table completely!). Cold-start `tbld_qtoom3_p256` builds all 5 tables via 2nd differences (double-overflow safe via `sbcs + b.cs`), re-anchoring the 256-bit fixed-point `E_tor` accumulator every $2^{20}$ rows so cumulative fixed-point error is $< 2^{40} / 2^{64} = 2^{-24}$ ULP.

## Lemma L2: Zero-Montgomery `81/87`-Insn `0`-Overlap `RED256_3WIN` & WLT Defect Bound

`mul_red256_v5` computes $A \cdot B = L + 2^{256} H$ (`62` insns) with $L$ in `(x16, x17, x29, x30)` and $H$ in `x8..x11` across `mul_red256_v5_fn` and all `9` `bwd_k8` multiplies, freeing `x0..x7` so `R256_1`/`R256_2` load via overlap-free `ld64b x0, [x12]` and `ld64b x0, [x13]` and `efold[c]` via `add x0, x28, x18, lsl #6; ld64b x8, [x0]` (`25` insns; exact **`87` hot body insns, `0` `LD64B` overlaps**; all `4` `z_{2m}` multiplies defer the 6-insn `efold[c]` carry `x15 in {0..3}` directly into Carry-Extended `Q_TBL_TOOM3`, costing **`81` insns** and eliminating `4` unchecked `efold` folds/octad; `fwd_k8`'s `2` multiplies use `L = x4..x7` + `ldp+ldp` in `89` insns, `0` overlaps). Checked `b.cc` protects `fwd` (`P_A, P_B`) and `bwd` `inv_acc`/`J_4`, and all `<= 45` unchecked carries/leaf are conservatively charged via `delta_wlt_pair <= 2.0955e-08`.

## Lemma L3: `r = 4` Equal-Sum Octad Newton Unpack, Unified 6-Bank `L_0..L_3` & Disjoint `N_POOLS = 256` Survival

For an Equal-Sum Octad with $x_{2m} + x_{2m+1} \equiv S \pmod p$ ($m \in \{0, 1, 2, 3\}$), set $u(t) = t^2 - S t$ and $c_m = x_{2m} x_{2m+1} \bmod p$. Then $Q(t) = \prod_{m=0}^3 (u(t) + c_m) = t^8 + \sum_{k=1}^7 q_k t^k + q_0$ is evaluated in `fwd_k8_v5` via `18` `100`-bit banks (`18 * 100 = 1,800 >= 1,792` bits) plus `t^8`, alongside $u(t) + c_3$. Given $J_4 = Q(t)^{-1}$ from batch inversion, `bwd_k8_v5` unpacks $J_3 = J_4 (u + c_3)$, $J_2 = J_3 (u + c_2)$, $I_{p,0} = J_2 (u + c_1) = (u + c_0)^{-1}$ and recovers all three remaining pair inverses via exact Newton divided differences:
- $I_{p,1} = I_{p,0} + (c_0 - c_1) J_2$,
- $I_{p,2} = I_{p,0} + (c_0 - c_2) J_2 + (c_0 - c_2)(c_1 - c_2) J_3$,
- $I_{p,3} = I_{p,0} + (c_0 - c_3) J_2 + (c_0 - c_3)(c_1 - c_3) J_3 + (c_0 - c_3)(c_1 - c_3)(c_2 - c_3) J_4$,
keeping `I_{p,2}` and `I_{p,3}` live without spills and `x19 = R256_TRIG` pinned throughout. With $\alpha_m = (x_{2m} - x_{2m+1})^{-1}$ and unified 6-bank passive wire-sliced $L_m(t) = \alpha_m (t - x_{2m+1})$, $\widehat{z}_{2m} = I_{p,m} L_m(t)$ carries $x_{15} \in [0, 3]$ directly into `Q_TBL_TOOM3`, and $\widehat{z}_{2m+1} = \widehat{z}_{2m} - I_{p,m}$ uses branchless `sbc x30, x15, xzr` ($c_{\text{hi}} \in [-1, 3]$, zero `b.cs +p` branches, `x30` saved/restored at `[sp, #336]` on cold `1.3%` even-leaf CAS overflow; `K_MINE_FILT = 1`, `L_3` landing directly in `(x0..x3)` with zero `mov`s). Partitioning `X_GLOBAL = 1,048,576` across `N_POOLS = 256` disjoint `Y`-streams pays only `1.41 mbit` swap-free penalty and certifies `p_no_coll_full <= 2.7386e-05` and `lo_run >= 0.999971834851917`.

## Lemma L4: Contiguous `158.643`-Bit Direct-Home CAS Filter (`N_H = 2^89`, Zero `bfi`)

With `N_H = 2^89`, `HB = 44`, `HB_OVF = 41` (`G_SIB = 8`, `2^133` global inline slots), raw torus words `(L0, L1, L2)` are partitioned with **>= 14 guard bits below every routed/tagged bit**:
- `h_id` (`89` bits): `L2[63:14]` (`50b`) || `L1[19:14]` (`6b`) || `L0[63:31]` (`33b`).
- `bkt` (`44` bits): `L1[63:20]` (`44b`).
- `q = L0` written directly by `stp x14, x0, [H_ACT_k, #8]` (**ZERO `bfi`**): `L0[30:20]` = `11`-bit contiguous Stage-1 tag (`tst x11, #0x7FF00000`), `L0[19:0]` = `20`-bit guard (`[-20, +20]`, width `41 / 2^20 = 2^-14.643`).
- Combined Stage-1+2 filter = `89 + 44 + 11 + 14.643` = **`158.643` bits**; `|e_k| <= 9` deterministically (`BAD_RESIDUES = 18`, `eta_guard <= 2.2145e-03`).

