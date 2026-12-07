# ADAPTIVE.md: Exact 2-Core Volterra Pure Leaves, Unified `[47.5,59.0)` `NB(1)` Thinning, 6D+6D Sieve & Zero-Abort `B[0..3]` 9-Gate Boot (`BA=4.0`, `BOOT_ALPHA_G=0.0`)

## 1. Exact 2-Core Buchstab-Dickman Leaves, Unified `[47.5,59.0)` Thinning & Zero-Abort `B[0..3]` 9-Gate Boot

Pure `k=1` Boole descent (`LB=59.0`, `p0_floor=0.001`, **708 nodes**: 248-row `1`-bit `L_top=183` `plan59` over `cells[2..117]`, **184 thinned `0.1`-bit `BOT54` leaves** on `[54.4,59.0)->54.4`, and **276 thinned `0.1`-bit pure 1-hop `2-core(<q)` leaves** on `[47.5,54.4)`, `t_run=2^{112}` u) wrapped in unbounded i.i.d. fresh-`e` **zero-abort `B[0..3]`** 9-gate boot (Wald, `BA=4.0`, `BOOT_ALPHA_G=0.0`), `MONIC_M1` (`ALPHA=-0.995/-0.946` for sieve/DAG), 1-rung T2 ECM (`SEPARATION=0.60`), `2.0*psurv512_hi`, `boot=[174,87,13,1], ea=[2,1320]` (`x_EA=61.3958`):

1. **Complete Removal of Hardcoded `.4` & Exact Conservative Volterra 2-Core Smoothness (`[47.5,54.4)`):**
   - For `D>=544`, `G===1.0` (`G_HI_ONE_ON=True`); for `D<544`, `G_s(E)=exp(-M_s(E)(1-peel_h))` uses TRUE `B_main=65.0` and TRUE `peel_h=0.998208` (`zero_hardcoded_p4=True` verified live in `verify_h5c_omitted_incidence()`).
   - Every omitted prime `q in [47.5,54.4)` descends in **one pure hop** directly into the Stage-1 2-core below `q` (`cut=O_a<q`, ZERO children, ZERO recursion). The probability that a random `m`-bit integer is `B`-smooth with every prime factor in the 2-core obeys `m*rho_w(m)=int_0^{min(m,B)} w_s(t)*rho_w(m-t) dt` with `w_s(t)=1-G_s(t)`. `c6_adaptive.py::build_rho_w_table` (`step=0.1`) computes conservative Riemann lower/upper bounds `P_lo<=rho_w<=P_hi` (`P_lo` uses upper-endpoint `w_lo` and left-endpoint `P_lo[k-j]`; `P_hi` uses lower-endpoint `w_hi` and right-endpoint `P_hi[k-j-1]`). `BP_w` divides `P_hi` (numerator) by `P_lo` (denominator). Verified live in `verify_volterra_and_nb1_thinning()`: (i) exact bracketing `P_lo<=M.rho<=P_hi` for `w===1` (`m=100..500`, `lo/ex=0.9675..0.9984`, `hi/ex=1.0016..1.0335`); (ii) real-integer 2-core test (`N=2^{20}, B=128`, `34,612` smooth integers, `obs=0.46181>=pred=0.46101`, `ratio=1.0017`).
2. **Unified `[47.5,59.0)` `NB(1)`-Thinned Leaf Check (`K_try=16`, `-1e-9` Shared-Prime Exclusion):**
   - Every `plan59` node (`248` rows, `mu_min=500.98>=500`, `p0_max=0.00398<=0.005`) and `boot` checks `<47.5` membership (free bitmap, `boot_miss=0.00387`) and descends omitted `[47.5,59.0)` primes (pure 1-hop leaves on `[47.5,54.4)`, exact `use_true_cut=True` 2-hop `BOT54` leaves on `[54.4,59.0)->54.4`, with separate optimal radii for DAG vs boot) **before committing to `>59.0` `plan59` children**.
   - **Assumption-free bounds:** Boole union `surv=max(0,1-Es-qv-1e-9)`, conditional failure `q_cond=(qv+1e-9)/(1-Es)`, exact Poisson-Gamma `NB(1)` thinning (`max_err=2.78e-16`) + `K_try=16` cap `p0=max(0.001,1/(1+0.5*mu))+q_cond^{16}`, Wald work `W_leaf=(wv/(1-Es))/(1-q_cond)`. Removing `BOT54` from `Phi_tree` cuts **`Phi_tree<=0.1351<=0.60`**, `c_det<=74.0`, **`E[runs/log]<=1.1562<=2.50`**. **H-ECM/H-SEP:** `1,096` targets / `939,726` intervals (`min_iv_ratio=1.005368`).
3. **Zero-Abort `B[0..3]` (`K_TRY=4`) 9-Gate Boot (`[174,87,13,1]`, `C_LLL_EB=1.56B`, `BOOT_ALPHA_G=0.0`, `BA=4.0`):**
   - **Uncapped Bareiss LLL (`P(Abort)===0`, `H-EB3`):** Uniform `e in [1,r-1]` runs uncapped `11/40->9/10` Bareiss LLL (`FIX_LLL=41B>=40,692,920,651`). Exploratory empirical mean-work premise `E[lll_ir]<=1.56B=C_LLL_EB` (`H-EB3`) is backed by `4,096` production runs (`mean=1.0561B, max=1.1087B`, `[0,41B]` `delta=1e-9` envelope `1.5579B<=1.56B`).
   - **Short Basis Prefix `B[0..3]` (`K_TRY=4`):** Evaluates the first 4 reduced basis vectors (`10,539` kept primitive distinct-norm candidates across `4,096` lattices, `mean_k=2.573`, `CS=1.967B` Ir). Across all `10,410` within-lattice pairs, **`0` pairs share a prime above `2^{16}`**, `pair_moment_k008_within=1.0063+-0.0238` vs `between=0.9999`, and `boot_dp_pair_loss=0.000004`.
   - **9-Gate Cascade (`BOOT_SG_ON=True`, `BOOT_ALPHA_G=0.0`, `BA=4.0`):** Gate-1 (`<=1320` at `x_EA=61.3958`), 8 intermediate 1-rung T2 ECM gates `(12,1278),(19,1215),(23,1133),(40,958),(46,857),(62,606),(73,466),(76,339)`, final ECM to `n_A=163.2188` (`<=13` A-primes, `<=1` B-prime `<=2^{174}`), deferred Step B (`<=2^{58.074}`, charged `2^{59}` Ir). `H-EB1` is declared directly on count-restricted 9-gate `E_use(N)` at `BA=4.0` (`BOOT_ALPHA_G=0.0`, discarding `+1.334`b measured small-prime excess). Corroborated by `4,096` production lattices (`fm=1.087, nl=1.078`), `512`-lat `1711`-bit `s(16,20]` audit (`0.9783`), `boot_mini5a/5b` (`14,784` lats), and `part="boot_evidence"` (`5/5` PASS).

## 2. Empirical Diagnostics (`{"part": "diagnostics"}`, `7/7` PASS)

1. **`MONIC_M1` Miniature (`u=5, p=27631, r=27481`):** 100 matched-`q` ideals + 6 live replays (`0/100` zeros, Fano `<=1.50`, `prod_mu_cons_over_mod_min>=1.5`).
2. **24 Production Special-q + 24 Boot 12D Lattices:** Bareiss `9/10` reduced live (`q in [2^{65},2^{212}]`), `3,456` boot candidates gated (`0` fails).
3. **Quadratic-Tower Analogues (`u=13, 2`):** `0/224` zeros (`u=13`), 64 live strict-`k=1` roots + 9,870-root dataset (`u=2`, `pooled_oe_fail=0.7935<0.85`).

## 3. L-LA via Cauchy-Binet Gram Operator (`(65.0,65.0)`, `exc=0.0312`, `W=14`)

Zero-skip 9-scale `2^{20}..2^{28}` `W=14` `H3` ladder (`82/82` zero-loss, `min_ncols_all=5>=3`, `min_ncols_28=80>=50`, exact floor-subtracted `S(x)=TEXC_REL+A/x^beta` `max_rel_fit_err=0.1067<0.15`, peel `exc_crit=0.029653<0.0312`, `h=0.998208`) feeds unmodified `M` (`0` drops, `NU_SW=NU_L=3.5e-6`, `K5=11.20`, `W_ROW=20.5`, `TAB_R=1.00`, `NC=5.0e-7`) to `M_gram=M_prod^T D_alpha M_prod` (`RANK-BRIDGE.md` §1; `LA_MONT4_IR=167>=162`, `bw=(384,24)`, `mem_1own<=2^{60.8095}` B).

## 4. Plan-Dependent Numbers (`proof.md` §§4, 9)

`708` nodes (`248` `plan59` + `184` `BOT54` + `276` `[47.5,54.4)` pure 1-hop leaves), `p0_floor=0.001`, `BA=4.0, D2=2.0, BOOT_ALPHA_G=0.0`: `plan59` `mu_min=500.98>=500`, `p0_max=0.00398<=0.005`, `Phi_tree<=0.1351`, `E[runs/log]<=1.1562`, `c_det<=74.0`, `boot_miss=0.00387`, `boot_thin_q=0.1647`, **`two_logs<=2^{74.697885655}`**, claim **`<=2^{75.701497068}`**.

## 5. DESCBK: Six Proved Descent Constants (`part='descbk'`)

|Constant|Typed|Proved|Live Proof|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|6.17|`+ls64 ld64b` `desc_sieve_hit8` (`34/8+1.26=5.51<=6.165=C_LAT_LEAF+PT_FB_EXC<=6.17`, `9/9` live `0` errs)|
|`SCAN`/`ZERO`|2.0 / 0.25|43/256 / 34/1024|4x `desc_scan8_u8`, 16x `desc_zero16`; Citardauq `_desc_bound_q2_line8` (`0.21875+148/(0.7087*R)`) + `6D+6D` `K=64` prefix-bucket sieve (`verify_desc_b1_6d6d`, `25,880` hits)|
|`PAIR_SETUP`|7.7088e7|8,417,000|`univ_pair_setup_p59_ir_int=8,416,539` (8-stage `9/32->3/4` Bareiss)|
|`IDEAL`|2^26|2^24|`6*183*45*mul_L(4)<16,777,216`|
|`FIX_LLL`|2^40|41B (WC) / `C_LLL_EB=1.56B` (`H-EB3`)|`univ_boot_wc_ir_int=40,692,920,651<=41B`; `H-EB3` `E[lll_ir]<=1.56B` (`4,096` runs `mean=1.0561B, max=1.1087B`)|
|`OMEGA_BITS`|16|20|`tdiv20` (`82,025` primes `<=2^{20}`, `1,096` ECM targets)|
