# ADAPTIVE.md: Single-Threshold `1LP` Sieve-Ball Wald Boot (`R=80`), 12-Root Theorem & Proved `DESCBK`

## 1. Pure k=1 Boole + Wald Single-Threshold `1LP` Sieve-Ball Boot (`R=80`) & 46-Bin `[54.4,59.0]`

Pure `k=1` Boole descent (`LB=59.0`, `p0_floor=0.001`, **1,036 nodes**: 944-row `0.25`-bit `L_top=175` `plan59` over `cells[2..117]` + 92 `0.1`-bit bottom leaves `[54.4,59.0]->54.4`, `t_run=2^{112}` u) wrapped in an unbounded i.i.d. fresh-`e` **Single-Threshold `1LP` Sieve-Ball Wald Boot** over `B_{12}(80)` (`U[80]=45,900,097,950,907,999,286,464`, `M_CAP=1812`, `S_min=770`, `tau=1042`, `x=146.0`, `A=175.0`, `A3=112`, **`D2=3.0`**, **`BA=4.0`**, **`C_2=4.0`**, **`p_amgm=0.95`**, `MONIC_M1` `ALPHA=-0.995/-0.946`, 1-rung T2 ECM `SEPARATION=0.60`):

1. **Zero-Retry `k=1` DAG (`p_descent_fail=0`):** 1,036 nodes (`mu_min>=501.00`, `p0_max<=0.003977`), `tdiv20`, `DESC_B1_6D6D_ON` (`116/116` radii incl. `R=80`, `414` hits `0` errs, `max_stor_log2=78.06`, `max_lnodes=1,092,189<2^{27}`). `H5`: `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})`; `H5-W`: `<=2.0*psurv512_hi`; `H5-C`: `G_HI_ONE_ON=True`, 46 `0.1`-bit sub-bins (`part_err=0.00`, `bot_mu_min>=1857.82`, `bot_p0_max<=0.001076`). `KNAP-SG` (`nA=146, nB=175, kA=18, tau=1042, n_gates=1, sc=2`): **`Phi_tree<=0.431909<=0.60`**, **`E[runs/log]<=1.760280<=2.50`**. `H-ECM`/`H-SEP`: `525` targets / `563,461` intervals (`min_iv_ratio=1.005288`).
2. **Single-Threshold `1LP` Sieve-Ball Wald Boot (`H-EB0`/`H-EB1`/`H-EB2`/`H-EB3` Eliminated):**
   - **Unconditional LLL (`FIX_LLL=31.2B`) & Exact Integer `G_6` Gershgorin Cap (Zero Redraw Loop):** One uncapped `11/40->9/10` `+ls64` Bareiss LLL (`P(Abort)===0`) charged at worst-case `FIX_LLL=31.2B>=31,174,551,370` (`~126.6` calls total = `2^{27.5}` u, eliminating `H-EB3`). With `max_k|(u+1)sigma_k(w)+2|/(w_a/w_b)=0.99999957<1` and `eps_G_hi=2.588e-5<1e-4` (`G_6[0][0]=753,729`), exact integer `M_int` gives `log2|N_g(v)|<=6*log2(gersh_int*6400*(1+1e-4)/(753729*w_b))` for all `v in B_{12}(80)`. Sieve iff `|N_g(B[0])|>=2^{1680}` and `M_g(B)<=2^{1812}` (else count as failed Wald trial). In `amgm512` (`512` lattices, `4` live replays `[0,170,340,511]`, `0` errs): **`512/512=100%` pass** (`b0_min=1694.4, g80_max=1811.1`); charged at `p_amgm=0.95`.
   - **Unconditional 12-Root Theorem (`f_good=0.788356`) & `312`-Interval Strict Outward `1LP` Monotonicity:** On every fiber `t->N_g(tB[0]+v_0)` (`(c_1..c_{11}) in B_{11}(80)`), `|a_{12}|>=2^{1680}` implies `|f(t)|<2^{1500} => min_j|t-Re(r_j)|<=2^{-15}<1/2` (`<=6` bad pairs/fiber). Exact theta-series `B_{11}(80)=1,619,079,605,355,383,187,065` proves `>=f_good=1-6*B_{11}(80)/U[80]=0.788356` of pairs lie in `[2^{1500},2^{1812}]`. Strict outward `p1_real_strict` (`29` exact 1-bit bins `[146..175]`, `(mlo-t1,mhi-t0,tb-t1)`, `0.999` Mertens factor) verifies `mono_bad=0` over all `312` intervals `[1500..1812]` (`min_k=1811`, `p_ref=1.111173e-23`).
   - **Two-Tier `A3=112` Sieve, Global-Max `psurv512` (`D2=3.0`) & Paley-Zygmund (`C_2=4.0`, `BA=4.0`):** `DESC_B1_6D6D_ON` sieve (`c_sieve=2^{65.307}` u) -> Tier-1 (`s_59>=658`, `BP_g=3.882e-7`, `c_t1=2^{54.095}` u) -> exact `s_59>=770` (`N_{>59}<=2^{1042}`) -> Tier-2 ONE `ECM(146,1042,0.999)` + `(18+1)*PRIME` (`c_t2=2^{66.082}` u). Global-max `psurv512` (`D2=3.0`, zero monotonicity assumption) gives `c_ball<=2^{66.746}` u. Full `plan59` deductions + `BA=4.0` give `mu_1ball=0.033164`, Paley-Zygmund `p_trial=0.95*mu/(1+4.0*mu)=0.027816`, `E[trials/root]=35.951`, deferred PS (`<=2^{57.997}`, charged `2^{59}`). Stress: `claim_if_boot_charge_8=75.712579`, `claim_if_boot_c2_x4=75.634840`, `claim_if_boot_survivors_x4=75.849776`.
   - **`part="boot_evidence"` (`5/5` PASS, `6.5s`):** `sieve_ball_amgm_and_mono_audit` (`512/512`, `4` live replays, `mono_bad=0`), `mini_sieve_ball_audit` (`40` balls x `144` pairs each: `u=-3` `mu=3.097x, C2=0.0, surv=2.736<3.0`; `u=+5` `mu=1.371x, C2=0.0, surv=0.380<3.0`), `prod_lll_eb_replay`, `prod_s24_4096_audit`, `prod_p59_p88_80_witness_audit`.

## 2. Empirical Diagnostics (`part="diagnostics"`, `7/7` PASS) & Stage-3 L-LA

- `MONIC_M1` `u=5`: `0/100` zeros vs `19.80`, Fano `<=1.50`, H5-W `0.9763<1.00`; 24 sq + 24 boot 12D lattices; quadratic towers `u=13, 2` (`0/224` zeros, `pooled_oe_fail=0.7935<0.85`).
- Zero-skip `2^{20}..2^{28}` `W=14` `H3` ladder (`(63.5,63.5), exc=0.0387`, `50/50`, `min_ncols_28=76>=50`, `max_rel_fit_err=0.1300<0.15`, peel `exc_crit=0.037352<0.0387`) feeds unmodified `M` to `M_gram` (`main_matrix<=1.04163e-8`, `_seg_mont4_cios=162<=167`, `bw=(384,24)`, `mem_1own<=2^{59.3274}` B).

## 3. Plan-Dependent Numbers & Proved `DESCBK` (`part='descbk'`)

`1,036` nodes (`R=80, M_CAP=1812, S_min=770, x=146, A=175, A3=112, D2=3.0, BA=4.0, C_2=4.0, p_amgm=0.95`): `mu_min>=501.00`, `p0_max<=0.003977`, `Phi_tree<=0.431909`, `E[runs/log]<=1.760280`, `p_trial=0.027816`, `boot_root_bytes<=2^{59.5289}` B, `bbw<=6.963e23, bbp<=0.010596, bbc<=10.484`, **`two_logs<=2^{74.559939012}`**, claim **`<=2^{75.581053161}`**.

|Constant|Typed|Proved|Live Proof|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|5.99|`+ls64` `desc_sieve_hit8` (`5.51<=5.99`, `9/9` live `0` errs)|
|`SCAN`/`ZERO`|2.0 / 0.25|43/256 / 34/1024|`desc_scan8_u8`, `desc_zero16`, Citardauq `_desc_bound_q2_line8`|
|`PAIR_SETUP`|7.7088e7|8,417,000|`univ_pair_setup_p59_ir_int=8,416,539` (8-stage Bareiss)|
|`IDEAL`|2^26|2^24|`16,602,300<16,777,216`|
|`FIX_LLL`|2^40|31.2B (WC)|`+ls64` 2x8 Hensel `_exdv8`: unconditional WC `31,174,551,370<=31.2B` (`0` `H-EB3`)|
|`OMEGA_BITS`|16|20|`tdiv20` (`82,025` primes `<=2^{20}`, `525` ECM targets)|
