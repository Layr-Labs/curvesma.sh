# ADAPTIVE.md: Pure `k=1` Boole+Wald Single-Gate `12D` `g`-Side Boot (`12D-1G`), L-LA & `DESCBK` 6/6

## 1. Pure `k=1` Boole+Wald Single-Gate `12D` `g`-Side Boot (`BOOT_2GATE_ON=False`)

64-node Bottom-Up DP DAG (`cells[2..117]`, 62-row asym `(f,g)` side-`'g'` `plan59` + 2 `[54.4,59.0]` nodes, `R_bot=74, LB=59.0, p0_floor=0.001, b_main=63.50, jc=54.4, t_run=2^{112}` u), Wald retries on `MONIC_M1` (`ALPHA_F=-0.995, ALPHA_G=-0.946`), 1-rung T2 Suyama-12 ECM (`SEPARATION=0.60, MR=110`), `2.0*psurv512_hi` (`D2=2.0, BA=2.0, DAG_SURV_X=2.0`), `boot=[185,80,12,1], ea=[3,1200]` (`x_EA=62.9375, n_A=164.0, n_B=185`), non-overlapping `[30.0,54.4) U [54.4,59.0)` partition (`BP(m)` `[30.0,54.4)`, `_Eb` routes `[54.4,59.0)` to `_BW['g']`; Step-B `Aw=2^{59}` & `CB+CC` billed once/win):
1. **Zero-Retry `k=1` DAG (`p_fail=0`):** Single scan, gates, `tdiv20` + `strip_price`, first usable rel (`M=0` restarts fresh `e`).
   - **H5 (Slot Tail Heuristic):** `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})` (standard NFS special-`q` heuristic with `0.5` variance pad and `p0_floor=0.001`) -> Boole `Phi_tree<=0.545117<=0.60` (`mu_min>=1001.12>=1000, p0_max<=1.9938e-3<=2.5e-3, E[runs/log]<=2.198363<=2.50`); §2 falsification diagnostics (`0/18` live `MONIC_M1`, `0/100` matched-`q`, `0/224` quad-tower).
   - **H5-W & H-ECM/H-SEP (`>=0.60`):** `2.0*psurv512_hi`; `ceil(log(0.001)/log(1-0.60*p_1))` (`228` targets/`274,821` ivs; iso `51/53, 61/63, 43/45`).
2. **Wald Single-Gate `12D` `g`-Side Boot (`boot_dp.py`, `boot_mini.py`, `BOOT_2GATE_ON=False`):** Fresh `e`, pure-integer Bareiss 12D LLL (`<=960,960,331,872=FIX_LLL` Ir; total fixed `boot_dp_fix_ir=970,909,221,024` Ir billed in `BV`), keeps `O_K`-primitive distinct-`|N_g|` vectors (`86.012/144, K_min=62`, `22,019` norms in `boot_dp.b85`), batch-stripped `<=2^{62.9375}` (single-gate ECM, DF `<=2^{60.4663}` B, peak `<=2^{63.4663}` B, Step B `<=2^{58.136}` charged `2^{59}` Ir once/win; zero `H-EB0-2G` 2-gate heuristic):
   - **H-EB0 (`2x` Surv, `D2=2.0`):** `2.0*psurv512_hi(m-10)` (`smallprime_factor=1.1178`, exact nl `1.0841+-0.0083`, `+3 SE=1.1090<=0.5*2.9563=1.4781<=2.0`; `3-SE` bounds finite-sample MC error). Live `part="boot_evidence"`: `u=-3` (`40` lats, `3,416` kept, `surv=1,161/1,330.7=0.8725`, ctrl `1,108`), `u=5` (`20` lats, `1,707` kept, `surv=245/380.9=0.6432`, ctrl `317`); `4x` surv `->claim_if_boot_survivors_x4=78.808844`.
   - **H-EB1 (`1/2` Usable, `BA=2.0`):** `E[usable]>=(1/2)E[sum ea_mass0(m)]` at `ALPHA_G=-0.946` (`256`-lat `F=1.0307+-0.0076` [`-3 SE=1.0079>=1.0`], exact nl `1.0311+-0.0085` [`-3 SE=1.0056>=1.0`]; exhaustive `boot_mini` `L=22`: `u=-3` `863/1,000.84=0.8623` [CI95 `0.8047..0.9198`], `u=5` `467/740.49=0.6307` [CI95 `0.5732..0.6881`]; `prod_rough_16_20` `alpha_med=0.5409, moment_008=0.9523`; `1/4` usable `->claim_if_boot_charge_4=78.744623`).
   - **H-EB2/3:** `8/944,091` pairs share prime `>2^{16}` (`boot_dp_pair_loss<=4.4275e-5`, mini `kappa_hat=0.7428/0.5047<<2^{30}`); `3-SE` MC means.

## 2. Scoped Diagnostics (`part="diagnostics"`, `6/6` PASS)

1. **`MONIC_M1` `u=5` (`p=27631, r=27481`):** Live unplanted multi-hop `k=1` adaptive descent (`10` roots -> `18` slots, `0/18` zeros vs `3.21`, `f`: `13` `mean=12.54, min=7, 1.1440x`; `g`: `5` `mean=8.00, min=3, 1.2658x`) + `100` matched-`q` + `6` replays: `0/100` zeros vs `19.80`, `f_d1/ctrl=0.9380` (`fano=0.628`), `g_d1/ctrl=1.0316` (`fano=1.318<=1.50`), `surv_d1/ctrl=0.9763<1.0`.
2. **24 Special-`q` + 24 Boot 12D:** Bareiss `9/10`, `3,456` gated (`0` fails), headroom `min=2.51x, med=5.50x`.
3. **Quad-Tower Analogues (`u=13, 2`, NOT `MONIC_M1`):** `0/224` zeros (`obs/env=0.1961`); `64` live + `9,870`-root (`pooled_oe_fail=0.7935<0.85`).

## 3. L-LA: Rank-Preserving `H-trim` & `H3-left`

DZ `exc=0.120>0.078598=exc_crit, surplus_u=0.0001282>10*TEXC_REL`; 9-scale `2^{20}..2^{28}` at `(63.50,63.50), exc=0.120, W=22, TEXC_REL=6.0e-6`: `N_l^sim` rows, `N_l=N_l^sim-6` cols.
- **`H-trim` & Joint Contraction:** `TAB_R_CAP=1.0, W_ROW<=22.5, K5<=15.19` (`K5_CAP=9.80, K5_LLA=1.55`), `<=2^{12}` passes (`2^{28}` Ir/rel in `misc`). Because smaller `c_old/U'` increases `(texc-6)/c_old`, we never claim tested trim ratios exceed production ratios; we bound the **joint LA product `c_new*avgw_new*k5_new`**: `31` `u=17` pairs (`k5_ratio<=1.0891, avg_w<=22.10, tab_r<=0.699`); `24` `u=22..24` pairs (`12` `untrim->prod` `k5_ratio<=1.4105, avg_w<=22.43`; `12` `prod->6` `k5_ratio<=1.5210, avg_w<=22.41, tab_r<=0.82335`); **`4` extreme `u=24` `texc=1000->6` pairs**: `c_old=[193,230,197,248]->c_new=[2,2,15,2]`, joint LA linear ratio `[0.00822,0.00792,0.06608,0.01390]<=0.06608` (quadratic `la` contracts `>229x`, `hi_scale_exc0120_ok=True`, 0 col loss/backsub errs).
- **`H3-left`:** `c_old/U'<=NC27=3.0e-7` (`2^{27}=2.012e-7, 2^{28}=1.481e-7`, 9 scales `42/42` zero-loss, monotone, `min_ncols_27=23, 28=38, pred_invlin=3.461e-8, cap_over_max_pred=8.669, cap_over_c28=2.026`).

## 4. `KNAP-1G` & `DESCBK` 6/6

`boot_gate_knapsack` (`7` exh + `48` rand, `ok=True`) on `A+B` (`cof<=2^{1200}`): `w<=1.7659e27` (`3.0925e27`), `phi<=0.534046` (`0.883918`), `c_det<=507.301` (`820.351`), + bottom `[54.4,59.0]` (`bbw<=9.4979e24, bbp<=0.011071, bbc<=11.071`) = total `w_dag_one<=1.7754e27, phi_dag_one<=0.545117, c_det_one<=518.371` -> `E[runs/log]<=2.198363, two_logs<=78.815796968`, claim `78.577998398` (`boot_prob=3.38663e-15`).
`DESCBK` 6/6: `SIEVE_HIT` `20->5.6` (per-hit `5.467<=5.6`, setup/scan separate); `SCAN/ZERO` `22/64, 18/256`; `IDEAL` `2^{26}->2^{24}` (`16,602,300`); `PAIR_SETUP` `7.7088e7->24,237,444`; `FIX_LLL` `2^{40}->960,960,331,872` (12D Bareiss); `OMEGA_BITS` `16->20` (`tdiv20`).
