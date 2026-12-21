# ADAPTIVE.md: Additive `<=4`-Rung Nested-Ball Telescoping, Zero-Abort 3-Gate Boot & `DESCBK`
## 1. Additive Nested-Ball Descent (`telescoping_bn254.py`), `[54.4,59.0]` & 3-Gate Boot

Zero-retry Boole descent (`LB=59.0`, `p0_floor=0.001`, 1,036 nodes: 944-row `0.25`b `L_top=175` `plan59` over `cells[2..117]` + 92 exact `0.1`b leaves `[54.4,59.0]->54.4`, `TELESCOPING_ON=True`, `DESC_B1_6D6D_ON=True`, `t_run=2^{112}` u) inside unbounded i.i.d. fresh-`e` zero-abort `B[0]`-only 3-gate boot (Wald, `BA=4.0`, `BOOT_ALPHA_G=0.0`, `MONIC_M1` `ALPHA=-0.995/-0.946`, 1-rung T2 ECM `SEPARATION=0.60`, `2.0*psurv512_hi`, `boot=[175,91,13,1], ea=[2,1320], x_EA=61.4167`):

1. **1,036-Node Additive Nested-Ball DAG (`p_descent_fail=0`):** `mu_min>=526.23>=500`, `bot_mu_min>=1926.34>=1500`, `p0_max<=0.003857<=0.005`, `Phi_tree<=0.502466<=0.529`, `E[runs/log]<=2.009914<=2.12`, pre/post-norm gates, `tdiv20`:
 - **Additive Telescoping Theorem:** Each node fixes nested radii `2<=R_1<...<R_K<=104` (`1<=K<=4`) on its single `9/10`-reduced basis `B_q`, halting at the first valid split. Band-2 sieve rungs satisfy `35<=R_k<=104` (`desc_b2` domain); `R_k<35` uses det. Bernstein remainder trees (`BK+U_{R_k}*Dl_bt+Dn*Dm`, zero Band-2 sieve).
   1. *Rung 1:* Unconditional (`1_{E_0}===1`), exact mean `E[W_1]`.
   2. *Fallback rungs (`k>=2`):* Execute only on `E_{k-1} subseteq {Rung k-1 failed}`, so `P(E_{k-1})<=q_{k-1}` by monotonicity (zero cross-rung independence, no `q_i*q_j`). Three pointwise meters `Ba_cap=min(U_{R_k},ceil(Ba_exp+max(4000,2000*sqrt(2*Ba_exp))))`, `Dn_cap` (same), and `SH_CAP=4.0*SIEVE_HIT=160.0` Ir/hit bound executed work by det. `W_k^det`, giving `E[W_node]<=E[W_1]+sum_{k=2}^K q_{k-1}W_k^det` (zero conditional-work transfer).
   3. *Failure/cap tail:* `p_0=max(0.001,(1+0.5*mu_K)^{-1})+q_{cap,K}`. Cantelli (`F<=2`, `H5`) bounds `Ba_cap`/`Dn_cap` overflow `2*mu/(2*mu+Delta^2)<=2.5e-7` each; `sigma_B2^2<=1.0` bounds Band-2 overflow `q_b2=1/(1+120^2)<=6.945e-5`.
 - **`H5`/`H5-W`:** Dispersion `F=Var/mu<=2` gives `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})` and cap tails `<=2.5e-7`; gated candidates `<=2.0*psurv512_hi` (`H5-W`).
 - **`H5-C`:** `G_HI_ONE_ON=True` sets `G===1.0` on `(54.4,59.0]`, resolved explicitly by `BOT_SUBBINS_ON=True` (92 `0.1`b leaves, `part_err=0.00e+00`, `bot_mu_min>=1926.34`, `bot_p0_max<=0.001108`). Below `54.4`b (`2^{47.60}` `C_6`-orbit cols, `5.86x` overdetermined by `2^{50.1514}` rels, `0` dropped), `log_reconstruct` (`<=2^{44.512980575}` u) applies bounded-weight Cavallar multi-merge reconstruction under `H5-C` envelope `exp(-0.6*M(E))` (`verify_h5c_omitted_incidence`: finite-scope only; 6 smooth regimes `obs/pred_g1<=0.9861`; 500 peeled descents `799->707`, `227->317` back-sub, `500/500` accept, `obs_omit=0.0940`, `3SE<=0.1332<0.2546`).
 - **`H5-B2` (`part="desc_b2"`):** Zero Stage-4 `H-PT`; `p in (2^{p_1},2^{59}]`, `R in [35,104]`. Pullback `c=B_q h_p mod p` (`|q|<=2^{175}`), 13-stage `23/25` Bareiss 12D LLL (`15,370,406<=15.45M` WC incl. `51,190` Ir setup) + `DFS_FIXED=10.5M` (`PAIR_SETUP=25.95M`), `kernels_v32.s` Q32/Q38 FP DFS (`FP_CL=[24..95]`, `1,960` Ir/node, `pos/neg EMIT9` + `desc_apply_neg`, `8.272<=9.0=LEAF_IR`). `B_q mod p in GL_12(F_p)` yields Mertens `db/b`-weighted mean `<=SIEVE_HIT=40.0` and variance `<=sigma_B2^2=1.0`, corrob. in `verify_descent_b2_fp_dfs` (`2,671` pts, `70` exact nodes, `0` errs, `core ub3=26.69`, Mertens `geom/hybrid ub3=30.76/29.41`, `peak/hi=34.12/36.03`, `dense ub2_95=37.00, geom_ub3=30.31`, `u=+5` boot/d2 `9.09/16.19`) and `verify_telescoping_schedule` (`20` `<=175`b `sq` bases x `28` bins: `ideal_root_errs=0`, `mean=27.5343`, `max=29.0321<=40.0`, `var=0.730652<=1.0`).
 - **D1 (`fd_bounds.py`, `part="d1"`):** cum. `r_5` (`N5(58^2)=3,455,925,421`, `N5(117^2)=115,410,536,595`), `ROW_IR=448`, max ratio `0.6662340951` at `R=4` (`25,880` hits, `118` cases). **H-ECM/H-SEP:** `1,162` targets / `1,151,377` intervals (`min_iv_ratio=1.005403`).
2. **Zero-Abort `B[0]`-Only 3-Gate Boot (`[175,91,13,1]`, `sc=2` `KNAP-SG`, Zero `H-EB2`):**
 - **Uncapped LLL (`P(Abort)===0`) & `H-EB3`:** Det. `11/40->9/10` Bareiss LLL (`FIX_LLL=41B>=40,692,920,651`). Wald uses `E[W_1]` only; `H-EB3` declares `E[lll_ir]<=1.56B=C_LLL_EB` (`N=4,096` MT19937 `20261123+j` runs: `mean=1,056,116,551.3, std=14,242,570.7, min=1,004,611,405, max=1,108,732,594`; Maurer-Pontil `delta=1e-9` `[0,41B]` envelope `1,557,899,463.3<=1.56B`, PRNG surrogate only).
 - **Zero post-selection (`v=B[0]` only):** `O_h`-primitive `4,028/4,096=98.3398%` (`128/160`b), else skip (`68/4,096`); `kept_pairs===0`, `boot_dp_pair_loss===0` (`H-EB2` elim.), `CS=1,762,375,232<=1.763B` Ir, `E[W_trial]<=2^{32.00}` Ir.
 - **3-Gate cascade (`BOOT_3GATE_ON=True, BOOT_SG_ON=False`):** Gate-1 (`<=1320` at `x_EA=61.4167`), ECM gates `(24,1100.0)` (`88.0`b) and `(60,640.0)` (`131.5`b), final ECM to `n_A=168.9583` (`#A<=13, #B<=1<=2^{175}`), Step B deferred (`<=2^{57.998}`, charged `2^{59}` Ir).
 - **Boot premises:** `H-EB0`/`H-EB0-3G`: `2.0*psurv512_hi` + `joint_u2`/`df_sg` (`boot_2gate_mono=True`, `boot_dp_surv_exact_nl=1.0727+-0.0150`, `margin=2.7912>=1.0`). `H-EB1` (`BA=4.0, BOOT_ALPHA_G=0.0`): `E_use(N):={P_1<=2^{175}, N_{>61.4167}<=2^{1320}, N_{>88.0}<=2^{1100}, N_{>131.5}<=2^{640}, #A<=13, #B<=1}`; `P(E_use|prim,m)>=(1/BA)*P_df_sg(E_use;m)` (`df192/df96>=1.366x`; MC `4,000` `1.928..2.116`).
 - **Corroboration (`boot_dp.b85`, `boot_s16.b85`, `part="boot_dp"/"boot_evidence"`):** (1) 4,096 `B[0]` lattices: `mean_k=0.9834, mean_s16=16.4681+-0.1817` (unif `15.1721`), `fm=1.0815+-0.0182` (`3SE LB=1.0270`), `fm_nl=1.0768+-0.0165` (`3SE LB=1.0273`), `boot_prob>=8.4715e-17`, `prod_lll_eb_replay` `0` errs. (2) `prod_s20_512_audit` (`498/512` prim., `0` errs): `s(16,20]: 4.4929+-0.4221` vs `4.5926+-0.3816` (`ratio=0.9783`, `p<=2^{20}` only). (3) `boot_mini` (60/u) + `matched_3g_accept_audit` (`600/600`): `u=-3` (`30/30, mod=29.84, 1.0053`, 95% CI `[0.6681,1.3735]`); `u=+5` (`12/16, mod=17.10, 0.7019`, 95% CI `[0.3529,1.1523]`), both LBs `>1/BA=0.25` (miniature-scoped).
 - **Exact `sc=2` `KNAP-SG`:** `fd_bounds.py::boot_gate_knapsack_sg` (`floor(2*I)`, `floor(2*tau)`, `ok=True`).

## 2. Diagnostics (`part="diagnostics"`, `8/8` PASS)

1. `verify_telescoping_schedule`: 1,036 nodes, `1<=K<=4`, sieve `R in [35,104]`, `20/20` `sq` x `28` bins (`ideal_root_errs=0, mean=27.5343, max=29.0321<=40.0, var=0.730652<=1.0`).
2. `MONIC_M1` min. (`u=5, p=27631, r=27481`): 100 `q`-ideals + 6 replays, `0/100` zeros vs `19.80`, Fano `<=1.50`, H5-W `0.9763<1.00`, `prod_mu_cons_over_mod_min=1.58>=1.5`.
3. 24 prod. `sq` (`q in [2^{65},2^{212}]`) + 24 boot 12D lattices: `9/10` reduced, `3,456` boot cands (`0` fails).
4. Tower analogues (`u=13,2`): `0/224` zeros (`u=13`), 64 strict-`k=1` + 9,870-root set (`u=2`, `pooled_oe_fail=0.7935<0.85`).

## 3. L-LA & Plan Summary (`proof.md` §§3, 5)

9-scale `2^{25}..2^{33}` `W=13.0<=19.5=W_ROW`, `exc=0.00880, TEXC_REL=2^{-22}` (`48/48` zero-loss, `surplus/texc=1.0000`, `peel exc_crit<=0.008250`, `beta=2.048`, `NU_SW=NU_L=3.3e-7`, `K5=10.40` `TG-CSR`, `TAB_R=1.00`, `NC=2.3e-8`, `LA_MONT4_IR=167>=162`, `bw=(256,32)`, `mem_1own<=2^{59.3497}` B). Plan: `boot_root_bytes<=2^{61.9456}` B, `bbw<=4.5152e23, bbp<=0.012452, bbc<=11.612`, `two_logs<=2^{74.456886125}`, claim `<=2^{73.827029947}`.

## 4. DESCBK (`part="descbk"`)

|Constant|Typed|Proved|Evidence|
|---|---:|---:|---|
|`SIEVE_HIT`|64.0|40.0 / `SH_CAP=160.0`|Zero Stage-4 `H-PT`; 13-stage `23/25` Q32/Q38 FP DFS (`leaf=9.0>=8.272`, `desc_b2` `30.76/29.41`, `var=0.730652<=1.0`)|
|`SCAN`/`ZERO`|2.0/0.25|43/256 / 34/1024|`desc_scan8_u8`, `desc_zero16`, `_desc_bound_q2_line8` (`0.21875+148/(0.7087*R)`)|
|`PAIR_SETUP`|7.7088e7|25,950,000|`15,370,406<=15.45M` (13-stage Bareiss `15,319,216`+`51,190` pullback/`modinv_ir=10,522`/Q32 setup)+`10.5M DFS_FIXED`|
|`IDEAL`|2^26|2^24|`6*215*45*mul_L(4)=16,602,300<16,777,216`|
|`FIX_LLL`|2^40|41B / `1.56B` (`H-EB3`)|2-stage `11/40->9/10` (`40,692,920,651<=41B`; `_bareiss_swap_gen` `28,998,985,006`); `H-EB3` `4,096` runs `mean=1.0561B, max=1.1087B, env=1.5579B`|
|`OMEGA_BITS`|16|20|`tdiv20` (`82,025` primes `<=2^{20}`, `1,162` ECM targets)|
