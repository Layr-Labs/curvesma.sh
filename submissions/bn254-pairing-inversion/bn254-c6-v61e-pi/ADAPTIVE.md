# ADAPTIVE.md: Pure k=1 Boole+Wald Single-Gate `48D O_{K_f}` Boot, L-LA, `KNAP-1G`, `DESCBK` 6/6 & Diagnostics

## 1. Pure k=1 Zero-Retry Boole+Wald Fresh-`e` Single-Gate `48D O_{K_f}` Boot (`pure_k1_boole_wald_iid_dp_boot`)

64-node DP DAG on dense exact theta-series `cells[2..117]` (`62`-row side-`'f'` root `plan59` + `2` bottom `[55.0,59.0]` nodes, `R_bot=68`, `LB=59.0`, `p0_floor=0.001`, `BOUND_CELL=24.0`, `b_main=63.75`, `jc=55.0`, `t_run=2^{112}` u) wrapped in unbounded i.i.d. fresh-`e` Wald boot retries on `MONIC_M1` (`ALPHA_F=-0.995, ALPHA_G=-0.946`, `ALPHA_F_BOOT=3.05`), 1-rung T2 Suyama-12 ECM (`TORSION=12, ECM_T2_PAD=0.05, SEPARATION=0.60, W<=B1, MR_ROUNDS=110`, CRT TV `<=6/N+sum 6/p_i`), single-gate `2.0*psurv512_hi` (`mesh=512, SURV_DM=10.0`), `boot=[169,75,12,1]`, `ea=[3,1065]` (`x_EA=62.4375, n_A=144.9375, n_B=169`):

1. **Zero-Retry `k=1` DAG (`p_node_abort=p_repeat_loss=p_descent_fail=0`):** Single coordinate-ball scan, pre/post-norm gates, `tdiv20`+`strip_price`, first usable relation (`M=0` aborts; Wald restarts `e`).
   - **H5 (Slot Tail):** `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})` -> Boole `Phi_tree<=0.549993<=0.60` (`mu_min>=505.102`, `p0_max<=3.944e-3`; Barbulescu 2013/Guillevic 2019/Boudot et al. 2020, `0.5` pad, `0.001` floor, §2 `0/324` zeros, Fano `<=1.32`).
   - **H5-W & H-ECM/H-SEP (`>=0.60`):** `2.0*psurv512_hi` at `QBINS_LO`; `curves=ceil(log(0.001)/log(1-0.60*p_1))` checked for monotonicity *within* `H-ECM` (`186` targets/`216,206` intervals; isolation `51/53,61/63,43/45`).
2. **Wald `48D O_{K_f}` Maximal-Order Boot (`boot_dp.py`, `boot_mini.py`):** Fresh `e`, pure-int 3-stage `L^2` (`1/2->3/4->99/100`, `prec=96`, zero-overshoot caps `(40000,320000,85000)` & limb guards `[8,12,12,8,6]` [512/768/768/512/384b] aborting to `[]`, `8/8` adversarial tests, `x1.25` schoolbook `162,597,555,778<=268,435,456,000=FIX_LLL` [`boot_dp_fix_ir=FIX_LLL+9.95e9=278,384,345,152` incl. fixed norm/setup ops], `0/256` hits, `det=p^6`, `[O_{K_f}:O_{K_h}[x]]=2^{12} 3^{27}~=2^{54.794}`, `disc(O_{K_f})=2^{144} 3^{36} 19^{16}` [`okf_idx_ok=True`], `lcm_den=18`, `gcd(18,p)=gcd(18,r)=1`), `G48_int=round(256*G48_{T2})` gate `<2^{84}` (`T_2<1.002*2^{76}` -> AM-GM `|N_f|<2^{1690.03}`), keeps `2 nmid N`, `BAD3`-free, sqfree on `[5,2^{16}]`, distinct `|N_f|` (`95.137/144`, `K_min=77`, `24,355` norms `<=2^{1691}`), stripped `<=2^{62.4375}` (single-gate ECM, DF root `<=2^{59.9664}` B, Step B `<=2^{57.935}` charged `2^{59}` Ir):
   - **H-EB0 (Single-Gate Survival Heuristic):** `2.0*psurv512_hi(m-10)` (`smallprime_factor=0.9066`, exact nl `0.8735`, `SE 0.0063`, `+3 SE=0.8924<=0.5*3.6081=1.8041`). Live `part="boot_evidence"`: `u=-3` (`6` lat, `552` kept, `surv 24/34.88=0.6880` [`D2 0.3440`]), `u=5` (`4` lat, `385` kept, `surv 13/24.19=0.5374` [`D2 0.2687`]); `4x` surv `-> 2^{79.801546}`.
   - **H-EB1 & H-EB1-SF (Exploratory Joint Smoothness & `q^2|N` Premise):** Under `H-EB1`, `E[EA-usable]>=(1/BA)E[sum ea_mass0(m)]` (`BA=2.0`, `ALPHA_F_BOOT=3.05` vs `alpha_emp=1.7773+-0.0648`). Every `q>2^{16}` is unramified in `K_f` (`disc(O_{K_f})=2^{144} 3^{36} 19^{16}`) w/`<=C(48,2)+48=1,176` norm-`q^2` ideals. As an explicit `exploratory-v1` heuristic (NOT proved from ideal counts alone), **`H-EB1-SF`** models retained LLL boot vectors by `Pr(q^2|N & EA-usable | v retained)<=(1176/q^2)*ea_mass0(max(0,m-ceil(2 log2 q)))` over the FULL gate `m in [0,AU]=[0,1691]`. Exhaustive global 1-bit max slope `s_max=0.087520` on `[0,1691]` (`m=1690`, 0 omitted range) gives `ea_mass0(max(0,m-ceil(2 log2 q)))/ea_mass0(m)<=2^{s_max} q^{2 s_max}`, and Dusart (2010) Thm 6.9 Abel sum gives `eps_q2=0.029548` -> `E[usable & sqfree>2^{16}]>=(E_0/BA)*(1-BA*eps_q2)` (`BA*eps_q2=0.059097` deducted in `AM`). Evidence: prod `rough_med_audit` `(2^{16},2^{20}]` `q2_med_hits=0/87, moment_008=0.88`; `256`-lat `F=1.0328` [`-3 SE=1.0059`], exact nl `1.0329` [`-3 SE=1.0092`]; exhaustive `boot_mini` (`LS=(24,)`, joint `{2^{24}-smooth & sqfree>2^{16}}`, `0/62` hits have `q^2|N`): `u=-3` (`35/30.24=1.1575`, CI95 `[0.7692,1.6098]`), `u=5` (`27/30.98=0.8714`, CI95 `[0.5431,1.2679]`); `1/4` usable `->2^{79.752887}`.
   - **H-EB2/3:** `28/1,151,393` pairs share prime `>2^{16}` (`max=22b`, `pair_loss=4.90e-5`, `within=1.0001+-0.013`, mini `kappa_hat=2.179/0.0<<2^{30}`); 3-SE means. `verify_threshold_counterexample` avoids `G(psi)`/`psi^k`.

## 2. Scoped Multi-Regime Diagnostics (`part="diagnostics"`, `6/6` PASS)

1. **`MONIC_M1` `u=5` (`p=27631, r=27481`):** `100` matched-$q$ + `6` replays: `0/100` zeros vs `19.80`, `f_d1/ctrl=0.9380` (`fano=0.628`), `g_d1/ctrl=1.0316` (`fano=1.318<=1.50`), `surv_d1/ctrl=0.9763<1.0`.
2. **24 Special-$q$ + 24 Boot 12D Lattices:** Bareiss `9/10` live (`q in [2^{65},2^{212}]`), `3,456` gated (`0` fails), `cf/cg` below `QBINS` (min `1.03>=1.0`), headroom `min=2.74x, med=5.56x`.
3. **Scaled Quadratic-Tower Analogues (`u=13, 2`, NOT `MONIC_M1`):** `0/224` zeros (`obs/env=0.1961`); `64` live roots + `9,870`-root dataset (`pooled_oe_fail=0.7935<0.85`).

## 3. L-LA: `H-trim` & `H3-left`

L-LA runs purge/trim/merge with `texc=6` (non-stalling modeled `DZ` surplus criterion `exc=0.268>0.244786=exc_crit`, `surplus_u=0.000587>0.000480=10*TEXC_REL`; finite-size `u<=17` uses supercritical `exc=0.435` where `w_mid=13.1..13.5` puts initial unmerged weight `>=19=W`, and 9-scale `2^{20}..2^{28}` ladder (check key `filtsim_8scale_ladder_ok`) runs at exact production `(B_f,B_g)=(63.75,64.00), exc=0.268, W=19`; `hx_z6.py` non-vacuous `K=45, Y=79` at `u=13`): `N_l^sim` rows, `N_l=N_l^sim-6` cols, `D=N_l+5=N_l^sim-1`.
- **`H-trim`:** `c<=c_old` (`texc=max(250,floor(4.8e-5 U'))`), `TAB_R_CAP=1.0`, `W_ROW<=22.5`, `K5<=8.9125`, `<=2^{12}` passes (`2^{28}` Ir/rel in `misc`). `31` `W=19` `trim_pairs` (`u=17, exc=0.435`, `27/31>=100` cols, `k5_ratio_max=1.0518<=1.15`, `avg_w_max=20.62<=22.5`, `passes_at_prod=434<=4,096`, `trim_pairs_ok=True`) + `8` high-scale `u=18..24` paired `H-trim` witnesses.
- **`H3-left`:** `c_old/U'<=NC27=7.7e-6` at `U'=2^{56.860}` (`2^{27}` `7.607e-6`, `2^{28}` `6.795e-6`, 9 scales `7.486e-5..6.795e-6`, strictly monotone `max_ratio=0.9173<1.0`, `min_ncols_27=966`, `min_ncols_28=1,788`, `pred_invlin=1.535e-6`, `NC27>=5.016x` largest extrapolator, `cap_over_c28=1.133`).

## 4. Plan Numbers & `KNAP-1G` (`proof.md` §8)

`64`-node DP `plan59` (`b_main=63.75, jc=55.0, R_bot=68, BA=D2=2.0`, side-`'f'` root, `two_logs<=77.662211`): `boot=[169,75,12,1], ea=[3,1065], x_EA=62.4375, n_A=144.9375, n_B=169`, `mu_min>=505.102`, `p0_max<=3.944e-3`, `Phi_tree<=0.549993<=0.60`, `E[runs/log]<=2.222185<=2.50`, `boot_prob=1.8814e-15`, `boot_root_bytes<=2^{62.9664}` B.
`boot_gate_knapsack` (`fd_bounds.py`, `7` exhaustive + `48` random, `ok=True`) bounds `>=59`b children under single-gate `cof<=2^{1065}`: `w=5.4295e26` (`8.9645e26`), `phi=0.54301` (`0.91240`), `c_det=453.26` (`743.24`); adding `[55,59]` bottom children (`bbw=3.70e24, bbp=0.00698, bbc=6.68`) gives `w_dag_one=5.466549e26`, `Phi_tree=0.5499924<=0.549993`, `c_det_one=459.94`, `E[runs/log]<=2.222185`, `two_logs<=77.662211`, claim `79.677250786`.

## 6. `DESCBK`: Six Proved Descent Constant Groups (`part="descbk"`)

|Constant|Typed|Now|Proved Value (`descbk`)|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0 Ir|10.6 Ir|`desc_sieve_hit` (9) + `C_LAT_APPLY` (1.257) -> `10.557<=10.6` Ir|
|`SCAN`/`ZERO`|2.0/0.25|22/64 / 18/256|`desc_scan8_u8` (`0.34375`) / `desc_zero16` (`0.0703125`)|
|`IDEAL`|2^{26}|2^{24}|Worst-case ideal conv `16,602,300<=2^{24}` Ir|
|`PAIR_SETUP`|7.7088e7|65,888,196|`univ_pair_setup_p59_ir_int` (Bareiss `9/10`, `p<2^{59}`)|
|`FIX_LLL`|2^{40}|268,435,456,000|`univ_boot_wc_ir_int=162,597,555,778` (48D `O_{K_f}` guarded `L^2`, `limbs=[8,12,12,8,6]`, `x1.25` ctrl)|
|`OMEGA_BITS`|16|20|`tdiv20` (`82,025` primes) -> `<=nb//20` factors (`190` targets)|

All 6 switches active (`descbk_constants_ok=True`).
