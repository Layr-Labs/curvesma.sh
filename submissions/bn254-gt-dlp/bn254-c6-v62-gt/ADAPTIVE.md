# ADAPTIVE.md: k=1 Boole+Wald Single-Gate `48D O_{K_f}` Boot, L-LA (`exc=0.220`), `KNAP-1G`, `DESCBK` 6/6

## 1. k=1 Boole+Wald Fresh-`e` Single-Gate `48D O_{K_f}` Boot (`pure_k1_boole_wald_iid_dp_boot`)

64-node DP DAG on exact theta `cells[2..117]` (62-row asym `(f,g)` side-`'f'` `plan59` + 2 bottom `[54.4,59.0]` nodes, `R_bot=72, LB=59.0, p0_floor=0.001, BOUND_CELL=24.0, b_main=64.00, jc=54.4, t_run=2^{112}` u), unbounded i.i.d. Wald retries on `MONIC_M1` (`ALPHA_F=-0.995, ALPHA_G=-0.946, ALPHA_F_BOOT=3.05`), 1-rung T2 Suyama-12 ECM (`TORSION=12, ECM_T2_PAD=0.05, SEPARATION=0.60, W<=B1, MR_ROUNDS=110`, CRT TV `<=6/N+sum 6/p_i`), single-gate `2.0*psurv512_hi` (`mesh=512, SURV_DM=10.0`), `boot=[169,75,12,1]`, `ea=[3,1065]` (`x_EA=62.4375, n_A=144.9375, n_B=169`):

1. **Zero-Retry `k=1` DAG (`p_node_abort=p_repeat_loss=p_descent_fail=0`):** Single coordinate-ball scan, gates, `tdiv20` + `strip_price`, first usable rel (`M=0` restarts fresh `e`).
   - **H5:** `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})` -> Boole `Phi_tree<=0.569983<=0.60` (`mu_min>=570.872`, `p0_max<=3.492e-3`); §2 checks `0/324` zeros, Fano `<=1.32`.
   - **H5-W & H-ECM/H-SEP (`>=0.60`):** `2.0*psurv512_hi` at `QBINS_LO`; `curves=ceil(log(0.001)/log(1-0.60*p_1))` monotone *within* `H-ECM` across `186` targets / `216,206` intervals (iso `51/53, 61/63, 43/45`).
2. **Wald `48D O_{K_f}` Maximal-Order Boot (`boot_dp.py`, `boot_mini.py`):** Fresh `e`, pure-int 3-stage `L^2` (`1/2->3/4->99/100`, `prec=96`, zero-overshoot caps `(40000,320000,85000)` + limb guards `limbs=[8,12,12,8,6]` [512/768/768/512/384b] aborting to `[]` on hit, `8/8` adversarial guard tests, `x1.25` ctrl -> unconditional `162,597,555,778 Ir<=268,435,456,000 Ir=FIX_LLL` [`boot_dp_fix_ir=FIX_LLL+D3+144*(NORMS+D4)+D6=278,384,345,152 Ir`], `0/256` hits, `det=p^6`, `[O_{K_f}:O_{K_h}[x]]=2^{12} 3^{27}~=2^{54.794}`, `disc(O_{K_f})=2^{144} 3^{36} 19^{16}` [`okf_idx_ok=True`, `|disc(O_{K_h})|=2^9 19^2`, `|N_{K_h/Q}(disc_x(f_{M1}))|=2^{96} 3^{90}`, `|disc(O_{K_h}[x])|=2^{168} 3^{90} 19^{16}`], `lcm_den=18`, `gcd(18,p)=gcd(18,r)=1`), `2^8`-scaled Gram gate `G48_int=round(256*T_2)` (`lambda_min=275.36`, `|E_ij|<=1/2` => `|v^T(256*T_2-G48_int)v|<=(24/275.36)v^T G48_int v` => `v^T G48_int v<2^{84}` proves `T_2<2^{76.121}` => AM-GM `|N_{K_f}(gamma)|<2^{1692.86}<<CRT_M/2=2^{1769}`), keeps `2 nmid N`, `BAD3`-free, sqfree `[5,2^{16}]`, distinct `|N_f|` (`95.137/144, K_min=77, 24,355` norms `<=2^{1691}`), stripped `<=2^{62.4375}` (single-gate ECM, DF `<=2^{59.9663}` B, Step B `<=2^{57.935}` charged `2^{59}` Ir):
   - **H-EB0:** `2.0*psurv512_hi(m-10)` (`smallprime_factor=0.9066`, exact nl `0.8735+-0.0063`, `+3 SE=0.8924<=0.5*3.6081=1.8041`). Live `part="boot_evidence"`: `u=-3` (`6` lat, `552` kept, `24/34.88=0.6880` [`D2 0.3440`]), `u=5` (`4` lat, `385` kept, `13/24.19=0.5374` [`D2 0.2687`]); `4x` surv `->2^{79.596698}`.
   - **H-EB1 (Exploratory Joint Smoothness & Squarefree `q^2|N` Premise):** `E[usable]>=(1/2)E[sum ea_mass0(m)]` at `ALPHA_F_BOOT=3.05` (`alpha_emp=1.7773+-0.0648`). Every `q>2^{16}` is unramified (`disc(O_{K_f})=2^{144} 3^{36} 19^{16}, okf_idx_ok=True`) w/`<=1,176` norm-`q^2` ideals. Under the exploratory `H-EB1` joint divisibility/smoothness premise (each norm-`q^2` ideal divides kept LLL vectors at heuristic rate `<=1/q^2` w/residual smoothness tilted by the global 1-bit max slope `s_max=0.087520` of `log2(ea_mass0(m))` over the full boot gate `[1197,1691]`), Dusart (2010) Thm 6.9 Abel sum over `q>2^{16}` gives `eps_q2=0.029548` -> `BA*eps_q2=0.059097` deducted in `AM`. `256`-lat `F=1.0328` [`-3 SE=1.0059>=1.0`], exact nl `1.0329` [`-3 SE=1.0092>=1.0`]; exhaustive `boot_mini` (`LS=(24,)`, joint `{2^{24}-smooth AND sqfree >2^{16}}`, `0/62` bad): `u=-3` (`1,044` orbs, `35/30.24=1.1575`, CI95 `[0.7692,1.6098]`), `u=5` (`13,740` orbs, `27/30.98=0.8714`, CI95 `[0.5431,1.2679]`); `1/4` usable `->2^{79.520289}`.
   - **H-EB2/3:** `28/1,151,393` pairs share `>2^{16}` (`max=22b, pair_loss=4.90e-5, within=1.0001+-0.013`, mini `kappa_hat=2.179/0.0<<2^{30}`); 3-SE means.

## 2. Scoped Multi-Regime Diagnostics (`part="diagnostics"`, `6/6` PASS)

1. **`MONIC_M1` `u=5` (`p=27631, r=27481`):** `100` matched-$q$ + `6` replays: `0/100` zeros vs `19.80`, `f_d1/ctrl=0.9380` (`fano=0.628`), `g_d1/ctrl=1.0316` (`fano=1.318<=1.50`), `surv_d1/ctrl=0.9763<1.0`.
2. **24 Special-$q$ + 24 Boot 12D Lattices:** Bareiss `9/10` (`q in [2^{65},2^{212}]`), `3,456` gated (`0` fails), `cf/cg` below `QBINS` (`>=1.03`), headroom `min=2.74x, med=5.56x`.
3. **Quadratic-Tower Analogues (`u=13, 2`, NOT `MONIC_M1`):** `0/224` zeros (`obs/env=0.1961`); `64` live + `9,870`-root dataset (`pooled_oe_fail=0.7935<0.85`).

## 3. L-LA: `H-trim` & `H3-left`

L-LA runs purge/trim/merge (`texc=6`, modeled `DZ` `exc=0.220>0.200236=exc_crit`, `surplus_u=0.000423>0.000350=10*TEXC_REL`; finite-size `u<=17` uses `exc=0.435` plus live `part="filtsim"` at `exc=0.220, u=17` [`ncols=17, avg_w=22.48, 0` loss], and 9-scale `2^{20}..2^{28}` ladder at exact `(64.00,64.00), exc=0.220, W=22`): `N_l^sim` rows, `N_l=N_l^sim-6` cols, `D=N_l+5`.
- **`H-trim`:** `c<=c_old`, `TAB_R_CAP=1.0, W_ROW<=22.5, K5<=9.315, <=2^{12}` passes (`2^{28}` Ir/rel in `misc`). `31` `u=17` `W=22` `trim_pairs` (`28/31>=100` cols, `k5_ratio_max=1.0891<=1.15, avg_w_max=22.10<=22.5, tab_r_max=0.699, passes_at_prod=463<=4,096`) **PLUS `24` high-scale paired `H-trim` witnesses directly at `exc=0.220, W=22, u=22..24`** (`12` `untrim->prod`: `s0=218..1181, 0` loss, `k5_ratio<=1.1313<=1.15, avg_w<=22.22, tab_r<=0.720`; `12` `prod->6`: `0` loss, `avg_w<=22.43, tab_r<1.0`; `hi_scale_exc0220_ok=True`). Zero col loss / backsub errors on every run (`hx_z6.py`).
- **`H3-left`:** `c_old/U'<=NC27=2.8e-6` (`2^{27}` `2.770e-6`, `2^{28}` `2.488e-6`, 9 scales `2.861e-5..2.488e-6`, `42/42` zero-loss [`6` seeds `901..906` at `u=20..22`, `4` at `u=23..28`], strictly monotone `max_ratio=0.8985<1.0`, `min_ncols_27=360, 28=645`, `pred_invlin=5.532e-7`, `NC27>=5.061x` max pred, `cap_over_c28=1.125, cap_over_top_scale=1.227`).

## 4. Plan Numbers & `KNAP-1G` (`proof.md` §8)

`64`-node asym `(f,g)` `plan59` (`b_main=64.00, jc=54.4, R_bot=72, BA=D2=2.0`, side-`'f'` root, `two_logs<=78.068414`): `boot=[169,75,12,1], ea=[3,1065], x_EA=62.4375, n_A=144.9375, n_B=169, mu_min>=570.872, p0_max<=3.492e-3, Phi_tree<=0.569983<=0.60, E[runs/log]<=2.325485<=2.50, boot_prob=1.4587e-15, boot_root_bytes<=2^{62.9663}` B.
`boot_gate_knapsack` (`fd_bounds.py`, `7` exh + `48` rand, `ok=True`) bounds `(W,PHI,CC)` on `A+B` slots (`cof<=2^{1065}`): `w=6.7273e26` (`1.1070e27`), `phi=0.56229` (`0.93602`), `c_det=506.21` (`829.47`); + bottom `[54.4,59.0]` catch-all (`bbw,bbp,bbc`) -> `Phi_tree<=0.569983`, `E[runs/log]<=2.325485`, `two_logs<=78.068414`, claim `79.398424585`.

## 6. `DESCBK`: Six Proved Descent Constant Groups (`part="descbk"`)

|Constant|Typed|Now|Proved Value (`descbk`)|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0 Ir|10.6 Ir|`desc_sieve_hit` (9) + `C_LAT_APPLY` (1.257) -> `10.557<=10.6` Ir|
|`SCAN`/`ZERO`|2.0/0.25|22/64 / 18/256|`desc_scan8_u8` (`0.34375`) / `desc_zero16` (`0.0703125`)|
|`IDEAL`|2^{26}|2^{24}|Worst-case ideal conv `16,602,300<=2^{24}` Ir|
|`PAIR_SETUP`|7.7088e7|65,888,196|`univ_pair_setup_p59_ir_int` (Bareiss `9/10`, `p<2^{59}`)|
|`FIX_LLL`|2^{40}|268,435,456,000|`univ_boot_wc_ir_int=162,597,555,778` (48D `O_{K_f}` `L^2`, `limbs=[8,12,12,8,6]`, `x1.25`; `boot_dp_fix_ir=278,384,345,152`)|
|`OMEGA_BITS`|16|20|`tdiv20` (`82,025` primes) -> `<=nb//20` factors (`190` targets)|

All 6 switches active (`descbk_constants_ok=True`).
