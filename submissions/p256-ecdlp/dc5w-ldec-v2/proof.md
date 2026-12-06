# `dc5w-ldec-v2`: Decoupled Compute/Storage 5-Window LDEC Classical ECDLP Bound for NIST P-256

## 1. Main Claim, Scope, and Disclosed Machine Premises

For a uniform full-production NIST P-256 (`secp256r1`, $p = 2^{256} - 2^{224} + 2^{192} + 2^{96} - 1$, $a = -3$, cofactor $1$, prime order $r$) challenge $Q = [x]P$ ($x \in \{0, \dots, r-1\}$, $Q = \mathcal{O} \mapsto x = 0$), the classical cold-attack algorithm specified here recovers $x$ with probability $\ge 0.39$ using total expected classical computation $\le 2^{12457/100} = 2^{124.57}$ target-group-operation equivalents under `tracks/classical-group-work-v2.json` ($C = 1{,}000$ scalar ARMv8.7-A instructions/unit, zero SIMD/NEON/SVE, zero nonuniform advice, zero multi-target amortization).

- **Exact reduced rational score**: **`12457/100`** (`124.57`). The pure-`Fraction` certificate `ledger.py` encloses total expected work in $[2^{124.5662792625}, 2^{124.5662792628}]$ units and proves $W_{\text{units}}^{100} \le 2^{12457}$ via exact integer exponentiation.
- **Algorithmic success**: $\Pr[\text{output} = x] \ge p_{\text{gate}} \cdot \mathrm{lo}_{\text{run}} \ge 0.39$, where $p_{\text{gate}} = K_{\text{gate}}/2^{128}$ ($K_{\text{gate}} = 132710140724120578808458607067392789979$, $p_{\text{gate}} \approx 0.3900000518$) is an exact 128-bit Bernoulli gate sampled before opening a run and $\mathrm{lo}_{\text{run}} = 1 - \delta_{\text{run}} \ge 0.9999998671$.
- **Strict deterministic worst case**: $\le 2^{139.4272} < 2^{139.43}$ units via hard caps $R_{\max} = 2^{18} - 1 = 262{,}143$ rounds ($\alpha_{\max} = \frac{1}{2} - 2^{-19} < 0.50$), `PROBE_CAP = 32,768`, and `CAND_CAP_NODE = 64`.
- **Per-node flat 64-bit RAM ($< 2^{64}$ B/node)**:
  - Compute ($N_c = 2^{60}$): $14.50\text{ EiB}$ 5-window LDEC tables $+ 1.00\text{ PiB}$ true-random `SEG_LOG_NODE` $+ 16\text{ MiB}$ scratch $= 16{,}718{,}487{,}716{,}722{,}900{,}992\text{ B} \le 2^{63.8581}\text{ B}$.
  - Storage ($N_s = 2^{73}$): $8.00\text{ EiB}$ Po2 HT $+ 16\text{ MiB}$ scratch $= 9{,}223{,}372{,}036{,}871{,}553{,}024\text{ B} \le 2^{63.000001}\text{ B}$.
  - Cluster peak RAM: $\le 2^{136.00032} < 2^{136.001}\text{ B}$. Nonuniform advice: **$0$ bytes**.
  - Preprocessing (Phase-0 mining of $M_{\text{mine}} = 2^{111}$ points + $32\text{ TiB}$/storage-node temporary HT zeroing + deterministic Sidon check + broadcast, 5-window table build on $N_c = 2^{60}$ nodes, and $8.00\text{ EiB}$ `DC ZVA` zeroing on $N_s = 2^{73}$ nodes): $\le 2^{119.0758} < 2^{119.08}\text{ units}$, **charged 100% in total work**.
- **Exact `no-LS64 / no-DC-ZVA` sensitivity**: replacing every 64B `ld64b`/`st64b` by 4 scalar `ldp`/`stp` ($+3$ insns each: $10 + 104 + 32 + 32 + 18 = 196$ ops / 8 inc $= +73.5$ insns/inc, $+3$/extra probed bucket, $+3$/`tau0` entry) and every 256B `DC ZVA` by 16 `stp xzr, xzr` ($+960$ insns/16 KiB across Phase-0 and Phase-1 tables) gives $\le 2^{124.8305} < 2^{124.84}$ units.
- **Honest scope & disclosed premises**: Analytical classical complexity bound, not an executed attack or practical break of P-256. Disclosed premises: (1) scalar ARMv8.7-A (`-march=armv8.7-a+ls64+lse+rng`, zero SIMD/NEON/SVE), charging 1 unit/insn including `ld64b`/`st64b` (64B), `dc zva` (256B), `ldadd`, and uniform 64-bit `mrs Xd, rndr`; (2) bounded on-chip `16x64B` port FIFOs (`PORT_COL`, `PORT_ROW`, `PORT_YPIPE`, `PORT_BAR`, inside 16 MiB scratch) on a 2D switched grid ($2^{37} \times 2^{36}$ storage, $N_c = 2^{60}$ compute on rows $0..2^{24}-1$, cols $0..2^{36}-1$); (3) Phase-0 pair count (`delta_mine`) and Sidon acceptance (`delta_sidon`) use equidistribution of $x_{\text{mont}}([u]P) \bmod 2^{192}$ and unaligned discrete-log differences (mitigated by $32\times$ oversampling and a 100% deterministic Sidon verifier). Once Phase 0 passes, Phase-1 survival and linear-probing bounds are proved unconditionally from fresh true-random segment scalars and fresh 2-wise affine hash.

## 2. Decoupled Compute/Storage 5-Window LDEC Architecture

Separating compute and storage fits 5-window LDEC tables in flat 64-bit compute RAM while confining table-build work to $N_c = 2^{60}$ nodes, charging **every instruction on all $N_c + N_s$ nodes**:

1. **Compute Tier ($N_c = 2^{60}$ at $(r_0, c_0) \in [0, 2^{24}-1] \times [0, 2^{36}-1]$)**: $14.50\text{ EiB}$ of 5-window LDEC tables for $P_X = 4$ mined 1-word-$\Delta x$ pairs ($M_X = 8$ points $X_0..X_7$): 2 double-pair `tau0` tables (`(51,51,51,51,52)`, $3\cdot 2^{52}$ 64B entries each $= 1.50\text{ EiB}$), 8 `c1` tables (`(51,51,51,51,52)` $= 6.00\text{ EiB}$), and 8 `comb` tables (`(52,51,51,51,52)`, $7\cdot 2^{51}$ entries each, absorbing the 257th bit of `gfp_sqr4_257_p256` into window-4 bit 0 $= 7.00\text{ EiB}$). Partitioned into $N_{\text{coh}} = 2^{50}$ cohorts of $K_{\text{coh}} = 1{,}024$ nodes across $P_F = 4{,}096$ disjoint $X$-families ($M_{\text{fam}} = 8{,}192$ distinct $X$/family). Each segment runs $B_Y = 8{,}192$ steps $Y_{s,j} = Y_{s,0} + j\Delta Y_s$ from true-random $(a_{Y,0}, b_{Y,0}, \Delta a_Y, \Delta b_Y) \in \mathbb{Z}_r^4$ ($n_{\text{seg}} = 2 K_{\text{coh}} B_Y M_X = 2^{27}$ unsigned points $= 2^{26}$ inc/segment), storing each 128B seed round-robin in `SEG_LOG_NODE` ($\le 2^{43} \cdot 128\text{ B} = 1\text{ PiB}$/node; zero PRNG assumption). Scratch (`d01_arr` 1 MiB, `pref_arr` 1 MiB, 8192x448B `Y`-frame ring 3.5 MiB, `inv_out`/code/FIFOs $< 1\text{ MiB}$) fits in 16 MiB. Leader pipelines 6-pkt (384B) `Y`-frames (`cfold[0]=0` pre-zeroed at `+128`) via `ypipe_fwd_p256` (24 insns/$Y$; Y-gen/prep budgeted at $4{,}096$ insns/$Y$ $+ 2.5\times 10^6$ insns/seg).
2. **Storage Tier ($N_s = 2^{73} = 2^{37} \times 2^{36}$ at $(r, c)$)**: Exact $8.00\text{ EiB} = 2^{63}\text{ B}$ at `[2^63, 2^64)` for a Po2 2-slot linear-probing HT ($2^{57}$ 64B buckets/node; $B = 2^{130}$ buckets, $2B = 2^{131}$ slots cluster-wide) $+ 16\text{ MiB}$ scratch. Acyclic 2-hop routing: `ldec_5w_emit_y8_p256` embeds `x6=dst_col` (36b) and `x7=dst_row` (37b); packets flow Compute$(r_0, c_0) \xrightarrow{\text{COL}}$ Relay$(r_0, \text{dst\_col}) \xrightarrow{\text{ROW}}$ Home$(\text{dst\_row}, \text{dst\_col})$. `relay_block16_p256` forwards 16 pkts in 39 insns; `home_block16_p256` uses `extr`+`bfi` indexing (119 insns/16 fast pkts) and branchless `add #64; orr x26` wraparound. Pure storage nodes ($r \ge 2^{24}$) unconditionally sink `PORT_ROW`; relay nodes drain `PORT_ROW` whenever TX credit $< 16$ and flush via `relay_drain1`/`home_drain1` before `bar_quiesce_p256`, guaranteeing deadlock freedom.

## 3. Lazy `[0, 2^256)` Montgomery Arithmetic & Paired Batch Inversion

All hot-path counts in `ledger.py` are **deterministic worst-case (`WC`) counts** verified statically (checking forward-only branches) and dynamically via `a64_sim.py`:

**Lemma 1.** With $p = 2^{256} - 2^{224} + 2^{192} + 2^{96} - 1$, $R = 2^{256}$:
1. *4x4 Lazy MontMul* (`m_mul4_gen` 63 + `m_montred4_lazy` 34 WC): for $a, b \in [0, 2^{256})$, $(ab + qp)/2^{256} < 2^{256} + p - 2 < 2\cdot 2^{256}$; one conditional sub of $p$ on carry keeps output in $[0, 2^{256})$. The 1x4 reduction in `bwd_unpair_y4_p256` likewise stays in $[0, 2^{256})$.
2. *Canonical Inversion* (`gfp_inv_p256`): canonicalizes to $[0, p)$ and computes $a^{p-2} \bmod p$ via an exact **255S + 12M** addition chain using 43-insn `m_sqr4_body` (**23,263 WC** / 22,887 live insns; `0.3559` insns/inc over $B_Y M_X = 65{,}536$).
3. *257-bit Squaring* (`gfp_sqr4_257_p256`, inlined in 72 insns): for any lazy $i \in [0, 2^{256})$, $w_{257} = (i^2 + qp)/2^{256} < 2^{257}$, feeding `comb` with zero canonicalization.
4. *Unrolled Paired Batch-Inv*: Each pair $(X_{2p}, X_{2p+1})$ has $(x_{2p+1}-x_{2p})R \equiv d_{3,p} 2^{192} \pmod p$ ($d_{3,p} \in [1, 2^{64}-1]$). `tau0_y4_p256` computes 4 lazy $d_{01,p}$/Y in **202 WC** (`26.50`/inc with glue); `fwd_pair_y4_p256` accumulates 4 prefix products/Y in **406 WC** (`50.7502`/inc); `bwd_unpair_y4_p256` recovers all 8 lazy inverses/Y in **1,427 WC** (`179.875`/inc with glue).

## 4. Exact 5-Window LDEC Envelope and 68-Bit Slot Encoding

With $i = (x_Y - x_X)^{-1}$, $w = i^2$, $x(X \pm Y) = x_X + (3x_X^2-3)i + (2y_X^2)w \mp (2y_X w)y_Y \pmod p$, fresh uniform 2-wise affine $h(u) = (M_{\text{hash}} u + A_{\text{hash}}) \bmod p$, and $L^\star = \frac{2^{192}}{p} h(x(X \pm Y))$:

**Lemma 2.** `ldec_5w_emit_y8_p256` emits all 8 incidences/Y in **exact branchless 1,929 insns** (`243.125`/inc with 16-insn glue). Ten lookup windows each drop $[0, 1+2^{-12})$, so $L_{\text{base}}^\star - L_{\text{base}} \in [0, 10.003)$; 4-row 7-word Toeplitz drops $[0, 8)$ and `CFOLD[c_z]` drops $[0, 1)$, so $T^\star - T \in [0, 9)$. Thus $\lfloor L_+^\star \rfloor - L_+ \in [-9, +10]$ and $\lfloor L_-^\star \rfloor - L_- \in [0, +19]$; colliding incidences satisfy $|L^{(1)} - L^{(2)}| \le 28 \pmod{2^{192}}$.

Partitioning $L$ into `dst_col` (36b), `dst_row` (37b), `bkt` (57b), `rem62` (62b), each 32B slot stores `(L0, x3, x4, meta)` with `x3=(src_step[67:64]<<60)|src_node[59:0]`, `x4=src_step[63:0]` (exact 68b `src_step` > max $2^{66}$ steps/node), and `meta=(probe_off[15b]<<8)|(x_idx[3b]<<2)|(sign<<1)|1`. Matching `probe_off` (`tst x11, #0x7fff00`) enforces identical `home_bkt` and `L0[63:62]`, so `_home_slow_insert_p256` checks `(L0_new - L0_stored + 28) mod 2^64 <= 56`. Boundary miss $\delta_{\text{bdy}} \le 29/2^{62} + 2^{130}/p < 6.29 \times 10^{-18}$. Adversarial non-candidate slow-path overhead is measured live at `+11` (Slot-0 occ, $K=0$) and `+21`/extra probed bucket ($K \ge 1$).

## 5. Rigorous Mining, Survival, Probing, and Total-Work Proofs

### 5.1 Phase-0 Node-Disjoint Mining & Deterministic Sidon Check
Each compute node generates $m_{\text{node}} = 2^{51}$ points ($M_{\text{mine}} = 2^{111}$) into a temporary 32 TiB/storage-node sub-table (load $0.25$, zeroed before Phase 0 and reclaimed before Phase 1). Exact 1-word-$\Delta x$ match probability $p_{\text{pair}} = q_p((q_p-1)2^{192}+2\text{rem}_p)/p^2$ ($p = q_p 2^{192} + \text{rem}_p$) gives $\mu_p = \binom{N_c}{2} m_{\text{node}}^2 p_{\text{pair}} \approx 2^{29}$ vs. $2^{24}$ required. Under Phase-0 equidistribution ($\mathrm{Var}(C_{\text{pairs}}) \le 2\mu_p$), Chebyshev bounds $\Pr[C_{\text{pairs}} < \mu_p/2] \le 8/\mu_p$. Overlapping pairs $N_{\text{sh}}$ satisfy $\mathbb{E}[N_{\text{sh}}] \le 2\mu_p^2/N_c + \mu_p^2/\binom{N_c}{2}$; deleting both pairs per overlap leaves $\ge C_{\text{pairs}} - 2 N_{\text{sh}}$ node-disjoint pairs, so Markov gives $\delta_{\text{mine}} \le 8/\mu_p + 2\mathbb{E}[N_{\text{sh}}]/(\mu_p/2 - 2^{24}) < 1.888 \times 10^{-8}$. Coordinators **deterministically verify** disjointness of all $N_{\text{diffs}} = P_F M_{\text{fam}}^2 = 2^{38}$ intra-family sums/differences $D_f$ ($\delta_{\text{sidon}} \le N_{\text{diffs}}^2/(2S) < 6.53 \times 10^{-55}$).

### 5.2 Theorem 1 (Filtration-Adapted Survival Bound)
With $S = (r-1)/2$, same-family steps ($1/P_F$) have twins giving hazard $\ge 2 M_{\text{fam}}^2/S$, while cross-family steps ($1 - 1/P_F$) have $D_{f_1} \cap D_{f_2} = \emptyset$ giving full hazard $4 M_{\text{fam}}^2/S$, so $\mathrm{scale}_s = \frac{2^{256}}{2S}(1 - \frac{1}{2P_F})$. On $\mathcal{G}_{t-1} = \{W(V_{t-1}) < 2^{100}\}$ ($\mathbb{E}[W] \le 2^{43} \Rightarrow \Pr[\mathcal{G}_T^c] < 2^{-56}$), second-order Bonferroni losses over $2^{116}$ steps total $\le 2^{-37}$, yielding unconditionally $\Pr[E_t] \le \exp(-u^2\,\mathrm{scale}_s)(1+2^{-35}) + 2^{-56}$ ($u = m/2^{128} \in [0, 4-2^{-17}]$), and $\delta_{\text{miss}} \le 1.1277 \times 10^{-7}$.

### 5.3 Theorem 2 (Elementary Linear-Probing, Size-Bias & `PROBE_CAP` Bounds)
Let $N_I = \#\{x \in X_E : h(x) \in I\}$ for bucket interval $I$ of length $L$. Exact 2-wise bijective affine $h$ gives negative correlation for $x_1 \ne x_2$, so $\mathrm{Var}_h(N_I) \le \mathbb{E}_h[N_I] = L S/B$ unconditionally.

1. **Size-bias**: For uniform $x_0 \in X_E$ landing in $b = b(h, x_0)$, Cauchy–Schwarz with $\mu_0 = S/B \approx 2^{125}$ gives $\Pr_{h,x_0}[A(b)] \le \overline{p}_A + \sqrt{(B/S)\,\overline{p}_A} \le \overline{p}_A + 2^{-62.5}$.
2. **Tail `E_tail(b)` ($\exists W \ge 257: Z([b-W+1,b]) \ge 2W$, cond. on 2 segments $s_1, s_2$)**: Cover $[257, B]$ by 1.1-adic shells $L_m = \lfloor 1.1 W_m \rfloor$, $W_{m+1} = L_m + 1$. Chebyshev ($\varepsilon=0.02$) gives $\sum \Pr[\mathrm{Bad}_{J_m}] < 2^{-118}$. For $W_m < 2^{33}$, 2-wise duplicates sum to $\le \sum T \frac{n_{\text{seg}}^2}{2}(L_m/B)^2 < 3.5 \cdot 2^{-37}$, own-2-seg hits $< 2^{-66}$, Chernoff $< 2^{-102}$. For $W_m \ge 2^{33}$, $Z_{s_1}+Z_{s_2} \le 2^{28} \le 0.03125 W_m$, pairwise-independent $Y_{s,j}$ gives $\mathrm{Var}(Z_s \mid h) \le 2^{14}\mathbb{E}[Z_s \mid h]$ deterministically for every $h$, and $Z_s \le 2^{27}$, so Bernstein yields $< 2^{-116}$/shell (sum $< 2^{-114}$). With size-bias ($< 2^{-80}$), $\Pr[E_{\text{tail}}(b)] \le 5 \cdot 2^{-37} = \text{probe\_tail\_ub}$.
3. **Small clusters ($W \le 256$) & `delta_probe`**: For $W \le 256$, Chebyshev ($\varepsilon = 2^{-35}$) + duplicates + own-seg + size-bias sum to $< 2^{-51}$ (Slot-0) and $< 2^{-45}$ ($\mathbb{E}[K]$ across all $\sum_{W=1}^{256} W$ intervals). On the complement, Hoeffding (1956) & Anderson–Samuels (1967) majorize $k \ge 2W$ tails by $\mathrm{Pois}(2aW)$ with $a = \alpha(1+2^{-35}) < 0.5$ (`W=1..16` exact, Stirling `W >= 17`). Adding $(\text{PROBE\_CAP}+256)\cdot\text{probe\_tail\_ub}$ covers all 256 anchors plus $K \ge 257$; 1,024 upper Riemann bins bound total probing work. Union bound over $\le M_{\max}^2/(2S)$ colliding pairs gives $\delta_{\text{probe}} \le 2(M_{\max}^2/(2S))\cdot\text{probe\_tail\_ub} < 1.17 \times 10^{-9}$.

### 5.4 Failure Budget and Exact Per-Incidence Cost Ledger
False candidates ($\le 60\binom{M_{\max}}{2}/2^{192} < 2^{68.6}$, `< 0.05`/node) use $10^7$ insns/cand Shamir checks. Summing $\delta_{\text{miss}} + \delta_{\text{mine}} + \delta_{\text{sidon}} + \delta_{\text{bdy}} + \delta_{\text{probe}} + \delta_{\text{misc}}(2^{-60})$ gives $\delta_{\text{run}} \le 1.3281 \times 10^{-7}$ and $p_{\text{gate}} \cdot \mathrm{lo}_{\text{run}} \ge 0.39$.

| Component (`ledger.py` exact audit) | Kernel WC / Formula | Insns/inc |
| --- | --- | ---: |
| `tau0_y4_p256` + glue | `(202 + 10) / 8` | `26.5000` |
| `fwd_pair_y4_p256` + seg prologue | `406/8 + 16/65536` | `50.7502` |
| `bwd_unpair_y4_p256` + glue | `(1427 + 12) / 8` | `179.8750` |
| `gfp_inv_p256` (255S+12M, WC) | `(23263 + 64) / 65536` | `0.3559` |
| `ldec_5w_emit_y8_p256` + glue | `(1929 + 16) / 8` | `243.1250` |
| `relay_block16_p256` + glue | `(39 + 4) / 8` | `5.3750` |
| `home_block16_p256` fast + glue | `(119 + 4) / 8` | `15.3750` |
| `_home_slow_insert_p256` (Rayleigh) | `11*S0 + 21*K` (1024 bins) | `3.5122` |
| `ypipe_fwd_p256` + Y-prep + Y-gen | `34/8 + 4096/8192 + 2.5M/2^26` | `4.7873` |
| 5-window table build (`N_c=2^60`) | `build_{tau0,c1,comb}` + 2/ent | `0.0407` |
| `zero_ht_block64_p256` (`N_s=2^73`) | `130 / 16 KiB` (8 EiB) | `4.5736` |
| Phase-0 mine + 32 TiB ZVA + Sidon | `1200*2^111` + ZVA + check/bcast | `0.0206` |
| Barriers + false cands + verify | exact sums | `< 1.6e-8` |
| **Total effective opened-run cost** | **$W_{\text{open}} / \mathbb{E}[\text{inc}]$** | **`534.2905`** |

Gating (`64*(N_S + N_C) + p_gate * W_open`) and dividing by $C = 1{,}000$ gives **$W_{\text{total}} \in [2^{124.5662792625}, 2^{124.5662792628}] < 2^{12457/100} = 2^{124.57}$**.

## 6. Reproducible Supporting Verification

`experiment.py` (stdlib only, $< 2\text{ s}$) executes every active ARMv8.7-A kernel in `field_ldec_p256.s` and `route_home_p256.s` via `a64_sim.py` and verifies: (1) canonical/257-bit Montgomery arithmetic and 255S+12M `gfp_inv_p256`; (2) `tau0_y4 -> fwd_pair_y4 -> gfp_inv -> bwd_unpair_y4` on real mined 1-word-$\Delta x$ P-256 pairs; (3) exact 1,929-insn `ldec_5w_emit_y8_p256` (`[-9,+10]`/`[0,+19]`, 68b `src_step`), `ypipe_fwd_p256`, `zero_ht_block64_p256`, `bar_quiesce_p256`, `build_*_step_p256`; (4) end-to-end 2-hop routing, twin-collision detection, P-256 key recovery, and negative controls (`rem62` diff 29, $2^{64} \to 2^{63}$ wrap, `probe_off`, `PROBE_CAP`); (5) $\mathbb{Z}_{100003}$ disjoint-family diagnostic; and (6) `ledger.py`.
