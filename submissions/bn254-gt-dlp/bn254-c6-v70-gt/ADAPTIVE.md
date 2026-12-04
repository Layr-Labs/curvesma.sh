# ADAPTIVE.md: Pure k = 1 Boole + Wald 3-Gate `O_48` Boot, Deterministic Integer Offspring Caps (`g===1.0`, Pure Markov), Cauchy-Binet Gram L-LA (`exc=0.075`, `W=20`) & Proved `DESCBK`

## 1. Pure k = 1 Zero-Retry Boole + Deterministic Integer Offspring Caps + Wald i.i.d. 3-Gate `O_48` Boot

*(Arithmetic/RAM: `KERNELS.md` §4, `STORAGE.md` §3.5; plan numbers: §§4–5.)*

Production BN254 C6 uses pure `k=1` zero-retry Boole descent (`LB=59.0`, uniform `p0_floor=0.001` on all 64 nodes: 62-row 14-column asymmetric DP `plan59` over exact `cells[1..117]` + `2` `(54.4,59.0)` leaf bottom nodes at `R=76`, `t_run=2^{112}` u) wrapped in unbounded i.i.d. fresh-`e` kept-candidate 48D `O_48` boot retries (Wald's identity), on `MONIC_M1` (`ALPHA_F=-0.995, ALPHA_G=-0.946, ALPHA_BOOT=8.8`), 1-rung T2 Suyama-12 ECM (`TORSION=12, ECM_T2_PAD=0.05, SEPARATION=0.60, MR_ROUNDS=110`), `2.0*psurv512_hi` (`mesh=512, SURV_DM=10.0`), `boot=[170,74,12,1]`, `ea=[3,1200]` (`x_EA=62.4688`), Dickman tail (`kmax=42, nt=280, prec=220`).

### 1.1 Deterministic Worst-Case Offspring Caps (`fractional_offspring_terms = 0`, `v70_det_offspring_ok = True`)

To eliminate **all** conditional offspring-expectation assumptions under first-usable-relation selection, 3-gate boot selection, and reused fixed preprocessing, **every child count in the entire descent recurrence is enforced deterministically by the relation acceptance predicate**:

1. **Zero-Child Bottom Leaves (`(54.4, 59.0)` at `R=76`):** Every accepted bottom-node relation is `2^{54.4}`-smooth with **0** omitted FB primes in `[2^{30}, 2^{54.4})` -> deterministically **`0` children**.
2. **DAG Nodes (`62` rows of `plan59`, 14 columns `[v, B_Q, side, A_u, A_v, i, j, R, 1, A_ug, A_vg, i_g, j_g, k_miss]`):**
   - **LP children `>= 2^{59}`:** Deterministically bounded by exact integer gate caps `<= i, j` (`f`-side) and `<= i_g, j_g` (`g`-side).
   - **Missing-FB children `< 2^{59}`:** The acceptance predicate deterministically rejects any candidate divisible by any omitted FB prime in `[2^{30}, 2^{54.4})` (`0` children `< 2^{54.4}`), AND deterministically rejects any candidate having **`> k_miss`** prime divisors in `[2^{54.4}, 2^{59.0})` across both sides (`k_miss in [5, 20]`, integer column 14). Thus **every** accepted DAG relation — regardless of first-hit scan order or fixed preprocessing `M` — produces **deterministically `<= k_miss`** children in `[2^{54.4}, 2^{59.0})`, charged at worst-case `max(bot_p0) = 0.001` and `max(bot_W)`.
3. **48D `O_48` Boot Root (`boot=[170,74,12,1]`, `K_boot = 34`):**
   - **LP children `>= 2^{59}`:** Bounded **deterministically** by exact 3-gate integer knapsack DP `KNAP-3G` (`fd_bounds.py::boot_gate_knapsack`) taking the worst-case maximum over **every** prime multiset passing Gate-1 (`<=1200`), Gate-1.5 (`<=1000` above `84.4375`), and Gate-2 (`<=580` above `121.4375`).
   - **Missing-FB children `< 2^{59}`:** The boot acceptance predicate deterministically rejects any candidate divisible by any omitted FB prime in `[2^{30}, 2^{54.4})` (`0` children `< 2^{54.4}`), AND deterministically rejects any candidate having **`> K_boot = 34`** prime divisors in `[2^{54.4}, 2^{59.0})`. Thus **every** accepted boot relation produces **deterministically `<= 34`** missing-FB children (`bbc = 34`, `bbp = 34 * 0.001 = 0.034`, `bbw = 34 * max(bot_W)`).
4. **Preprocessing-Independent Worst-Case `g === 1.0` & Pure 1st-Moment Markov Yield Bound (Zero Poisson/Independence Assumption):**
   - On `[2^{54.4}, 2^{59.0})`, the peeling-absence probability is replaced by the **preprocessing-independent worst-case `g === 1.0`** (`G_HI_ONE_ON=True`: **100%** of primes in `[2^{54.4}, 2^{59.0})` are counted against the integer cap `k_miss` / `K_boot`, completely independent of the fixed preprocessing `M`).
   - Let `M_hi >= 0` be the total number of prime divisors of a smooth candidate in `[2^{54.4}, 2^{59.0})`. By **linearity of expectation and 1st-moment Markov's inequality** — requiring **zero** independence between primes, **zero** Poisson assumption, and **zero** variance assumption — the fraction of smooth candidates rejected by the deterministic cap predicate `(M_lo >= 1 or M_hi >= k + 1)` is bounded unconditionally by:
     `Pr[M_lo >= 1 or M_hi >= k + 1] <= E[M_lo] + E[M_hi] / (k + 1)`.
   - At boot (`N = N_LP * N_smooth`), dividing out LP factors `>= 2^{59}` can only reduce the `2^{59}`-smooth cofactor (`u_smooth <= u`); `verify_v70_det_offspring` verifies live that `kappa_rho(u, t)` is monotone increasing in `u` across `u in [2, 40], t in [0.92, 1.0]`, so evaluating `E[M_hi]` at full unreduced norm `m` is strictly conservative.
   - Because **zero** fractional offspring terms appear anywhere in the recurrence (`fractional_offspring_terms = 0`), Boole's union bound (`P(tree fail) <= Phi_tree <= 0.472950 <= 0.60`, `c_det_one = 397.0` slots, **`E[runs/log] <= 1/(1 - Phi_tree) <= 1.897351 <= 2.50`**) depends **only** on `H5` (per-slot no-usable-relation failure probability `P(M=0|slot) <= max(0.001, (1+0.5*mu)^{-1})`) and **never** on any conditional offspring law!

### 1.2 Wald i.i.d. Fresh-`e` Kept-Candidate 3-Gate `O_48` Boot (`boot=[170,74,12,1], ea=[3,1200]`)

- Each attempt draws uniform `e in [0,r-1]`, runs 48D pure-integer L2-LLL on the certified `O_48` integral order (`boot_dp.py::verify_o48_order_and_l2`, `ok=True`, `disc_log2=269.02549`, Rouche bound `ng_hi=2,113` b covered by 40-prime exact CRT `2,159` b, `univ_boot_o48_wc_ir_int = 599,446,800,000 <= 600e9 = FIX_LLL`; `part="boot_dp"` passes live), keeps `O_48`-admissible vectors (`77.566/1608` mean, `K_min=53`, `19,857` norms in `boot_dp.b85`), batch-stripped `<= 2^{62.4688}` (Gate-1 early abort `> 2^{1200}`, Gate-1.5 1-rung T2 ECM to `b_mid1=84.4375` abort `> 2^{1000}`, Gate-2 1-rung T2 ECM to `b_mid2=121.4375` abort `> 2^{580}`, full ECM to `n_A=144.5625`, plus deterministic `<= 34` prime cap in `[2^{54.4}, 2^{59.0})`). Only DF root `P` (`<= 2^{59.9976}` B, peak `<= 2^{62.9976}` B `< 2^{64}` B) is retained; Step B (`<= 2^{57.959}` Ir, charged `2^{59}` Ir) is deferred past Gate-2.
- **Explicit Population-Space Boot Premises (`H-EB0`, `H-EB0-3G`, `H-EB1`, `H-EB2`, `H-EB3`):** Expectations over uniform fresh `e ~ Unif([0, r-1])` and independent ECM coins (`ALPHA_BOOT = 8.8`, `BA = 2.0`, `D2 = 2.0`):
  - **`H-EB0`:** `E_e[sum_i 1{Gate-1 pass(v_i)}] <= E_e[sum_i 2.0*psurv512_hi(m_i-10)]` (exact small-prime survivor factor `0.6710+-0.0045`, `+3SE=0.6845 <= 2.0 <= 4.190/2`).
  - **`H-EB0-3G`:** `E_{e,ECM}[sum_i 1{Gates 1, 1.5 pass}] <= E_e[sum_i At15(m_i)]` (`b_mid1=84.4375, tau15=1000.0`, `3.225e-6`/lattice) and `E_{e,ECM}[sum_i 1{Gates 1, 1.5, 2 pass}] <= E_e[sum_i At2(m_i)]` (`b_mid2=121.4375, tau2=580.0`, `6.278e-9`/lattice), via exact joint Dickman-band convolution `fd_bounds.py::joint_u2` (`boot_2gate_mono=True`, `part='boot_joint'`).
  - **`H-EB1`:** `E_{e,ECM}[U(e)] >= c_st_min * E_e[E(e)] / BA` (`BA=2.0`; small-prime factor `1.0394+-0.0090`, `-3SE=1.0125>=1.0`, exact NL `1.0439+-0.0079`, `-3SE=1.0202>=1.0`; exhaustive `boot_mini` `u=-3,5` 95% CI LBs `>=0.50`).
  - **`H-EB2`:** `E_{e,ECM}[C(U(e),2)] <= c_st_min * 2^{30} * E_e[Q(e)]`, relative pair loss `1.100e-4 << 1`.
  - **`H-EB3`:** Over `256` i.i.d. 48D `O_48` lattices (`boot_dp.b85`, `CV_E=0.2477, skew_E=+0.095`, `CV_W=0.0249, skew_W=+0.067`), `E_e[E]>=E_bar-3SE_E`, `E_e[Q]<=Q_bar+3SE_Q`, `E_e[W_att]<=W_bar+3SE_W`, `E_e[K]>=K_bar-3SE_K`, giving `p_boot >= 4.5444e-15` (`BA=4.0` -> `77.530680`, `4x`-surv -> `77.471543`).
- **KNAP-3G (`fd_bounds.py::boot_gate_knapsack`):** Exact 3-gate band-split integer knapsack DP enforcing Gate-1 (`<=1200`), Gate-1.5 (`<=1000` above `84.4375`), and Gate-2 (`<=580` above `121.4375`) on accepted boot roots (zero new premises, `boot_gate_knapsack_ok=True`).

## 2. Empirical Diagnostics (`{"part": "diagnostics"}`, `6/6` PASS, `< 300 MB` RSS)

1. **`MONIC_M1` Miniature (`u=5, p=27631, r=27481`):** 100 matched-`q` ideals (`q>1024`) + 6 live replays (2 two-hop depth-2 chains): `0/100` zeros vs `19.80` summed bounds, Fano `<=1.50`, H5-W `0.9763<1.00`, `prod_mu_cons_over_mod_min>=1.5`, `true>=2.5`.
2. **24 Production Special-q + 24 Boot 12D Lattices:** Bareiss `9/10` reduced live (`q in [2^{65},2^{212}]`), `3,456` boot candidates gated (`0` fails), `cf`/`cg` sextiles below `QBINS`.
3. **Quadratic-Tower Analogues (`u=13, 2`):** `0/224` zeros (`u=13`), 64 live strict-`k=1` roots + 9,870-root dataset (`u=2`, `pooled_oe_fail=0.7935<0.85`).

## 3. L-LA via Unconditional Cauchy-Binet Gram Operator (`exc=0.075`, `W=20`, Zero `H-trim`, `_seg_mont4_cios=162<=167` Ir)

9-scale `2^{20}..2^{28}` `W=20` `H3` ladder at `(64,64), exc=0.075, TEXC_REL=6.0e-6` (`nf=371.00, ng=461.68`, 50/50 zero-loss, `min_ncols_28=67>=50`, `max avg_w<=20.00<=20.5`, `max N_sw_U_28<=6.266e-6<8.0e-6`, peel `exc_crit=0.070328<0.075`, `surplus_u>=6.703e-5`, `h=0.997327`) yields unmodified `M` (`0` dropped rows) with `NU_SW_CAP=NU_L_CAP=8.0e-6`, `K5_CAP=11.20`, `TAB_R_CAP=1.00`, `NC_CAP=5.0e-7`. BW runs on `M_gram = M_prod^T D_alpha M_prod in F_r^{c_live x c_live}` (`c_live<=2^{36.0459}`, `LA_MONT4_IR=167` backed by Clang-compiled live-emulated `_seg_mont4_cios=162<=167` Ir in `kernels_pt.s`, `bw=(640,40)`, `mem_1own<=2^{59.5664}` B) -> **`la<=2^{72.021648105}`, `gen<=2^{66.652564711}`**.

## 4. Plan-Dependent Numbers & KNAP-3G (`proof.md` §§4, 9)

Bottom-up Lagrangian DP `plan59` (`62` 14-column rows over `cells[1..117]` + `2` `(54.4,59.0)` leaf bottom nodes at `R=76`, uniform `p0_floor=0.001`, `bot_mu>=(2765.61, 2546.31)`, `bot_p0=(0.001, 0.001)`, `BA=2.0, D2=2.0`, `KNAP-3G`, `DET_MISS_ON=G_HI_ONE_ON=BOUND_CELL_Q2_ON=True`, `K_boot=34`): `boot=[170,74,12,1]`, `ea=[3,1200]`, `mu_min>=500.05>=500`, `p0_max<=0.003984<=0.005`, `Phi_tree<=0.472950<=0.60`, `E[runs/log]<=1.897351<=2.50`, `boot_prob>=4.5444e-15`, `boot_root_bytes<=2^{62.9976}` B `<2^{64}` B, `bbw<=4.3314e+25, bbp=0.034, bbc=34`, `w_dag_one<=7.8370e+26`, `c_det_one=397.0`, **`two_logs<=77.246926148`**, claim **`<=77.480127817`**.

## 5. DESCBK & Line-Bound Kernel (`verify_descbk_constants`, `verify_v70_bound_and_mont4`, `part='descbk'`)

|Constant|Typed|Now (Proved)|Live Proof|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|10.6|Verbatim 9-op `tbnz` `desc_sieve_hit` (`9`) + `C_LAT_APPLY` (`1.26`) `=10.26<=10.6`|
|`SCAN`/`ZERO`|2.0 / 0.25|13/64 / 10/256|Live-emulated `desc_scan8_u8` (`13/64`), `desc_zero16` (`10/256`)|
|`BOUND_CELL`|24.0|`4.5+30/(0.70*sqrt(R))`|Live-emulated `_desc_bound_q2_line8` (`4.375<=4.5` Ir/cell, `max_ov=26.5<=30`, exact `theta_3^{11}/theta_3^{12}>=0.70958>=0.70` for `R=9..117`)|
|`PAIR_SETUP`|7.7088e7|20,300,000|`univ_pair_setup_p59_ir_int=20,297,092` (2-stage `1/2->3/4` Bareiss LLL)|
|`IDEAL`|2^{26}|2^{24}|`6 * 215 * 45 * mul_L(4) = 16,602,300 < 16,777,216`|
|`FIX_LLL`|2^{40}|600,000,000,000|`univ_boot_o48_wc_ir_int=599,446,800,000` (48D `O_48` pure-int L2-LLL, `verify_o48_order_and_l2=True`)|
|`OMEGA_BITS`|16|20|`tdiv20` strips all `82,025` primes `<=2^{20}`|
